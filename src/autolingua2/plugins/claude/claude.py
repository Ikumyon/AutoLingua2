from __future__ import annotations

from typing import Any
import json
from urllib.parse import quote

from autolingua2.ir.translation import ThinkingLevel
from autolingua2.plugins.contracts import (
    HOST_APP_VERSION,
    BaseAiProvider, BaseHttpTranslator, ChatMessage, ChatReply, ChatToolCall,
    object_value, string_value, TranslationUsage, usage_number, ChatCapacity,
)

DEFAULT_CLAUDE_MODELS: tuple[tuple[str, str], ...] = (
    ("Claude Fable 5.2", "claude-fable-5-2"),
    ("Claude Opus 5.5", "claude-opus-5-5"),
    ("Claude Sonnet 5.5", "claude-sonnet-5-5"),
    ("Claude Haiku 5.5", "claude-haiku-5-5"),
)


class ClaudeTranslator(BaseHttpTranslator):
    """Anthropic Claude API用の翻訳トランスレーター（BaseHttpTranslatorの差分のみ実装）。"""

    supports_chat = True
    chat_image_types = ("image/png", "image/jpeg", "image/webp", "image/gif")

    @property
    def chat_model_endpoint(self) -> str:
        return f"https://api.anthropic.com/v1/models/{quote(self.model, safe='')}"

    def extract_chat_capacity(self, data: dict[str, Any]) -> ChatCapacity | None:
        limit = usage_number(data, "max_input_tokens")
        output = usage_number(data, "max_tokens")
        if limit is None or limit <= 0:
            return None
        return ChatCapacity(limit, min(4096, output) if output else 4096)

    def is_chat_context_error(self, data: dict[str, Any], status_code: int) -> bool:
        error = data.get("error")
        if status_code != 400 or not isinstance(error, dict) or error.get("type") != "invalid_request_error":
            return False
        message = str(error.get("message", "")).lower()
        return "prompt is too long" in message or "exceeds the context window" in message

    def build_summary_payload(self, messages: list[ChatMessage], instructions: str,
                              output_tokens: int) -> dict[str, Any]:
        payload = self.build_chat_payload(messages, instructions, [], [])
        payload["max_tokens"] = output_tokens
        return payload

    def extract_usage(self, data: dict[str, Any]) -> TranslationUsage:
        usage = data.get("usage")
        uncached = usage_number(usage, "input_tokens")
        read = usage_number(usage, "cache_read_input_tokens")
        write = usage_number(usage, "cache_creation_input_tokens")
        total = uncached + read + write if uncached is not None and read is not None and write is not None else None
        return TranslationUsage(input_tokens=total, output_tokens=usage_number(usage, "output_tokens"),
                                cache_read_tokens=read, cache_write_tokens=write)

    def _thinking_payload(self, *, for_chat: bool = False) -> tuple[dict[str, Any] | None, int]:
        if for_chat and self.thinking == ThinkingLevel.AUTO:
            return None, 4096
        if self.thinking == ThinkingLevel.AUTO:
            return None, 4096
        if self.thinking == ThinkingLevel.OFF:
            return {"type": "disabled"}, 4096
        if self.thinking == ThinkingLevel.LOW:
            return {"type": "enabled", "budget_tokens": 1024}, 5120
        if self.thinking == ThinkingLevel.MEDIUM:
            return {"type": "enabled", "budget_tokens": 4096}, 8192
        return {"type": "enabled", "budget_tokens": 10240}, 14336

    def build_chat_payload(self, messages: list[ChatMessage], system_prompt: str,
                           tools: list[dict[str, Any]], continuation: list[dict[str, Any]]) -> dict[str, Any]:
        thinking, max_tokens = self._thinking_payload(for_chat=True)
        payload: dict[str, Any] = {
            "model": self.model, "max_tokens": max_tokens, "system": system_prompt,
            "messages": [{"role": m.role, "content": ([{"type": "text", "text": m.content}]
                + [{"type": "image", "source": {"type": "base64", "media_type": image.mime_type,
                    "data": image.data}} for image in m.images]
                if m.images else m.content)} for m in messages] + continuation,
            "tools": [{"name": t["name"], "description": t["description"],
                       "input_schema": t["inputSchema"]} for t in tools],
        }
        if thinking is not None:
            payload["thinking"] = thinking
        return payload

    def extract_chat_reply(self, data: dict[str, Any]) -> ChatReply:
        if data.get("stop_reason") == "max_tokens":
            raise ValueError("応答が出力上限に達しました。")
        blocks = data.get("content")
        if not isinstance(blocks, list):
            raise ValueError("Claude: content がありません。")
        texts: list[str] = []
        calls: list[ChatToolCall] = []
        for item in blocks:
            block = object_value(item, "content block")
            if block.get("type") == "text":
                texts.append(string_value(block.get("text"), "text"))
            elif block.get("type") == "tool_use":
                calls.append(ChatToolCall(string_value(block.get("id"), "id"),
                                          string_value(block.get("name"), "name"),
                                          object_value(block.get("input"), "input")))
        if not texts and not calls:
            raise ValueError("AIの応答が空です。")
        return ChatReply("\n".join(texts), calls, {"role": "assistant", "content": blocks})

    def chat_tool_result(self, call: ChatToolCall, result: dict[str, Any]) -> dict[str, Any]:
        return {"role": "user", "content": [{"type": "tool_result", "tool_use_id": call.id,
                "content": json.dumps(result, ensure_ascii=False), "is_error": "error" in result}]}

    @property
    def endpoint(self) -> str:
        return "https://api.anthropic.com/v1/messages"

    def build_headers(self) -> dict[str, str]:
        return {
            "Content-Type": "application/json",
            "x-api-key": self.api_key,
            "anthropic-version": "2023-06-01",
            "User-Agent": f"Autolingua Desktop/{HOST_APP_VERSION}",
        }

    def build_payload(
        self,
        text: str,
        source_language: str,
        target_language: str,
        system_prompt: str,
    ) -> dict[str, Any]:
        thinking, max_tokens = self._thinking_payload(for_chat=False)
        payload: dict[str, Any] = {
            "model": self.model,
            "max_tokens": max_tokens,
            "system": [{"type": "text", "text": system_prompt, "cache_control": {"type": "ephemeral"}}],
            "messages": [
                {"role": "user", "content": text},
            ],
            "temperature": 0.3,
        }
        if thinking is not None:
            payload["thinking"] = thinking
            if thinking.get("type") == "enabled":
                payload.pop("temperature", None)
        return payload

    def extract_translation(self, response_data: dict[str, Any]) -> str:
        content_list = response_data.get("content")
        if not isinstance(content_list, list) or not content_list:
            raise ValueError("Claudeレスポンスに 'content' が含まれていません。")
        texts: list[str] = []
        for block in content_list:
            if not isinstance(block, dict):
                raise ValueError("Claude content ブロックの形式が不正です。")
            if block.get("type") != "text":
                continue
            text_val = block.get("text")
            if isinstance(text_val, str):
                texts.append(text_val)
        if not texts:
            stop_reason = response_data.get("stop_reason")
            raise ValueError(f"Claudeレスポンスに有効な 'text' ブロックが含まれていません (stop_reason: {stop_reason})。")
        return "".join(texts).strip()

    def extract_custom_error(self, error_data: dict[str, Any] | None, status_code: int) -> str | None:
        if isinstance(error_data, dict):
            err = error_data.get("error")
            if isinstance(err, dict):
                msg = str(err.get("message", "")).strip()
                err_type = str(err.get("type", "")).strip()
                if status_code == 404 or err_type == "not_found_error" or "not_found" in err_type or "model:" in msg.lower():
                    return f"指定されたモデル '{self.model}' が見つかりません ({msg})"
                if status_code == 401 or err_type == "authentication_error" or "api-key" in msg.lower() or "permission" in msg.lower() or status_code == 403:
                    return f"APIキーが無効です ({msg})"
                if status_code == 429 or err_type == "rate_limit_error":
                    return f"Claude レート制限または残高不足です ({msg})"
                if msg:
                    return f"Claude エラー ({status_code}): {msg}"
        return None


class ClaudeProvider(BaseAiProvider):
    """Anthropic Claude AIプロバイダプラグイン。"""

    id = "claude"
    display_name = "Anthropic Claude"
    api_key_env = "ANTHROPIC_API_KEY"
    default_models = DEFAULT_CLAUDE_MODELS
    translator_class = ClaudeTranslator
