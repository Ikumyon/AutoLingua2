"""Edit the translated strings in a UTF-8 game.po template."""
from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path
import re

from autolingua2.plugins.contracts import (
    ExportFile, FilterRule, GameProfile, ImportedTranslation, SourceRef,
    TranslationProject, TranslationRecord, TranslationSource, TranslationUnit, UnitState,
)


_QUOTED = r'"(?:[^"\\\r\n]|\\[^\r\n])*"'
_FIELD = re.compile(
    rf'^[ \t]*(msgctxt|msgid|msgstr)[ \t]+'
    rf'({_QUOTED}(?:[ \t]*\r?\n[ \t]*{_QUOTED})*)(?=[ \t]*\r?$)',
    re.MULTILINE,
)
_ESCAPE = re.compile(r'(?:\\x[0-9a-fA-F]{2})+|\\.')
_ESCAPES = {'n': '\n', 'r': '\r', 't': '\t', 'a': '\a', 'b': '\b',
            'f': '\f', 'v': '\v', '"': '"', '\\': '\\'}


def _decode_escape(match: re.Match[str]) -> str:
    value = match[0]
    if value.startswith(r'\x') and len(value) >= 4:
        return bytes.fromhex(value.replace(r'\x', ' ')).decode('utf-8')
    # The sample also contains literal backslashes before V and D.
    return _ESCAPES.get(value[1], value)


def _decode(value: str) -> str:
    return ''.join(_ESCAPE.sub(_decode_escape, quoted[1:-1])
                   for quoted in re.findall(_QUOTED, value))


def _quote(value: str) -> str:
    escapes = {character: '\\' + code for code, character in _ESCAPES.items()}
    return '"' + ''.join(escapes.get(character, character) for character in value) + '"'


@dataclass(frozen=True)
class _Entry:
    key: str
    original: str
    translation: str
    start: int
    end: int


def _read(path: Path) -> tuple[str, list[_Entry]]:
    template = path.read_bytes().decode('utf-8')
    content = template.removeprefix('\ufeff')
    offset = len(template) - len(content)
    entries: list[_Entry] = []
    pending: list[tuple[str, str]] = []
    seen: set[str] = set()
    cursor = 0
    error = f"対応形式は UTF-8 の msgctxt 付き単数形 PO です: {path}"
    for field in _FIELD.finditer(content):
        gap = content[cursor:field.start()]
        if any(line.strip() and not line.lstrip().startswith('#') for line in gap.splitlines()):
            raise ValueError(error)
        cursor = field.end()
        kind, raw = field.groups()
        value = _decode(raw)
        if kind != 'msgstr':
            pending.append((kind, value))
            continue
        if pending == [('msgid', '')] and not entries:
            pending.clear()
            continue
        if [name for name, _ in pending] != ['msgctxt', 'msgid']:
            raise ValueError(error)
        key, original = pending[0][1], pending[1][1]
        if not key.strip() or key in seen:
            raise ValueError(f"PO のキーが空または重複しています: {path}: {key}")
        seen.add(key)
        entries.append(_Entry(key, original, value, field.start(2) + offset, field.end(2) + offset))
        pending.clear()
    if pending or not entries or any(line.strip() and not line.lstrip().startswith('#')
                                    for line in content[cursor:].splitlines()):
        raise ValueError(error)
    return template, entries


class GettextPoAdapter:
    id = "gettext_po"
    name = "Gettext PO"
    suffixes = {".po"}
    supported_games = [GameProfile("generic", "汎用", [])]
    default_filter_rules: list[FilterRule] = []

    def can_load(self, path: Path) -> bool:
        return path.is_file() and path.suffix.lower() in self.suffixes

    def contains_translations(self, path: Path) -> bool:
        return any(entry.translation for _, entries in map(_read, self.filter_source_files([path], ""))
                   for entry in entries)

    def detect_source_language(self, path: Path) -> str | None:
        return None

    def filter_source_files(self, paths: list[Path], source_slot: str) -> list[Path]:
        files: dict[Path, None] = {}
        for path in paths:
            if not path.is_dir() and not self.can_load(path):
                raise ValueError(f"PO ファイルを読み込めません: {path}")
            for child in sorted(path.rglob("*")) if path.is_dir() else [path]:
                if self.can_load(child):
                    files[child.resolve()] = None
        return list(files)

    def load(self, path: Path) -> ImportedTranslation:
        _, entries = _read(path)
        source_id = str(path.resolve())
        imported = ImportedTranslation(TranslationProject(
            sources=[TranslationSource(source_id, path.name)], adapter_id=self.id, game_id="generic",
        ))
        for entry in entries:
            unit_id = f"{source_id}#{entry.key}"
            imported.project.units.append(TranslationUnit(unit_id, entry.key, entry.original))
            imported.source_refs[unit_id] = SourceRef(source_id, entry.key)
            if entry.translation:
                imported.embedded_translations[unit_id] = TranslationRecord(
                    entry.translation, UnitState.HUMAN_TRANSLATED,
                )
        return imported


class GettextPoExporter:
    id = "po"
    name = "Gettext PO (*.po)"
    exchange = True

    def plan(self, workspaces: list[ImportedTranslation], settings: dict[str, object]) -> list[ExportFile]:
        outputs: list[ExportFile] = []
        for imported in workspaces:
            project = imported.project
            language = project.target_language
            if not language or Path(language).name != language or language in {".", ".."}:
                raise ValueError("出力する訳文の言語が不正です。")
            units_by_source: dict[str, dict[str, TranslationUnit]] = {
                source.id: {} for source in project.sources
            }
            for unit in project.units:
                ref = imported.source_refs[unit.id]
                units_by_source[ref.source_id][ref.external_id] = unit
            for source in project.sources:
                path = Path(source.id)
                if path.anchor or ".." in path.parts or path.suffix.lower() != ".po":
                    raise ValueError(f"原文の相対パスが不正です: {path}")
                template, entries = _read(Path(project.source_root) / path)
                units = units_by_source[source.id]
                if units.keys() != {entry.key for entry in entries} or any(
                    units[entry.key].source_text != entry.original for entry in entries
                ):
                    raise ValueError(f"PO の原文が変更されています。原文を更新してください: {path}")
                parts: list[str] = []
                cursor = 0
                for entry in entries:
                    target = units[entry.key].target_text
                    if target != entry.translation:
                        parts.extend((template[cursor:entry.start], _quote(target)))
                        cursor = entry.end
                parts.append(template[cursor:])
                outputs.append(ExportFile(Path(language) / path, ''.join(parts).encode('utf-8')))
        return outputs
