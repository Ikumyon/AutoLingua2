"""Extract Qt UI messages with lupdate and split packaged originals by context.

Run normally to update assets/i18n; --check reports translation gaps without
changing catalogs, and --compile builds runtime QM dictionaries.
"""
from __future__ import annotations

import argparse
import ast
from copy import deepcopy
import json
from pathlib import Path
import re
import shutil
import subprocess
import sys
import sysconfig
import tempfile
import xml.etree.ElementTree as ET


ROOT = Path(__file__).resolve().parents[1]


def find_qt_tool(name: str) -> str:
    for directory in (sysconfig.get_path("scripts"), str(Path(sys.executable).parent)):
        executable = shutil.which(name, path=directory)
        if executable is not None:
            return executable
    executable = shutil.which(name)
    if executable is None:
        raise RuntimeError(f"{name} が見つかりません。同じ仮想環境で実行してください。")
    return executable


def catalogs() -> dict[str, bytes]:
    executable = find_qt_tool("pyside6-lupdate")
    with tempfile.TemporaryDirectory() as temporary:
        extracted = Path(temporary) / "extracted.ts"
        subprocess.run([
            executable, str(ROOT / "src/autolingua2/ui"), str(ROOT / "ui"),
            "-extensions", "py,ui",
            "-tr-function-alias", "tr=unusedTr,translate+=tr,QT_TRANSLATE_NOOP+=translation_source",
            "-source-language", "ja", "-target-language", "ja",
            "-locations", "none", "-no-obsolete", "-silent", "-ts", str(extracted),
        ], check=True, stdout=sys.stderr)
        document = ET.parse(extracted).getroot()

    # Qt's Python extractor does not reliably recognize our tr(context, text)
    # wrapper aliases. Include literal wrapper calls directly from the AST.
    for path in sorted((ROOT / "src/autolingua2/ui").rglob("*.py")):
        for node in ast.walk(ast.parse(path.read_text(encoding="utf-8-sig"))):
            if not isinstance(node, ast.Call) or not isinstance(node.func, ast.Name):
                continue
            if node.func.id not in ("tr", "translation_source") or len(node.args) < 2:
                continue
            context_arg, source_arg = node.args[:2]
            if not all(isinstance(arg, ast.Constant) and isinstance(arg.value, str)
                       for arg in (context_arg, source_arg)):
                continue
            context = ET.SubElement(document, "context")
            ET.SubElement(context, "name").text = context_arg.value
            message = ET.SubElement(context, "message")
            ET.SubElement(message, "source").text = source_arg.value

    sections: dict[str, dict[tuple[str, str], ET.Element]] = {}
    for context in document.findall("context"):
        name = context.findtext("name", "")
        if not name:
            raise ValueError("翻訳コンテキスト名が空です。")
        if name == "LanguageNames":
            continue
        messages = sections.setdefault(name, {})
        for item in context.findall("message"):
            source = item.findtext("source", "")
            if not source:
                continue
            message = deepcopy(item)
            translation = message.find("translation")
            if translation is None:
                translation = ET.SubElement(message, "translation")
            translation.attrib.clear()
            translation.text = source
            messages[(source, message.findtext("comment", ""))] = message

    # Language identifiers deliberately differ from their Japanese display names.
    # Retain the existing licensed dictionary as the source of that association.
    names = ET.parse(ROOT / "assets/i18n/LanguageNames.ts").getroot()
    for context in names.findall("context"):
        messages = sections.setdefault(context.findtext("name", ""), {})
        for message in context.findall("message"):
            messages[(message.findtext("source", ""), message.findtext("comment", ""))] = deepcopy(message)

    output: dict[str, bytes] = {}
    for name, messages in sorted(sections.items()):
        if not re.fullmatch(r"[A-Za-z][A-Za-z0-9_]*", name):
            raise ValueError(f"翻訳ファイル名に使用できないコンテキストです: {name}")
        root = ET.Element("TS", version="2.1", language="ja", sourcelanguage="ja")
        if name == "LanguageNames":
            root.append(ET.Comment("Language names: Unicode CLDR 48.0.0, main/ja. Unicode License v3; see CLDR-LICENSE.txt."))
        section = ET.SubElement(root, "context")
        ET.SubElement(section, "name").text = name
        for _, message in sorted(messages.items()):
            section.append(message)
        ET.indent(root, space="  ")
        output[f"{name}.ts"] = ET.tostring(root, encoding="utf-8", xml_declaration=True)
    if not output:
        raise ValueError("本体UIの原文カタログが空です。")
    return output


def message_entries(document: ET.Element) -> dict[tuple[str, str, str], ET.Element]:
    entries: dict[tuple[str, str, str], ET.Element] = {}
    for context in document.findall("context"):
        for message in context.findall("message"):
            translation = message.find("translation")
            if translation is not None and translation.get("type") in ("obsolete", "vanished"):
                continue
            key = (context.findtext("name", ""), message.findtext("source", ""),
                   message.findtext("comment", ""))
            if key in entries:
                raise ValueError(f"重複する翻訳キー: {key}")
            entries[key] = message
    return entries


