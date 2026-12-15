from __future__ import annotations

from collections.abc import Sequence
import json
from typing import Any
from urllib.parse import quote
import urllib.error
import urllib.request

from autolingua2.ir.translation import ThinkingLevel
from autolingua2.plugins.contracts import (
    HOST_APP_VERSION,
    BaseAiProvider, BaseHttpTranslator, BatchJobState, BatchJobStatus,
    BatchRequestItem, BatchResultItem, ChatMessage, ChatReply, ChatToolCall,
    TranslationProviderError, object_value, string_value, TranslationUsage,
    usage_number, ChatCapacity,
)

DEFAULT_GEMINI_MODELS: tuple[tuple[str, str], ...] = (
    ("Gemini 4 Carbon", "gemini-4-carbon"),
    ("Gemini 4 Neon", "gemini-4-neon"),
    ("Gemini 4 Hydrogen", "gemini-4-hydrogen"),
    ("Gemini 3.8 Flash", "gemini-3.8-flash"),
)


class GeminiTranslator(BaseHttpTranslator):
    """Google Gemini API用の翻訳トランスレーター（BaseHttpTranslatorの差分のみ実装）。"""

    supports_chat = True
    chat_image_types = ("image/png", "image/jpeg", "image/webp")
    supports_batch = True

    @property
    def chat_model_endpoint(self) -> str:
        return f"https://generativelanguage.googleapis.com/v1beta/models/{quote(self.model, safe='')}"

    def extract_chat_capacity(self, data: dict[str, Any]) -> ChatCapacity | None:
        limit = usage_number(data, "inputTokenLimit")
        output = usage_number(data, "outputTokenLimit")
        if limit is None or limit <= 0:
            return None
        return ChatCapacity(limit, min(4096, output) if output else 4096)

    def is_chat_context_error(self, data: dict[str, Any], status_code: int) -> bool:
        error = data.get("error")
        if status_code != 400 or not isinstance(error, dict) or error.get("status") != "INVALID_ARGUMENT":
            return False
        message = str(error.get("message", "")).lower()
        return ("input token" in message and ("exceed" in message or "maximum" in message)
                or "exceeds the context window" in message)

    def _thinking_config(self, *, for_chat: bool = False) -> dict[str, Any] | None:
        level = self.thinking
        if for_chat and level == ThinkingLevel.AUTO:
            return None
        if self.model.startswith(("gemini-3", "gemini-4")):
            mapping = {
                ThinkingLevel.AUTO: "LOW",
                ThinkingLevel.OFF: "MINIMAL",
                ThinkingLevel.LOW: "LOW",
                ThinkingLevel.MEDIUM: "MEDIUM",
                ThinkingLevel.HIGH: "HIGH",
            }
            return {"thinkingLevel": mapping[level]}
        if self.model.startswith("gemini-2.5-flash"):
            budget = {
                ThinkingLevel.AUTO: 0,
                ThinkingLevel.OFF: 0,
                ThinkingLevel.LOW: 1024,
                ThinkingLevel.MEDIUM: 4096,
                ThinkingLevel.HIGH: 16384,
            }
            return {"thinkingBudget": budget[level]}
        if self.model.startswith("gemini-2.5-pro"):
            budget = {
                ThinkingLevel.AUTO: 128,
                ThinkingLevel.OFF: 128,
                ThinkingLevel.LOW: 1024,
                ThinkingLevel.MEDIUM: 4096,
                ThinkingLevel.HIGH: 16384,
            }
            return {"thinkingBudget": budget[level]}
        return None

    def build_summary_payload(self, messages: list[ChatMessage], instructions: str,
                              output_tokens: int) -> dict[str, Any]:
        payload = self.build_chat_payload(messages, instructions, [], [])
        generation: dict[str, Any] = {"maxOutputTokens": output_tokens}
        thinking = self._thinking_config()
        if thinking is not None:
            generation["thinkingConfig"] = thinking
        payload["generationConfig"] = generation
        return payload

    def extract_usage(self, data: dict[str, Any]) -> TranslationUsage:
        usage = data.get("usageMetadata")
        return TranslationUsage(
            input_tokens=usage_number(usage, "promptTokenCount"), output_tokens=usage_number(usage, "candidatesTokenCount"),
            reasoning_tokens=usage_number(usage, "thoughtsTokenCount"),
            cache_read_tokens=usage_number(usage, "cachedContentTokenCount"), reasoning_in_output=False,
        )

    def build_chat_payload(self, messages: list[ChatMessage], system_prompt: str,
                           tools: list[dict[str, Any]], continuation: list[dict[str, Any]]) -> dict[str, Any]:
        payload: dict[str, Any] = {
            "system_instruction": {"parts": [{"text": system_prompt}]},
            "contents": [{"role": "model" if m.role == "assistant" else "user",
                          "parts": [{"text": m.content}] + [
                              {"inlineData": {"mimeType": image.mime_type, "data": image.data}}
                              for image in m.images]} for m in messages] + continuation,
            "tools": [{"functionDeclarations": [{
                "name": t["name"], "description": t["description"], "parametersJsonSchema": t["inputSchema"],
            } for t in tools]}],
        }
        if not tools:
            payload.pop("tools")
        thinking = self._thinking_config(for_chat=True)
        if thinking is not None:
            payload["generationConfig"] = {"thinkingConfig": thinking}
        return payload

    def extract_chat_reply(self, data: dict[str, Any]) -> ChatReply:
        candidates = data.get("candidates")
        if not isinstance(candidates, list) or not candidates:
            raise ValueError("Gemini: 応答がありません（ブロックされた可能性があります）。")
        candidate = object_value(candidates[0], "candidate")
        if candidate.get("finishReason") not in (None, "STOP"):
            raise ValueError(f"Gemini: 応答が完了しませんでした: {candidate.get('finishReason')}")
        message = object_value(candidate.get("content"), "content")
        calls: list[ChatToolCall] = []
        texts: list[str] = []
        for item in message.get("parts", []):
            part = object_value(item, "part")
            if "functionCall" in part:
                function = object_value(part["functionCall"], "functionCall")
                name = string_value(function.get("name"), "name")
                calls.append(ChatToolCall(str(function.get("id", name)), name,
                                          object_value(function.get("args", {}), "args")))
            elif "text" in part and not part.get("thought"):
                texts.append(string_value(part["text"], "text"))
        if not texts and not calls:
            raise ValueError("AIの応答が空です。")
        return ChatReply("\n".join(texts), calls, message)

    def chat_tool_result(self, call: ChatToolCall, result: dict[str, Any]) -> dict[str, Any]:
        response: dict[str, Any] = {"name": call.name, "response": result}
        if call.id != call.name:
            response["id"] = call.id
        return {"role": "user", "parts": [{"functionResponse": response}]}

    @property
    def endpoint(self) -> str:
        return f"https://generativelanguage.googleapis.com/v1beta/models/{self.model}:generateContent"

    def build_headers(self) -> dict[str, str]:
        return {
            "Content-Type": "application/json",
            "x-goog-api-key": self.api_key,
            "User-Agent": f"Autolingua Desktop/{HOST_APP_VERSION}",
        }

    def build_payload(
        self,
        text: str,
        source_language: str,
        target_language: str,
        system_prompt: str,
    ) -> dict[str, Any]:
        generation: dict[str, Any] = {"temperature": 0.3}
        thinking = self._thinking_config()
        if thinking is not None:
            if self.model.startswith(("gemini-3", "gemini-4")):
                generation = {"thinkingConfig": thinking}
            else:
                generation["thinkingConfig"] = thinking
        return {
            "system_instruction": {
                "parts": [{"text": system_prompt}],
            },
            "contents": [
                {
                    "role": "user",
                    "parts": [{"text": text}],
                }
            ],
            "generationConfig": generation,
        }

    def extract_translation(self, response_data: dict[str, Any]) -> str:
        candidates = response_data.get("candidates")
        if not isinstance(candidates, list) or not candidates:
            raise ValueError("Geminiレスポンスに 'candidates' が含まれていません。")
        first_candidate = candidates[0]
        if not isinstance(first_candidate, dict):
            raise ValueError("Gemini candidate 形式が不正です。")
        content = first_candidate.get("content")
        if not isinstance(content, dict):
            raise ValueError("Geminiレスポンスに 'content' が含まれていません。")
        parts = content.get("parts")
        if not isinstance(parts, list) or not parts:
            raise ValueError("Geminiレスポンスに 'parts' が含まれていません。")
        texts: list[str] = []
        for part in parts:
            if not isinstance(part, dict):
                raise ValueError("Gemini part 形式が不正です。")
            if part.get("thought"):
                continue
            text_val = part.get("text")
            if isinstance(text_val, str):
                texts.append(text_val)
        if not texts:
            finish_reason = first_candidate.get("finishReason")
            raise ValueError(f"Geminiレスポンスに有効な 'text' パートが含まれていません (finishReason: {finish_reason})。")
        return "".join(texts).strip()

    def extract_custom_error(self, error_data: dict[str, Any] | None, status_code: int) -> str | None:
        if isinstance(error_data, dict):
            err = error_data.get("error")
            if isinstance(err, dict):
                msg = str(err.get("message", "")).strip()
                status_str = str(err.get("status", "")).strip()
                if status_code == 404 or status_str == "NOT_FOUND" or "not found" in msg.lower():
                    return f"指定されたモデル '{self.model}' が見つかりません ({msg})"
                if (
                    "api key not valid" in msg.lower()
                    or "api_key_invalid" in msg.lower()
                    or "unregistered callers" in msg.lower()
                    or status_code in (401, 403)
                ):
                    return f"APIキーが無効です ({msg})"
                if status_code == 429 or status_str == "RESOURCE_EXHAUSTED" or "quota" in msg.lower():
                    return f"Gemini レート制限または利用枠を超過しました ({msg})"
                if msg:
                    return f"Gemini エラー ({status_code}): {msg}"
        return None

    def _http_request(
        self,
        url: str,
        *,
        method: str = "GET",
        data: bytes | None = None,
        headers: dict[str, str] | None = None,
        timeout: float = 60.0,
    ) -> tuple[bytes, dict[str, str]]:
        req_headers = {"x-goog-api-key": self.api_key, "User-Agent": f"Autolingua Desktop/{HOST_APP_VERSION}"}
        if headers:
            req_headers.update(headers)
        request = urllib.request.Request(url, data=data, headers=req_headers, method=method)
        try:
            with urllib.request.urlopen(request, timeout=timeout) as response:
                resp_headers = {k.lower(): v for k, v in response.headers.items()}
                return response.read(), resp_headers
        except urllib.error.HTTPError as exc:
            raw_error = exc.read().decode("utf-8", errors="replace")
            raise TranslationProviderError(self._resolve_http_error(raw_error, exc.code)) from exc
        except urllib.error.URLError as exc:
            raise TranslationProviderError(f"Gemini Batch API 接続エラー: {exc.reason}") from exc
        except TimeoutError as exc:
            raise TranslationProviderError("Gemini Batch API リクエストがタイムアウトしました。") from exc

    def _upload_batch_jsonl(self, jsonl_bytes: bytes, display_name: str) -> str:
        start_headers = {
            "X-Goog-Upload-Protocol": "resumable",
            "X-Goog-Upload-Command": "start",
            "X-Goog-Upload-Header-Content-Length": str(len(jsonl_bytes)),
            "X-Goog-Upload-Header-Content-Type": "application/jsonl",
            "Content-Type": "application/json",
        }
        start_body = json.dumps({"file": {"display_name": display_name or "autolingua-batch"}}, ensure_ascii=False).encode("utf-8")
        _, resp_headers = self._http_request(
            "https://generativelanguage.googleapis.com/upload/v1beta/files",
            method="POST",
            data=start_body,
            headers=start_headers,
            timeout=60.0,
        )
        upload_url = resp_headers.get("x-goog-upload-url", "").strip()
        if not upload_url:
            raise TranslationProviderError("Gemini Files API からアップロードURLを取得できませんでした。")
        upload_headers = {
            "Content-Length": str(len(jsonl_bytes)),
            "X-Goog-Upload-Offset": "0",
            "X-Goog-Upload-Command": "upload, finalize",
        }
        raw_file_info, _ = self._http_request(
            upload_url,
            method="POST",
            data=jsonl_bytes,
            headers=upload_headers,
            timeout=120.0,
        )
        file_info = json.loads(raw_file_info.decode("utf-8"))
        file_obj = file_info.get("file") if isinstance(file_info, dict) else None
        file_name = (file_obj.get("name") if isinstance(file_obj, dict) else None) or (
            file_info.get("name") if isinstance(file_info, dict) else None
        )
        if not isinstance(file_name, str) or not file_name.strip():
            raise TranslationProviderError("Gemini Files API からファイル名を取得できませんでした。")
        return file_name.strip()

    def submit_batch(self, items: Sequence[BatchRequestItem], *, display_name: str = "") -> str:
        if not items:
            raise ValueError("バッチ送信対象が空です。")
        lines: list[str] = []
        for item in items:
            payload = self.build_payload(item.text, item.source_language, item.target_language, item.system_prompt)
            lines.append(json.dumps({"key": item.item_id, "request": payload}, ensure_ascii=False))
        jsonl_bytes = ("\n".join(lines) + "\n").encode("utf-8")
        file_name = self._upload_batch_jsonl(jsonl_bytes, display_name)
        batch_body = json.dumps({
            "batch": {
                "display_name": display_name or "autolingua-batch",
                "input_config": {"file_name": file_name},
            }
        }, ensure_ascii=False).encode("utf-8")
        raw_resp, _ = self._http_request(
            f"https://generativelanguage.googleapis.com/v1beta/models/{quote(self.model, safe='')}:batchGenerateContent",
            method="POST",
            data=batch_body,
            headers={"Content-Type": "application/json"},
            timeout=60.0,
        )
        data = json.loads(raw_resp.decode("utf-8"))
        batch_name = data.get("name") if isinstance(data, dict) else None
        if not isinstance(batch_name, str) or not batch_name.strip():
            raise TranslationProviderError("Gemini Batch API からバッチIDを取得できませんでした。")
        return batch_name.strip()

    def _get_batch_document(self, batch_id: str) -> dict[str, Any]:
        raw_resp, _ = self._http_request(
            f"https://generativelanguage.googleapis.com/v1beta/{batch_id.lstrip('/')}",
            method="GET",
            timeout=30.0,
        )
        data = json.loads(raw_resp.decode("utf-8"))
        if not isinstance(data, dict):
            raise TranslationProviderError("Gemini Batch API の応答形式が不正です。")
        return data

    @staticmethod
    def _dict_or_empty(value: Any) -> dict[str, Any]:
        return value if isinstance(value, dict) else {}

    def poll_batch(self, batch_id: str) -> BatchJobStatus:
        data = self._get_batch_document(batch_id)
        metadata = self._dict_or_empty(data.get("metadata"))
        raw_state = str(metadata.get("state") or data.get("state") or "").upper()
        state_map: dict[str, BatchJobState] = {
            "BATCH_STATE_UNSPECIFIED": "queued",
            "JOB_STATE_UNSPECIFIED": "queued",
            "BATCH_STATE_PENDING": "queued",
            "JOB_STATE_PENDING": "queued",
            "BATCH_STATE_RUNNING": "running",
            "JOB_STATE_RUNNING": "running",
            "BATCH_STATE_SUCCEEDED": "succeeded",
            "JOB_STATE_SUCCEEDED": "succeeded",
            "BATCH_STATE_FAILED": "failed",
            "JOB_STATE_FAILED": "failed",
            "BATCH_STATE_CANCELLED": "cancelled",
            "JOB_STATE_CANCELLED": "cancelled",
            "BATCH_STATE_CANCELLING": "cancelled",
            "JOB_STATE_CANCELLING": "cancelled",
            "BATCH_STATE_EXPIRED": "expired",
            "JOB_STATE_EXPIRED": "expired",
        }
        if raw_state not in state_map:
            if data.get("done") is True:
                state: BatchJobState = "failed" if data.get("error") else "succeeded"
            else:
                state = "running"
        else:
            state = state_map[raw_state]

        stats = self._dict_or_empty(metadata.get("batchStats"))

        def _int_stat(key: str) -> int:
            val = stats.get(key, 0)
            try:
                return int(val)
            except (TypeError, ValueError):
                return 0

        err_obj = data.get("error")
        error_msg = ""
        if isinstance(err_obj, dict):
            error_msg = str(err_obj.get("message", "")).strip()
        return BatchJobStatus(
            state=state,
            total_count=_int_stat("requestCount"),
            succeeded_count=_int_stat("successfulRequestCount"),
            failed_count=_int_stat("failedRequestCount"),
            error=error_msg,
        )

    def fetch_batch_results(self, batch_id: str) -> list[BatchResultItem]:
        data = self._get_batch_document(batch_id)
        metadata = self._dict_or_empty(data.get("metadata"))
        response_obj = self._dict_or_empty(data.get("response"))
        output_obj = self._dict_or_empty(metadata.get("output"))
        dest_obj = self._dict_or_empty(data.get("dest"))
        responses_file = (
            response_obj.get("responsesFile")
            or output_obj.get("responsesFile")
            or dest_obj.get("fileName")
            or ""
        )
        if not isinstance(responses_file, str) or not responses_file.strip():
            raise TranslationProviderError("Gemini Batch API の出力ファイル名が見つかりません。")
        raw_jsonl, _ = self._http_request(
            f"https://generativelanguage.googleapis.com/download/v1beta/{responses_file.strip().lstrip('/')}:download?alt=media",
            method="GET",
            timeout=120.0,
        )
        results: list[BatchResultItem] = []
        for line in raw_jsonl.decode("utf-8", errors="replace").splitlines():
            stripped = line.strip()
            if not stripped:
                continue
            entry = json.loads(stripped)
            if not isinstance(entry, dict):
                continue
            item_id = str(entry.get("key", ""))
            if not item_id:
                continue
            if "error" in entry and entry["error"] is not None:
                err = entry["error"]
                msg = str(err.get("message", err)) if isinstance(err, dict) else str(err)
                results.append(BatchResultItem(item_id=item_id, error=msg))
                continue
            resp = entry.get("response")
            if not isinstance(resp, dict):
                results.append(BatchResultItem(item_id=item_id, error="レスポンス形式が不正です。"))
                continue
            try:
                text = self.extract_translation(resp)
                usage = self.extract_usage(resp)
                results.append(BatchResultItem(item_id=item_id, text=text, usage=usage))
            except Exception as exc:
                results.append(BatchResultItem(item_id=item_id, error=str(exc)))
        return results

    def cancel_batch(self, batch_id: str) -> None:
        self._http_request(
            f"https://generativelanguage.googleapis.com/v1beta/{batch_id.lstrip('/')}:cancel",
            method="POST",
            data=b"{}",
            headers={"Content-Type": "application/json"},
            timeout=30.0,
        )


class GeminiProvider(BaseAiProvider):
    """Google Gemini AIプロバイダプラグイン。"""

    id = "gemini"
    display_name = "Google Gemini"
    api_key_env = "GEMINI_API_KEY"
    default_models = DEFAULT_GEMINI_MODELS
    translator_class = GeminiTranslator
