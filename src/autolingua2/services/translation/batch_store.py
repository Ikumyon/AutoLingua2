"""Batch API ジョブの永続化ストア（QSaveFile による原子保存）。"""
from __future__ import annotations

from dataclasses import asdict, dataclass, field
import json
from pathlib import Path
from typing import Any

from PySide6.QtCore import QIODevice, QSaveFile

from autolingua2.infrastructure.filesystem import DATA_DIR
from autolingua2.infrastructure.platform import qt_file_path
from autolingua2.ir.tone import ToneItem

BATCH_JOBS_DIR = DATA_DIR / "batch_jobs"


@dataclass(slots=True)
class PersistedTone:
    id: str
    name: str
    prompt: str

    def to_tone_item(self) -> ToneItem:
        return ToneItem(self.id, self.name, self.prompt)

    @classmethod
    def from_tone_item(cls, tone: ToneItem | None) -> PersistedTone | None:
        return cls(tone.id, tone.name, tone.prompt) if tone is not None else None


@dataclass(slots=True)
class PersistedUnitSnapshot:
    target_text: str
    state: str


@dataclass(slots=True)
class PersistedBatchGroup:
    """EXACT 集約された 1 バケット分のバッチ送信単位。"""

    group_id: str
    unit_ids: list[str]
    parts: list[str]
    protected_text: str
    restorations: dict[str, dict[str, str]]
    control_tokens: list[str]
    tone: PersistedTone | None
    conditions: str
    previous_snapshots: dict[str, PersistedUnitSnapshot]
    request_mappings: list[dict[str, str]]
    dependency_unit_id: str | None = None
    reference_source: str | None = None
    reference_translation: str | None = None
    part_results: dict[int, str] = field(default_factory=dict)
    review_feedback: list[list[str]] = field(default_factory=list)


@dataclass(slots=True)
class PersistedBatchJob:
    job_id: str
    created_at: str
    project_key: str
    language_code: str
    stage: int
    state: str
    provider_id: str
    model_id: str
    thinking: str
    remote_batch_id: str
    source_language: str
    target_language: str
    source_language_name: str
    target_language_name: str
    adapter_id: str
    game_id: str
    additional_instructions: str
    review_enabled: bool
    groups: list[PersistedBatchGroup] = field(default_factory=list)
    stage2_waiting: list[PersistedBatchGroup] = field(default_factory=list)
    total_count: int = 0
    succeeded_count: int = 0
    failed_count: int = 0
    applied_count: int = 0
    skipped_conflict_count: int = 0
    error: str = ""
    run_id: str = ""
    total_units: int = 0
    applied_failed_count: int = 0


def _parse_tone(raw: Any) -> PersistedTone | None:
    if not isinstance(raw, dict):
        return None
    return PersistedTone(str(raw["id"]), str(raw["name"]), str(raw["prompt"]))


def _parse_group(raw: dict[str, Any]) -> PersistedBatchGroup:
    snapshots = {
        str(uid): PersistedUnitSnapshot(str(snap["target_text"]), str(snap["state"]))
        for uid, snap in dict(raw.get("previous_snapshots", {})).items()
    }
    part_results = {int(k): str(v) for k, v in dict(raw.get("part_results", {})).items()}
    review_feedback = [
        [str(x) for x in entry]
        for entry in raw.get("review_feedback", [])
        if isinstance(entry, list) and len(entry) == 3
    ]
    return PersistedBatchGroup(
        group_id=str(raw["group_id"]),
        unit_ids=[str(x) for x in raw.get("unit_ids", [])],
        parts=[str(x) for x in raw.get("parts", [])],
        protected_text=str(raw.get("protected_text", "")),
        restorations={str(uid): {str(k): str(v) for k, v in table.items()}
                      for uid, table in dict(raw.get("restorations", {})).items()},
        control_tokens=[str(x) for x in raw.get("control_tokens", [])],
        tone=_parse_tone(raw.get("tone")),
        conditions=str(raw.get("conditions", "")),
        previous_snapshots=snapshots,
        request_mappings=[{str(k): str(v) for k, v in m.items()} for m in raw.get("request_mappings", [])],
        dependency_unit_id=str(raw["dependency_unit_id"]) if raw.get("dependency_unit_id") is not None else None,
        reference_source=str(raw["reference_source"]) if raw.get("reference_source") is not None else None,
        reference_translation=str(raw["reference_translation"]) if raw.get("reference_translation") is not None else None,
        part_results=part_results,
        review_feedback=review_feedback,
    )


