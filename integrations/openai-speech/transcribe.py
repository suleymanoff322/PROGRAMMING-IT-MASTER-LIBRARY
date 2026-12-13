#!/usr/bin/env python3
"""Transcribe a local audio/video file with OpenAI's current gpt-transcribe model."""

from __future__ import annotations

import argparse
import os
import sys
from pathlib import Path
from typing import Any

try:
    from dotenv import load_dotenv

    load_dotenv()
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


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Transcribe a recorded audio/video file to UTF-8 text."
    )
    parser.add_argument("--input", required=True, help="Path to audio/video file.")
    parser.add_argument(
        "--output",
        help="Transcript output path (default: same input name with .txt extension).",
    )
    parser.add_argument(
        "--language",
        help="Optional ISO language code, for example az, en, de, ru, or tr. "
        "Leave unset for automatic language detection.",
    )
    parser.add_argument(
        "--prompt",
        help="Optional short context or terminology hint to improve recognition.",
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
            ".env file. Never commit the key to GitHub.",
            file=sys.stderr,
        )
        return 2

    output = (
        Path(args.output).expanduser()
        if args.output
        else source.with_suffix(".txt")
    )
    output.parent.mkdir(parents=True, exist_ok=True)

    request: dict[str, Any] = {"model": "gpt-transcribe"}
    if args.prompt:
        request["prompt"] = args.prompt
    if args.language:
        request["languages"] = [args.language]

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
        print(f"Transcript saved: {output.resolve()}")
        detected = getattr(result, "languages", None)
        if detected:
            print(f"Detected language metadata: {detected}")
        return 0

    except Exception as exc:  # Surface actionable API/network errors to the caller.
        print(f"Transcription failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
