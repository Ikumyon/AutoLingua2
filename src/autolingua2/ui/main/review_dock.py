"""AI校閲結果の表示・巡回・再翻訳を行うドックコントローラ。"""
from __future__ import annotations

from typing import TYPE_CHECKING

from PySide6.QtCore import QItemSelectionModel, QObject
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QDockWidget, QLabel, QPlainTextEdit, QPushButton

from autolingua2.ir import UnitState
from autolingua2.ir.workspace import UnitView as TranslationUnit, is_pending_translation, is_translating
from autolingua2.ui.dialogs.base import require_child
from autolingua2.ui.resources.i18n import tr
from autolingua2.ui.status_catalog import unit_state_label

if TYPE_CHECKING:
    from autolingua2.ui.main.main_window import MainWindowController


class ReviewDockController(QObject):
    """選択中項目の AI 校閲結果を表示し、指摘あり項目の巡回・再翻訳を仲介する。"""

    def __init__(self, host: MainWindowController) -> None:
        super().__init__(host.window)
        self.host = host
        self.dock = require_child(host.window, QDockWidget, "dockReview")
        self.action = require_child(host.window, QAction, "actionToggleReviewDock")
        self.label_summary = require_child(host.window, QLabel, "labelReviewSummary")
        self.button_prev = require_child(host.window, QPushButton, "buttonReviewPrev")
        self.button_next = require_child(host.window, QPushButton, "buttonReviewNext")
        self.label_unit_key = require_child(host.window, QLabel, "labelReviewUnitKey")
        self.label_status = require_child(host.window, QLabel, "labelReviewStatus")
        self.edit_note = require_child(host.window, QPlainTextEdit, "editReviewDockNote")
        self.button_retranslate = require_child(host.window, QPushButton, "buttonReviewRetranslate")
        self.button_recheck = require_child(host.window, QPushButton, "buttonReviewRecheck")

        self.workspace_visible = True
        self._in_workspace = False
        self._changing_visibility = False

        self.action.triggered.connect(self._on_action_toggled)
        self.dock.toggleViewAction().toggled.connect(self._on_dock_toggled)
        self.button_prev.clicked.connect(lambda: self._navigate_issue(-1))
        self.button_next.clicked.connect(lambda: self._navigate_issue(1))
        self.button_retranslate.clicked.connect(self._retranslate_current)
        self.button_recheck.clicked.connect(self._recheck_current)

        self.refresh()

    def set_workspace_page(self, in_workspace: bool) -> None:
        self._in_workspace = in_workspace
        self._changing_visibility = True
        try:
            if not in_workspace:
                self.dock.setVisible(False)
                self.action.setEnabled(False)
            else:
                self.action.setEnabled(True)
                self.action.setChecked(self.workspace_visible)
                self.dock.setVisible(self.workspace_visible)
        finally:
            self._changing_visibility = False

    def _on_action_toggled(self, checked: bool) -> None:
        if self._in_workspace:
            self.workspace_visible = checked
            self.dock.setVisible(checked)

    def _on_dock_toggled(self, checked: bool) -> None:
        if self._in_workspace and not self._changing_visibility:
            self.workspace_visible = checked
            self.action.setChecked(checked)

    def _current_unit(self) -> TranslationUnit | None:
        host = self.host
        if host.stack.currentWidget() is host.page_focus:
            return host.focus_controller.current_unit
        rows = host.table_controller._get_selected_rows()
        if rows:
            row = rows[0]
            if 0 <= row < len(host.filtered_units):
                return host.filtered_units[row]
        return host.focus_controller.current_unit

    def _issue_units(self) -> list[TranslationUnit]:
        pool = self.host.filtered_units if self.host.filtered_units else self.host.units
        return [u for u in pool if u.state == UnitState.REVIEW_ISSUES]

    def refresh(self) -> None:
        ws = self.host.active_workspace
        issue_units = self._issue_units() if ws is not None else []
        self.label_summary.setText(tr("MainWindow", "指摘あり: {count}件").format(count=len(issue_units)))
        has_issues = bool(issue_units)
        self.button_prev.setEnabled(has_issues)
        self.button_next.setEnabled(has_issues)

        unit = self._current_unit() if ws is not None else None
        if ws is None or unit is None or unit.id not in ws.records:
            self.label_unit_key.setText(tr("MainWindow", "（項目未選択）"))
            self.label_status.setText("-")
            self.edit_note.setPlainText("")
            self.button_retranslate.setEnabled(False)
            self.button_recheck.setEnabled(False)
            return

        record = ws.records[unit.id]
        review_text = record.notes.review.strip()
        self.label_unit_key.setText(unit.label)
        self.label_status.setText(unit_state_label(unit.state))
        self.edit_note.setPlainText(
            review_text if review_text else tr("MainWindow", "校閲による指摘はありません。")
        )

        can_act = (
            not unit.hidden
            and not unit.locked
            and not is_pending_translation(unit)
            and not is_translating(unit)
            and bool(unit.source_text.strip())
        )
        self.button_retranslate.setEnabled(can_act and bool(review_text))
        self.button_recheck.setEnabled(can_act and bool(unit.target_text.strip()))

    def _navigate_issue(self, step: int) -> None:
        issues = self._issue_units()
        if not issues:
            return
        current = self._current_unit()
        if current in issues:
            idx = (issues.index(current) + step) % len(issues)
        else:
            idx = 0 if step >= 0 else len(issues) - 1
        target = issues[idx]
        self._select_unit(target)

    def _select_unit(self, unit: TranslationUnit) -> None:
        host = self.host
        if unit in host.filtered_units:
            row = host.filtered_units.index(unit)
            if host.stack.currentWidget() is host.page_focus:
                host.focus_controller.focus_current_page = row // host.focus_controller.focus_page_size + 1
                host.focus_controller.current_unit = unit
                host.focus_controller.refresh_focus_unit_list()
                host.focus_controller.refresh_focus(sync_list=True)
            else:
                model_index = host.table.model().index(row, 0)
                host.table.selectionModel().select(
                    model_index,
                    QItemSelectionModel.SelectionFlag.ClearAndSelect | QItemSelectionModel.SelectionFlag.Rows,
                )
                host.table.setCurrentIndex(model_index)
                host.table.scrollTo(model_index)
        self.refresh()

    def _retranslate_current(self) -> None:
        unit = self._current_unit()
        if unit is not None:
            self.host.translation_controller._translate_single_unit(unit)

    def _recheck_current(self) -> None:
        unit = self._current_unit()
        if unit is not None:
            self.host.translation_controller.recheck_single_unit(unit)
