"""Search history stored independently of application preferences."""
from __future__ import annotations

from collections.abc import Sequence
import json

from PySide6.QtCore import QIODevice, QSaveFile

from autolingua2.infrastructure.filesystem import DATA_DIR
from autolingua2.infrastructure.platform import qt_file_path
from autolingua2.ir.validation import array


HISTORY_PATH = DATA_DIR / "search_history.json"
MAX_SEARCH_HISTORY = 20


def _normalize_search_history(items: Sequence[str]) -> list[str]:
    normalized: list[str] = []
    seen: set[str] = set()
    for item in items:
        text_value = item.strip()
        if not text_value or text_value in seen:
            continue
        seen.add(text_value)
        normalized.append(text_value)
        if len(normalized) >= MAX_SEARCH_HISTORY:
            break
    return normalized


def load_search_history() -> list[str]:
    try:
        document = HISTORY_PATH.read_text(encoding="utf-8")
    except FileNotFoundError:
        return []
    raw_items = [item for item in array(json.loads(document)) if isinstance(item, str)]
    return _normalize_search_history(raw_items)


def save_search_history(history: Sequence[str]) -> None:
    payload = json.dumps(
        _normalize_search_history(history),
        ensure_ascii=False,
        indent=2,
    ).encode("utf-8")
    HISTORY_PATH.parent.mkdir(parents=True, exist_ok=True)
    output = QSaveFile(qt_file_path(HISTORY_PATH))
    output.setDirectWriteFallback(False)
    if not output.open(QIODevice.OpenModeFlag.WriteOnly):
        raise OSError(output.errorString())
    if output.write(payload) != len(payload):
        error = output.errorString()
        output.cancelWriting()
        raise OSError(error)
    if not output.commit():
        raise OSError(output.errorString())
