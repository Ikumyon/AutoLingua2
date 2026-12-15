"""送信済み Batch API ジョブの管理・回収ダイアログ。"""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import Qt
from PySide6.QtWidgets import QHeaderView, QMessageBox, QPushButton, QTableWidget, QTableWidgetItem, QWidget

from autolingua2.ir.workspace import UnitView, Workspace
from autolingua2.services.translation.batch_service import ACTIVE_BATCH_STATES, BatchTranslationService
from autolingua2.services.translation.batch_store import PersistedBatchJob
from autolingua2.services.translation.translation import TranslationOptions
from autolingua2.ui.resources.i18n import tr
from .base import SimpleDialogController, require_child

_STATE_LABELS = {
    "submitting": "送信中",
    "queued": "待機中",
    "running": "処理中",
    "ready_to_apply": "反映待ち",
    "applied": "反映済み",
    "failed": "失敗",
    "cancelled": "キャンセル済み",
    "expired": "期限切れ",
}


class BatchJobsDialogController(SimpleDialogController):
    def __init__(
        self,
        service: BatchTranslationService,
        get_workspace: Callable[[], Workspace | None],
        get_units_by_id: Callable[[], dict[str, UnitView]],
        get_options: Callable[[], TranslationOptions | None],
        parent: QWidget | None = None,
    ) -> None:
        super().__init__("dialogs/BatchJobsDialog.ui", parent)
        self.service = service
        self._get_workspace = get_workspace
        self._get_units_by_id = get_units_by_id
        self._get_options = get_options
        self.table = require_child(self.dialog, QTableWidget, "tableJobs")
        self.btn_refresh = require_child(self.dialog, QPushButton, "buttonRefresh")
        self.btn_apply = require_child(self.dialog, QPushButton, "buttonApply")
        self.btn_cancel = require_child(self.dialog, QPushButton, "buttonCancelJob")
        self.btn_clear = require_child(self.dialog, QPushButton, "buttonClearFinished")
        self.btn_close = require_child(self.dialog, QPushButton, "buttonClose")

        header = self.table.horizontalHeader()
        header.setSectionResizeMode(QHeaderView.ResizeMode.Interactive)
        header.setStretchLastSection(True)

        self.btn_refresh.clicked.connect(self._on_refresh)
        self.btn_apply.clicked.connect(self._on_apply)
        self.btn_cancel.clicked.connect(self._on_cancel)
        self.btn_clear.clicked.connect(self.service.clear_finished_jobs)
        self.btn_close.clicked.connect(self.dialog.accept)
        self.table.currentCellChanged.connect(lambda *_: self._update_buttons())
        self.service.jobs_changed.connect(self.refresh)
        self.refresh()

    def _selected_job(self) -> PersistedBatchJob | None:
        row = self.table.currentRow()
        if row < 0:
            return None
        item = self.table.item(row, 0)
        if item is None:
            return None
        job_id = item.data(Qt.ItemDataRole.UserRole)
        return next((j for j in self.service.jobs() if j.job_id == job_id), None)

    def refresh(self) -> None:
        jobs = self.service.jobs()
        self.table.setRowCount(len(jobs))
        for row, job in enumerate(jobs):
            state_label = tr("BatchJobsDialog", _STATE_LABELS.get(job.state, job.state))
            if job.state == "running" and job.total_count > 0 and job.succeeded_count > 0:
                pct = round(job.succeeded_count * 100 / job.total_count)
                state_label = f"{state_label} ({pct}%)"
            stage_label = f"{job.stage}/2" if (job.stage == 1 and job.stage2_waiting) or job.stage == 2 else "1/1"
            unit_count = sum(len(g.unit_ids) for g in job.groups)
            count_text = f"{unit_count}件"
            detail = job.error or (
                f"反映: {job.applied_count}件 / スキップ: {job.skipped_conflict_count}件"
                if job.state == "applied" else ""
            )
            values = [job.created_at, job.model_id, stage_label, state_label, count_text, detail]
            for col, text in enumerate(values):
                item = QTableWidgetItem(text)
                if col == 0:
                    item.setData(Qt.ItemDataRole.UserRole, job.job_id)
                elif col == 4 and job.total_count > 0:
                    item.setToolTip(f"APIリクエスト: {job.succeeded_count}/{job.total_count}")
                elif col == 5 and job.remote_batch_id:
                    item.setToolTip(job.remote_batch_id)
                self.table.setItem(row, col, item)
        self._update_buttons()

    def _update_buttons(self) -> None:
        job = self._selected_job()
        self.btn_refresh.setEnabled(job is not None and job.state in {"queued", "running"})
        self.btn_apply.setEnabled(job is not None and job.state == "ready_to_apply")
        self.btn_cancel.setEnabled(job is not None and job.state in ACTIVE_BATCH_STATES and bool(job.remote_batch_id))

    def _on_refresh(self) -> None:
        job = self._selected_job()
        if job is not None:
            self.service.refresh_job(job.job_id)

    def _on_apply(self) -> None:
        job = self._selected_job()
        if job is None:
            return
        workspace = self._get_workspace()
        options = self._get_options()
        if workspace is None or options is None:
            QMessageBox.warning(self.dialog, tr("BatchJobsDialog", "バッチ結果反映"),
                                tr("BatchJobsDialog", "ワークスペースまたはAI設定が利用できません。"))
            return
        self.service.apply_job_results(job.job_id, workspace, self._get_units_by_id(), options)

    def _on_cancel(self) -> None:
        job = self._selected_job()
        if job is not None:
            self.service.cancel_job(job.job_id)
