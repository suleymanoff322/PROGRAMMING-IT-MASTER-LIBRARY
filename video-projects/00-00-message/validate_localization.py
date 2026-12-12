#!/usr/bin/env python3
"""Validate story, dialogue, subtitles and production timing for 00:00 Message."""
from __future__ import annotations

import ast
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LOCALES = ("en", "de")
TIMESTAMP = re.compile(
    r"^(\d{2}):(\d{2}):(\d{2}),(\d{3}) --> "
    r"(\d{2}):(\d{2}):(\d{2}),(\d{3})$"
)


def load_json(path: Path):
    with path.open("r", encoding="utf-8") as handle:
        return json.load(handle)


def load_assignment(path: Path, name: str):
    """Read one literal top-level Python assignment without importing the module."""
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    for node in tree.body:
        targets = []
        if isinstance(node, ast.Assign):
            targets = node.targets
        elif isinstance(node, ast.AnnAssign):
            targets = [node.target]
        if any(isinstance(target, ast.Name) and target.id == name for target in targets):
            return ast.literal_eval(node.value)
    raise ValueError(f"{path}: missing literal assignment for {name}")


def to_ms(seconds: float) -> int:
    return round(float(seconds) * 1000)


def parse_timestamp(value: str, path: Path, cue_number: int) -> tuple[int, int]:
    match = TIMESTAMP.match(value.strip())
    if not match:
        raise ValueError(f"{path}: invalid timestamp in cue {cue_number}")
    values = [int(part) for part in match.groups()]
    start = (((values[0] * 60) + values[1]) * 60 + values[2]) * 1000 + values[3]
    end = (((values[4] * 60) + values[5]) * 60 + values[6]) * 1000 + values[7]
    if start >= end:
        raise ValueError(f"{path}: cue {cue_number} has non-positive duration")
    return start, end


def parse_srt(path: Path) -> list[dict]:
    raw = path.read_text(encoding="utf-8").strip()
    if not raw:
        raise ValueError(f"{path}: SRT is empty")
    blocks = re.split(r"\n\s*\n", raw)
    cues = []
    for index, block in enumerate(blocks, start=1):
        lines = block.splitlines()
        if len(lines) < 3 or lines[0].strip() != str(index):
            raise ValueError(f"{path}: malformed SRT cue {index}")
        start, end = parse_timestamp(lines[1], path, index)
        text = "\n".join(lines[2:]).strip()
        if not text:
            raise ValueError(f"{path}: empty text in cue {index}")
        cues.append({"start_ms": start, "end_ms": end, "text": text})
    return cues


def normalize_text(value: str) -> str:
    return " ".join(value.split())


