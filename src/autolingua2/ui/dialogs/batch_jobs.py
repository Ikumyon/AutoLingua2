"""バッチ翻訳の進捗・履歴ダイアログ（タスクカードUI）。"""
from __future__ import annotations

from PySide6.QtCore import Qt
from PySide6.QtWidgets import (
    QFrame, QHBoxLayout, QLabel, QProgressBar, QPushButton, QStackedWidget, QVBoxLayout, QWidget,
)

from autolingua2.services.translation.batch_service import BatchRunSummary, BatchTranslationService
from autolingua2.ui.resources.i18n import tr, translation_source
from .base import SimpleDialogController, require_child

_STATUS_BADGES: dict[str, tuple[str, str]] = {
    "submitting": (translation_source("BatchJobsDialog", "送信中"), "#3b82f6"),
    "queued": (translation_source("BatchJobsDialog", "待機中"), "#3b82f6"),
    "running": (translation_source("BatchJobsDialog", "処理中"), "#2563eb"),
    "applying": (translation_source("BatchJobsDialog", "反映中"), "#0ea5e9"),
    "waiting_workspace": (translation_source("BatchJobsDialog", "切替待ち"), "#d97706"),
    "completed": (translation_source("BatchJobsDialog", "完了"), "#16a34a"),
    "failed": (translation_source("BatchJobsDialog", "失敗"), "#dc2626"),
    "cancelled": (translation_source("BatchJobsDialog", "キャンセル"), "#6b7280"),
    "expired": (translation_source("BatchJobsDialog", "期限切れ"), "#6b7280"),
}