def check_translations(output: dict[str, bytes]) -> bool:
    originals: dict[tuple[str, str, str], ET.Element] = {}
    for content in output.values():
        entries = message_entries(ET.fromstring(content))
        if originals.keys() & entries.keys():
            raise ValueError("日本語原文カタログに重複する翻訳キーがあります。")
        originals.update(entries)
    print(f"日本語: 100% ({len(originals)}項目)")
    complete = True
    for folder in sorted((ROOT / "translations").iterdir()):
        if not folder.is_dir() or not (folder / "metadata.json").is_file():
            continue
        metadata = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
        tag = metadata["code"].replace("_", "-")
        if tag.lower() in ("ja", "ja-jp"):
            continue
        entries: dict[tuple[str, str, str], ET.Element] = {}
        for path in sorted(folder.glob("*.ts")):
            catalog = message_entries(ET.parse(path).getroot())
            if entries.keys() & catalog.keys():
                raise ValueError(f"{tag}: ファイル間で翻訳キーが重複しています: {path.name}")
            entries.update(catalog)
        missing = originals.keys() - entries.keys()
        extra = entries.keys() - originals.keys()
        unfinished = set()
        for key in originals.keys() & entries.keys():
            translation = entries[key].find("translation")
            if translation is None or translation.get("type") == "unfinished":
                unfinished.add(key)
                continue
            forms = translation.findall("numerusform")
            if not all("".join(item.itertext()).strip() for item in (forms or [translation])):
                unfinished.add(key)
        print(f"{tag}: 不足 {len(missing)} / 未翻訳 {len(unfinished)} / 旧項目 {len(extra)}")
        for label, keys in (("不足", missing), ("未翻訳", unfinished), ("旧項目", extra)):
            for key in sorted(keys):
                print(f"  {label}: {key!r}")
        complete = complete and not (missing or unfinished or extra)
    return complete


def compile_translations(languages: set[str] | None = None) -> None:
    executable = find_qt_tool("pyside6-lrelease")
    normalized = {lang.replace("_", "-").lower() for lang in languages} if languages else None
    for folder in sorted((ROOT / "translations").iterdir()):
        if not folder.is_dir() or not (folder / "metadata.json").is_file():
            continue
        if normalized is not None:
            metadata = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
            code = str(metadata.get("code", "")).replace("_", "-").lower()
            folder_code = folder.name.replace("_", "-").lower()
            if code not in normalized and folder_code not in normalized:
                continue
        for path in sorted(folder.glob("*.ts")):
            subprocess.run([executable, "-nounfinished", str(path), "-qm", str(path.with_suffix(".qm"))],
                           check=True)


def _docstring_nodes(tree: ast.AST) -> set[ast.AST]:
    docs: set[ast.AST] = set()
    for node in ast.walk(tree):
        if isinstance(node, (ast.Module, ast.ClassDef, ast.FunctionDef, ast.AsyncFunctionDef)):
            if (
                node.body
                and isinstance(node.body[0], ast.Expr)
                and isinstance(node.body[0].value, ast.Constant)
                and isinstance(node.body[0].value.value, str)
            ):
                docs.add(node.body[0].value)
    return docs


def audit_sources() -> bool:
    """コード側の tr() 巻き忘れ、f-string 直接渡し、notr=true 日本語を検出する。"""
    jp_pattern = re.compile(r"[\u3040-\u309F\u30A0-\u30FF\u4E00-\u9FFF]")
    log_methods = {"debug", "info", "warning", "error", "exception", "critical", "log"}
    hardcoded: list[tuple[Path, int, str]] = []
    fstring_tr: list[tuple[Path, int, str]] = []

    for path in sorted((ROOT / "src/autolingua2/ui").rglob("*.py")):
        src = path.read_text(encoding="utf-8-sig")
        lines = src.splitlines()
        tree = ast.parse(src, filename=str(path))
        ignored = _docstring_nodes(tree)
        for node in ast.walk(tree):
            if isinstance(node, ast.Call):
                if isinstance(node.func, ast.Name) and node.func.id in ("tr", "translation_source"):
                    for arg in node.args[:2]:
                        if isinstance(arg, ast.Constant) and isinstance(arg.value, str):
                            ignored.add(arg)
                        elif isinstance(arg, ast.JoinedStr):
                            fstring_tr.append((path, node.lineno, lines[node.lineno - 1].strip()))
                elif isinstance(node.func, ast.Attribute) and node.func.attr in log_methods:
                    for sub in ast.walk(node):
                        ignored.add(sub)
            elif isinstance(node, ast.Raise):
                for sub in ast.walk(node):
                    ignored.add(sub)
        for node in ast.walk(tree):
            if node in ignored:
                continue
            if isinstance(node, ast.Constant) and isinstance(node.value, str) and jp_pattern.search(node.value):
                if "# noqa: i18n" in lines[node.lineno - 1]:
                    continue
                hardcoded.append((path, node.lineno, node.value.replace("\n", "\\n")[:60]))

    notr_jp: list[tuple[Path, str]] = []
    for path in sorted((ROOT / "ui").rglob("*.ui")):
        root = ET.parse(path).getroot()
        for elem in root.iter("string"):
            if elem.get("notr") == "true" and elem.text and jp_pattern.search(elem.text):
                notr_jp.append((path, elem.text))

    print(f"ハードコード日本語: {len(hardcoded)} 件")
    for path, lineno, preview in hardcoded:
        print(f"  {path.relative_to(ROOT)}:{lineno}: {preview!r}")
    print(f"f-string の tr()/translation_source() 直接渡し: {len(fstring_tr)} 件")
    for path, lineno, line_text in fstring_tr:
        print(f"  {path.relative_to(ROOT)}:{lineno}: {line_text}")
    print(f".ui notr=\"true\" 内の日本語: {len(notr_jp)} 件")
    for path, text_val in notr_jp:
        print(f"  {path.relative_to(ROOT)}: {text_val!r}")

    return not (hardcoded or fstring_tr or notr_jp)


