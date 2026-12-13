#!/usr/bin/env python3
"""Transcribe a local audio/video file with OpenAI's gpt-transcribe model."""

from __future__ import annotations

import argparse
import json
import os
import sys
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[2]
try:
    from dotenv import load_dotenv

    load_dotenv(ROOT / ".env")
except ImportError:
    # Environment variables can also be provided directly by the shell.
    pass

try:
    from openai import OpenAI
except ImportError:
    print(
        "Missing dependency. Install it with: "
        "python -m pip install -r integrations/openai-speech/requirements.txt",
        file=sys.stderr,
    )
    raise SystemExit(2)


MAX_UPLOAD_BYTES = 25 * 1024 * 1024
SUPPORTED_SUFFIXES = {
    ".flac", ".mp3", ".mp4", ".mpeg", ".mpga", ".m4a", ".ogg", ".wav", ".webm"
}


def split_csv(value: str | None) -> list[str]:
    """Parse a comma-separated CLI value into clean, non-empty entries."""
    if not value:
        return []
    return [item.strip() for item in value.split(",") if item.strip()]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Transcribe a recorded audio/video file to UTF-8 text."
    )
    parser.add_argument("--input", required=True, help="Path to audio/video file.")
    parser.add_argument(
        "--output",
        help="Transcript output path (default: same input name with .txt extension).",
    )
    language = parser.add_mutually_exclusive_group()
    language.add_argument(
        "--language",
        help="One ISO language code (for example az, en, de, ru, or tr).",
    )
    language.add_argument(
        "--languages",
        help="Comma-separated language hints, for example az,en. "
        "Leave both unset for automatic detection.",
    )
    parser.add_argument(
        "--prompt",
        help="Optional context about the recording to improve recognition.",
    )
    parser.add_argument(
        "--keywords",
        help="Comma-separated names or technical terms likely to be spoken.",
    )
    parser.add_argument(
        "--metadata-output",
        help="Optional path for JSON metadata, including detected languages.",
    )
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    source = Path(args.input).expanduser().resolve()

    if not source.is_file():
        print(f"Input file not found: {source}", file=sys.stderr)
        return 2
    if source.suffix.lower() not in SUPPORTED_SUFFIXES:
        print(
            "Unsupported file extension. Supported: "
            + ", ".join(sorted(SUPPORTED_SUFFIXES)),
            file=sys.stderr,
        )
        return 2

    file_size = source.stat().st_size
    if file_size > MAX_UPLOAD_BYTES:
        print(
            "Input exceeds the 25 MiB upload limit. Compress the file or split it "
            "at a natural pause, then transcribe each part separately.",
            file=sys.stderr,
        )
        return 2

    if not os.getenv("OPENAI_API_KEY"):
        print(
            "OPENAI_API_KEY is not set. Set it in your environment or in a local "
            ".env file at the repository root. Never commit the key to GitHub.",
            file=sys.stderr,
        )
        return 2

    output = (
        Path(args.output).expanduser().resolve()
        if args.output
        else source.with_suffix(".txt")
    )
    output.parent.mkdir(parents=True, exist_ok=True)

    request: dict[str, Any] = {"model": "gpt-transcribe"}
    if args.prompt:
        request["prompt"] = args.prompt

    # gpt-transcribe accepts languages and keywords as additional body fields.
    extra_body: dict[str, list[str]] = {}
    language_hints = split_csv(args.languages) or split_csv(args.language)
    keywords = split_csv(args.keywords)
    if language_hints:
        extra_body["languages"] = language_hints
    if keywords:
        extra_body["keywords"] = keywords
    if extra_body:
        request["extra_body"] = extra_body

    try:
        client = OpenAI()
        with source.open("rb") as audio_file:
            result = client.audio.transcriptions.create(
                file=audio_file,
                **request,
            )

        transcript = getattr(result, "text", None)
        if not isinstance(transcript, str) or not transcript.strip():
            print("The API returned no transcript text.", file=sys.stderr)
            return 1

        output.write_text(transcript.strip() + "\n", encoding="utf-8")
        print(f"Transcript saved: {output}")

        detected = getattr(result, "languages", None) or []
        detected_codes = [
            item.get("code") if isinstance(item, dict) else getattr(item, "code", None)
            for item in detected
        ]
        detected_codes = [code for code in detected_codes if code]

        if args.metadata_output:
            metadata_path = Path(args.metadata_output).expanduser().resolve()
            metadata_path.parent.mkdir(parents=True, exist_ok=True)
            metadata_path.write_text(
                json.dumps(
                    {
                        "model": "gpt-transcribe",
                        "source_file": source.name,
                        "transcript_file": str(output),
                        "detected_languages": detected_codes,
                    },
                    ensure_ascii=False,
                    indent=2,
                )
                + "\n",
                encoding="utf-8",
            )
            print(f"Metadata saved: {metadata_path}")

        if detected_codes:
            print("Detected language(s): " + ", ".join(detected_codes))
        return 0

    except Exception as exc:
        print(f"Transcription failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
