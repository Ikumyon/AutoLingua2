"""プロバイダ非依存の Batch API 共通言語（IR）定義。"""
from __future__ import annotations

from dataclasses import dataclass
from typing import TYPE_CHECKING, Literal

if TYPE_CHECKING:
    from autolingua2.services.ai_providers.base import TranslationUsage


BatchJobState = Literal["queued", "running", "succeeded", "failed", "cancelled", "expired"]


@dataclass(frozen=True, slots=True)
class BatchRequestItem:
    """バッチ投入用の単一翻訳リクエスト項目。"""

    item_id: str
    text: str
    source_language: str
    target_language: str
    system_prompt: str


@dataclass(frozen=True, slots=True)
class BatchJobStatus:
    """プロバイダから取得したバッチジョブの共通ステータス。"""

    state: BatchJobState
    total_count: int = 0
    succeeded_count: int = 0
    failed_count: int = 0
    error: str = ""


@dataclass(frozen=True, slots=True)
class BatchResultItem:
    """バッチ完了後に取得した単一リクエストの結果。"""

    item_id: str
    text: str | None = None
    error: str | None = None
    usage: TranslationUsage | None = None