def write_originals(output: dict[str, bytes]) -> None:
    destination = ROOT / "assets/i18n"
    destination.mkdir(parents=True, exist_ok=True)
    for name, content in output.items():
        (destination / name).write_bytes(content)
    (destination / "CLDR-LICENSE.txt").write_bytes((ROOT / "translations/ja_JP/CLDR-LICENSE.txt").read_bytes())
    for obsolete in destination.glob("*.ts"):
        if obsolete.name not in output:
            obsolete.unlink()


def sync_translations(output: dict[str, bytes]) -> None:
    write_originals(output)
    originals_keys: set[tuple[str, str, str]] = set()
    parsed_originals: dict[str, ET.Element] = {}
    for name, content in output.items():
        root = ET.fromstring(content)
        parsed_originals[name] = root
        originals_keys.update(message_entries(root).keys())

    for folder in sorted((ROOT / "translations").iterdir()):
        if not folder.is_dir() or not (folder / "metadata.json").is_file():
            continue
        metadata = json.loads((folder / "metadata.json").read_text(encoding="utf-8"))
        tag = metadata["code"].replace("_", "-")
        if tag.lower() in ("ja", "ja-jp"):
            continue

        existing: dict[tuple[str, str, str], ET.Element] = {}
        for path in sorted(folder.glob("*.ts")):
            existing.update(message_entries(ET.parse(path).getroot()))

        added = 0
        for name, orig_root in parsed_originals.items():
            ts_root = ET.Element("TS", version="2.1", language=tag, sourcelanguage="ja")
            for orig_ctx in orig_root.findall("context"):
                ctx_name = orig_ctx.findtext("name", "")
                ts_ctx = ET.SubElement(ts_root, "context")
                ET.SubElement(ts_ctx, "name").text = ctx_name
                for orig_msg in orig_ctx.findall("message"):
                    key = (ctx_name, orig_msg.findtext("source", ""), orig_msg.findtext("comment", ""))
                    msg_copy = deepcopy(orig_msg)
                    old_msg = existing.get(key)
                    old_tr = old_msg.find("translation") if old_msg is not None else None
                    cur_tr = msg_copy.find("translation")
                    if cur_tr is not None:
                        msg_copy.remove(cur_tr)
                    if old_tr is not None:
                        msg_copy.append(deepcopy(old_tr))
                    else:
                        new_tr = ET.SubElement(msg_copy, "translation")
                        new_tr.set("type", "unfinished")
                        added += 1
                    ts_ctx.append(msg_copy)
            ET.indent(ts_root, space="  ")
            (folder / name).write_bytes(ET.tostring(ts_root, encoding="utf-8", xml_declaration=True))

        for obsolete in folder.glob("*.ts"):
            if obsolete.name not in parsed_originals:
                obsolete.unlink()

        removed = len(existing.keys() - originals_keys)
        print(f"{tag}: 追加(未翻訳) {added} / 削除(旧項目) {removed}")


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--print", action="store_true", dest="print_only")
    mode.add_argument("--check", action="store_true", help="日本語原文と各言語のTSを比較（差分ありは終了コード1）")
    mode.add_argument("--compile", action="store_true", dest="compile_only", help="各言語のTSをQMに変換")
    mode.add_argument("--audit", action="store_true", help="コード側のtr()巻き忘れやnotr=true日本語を検出（検出ありは終了コード1）")
    mode.add_argument("--sync", action="store_true", help="assets/i18nを更新し、各言語のTSに未翻訳項目を追記・旧項目を削除")
    parser.add_argument("--languages", nargs="+", default=None, help="コンパイル対象の言語コード（省略時は全言語）")
    options = parser.parse_args()
    if options.compile_only:
        compile_translations(set(options.languages) if options.languages else None)
        return 0
    if options.audit:
        return 0 if audit_sources() else 1
    output = catalogs()
    if options.check:
        return 0 if check_translations(output) else 1
    elif options.sync:
        sync_translations(output)
    elif options.print_only:
        print(json.dumps({name: content.decode("utf-8") for name, content in output.items()}, ensure_ascii=True))
    else:
        write_originals(output)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
