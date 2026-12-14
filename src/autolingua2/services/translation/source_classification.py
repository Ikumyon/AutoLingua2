from __future__ import annotations

from collections import defaultdict
from fractions import Fraction
import math

from autolingua2_native import classification as native

from autolingua2.adapters.base import FileAdapter
from autolingua2.infrastructure.operations import check_cancelled, report_progress
from autolingua2.ir.classification import (
    ClassificationResult, ClassifiedElement, DifferenceKind, SourceCategory, SourceGroup, TextDifference,
)
from autolingua2.ir.imported import ImportedTranslation
from autolingua2.ir.unit import TranslationUnit
from autolingua2.ir.filter_rules import AdapterFilterConfig, TagRules
from autolingua2.services.settings.filter_rules import get_filter_config


_DIFF_BATCH = 256


def _comparison_texts(units: list[TranslationUnit], rules: TagRules) -> tuple[list[str], list[str], set[str]]:
    exact_texts: list[str] = []
    comparison_texts: list[str] = []
    excluded: set[str] = set()
    for start in range(0, len(units), 1024):
        check_cancelled()
        for unit in units[start:start + 1024]:
            check_cancelled()
            exact, comparison, hidden = rules.analyze(unit.source_text)
            exact_texts.append(exact)
            comparison_texts.append(comparison)
            if hidden:
                excluded.add(unit.id)
    return exact_texts, comparison_texts, excluded


def _similarity(a: str, b: str, edits: int) -> Fraction:
    length = max(len(a), len(b))
    return Fraction(length - edits, length) if length else Fraction(1)


def _similar_groups(texts: list[str], remaining: set[int], threshold: Fraction) -> list[list[int]]:
    if not remaining:
        return []
    indices = sorted(remaining)
    return native.group_similar(
        texts,
        indices,
        threshold.numerator,
        threshold.denominator,
        check_cancelled,
        lambda position, total: report_progress(f"類似文を分類しています… {position} / {total}"),
    )


def classify_sources(
    imported: ImportedTranslation, adapter: FileAdapter, *, threshold: float = 0.8,
    config: AdapterFilterConfig | None = None,
) -> ClassificationResult:
    """Classify all source units and publish only the completed, cancellable result."""
    if not math.isfinite(threshold) or not 0 < threshold <= 1:
        raise ValueError("類似度の閾値は0より大きく1以下にしてください。")
    check_cancelled()
    rules = TagRules(config if config is not None else get_filter_config(adapter, imported.project.game_id))
    units = sorted(imported.project.units, key=lambda unit: unit.id)
    if len({unit.id for unit in units}) != len(units):
        raise ValueError("翻訳項目IDが重複しています。")
    exact_texts, texts, excluded = _comparison_texts(units, rules)
    eligible = {unit_index for unit_index, unit in enumerate(units) if unit.id not in excluded}
    remaining = eligible.copy()
    memberships: list[tuple[SourceCategory, list[int]]] = []
    report_progress("完全一致の原文を分類しています…")
    exact: dict[str, list[int]] = defaultdict(list)
    for unit_index in sorted(remaining):
        check_cancelled()
        exact[exact_texts[unit_index]].append(unit_index)
    for members in exact.values():
        check_cancelled()
        if len(members) >= 2:
            memberships.append((SourceCategory.EXACT, members))
            # Keep the representative available for other group categories.
            remaining.difference_update(members[1:])

    for members in _similar_groups(texts, remaining, Fraction(str(threshold))):
        memberships.append((SourceCategory.SIMILAR, members))
    grouped = {unit_index for _, members in memberships for unit_index in members}
    memberships.extend((SourceCategory.OTHER, [unit_index]) for unit_index in sorted(eligible - grouped))

    order = {category: position for position, category in enumerate(SourceCategory)}
    memberships.sort(key=lambda item: (order[item[0]], item[1][0]))
    groups: list[SourceGroup] = []
    diff_targets: list[tuple[int, int, int, int]] = []
    for group_idx, (_, members) in enumerate(memberships):
        check_cancelled()
        representative_index = members[0]
        representative_text = units[representative_index].source_text
        for member_pos, member in enumerate(members):
            if units[member].source_text != representative_text:
                diff_targets.append((group_idx, member_pos, representative_index, member))

    total_diffs = len(diff_targets)
    if total_diffs:
        report_progress(f"集合体の差分を記録しています… 0 / {total_diffs}")
    else:
        report_progress("集合体の差分を記録しています…")

    diff_results: dict[tuple[int, int], tuple[int, list[tuple[str, int, int, int, int]]]] = {}
    for start in range(0, total_diffs, _DIFF_BATCH):
        check_cancelled()
        chunk = diff_targets[start:start + _DIFF_BATCH]
        analyzed = native.analyze_pairs(
            [
                (units[rep_idx].source_text, texts[rep_idx], units[member].source_text, texts[member])
                for _, _, rep_idx, member in chunk
            ],
            check_cancelled,
        )
        for (group_idx, member_pos, _, _), item in zip(chunk, analyzed):
            diff_results[(group_idx, member_pos)] = item
        done = start + len(chunk)
        report_progress(f"集合体の差分を記録しています… {done} / {total_diffs}")

    for group_idx, (category, members) in enumerate(memberships):
        check_cancelled()
        representative_index = members[0]
        representative = units[representative_index]
        elements: list[ClassifiedElement] = []
        for member_pos, member in enumerate(members):
            check_cancelled()
            unit = units[member]
            if unit.source_text == representative.source_text:
                edits, spans = 0, []
            else:
                edits, spans = diff_results[(group_idx, member_pos)]
            differences = tuple(
                TextDifference(
                    DifferenceKind(kind), source_start, end, target_start, target_end,
                    representative.source_text[source_start:end], unit.source_text[target_start:target_end],
                )
                for kind, source_start, end, target_start, target_end in spans
            )
            elements.append(ClassifiedElement(
                unit.id, edits, float(_similarity(texts[representative_index], texts[member], edits)), differences,
            ))
        groups.append(SourceGroup(
            category, representative.id, tuple(elements),
        ))
    result = ClassificationResult(threshold, tuple(groups))
    check_cancelled()
    imported.classification = result
    imported.excluded_unit_ids.clear()
    imported.excluded_unit_ids.update(excluded)
    return result
