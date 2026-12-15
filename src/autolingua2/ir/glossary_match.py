"""Pure matching helpers for highlighting glossary terms in source text."""
from __future__ import annotations

from collections.abc import Sequence
from dataclasses import dataclass
import re

from autolingua2.ir.glossary import DirectedTerm


@dataclass(frozen=True, slots=True)
class GlossaryMatch:
    start: int
    end: int
    matched_text: str
    term: DirectedTerm


def _is_ascii_word_char(char: str) -> bool:
    return char.isascii() and (char.isalnum() or char == "_")


def _compile_term_pattern(candidate: str, case_sensitive: bool) -> re.Pattern[str]:
    prefix = r"(?<![A-Za-z0-9_])" if _is_ascii_word_char(candidate[0]) else ""
    suffix = r"(?![A-Za-z0-9_])" if _is_ascii_word_char(candidate[-1]) else ""
    flags = 0 if case_sensitive else re.IGNORECASE
    return re.compile(f"{prefix}{re.escape(candidate)}{suffix}", flags)


def find_glossary_matches(text: str, terms: Sequence[DirectedTerm]) -> tuple[GlossaryMatch, ...]:
    """Find non-overlapping glossary term matches in text, preferring longest matches."""
    if not text or not terms:
        return ()

    candidates: list[GlossaryMatch] = []
    for term in terms:
        seen_values: set[str] = set()
        for raw_value in (term.source, *term.variants):
            value = raw_value.strip()
            if not value or value in seen_values:
                continue
            seen_values.add(value)
            pattern = _compile_term_pattern(value, term.case_sensitive)
            for match in pattern.finditer(text):
                if match.start() < match.end():
                    candidates.append(
                        GlossaryMatch(
                            start=match.start(),
                            end=match.end(),
                            matched_text=match.group(0),
                            term=term,
                        )
                    )

    if not candidates:
        return ()

    candidates.sort(key=lambda item: (item.start, -(item.end - item.start)))
    resolved: list[GlossaryMatch] = []
    last_end = -1
    for item in candidates:
        if item.start < last_end:
            continue
        resolved.append(item)
        last_end = item.end
    return tuple(resolved)
