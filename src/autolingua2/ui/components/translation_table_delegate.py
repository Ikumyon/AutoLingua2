from __future__ import annotations

from typing import Any, Callable, cast
from PySide6.QtCore import (
    QAbstractItemModel,
    QEvent,
    QModelIndex,
    QObject,
    QPersistentModelIndex,
    QPointF,
    QRect,
    QRectF,
    QSignalBlocker,
    QSize,
    Qt,
    QTimer,
    Signal,
)
from PySide6.QtGui import (
    QAbstractTextDocumentLayout,
    QColor,
    QFont,
    QIcon,
    QKeyEvent,
    QMouseEvent,
    QPainter,
    QPainterPath,
    QPalette,
    QPen,
    QSyntaxHighlighter,
    QTextDocument,
    QTextOption,
)
from PySide6.QtWidgets import (
    QAbstractItemDelegate,
    QAbstractItemView,
    QComboBox,
    QPlainTextEdit,
    QStyle,
    QStyleOptionViewItem,
    QStyledItemDelegate,
    QWidget,
)

from autolingua2.ir import TranslationUnit, UnitState
from autolingua2.ir.workspace import UnitView, WorkspaceUnit
from autolingua2.ui.resources.i18n import tr
from autolingua2.ui.status_catalog import UNIT_STATUS_SPECS

def _index_unit(index: QModelIndex | QPersistentModelIndex) -> UnitView:
    unit = index.data(Qt.ItemDataRole.UserRole)
    if not isinstance(unit, (TranslationUnit, WorkspaceUnit)):
        raise ValueError("編集対象の翻訳行がありません。")
    return unit


def _opt_rect(option: QStyleOptionViewItem) -> QRect:
    return cast(QRect, getattr(option, "rect"))


def _opt_palette(option: QStyleOptionViewItem) -> QPalette:
    return cast(QPalette, getattr(option, "palette"))


def _opt_state(option: QStyleOptionViewItem) -> int:
    state = cast(Any, getattr(option, "state", 0))
    return int(getattr(state, "value", state))


def _opt_font(option: QStyleOptionViewItem) -> QFont:
    return cast(QFont, getattr(option, "font"))


