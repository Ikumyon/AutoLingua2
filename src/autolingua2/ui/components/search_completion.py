from __future__ import annotations

from collections.abc import Callable, Sequence

from PySide6.QtCore import QEvent, QObject, QPoint, QSize, Qt, QTimer
from PySide6.QtGui import QKeyEvent, QMouseEvent
from PySide6.QtWidgets import (
    QApplication,
    QFrame,
    QHBoxLayout,
    QLabel,
    QListWidget,
    QListWidgetItem,
    QToolButton,
    QWidget,
)

from autolingua2.ir.search_completion import (
    CompletionIndex,
    CompletionItem,
    apply_completion,
    build_completions,
)
from autolingua2.ui.components.search_bar import SearchBar
from autolingua2.ui.resources.i18n import tr, translation_source
from autolingua2.ui.ui_loader import load_ui, require_child

MAX_SEARCH_HISTORY = 20
HISTORY_DEBOUNCE_MS = 1500


class SearchCompletionController(QObject):
    """検索バーの入力補完ポップアップと検索履歴を管理する。"""

    def __init__(
        self,
        search_bar: SearchBar,
        parent_window: QWidget,
        is_query_valid: Callable[[], bool],
        on_history_changed: Callable[[list[str]], None] | None = None,
    ) -> None:
        super().__init__(parent_window)
        self.search_bar = search_bar
        self.parent_window = parent_window
        self._is_query_valid = is_query_valid
        self._on_history_changed = on_history_changed
        self._index = CompletionIndex()
        self._history: list[str] = []
        self._committing = False
        self._pending_force_open = False

        self.popup = load_ui("components/SearchCompletionPopup.ui", parent_window)
        self.popup.setWindowFlags(Qt.WindowType.ToolTip | Qt.WindowType.FramelessWindowHint)
        self.popup.setAttribute(Qt.WidgetAttribute.WA_ShowWithoutActivating, True)
        self.popup.setFocusPolicy(Qt.FocusPolicy.NoFocus)
        self.popup.hide()

        self.list_widget = require_child(self.popup, QListWidget, "listCompletions")
        self.list_widget.viewport().installEventFilter(self)

        self._history_timer = QTimer(self)
        self._history_timer.setSingleShot(True)
        self._history_timer.setInterval(HISTORY_DEBOUNCE_MS)
        self._history_timer.timeout.connect(self.record_current_query)

        self.search_bar.editor.installEventFilter(self)
        self.parent_window.installEventFilter(self)
        app = QApplication.instance()
        if app is not None:
            app.installEventFilter(self)
        self.search_bar.editor.textEdited.connect(self._on_text_edited)
        self.search_bar.editor.textChanged.connect(self._on_text_changed)
        self.search_bar.regex_button.toggled.connect(self._on_regex_toggled)

    def set_index(self, index: CompletionIndex) -> None:
        self._index = index
        if self.popup.isVisible():
            self._refresh_popup(force_open=True)

    def set_history(self, history: Sequence[str]) -> None:
        normalized: list[str] = []
        seen: set[str] = set()
        for item in history:
            text_value = item.strip()
            if not text_value or text_value in seen:
                continue
            seen.add(text_value)
            normalized.append(text_value)
            if len(normalized) >= MAX_SEARCH_HISTORY:
                break
        self._history = normalized

    def history(self) -> list[str]:
        return list(self._history)

    def record_current_query(self) -> None:
        query = self.search_bar.editor.text().strip()
        if not query or not self._is_query_valid():
            return
        self.record_history(query)

    def record_history(self, query: str) -> None:
        cleaned = query.strip()
        if not cleaned:
            return
        updated = [cleaned, *(item for item in self._history if item != cleaned)][:MAX_SEARCH_HISTORY]
        if updated == self._history:
            return
        self._history = updated
        if self._on_history_changed is not None:
            self._on_history_changed(list(self._history))

    def remove_history(self, query: str) -> None:
        updated = [item for item in self._history if item != query]
        if updated == self._history:
            return
        self._history = updated
        if self._on_history_changed is not None:
            self._on_history_changed(list(self._history))
        if self.popup.isVisible():
            self._refresh_popup(force_open=True)

    def clear_history(self) -> None:
        if not self._history:
            return
        self._history = []
        if self._on_history_changed is not None:
            self._on_history_changed([])
        if self.popup.isVisible():
            self._refresh_popup(force_open=True)

    def hide_popup(self) -> None:
        if self.popup.isVisible():
            self.popup.hide()

    def _on_text_edited(self, _text: str) -> None:
        self._history_timer.start()
        self._pending_force_open = True

    def _on_text_changed(self, _text: str) -> None:
        force_open = self._pending_force_open
        self._pending_force_open = False
        if not self._committing and (force_open or self.popup.isVisible()):
            self._refresh_popup(force_open=force_open)

    def _on_regex_toggled(self, _checked: bool) -> None:
        if self.popup.isVisible():
            self._refresh_popup(force_open=False)

    def _refresh_popup(self, *, force_open: bool) -> None:
        editor = self.search_bar.editor
        items = build_completions(
            editor.text(),
            editor.cursorPosition(),
            self._index,
            self._history,
            regex_mode=self.search_bar.regex_button.isChecked(),
        )
        if not items:
            self.hide_popup()
            return
        if not force_open and not self.popup.isVisible():
            return
        self._populate_list(items)
        self._reposition_popup()
        self.popup.show()

    def _populate_list(self, items: list[CompletionItem]) -> None:
        self.list_widget.clear()
        current_section: str | None = None
        for item in items:
            if item.section != current_section:
                current_section = item.section
                self._add_section_header(current_section)
            self._add_completion_row(item)
        self.list_widget.setCurrentRow(-1)

    def _add_section_header(self, title: str) -> None:
        header_item = QListWidgetItem(self.list_widget)
        header_item.setFlags(Qt.ItemFlag.ItemIsEnabled)
        header_item.setSizeHint(QSize(0, 24))

        container = QWidget(self.list_widget)
        container.setObjectName("completionRowContainer")
        container.setCursor(Qt.CursorShape.PointingHandCursor)
        container.installEventFilter(self)
        layout = QHBoxLayout(container)
        layout.setContentsMargins(10, 4, 8, 2)
        layout.setSpacing(6)

        label = QLabel(tr("MainWindow", title), container)
        label.setObjectName("labelCompletionSection")
        label.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        layout.addWidget(label)
        layout.addStretch(1)

        if title == translation_source("MainWindow", "最近の検索") and self._history:
            clear_btn = QToolButton(container)
            clear_btn.setObjectName("buttonClearSearchHistory")
            clear_btn.setText(tr("MainWindow", "履歴をクリア"))
            clear_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            clear_btn.setAutoRaise(True)
            clear_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            clear_btn.installEventFilter(self)
            layout.addWidget(clear_btn)

        self.list_widget.setItemWidget(header_item, container)

    def _add_completion_row(self, item: CompletionItem) -> None:
        row_item = QListWidgetItem(self.list_widget)
        row_item.setData(Qt.ItemDataRole.UserRole, item)
        row_item.setSizeHint(QSize(0, 28))

        container = QWidget(self.list_widget)
        container.setObjectName("completionRowContainer")
        container.setCursor(Qt.CursorShape.PointingHandCursor)
        container.installEventFilter(self)
        layout = QHBoxLayout(container)
        layout.setContentsMargins(10, 2, 8, 2)
        layout.setSpacing(8)

        label_text = QLabel(item.label, container)
        label_text.setObjectName("labelCompletionText")
        label_text.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        layout.addWidget(label_text)

        if item.detail:
            label_detail = QLabel(tr("MainWindow", item.detail), container)
            label_detail.setObjectName("labelCompletionDetail")
            label_detail.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
            layout.addWidget(label_detail)

        layout.addStretch(1)

        label_badge = QLabel(tr("MainWindow", item.badge), container)
        label_badge.setObjectName("labelCompletionBadge")
        label_badge.setAttribute(Qt.WidgetAttribute.WA_TransparentForMouseEvents, True)
        layout.addWidget(label_badge)

        if item.is_history:
            delete_btn = QToolButton(container)
            delete_btn.setObjectName("buttonDeleteSearchHistory")
            delete_btn.setText("×")
            delete_btn.setToolTip(tr("MainWindow", "この履歴を削除"))
            delete_btn.setFocusPolicy(Qt.FocusPolicy.NoFocus)
            delete_btn.setAutoRaise(True)
            delete_btn.setFixedSize(22, 22)
            delete_btn.setCursor(Qt.CursorShape.PointingHandCursor)
            delete_btn.setProperty("history_query", item.history_query)
            delete_btn.installEventFilter(self)
            layout.addWidget(delete_btn)

        self.list_widget.setItemWidget(row_item, container)

    def _reposition_popup(self) -> None:
        frame = self.search_bar.frame
        width = max(320, frame.width())
        row_heights = 0
        for row in range(self.list_widget.count()):
            row_height = self.list_widget.sizeHintForRow(row)
            if row_height <= 0:
                item = self.list_widget.item(row)
                row_height = item.sizeHint().height() if item is not None else 28
            row_heights += row_height
        list_height = min(320, max(32, row_heights + 4))
        self.list_widget.setFixedHeight(list_height)
        total_height = list_height + 2
        layout = self.popup.layout()
        if layout is not None:
            layout.activate()
        self.popup.setFixedSize(width, total_height)

        below_pos = frame.mapToGlobal(QPoint(0, frame.height() + 2))
        screen = QApplication.screenAt(below_pos) or self.parent_window.screen()
        if screen is not None:
            available = screen.availableGeometry()
            if below_pos.y() + total_height > available.bottom():
                above_pos = frame.mapToGlobal(QPoint(0, -total_height - 2))
                if above_pos.y() >= available.top():
                    below_pos = above_pos
        self.popup.move(below_pos)

    def _selectable_rows(self) -> list[int]:
        return [
            row for row in range(self.list_widget.count())
            if self.list_widget.item(row).flags() & Qt.ItemFlag.ItemIsSelectable
        ]

    def _move_selection(self, step: int) -> None:
        rows = self._selectable_rows()
        if not rows:
            return
        current = self.list_widget.currentRow()
        if current not in rows:
            target = rows[0] if step > 0 else rows[-1]
        else:
            idx = rows.index(current)
            target = rows[(idx + step) % len(rows)]
        self.list_widget.setCurrentRow(target)
        item = self.list_widget.item(target)
        if item is not None:
            self.list_widget.scrollToItem(item)

    def _selected_completion(self, *, fallback_first: bool) -> CompletionItem | None:
        current = self.list_widget.currentItem()
        if current is not None:
            data = current.data(Qt.ItemDataRole.UserRole)
            if isinstance(data, CompletionItem):
                return data
        if fallback_first:
            for row in self._selectable_rows():
                item = self.list_widget.item(row)
                data = item.data(Qt.ItemDataRole.UserRole) if item is not None else None
                if isinstance(data, CompletionItem):
                    return data
        return None

    def _commit_item(self, item: CompletionItem) -> None:
        editor = self.search_bar.editor
        new_query, new_cursor = apply_completion(editor.text(), item)
        self._committing = True
        try:
            editor.setText(new_query)
            editor.setCursorPosition(new_cursor)
        finally:
            self._committing = False
        editor.setFocus()
        if item.is_history:
            self.record_history(item.history_query)
        if item.reopen_after_commit:
            self._refresh_popup(force_open=True)
        else:
            self.hide_popup()

    def eventFilter(self, watched: QObject, event: QEvent) -> bool:
        if isinstance(watched, QToolButton) and watched.objectName() in {
            "buttonDeleteSearchHistory",
            "buttonClearSearchHistory",
        }:
            if event.type() == QEvent.Type.MouseButtonPress and isinstance(event, QMouseEvent):
                if event.button() == Qt.MouseButton.LeftButton:
                    event.accept()
                    if watched.objectName() == "buttonClearSearchHistory":
                        QTimer.singleShot(0, self.clear_history)
                    else:
                        query = watched.property("history_query")
                        if isinstance(query, str) and query:
                            QTimer.singleShot(0, lambda q=query: self.remove_history(q))
                    return True
            if event.type() == QEvent.Type.MouseButtonRelease:
                event.accept()
                return True
            return super().eventFilter(watched, event)

        if watched is self.list_widget.viewport() or (
            isinstance(watched, QWidget) and watched.objectName() == "completionRowContainer"
        ):
            if event.type() == QEvent.Type.MouseButtonPress and isinstance(event, QMouseEvent):
                if event.button() == Qt.MouseButton.LeftButton:
                    viewport_pos = self.list_widget.viewport().mapFromGlobal(event.globalPosition().toPoint())
                    list_item = self.list_widget.itemAt(viewport_pos)
                    data = list_item.data(Qt.ItemDataRole.UserRole) if list_item is not None else None
                    if isinstance(data, CompletionItem):
                        event.accept()
                        QTimer.singleShot(0, lambda ci=data: self._commit_item(ci))
                        return True
            if event.type() == QEvent.Type.MouseButtonRelease and isinstance(event, QMouseEvent):
                if event.button() == Qt.MouseButton.LeftButton:
                    event.accept()
                    return True
            return super().eventFilter(watched, event)

        if self.popup.isVisible():
            if event.type() == QEvent.Type.ApplicationDeactivate:
                self.hide_popup()
            elif event.type() == QEvent.Type.MouseButtonPress and isinstance(event, QMouseEvent):
                global_pos = event.globalPosition().toPoint()
                in_popup = self.popup.rect().contains(self.popup.mapFromGlobal(global_pos))
                in_search_bar = self.search_bar.frame.rect().contains(
                    self.search_bar.frame.mapFromGlobal(global_pos)
                )
                if not in_popup and not in_search_bar:
                    self.hide_popup()
                    self.record_current_query()

        if watched is self.parent_window:
            if event.type() in {
                QEvent.Type.Move,
                QEvent.Type.Resize,
                QEvent.Type.Hide,
                QEvent.Type.WindowDeactivate,
            }:
                self.hide_popup()
            return super().eventFilter(watched, event)

        if watched is not self.search_bar.editor:
            return super().eventFilter(watched, event)

        event_type = event.type()
        if event_type == QEvent.Type.FocusIn:
            if not self.search_bar.editor.text().strip():
                self._refresh_popup(force_open=True)
        elif event_type == QEvent.Type.MouseButtonPress:
            if self.search_bar.editor.hasFocus() and not self.popup.isVisible():
                self._refresh_popup(force_open=True)
        elif event_type == QEvent.Type.FocusOut:
            self.hide_popup()
            self.record_current_query()
        elif event_type == QEvent.Type.KeyPress and isinstance(event, QKeyEvent):
            if event.key() == Qt.Key.Key_Space and (event.modifiers() & Qt.KeyboardModifier.ControlModifier):
                self._refresh_popup(force_open=True)
                return True
            if event.key() == Qt.Key.Key_Down:
                if not self.popup.isVisible():
                    self._refresh_popup(force_open=True)
                else:
                    self._move_selection(1)
                return True
            if event.key() == Qt.Key.Key_Up and self.popup.isVisible():
                self._move_selection(-1)
                return True
            if event.key() == Qt.Key.Key_Tab and self.popup.isVisible():
                item = self._selected_completion(fallback_first=True)
                if item is not None:
                    self._commit_item(item)
                    return True
            if event.key() in {Qt.Key.Key_Return, Qt.Key.Key_Enter}:
                if self.popup.isVisible():
                    item = self._selected_completion(fallback_first=False)
                    if item is not None:
                        self._commit_item(item)
                        return True
                    self.hide_popup()
                self.record_current_query()
                return False
            if event.key() == Qt.Key.Key_Escape and self.popup.isVisible():
                self.hide_popup()
                return True
        return super().eventFilter(watched, event)