class BatchJobsDialogController(SimpleDialogController):
    """送信済みバッチ翻訳タスクをカード形式で表示・管理するダイアログ。"""

    def __init__(self, service: BatchTranslationService, parent: QWidget | None = None) -> None:
        super().__init__("dialogs/BatchJobsDialog.ui", parent)
        self.service = service
        self.stack_content = require_child(self.dialog, QStackedWidget, "stackContent")
        self.page_empty = require_child(self.dialog, QWidget, "pageEmpty")
        self.page_list = require_child(self.dialog, QWidget, "pageList")
        self.cards_container = require_child(self.dialog, QWidget, "scrollAreaWidgetContents")
        self.layout_cards = require_child(self.dialog, QVBoxLayout, "layoutCards")
        self.btn_refresh_all = require_child(self.dialog, QPushButton, "buttonRefreshAll")
        self.btn_clear = require_child(self.dialog, QPushButton, "buttonClearFinished")
        self.btn_close = require_child(self.dialog, QPushButton, "buttonClose")

        self.btn_refresh_all.clicked.connect(self.service.refresh_all_active)
        self.btn_clear.clicked.connect(self.service.clear_finished_runs)
        self.btn_close.clicked.connect(self.dialog.accept)
        self.service.jobs_changed.connect(self.refresh)
        self.refresh()

    def refresh(self) -> None:
        while self.layout_cards.count():
            item = self.layout_cards.takeAt(0)
            widget = item.widget()
            if widget is not None:
                widget.deleteLater()

        runs = self.service.runs()
        self.btn_refresh_all.setEnabled(any(not r.is_finished for r in runs))
        self.btn_clear.setEnabled(any(r.is_finished for r in runs))

        if not runs:
            self.stack_content.setCurrentWidget(self.page_empty)
            return

        self.stack_content.setCurrentWidget(self.page_list)
        for summary in runs:
            self.layout_cards.addWidget(self._build_card(summary))
        self.layout_cards.addStretch(1)

    def _build_card(self, summary: BatchRunSummary) -> QFrame:
        card = QFrame(self.cards_container)
        card.setObjectName("batchRunCard")
        card.setFrameShape(QFrame.Shape.StyledPanel)
        card.setStyleSheet(
            "#batchRunCard {"
            "  border: 1px solid palette(mid);"
            "  border-radius: 6px;"
            "  padding: 10px 12px;"
            "}"
        )
        root = QVBoxLayout(card)
        root.setSpacing(6)
        root.setContentsMargins(10, 8, 10, 8)

        # 上段: ステータスバッジ + 作成日時 + 言語/件数 + アクションボタン
        top = QHBoxLayout()
        top.setSpacing(8)
        badge_text, badge_color = _STATUS_BADGES.get(summary.status, (summary.status, "#6b7280"))
        badge = QLabel(tr("BatchJobsDialog", badge_text), card)
        badge.setStyleSheet(
            f"background-color: {badge_color}; color: white; font-weight: bold;"
            "border-radius: 4px; padding: 2px 8px;"
        )
        top.addWidget(badge)

        meta = QLabel(
            f"{summary.created_at}   {summary.target_language_name} / "
            + tr("BatchJobsDialog", "全 {count} 件").format(count=summary.total_units),
            card,
        )
        top.addWidget(meta, 1)

        if summary.can_cancel:
            btn_cancel = QPushButton(tr("BatchJobsDialog", "キャンセル"), card)
            btn_cancel.clicked.connect(lambda _=False, rid=summary.run_id: self.service.cancel_run(rid))
            top.addWidget(btn_cancel)
        elif summary.is_finished:
            btn_del = QPushButton("×", card)
            btn_del.setFixedWidth(28)
            btn_del.setToolTip(tr("BatchJobsDialog", "この履歴を削除"))
            btn_del.clicked.connect(lambda _=False, rid=summary.run_id: self.service.delete_run(rid))
            top.addWidget(btn_del)
        root.addLayout(top)

        # 中段: 工程メッセージ + 進捗バー（進行中のみ）
        detail = QLabel(self._detail_text(summary), card)
        detail.setWordWrap(True)
        detail.setTextInteractionFlags(Qt.TextInteractionFlag.TextSelectableByMouse)
        root.addWidget(detail)

        if summary.status in {"submitting", "queued", "running", "applying"}:
            bar = QProgressBar(card)
            bar.setMaximumHeight(14)
            if summary.status == "running" and summary.progress_total > 0:
                bar.setRange(0, summary.progress_total)
                bar.setValue(min(summary.progress_done, summary.progress_total))
            else:
                bar.setRange(0, 0)
            root.addWidget(bar)

        # 下段: 使用モデル
        if summary.models:
            models_lbl = QLabel(
                tr("BatchJobsDialog", "モデル: {models}").format(models=", ".join(summary.models)),
                card,
            )
            models_lbl.setStyleSheet("color: palette(placeholder-text); font-size: 11px;")
            root.addWidget(models_lbl)

        return card

    @staticmethod
    def _detail_text(summary: BatchRunSummary) -> str:
        stage_prefix = (
            tr("BatchJobsDialog", "ステップ {cur}/2：").format(cur=summary.current_stage)
            if summary.has_two_stages else ""
        )
        if summary.status == "submitting":
            return stage_prefix + tr("BatchJobsDialog", "API へ送信しています…")
        if summary.status == "queued":
            return stage_prefix + tr("BatchJobsDialog", "API の順番待ち中です（自動で進みます）")
        if summary.status == "running":
            if summary.progress_total > 0:
                return stage_prefix + tr("BatchJobsDialog", "翻訳を処理中 ({done}/{total})").format(
                    done=summary.progress_done, total=summary.progress_total,
                )
            return stage_prefix + tr("BatchJobsDialog", "翻訳を処理中…")
        if summary.status == "applying":
            return stage_prefix + tr("BatchJobsDialog", "翻訳結果をワークスペースへ反映中…")
        if summary.status == "waiting_workspace":
            return tr("BatchJobsDialog", "対象言語（{lang}）のワークスペースに切り替えると自動で反映されます。").format(
                lang=summary.target_language_name,
            )
        if summary.status == "completed":
            parts = [tr("BatchJobsDialog", "反映 {count} 件").format(count=summary.applied_count)]
            if summary.skipped_count > 0:
                parts.append(tr("BatchJobsDialog", "手動編集スキップ {count} 件").format(count=summary.skipped_count))
            if summary.failed_count > 0:
                parts.append(tr("BatchJobsDialog", "失敗 {count} 件").format(count=summary.failed_count))
            return " / ".join(parts)
        if summary.status == "failed":
            return summary.error or tr("BatchJobsDialog", "バッチ翻訳に失敗しました。")
        if summary.status == "cancelled":
            return tr("BatchJobsDialog", "ユーザーによりキャンセルされました。")
        if summary.status == "expired":
            return tr("BatchJobsDialog", "API ジョブの有効期限が切れました。")
        return ""
