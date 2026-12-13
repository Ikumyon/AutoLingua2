"""Default text presentation and generic tag/color highlighting across formats."""
from __future__ import annotations

import re
from collections.abc import Callable

from PySide6.QtGui import QColor, QFont, QSyntaxHighlighter, QTextCharFormat, QTextDocument

from autolingua2.plugins.api import GameTextPresentation, NewlineCodec


DEFAULT_COLOR_TAGS: dict[str, str] = {
    "W": "#ffffff",
    "B": "#3b82f6",
    "G": "#22c55e",
    "R": "#ef4444",
    "b": "#9ca3af",
    "g": "#b0b0b0",
    "Y": "#eab308",
    "M": "#06b6d4",
    "T": "#14b8a6",
    "O": "#f97316",
    "l": "#84cc16",
    "J": "#10b981",
    "P": "#a855f7",
    "V": "#ec4899",
}

GENERIC_BADGE_PATTERNS: tuple[tuple[re.Pattern[str], str], ...] = (
    (re.compile(r"\[[^\]]+\]"), "#f43f5e"),
    (re.compile(r"\$[^$\s]+\$"), "#38bdf8"),
    (re.compile(r"£[^£\s]+£"), "#fbbf24"),
    (re.compile(r"§[a-zA-Z0-9!]"), "#e2e8f0"),
    (re.compile(r"\{[^{}\s]+\}"), "#38bdf8"),
    (re.compile(r"%(?:\([^)]+\))?[#0\- +]?\d*(?:\.\d+)?[sdifuxX]"), "#a855f7"),
)


def expand_literal_newlines(text: str) -> str:
    return text.replace(r"\n", "\n")


def collapse_literal_newlines(text: str) -> str:
    return text.replace("\r\n", "\n").replace("\n", r"\n")


DEFAULT_NEWLINE_CODEC = NewlineCodec(expand_literal_newlines, collapse_literal_newlines)


def default_text_presentation() -> GameTextPresentation:
    """Fallback text presentation used when a parser plugin provides none."""
    return GameTextPresentation(
        newline_codec=DEFAULT_NEWLINE_CODEC,
        highlight_tags=True,
        apply_colors=True,
    )


class GenericTagHighlighter(QSyntaxHighlighter):
    """Highlights common placeholder/control tags and Paradox-style color scopes."""

    def __init__(
        self,
        document: QTextDocument,
        highlight_tags: Callable[[], bool],
        apply_colors: Callable[[], bool],
    ) -> None:
        super().__init__(document)
        self._highlight_tags = highlight_tags
        self._apply_colors = apply_colors
        self._states: list[tuple[str, ...]] = [()]
        self._state_ids: dict[tuple[str, ...], int] = {(): 0}

    def highlightBlock(self, text: str) -> None:
        offsets = [0]
        for char in text:
            offsets.append(offsets[-1] + (2 if ord(char) > 0xFFFF else 1))

        def paint(start: int, end: int, color: str, badge: bool = False) -> None:
            if start >= end:
                return
            fmt = QTextCharFormat()
            fmt.setForeground(QColor(color))
            if badge:
                background = QColor(color)
                background.setAlpha(55)
                fmt.setBackground(background)
                fmt.setFontWeight(QFont.Weight.Medium)
            self.setFormat(offsets[start], offsets[end] - offsets[start], fmt)

        previous = self.previousBlockState()
        stack = list(self._states[previous]) if 0 <= previous < len(self._states) else []
        start = 0
        for match in re.finditer(r"§([a-zA-Z0-9!])", text):
            if stack and self._apply_colors():
                paint(start, match.start(), DEFAULT_COLOR_TAGS[stack[-1]])
            code = match.group(1)
            if code == "!":
                if stack:
                    stack.pop()
            elif code in DEFAULT_COLOR_TAGS:
                stack.append(code)
            start = match.end()
        if stack and self._apply_colors():
            paint(start, len(text), DEFAULT_COLOR_TAGS[stack[-1]])
        state = tuple(stack)
        state_id = self._state_ids.get(state)
        if state_id is None:
            state_id = len(self._states)
            self._states.append(state)
            self._state_ids[state] = state_id
        self.setCurrentBlockState(state_id)
        if self._highlight_tags():
            for pattern, color in GENERIC_BADGE_PATTERNS:
                for match in pattern.finditer(text):
                    paint(match.start(), match.end(), color, True)
