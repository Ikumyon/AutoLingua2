from __future__ import annotations

import re
from collections.abc import Sequence
from dataclasses import dataclass

SEARCH_FIELDS: tuple[str, ...] = ("key", "source", "target", "context", "file", "status")

SYNTAX_SUGGESTIONS: tuple[tuple[str, str, int, bool], ...] = (
    ("file:", "ファイル名で絞り込み", 0, True),
    ("key:", "キー名で絞り込み", 0, True),
    ("source:", "原文で絞り込み", 0, False),
    ("target:", "訳文で絞り込み", 0, False),
    ("context:", "コンテキストで絞り込み", 0, True),
    ("status:", "ステータスで絞り込み", 0, True),
    ("regex://", "正規表現で絞り込み", -1, False),
    ("AND", "両方に一致", 0, False),
    ("OR", "いずれかに一致", 0, False),
    ("NOT", "条件を除外", 0, False),
)

PREFIX_WRAP_FIELDS: tuple[tuple[str, str], ...] = (
    ("file", "ファイル名"),
    ("key", "キー名"),
    ("source", "原文"),
    ("target", "訳文"),
)


@dataclass(frozen=True, slots=True)
class CompletionIndex:
    files: tuple[str, ...] = ()
    statuses: tuple[str, ...] = ()
    keys: tuple[str, ...] = ()
    contexts: tuple[str, ...] = ()


@dataclass(frozen=True, slots=True)
class CompletionItem:
    section: str
    label: str
    detail: str
    badge: str
    insert_text: str
    replace_start: int
    replace_end: int
    cursor_offset: int = 0
    reopen_after_commit: bool = False
    is_history: bool = False
    history_query: str = ""


def quote_search_value(value: str) -> str:
    if not value or value.startswith("-") or any(ch.isspace() or ch in '()"\\' for ch in value):
        escaped = value.replace("\\", "\\\\").replace('"', '\\"')
        return f'"{escaped}"'
    return value


def _unescape_value(raw_value: str) -> str:
    if raw_value.startswith('"'):
        raw_value = raw_value[1:]
        if raw_value.endswith('"') and not raw_value.endswith('\\"'):
            raw_value = raw_value[:-1]
    result: list[str] = []
    index = 0
    while index < len(raw_value):
        ch = raw_value[index]
        if ch == "\\" and index + 1 < len(raw_value):
            result.append(raw_value[index + 1])
            index += 2
        else:
            result.append(ch)
            index += 1
    return "".join(result)


def extract_token_at_cursor(query: str, cursor: int) -> tuple[int, int, str, str | None, str]:
    cursor = max(0, min(len(query), cursor))
    tokens: list[tuple[int, int]] = []
    index = 0
    length = len(query)
    while index < length:
        if query[index].isspace() or query[index] in "()":
            index += 1
            continue
        start = index
        in_quotes = False
        while index < length:
            ch = query[index]
            if ch == "\\":
                index += 2 if index + 1 < length else 1
            elif ch == '"':
                in_quotes = not in_quotes
                index += 1
            elif not in_quotes and (ch.isspace() or ch in "()"):
                break
            else:
                index += 1
        tokens.append((start, index))

    token_start = cursor
    token_end = cursor
    for start, end in tokens:
        if start <= cursor <= end:
            token_start, token_end = start, end
            break

    if token_start < token_end and query[token_start] == "-":
        token_start += 1

    raw = query[token_start:token_end]
    prefix = re.match(r"([A-Za-z]+):", raw)
    if prefix is not None and prefix[1].casefold() in SEARCH_FIELDS:
        field = prefix[1].casefold()
        value_raw = raw[len(prefix[0]):]
    else:
        field = None
        value_raw = raw
    return token_start, token_end, raw, field, _unescape_value(value_raw)


def _rank_matches(values: Sequence[str], needle: str, limit: int) -> list[str]:
    if limit <= 0:
        return []
    if not needle:
        return list(values[:limit])
    lowered = needle.casefold()
    prefix_matches: list[str] = []
    substring_matches: list[str] = []
    for value in values:
        v_lower = value.casefold()
        if v_lower.startswith(lowered):
            prefix_matches.append(value)
            if len(prefix_matches) >= limit:
                return prefix_matches[:limit]
        elif lowered in v_lower:
            substring_matches.append(value)
    return (prefix_matches + substring_matches)[:limit]


def _syntax_items(replace_start: int, replace_end: int, raw_prefix: str = "") -> list[CompletionItem]:
    items: list[CompletionItem] = []
    lowered = raw_prefix.casefold()
    for text, detail, cursor_offset, reopen in SYNTAX_SUGGESTIONS:
        if lowered and not text.casefold().startswith(lowered):
            continue
        items.append(CompletionItem(
            section="検索構文",
            label=text,
            detail=detail,
            badge="構文",
            insert_text=text,
            replace_start=replace_start,
            replace_end=replace_end,
            cursor_offset=cursor_offset,
            reopen_after_commit=reopen,
        ))
    return items


