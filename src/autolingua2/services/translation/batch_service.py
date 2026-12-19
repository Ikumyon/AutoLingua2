"""Batch API 翻訳の 2 段階制御・永続化・DB 連携・回収サービス。"""
from __future__ import annotations

from collections.abc import Callable, Sequence
from dataclasses import dataclass, replace
from datetime import datetime
import logging
import re
from typing import Any
from uuid import uuid4

from PySide6.QtCore import QObject, QThread, QTimer, Signal
from autolingua2_native import classification as native

from autolingua2.ir import UnitState
from autolingua2.ir.batch_translation import BatchJobStatus, BatchRequestItem, BatchResultItem
from autolingua2.ir.classification import ClassificationResult, SourceCategory, translation_changes
from autolingua2.ir.tone import ConditionalTone, ToneContext, ToneItem, resolve_tone
from autolingua2.ir.translation import ProtectedGroup, ThinkingLevel, protect_group, split_sentences
from autolingua2.ir.workspace import UnitView, Workspace, is_pending_translation
from autolingua2.services.ai.ai_network import parse_json_object_response
from autolingua2.services.ai_providers.base import BaseHttpTranslator
from autolingua2.services.ai_providers.registry import ProviderRegistry
from autolingua2.services.translation.batch_store import (
    BatchJobStore, PersistedBatchGroup, PersistedBatchJob, PersistedTone, PersistedUnitSnapshot,
)
from autolingua2.services.translation.translation import (
    TranslationOptions, TranslationService, build_structured_translation_request,
    memory_conditions, tone_identity,
)
from autolingua2.services.translation.translation_execution import TranslationDifficulty, TranslationModelRouter
from autolingua2.services.translation.translation_memory import TranslationMemoryError, TranslationMemoryStore

logger = logging.getLogger(__name__)

ACTIVE_BATCH_STATES = {"submitting", "queued", "running"}
FINISHED_BATCH_STATES = {"applied", "failed", "cancelled", "expired"}


@dataclass(slots=True)
class BatchRunSummary:
    """1 回のバッチ送信（Stage 1/2 統合）を表すサマリー。"""

    run_id: str
    created_at: str
    language_code: str
    target_language_name: str
    models: list[str]
    total_units: int
    has_two_stages: bool
    current_stage: int
    status: str
    progress_done: int
    progress_total: int
    applied_count: int
    skipped_count: int
    failed_count: int
    error: str
    job_ids: list[str]
    can_cancel: bool
    is_finished: bool


class _BatchWorker(QThread):
    def __init__(self, fn: Callable[[], Any], parent: QObject | None = None) -> None:
        super().__init__(parent)
        self._fn = fn
        self.result: Any = None
        self.error: Exception | None = None

    def run(self) -> None:
        try:
            self.result = self._fn()
        except Exception as exc:
            self.error = exc


