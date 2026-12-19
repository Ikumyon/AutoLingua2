from __future__ import annotations

from autolingua2.ui.resources.i18n import translation_source

from collections import Counter, deque
from collections.abc import Sequence
from dataclasses import replace
from typing import TYPE_CHECKING

from PySide6.QtCore import QObject, Qt, QTimer
from PySide6.QtWidgets import QCheckBox, QDialog, QDialogButtonBox, QLabel, QMenu, QMessageBox, QSystemTrayIcon, QVBoxLayout

from autolingua2.ir import UnitState
from autolingua2.ir.workspace import UnitView as TranslationUnit, Workspace, WorkspaceUnit, is_pending_translation, is_translating
from autolingua2.services.translation.translation import TranslationOptions, TranslationService, tone_context
from autolingua2.services.translation.batch_service import BatchRunSummary, BatchTranslationService
from autolingua2.services.ai_providers.base import BaseHttpTranslator
from autolingua2.ui.dialogs.batch_jobs import BatchJobsDialogController
from autolingua2.services.translation.translation import TranslationTextContext
from autolingua2.services.translation.translation_execution import TranslationModel
from autolingua2.ir.filter_rules import TagRules
from autolingua2.ir.translation import ModelSelection, TranslationTextRules
from autolingua2.plugins.contracts import TranslationTextAdapter
from autolingua2.services.settings.filter_rules import get_filter_config
from autolingua2.ir.tone import ToneItem
from autolingua2.services.translation.translation_memory import TranslationMemoryError
from autolingua2.ui.resources.i18n import tr
from autolingua2.ui.status_catalog import UNIT_STATUS_SPECS
from autolingua2.ui.main.language_names import workspace_language_name
from autolingua2.ui.dialogs.translation_tone import TranslationToneDialog
from autolingua2.ui.dialogs.retranslation import RetranslationDialog

if TYPE_CHECKING:
    from autolingua2.ui.main.main_window import MainWindowController


