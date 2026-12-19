"""ワークスペース画面と連動するドックウィジェットの表示状態管理。"""
from __future__ import annotations

from collections.abc import Callable

from PySide6.QtCore import QObject
from PySide6.QtGui import QAction
from PySide6.QtWidgets import QDockWidget


class WorkspaceDock(QObject):
    """ワークスペース連動のドック表示状態とメニューアクションを同期する。"""

    def __init__(
        self,
        dock: QDockWidget,
        action: QAction,
        parent: QObject | None = None,
        *,
        on_hidden: Callable[[], None] | None = None,
    ) -> None:
        super().__init__(parent)
        self.dock = dock
        self.action = action
        self._on_hidden = on_hidden
        self.workspace_visible: bool = True
        self._in_workspace: bool = False
        self._changing_visibility: bool = False

        self.action.triggered.connect(self._on_action_toggled)
        self.dock.toggleViewAction().toggled.connect(self._on_dock_toggled)

    def set_workspace_page(self, in_workspace: bool) -> None:
        self._in_workspace = in_workspace
        if not in_workspace and self._on_hidden is not None:
            self._on_hidden()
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

    def show_in_workspace(self) -> None:
        if not self._in_workspace:
            return
        if not self.dock.isVisible():
            self.workspace_visible = True
            self.action.setChecked(True)
            self.dock.setVisible(True)
        self.dock.raise_()

    def _on_action_toggled(self, checked: bool) -> None:
        if not self._in_workspace:
            return
        if not checked and self._on_hidden is not None:
            self._on_hidden()
        self.workspace_visible = checked
        self.dock.setVisible(checked)
        if checked:
            self.dock.raise_()

    def _on_dock_toggled(self, visible: bool) -> None:
        if not visible and self._on_hidden is not None:
            self._on_hidden()
        if self._changing_visibility or not self._in_workspace:
            return
        self.workspace_visible = visible
        self.action.setChecked(visible)