def _parse_job(raw: dict[str, Any]) -> PersistedBatchJob:
    groups = [_parse_group(g) for g in raw.get("groups", [])]
    stage2_waiting = [_parse_group(g) for g in raw.get("stage2_waiting", [])]
    job_id = str(raw["job_id"])
    run_id = str(raw.get("run_id") or job_id)
    total_units = int(raw.get("total_units") or 0)
    if total_units <= 0:
        total_units = sum(len(g.unit_ids) for g in groups) + sum(len(g.unit_ids) for g in stage2_waiting)
    return PersistedBatchJob(
        job_id=job_id,
        created_at=str(raw["created_at"]),
        project_key=str(raw["project_key"]),
        language_code=str(raw["language_code"]),
        stage=int(raw["stage"]),
        state=str(raw["state"]),
        provider_id=str(raw["provider_id"]),
        model_id=str(raw["model_id"]),
        thinking=str(raw["thinking"]),
        remote_batch_id=str(raw.get("remote_batch_id", "")),
        source_language=str(raw["source_language"]),
        target_language=str(raw["target_language"]),
        source_language_name=str(raw.get("source_language_name", "")),
        target_language_name=str(raw.get("target_language_name", "")),
        adapter_id=str(raw["adapter_id"]),
        game_id=str(raw["game_id"]),
        additional_instructions=str(raw.get("additional_instructions", "")),
        review_enabled=bool(raw.get("review_enabled", False)),
        groups=groups,
        stage2_waiting=stage2_waiting,
        total_count=int(raw.get("total_count", 0)),
        succeeded_count=int(raw.get("succeeded_count", 0)),
        failed_count=int(raw.get("failed_count", 0)),
        applied_count=int(raw.get("applied_count", 0)),
        skipped_conflict_count=int(raw.get("skipped_conflict_count", 0)),
        error=str(raw.get("error", "")),
        run_id=run_id,
        total_units=total_units,
        applied_failed_count=int(raw.get("applied_failed_count", 0)),
    )


class BatchJobStore:
    def __init__(self, directory: Path = BATCH_JOBS_DIR) -> None:
        self.directory = directory

    def _path_for(self, job_id: str) -> Path:
        return self.directory / f"{job_id}.json"

    def save(self, job: PersistedBatchJob) -> None:
        self.directory.mkdir(parents=True, exist_ok=True)
        path = self._path_for(job.job_id)
        payload = (json.dumps(asdict(job), ensure_ascii=False, indent=2) + "\n").encode("utf-8")
        output = QSaveFile(qt_file_path(path))
        output.setDirectWriteFallback(False)
        if not output.open(QIODevice.OpenModeFlag.WriteOnly):
            raise OSError(output.errorString())
        if output.write(payload) != len(payload):
            error = output.errorString()
            output.cancelWriting()
            raise OSError(error)
        if not output.commit():
            raise OSError(output.errorString())

    def load_all(self, project_key: str | None = None) -> list[PersistedBatchJob]:
        if not self.directory.exists():
            return []
        jobs: list[PersistedBatchJob] = []
        for path in sorted(self.directory.glob("*.json")):
            try:
                data = json.loads(path.read_text(encoding="utf-8"))
                if not isinstance(data, dict):
                    continue
                job = _parse_job(data)
                if project_key is None or job.project_key == project_key:
                    jobs.append(job)
            except Exception:
                continue
        jobs.sort(key=lambda j: j.created_at, reverse=True)
        return jobs

    def delete(self, job_id: str) -> None:
        self._path_for(job_id).unlink(missing_ok=True)
