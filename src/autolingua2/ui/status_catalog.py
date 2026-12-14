from __future__ import annotations

from collections.abc import Callable
from dataclasses import dataclass

from autolingua2.ir import UnitState
from autolingua2.ir.workspace import UnitView as TranslationUnit, is_pending_translation
from autolingua2.ui.resources.i18n import tr, translation_source


@dataclass(frozen=True)
class UnitStatusSpec:
    state: UnitState
    label: str
    icon_name: str
    selectable_for_inherit: bool = True
    selectable_for_peer_apply: bool = True


UNIT_STATUS_SPECS: tuple[UnitStatusSpec, ...] = (
    UnitStatusSpec(UnitState.UNTRANSLATED, translation_source("MainWindow", "未翻訳"), "circle"),
    UnitStatusSpec(UnitState.AI_TRANSLATED, translation_source("MainWindow", "AIによる翻訳"), "robot-edit"),
    UnitStatusSpec(UnitState.HUMAN_TRANSLATED, translation_source("MainWindow", "人間による翻訳"), "person-edit-32"),
    UnitStatusSpec(UnitState.AI_REVIEWED, translation_source("MainWindow", "AIによる校閲"), "robot-check"),
    UnitStatusSpec(UnitState.HUMAN_REVIEWED, translation_source("MainWindow", "人間による校閲"), "person-check"),
    UnitStatusSpec(UnitState.REVIEW_ISSUES, translation_source("MainWindow", "校閲指摘あり"), "question"),
    UnitStatusSpec(UnitState.TRANSLATION_ERROR, translation_source("MainWindow", "翻訳エラー"), "question"),
    UnitStatusSpec(UnitState.REVIEW_ERROR, translation_source("MainWindow", "校閲エラー"), "question"),
    UnitStatusSpec(UnitState.DOUBTFUL, translation_source("MainWindow", "疑問あり"), "question"),
    UnitStatusSpec(
        UnitState.LOCKED,
        translation_source("MainWindow", "ロック"),
        "lock",
        selectable_for_inherit=False,
        selectable_for_peer_apply=False,
    ),
    UnitStatusSpec(
        UnitState.HIDDEN,
        translation_source("MainWindow", "非表示"),
        "eye-slash",
        selectable_for_inherit=False,
        selectable_for_peer_apply=False,
    ),
)

if {spec.state for spec in UNIT_STATUS_SPECS} != set(UnitState):
    raise ValueError("UNIT_STATUS_SPECS must cover every UnitState")

UNIT_STATUS_BY_STATE: dict[UnitState, UnitStatusSpec] = {
    spec.state: spec for spec in UNIT_STATUS_SPECS
}

STATUS_LABELS: dict[UnitState, str] = {
    spec.state: spec.label for spec in UNIT_STATUS_SPECS
}


@dataclass(frozen=True)
class StatusFilterOption:
    key: str
    label: str
    matcher: Callable[[TranslationUnit], bool] | None


def _state_matcher(state: UnitState) -> Callable[[TranslationUnit], bool]:
    return lambda unit: unit.state == state


STATUS_FILTER_OPTIONS: tuple[StatusFilterOption, ...] = (
    StatusFilterOption("all", translation_source("MainWindow", "すべて"), None),
    StatusFilterOption("pending", translation_source("MainWindow", "未確定"), is_pending_translation),
    *(
        StatusFilterOption(spec.state.value, spec.label, _state_matcher(spec.state))
        for spec in UNIT_STATUS_SPECS
    ),
    StatusFilterOption("has_issues", translation_source("MainWindow", "問題あり"), lambda unit: bool(unit.issues)),
    StatusFilterOption("source_changed", translation_source("MainWindow", "原文更新・要確認"), lambda unit: unit.source_changed),
)

STATUS_MATCHERS: dict[str, Callable[[TranslationUnit], bool]] = {
    option.key: option.matcher
    for option in STATUS_FILTER_OPTIONS
    if option.matcher is not None
}


def unit_state_label(state: UnitState) -> str:
    return tr("MainWindow", UNIT_STATUS_BY_STATE[state].label)


def unit_state_icon_name(state: UnitState) -> str:
    return UNIT_STATUS_BY_STATE[state].icon_name


def status_matchers_by_label() -> dict[str, Callable[[TranslationUnit], bool]]:
    return {
        tr("MainWindow", option.label): option.matcher
        for option in STATUS_FILTER_OPTIONS
        if option.matcher is not None
    }
