import json
import os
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


class PLaMoTranslator(BaseHttpTranslator):
    @property
    def endpoint(self) -> str:
        base = os.environ.get("PLAMO_API_URL", "http://127.0.0.1:8000").strip().rstrip("/")
        url = urlsplit(base)
        loopback = url.scheme == "http" and url.hostname in {"localhost", "127.0.0.1", "::1"}
        if (not url.hostname or not (loopback or url.scheme == "https")
                or url.username is not None or url.query or url.fragment):
            raise TranslationProviderError("PLAMO_API_URL に HTTPS またはローカルの HTTP URL を指定してください。")
        return f"{base}/translate"

    def build_headers(self) -> dict[str, str]:
        return {"Authorization": f"Bearer {self.api_key}", "Content-Type": "application/json"}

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
    api_key_env = "PLAMO_API_TOKEN"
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
                    description="translate.ipynb の API トークンを入力します。Colab の URL は PLAMO_API_URL に設定します。",
                    mode="common",
                ),
            ),
        )
    )