class StatusComboBoxDelegate(QStyledItemDelegate):
    """状態（ステータス）列用のDelegate。
    通常時はコンボボックスの見た目をペイントし、クリック時に本物のQComboBoxを展開する。
    """

    status_changed = Signal(object, object)
    editing_started = Signal(object)
    editing_finished = Signal(object)

    def __init__(self, icon_getter: Callable[[str], QIcon], parent: QObject | None = None) -> None:
        super().__init__(parent)
        self.icon_getter = icon_getter
        self._editor_units: dict[QWidget, UnitView] = {}

    @property
    def has_editor(self) -> bool:
        return bool(self._editor_units)

    def _get_status_options(self) -> list[tuple[str, UnitState, str]]:
        return [
            (tr("MainWindow", spec.label), spec.state, spec.icon_name)
            for spec in UNIT_STATUS_SPECS
        ]

    COMBO_HEIGHT = 28
    COMBO_MARGIN_X = 6

    def _combo_rect(self, option_rect: QRect) -> QRect:
        y = option_rect.top() + max(0, (option_rect.height() - self.COMBO_HEIGHT) // 2)
        return QRect(
            option_rect.left() + self.COMBO_MARGIN_X,
            y,
            max(0, option_rect.width() - self.COMBO_MARGIN_X * 2),
            self.COMBO_HEIGHT,
        )

    def paint(self, painter: QPainter, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> None:
        painter.save()
        opt_rect = _opt_rect(option)
        palette = _opt_palette(option)
        rect = self._combo_rect(opt_rect)

        # コンボボックス外枠と背景の描画
        painter.setPen(palette.mid().color())
        painter.setBrush(palette.button())
        painter.drawRoundedRect(rect, 4, 4)

        # アイコン描画
        icon_data = index.data(Qt.ItemDataRole.DecorationRole)
        text_left = rect.left() + 8
        if isinstance(icon_data, QIcon):
            icon_rect = QRect(rect.left() + 6, rect.top() + (rect.height() - 14) // 2, 14, 14)
            icon_data.paint(painter, icon_rect, Qt.AlignmentFlag.AlignCenter)
            text_left += 18

        # ドロップダウン矢印（繊細な∨シェブロン）
        arrow_x = rect.right() - 14
        arrow_y = rect.top() + (rect.height() - 4) // 2
        painter.setPen(QPen(palette.text().color(), 1.5))
        painter.drawLine(arrow_x - 4, arrow_y, arrow_x, arrow_y + 4)
        painter.drawLine(arrow_x, arrow_y + 4, arrow_x + 4, arrow_y)

        # テキスト描画
        text_right = arrow_x - 6
        text_rect = QRect(text_left, rect.top(), max(0, text_right - text_left), rect.height())
        raw_text = index.data(Qt.ItemDataRole.DisplayRole)
        display_text = str(raw_text) if raw_text is not None else ""
        painter.setPen(palette.text().color())
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter, display_text)

        painter.restore()

    def updateEditorGeometry(self, editor: QWidget, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> None:
        opt_rect = _opt_rect(option)
        editor.setGeometry(self._combo_rect(opt_rect))

    def createEditor(self, parent: QWidget, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> QWidget:
        combo = QComboBox(parent)
        unit = _index_unit(index)
        self._editor_units[combo] = unit
        self.editing_started.emit(unit)
        combo.setFocusPolicy(Qt.FocusPolicy.StrongFocus)
        combo.setStyleSheet(
            "QComboBox { border: 1px solid palette(mid); border-radius: 4px; padding: 2px 6px; } "
            "QComboBox::drop-down { border: none; }"
        )

        for label, val, icon_name in self._get_status_options():
            combo.addItem(self.icon_getter(icon_name), label, val)

        # クリック時に即座に閉じてしまわないよう、少し遅延させてドロップダウンを確実に開く
        QTimer.singleShot(0, combo.showPopup)

        # 項目が選択されたらコミットしてエディタを閉じる
        combo.activated.connect(lambda _: self._commit_and_close(combo))
        return combo

    def _commit_and_close(self, combo: QComboBox) -> None:
        self.commitData.emit(combo)
        self.closeEditor.emit(combo)

    def setEditorData(self, editor: QWidget, index: QModelIndex | QPersistentModelIndex) -> None:
        if not isinstance(editor, QComboBox):
            return
        unit = self._editor_units.get(editor)
        if unit is None:
            raise ValueError("状態を編集する翻訳行がありません。")

        current_val: UnitState
        if unit.hidden:
            current_val = UnitState.HIDDEN
        elif unit.locked:
            current_val = UnitState.LOCKED
        else:
            current_val = unit.state

        idx = editor.findData(current_val)
        if idx >= 0:
            editor.setCurrentIndex(idx)

    def setModelData(self, editor: QWidget, model: QAbstractItemModel, index: QModelIndex | QPersistentModelIndex) -> None:
        if not isinstance(editor, QComboBox):
            return
        data = editor.currentData()
        unit = self._editor_units.get(editor)
        if unit is None:
            raise ValueError("状態を編集する翻訳行がありません。")
        self.status_changed.emit(unit, data)

    def eventFilter(self, editor: QObject, event: QEvent) -> bool:
        if (isinstance(editor, QPlainTextEdit)
                and event.type() == QEvent.Type.KeyPress
                and isinstance(event, QKeyEvent)
                and event.key() == Qt.Key.Key_Escape):
            layout = editor.textCursor().block().layout()
            if layout is not None and bool(layout.preeditAreaText()):
                return False
        return super().eventFilter(editor, event)

    def destroyEditor(self, editor: QWidget, index: QModelIndex | QPersistentModelIndex) -> None:
        unit = self._editor_units.pop(editor, None)
        super().destroyEditor(editor, index)
        if unit is not None:
            self.editing_finished.emit(unit)

    def sizeHint(self, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> QSize:
        return QSize(140, 36)


class ActionButtonDelegate(QStyledItemDelegate):
    """操作列用のDelegate。
    スプリットボタンの見た目をペイントし、
    左側クリックで選択中モデル翻訳、右側（chevron-down）クリックで登録全モデル翻訳を発火する。
    """

    action_clicked = Signal(int)  # row: int (選択されたAIモデル)
    action_all_models_clicked = Signal(int)  # row: int (登録された全モデル)

    BUTTON_WIDTH = 88
    BUTTON_HEIGHT = 28
    MENU_WIDTH = 22

    def __init__(self, icon_getter: Callable[[str], QIcon], parent: QObject | None = None) -> None:
        super().__init__(parent)
        self.icon_getter = icon_getter
        self._pressed_row: int = -1
        self._pressed_part: str = ""
        self._hovered_row: int = -1
        self._hovered_part: str = ""

    def clear_hover(self) -> None:
        if self._hovered_row == -1 and not self._hovered_part:
            return
        self._hovered_row = -1
        self._hovered_part = ""
        self._update_cursor(False)
        self._repaint_parent()

    def _repaint_parent(self) -> None:
        parent = self.parent()
        if isinstance(parent, QAbstractItemView):
            viewport = parent.viewport()
            if viewport is not None:
                viewport.update()

    def _update_cursor(self, pointing: bool) -> None:
        parent = self.parent()
        if isinstance(parent, QAbstractItemView):
            viewport = parent.viewport()
            if viewport is not None:
                if pointing:
                    viewport.setCursor(Qt.CursorShape.PointingHandCursor)
                else:
                    viewport.unsetCursor()

    def _button_rect(self, option_rect: QRect) -> QRect:
        x = option_rect.left() + max(0, (option_rect.width() - self.BUTTON_WIDTH) // 2)
        y = option_rect.top() + max(0, (option_rect.height() - self.BUTTON_HEIGHT) // 2)
        return QRect(x, y, self.BUTTON_WIDTH, self.BUTTON_HEIGHT)

    def _main_rect(self, btn_rect: QRect) -> QRect:
        return QRect(btn_rect.left(), btn_rect.top(), btn_rect.width() - self.MENU_WIDTH, btn_rect.height())

    def _menu_rect(self, btn_rect: QRect) -> QRect:
        return QRect(btn_rect.right() - self.MENU_WIDTH + 1, btn_rect.top(), self.MENU_WIDTH, btn_rect.height())

    def paint(self, painter: QPainter, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> None:
        painter.save()
        painter.setRenderHint(QPainter.RenderHint.Antialiasing)
        opt_rect = _opt_rect(option)
        palette = _opt_palette(option)
        state = _opt_state(option)
        enabled = bool(state & QStyle.StateFlag.State_Enabled.value)
        is_dark = palette.window().color().lightness() < 128

        btn_rect = self._button_rect(opt_rect)
        main_rect = self._main_rect(btn_rect)
        menu_rect = self._menu_rect(btn_rect)

        is_row_pressed = enabled and index.row() == self._pressed_row
        is_main_pressed = is_row_pressed and self._pressed_part == "main"
        is_menu_pressed = is_row_pressed and self._pressed_part == "menu"
        is_row_hovered = enabled and index.row() == self._hovered_row
        is_main_hovered = is_row_hovered and self._hovered_part == "main"
        is_menu_hovered = is_row_hovered and self._hovered_part == "menu"

        if enabled:
            if is_dark:
                bg_color = QColor("#243b6b")
                hover_color = QColor("#314f8f")
                press_color = QColor("#1b2e56")
                border_color = QColor("#60a5fa")
                sep_color = QColor(96, 165, 250, 120)
                fg_color = QColor("#eff6ff")
                shadow_color = QColor(0, 0, 0, 90)
            else:
                bg_color = QColor("#eff6ff")
                hover_color = QColor("#dbeafe")
                press_color = QColor("#bfdbfe")
                border_color = QColor("#2563eb")
                sep_color = QColor(37, 99, 235, 95)
                fg_color = QColor("#1d4ed8")
                shadow_color = QColor(37, 99, 235, 35)
        else:
            if is_dark:
                bg_color = QColor("#232433")
                hover_color = bg_color
                press_color = bg_color
                border_color = QColor("#3e4054")
                sep_color = QColor("#3e4054")
                fg_color = QColor("#6c7086")
                shadow_color = QColor(0, 0, 0, 0)
            else:
                bg_color = QColor("#f3f4f6")
                hover_color = bg_color
                press_color = bg_color
                border_color = QColor("#d1d5db")
                sep_color = QColor("#d1d5db")
                fg_color = QColor("#9ca3af")
                shadow_color = QColor(0, 0, 0, 0)

        # 下部シャドウでボタンの立体感を表現
        if enabled:
            painter.setPen(Qt.PenStyle.NoPen)
            painter.setBrush(shadow_color)
            painter.drawRoundedRect(QRectF(btn_rect).adjusted(0, 1.5, 0, 1.5), 6, 6)

        # 角丸ボタン領域にクリップしてベース色とホバー/プレス領域を描画
        clip_path = QPainterPath()
        clip_path.addRoundedRect(QRectF(btn_rect), 6, 6)
        painter.save()
        painter.setClipPath(clip_path)
        painter.fillRect(btn_rect, bg_color)

        if is_main_pressed:
            painter.fillRect(main_rect, press_color)
        elif is_main_hovered:
            painter.fillRect(main_rect, hover_color)

        if is_menu_pressed:
            painter.fillRect(menu_rect, press_color)
        elif is_menu_hovered:
            painter.fillRect(menu_rect, hover_color)
        painter.restore()

        # 外枠
        painter.setPen(QPen(border_color, 1.2))
        painter.setBrush(Qt.BrushStyle.NoBrush)
        painter.drawRoundedRect(QRectF(btn_rect).adjusted(0.6, 0.6, -0.6, -0.6), 6, 6)

        # スプリット区切り線
        sep_x = main_rect.right()
        painter.setPen(QPen(sep_color, 1.0))
        painter.drawLine(sep_x, btn_rect.top() + 4, sep_x, btn_rect.bottom() - 4)

        # 左側（メイン部）: アイコン + テキスト
        icon = self.icon_getter("robot-edit")
        icon_rect = QRect(main_rect.left() + 6, main_rect.top() + (main_rect.height() - 14) // 2, 14, 14)
        painter.save()
        if not enabled:
            painter.setOpacity(0.45)
        icon.paint(painter, icon_rect, Qt.AlignmentFlag.AlignCenter)
        painter.restore()

        font = painter.font()
        font.setWeight(QFont.Weight.DemiBold)
        painter.setFont(font)
        text_rect = QRect(main_rect.left() + 21, main_rect.top(), main_rect.width() - 23, main_rect.height())
        painter.setPen(fg_color)
        painter.drawText(text_rect, Qt.AlignmentFlag.AlignCenter, tr("MainWindow", "翻訳"))

        # 右側（メニュー部）: 視認性の高いシェブロン
        cx = menu_rect.center().x()
        cy = menu_rect.center().y()
        chevron_pen = QPen(fg_color, 1.6, Qt.PenStyle.SolidLine, Qt.PenCapStyle.RoundCap, Qt.PenJoinStyle.RoundJoin)
        painter.setPen(chevron_pen)
        painter.drawLine(QPointF(cx - 3.5, cy - 1.5), QPointF(cx, cy + 2.0))
        painter.drawLine(QPointF(cx, cy + 2.0), QPointF(cx + 3.5, cy - 1.5))

        painter.restore()

    def editorEvent(self, event: QEvent, model: QAbstractItemModel, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> bool:
        if not isinstance(event, QMouseEvent):
            return False

        enabled = bool(_opt_state(option) & QStyle.StateFlag.State_Enabled.value)
        opt_rect = _opt_rect(option)
        btn_rect = self._button_rect(opt_rect)
        main_rect = self._main_rect(btn_rect)
        menu_rect = self._menu_rect(btn_rect)
        pos = event.position().toPoint()

        if event.type() == QEvent.Type.MouseMove:
            if not enabled:
                self.clear_hover()
                return False
            new_part = "main" if main_rect.contains(pos) else ("menu" if menu_rect.contains(pos) else "")
            new_row = index.row() if new_part else -1
            if new_row != self._hovered_row or new_part != self._hovered_part:
                self._hovered_row = new_row
                self._hovered_part = new_part
                self._update_cursor(bool(new_part))
                self._repaint_parent()
            return False

        if not enabled:
            return False

        if event.type() == QEvent.Type.MouseButtonPress and event.button() == Qt.MouseButton.LeftButton:
            if main_rect.contains(pos):
                self._pressed_row = index.row()
                self._pressed_part = "main"
                self._repaint_parent()
                return True
            elif menu_rect.contains(pos):
                self._pressed_row = index.row()
                self._pressed_part = "menu"
                self._repaint_parent()
                return True

        elif event.type() == QEvent.Type.MouseButtonRelease and event.button() == Qt.MouseButton.LeftButton:
            if self._pressed_row == index.row():
                part = self._pressed_part
                self._pressed_row = -1
                self._pressed_part = ""
                self._repaint_parent()
                if part == "main" and main_rect.contains(pos):
                    self.action_clicked.emit(index.row())
                    return True
                elif part == "menu" and menu_rect.contains(pos):
                    self.action_all_models_clicked.emit(index.row())
                    return True

        return False

    def sizeHint(self, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> QSize:
        return QSize(self.BUTTON_WIDTH + 16, self.BUTTON_HEIGHT + 12)


class MultiLineTextDelegate(QStyledItemDelegate):
    """訳文列用の複数行テキストDelegate。
    通常時は折り返しまたは1行省略テキストを描画し、編集時はQPlainTextEditを起動する。
    """

    text_edited = Signal(object, str)
    text_committed = Signal(object, str)
    editing_started = Signal(object)
    editing_finished = Signal(object)

    def __init__(self, parent: QObject | None = None, *, wrap_text: bool = True) -> None:
        super().__init__(parent)
        self._editor_units: dict[QWidget, UnitView] = {}
        self._initialized_editors: set[QWidget] = set()
        self._highlighter_builder: Callable[[QTextDocument], QSyntaxHighlighter | None] | None = None
        self._render_doc = QTextDocument(self)
        self._render_doc.setDocumentMargin(0)
        self._render_highlighter: QSyntaxHighlighter | None = None
        self._editor_highlighters: dict[QWidget, QSyntaxHighlighter] = {}
        self.wrap_text = wrap_text

    def set_highlighter_builder(
        self,
        builder: Callable[[QTextDocument], QSyntaxHighlighter | None] | None,
    ) -> None:
        if self._render_highlighter is not None:
            self._render_highlighter.setDocument(None)
            self._render_highlighter.deleteLater()
            self._render_highlighter = None
        for highlighter in self._editor_highlighters.values():
            highlighter.setDocument(None)
            highlighter.deleteLater()
        self._editor_highlighters.clear()
        self._highlighter_builder = builder
        if builder is not None:
            self._render_highlighter = builder(self._render_doc)
            for editor in self._editor_units:
                if isinstance(editor, QPlainTextEdit) and editor.document() is not None:
                    hl = builder(editor.document())
                    if hl is not None:
                        self._editor_highlighters[editor] = hl

    def rehighlight(self) -> None:
        if self._render_highlighter is not None:
            self._render_highlighter.rehighlight()
        for highlighter in self._editor_highlighters.values():
            highlighter.rehighlight()

    def set_wrap_text(self, enabled: bool) -> None:
        self.wrap_text = enabled

    def cancel_edit(self, unit: UnitView) -> None:
        for editor, edited_unit in list(self._editor_units.items()):
            if edited_unit is unit:
                self.closeEditor.emit(editor, QAbstractItemDelegate.EndEditHint.RevertModelCache)

    @property
    def has_editor(self) -> bool:
        return bool(self._editor_units)

    def paint(self, painter: QPainter, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> None:
        painter.save()
        opt_rect = _opt_rect(option)
        palette = _opt_palette(option)
        state = _opt_state(option)

        is_selected = bool(state & QStyle.StateFlag.State_Selected.value)
        if is_selected:
            painter.fillRect(opt_rect, palette.highlight())
            painter.setPen(palette.highlightedText().color())
        else:
            painter.setPen(palette.text().color())

        raw_text = index.data(Qt.ItemDataRole.DisplayRole)
        display_text = str(raw_text) if raw_text is not None else ""
        padding_rect = opt_rect.adjusted(6, 4, -6, -4)
        if self._render_highlighter is not None and display_text:
            self._render_doc.setDefaultFont(_opt_font(option))
            text_option = self._render_doc.defaultTextOption()
            if self.wrap_text:
                text_option.setWrapMode(QTextOption.WrapMode.WrapAtWordBoundaryOrAnywhere)
                render_text = display_text
                text_width = max(1.0, float(padding_rect.width()))
            else:
                text_option.setWrapMode(QTextOption.WrapMode.NoWrap)
                single_line = " ".join(display_text.splitlines())
                render_text = painter.fontMetrics().elidedText(
                    single_line,
                    Qt.TextElideMode.ElideRight,
                    max(0, padding_rect.width()),
                )
                text_width = -1.0
            self._render_doc.setDefaultTextOption(text_option)
            self._render_doc.setTextWidth(text_width)
            self._render_doc.setPlainText(render_text)
            ctx = QAbstractTextDocumentLayout.PaintContext()
            ctx_palette = QPalette(palette)
            ctx_palette.setColor(
                QPalette.ColorRole.Text,
                palette.highlightedText().color() if is_selected else palette.text().color(),
            )
            setattr(ctx, "palette", ctx_palette)
            doc_height = self._render_doc.size().height()
            y_offset = max(0.0, (padding_rect.height() - doc_height) / 2.0)
            painter.setClipRect(padding_rect)
            painter.translate(padding_rect.left(), padding_rect.top() + y_offset)
            doc_layout = self._render_doc.documentLayout()
            if doc_layout is not None:
                doc_layout.draw(painter, ctx)
        elif self.wrap_text:
            painter.drawText(
                padding_rect,
                Qt.TextFlag.TextWordWrap | Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                display_text,
            )
        else:
            single_line = " ".join(display_text.splitlines()) if display_text else ""
            elided = painter.fontMetrics().elidedText(
                single_line,
                Qt.TextElideMode.ElideRight,
                max(0, padding_rect.width()),
            )
            painter.drawText(
                padding_rect,
                Qt.TextFlag.TextSingleLine | Qt.AlignmentFlag.AlignLeft | Qt.AlignmentFlag.AlignVCenter,
                elided,
            )
        painter.restore()

    def createEditor(self, parent: QWidget, option: QStyleOptionViewItem, index: QModelIndex | QPersistentModelIndex) -> QWidget:
        edit = QPlainTextEdit(parent)
        unit = _index_unit(index)
        self._editor_units[edit] = unit
        edit.textChanged.connect(lambda: self.text_edited.emit(unit, edit.toPlainText()))
        self.editing_started.emit(unit)
        edit.setLineWrapMode(QPlainTextEdit.LineWrapMode.WidgetWidth)
        edit.setHorizontalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAlwaysOff)
        edit.setVerticalScrollBarPolicy(Qt.ScrollBarPolicy.ScrollBarAsNeeded)
        edit.setStyleSheet("QPlainTextEdit { border: 1px solid palette(highlight); background: palette(base); padding: 2px 4px; }")
        if self._highlighter_builder is not None and edit.document() is not None:
            hl = self._highlighter_builder(edit.document())
            if hl is not None:
                self._editor_highlighters[edit] = hl
        return edit

    def setEditorData(self, editor: QWidget, index: QModelIndex | QPersistentModelIndex) -> None:
        if isinstance(editor, QPlainTextEdit):
            if editor in self._initialized_editors:
                return
            text = index.data(Qt.ItemDataRole.DisplayRole) or ""
            with QSignalBlocker(editor):
                editor.setPlainText(text)
            self._initialized_editors.add(editor)

    def setModelData(self, editor: QWidget, model: QAbstractItemModel, index: QModelIndex | QPersistentModelIndex) -> None:
        if isinstance(editor, QPlainTextEdit):
            new_text = editor.toPlainText()
            unit = self._editor_units.get(editor)
            if unit is None:
                raise ValueError("訳文を編集する翻訳行がありません。")
            self.text_committed.emit(unit, new_text)

    def eventFilter(self, editor: QObject, event: QEvent) -> bool:
        if (isinstance(editor, QPlainTextEdit)
                and event.type() == QEvent.Type.KeyPress
                and isinstance(event, QKeyEvent)
                and event.key() == Qt.Key.Key_Escape):
            layout = editor.textCursor().block().layout()
            if layout is not None and bool(layout.preeditAreaText()):
                return False
        return super().eventFilter(editor, event)

    def destroyEditor(self, editor: QWidget, index: QModelIndex | QPersistentModelIndex) -> None:
        self._initialized_editors.discard(editor)
        hl = self._editor_highlighters.pop(editor, None)
        if hl is not None:
            hl.setDocument(None)
            hl.deleteLater()
        unit = self._editor_units.pop(editor, None)
        super().destroyEditor(editor, index)
        if unit is not None:
            self.editing_finished.emit(unit)