class BatchTranslationService(QObject):
    jobs_changed = Signal()
    job_updated = Signal(str)
    job_applied = Signal(str, int, int, int)  # job_id, applied, failed, skipped_conflicts
    job_failed = Signal(str, str)
    memory_applied = Signal(object, object)  # workspace, unit
    run_completed = Signal(object)  # BatchRunSummary

    def __init__(
        self,
        registry: ProviderRegistry,
        translation_service: TranslationService,
        get_tone_context: Callable[[UnitView], ToneContext],
        get_api_keys: Callable[[], dict[str, str]],
        parent: QObject | None = None,
        *,
        store: BatchJobStore | None = None,
        memory: TranslationMemoryStore | None = None,
    ) -> None:
        super().__init__(parent)
        self.registry = registry
        self.translation_service = translation_service
        self._get_tone_context = get_tone_context
        self._get_api_keys = get_api_keys
        self.store = store or BatchJobStore()
        self.memory = memory or translation_service.memory
        self._workers: dict[str, _BatchWorker] = {}
        self._applying_job_ids: set[str] = set()
        self._notified_runs: set[str] = set()
        self._get_workspace: Callable[[], Workspace | None] | None = None
        self._get_units_by_id: Callable[[], dict[str, UnitView]] | None = None
        self._get_options: Callable[[], TranslationOptions | None] | None = None
        self._poll_timer = QTimer(self)
        self._poll_timer.setInterval(30_000)
        self._poll_timer.timeout.connect(self._poll_active_jobs)
        self._project_key: str | None = None

    def set_apply_context_provider(
        self,
        get_workspace: Callable[[], Workspace | None],
        get_units_by_id: Callable[[], dict[str, UnitView]],
        get_options: Callable[[], TranslationOptions | None],
    ) -> None:
        self._get_workspace = get_workspace
        self._get_units_by_id = get_units_by_id
        self._get_options = get_options

    def set_project_key(self, project_key: str | None) -> None:
        self._project_key = project_key
        self._sync_poll_timer()
        self.try_auto_apply_ready_jobs()
        self.jobs_changed.emit()

    def on_workspace_changed(self) -> None:
        self._sync_poll_timer()
        self.try_auto_apply_ready_jobs()
        self.jobs_changed.emit()

    def jobs(self, project_key: str | None = None) -> list[PersistedBatchJob]:
        key = project_key if project_key is not None else self._project_key
        return self.store.load_all(key)

    def active_or_ready_count(self, project_key: str | None = None) -> int:
        return sum(1 for j in self.jobs(project_key) if j.state in (*ACTIVE_BATCH_STATES, "ready_to_apply"))

    def active_or_ready_run_count(self, project_key: str | None = None) -> int:
        return sum(1 for r in self.runs(project_key) if not r.is_finished)

    def runs(self, project_key: str | None = None) -> list[BatchRunSummary]:
        jobs = self.jobs(project_key)
        grouped: dict[str, list[PersistedBatchJob]] = {}
        for job in jobs:
            rid = job.run_id or job.job_id
            grouped.setdefault(rid, []).append(job)

        summaries = [self._summarize_run(rid, r_jobs) for rid, r_jobs in grouped.items()]
        summaries.sort(key=lambda s: s.created_at, reverse=True)
        return summaries

    def _summarize_run(self, run_id: str, r_jobs: list[PersistedBatchJob]) -> BatchRunSummary:
        ordered = sorted(r_jobs, key=lambda j: (j.created_at, j.stage))
        first = ordered[0]
        models = list(dict.fromkeys(j.model_id for j in ordered if j.model_id))
        total_units = max((j.total_units for j in ordered if j.total_units > 0), default=0)
        if total_units <= 0:
            total_units = sum(len(g.unit_ids) for j in ordered for g in j.groups)
        has_two_stages = any(j.stage == 2 or bool(j.stage2_waiting) for j in ordered)
        current_stage = 2 if any(j.stage == 2 for j in ordered) else 1
        stage_jobs = [j for j in ordered if j.stage == current_stage] or ordered

        applied_count = sum(j.applied_count for j in ordered)
        skipped_count = sum(j.skipped_conflict_count for j in ordered)
        failed_count = sum(j.applied_failed_count for j in ordered)
        error = next((j.error for j in reversed(ordered) if j.error), "")
        progress_done = sum(j.succeeded_count for j in stage_jobs)
        progress_total = sum(j.total_count for j in stage_jobs)

        active_ws = self._get_workspace() if self._get_workspace is not None else None
        ws_matches = active_ws is not None and active_ws.language_code == first.language_code

        if any(j.job_id in self._applying_job_ids for j in ordered):
            status = "applying"
        elif any(j.state == "ready_to_apply" for j in ordered):
            status = "applying" if ws_matches else "waiting_workspace"
        elif any(j.state == "running" for j in stage_jobs):
            status = "running"
        elif any(j.state == "queued" for j in stage_jobs):
            status = "queued"
        elif any(j.state == "submitting" for j in stage_jobs):
            status = "submitting"
        elif any(j.state == "failed" for j in ordered):
            status = "failed"
        elif any(j.state == "expired" for j in ordered):
            status = "expired"
        elif any(j.state == "cancelled" for j in ordered):
            status = "cancelled"
        else:
            status = "completed"

        is_finished = all(j.state in FINISHED_BATCH_STATES for j in ordered) and not any(
            j.state == "applied" and j.stage == 1 and bool(j.stage2_waiting) and current_stage == 1
            for j in ordered
        )
        can_cancel = any(j.state in ACTIVE_BATCH_STATES and bool(j.remote_batch_id) for j in ordered)
        return BatchRunSummary(
            run_id=run_id,
            created_at=first.created_at,
            language_code=first.language_code,
            target_language_name=first.target_language_name or first.language_code,
            models=models,
            total_units=total_units,
            has_two_stages=has_two_stages,
            current_stage=current_stage,
            status=status,
            progress_done=progress_done,
            progress_total=progress_total,
            applied_count=applied_count,
            skipped_count=skipped_count,
            failed_count=failed_count,
            error=error,
            job_ids=[j.job_id for j in ordered],
            can_cancel=can_cancel,
            is_finished=is_finished,
        )

    def _emit_if_run_finished(self, run_id: str) -> None:
        if not run_id or run_id in self._notified_runs:
            return
        all_jobs = [j for j in self.store.load_all() if (j.run_id or j.job_id) == run_id]
        if not all_jobs:
            return
        summary = self._summarize_run(run_id, all_jobs)
        if summary.is_finished:
            self._notified_runs.add(run_id)
            self.run_completed.emit(summary)

    def try_auto_apply_ready_jobs(self) -> None:
        if self._get_workspace is None or self._get_units_by_id is None or self._get_options is None:
            return
        workspace = self._get_workspace()
        if workspace is None:
            return
        options = self._get_options()
        if options is None:
            return
        units_by_id = self._get_units_by_id()
        for job in self.jobs():
            if (
                job.state == "ready_to_apply"
                and job.language_code == workspace.language_code
                and job.remote_batch_id
                and job.job_id not in self._workers
                and job.job_id not in self._applying_job_ids
            ):
                self.apply_job_results(job.job_id, workspace, units_by_id, options)

    def _sync_poll_timer(self) -> None:
        has_active = any(j.state in {"queued", "running"} for j in self.jobs())
        if has_active and not self._poll_timer.isActive():
            self._poll_timer.start()
        elif not has_active and self._poll_timer.isActive():
            self._poll_timer.stop()

    def _translator_for(self, provider_id: str, model_id: str, thinking: str) -> BaseHttpTranslator:
        provider = self.registry.get(provider_id)
        if provider is None:
            raise ValueError(f"プロバイダが見つかりません: {provider_id}")
        api_key = self._get_api_keys().get(provider_id, "").strip()
        if not api_key:
            raise ValueError(f"APIキーが設定されていません: {provider_id}")
        translator = provider.create(api_key, model_id)
        if not isinstance(translator, BaseHttpTranslator) or not translator.supports_batch:
            raise ValueError(f"プロバイダ '{provider_id}' は Batch API に対応していません。")
        translator.thinking = ThinkingLevel(thinking) if thinking in {t.value for t in ThinkingLevel} else ThinkingLevel.AUTO
        return translator

    def _resolve_tone(self, unit: UnitView, options: TranslationOptions) -> ToneItem | None:
        tone = options.tone if isinstance(options.tone, ToneItem) else None
        if isinstance(options.tone, ConditionalTone):
            tone = resolve_tone(options.tone.block, options.tone_items, self._get_tone_context(unit))
        return replace(tone) if tone is not None else None

    def _build_group_requests(
        self,
        groups: list[PersistedBatchGroup],
        units_by_id: dict[str, UnitView],
        options: TranslationOptions,
    ) -> list[BatchRequestItem]:
        items: list[BatchRequestItem] = []
        context = options.text_context
        for group in groups:
            rep = units_by_id[group.unit_ids[0]]
            group.request_mappings.clear()
            changes = (
                translation_changes(group.reference_source, rep.source_text)
                if group.reference_source is not None else ()
            )
            for part_idx, part in enumerate(group.parts):
                source = part.strip()
                if not source:
                    group.part_results[part_idx] = part
                    group.request_mappings.append({})
                    continue
                bare_source = self._bare_from_group(group, source, rep.id)
                if context.tags.analyze(bare_source)[2]:
                    group.part_results[part_idx] = source
                    group.request_mappings.append({})
                    continue
                original_tokens = list(dict.fromkeys(re.findall(r"⟦T\d+⟧", source)))
                mapping = {f"⟦T{index}⟧": token for index, token in enumerate(original_tokens)}
                reverse = {original: canonical for canonical, original in mapping.items()}
                request_source = re.sub(r"⟦T\d+⟧", lambda m: reverse[m[0]], source)
                group.request_mappings.append(mapping)
                terms = tuple(
                    (term.source, term.translation) for term in context.terms
                    if any(
                        v in bare_source if term.case_sensitive else v.casefold() in bare_source.casefold()
                        for v in (term.source, *term.variants)
                    )
                )
                item_id = f"{group.group_id}:{part_idx}"
                feedback = tuple((a, b, c) for a, b, c in group.review_feedback if len((a, b, c)) == 3)
                system_prompt, payload_text = build_structured_translation_request(
                    request_id=item_id,
                    source_language=options.source_language,
                    target_language=options.target_language,
                    source_language_name=options.source_language_name,
                    target_language_name=options.target_language_name,
                    text=request_source,
                    tone=group.tone.prompt if group.tone is not None else None,
                    terms=terms,
                    reference_translation=group.reference_translation,
                    changes=changes,
                    review_feedback=feedback,
                    additional_instructions=options.additional_instructions,
                    current_translation=(
                        group.previous_snapshots[rep.id].target_text
                        if options.additional_instructions and rep.id in group.previous_snapshots else ""
                    ),
                )
                items.append(BatchRequestItem(
                    item_id=item_id,
                    text=payload_text,
                    source_language=options.source_language,
                    target_language=options.target_language,
                    system_prompt=system_prompt,
                ))
        return items

    @staticmethod
    def _bare_from_group(group: PersistedBatchGroup, text: str, unit_id: str) -> str:
        table = group.restorations.get(unit_id, {})
        return re.sub(r"⟦T\d+⟧", lambda m: table.get(m[0], m[0]), text)

    def submit_batch(
        self,
        project_key: str,
        workspace: Workspace,
        targets: Sequence[UnitView],
        classification: ClassificationResult | None,
        options: TranslationOptions,
        *,
        additional_instructions: str = "",
        include_review_feedback: bool = True,
    ) -> PersistedBatchJob | None:
        options = replace(
            options,
            additional_instructions=additional_instructions.strip(),
            include_review_feedback=include_review_feedback,
        )
        selected = [
            u for u in targets
            if u.source_text.strip() and not u.hidden and not u.locked
            and not is_pending_translation(u)
            and not self.translation_service.is_translating(workspace, u.id)
            and not options.text_context.tags.analyze(u.source_text)[2]
        ]
        if not selected:
            return None

        units_by_id = {u.id: u for u in selected}
        positions = {u.id: idx for idx, u in enumerate(selected)}
        exact_representatives: dict[str, str] = {}
        if classification is not None:
            for group in classification.groups:
                if group.category == SourceCategory.EXACT:
                    exact_representatives.update((e.unit_id, group.representative_id) for e in group.elements)

        buckets: dict[tuple[str, tuple[str, str, str] | None], list[UnitView]] = {}
        for unit in selected:
            tone = self._resolve_tone(unit, options)
            identity = unit.id if options.additional_instructions else options.text_context.tags.analyze(unit.source_text)[0]
            buckets.setdefault((identity, tone_identity(tone)), []).append(unit)

        all_groups: list[PersistedBatchGroup] = []
        unit_to_group: dict[str, PersistedBatchGroup] = {}
        for units in buckets.values():
            rep = next((u for u in units if u.id == exact_representatives.get(u.id)), units[0])
            ordered = [rep, *(u for u in units if u.id != rep.id)]
            tone = self._resolve_tone(rep, options)
            protected = protect_group({u.id: u.source_text for u in ordered}, options.text_context.tags)
            parts = (
                (protected.text,) if options.additional_instructions
                else split_sentences(protected.text, options.text_context.sentences)
            )
            cond = memory_conditions(options.source_language, options.target_language, tone, options.text_context)

            feedback = (
                [
                    [u.source_text, workspace.records[u.id].target_text, workspace.records[u.id].notes.review]
                    for u in ordered
                    if workspace.records[u.id].notes.review
                ]
                if options.include_review_feedback else []
            )

            # DB (翻訳メモリ) 照合：完全一致なら即適用、タグ構成違いなら参考訳として保持
            ref_translation: str | None = None
            if not options.additional_instructions and not feedback and len(parts) == 1:
                bare_src = protected.bare(parts[0].strip(), rep.id)
                try:
                    mem = self.memory.lookup(
                        options.text_context.adapter_id, options.text_context.game_id,
                        options.source_language, options.target_language, bare_src, cond,
                    )
                except TranslationMemoryError:
                    mem = None
                if mem is not None:
                    prot_mem = protected.protect_memory(mem, rep.id, parts[0].strip())
                    if prot_mem is not None:
                        for u in ordered:
                            rec = workspace.records[u.id]
                            u.target_text = protected.restore(prot_mem, u.id)
                            u.state = UnitState.AI_TRANSLATED
                            rec.tone = replace(tone) if tone is not None else None
                            rec.pending_confirmation = None
                            self.memory_applied.emit(workspace, u)
                        continue
                    ref_translation = mem

            snapshots = {
                u.id: PersistedUnitSnapshot(u.target_text, u.state.value)
                for u in ordered
            }
            grp = PersistedBatchGroup(
                group_id=uuid4().hex[:12],
                unit_ids=[u.id for u in ordered],
                parts=list(parts),
                protected_text=protected.text,
                restorations={uid: dict(tbl) for uid, tbl in protected.restorations.items()},
                control_tokens=sorted(protected.control_tokens),
                tone=PersistedTone.from_tone_item(tone),
                conditions=cond,
                previous_snapshots=snapshots,
                request_mappings=[],
                reference_source=rep.source_text if ref_translation is not None else None,
                reference_translation=ref_translation,
                review_feedback=feedback,
            )
            all_groups.append(grp)
            for u in ordered:
                unit_to_group[u.id] = grp

        if not all_groups:
            return None

        # SIMILAR 依存関係の分離（Stage 1 = 独立 + 代表 / Stage 2 = 従属）
        stage2_groups: set[str] = set()
        if classification is not None and not options.additional_instructions:
            for cls_group in classification.groups:
                if cls_group.category != SourceCategory.SIMILAR:
                    continue
                by_tone: dict[tuple[str, str, str] | None, list[PersistedBatchGroup]] = {}
                for elem in cls_group.elements:
                    grp = unit_to_group.get(elem.unit_id)
                    if grp is not None:
                        t_key = tone_identity(grp.tone.to_tone_item()) if grp.tone else None
                        if grp not in by_tone.setdefault(t_key, []):
                            by_tone[t_key].append(grp)
                for t_groups in by_tone.values():
                    if len(t_groups) <= 1:
                        continue
                    rep_grp = unit_to_group.get(cls_group.representative_id)
                    if rep_grp not in t_groups:
                        rep_grp = min(t_groups, key=lambda g: positions[g.unit_ids[0]])
                    rep_uid = rep_grp.unit_ids[0]
                    for g in t_groups:
                        if g is not rep_grp:
                            g.dependency_unit_id = rep_uid
                            stage2_groups.add(g.group_id)

        stage1_groups = [g for g in all_groups if g.group_id not in stage2_groups]
        stage2_waiting = [g for g in all_groups if g.group_id in stage2_groups]

        req_items = self._build_group_requests(stage1_groups, units_by_id, options)
        job_id = uuid4().hex[:12]
        run_id = uuid4().hex[:12]
        total_units = sum(len(g.unit_ids) for g in all_groups)
        job = PersistedBatchJob(
            job_id=job_id,
            created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
            project_key=project_key,
            language_code=workspace.language_code,
            stage=1,
            state="submitting",
            provider_id=options.high.provider.id,
            model_id=options.high.model,
            thinking=options.high.thinking.value,
            remote_batch_id="",
            source_language=options.source_language,
            target_language=options.target_language,
            source_language_name=options.source_language_name,
            target_language_name=options.target_language_name,
            adapter_id=options.text_context.adapter_id,
            game_id=options.text_context.game_id,
            additional_instructions=options.additional_instructions,
            review_enabled=options.review_model is not None,
            groups=stage1_groups,
            stage2_waiting=stage2_waiting,
            total_count=len(req_items),
            run_id=run_id,
            total_units=total_units,
        )
        self.store.save(job)
        self.jobs_changed.emit()
        self._start_submit_worker(job, req_items)
        return job

    def _start_submit_worker(self, job: PersistedBatchJob, req_items: list[BatchRequestItem]) -> None:
        def work() -> str:
            translator = self._translator_for(job.provider_id, job.model_id, job.thinking)
            return translator.submit_batch(req_items, display_name=f"autolingua-{job.job_id}-s{job.stage}")

        worker = _BatchWorker(work, self)
        self._workers[job.job_id] = worker

        def done() -> None:
            self._workers.pop(job.job_id, None)
            if worker.error is not None:
                job.state = "failed"
                job.error = str(worker.error)
                self.store.save(job)
                self.job_failed.emit(job.job_id, job.error)
                self._emit_if_run_finished(job.run_id or job.job_id)
            else:
                job.remote_batch_id = str(worker.result)
                job.state = "queued"
                self.store.save(job)
                self._sync_poll_timer()
            self.job_updated.emit(job.job_id)
            self.jobs_changed.emit()

        worker.finished.connect(done)
        worker.finished.connect(worker.deleteLater)
        worker.start()

    def _poll_active_jobs(self) -> None:
        for job in self.jobs():
            if job.state in {"queued", "running"} and job.remote_batch_id and job.job_id not in self._workers:
                self.refresh_job(job.job_id)

    def refresh_job(self, job_id: str) -> None:
        job = next((j for j in self.store.load_all() if j.job_id == job_id), None)
        if job is None or not job.remote_batch_id or job.job_id in self._workers:
            return

        def work() -> BatchJobStatus:
            translator = self._translator_for(job.provider_id, job.model_id, job.thinking)
            return translator.poll_batch(job.remote_batch_id)

        worker = _BatchWorker(work, self)
        self._workers[job.job_id] = worker

        def done() -> None:
            self._workers.pop(job.job_id, None)
            if worker.error is not None:
                logger.warning("バッチ状態確認失敗 (%s): %s", job.job_id, worker.error)
                return
            status: BatchJobStatus = worker.result
            job.total_count = status.total_count or job.total_count
            job.succeeded_count = status.succeeded_count
            job.failed_count = status.failed_count
            job.error = status.error
            job.state = "ready_to_apply" if status.state == "succeeded" else status.state
            self.store.save(job)
            self._sync_poll_timer()
            self.job_updated.emit(job.job_id)
            self.jobs_changed.emit()
            if job.state == "ready_to_apply":
                self.try_auto_apply_ready_jobs()
            elif job.state in FINISHED_BATCH_STATES:
                self._emit_if_run_finished(job.run_id or job.job_id)

        worker.finished.connect(done)
        worker.finished.connect(worker.deleteLater)
        worker.start()

    def cancel_job(self, job_id: str) -> None:
        job = next((j for j in self.store.load_all() if j.job_id == job_id), None)
        if job is None or not job.remote_batch_id or job.job_id in self._workers:
            return

        def work() -> None:
            translator = self._translator_for(job.provider_id, job.model_id, job.thinking)
            translator.cancel_batch(job.remote_batch_id)

        worker = _BatchWorker(work, self)
        self._workers[job.job_id] = worker

        def done() -> None:
            self._workers.pop(job.job_id, None)
            if worker.error is not None:
                self.job_failed.emit(job.job_id, str(worker.error))
                return
            job.state = "cancelled"
            self.store.save(job)
            self._sync_poll_timer()
            self.job_updated.emit(job.job_id)
            self.jobs_changed.emit()

        worker.finished.connect(done)
        worker.finished.connect(worker.deleteLater)
        worker.start()

    def apply_job_results(
        self,
        job_id: str,
        workspace: Workspace,
        units_by_id: dict[str, UnitView],
        options: TranslationOptions,
    ) -> None:
        job = next((j for j in self.store.load_all() if j.job_id == job_id), None)
        if job is None or not job.remote_batch_id or job.job_id in self._workers:
            return

        def work() -> list[BatchResultItem]:
            translator = self._translator_for(job.provider_id, job.model_id, job.thinking)
            return translator.fetch_batch_results(job.remote_batch_id)

        self._applying_job_ids.add(job.job_id)
        self.jobs_changed.emit()
        worker = _BatchWorker(work, self)
        self._workers[job.job_id] = worker

        def done() -> None:
            self._workers.pop(job.job_id, None)
            self._applying_job_ids.discard(job.job_id)
            if worker.error is not None:
                self.jobs_changed.emit()
                self.job_failed.emit(job.job_id, str(worker.error))
                return
            results: list[BatchResultItem] = worker.result
            self._integrate_results(job, results, workspace, units_by_id, options)

        worker.finished.connect(done)
        worker.finished.connect(worker.deleteLater)
        worker.start()

    def _integrate_results(
        self,
        job: PersistedBatchJob,
        results: list[BatchResultItem],
        workspace: Workspace,
        units_by_id: dict[str, UnitView],
        options: TranslationOptions,
    ) -> None:
        by_item_id = {r.item_id: r for r in results}
        applied = failed = skipped = 0
        rep_translations: dict[str, tuple[str, str]] = {}
        review_queue: list[tuple[UnitView, ToneItem | None, str]] = []

        for group in job.groups:
            rep_id = group.unit_ids[0]
            rep_unit = units_by_id.get(rep_id)
            if rep_unit is None:
                failed += len(group.unit_ids)
                continue
            protected = ProtectedGroup(
                text=group.protected_text,
                restorations=group.restorations,
                control_tokens=frozenset(group.control_tokens),
            )
            part_outputs: list[str] = []
            memory_pairs: list[tuple[str, str]] = []
            group_ok = True
            for part_idx, part in enumerate(group.parts):
                if part_idx in group.part_results:
                    part_outputs.append(group.part_results[part_idx])
                    continue
                item_id = f"{group.group_id}:{part_idx}"
                res = by_item_id.get(item_id)
                if res is None or res.error is not None or not res.text:
                    group_ok = False
                    break
                try:
                    parsed = parse_json_object_response(res.text)
                    if not isinstance(parsed, dict) or not isinstance(parsed.get("translation"), str):
                        raise ValueError("JSON翻訳応答の形式が不正です。")
                    translated_raw = parsed["translation"]
                    mapping = group.request_mappings[part_idx]
                    restored_part = re.sub(r"⟦T\d+⟧", lambda m: mapping[m[0]], translated_raw)
                    protected.validate(restored_part, source=part.strip())
                    if options.text_context.tags.spans(restored_part):
                        raise ValueError("保護トークン以外のゲームタグが追加されています。")
                    leading = part[:len(part) - len(part.lstrip())]
                    trailing = part[len(part.rstrip()):]
                    part_outputs.append(leading + restored_part + trailing if part.strip() else part)
                    bare_src = protected.bare(part.strip(), rep_id)
                    bare_tgt = protected.bare(restored_part, rep_id)
                    if bare_src.strip() and bare_tgt.strip():
                        memory_pairs.append((bare_src, bare_tgt))
                except Exception:
                    group_ok = False
                    break

            if not group_ok:
                failed += len(group.unit_ids)
                continue

            joined = "".join(part_outputs)
            rep_translations[rep_id] = (rep_unit.source_text, protected.bare(joined, rep_id))

            if not job.additional_instructions and memory_pairs:
                try:
                    self.memory.store(
                        job.adapter_id, job.game_id, job.source_language, job.target_language,
                        memory_pairs, group.conditions, user_confirmed=False,
                    )
                except TranslationMemoryError:
                    pass

            tone_item = group.tone.to_tone_item() if group.tone is not None else None
            for uid in group.unit_ids:
                unit = units_by_id.get(uid)
                if unit is None:
                    continue
                snap = group.previous_snapshots.get(uid)
                if snap is not None and (unit.target_text != snap.target_text or unit.state.value != snap.state):
                    skipped += 1
                    continue
                try:
                    final_text = protected.restore(joined, uid)
                except ValueError:
                    failed += 1
                    continue
                rec = workspace.records[uid]
                unit.target_text = final_text
                unit.state = UnitState.AI_TRANSLATED
                rec.tone = replace(tone_item) if tone_item is not None else None
                rec.pending_confirmation = None
                applied += 1
                self.memory_applied.emit(workspace, unit)
                if job.review_enabled and options.review_model is not None:
                    review_queue.append((unit, tone_item, protected.bare(joined, uid)))

        job.applied_count = applied
        job.applied_failed_count = failed
        job.skipped_conflict_count = skipped
        job.state = "applied"
        self.store.save(job)
        self._sync_poll_timer()
        self.job_updated.emit(job.job_id)
        self.jobs_changed.emit()
        self.job_applied.emit(job.job_id, applied, failed, skipped)

        if review_queue:
            self.translation_service.enqueue_reviews(workspace, review_queue, options)

        if job.stage == 1 and job.stage2_waiting:
            self._launch_stage2(job, rep_translations, units_by_id, options)
        else:
            self._emit_if_run_finished(job.run_id or job.job_id)

    def _launch_stage2(
        self,
        parent_job: PersistedBatchJob,
        rep_translations: dict[str, tuple[str, str]],
        units_by_id: dict[str, UnitView],
        options: TranslationOptions,
    ) -> None:
        buckets: dict[tuple[str, str, str], list[PersistedBatchGroup]] = {}
        tags = options.text_context.tags
        router = TranslationModelRouter(options.high, options.low)
        a, b, threshold = options.low_model_range.bounds

        for grp in parent_job.stage2_waiting:
            rep_uid = grp.dependency_unit_id or ""
            if rep_uid in rep_translations:
                grp.reference_source, grp.reference_translation = rep_translations[rep_uid]
            unit = units_by_id.get(grp.unit_ids[0])
            model = options.high
            if unit is not None and grp.reference_source and grp.reference_translation:
                before, after = tags.analyze(grp.reference_source)[1], tags.analyze(unit.source_text)[1]
                dist = native.distances(before, [(after, None)], lambda: None)[0]
                if dist is not None:
                    length = max(len(before), len(after))
                    sim = (length - dist) / length if length else 1.0
                    diff = TranslationDifficulty.LOW if (dist <= a or (dist <= b and sim >= threshold)) else TranslationDifficulty.HIGH
                    model = router.select(diff)
            buckets.setdefault((model.provider.id, model.model, model.thinking.value), []).append(grp)

        for (prov_id, mod_id, think), grp_list in buckets.items():
            req_items = self._build_group_requests(grp_list, units_by_id, options)
            if not req_items:
                continue
            s2_job = PersistedBatchJob(
                job_id=uuid4().hex[:12],
                created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
                project_key=parent_job.project_key,
                language_code=parent_job.language_code,
                stage=2,
                state="submitting",
                provider_id=prov_id,
                model_id=mod_id,
                thinking=think,
                remote_batch_id="",
                source_language=parent_job.source_language,
                target_language=parent_job.target_language,
                source_language_name=parent_job.source_language_name,
                target_language_name=parent_job.target_language_name,
                adapter_id=parent_job.adapter_id,
                game_id=parent_job.game_id,
                additional_instructions=parent_job.additional_instructions,
                review_enabled=parent_job.review_enabled,
                groups=grp_list,
                stage2_waiting=[],
                total_count=len(req_items),
                run_id=parent_job.run_id or parent_job.job_id,
                total_units=parent_job.total_units,
            )
            self.store.save(s2_job)
            self.jobs_changed.emit()
            self._start_submit_worker(s2_job, req_items)

    def refresh_all_active(self) -> None:
        self._poll_active_jobs()
        self.try_auto_apply_ready_jobs()

    def cancel_run(self, run_id: str) -> None:
        for job in self.jobs():
            if (job.run_id or job.job_id) != run_id:
                continue
            if job.state in ACTIVE_BATCH_STATES and job.remote_batch_id:
                self.cancel_job(job.job_id)

    def delete_run(self, run_id: str) -> None:
        for job in self.jobs():
            if (job.run_id or job.job_id) == run_id and job.state in FINISHED_BATCH_STATES:
                self.store.delete(job.job_id)
        self.jobs_changed.emit()

    def clear_finished_runs(self) -> None:
        for summary in self.runs():
            if summary.is_finished:
                for job_id in summary.job_ids:
                    self.store.delete(job_id)
        self.jobs_changed.emit()

    def clear_finished_jobs(self) -> None:
        for job in self.jobs():
            if job.state in FINISHED_BATCH_STATES:
                self.store.delete(job.job_id)
        self.jobs_changed.emit()
