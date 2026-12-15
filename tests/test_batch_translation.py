from __future__ import annotations

import json
import tempfile
from pathlib import Path
from unittest.mock import patch

from PySide6.QtWidgets import QApplication, QToolButton

from autolingua2.ir.batch_translation import BatchRequestItem
from autolingua2.plugins.gemini.gemini import GeminiTranslator
from autolingua2.services.translation.batch_store import (
    BatchJobStore, PersistedBatchGroup, PersistedBatchJob, PersistedTone, PersistedUnitSnapshot,
)
from autolingua2.ui.ui_loader import load_ui


def _app() -> QApplication:
    app = QApplication.instance()
    return app if isinstance(app, QApplication) else QApplication([])


def test_gemini_batch_submit_poll_fetch_cancel() -> None:
    translator = GeminiTranslator(api_key="test-key", model="gemini-4-neon")
    calls: list[tuple[str, str, bytes | None]] = []

    def fake_http(url: str, *, method: str = "GET", data: bytes | None = None,
                  headers: dict[str, str] | None = None, timeout: float = 60.0):
        calls.append((method, url, data))
        if url.endswith("/upload/v1beta/files"):
            return b"{}", {"x-goog-upload-url": "https://upload.example/session1"}
        if url == "https://upload.example/session1":
            return json.dumps({"file": {"name": "files/in123"}}).encode("utf-8"), {}
        if url.endswith(":batchGenerateContent"):
            return json.dumps({"name": "batches/b999"}).encode("utf-8"), {}
        if url.endswith("/v1beta/batches/b999"):
            return json.dumps({
                "name": "batches/b999",
                "metadata": {
                    "state": "BATCH_STATE_SUCCEEDED",
                    "batchStats": {"requestCount": "2", "successfulRequestCount": "1", "failedRequestCount": "1"},
                    "output": {"responsesFile": "files/out456"},
                },
            }).encode("utf-8"), {}
        if "files/out456:download" in url:
            lines = [
                json.dumps({
                    "key": "g1:0",
                    "response": {
                        "candidates": [{"content": {"parts": [{"text": '{"id":"g1:0","translation":"テスト"}'}]}}],
                        "usageMetadata": {"promptTokenCount": 10, "candidatesTokenCount": 5},
                    },
                }),
                json.dumps({"key": "g2:0", "error": {"code": 500, "message": "Internal error"}}),
            ]
            return ("\n".join(lines) + "\n").encode("utf-8"), {}
        if url.endswith(":cancel"):
            return b"{}", {}
        raise AssertionError(f"Unexpected URL: {url}")

    with patch.object(translator, "_http_request", side_effect=fake_http):
        batch_id = translator.submit_batch([
            BatchRequestItem("g1:0", '{"target_text":"Test"}', "en", "ja", "sys"),
        ])
        assert batch_id == "batches/b999"

        status = translator.poll_batch(batch_id)
        assert status.state == "succeeded"
        assert status.total_count == 2
        assert status.succeeded_count == 1
        assert status.failed_count == 1

        results = translator.fetch_batch_results(batch_id)
        assert len(results) == 2
        assert results[0].item_id == "g1:0"
        assert results[0].text == '{"id":"g1:0","translation":"テスト"}'
        assert results[0].usage is not None
        assert results[0].usage.input_tokens == 10
        assert results[1].item_id == "g2:0"
        assert results[1].error == "Internal error"

        translator.cancel_batch(batch_id)
        assert calls[-1][0] == "POST"
        assert calls[-1][1].endswith("batches/b999:cancel")


def test_batch_job_store_roundtrip() -> None:
    _app()
    with tempfile.TemporaryDirectory() as tmp, patch(
        "autolingua2.services.translation.batch_store.qt_file_path", side_effect=lambda p: str(p)
    ):
        store = BatchJobStore(Path(tmp))
        job = PersistedBatchJob(
            job_id="job1",
            created_at="2026-12-15 18:00:00",
            project_key="proj1",
            language_code="ja",
            stage=1,
            state="queued",
            provider_id="gemini",
            model_id="gemini-4-neon",
            thinking="auto",
            remote_batch_id="batches/b1",
            source_language="en",
            target_language="ja",
            source_language_name="English",
            target_language_name="日本語",
            adapter_id="paratranz",
            game_id="generic",
            additional_instructions="",
            review_enabled=True,
            groups=[
                PersistedBatchGroup(
                    group_id="grp1",
                    unit_ids=["u1"],
                    parts=["Hello"],
                    protected_text="Hello",
                    restorations={"u1": {}},
                    control_tokens=[],
                    tone=PersistedTone("t1", "常体", "常体で"),
                    conditions="cond",
                    previous_snapshots={"u1": PersistedUnitSnapshot("", "untranslated")},
                    request_mappings=[{}],
                )
            ],
            total_count=1,
        )
        store.save(job)
        loaded = store.load_all("proj1")
        assert len(loaded) == 1
        assert loaded[0].job_id == "job1"
        assert loaded[0].groups[0].tone is not None
        assert loaded[0].groups[0].tone.name == "常体"


def test_ui_xml_valid() -> None:
    import xml.etree.ElementTree as ET
    mw_tree = ET.parse("ui/MainWindow.ui")
    btn = mw_tree.find(".//widget[@name='buttonTranslateAll']")
    assert btn is not None and btn.attrib.get("class") == "QToolButton"
    dlg_tree = ET.parse("ui/dialogs/BatchJobsDialog.ui")
    assert dlg_tree.find(".//widget[@name='tableJobs']") is not None
