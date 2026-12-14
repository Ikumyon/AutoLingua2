from __future__ import annotations

from typing import Any
import json
from urllib.parse import quote

from autolingua2.ir.translation import ThinkingLevel
from autolingua2.plugins.contracts import (
    HOST_APP_VERSION,
    BaseAiProvider, BaseHttpTranslator, ChatMessage, ChatReply, ChatToolCall,
    object_value, string_value, TranslationUsage, usage_number,
)


class OpenAiTranslator(BaseHttpTranslator):
    """OpenAI API用の翻訳トランスレーター（BaseHttpTranslatorの差分のみ実装）。"""

    supports_chat = True
    chat_image_types = ("image/png", "image/jpeg", "image/webp", "image/gif")

    @property
    def chat_model_endpoint(self) -> str:
        # The official endpoint currently does not expose capacity; unknown is valid.
        return f"https://api.openai.com/v1/models/{quote(self.model, safe='')}"

    def is_chat_context_error(self, data: dict[str, Any], status_code: int) -> bool:
        error = data.get("error")
        return (status_code == 400 and isinstance(error, dict)
                and error.get("code") == "context_length_exceeded")

    def _is_reasoning_model(self) -> bool:
        return self.model.startswith(("gpt-5", "gpt-6", "o1", "o3", "o4"))

    def _supports_reasoning_effort(self) -> bool:
        return (
            self._is_reasoning_model()
            and not self.model.startswith(("o1-mini", "o1-preview"))
            and "pro" not in self.model
            and "chat" not in self.model
        )

    def _reasoning_effort(self, *, for_chat: bool = False) -> str | None:
        if not self._supports_reasoning_effort():
            return None
        if for_chat and self.thinking == ThinkingLevel.AUTO:
            return None
        mapping = {
            ThinkingLevel.AUTO: "low",
            ThinkingLevel.OFF: "none",
            ThinkingLevel.LOW: "low",
            ThinkingLevel.MEDIUM: "medium",
            ThinkingLevel.HIGH: "high",
        }
        return mapping[self.thinking]

    def build_summary_payload(self, messages: list[ChatMessage], instructions: str,
                              output_tokens: int) -> dict[str, Any]:
        payload = self.build_chat_payload(messages, instructions, [], [])
        payload["max_completion_tokens"] = output_tokens
        if self._supports_reasoning_effort():
            payload["reasoning_effort"] = "low"
        return payload

    def extract_usage(self, data: dict[str, Any]) -> TranslationUsage:
        usage = data.get("usage")
        if not isinstance(usage, dict):
            return TranslationUsage()
        return TranslationUsage(
            input_tokens=usage_number(usage, "prompt_tokens"), output_tokens=usage_number(usage, "completion_tokens"),
            reasoning_tokens=usage_number(usage.get("completion_tokens_details"), "reasoning_tokens"),
            cache_read_tokens=usage_number(usage.get("prompt_tokens_details"), "cached_tokens"),
            cache_write_tokens=usage_number(usage.get("prompt_tokens_details"), "cache_write_tokens"),
        )

    def build_chat_payload(self, messages: list[ChatMessage], system_prompt: str,
                           tools: list[dict[str, Any]], continuation: list[dict[str, Any]]) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [{"role": "system", "content": system_prompt}]
            + [{"role": m.role, "content": ([{"type": "text", "text": m.content}]
                + [{"type": "image_url", "image_url": {"url": image.data_url}} for image in m.images]
                if m.images else m.content)} for m in messages] + continuation,
            "tools": [{"type": "function", "function": {
                "name": t["name"], "description": t["description"], "parameters": t["inputSchema"],
            }} for t in tools],
        }
        if not tools:
            payload.pop("tools")
        effort = self._reasoning_effort(for_chat=True)
        if effort is not None:
            payload["reasoning_effort"] = effort
        return payload

    def extract_chat_reply(self, data: dict[str, Any]) -> ChatReply:
        choices = data.get("choices")
        if not isinstance(choices, list) or not choices:
            raise ValueError("OpenAI: choices がありません。")
        choice = object_value(choices[0], "choice")
        if choice.get("finish_reason") == "length":
            raise ValueError("応答が出力上限に達しました。")
        message = object_value(choice.get("message"), "message")
        calls: list[ChatToolCall] = []
        for item in message.get("tool_calls", []):
            entry = object_value(item, "tool_call")
            function = object_value(entry.get("function"), "function")
            calls.append(ChatToolCall(
                string_value(entry.get("id"), "id"), string_value(function.get("name"), "name"),
                object_value(json.loads(string_value(function.get("arguments"), "arguments")), "arguments"),
            ))
        content = message.get("content")
        text = "" if content is None else string_value(content, "content")
        if not text and not calls:
            raise ValueError(str(message.get("refusal") or "AIの応答が空です。"))
        return ChatReply(text, calls, message)

    def chat_tool_result(self, call: ChatToolCall, result: dict[str, Any]) -> dict[str, Any]:
        return {"role": "tool", "tool_call_id": call.id, "content": json.dumps(result, ensure_ascii=False)}

    @property
    def endpoint(self) -> str:
        return "https://api.openai.com/v1/chat/completions"

    def build_headers(self) -> dict[str, str]:
        return {
            "Content-Type": "application/json",
            "Authorization": f"Bearer {self.api_key}",
            "User-Agent": f"Autolingua Desktop/{HOST_APP_VERSION}",
        }

    def build_payload(
        self,
        text: str,
        source_language: str,
        target_language: str,
        system_prompt: str,
    ) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": text},
            ],
            "temperature": 0.3,
        }
        if self._is_reasoning_model():
            payload.pop("temperature", None)
            effort = self._reasoning_effort(for_chat=False)
            if effort is not None:
                payload["reasoning_effort"] = effort
        return payload

    def extract_translation(self, response_data: dict[str, Any]) -> str:
        choices = response_data.get("choices")
        if not isinstance(choices, list) or not choices:
            raise ValueError("OpenAIレスポンスに 'choices' が含まれていません。")
        first_choice = choices[0]
        if not isinstance(first_choice, dict):
            raise ValueError("OpenAIレスポンスの choice 形式が不正です。")
        message = first_choice.get("message")
        if not isinstance(message, dict):
            raise ValueError("OpenAIレスポンスに 'message' が含まれていません。")
        content = message.get("content")
        if isinstance(content, str):
            stripped = content.strip()
            if stripped:
                return stripped
        refusal = message.get("refusal")
        if isinstance(refusal, str) and refusal.strip():
            raise ValueError(f"OpenAI 応答が拒否されました: {refusal.strip()}")
        if first_choice.get("finish_reason") == "length":
            raise ValueError("OpenAI 応答が出力上限に達しました。")
        if not isinstance(content, str):
            raise ValueError("OpenAIレスポンスの 'content' が文字列ではありません。")
        raise ValueError("OpenAIレスポンスの 'content' が空です。")

    def extract_custom_error(self, error_data: dict[str, Any] | None, status_code: int) -> str | None:
        if isinstance(error_data, dict):
            err = error_data.get("error")
            if isinstance(err, dict):
                msg = str(err.get("message", "")).strip()
                code = str(err.get("code", "")).strip()
                if status_code == 401 or code == "invalid_api_key":
                    return f"APIキーが無効です ({msg})"
                if status_code == 404 or code == "model_not_found" or "does not exist" in msg:
                    return f"指定されたモデル '{self.model}' が見つかりません ({msg})"
                if status_code == 429 or code == "insufficient_quota":
                    return f"OpenAI レート制限または残高不足です ({msg})"
                if msg:
                    return f"OpenAI エラー ({status_code}): {msg}"
        return None


class OpenAiProvider(BaseAiProvider):
    """OpenAI AIプロバイダプラグイン。"""

    id = "openai"
    display_name = "OpenAI"
    api_key_env = "OPENAI_API_KEY"
    default_models = (
        ("GPT-6.3 Astra", "gpt-6.3-astra"),
        ("GPT-6.2 Sol", "gpt-6.2-sol"),
        ("GPT-6.1 Terra", "gpt-6.1-terra"),
        ("GPT-6 Luna", "gpt-6-luna"),
    )
    translator_class = OpenAiTranslator
