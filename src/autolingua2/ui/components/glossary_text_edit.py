"""Source text editor with double-underline rendering for glossary matches."""
from __future__ import annotations

from collections.abc import Sequence
from typing import cast

from PySide6.QtCore import QEvent, QPoint, Qt, Signal
from PySide6.QtGui import QAction, QColor, QContextMenuEvent, QMouseEvent, QPainter, QPaintEvent, QPen
from PySide6.QtWidgets import QPlainTextEdit, QToolTip, QWidget

from autolingua2.ir.glossary_match import GlossaryMatch
from autolingua2.ui.resources.i18n import tr


class GlossaryTextEdit(QPlainTextEdit):
    """QPlainTextEdit that draws double underlines under matched glossary terms."""

    term_clicked = Signal(str)
    add_term_requested = Signal(str)

    def __init__(self, parent: QWidget | None = None) -> None:
        super().__init__(parent)
        self._underline_color = QColor("#38bdf8")
        self._matches: tuple[GlossaryMatch, ...] = ()
        self._spans: list[tuple[int, int, GlossaryMatch]] = []
        self._pressed_term_id: str | None = None
        self.viewport().setMouseTracking(True)

    def set_underline_color(self, color: QColor) -> None:
        self._underline_color = QColor(color)
        self.viewport().update()

    def set_glossary_matches(self, matches: Sequence[GlossaryMatch]) -> None:
        self._matches = tuple(matches)
        text = self.toPlainText()
        if not self._matches or not text:
            self._spans = []
            self.viewport().update()
            return

        offsets = [0]
        for char in text:
            offsets.append(offsets[-1] + (2 if ord(char) > 0xFFFF else 1))
        limit = len(text)
        spans: list[tuple[int, int, GlossaryMatch]] = []
        for match in self._matches:
            start = max(0, min(limit, match.start))
            end = max(0, min(limit, match.end))
            if start < end:
                spans.append((offsets[start], offsets[end], match))
        self._spans = spans
        self.viewport().update()

    def _match_at_pos(self, pos: QPoint) -> GlossaryMatch | None:
        if not self._spans:
            return None
        cursor = self.cursorForPosition(pos)
        qt_pos = cursor.position()
        for start, end, match in self._spans:
            if start <= qt_pos < end:
                return match
        return None

    @staticmethod
    def _format_tooltip(match: GlossaryMatch) -> str:
        term = match.term
        lines = [f"{match.matched_text} → {term.translation} ({term.part_of_speech})"]
        if term.memo.strip():
            lines.append(term.memo.strip())
        return "\n".join(lines)

    def paintEvent(self, event: QPaintEvent) -> None:
        super().paintEvent(event)
        if not self._spans:
            return

        painter = QPainter(self.viewport())
        painter.setPen(QPen(self._underline_color, 1))
        content_offset = self.contentOffset()
        viewport_height = self.viewport().height()

        block = self.firstVisibleBlock()
        while block.isValid():
            geometry = self.blockBoundingGeometry(block).translated(content_offset)
            block_top = geometry.top()
            if block_top > viewport_height:
                break
            if geometry.bottom() >= 0:
                block_start = block.position()
                block_end = block_start + block.length()
                layout = block.layout()
                if layout is not None:
                    for span_start, span_end, _ in self._spans:
                        if span_end <= block_start or span_start >= block_end:
                            continue
                        rel_start = max(0, span_start - block_start)
                        rel_end = min(block.length() - 1, span_end - block_start)
                        if rel_start >= rel_end:
                            continue
                        for line_idx in range(layout.lineCount()):
                            line = layout.lineAt(line_idx)
                            line_start = line.textStart()
                            line_end = line_start + line.textLength()
                            seg_start = max(rel_start, line_start)
                            seg_end = min(rel_end, line_end)
                            if seg_start >= seg_end:
                                continue
                            x1 = cast(tuple[float, int], line.cursorToX(seg_start))[0] + content_offset.x()
                            x2 = cast(tuple[float, int], line.cursorToX(seg_end))[0] + content_offset.x()
                            if x2 <= x1:
                                continue
                            line_bottom = int(block_top + line.y() + line.height()) - 1
                            baseline_y = block_top + line.y() + line.ascent()
                            y1 = min(int(baseline_y + 2), line_bottom)
                            y2 = min(y1 + 2, line_bottom)
                            painter.drawLine(int(x1), y1, int(x2), y1)
                            if y2 > y1:
                                painter.drawLine(int(x1), y2, int(x2), y2)
            block = block.next()
        painter.end()

    def viewportEvent(self, event: QEvent) -> bool:
        if event.type() == QEvent.Type.ToolTip:
            pos = event.pos()  # type: ignore[attr-defined]
            match = self._match_at_pos(pos)
            if match is not None:
                global_pos = event.globalPos()  # type: ignore[attr-defined]
                QToolTip.showText(global_pos, self._format_tooltip(match), self.viewport())
            else:
                QToolTip.hideText()
            return True
        return super().viewportEvent(event)

    def mouseMoveEvent(self, event: QMouseEvent) -> None:
        match = self._match_at_pos(event.pos())
        self.viewport().setCursor(
            Qt.CursorShape.PointingHandCursor if match is not None else Qt.CursorShape.IBeamCursor
        )
        super().mouseMoveEvent(event)

    def mousePressEvent(self, event: QMouseEvent) -> None:
        if event.button() == Qt.MouseButton.LeftButton:
            match = self._match_at_pos(event.pos())
            self._pressed_term_id = match.term.id if match is not None else None
        else:
            self._pressed_term_id = None
        super().mousePressEvent(event)

    def mouseReleaseEvent(self, event: QMouseEvent) -> None:
        pressed_id = self._pressed_term_id
        self._pressed_term_id = None
        super().mouseReleaseEvent(event)
        if (
            event.button() == Qt.MouseButton.LeftButton
            and pressed_id is not None
            and not self.textCursor().hasSelection()
        ):
            match = self._match_at_pos(event.pos())
            if match is not None and match.term.id == pressed_id:
                self.term_clicked.emit(pressed_id)

    def contextMenuEvent(self, event: QContextMenuEvent) -> None:
        menu = self.createStandardContextMenu()
        selected = self.textCursor().selectedText().replace("\u2029", "\n").strip()
        if selected:
            menu.addSeparator()
            action = QAction(tr("MainWindow", "用語集に追加…"), menu)
            action.triggered.connect(lambda: self.add_term_requested.emit(selected))
            menu.addAction(action)
        menu.exec(event.globalPos())
