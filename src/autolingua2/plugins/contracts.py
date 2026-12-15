"""Stable public plugin contracts. Importing this module requires neither Qt nor native code.

Internal model locations may change; plugin authors should import these names here.
These are the host's actual types, not copies or compatibility implementations.
"""
from autolingua2 import __version__ as HOST_APP_VERSION
from autolingua2.adapters.base import EmbeddedTranslationAdapter, FileAdapter, KeyConflictAdapter, SupportedLanguagesAdapter, TranslationTextAdapter
from autolingua2.ir.batch_translation import BatchJobState, BatchJobStatus, BatchRequestItem, BatchResultItem
from autolingua2.ir.translation import TranslationTextRules
from autolingua2.services.settings.glossary_format import (
    GlossaryFormat, GlossaryImportData, GlossaryExportData, GlossaryTerm, TermSide, DirectedTerm,
)
from autolingua2.ir.key_conflict import KeyEntry, KeyFile
from autolingua2.ir import Issue, TranslationProject, TranslationSource, TranslationUnit, UnitState
from autolingua2.ir.filter_rules import FilterRule, TagKind
from autolingua2.ir.imported import GameProfile, GameSlot, ImportedTranslation, SourceRef
from autolingua2.ir.workspace import TranslationRecord
from autolingua2.ir.classification import (
    ClassificationResult, ClassifiedElement, DifferenceKind, SourceCategory, SourceGroup, TextDifference,
)
from autolingua2.services.exporting.export_contract import ExportFile, TranslationExporter
from autolingua2.services.operations.operation_contract import OperationContext, OperationContribution, OperationTool
from autolingua2.services.ai.voice_input_contract import (
    VoiceInputCallbacks, VoiceInputMode, VoiceInputOperation, VoiceInputProvider,
)
from autolingua2.services.ai_providers.chat import (
    ChatImage, ChatMessage, ChatReply, ChatToolCall, ChatCapacity, ChatContextExceeded,
    object_value, string_value,
)
from autolingua2.services.ai_providers.base import (
    AiProviderPlugin,
    BaseAiProvider,
    BaseHttpTranslator,
    TextTranslator,
    TranslationProviderError,
    TranslationUsage, usage_number,
)

__all__ = [
    "HOST_APP_VERSION",
    "GlossaryFormat", "GlossaryImportData", "GlossaryExportData", "GlossaryTerm", "TermSide", "DirectedTerm",
    "OperationContext", "OperationContribution", "OperationTool",
    "VoiceInputCallbacks", "VoiceInputMode", "VoiceInputOperation", "VoiceInputProvider",
    "ChatImage", "ChatMessage", "ChatReply", "ChatToolCall", "object_value", "string_value",
    "ChatCapacity", "ChatContextExceeded",
    "ExportFile", "TranslationExporter",
    "EmbeddedTranslationAdapter", "FileAdapter", "KeyConflictAdapter", "SupportedLanguagesAdapter", "KeyEntry", "KeyFile",
    "TranslationTextAdapter", "TranslationTextRules",
    "AiProviderPlugin", "TextTranslator", "TranslationProviderError",
    "BatchJobState", "BatchJobStatus", "BatchRequestItem", "BatchResultItem",
    "BaseHttpTranslator", "BaseAiProvider",
    "TranslationUsage", "usage_number",
    "Issue", "TranslationProject", "TranslationSource", "TranslationUnit", "UnitState",
    "FilterRule", "TagKind", "GameProfile", "GameSlot", "ImportedTranslation", "SourceRef", "TranslationRecord",
    "ClassificationResult", "ClassifiedElement", "DifferenceKind", "SourceCategory", "SourceGroup", "TextDifference",
]

