#!/usr/bin/env python3
"""Validate the bilingual 00:00 Message Roblox Shorts production package."""
from __future__ import annotations

import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCALES = ("en", "de")


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def srt_cue_count(path: Path) -> int:
    raw = path.read_text(encoding="utf-8").strip()
    if not raw:
        return 0
    blocks = re.split(r"\n\s*\n", raw)
    for index, block in enumerate(blocks, start=1):
        lines = block.splitlines()
        if len(lines) < 3 or lines[0].strip() != str(index):
            raise ValueError(f"{path}: malformed SRT cue {index}")
        if not re.match(r"^\d{2}:\d{2}:\d{2},\d{3} --> \d{2}:\d{2}:\d{2},\d{3}$", lines[1]):
            raise ValueError(f"{path}: invalid timestamp in cue {index}")
    return len(blocks)


def main() -> None:
    storyboard = load_json(ROOT / "storyboard.json")
    scenes = storyboard["scenes"]
    if len(scenes) != 6:
        raise SystemExit(f"Expected 6 scenes, got {len(scenes)}")

    cursor = 0
    for scene in scenes:
        if scene["start"] != cursor:
            raise SystemExit(f"Scene {scene['id']} starts at {scene['start']}, expected {cursor}")
        if scene["duration"] <= 0:
            raise SystemExit(f"Scene {scene['id']} has non-positive duration")
        cursor += scene["duration"]
    if cursor != storyboard["runtime_seconds"] or cursor != 45:
        raise SystemExit(f"Storyboard runtime mismatch: total={cursor}")

    locale_data = {}
    for locale in LOCALES:
        folder = ROOT / "locales" / locale
        captions = load_json(folder / "captions.json")
        if captions["locale"] != locale:
            raise SystemExit(f"Locale mismatch in {folder / 'captions.json'}")
        cues = captions["cues"]
        if len(cues) != 9:
            raise SystemExit(f"{locale}: expected 9 caption cues, got {len(cues)}")
        ids = [cue["id"] for cue in cues]
        if len(ids) != len(set(ids)):
            raise SystemExit(f"{locale}: duplicate caption cue ids")
        for cue in cues:
            if not (0 <= cue["start"] < cue["end"] <= 45):
                raise SystemExit(f"{locale}: invalid timing for {cue['id']}")
            if not cue["text"].strip():
                raise SystemExit(f"{locale}: empty text for {cue['id']}")
        count = srt_cue_count(folder / "captions.srt")
        if count != len(cues):
            raise SystemExit(f"{locale}: SRT has {count} cues but JSON has {len(cues)}")
        dialogue_count = srt_cue_count(folder / "dialogue-only.srt")
        if dialogue_count != 5:
            raise SystemExit(f"{locale}: expected 5 dialogue-only subtitle cues, got {dialogue_count}")
        script = ROOT / f"script-{locale}.md"
        if not script.exists() or not script.read_text(encoding="utf-8").strip():
            raise SystemExit(f"Missing or empty script: {script}")
        voice = folder / "voice-direction.md"
        if not voice.exists() or not voice.read_text(encoding="utf-8").strip():
            raise SystemExit(f"Missing voice direction: {voice}")
        locale_data[locale] = cues

    en_ids = [cue["id"] for cue in locale_data["en"]]
    de_ids = [cue["id"] for cue in locale_data["de"]]
    if en_ids != de_ids:
        raise SystemExit("English and German subtitle cues are not aligned by ID")

    for en_cue, de_cue in zip(locale_data["en"], locale_data["de"]):
        if en_cue["start"] != de_cue["start"] or en_cue["end"] != de_cue["end"]:
            raise SystemExit(f"Subtitle timing differs between EN and DE for {en_cue['id']}")

    print("Localization validation passed.")
    print(f"Scenes: {len(scenes)} | Runtime: {cursor}s | EN cues: 9 | DE cues: 9 | Dialogue cues: 5 per language")
    print("English and German exports are independently defined and timing-aligned.")


if __name__ == "__main__":
    main()