def build_completions(
    query: str,
    cursor: int,
    index: CompletionIndex,
    history: Sequence[str],
    *,
    regex_mode: bool = False,
    max_value_items: int = 12,
) -> list[CompletionItem]:
    if regex_mode:
        if query.strip():
            return []
        return [
            CompletionItem(
                section="最近の検索",
                label=item,
                detail="",
                badge="履歴",
                insert_text=item,
                replace_start=0,
                replace_end=len(query),
                is_history=True,
                history_query=item,
            )
            for item in history[:8]
        ]

    if not query.strip():
        items = [
            CompletionItem(
                section="最近の検索",
                label=item,
                detail="",
                badge="履歴",
                insert_text=item,
                replace_start=0,
                replace_end=len(query),
                is_history=True,
                history_query=item,
            )
            for item in history[:8]
        ]
        items.extend(_syntax_items(len(query), len(query)))
        return items

    start, end, raw, field, value_prefix = extract_token_at_cursor(query, cursor)
    if not raw:
        return _syntax_items(start, end)

    if field is not None:
        field_sources: dict[str, tuple[Sequence[str], str]] = {
            "file": (index.files, "ファイル"),
            "status": (index.statuses, "ステータス"),
            "key": (index.keys, "キー"),
            "context": (index.contexts, "コンテキスト"),
        }
        source_entry = field_sources.get(field)
        if source_entry is None:
            return []
        values, badge = source_entry
        matched = _rank_matches(values, value_prefix, max_value_items)
        return [
            CompletionItem(
                section="一致する候補",
                label=value,
                detail="",
                badge=badge,
                insert_text=f"{field}:{quote_search_value(value)}",
                replace_start=start,
                replace_end=end,
            )
            for value in matched
        ]

    items: list[CompletionItem] = []
    seen_inserts: set[str] = set()

    for syntax_item in _syntax_items(start, end, raw):
        items.append(syntax_item)
        seen_inserts.add(syntax_item.insert_text)

    quoted_token = quote_search_value(value_prefix)
    for prefix_field, badge_label in PREFIX_WRAP_FIELDS:
        insert_text = f"{prefix_field}:{quoted_token}"
        seen_inserts.add(insert_text)
        items.append(CompletionItem(
            section="この語で絞り込む",
            label=insert_text,
            detail="",
            badge=badge_label,
            insert_text=insert_text,
            replace_start=start,
            replace_end=end,
        ))

    for value in _rank_matches(index.files, value_prefix, 4):
        insert_text = f"file:{quote_search_value(value)}"
        if insert_text in seen_inserts:
            continue
        seen_inserts.add(insert_text)
        items.append(CompletionItem(
            section="一致する候補",
            label=insert_text,
            detail="",
            badge="ファイル",
            insert_text=insert_text,
            replace_start=start,
            replace_end=end,
        ))

    for value in _rank_matches(index.keys, value_prefix, 4):
        insert_text = f"key:{quote_search_value(value)}"
        if insert_text in seen_inserts:
            continue
        seen_inserts.add(insert_text)
        items.append(CompletionItem(
            section="一致する候補",
            label=insert_text,
            detail="",
            badge="キー",
            insert_text=insert_text,
            replace_start=start,
            replace_end=end,
        ))

    for value in _rank_matches(index.statuses, value_prefix, 2):
        insert_text = f"status:{quote_search_value(value)}"
        if insert_text in seen_inserts:
            continue
        seen_inserts.add(insert_text)
        items.append(CompletionItem(
            section="一致する候補",
            label=insert_text,
            detail="",
            badge="ステータス",
            insert_text=insert_text,
            replace_start=start,
            replace_end=end,
        ))

    lowered = value_prefix.casefold()
    history_count = 0
    for hist in history:
        if lowered in hist.casefold() and hist not in seen_inserts:
            items.append(CompletionItem(
                section="一致する候補",
                label=hist,
                detail="",
                badge="履歴",
                insert_text=hist,
                replace_start=0,
                replace_end=len(query),
                is_history=True,
                history_query=hist,
            ))
            history_count += 1
            if history_count >= 3:
                break

    return items


def apply_completion(query: str, item: CompletionItem) -> tuple[str, int]:
    new_query = query[:item.replace_start] + item.insert_text + query[item.replace_end:]
    new_cursor = max(0, min(len(new_query), item.replace_start + len(item.insert_text) + item.cursor_offset))
    return new_query, new_cursor