class MainWindowTranslationController(QObject):
    """翻訳対象の確認と、翻訳サービスの進捗・結果表示を担当する。"""

    def __init__(self, host: MainWindowController) -> None:
        super().__init__(host)
        self.host = host
        self._confirmed_values: dict[tuple[str, str], tuple[Workspace, str, UnitState, ToneItem | None]] = {}
        self._share_queue: deque[tuple[Workspace, TranslationUnit, bool, str, UnitState, TranslationOptions | None, ToneItem | None, set[str] | None, bool]] = deque()
        self._sharing = False
        self._deferred_confirmations: dict[tuple[str, str], tuple[Workspace, TranslationUnit, str, UnitState | None]] = {}
        self._confirming_units: set[tuple[str, str]] = set()
        self.service = TranslationService(
            host.ai_client, host._workspace_is_alive, self._options, self,
            get_tone_context=lambda unit: tone_context(host.imported, unit),
        )
        self.batch_service = BatchTranslationService(
            host.provider_registry,
            self.service,
            get_tone_context=lambda unit: tone_context(host.imported, unit),
            get_api_keys=lambda: host.ai_settings.api_keys,
            parent=self,
        )
        self._tray_icon: QSystemTrayIcon | None = None
        self._batch_dialog: BatchJobsDialogController | None = None
        self.batch_service.set_apply_context_provider(
            lambda: self.host.active_workspace,
            lambda: {u.id: u for u in self.host.units},
            lambda: self._options(warn=False),
        )
        self.batch_service.memory_applied.connect(self._on_batch_memory_applied)
        self.batch_service.job_applied.connect(self._on_batch_job_applied)
        self.batch_service.job_failed.connect(self._on_batch_job_failed)
        self.batch_service.run_completed.connect(self._on_batch_run_completed)
        self.service.unit_translated.connect(self._unit_translated)
        self.service.translation_failed.connect(self._translation_failed)
        self.service.progress_changed.connect(self._progress_changed)
        self.service.batch_unit_started.connect(self._batch_unit_started)
        self.service.activity_changed.connect(self._activity_changed)
        self.service.memory_failed.connect(self._show_memory_error)
        self.service.batch_finished.connect(self._batch_finished)
        self.service.batch_stopped.connect(self._batch_stopped)

    def _options(self, warn: bool = False) -> TranslationOptions | None:
        host = self.host

        def invalid(message: str) -> None:
            if warn:
                QMessageBox.warning(host.window, tr("MainWindow", "AI設定"), message)

        def selected_model(selection: ModelSelection | None, label: str) -> TranslationModel | None:
            if selection is None:
                invalid(tr("MainWindow", "{label}モデルが未設定です。設定 → 翻訳で選択してください。").format(label=label))
                return None
            provider = host.plugins.providers.get(selection.provider_id)
            if provider is None or not any(item.enabled and item.model == selection.model_id
                                          for item in host.ai_settings.models.get(selection.provider_id, [])):
                invalid(tr("MainWindow", "{label}モデルが利用できません。設定 → 翻訳を確認してください。").format(label=label))
                return None
            api_key = host.ai_settings.api_keys.get(selection.provider_id, "")
            if not api_key:
                invalid(tr("MainWindow", "{label}モデルのAPIキーが未設定です。設定 → AIで設定してください。").format(label=label))
                return None
            return TranslationModel(provider, api_key, selection.model_id, selection.thinking)

        high, low = selected_model(host.ai_settings.high_model, tr("MainWindow", "高")), selected_model(host.ai_settings.low_model, tr("MainWindow", "低"))
        if high is None or low is None:
            return None
        review_model = selected_model(host.ai_settings.review_model, tr("MainWindow", "校閲")) if host.ai_settings.review_enabled else None
        if host.ai_settings.review_enabled and review_model is None:
            return None
        source = host.project.source_language
        target = host.project.target_language
        try:
            context = self._text_context()
        except ValueError as exc:
            invalid(str(exc))
            return None
        return TranslationOptions(
            high, low, source, target, context,
            workspace_language_name(host.workspace_service, source)
                if source in host.workspace_service.languages else "",
            workspace_language_name(host.workspace_service, target),
            tone=next((tone for tone in host.tone_choices if tone.id == host.selected_tone_id), None),
            tone_items=tuple(tone for tone in host.tone_choices if isinstance(tone, ToneItem)),
            low_model_range=host.ai_settings.low_model_range, concurrency=host.ai_settings.concurrency,
            review_model=review_model,
        )

    def _text_context(self) -> TranslationTextContext:
        host = self.host
        adapter = host.plugins.parsers.get(host.project.adapter_id)
        if adapter is None or not host.project.game_id:
            raise ValueError("翻訳対象のゲーム情報がありません。")
        terms = tuple(host.glossary_store.effective_terms(
            host.glossary_choices, host.selected_glossary_id, host.project.source_language, host.project.target_language,
        )) if host.selected_glossary_id else ()
        sentences = adapter.translation_text_rules if isinstance(adapter, TranslationTextAdapter) else TranslationTextRules()
        return TranslationTextContext(host.project.adapter_id, host.project.game_id,
                                      TagRules(get_filter_config(adapter, host.project.game_id)), sentences, terms)

    def _activity_changed(self, workspace: Workspace, unit: TranslationUnit, active: bool) -> None:
        host = self.host
        if not active and unit.state in {UnitState.TRANSLATION_ERROR, UnitState.REVIEW_ERROR}:
            host.overview_controller.invalidate()
            self._confirmed_values[(workspace.language_code, unit.id)] = (
                workspace, unit.target_text, unit.state, workspace.records[unit.id].tone,
            )
            if host.active_workspace is workspace:
                if host.focus_controller.current_unit is unit:
                    host.focus_controller.refresh_focus(sync_list=False)
                host._update_status_bar_counts()
        if host.active_workspace is workspace:
            if active:
                host.target_text_delegate.cancel_edit(unit)
            host.focus_controller.refresh_unit_status(unit)
            if unit in host.filtered_units:
                host.table_controller._sync_unit_row_content(host.filtered_units.index(unit), unit)
            self._update_translation_button_state()
            host.review_dock.refresh()

    def _start_batch_translation(
        self,
        targets: list[TranslationUnit],
        *,
        additional_instructions: str = "",
        include_review_feedback: bool = True,
    ) -> None:
        host = self.host
        workspace = host.active_workspace
        if workspace is None or self._options(warn=True) is None:
            return
        valid_targets = [unit for unit in targets if unit.source_text.strip()]
        if not valid_targets:
            QMessageBox.information(host.window, tr("MainWindow", "翻訳"), tr("MainWindow", "翻訳対象の項目がありません。"))
            return
        self.service.start_batch(
            workspace, valid_targets, host.imported.classification,
            additional_instructions=additional_instructions,
            include_review_feedback=include_review_feedback,
        )

    def _stop_batch_translation(self) -> None:
        self.service.stop()

    def _translate_single_unit(self, unit: TranslationUnit) -> None:
        host = self.host
        workspace = host.active_workspace
        if workspace is None:
            return
        options = self._options(warn=True)
        if options is None:
            return
        if not unit.source_text.strip():
            host.window.statusBar().showMessage(tr("MainWindow", "原文が空のためAI翻訳できません。"), 4000)
            return
        if unit.locked:
            host.window.statusBar().showMessage(tr("MainWindow", "ロックされているためAI翻訳できません。"), 4000)
            return
        if unit.hidden:
            host.window.statusBar().showMessage(tr("MainWindow", "非表示のためAI翻訳できません。"), 4000)
            return
        if self.service.is_translating(workspace, unit.id):
            host.window.statusBar().showMessage(tr("MainWindow", "すでに翻訳中です。"), 4000)
            return
        if options.text_context.tags.analyze(unit.source_text)[2]:
            host.window.statusBar().showMessage(tr("MainWindow", "翻訳対象のテキストがないためAI翻訳できません。"), 4000)
            return
        instructions = ""
        include_review = True
        needs_confirmation = (
            bool(unit.target_text.strip())
            or unit.state != UnitState.UNTRANSLATED
            or is_pending_translation(unit)
        )
        if needs_confirmation:
            review_note = workspace.records[unit.id].notes.review
            review_notes = [(unit.label, review_note)] if review_note.strip() else []
            dialog = RetranslationDialog([unit.label], 0, host.window, review_notes=review_notes)
            if dialog.exec() != QDialog.DialogCode.Accepted:
                return
            if host.active_workspace is not workspace or not host._workspace_is_alive(workspace):
                return
            instructions = dialog.additional_instructions()
            include_review = dialog.include_review_feedback()
            if is_pending_translation(unit):
                self.cancel_deferred_confirmation(unit)
                workspace.records[unit.id].pending_confirmation = None
        host.window.statusBar().showMessage(tr("MainWindow", "[{label}] を翻訳中...").format(label=unit.label), 3000)
        self.service.translate_single(
            workspace, unit, options,
            additional_instructions=instructions,
            include_review_feedback=include_review,
        )

    def _unit_translated(self, workspace: Workspace, unit: TranslationUnit, batch: bool,
                         *, eligible_ids: set[str] | None = None) -> None:
        host = self.host
        host.overview_controller.invalidate()
        if host.active_workspace is not workspace:
            return
        row = host.filtered_units.index(unit) if unit in host.filtered_units else -1
        if row >= 0:
            host.table_controller._sync_unit_row_content(row, unit)
        elif not batch:
            host.table_controller.refresh_table()
        current_unit = host.focus_controller.current_unit
        if current_unit is not None and current_unit.id == unit.id:
            host.focus_controller.refresh_focus(sync_list=False)
        if not batch:
            host.focus_controller.refresh_focus_unit_list()
            host.window.statusBar().showMessage(tr("MainWindow", "[{label}] の翻訳が完了しました。").format(label=unit.label), 4000)
            self._offer_shared_translation(workspace, unit, manual=False,
                                           options=self.service.completed_options if eligible_ids is None else None,
                                           eligible_ids=eligible_ids,
                                           offer_similar=eligible_ids is not None or not self.service.completed_with_reference)
        else:
            self._confirmed_values[(workspace.language_code, unit.id)] = (
                workspace, unit.target_text, unit.state, workspace.records[unit.id].tone,
            )

    def reset_confirmations(self) -> None:
        self.service.stop()
        self._deferred_confirmations.clear()
        self._confirmed_values.clear()
        self._share_queue.clear()

    def remember_confirmation(self, unit: TranslationUnit) -> None:
        workspace = self.host.active_workspace
        if workspace is None:
            return
        key = (workspace.language_code, unit.id)
        previous = self._confirmed_values.get(key)
        if previous is None or previous[0] is not workspace:
            record = workspace.records[unit.id]
            pending = record.pending_confirmation
            target, tone = ((pending.target_text, pending.tone) if pending is not None
                            else (record.target_text, record.tone))
            self._confirmed_values[key] = (workspace, target, record.state, tone)

    def _workspace_for_unit(self, unit: TranslationUnit) -> Workspace | None:
        workspace = self.host.active_workspace
        if (workspace is None or not isinstance(unit, WorkspaceUnit)
                or unit.record.translating or workspace.records.get(unit.id) is not unit.record
                or not self.host._workspace_is_alive(workspace)):
            return None
        return workspace

    def update_draft(self, unit: TranslationUnit, display_text: str, *, sync_target: bool = True) -> bool:
        workspace = self._workspace_for_unit(unit)
        if workspace is None or display_text == self.host._expand_display_text(unit.target_text):
            return False
        target = self.host._collapse_display_text(display_text)
        if not self.host.workspace_service.update_translation_draft(workspace, unit.id, target):
            return False
        self.remember_confirmation(unit)
        if unit in self.host.filtered_units:
            row = self.host.filtered_units.index(unit)
            self.host.table_controller._sync_unit_row_content(row, unit, sync_target=sync_target)
        self.host.focus_controller.refresh_unit_status(unit)
        self.host._update_status_bar_counts()
        self._update_translation_button_state()
        return True

    def cancel_deferred_confirmation(self, unit: TranslationUnit) -> None:
        workspace = self._workspace_for_unit(unit)
        if workspace is not None:
            self._deferred_confirmations.pop((workspace.language_code, unit.id), None)

    def refresh_after_edit(self, workspace: Workspace) -> None:
        self.host.overview_controller.invalidate()
        if (self.host.active_workspace is workspace and self.host._workspace_is_alive(workspace)
                and not self._deferred_confirmations and not self._confirming_units
                and not self.host.target_text_delegate.has_editor and not self.host.status_delegate.has_editor
                and not self.host.table_controller.row_menu_open):
            self.host.apply_filters()

    def discard_draft(self, unit: TranslationUnit) -> None:
        workspace = self._workspace_for_unit(unit)
        if workspace is None:
            return
        self.cancel_deferred_confirmation(unit)
        self.host.target_text_delegate.cancel_edit(unit)
        if self.host.workspace_service.discard_translation_draft(workspace, unit.id):
            self._confirmed_values.pop((workspace.language_code, unit.id), None)
            self.remember_confirmation(unit)
            self.host.apply_filters()

    def confirm_manual_translation(self, unit: TranslationUnit, *, target_text: str,
                                   state: UnitState | None = None, deferred: bool = False) -> bool:
        workspace = self._workspace_for_unit(unit)
        if workspace is None:
            return False
        key = (workspace.language_code, unit.id)
        self.cancel_deferred_confirmation(unit)
        if deferred:
            request = (workspace, unit, target_text, state)
            self._deferred_confirmations[key] = request

            def confirm() -> None:
                if self._deferred_confirmations.get(key) is not request:
                    return
                del self._deferred_confirmations[key]
                try:
                    self._confirm_manual_translation(workspace, unit, target_text, state)
                finally:
                    self.refresh_after_edit(workspace)

            QTimer.singleShot(0, confirm)
            return False
        return self._confirm_manual_translation(workspace, unit, target_text, state)

    def _confirm_manual_translation(self, workspace: Workspace, unit: TranslationUnit,
                                    target_text: str, state: UnitState | None) -> bool:
        key = (workspace.language_code, unit.id)
        if self._workspace_for_unit(unit) is not workspace or key in self._confirming_units:
            return False
        self._confirming_units.add(key)
        try:
            return self._run_manual_confirmation(workspace, unit, target_text, state)
        finally:
            self._confirming_units.discard(key)

    def _run_manual_confirmation(self, workspace: Workspace, unit: TranslationUnit,
                                 target_text: str, state: UnitState | None) -> bool:
        host = self.host
        record = workspace.records[unit.id]
        if record.target_text != target_text:
            return False
        desired = state if state is not None else UnitState.HUMAN_TRANSLATED if target_text.strip() else UnitState.UNTRANSLATED
        tone: ToneItem | None = None
        if target_text.strip():
            tones = [t for t in host.tone_choices if isinstance(t, ToneItem)]
            if not tones:
                QMessageBox.warning(host.window, tr("MainWindow", "口調"),
                                    tr("MainWindow", "個別口調を登録してから確定してください。"))
                return False
            before = (record.target_text, record.state, record.tone, record.pending_confirmation)
            dialog = TranslationToneDialog(unit.source_text, target_text, tones, host.window)
            accepted = dialog.exec() == QDialog.DialogCode.Accepted
            tone = dialog.selected_tone()
            dialog.deleteLater()
            if not accepted or tone is None:
                return False
            if (self._workspace_for_unit(unit) is not workspace
                    or (record.target_text, record.state, record.tone, record.pending_confirmation) != before):
                return False
        pending = record.pending_confirmation
        if pending is not None:
            self._confirmed_values[(workspace.language_code, unit.id)] = (
                workspace, pending.target_text, record.state, pending.tone,
            )
        else:
            self.remember_confirmation(unit)
        host.workspace_service.confirm_translation(workspace, unit.id, target_text, desired, tone)
        if host.active_workspace is workspace:
            row = host.filtered_units.index(unit) if unit in host.filtered_units else -1
            if row >= 0:
                host.table_controller._sync_unit_row_content(row, unit)
            if host.focus_controller.current_unit is unit:
                host.focus_controller.refresh_focus(sync_list=False)
        self._offer_shared_translation(workspace, unit, manual=True)
        host.focus_controller.refresh_unit_status(unit)
        host._update_status_bar_counts()
        self._update_translation_button_state()
        return True

    def _show_memory_error(self, error: str | None) -> None:
        if error is not None:
            self.host.window.statusBar().showMessage(
                tr("MainWindow", "翻訳メモリの保存に失敗しました: {error}").format(error=error), 6000,
            )

    def _offer_shared_translation(
        self, workspace: Workspace, unit: TranslationUnit, *, manual: bool,
        options: TranslationOptions | None = None,
        eligible_ids: set[str] | None = None,
        offer_similar: bool = True,
    ) -> None:
        if options is not None and options.additional_instructions:
            return
        key = (workspace.language_code, unit.id)
        tone = workspace.records[unit.id].tone
        confirmed = (workspace, unit.target_text, unit.state, tone)
        previous = self._confirmed_values.get(key)
        self._confirmed_values[key] = confirmed
        if unit.state == UnitState.REVIEW_ISSUES:
            return
        if manual and previous is not None and previous[0] is workspace and previous[1:] == confirmed[1:]:
            return
        self._share_queue.append((workspace, unit, manual, unit.target_text, unit.state, options, tone,
                                  eligible_ids, offer_similar))
        self._drain_shared_translations()

    def _drain_shared_translations(self) -> None:
        if self._sharing:
            return
        self._sharing = True
        try:
            while self._share_queue:
                workspace, unit, manual, text, state, options, tone, eligible_ids, offer_similar = self._share_queue.popleft()
                if (not self.host._workspace_is_alive(workspace)
                        or unit.target_text != text or unit.state != state or workspace.records[unit.id].tone != tone):
                    continue
                self._show_shared_translation_dialog(
                    workspace, unit, manual=manual, options=options, eligible_ids=eligible_ids,
                )
                if offer_similar:
                    self._show_similar_translation_dialog(
                        workspace, unit, manual=manual, options=options, eligible_ids=eligible_ids,
                    )
        finally:
            self._sharing = False

    def _show_shared_translation_dialog(
        self, workspace: Workspace, unit: TranslationUnit, *, manual: bool,
        options: TranslationOptions | None = None,
        eligible_ids: set[str] | None = None,
    ) -> None:
        host = self.host
        peers = [peer for peer in host.workspace_service.exact_peers(workspace, unit.id)
                 if not peer.locked and not peer.hidden and not is_pending_translation(peer)
                 and not self.service.is_translating(workspace, peer.id)]
        if eligible_ids is not None:
            peers = [peer for peer in peers if peer.id in eligible_ids]
        if not manual and options is not None:
            peers = self.service.matching_tone_peers(peers, workspace.records[unit.id].tone,
                                                   options.tone, options.tone_items)
        if not peers or not unit.target_text.strip():
            return
        original_text, original_state, original_tone = unit.target_text, unit.state, workspace.records[unit.id].tone
        states = self._select_peer_states(peers, similar=False, manual=manual, reference_text=original_text)
        if (states is None or not host._workspace_is_alive(workspace)
                or unit.target_text != original_text or unit.state != original_state
                or workspace.records[unit.id].tone != original_tone):
            return
        try:
            context = self._text_context()
            changed = host.workspace_service.share_translation(
                workspace, unit.id, states, manual=manual, rules=context.tags, eligible_ids={
                    peer.id for peer in peers if not self.service.is_translating(workspace, peer.id)
                },
            )
        except ValueError as exc:
            host.window.statusBar().showMessage(str(exc), 6000)
            return
        memory_error = None
        if changed:
            try:
                self.service.record_shared(workspace, unit, host.project.source_language, context)
            except TranslationMemoryError as exc:
                memory_error = str(exc)
        for peer in changed:
            self._confirmed_values[(workspace.language_code, peer.id)] = (
                workspace, peer.target_text, peer.state, workspace.records[peer.id].tone)
        if host.active_workspace is workspace:
            changed_ids = {peer.id for peer in changed}
            for row, visible_unit in enumerate(host.filtered_units):
                if visible_unit.id in changed_ids:
                    host.table_controller._sync_unit_row_content(row, visible_unit)
            host.focus_controller.refresh_focus(sync_list=False)
            host.focus_controller.refresh_focus_unit_list()
            host._update_status_bar_counts()
            self._update_translation_button_state()
        self._show_memory_error(memory_error)

    def _select_peer_states(
        self, peers: Sequence[TranslationUnit], *, similar: bool, manual: bool, reference_text: str,
    ) -> set[UnitState] | None:
        dialog = QDialog(self.host.window)
        dialog.setWindowTitle(tr("MainWindow", translation_source('MainWindow', '類似する項目のAI翻訳') if similar else translation_source('MainWindow', '完全一致する項目への適用')))
        layout = QVBoxLayout(dialog)
        message = (
            translation_source('MainWindow', "この訳文を参考に、類似する項目をAIが個別に翻訳します。\n結果の状態は「AIによる翻訳」になります。")
            if similar else
            translation_source('MainWindow', "この訳文を適用する対象を選んでください。\n適用した項目の状態は「人間による翻訳」になります。")
            if manual else
            translation_source('MainWindow', "この訳文を適用する対象を選んでください。\n適用した項目の状態は「AIによる翻訳」になります。")
        )
        layout.addWidget(QLabel(tr("MainWindow", message), dialog))
        if similar:
            reference_label = QLabel(tr("MainWindow", "参考訳：{text}").format(text=reference_text), dialog)
            reference_label.setWordWrap(True)
            reference_label.setTextFormat(Qt.TextFormat.PlainText)
            layout.addWidget(reference_label)
        counts = Counter(peer.state for peer in peers)
        checkboxes: dict[UnitState, QCheckBox] = {}
        for spec in UNIT_STATUS_SPECS:
            if not spec.selectable_for_peer_apply:
                continue
            state = spec.state
            checkbox = QCheckBox(tr("MainWindow", "{label}（{count}件）").format(
                label=tr("MainWindow", spec.label), count=counts[state]), dialog)
            checkbox.setEnabled(counts[state] > 0)
            checkbox.setChecked(state == UnitState.UNTRANSLATED and counts[state] > 0)
            checkboxes[state] = checkbox
            layout.addWidget(checkbox)
        layout.addWidget(QLabel(tr("MainWindow", "ロック・非表示・処理中・編集中の項目は除外"), dialog))
        buttons = QDialogButtonBox(dialog)
        apply_button = buttons.addButton(tr("MainWindow", translation_source('MainWindow', 'AI翻訳する') if similar else translation_source('MainWindow', '適用する')),
                                         QDialogButtonBox.ButtonRole.AcceptRole)
        buttons.addButton(tr("MainWindow", translation_source('MainWindow', '翻訳しない') if similar else translation_source('MainWindow', '適用しない')),
                          QDialogButtonBox.ButtonRole.RejectRole)

        def update_apply_button() -> None:
            apply_button.setEnabled(any(checkbox.isChecked() for checkbox in checkboxes.values()))

        for checkbox in checkboxes.values():
            checkbox.toggled.connect(update_apply_button)
        update_apply_button()
        buttons.accepted.connect(dialog.accept)
        buttons.rejected.connect(dialog.reject)
        layout.addWidget(buttons)
        accepted = dialog.exec() == QDialog.DialogCode.Accepted
        states = {state for state, checkbox in checkboxes.items() if checkbox.isChecked()}
        dialog.deleteLater()
        return states if accepted else None

    def _show_similar_translation_dialog(
        self, workspace: Workspace, unit: TranslationUnit, *, manual: bool,
        options: TranslationOptions | None, eligible_ids: set[str] | None,
    ) -> None:
        host = self.host
        if not host._workspace_is_alive(workspace) or not unit.target_text.strip():
            return
        original_text, original_state, original_tone = unit.target_text, unit.state, workspace.records[unit.id].tone
        peers = [peer for peer in host.workspace_service.similar_peers(workspace, unit.id)
                 if not peer.locked and not peer.hidden and not is_pending_translation(peer)
                 and not self.service.is_translating(workspace, peer.id)
                 and (eligible_ids is None or peer.id in eligible_ids)]
        options = options if options is not None else self._options()
        if options is not None:
            if manual:
                options = replace(options, tone=original_tone)
            peers = self.service.matching_tone_peers(peers, original_tone, options.tone, options.tone_items)
        if not peers:
            return
        states = self._select_peer_states(peers, similar=True, manual=manual, reference_text=original_text)
        if (states is None or not host._workspace_is_alive(workspace)
                or unit.target_text != original_text or unit.state != original_state
                or workspace.records[unit.id].tone != original_tone):
            return
        if options is None:
            self._options(warn=True)
            return
        targets = [peer for peer in peers if peer.state in states and not is_pending_translation(peer)]
        self.service.translate_similar(workspace, unit, targets, options)

    def _translation_failed(self, unit: TranslationUnit, error: str, batch: bool) -> None:
        text = (
            tr("MainWindow", "[{label}] 翻訳失敗: {error}").format(label=unit.label, error=error)
            if batch else
            tr("MainWindow", "翻訳エラー: {error}").format(error=error)
        )
        self.host.window.statusBar().showMessage(text, 3000 if batch else 6000)

    def _progress_changed(self, completed: int, total: int) -> None:
        self.host.progress.setMaximum(total)
        self.host.progress.setValue(completed)
        self.host.progress.setVisible(True)
        self._update_translation_button_state()

    def _batch_unit_started(self, unit: TranslationUnit, position: int, total: int) -> None:
        self.host.window.statusBar().showMessage(
            tr("MainWindow", "[{label}] を翻訳中... ({position}/{total})").format(label=unit.label, position=position, total=total)
        )

    def _batch_finished(self, succeeded: int, failed: int, total: int) -> None:
        self.host.progress.setVisible(False)
        self.host.focus_controller.refresh_focus_unit_list()
        self.host._update_status_bar_counts()
        self._update_translation_button_state()
        self.host.window.statusBar().showMessage(
            tr("MainWindow", "翻訳が完了しました（成功 {succeeded}件／失敗 {failed}件／全 {total}件）。").format(
                succeeded=succeeded, failed=failed, total=total,
            ), 5000,
        )

    def _batch_stopped(self) -> None:
        self.host.progress.setVisible(False)
        self._update_translation_button_state()
        self.host.window.statusBar().showMessage(tr("MainWindow", "翻訳を停止しました。"), 4000)

    def _selected_table_rows(self) -> list[int]:
        if self.host.stack.currentWidget() is not self.host.page_list:
            return []
        return self.host.table_controller._get_selected_rows()

    def _is_filtered_view(self) -> bool:
        if self.host.search.text().strip():
            return True
        selected_key = self.host.status_filter.currentData()
        if isinstance(selected_key, str):
            return selected_key not in {"all", UnitState.UNTRANSLATED.value}
        return self.host.status_filter.currentText() not in {tr("MainWindow", "すべて"), tr("MainWindow", "未翻訳")}

    def _filtered_untranslated_units(self) -> list[TranslationUnit]:
        return [
            u for u in self.host.filtered_units
            if not u.hidden and not u.locked and not is_pending_translation(u) and not is_translating(u)
            and u.state == UnitState.UNTRANSLATED and u.source_text.strip()
        ]

    def _update_translation_button_state(self) -> None:
        if self.service.busy:
            self.host.button_translate_all.setIcon(self.host.icon_manager.get_icon("stop"))
            self.host.button_translate_all.setText(tr("MainWindow", "■ 停止").lstrip("▶■ "))
            self.host.button_translate_all.setToolTip(tr("MainWindow", "実行中の翻訳を停止します。"))
            self.host.button_translate_all.setEnabled(True)
            self.host.action_stop_translation.setEnabled(True)
            return

        self.host.action_stop_translation.setEnabled(False)
        is_workspace_active = self.host.active_workspace is not None
        selected_rows = self._selected_table_rows()
        self.host.button_translate_all.setIcon(self.host.icon_manager.get_icon("play"))
        if selected_rows:
            count = len(selected_rows)
            self.host.button_translate_all.setText(
                tr("MainWindow", "▶ 選択項目を翻訳 ({count}件)").format(count=count).lstrip("▶■ ")
            )
            self.host.button_translate_all.setToolTip(
                tr("MainWindow", "表で選択した項目（{count}件）を翻訳します。").format(count=count)
            )
        else:
            count = len(self._filtered_untranslated_units())
            if self._is_filtered_view():
                self.host.button_translate_all.setText(
                    tr("MainWindow", "絞り込み結果を翻訳 ({count}件)").format(count=count)
                )
                self.host.button_translate_all.setToolTip(
                    tr("MainWindow", "現在の検索・フィルター条件に一致する未翻訳項目（{count}件）を一括翻訳します。").format(count=count)
                )
            else:
                self.host.button_translate_all.setText(
                    tr("MainWindow", "全翻訳 ({count}件)").format(count=count)
                )
                self.host.button_translate_all.setToolTip(
                    tr("MainWindow", "現在のワークスペースの未翻訳項目（{count}件）を一括翻訳します。").format(count=count)
                )
        self.host.button_translate_all.setEnabled(is_workspace_active)

    def _on_translate_button_clicked(self) -> None:
        if self.service.busy:
            self._stop_batch_translation()
            return

        selected_rows = self._selected_table_rows()
        if selected_rows:
            self._handle_selected_translation(selected_rows)
        else:
            self._start_batch_translation(self._filtered_untranslated_units())

    def _handle_selected_translation(self, selected_rows: list[int]) -> None:
        selected_units = [self.host.filtered_units[r] for r in selected_rows if 0 <= r < len(self.host.filtered_units)]
        valid_units = [u for u in selected_units if u.source_text.strip()]
        if not valid_units:
            QMessageBox.information(self.host.window, tr("MainWindow", "翻訳"), tr("MainWindow", "選択された行に有効な原文がありません。"))
            return

        untranslated = [u for u in valid_units if not is_pending_translation(u)
                        and u.state == UnitState.UNTRANSLATED and not u.target_text.strip()]
        already_translated = [u for u in valid_units if u not in untranslated]

        if not already_translated:
            self._start_batch_translation(valid_units)
            return

        workspace = self.host.active_workspace
        review_notes = (
            [(u.label, workspace.records[u.id].notes.review) for u in valid_units if workspace.records[u.id].notes.review.strip()]
            if workspace is not None else []
        )
        dialog = RetranslationDialog([u.label for u in valid_units], len(untranslated), self.host.window, review_notes=review_notes)
        if dialog.exec() != QDialog.DialogCode.Accepted:
            return
        if workspace is None or self.host.active_workspace is not workspace or not self.host._workspace_is_alive(workspace):
            return
        targets = untranslated if dialog.untranslated_only else valid_units
        self._start_batch_translation(
            targets,
            additional_instructions=dialog.additional_instructions(),
            include_review_feedback=dialog.include_review_feedback(),
        )

    def _start_batch_translation_all(self) -> None:
        self._start_batch_translation(self._filtered_untranslated_units())

    def _start_batch_translation_selected(self) -> None:
        selected_rows = self._selected_table_rows()
        if not selected_rows:
            QMessageBox.information(self.host.window, tr("MainWindow", "翻訳"), tr("MainWindow", "行が選択されていません。"))
            return
        self._handle_selected_translation(selected_rows)

    def _start_batch_translation_untranslated(self) -> None:
        self._start_batch_translation(self._filtered_untranslated_units())

    def _filtered_all_translatable_units(self) -> list[TranslationUnit]:
        return [
            u for u in self.host.filtered_units
            if not u.hidden and not u.locked and not is_pending_translation(u) and not is_translating(u)
            and u.source_text.strip()
        ]

    def _supports_batch(self, options: TranslationOptions | None) -> tuple[bool, str]:
        if options is None:
            return False, tr("MainWindow", "AI設定が未完了です。")
        for label, model in ((tr("MainWindow", "高モデル"), options.high), (tr("MainWindow", "低モデル"), options.low)):
            try:
                t = model.provider.create(model.api_key, model.model)
            except Exception as exc:
                return False, str(exc)
            if not isinstance(t, BaseHttpTranslator) or not t.supports_batch:
                return False, tr("MainWindow", "{label}（{provider}）は Batch API に非対応です。").format(
                    label=label, provider=model.provider.display_name,
                )
        return True, ""

    def setup_translate_menu(self) -> None:
        menu = QMenu(self.host.button_translate_all)
        self._act_normal_untranslated = menu.addAction(tr("MainWindow", "未翻訳を翻訳"))
        self._act_normal_all = menu.addAction(tr("MainWindow", "絞り込み結果をすべて翻訳…"))
        menu.addSeparator()
        self._act_batch_untranslated = menu.addAction(tr("MainWindow", "バッチ翻訳：未翻訳 / 選択項目"))
        self._act_batch_all = menu.addAction(tr("MainWindow", "バッチ翻訳：絞り込み結果をすべて…"))
        menu.addSeparator()
        self._act_review_only = menu.addAction(tr("MainWindow", "絞り込み結果をAI校閲"))
        menu.addSeparator()
        self._act_batch_jobs = menu.addAction(tr("MainWindow", "バッチ翻訳の進捗・履歴…"))

        self._act_normal_untranslated.triggered.connect(self._start_batch_translation_all)
        self._act_normal_all.triggered.connect(lambda: self._translate_all_filtered(use_batch=False))
        self._act_batch_untranslated.triggered.connect(self._start_api_batch_default)
        self._act_batch_all.triggered.connect(lambda: self._translate_all_filtered(use_batch=True))
        self._act_review_only.triggered.connect(self._start_review_only)
        self._act_batch_jobs.triggered.connect(self._open_batch_jobs_dialog)
        menu.aboutToShow.connect(self._refresh_translate_menu)
        self.host.button_translate_all.setMenu(menu)

    def _refresh_translate_menu(self) -> None:
        is_ws = self.host.active_workspace is not None
        busy = self.service.busy
        untranslated_cnt = len(self._filtered_untranslated_units())
        all_cnt = len(self._filtered_all_translatable_units())
        selected_rows = self._selected_table_rows()

        self._act_normal_untranslated.setText(
            tr("MainWindow", "未翻訳を翻訳 ({count}件)").format(count=untranslated_cnt)
        )
        self._act_normal_untranslated.setEnabled(is_ws and not busy and untranslated_cnt > 0)

        self._act_normal_all.setText(
            tr("MainWindow", "絞り込み結果をすべて翻訳 ({count}件)…").format(count=all_cnt)
        )
        self._act_normal_all.setEnabled(is_ws and not busy and all_cnt > 0)

        options = self._options(warn=False)
        batch_ok, reason = self._supports_batch(options)
        target_label = (
            tr("MainWindow", "選択項目 ({count}件)").format(count=len(selected_rows))
            if selected_rows else tr("MainWindow", "未翻訳 ({count}件)").format(count=untranslated_cnt)
        )
        self._act_batch_untranslated.setText(
            tr("MainWindow", "バッチ翻訳：{target}").format(target=target_label)
        )
        self._act_batch_untranslated.setEnabled(is_ws and batch_ok and (bool(selected_rows) or untranslated_cnt > 0))
        self._act_batch_untranslated.setToolTip(reason)

        self._act_batch_all.setText(
            tr("MainWindow", "バッチ翻訳：絞り込み結果をすべて ({count}件)…").format(count=all_cnt)
        )
        self._act_batch_all.setEnabled(is_ws and batch_ok and all_cnt > 0)
        self._act_batch_all.setToolTip(reason)

        review_units = self._review_only_units()
        review_ok = self._review_only_options(warn=False) is not None
        review_label = (
            tr("MainWindow", "選択項目をAI校閲 ({count}件)").format(count=len(review_units))
            if selected_rows else tr("MainWindow", "絞り込み結果をAI校閲 ({count}件)").format(count=len(review_units))
        )
        self._act_review_only.setText(review_label)
        self._act_review_only.setEnabled(is_ws and not busy and review_ok and bool(review_units))
        self._act_review_only.setToolTip(
            "" if review_ok else tr("MainWindow", "校閲モデルとAPIキーを設定してください。")
        )

        proj_key = self.host.project.memory_id or str(self.host.project_path or "")
        self.batch_service.set_project_key(proj_key)
        pending_runs = self.batch_service.active_or_ready_run_count(proj_key)
        self._act_batch_jobs.setText(
            tr("MainWindow", "バッチ翻訳の進捗・履歴 ({count}件)…").format(count=pending_runs)
            if pending_runs else tr("MainWindow", "バッチ翻訳の進捗・履歴…")
        )

    def _translate_all_filtered(self, *, use_batch: bool) -> None:
        workspace = self.host.active_workspace
        if workspace is None:
            return
        options = self._options(warn=True)
        if options is None:
            return
        targets = self._filtered_all_translatable_units()
        if not targets:
            QMessageBox.information(self.host.window, tr("MainWindow", "翻訳"), tr("MainWindow", "翻訳対象の項目がありません。"))
            return
        untranslated = [
            u for u in targets
            if not is_pending_translation(u) and u.state == UnitState.UNTRANSLATED and not u.target_text.strip()
        ]
        instructions = ""
        include_review = True
        if len(untranslated) < len(targets):
            review_notes = [
                (u.label, workspace.records[u.id].notes.review)
                for u in targets if workspace.records[u.id].notes.review.strip()
            ]
            dialog = RetranslationDialog([u.label for u in targets], len(untranslated), self.host.window, review_notes=review_notes)
            if dialog.exec() != QDialog.DialogCode.Accepted:
                return
            if self.host.active_workspace is not workspace or not self.host._workspace_is_alive(workspace):
                return
            targets = untranslated if dialog.untranslated_only else targets
            instructions = dialog.additional_instructions()
            include_review = dialog.include_review_feedback()
        if not targets:
            return
        if use_batch:
            self._submit_api_batch(
                workspace, targets, options,
                additional_instructions=instructions,
                include_review_feedback=include_review,
            )
        else:
            self._start_batch_translation(
                targets,
                additional_instructions=instructions,
                include_review_feedback=include_review,
            )

    def _start_api_batch_default(self) -> None:
        workspace = self.host.active_workspace
        if workspace is None:
            return
        options = self._options(warn=True)
        if options is None:
            return
        selected_rows = self._selected_table_rows()
        if selected_rows:
            selected_units = [self.host.filtered_units[r] for r in selected_rows if 0 <= r < len(self.host.filtered_units)]
            targets = [u for u in selected_units if u.source_text.strip()]
            untranslated = [u for u in targets if not is_pending_translation(u)
                            and u.state == UnitState.UNTRANSLATED and not u.target_text.strip()]
            instructions = ""
            include_review = True
            if len(untranslated) < len(targets):
                review_notes = [
                    (u.label, workspace.records[u.id].notes.review)
                    for u in targets if workspace.records[u.id].notes.review.strip()
                ]
                dialog = RetranslationDialog([u.label for u in targets], len(untranslated), self.host.window, review_notes=review_notes)
                if dialog.exec() != QDialog.DialogCode.Accepted:
                    return
                targets = untranslated if dialog.untranslated_only else targets
                instructions = dialog.additional_instructions()
                include_review = dialog.include_review_feedback()
            if targets:
                self._submit_api_batch(
                    workspace, targets, options,
                    additional_instructions=instructions,
                    include_review_feedback=include_review,
                )
        else:
            targets = self._filtered_untranslated_units()
            if targets:
                self._submit_api_batch(workspace, targets, options)

    def _submit_api_batch(
        self,
        workspace: Workspace,
        targets: list[TranslationUnit],
        options: TranslationOptions,
        *,
        additional_instructions: str = "",
        include_review_feedback: bool = True,
    ) -> None:
        proj_key = self.host.project.memory_id or str(self.host.project_path or "")
        job = self.batch_service.submit_batch(
            proj_key, workspace, targets, self.host.imported.classification, options,
            additional_instructions=additional_instructions,
            include_review_feedback=include_review_feedback,
        )
        if job is None:
            QMessageBox.information(self.host.window, tr("MainWindow", "バッチ翻訳"),
                                    tr("MainWindow", "翻訳メモリから即時反映されたか、送信対象がありませんでした。"))
            return
        self.host.window.statusBar().showMessage(
            tr("MainWindow", "Batch API ジョブ（{count}件）を送信しました。").format(count=job.total_count), 5000
        )

    def _open_batch_jobs_dialog(self) -> None:
        proj_key = self.host.project.memory_id or str(self.host.project_path or "")
        self.batch_service.set_project_key(proj_key)
        if self._batch_dialog is not None:
            self._batch_dialog.dialog.raise_()
            self._batch_dialog.dialog.activateWindow()
            return
        dialog = BatchJobsDialogController(self.batch_service, self.host.window)
        self._batch_dialog = dialog
        try:
            dialog.exec()
        finally:
            if self._batch_dialog is dialog:
                self._batch_dialog = None

    def on_workspace_changed(self) -> None:
        proj_key = self.host.project.memory_id or str(self.host.project_path or "")
        self.batch_service.set_project_key(proj_key)
        self.batch_service.on_workspace_changed()

    def shutdown(self) -> None:
        if self._tray_icon is not None:
            self._tray_icon.hide()
            self._tray_icon.deleteLater()
            self._tray_icon = None

    def _show_desktop_notification(self, title: str, message: str, *, error: bool = False) -> None:
        if not QSystemTrayIcon.isSystemTrayAvailable():
            return
        if self._tray_icon is None:
            self._tray_icon = QSystemTrayIcon(self.host.window.windowIcon(), self)
            self._tray_icon.messageClicked.connect(self._on_notification_clicked)
            self._tray_icon.show()
        icon = QSystemTrayIcon.MessageIcon.Warning if error else QSystemTrayIcon.MessageIcon.Information
        self._tray_icon.showMessage(title, message, icon, 8000)

    def _on_notification_clicked(self) -> None:
        self.host.window.showNormal()
        self.host.window.raise_()
        self.host.window.activateWindow()
        self._open_batch_jobs_dialog()

    def _on_batch_run_completed(self, summary: BatchRunSummary) -> None:
        if summary.status == "completed":
            parts = [tr("MainWindow", "{count}件を反映").format(count=summary.applied_count)]
            if summary.skipped_count > 0:
                parts.append(tr("MainWindow", "スキップ {count}件").format(count=summary.skipped_count))
            if summary.failed_count > 0:
                parts.append(tr("MainWindow", "失敗 {count}件").format(count=summary.failed_count))
            msg = f"{summary.target_language_name}: " + " / ".join(parts)
            self.host.window.statusBar().showMessage(
                tr("MainWindow", "バッチ翻訳が完了しました（{detail}）").format(detail=msg), 6000,
            )
            self._show_desktop_notification(tr("MainWindow", "バッチ翻訳が完了しました"), msg)
        elif summary.status in {"failed", "expired"}:
            msg = summary.error or tr("MainWindow", "バッチ翻訳が失敗しました。")
            self._show_desktop_notification(tr("MainWindow", "バッチ翻訳エラー"), msg, error=True)

    def _on_batch_memory_applied(self, workspace: Workspace, unit: TranslationUnit) -> None:
        if self.host.active_workspace is workspace:
            if unit in self.host.filtered_units:
                self.host.table_controller._sync_unit_row_content(self.host.filtered_units.index(unit), unit)
            self.host.focus_controller.refresh_unit_status(unit)

    def _on_batch_job_applied(self, _job_id: str, applied: int, failed: int, skipped: int) -> None:
        self.host.overview_controller.invalidate()
        self.host._update_status_bar_counts()
        self.host.review_dock.refresh()
        self.host.window.statusBar().showMessage(
            tr("MainWindow", "バッチ結果を反映しました（反映:{a} / 失敗:{f} / 手動編集スキップ:{s}）。").format(
                a=applied, f=failed, s=skipped,
            ),
            6000,
        )

    def _on_batch_job_failed(self, _job_id: str, error: str) -> None:
        QMessageBox.warning(self.host.window, tr("MainWindow", "バッチ翻訳エラー"), error)

    def _review_only_units(self) -> list[TranslationUnit]:
        selected_rows = self._selected_table_rows()
        pool = (
            [self.host.filtered_units[r] for r in selected_rows if 0 <= r < len(self.host.filtered_units)]
            if selected_rows else self.host.filtered_units
        )
        return [
            u for u in pool
            if not u.hidden and not u.locked and not is_pending_translation(u) and not is_translating(u)
            and u.source_text.strip() and u.target_text.strip()
        ]

    def _review_only_options(self, *, warn: bool = False) -> TranslationOptions | None:
        host = self.host
        selection = host.ai_settings.review_model
        if selection is None:
            if warn:
                QMessageBox.warning(host.window, tr("MainWindow", "AI校閲"),
                                    tr("MainWindow", "校閲モデルが未設定です。"))
            return None
        provider = host.plugins.providers.get(selection.provider_id)
        if provider is None or not any(
            item.enabled and item.model == selection.model_id
            for item in host.ai_settings.models.get(selection.provider_id, [])
        ):
            if warn:
                QMessageBox.warning(host.window, tr("MainWindow", "AI校閲"),
                                    tr("MainWindow", "校閲モデルが利用できません。"))
            return None
        api_key = host.ai_settings.api_keys.get(selection.provider_id, "")
        if not api_key:
            if warn:
                QMessageBox.warning(host.window, tr("MainWindow", "AI校閲"),
                                    tr("MainWindow", "校閲モデルのAPIキーが未設定です。"))
            return None
        review_model = TranslationModel(provider, api_key, selection.model_id, selection.thinking)
        try:
            context = self._text_context()
        except ValueError as exc:
            if warn:
                QMessageBox.warning(host.window, tr("MainWindow", "AI校閲"), str(exc))
            return None
        source = host.project.source_language
        target = host.project.target_language
        return TranslationOptions(
            review_model, review_model, source, target, context,
            workspace_language_name(host.workspace_service, source)
            if source in host.workspace_service.languages else "",
            workspace_language_name(host.workspace_service, target),
            tone=next((tone for tone in host.tone_choices if tone.id == host.selected_tone_id), None),
            tone_items=tuple(tone for tone in host.tone_choices if isinstance(tone, ToneItem)),
            low_model_range=host.ai_settings.low_model_range,
            concurrency=host.ai_settings.concurrency,
            review_model=review_model,
        )

    def _start_review_only(self) -> None:
        workspace = self.host.active_workspace
        if workspace is None:
            return
        options = self._review_only_options(warn=True)
        if options is None:
            return
        targets = self._review_only_units()
        if not targets:
            QMessageBox.information(self.host.window, tr("MainWindow", "AI校閲"),
                                    tr("MainWindow", "校閲対象の訳文がありません。"))
            return
        items: list[tuple[TranslationUnit, ToneItem | None, str]] = []
        for unit in targets:
            tone = (
                self.service.resolved_tone(unit, options.tone, options.tone_items)
                if options.tone is not None else workspace.records[unit.id].tone
            )
            bare = options.text_context.tags.analyze(unit.target_text)[0]
            items.append((unit, tone, bare))
        self.service.enqueue_reviews(workspace, items, options)
        self.host.window.statusBar().showMessage(
            tr("MainWindow", "{count}件のAI校閲を開始しました。").format(count=len(items)), 5000
        )

    def recheck_single_unit(self, unit: TranslationUnit) -> None:
        workspace = self.host.active_workspace
        if workspace is None or not unit.target_text.strip():
            return
        options = self._review_only_options(warn=True)
        if options is None:
            return
        tone = (
            self.service.resolved_tone(unit, options.tone, options.tone_items)
            if options.tone is not None else workspace.records[unit.id].tone
        )
        bare = options.text_context.tags.analyze(unit.target_text)[0]
        self.service.enqueue_reviews(workspace, [(unit, tone, bare)], options)
        self.host.window.statusBar().showMessage(
            tr("MainWindow", "[{label}] のAI校閲を開始しました。").format(label=unit.label), 4000
        )
