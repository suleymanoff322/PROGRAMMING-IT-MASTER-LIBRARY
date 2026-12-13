from __future__ import annotations

import json
import os
import sys
import tempfile
import unittest
from pathlib import Path
from types import SimpleNamespace
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import transcribe  # noqa: E402


class TranscriptionCliTests(unittest.TestCase):
    def test_multilingual_hints_and_keywords_are_sent_to_api(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            root = Path(temp_dir)
            audio = root / "sample.mp3"
            output = root / "result.txt"
            metadata = root / "result.json"
            audio.write_bytes(b"mock audio bytes")

            client = unittest.mock.Mock()
            client.audio.transcriptions.create.return_value = SimpleNamespace(
                text="Salam, this is an API lesson.",
                languages=[{"code": "az"}, {"code": "en"}],
            )

            argv = [
                "transcribe.py",
                "--input", str(audio),
                "--output", str(output),
                "--metadata-output", str(metadata),
                "--languages", "az,en",
                "--keywords", "OpenAI,Python,API",
                "--prompt", "An IT lesson.",
            ]
            with patch.dict(os.environ, {"OPENAI_API_KEY": "test-key"}), \
                 patch.object(sys, "argv", argv), \
                 patch.object(transcribe, "OpenAI", return_value=client):
                self.assertEqual(transcribe.main(), 0)

            self.assertEqual(output.read_text(encoding="utf-8"), "Salam, this is an API lesson.\n")
            saved = json.loads(metadata.read_text(encoding="utf-8"))
            self.assertEqual(saved["detected_languages"], ["az", "en"])
            kwargs = client.audio.transcriptions.create.call_args.kwargs
            self.assertEqual(kwargs["model"], "gpt-transcribe")
            self.assertEqual(kwargs["prompt"], "An IT lesson.")
            self.assertEqual(
                kwargs["extra_body"],
                {
                    "languages": ["az", "en"],
                    "keywords": ["OpenAI", "Python", "API"],
                },
            )

    def test_unsupported_extension_is_rejected(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            audio = Path(temp_dir) / "notes.txt"
            audio.write_text("not audio", encoding="utf-8")
            with patch.object(sys, "argv", ["transcribe.py", "--input", str(audio)]):
                self.assertEqual(transcribe.main(), 2)

    def test_missing_api_key_is_reported_without_api_call(self) -> None:
        with tempfile.TemporaryDirectory() as temp_dir:
            audio = Path(temp_dir) / "sample.wav"
            audio.write_bytes(b"mock audio bytes")
            with patch.dict(os.environ, {}, clear=True), \
                 patch.object(sys, "argv", ["transcribe.py", "--input", str(audio)]), \
                 patch.object(transcribe, "OpenAI") as client:
                self.assertEqual(transcribe.main(), 2)
                client.assert_not_called()


if __name__ == "__main__":
    unittest.main()