def compare_srt(path: Path, expected: list[dict]) -> None:
    # SRT cues are chronological even if an authoring file was originally
    # assembled by content category (phone messages vs dialogue).
    expected = sorted(expected, key=lambda cue: (cue["start"], cue["end"]))
    actual = parse_srt(path)
    if len(actual) != len(expected):
        raise ValueError(f"{path}: {len(actual)} cues; expected {len(expected)}")
    for index, (got, want) in enumerate(zip(actual, expected), start=1):
        if got["start_ms"] != to_ms(want["start"]):
            raise ValueError(f"{path}: cue {index} start differs from captions.json")
        if got["end_ms"] != to_ms(want["end"]):
            raise ValueError(f"{path}: cue {index} end differs from captions.json")
        if normalize_text(got["text"]) != normalize_text(want["text"]):
            raise ValueError(f"{path}: cue {index} text differs from captions.json")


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

    build_script = ROOT / "build_production.py"
    dialogue = load_assignment(build_script, "DIALOGUE")
    voices = load_assignment(build_script, "VOICES")
    phone_messages = load_assignment(build_script, "MESSAGES")
    blender_text = load_assignment(ROOT / "blender_production.py", "TEXT")
    message_keys = {
        "warning": "warning",
        "second_message": "room",
        "never_left": "never",
        "friend_phone": "friend",
    }
    blender_durations = load_assignment(ROOT / "blender_production.py", "DURATIONS")
    pillow_durations = load_assignment(build_script, "DURATIONS")
    expected_scene_durations = [scene["duration"] for scene in scenes]
    if list(blender_durations) != expected_scene_durations:
        raise SystemExit("Blender scene durations do not match storyboard")
    if list(pillow_durations) != expected_scene_durations:
        raise SystemExit("Fallback scene durations do not match storyboard")

    storyboard_dialogue_ids = []
    for scene in scenes:
        start_ms = scene["start"] * 1000
        end_ms = (scene["start"] + scene["duration"]) * 1000
        for cue_id in scene.get("spoken_lines", []):
            storyboard_dialogue_ids.append(cue_id)
            # Every spoken cue must exist in each locale and fit inside its scene.
            for locale in LOCALES:
                cues = load_json(ROOT / "locales" / locale / "captions.json")["cues"]
                match = next((cue for cue in cues if cue["id"] == cue_id), None)
                if match is None:
                    raise SystemExit(f"{locale}: storyboard dialogue {cue_id} is missing from captions")
                if match["type"] != "dialogue" or match["speaker"] is None:
                    raise SystemExit(f"{locale}: storyboard dialogue {cue_id} is not a speaker cue")
                if not (start_ms <= to_ms(match["start"]) < to_ms(match["end"]) <= end_ms):
                    raise SystemExit(f"{locale}: dialogue {cue_id} falls outside scene {scene['id']}")

    if len(storyboard_dialogue_ids) != len(set(storyboard_dialogue_ids)):
        raise SystemExit("Storyboard contains duplicate spoken-line IDs")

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
            raise SystemExit(f"{locale}: duplicate caption cue IDs")
        for cue in cues:
            if not (0 <= cue["start"] < cue["end"] <= 45):
                raise SystemExit(f"{locale}: invalid timing for {cue['id']}")
            if not cue["text"].strip():
                raise SystemExit(f"{locale}: empty text for {cue['id']}")
            if cue["type"] == "dialogue" and not cue.get("speaker"):
                raise SystemExit(f"{locale}: dialogue cue {cue['id']} has no speaker")
            if cue["type"] == "phone_message" and cue.get("speaker") is not None:
                raise SystemExit(f"{locale}: phone message {cue['id']} must not have a speaker")

        dialogue_cues = [cue for cue in cues if cue["type"] == "dialogue"]
        locale_dialogue_ids = [cue["id"] for cue in dialogue_cues]
        if locale_dialogue_ids != storyboard_dialogue_ids:
            raise SystemExit(
                f"{locale}: storyboard spoken lines {storyboard_dialogue_ids} "
                f"do not match dialogue captions {locale_dialogue_ids}"
            )

        # Check every visible phone message against both the Pillow fallback
        # and the primary Blender renderer. Case is ignored; punctuation and
        # wording must still match the localized captions.
        for cue in cues:
            if cue["type"] != "phone_message":
                continue
            key = message_keys.get(cue["id"])
            if key is None:
                raise SystemExit(f"{locale}: unknown phone-message cue {cue['id']}")
            expected_text = normalize_text(phone_messages[locale][key].replace("\\n", " "))
            blender_value = normalize_text(blender_text[locale][key].replace("\\n", " "))
            caption_value = normalize_text(cue["text"])
            if expected_text.casefold() != caption_value.casefold():
                raise SystemExit(f"{locale}: phone message {cue['id']} differs from caption text")
            if blender_value.casefold() != caption_value.casefold():
                raise SystemExit(f"{locale}: Blender phone message {cue['id']} differs from caption text")

        # Check exact words, speaker assignment and planned dialogue start times
        # against the neural voice generator's source data.
        expected_dialogue = []
        for speaker, lines in dialogue[locale].items():
            if speaker not in voices[locale]:
                raise SystemExit(f"{locale}: no configured TTS voice for {speaker}")
            for delay_ms, line in lines:
                expected_dialogue.append((delay_ms, speaker, line))
        expected_dialogue.sort(key=lambda item: item[0])
        actual_dialogue = sorted(
            (
                to_ms(cue["start"]),
                cue["speaker"].lower(),
                cue["text"],
            )
            for cue in dialogue_cues
        )
        expected_dialogue_rows = [
            (delay_ms, speaker, line)
            for delay_ms, speaker, line in expected_dialogue
        ]
        if actual_dialogue != expected_dialogue_rows:
            raise SystemExit(f"{locale}: TTS dialogue text/speaker/start times differ from captions")

        compare_srt(folder / "captions.srt", cues)
        compare_srt(folder / "dialogue-only.srt", dialogue_cues)

        script = ROOT / f"script-{locale}.md"
        if not script.exists() or not script.read_text(encoding="utf-8").strip():
            raise SystemExit(f"Missing or empty script: {script}")
        script_text = script.read_text(encoding="utf-8")
        for cue in dialogue_cues:
            if cue["speaker"] not in script_text:
                raise SystemExit(f"{locale}: script does not mention speaker {cue['speaker']}")
            if cue["text"] not in script_text:
                raise SystemExit(f"{locale}: script dialogue for {cue['id']} differs from actual TTS text")
        voice_direction = folder / "voice-direction.md"
        if not voice_direction.exists() or not voice_direction.read_text(encoding="utf-8").strip():
            raise SystemExit(f"Missing or empty voice direction: {voice_direction}")
        locale_data[locale] = cues

    en_ids = [cue["id"] for cue in locale_data["en"]]
    de_ids = [cue["id"] for cue in locale_data["de"]]
    if en_ids != de_ids:
        raise SystemExit("English and German subtitle cues are not aligned by ID")

    for en_cue, de_cue in zip(locale_data["en"], locale_data["de"]):
        if en_cue["start"] != de_cue["start"] or en_cue["end"] != de_cue["end"]:
            raise SystemExit(f"Subtitle timing differs between EN and DE for {en_cue['id']}")

    print("Localization and dialogue validation passed.")
    print(
        f"Scenes: {len(scenes)} | Runtime: {cursor}s | "
        f"EN/DE caption cues: 9 each | Spoken lines: {len(storyboard_dialogue_ids)} per language"
    )
    print("Storyboard, Blender/Pillow timing, TTS source, JSON captions and SRT files agree.")


if __name__ == "__main__":
    main()
