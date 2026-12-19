import base64
import json
from typing import Any
from urllib.parse import urlsplit

from autolingua2.plugins.api import AiSetupOption, PluginContext, PluginContribution, UIContribution
from autolingua2.services.ai_providers.base import (
    TRANSLATION_INSTRUCTIONS,
    BaseAiProvider,
    BaseHttpTranslator,
    TranslationProviderError,
)


MODEL_ID = "plamo-3-translate-8b"
KEY_PREFIX = "plamo_"


class PLaMoTranslator(BaseHttpTranslator):
    def _parse_connection_key(self) -> tuple[str, str]:
        key = self.api_key.strip()
        if not key.startswith(KEY_PREFIX):
            raise TranslationProviderError("PLaMo の接続用 API キー（plamo_...）を入力してください。")
        encoded = key[len(KEY_PREFIX):]
        padded = encoded + "=" * (-len(encoded) % 4)
        try:
            raw = base64.urlsafe_b64decode(padded.encode("ascii"))
            data = json.loads(raw.decode("utf-8"))
        except Exception as exc:
            raise TranslationProviderError("PLaMo の接続用 API キーの形式が正しくありません。") from exc
        if not isinstance(data, dict):
            raise TranslationProviderError("PLaMo の接続用 API キーの形式が正しくありません。")
        raw_url = data.get("url")
        token = data.get("token")
        if not isinstance(raw_url, str) or not raw_url.strip() or not isinstance(token, str) or not token.strip():
            raise TranslationProviderError("PLaMo の接続用 API キーの形式が正しくありません。")
        base_url = raw_url.strip().rstrip("/")
        url = urlsplit(base_url)
        if (
            url.scheme != "https"
            or not url.hostname
            or url.username is not None
            or url.query
            or url.fragment
        ):
            raise TranslationProviderError("PLaMo の接続先 URL が不正です。")
        return base_url, token.strip()

    @property
    def endpoint(self) -> str:
        base_url, _ = self._parse_connection_key()
        return f"{base_url}/translate"

    def build_headers(self) -> dict[str, str]:
        _, token = self._parse_connection_key()
        return {"Authorization": f"Bearer {token}", "Content-Type": "application/json"}

    def build_payload(
        self, text: str, source_language: str, target_language: str, system_prompt: str,
    ) -> dict[str, Any]:
        if self.model != MODEL_ID:
            raise TranslationProviderError(f"PLaMo API のモデルには {MODEL_ID} を指定してください。")
        payload: dict[str, Any] = {"text": text, "source": source_language, "target": target_language}
        if system_prompt.startswith(TRANSLATION_INSTRUCTIONS):
            request = json.loads(text)
            payload.update(
                id=request["id"],
                text=request["target_text"],
                glossary=[{"source": source, "target": target} for source, target in request["terms"]],
            )
        return payload

    def extract_translation(self, response_data: dict[str, Any]) -> str:
        translation = response_data.get("translation")
        if not isinstance(translation, str) or not translation.strip():
            raise TranslationProviderError("PLaMo API から訳文を取得できませんでした。")
        if "id" in response_data:
            return json.dumps({"id": response_data["id"], "translation": translation}, ensure_ascii=False)
        return translation

    def extract_custom_error(self, error_data: dict[str, Any] | None, status_code: int) -> str | None:
        detail = error_data.get("detail") if error_data else None
        return detail if isinstance(detail, str) else None


class PLaMoProvider(BaseAiProvider):
    id = "plamo"
    display_name = "PLaMo Translate"
    api_key_env = "PLAMO_API_KEY"
    default_models = (("PLaMo 3 Translate 8B", MODEL_ID),)
    translator_class = PLaMoTranslator


def register(context: PluginContext) -> None:
    context.register(
        PluginContribution(
            id="plamo",
            provider=PLaMoProvider(),
            ui=UIContribution(
                ai_setup=AiSetupOption(
                    provider_id="plamo",
                    title="PLaMo Translate",
                    description="translate.ipynb で発行した API キーを貼り付けます。",
                    mode="common",
                ),
            ),
        )
    )
