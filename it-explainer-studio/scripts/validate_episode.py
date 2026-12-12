#!/usr/bin/env python3
"""Validate an episode manifest and its visual/audio asset references."""
from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path

IMAGE_EXTENSIONS = {".png", ".jpg", ".jpeg", ".webp"}
VIDEO_EXTENSIONS = {".mp4", ".mov", ".m4v"}


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--episode-dir", required=True)
    parser.add_argument("--voice-config", default="it-explainer-studio/config/voices.json")
    parser.add_argument("--config-only", action="store_true", help="Do not require the visual assets yet.")
    args = parser.parse_args()

    episode_dir = Path(args.episode_dir).resolve()
    root = Path.cwd().resolve()
    manifest_path = episode_dir / "episode.json"
    voices_path = (root / args.voice_config).resolve()
    try:
        episode = json.loads(manifest_path.read_text(encoding="utf-8"))
        voices = json.loads(voices_path.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError) as exc:
        print(f"[error] {exc}", file=sys.stderr)
        return 1

    errors: list[str] = []
    for field in ("id", "title", "language", "format", "cast", "scenes"):
        if field not in episode:
            errors.append(f"Missing required field: {field}")

    language = episode.get("language")
    if language not in voices:
        errors.append(f"No language voice profile: {language}")

    cast = episode.get("cast", {})
    profiles = voices.get(language, {}).get("speakers", {})
    for speaker in cast:
        if speaker not in profiles:
            errors.append(f"Speaker '{speaker}' has no voice mapping for '{language}'")

    scenes = episode.get("scenes", [])
    seen: set[str] = set()
    total_minimum = 0.0
    dialogue_lines = 0
    for index, scene in enumerate(scenes, start=1):
        scene_id = str(scene.get("id", f"scene-{index}"))
        if scene_id in seen:
            errors.append(f"Duplicate scene id: {scene_id}")
        seen.add(scene_id)
        total_minimum += float(scene.get("minimum_duration_seconds", 0))
        visual = scene.get("visual_asset", "")
        if not visual:
            errors.append(f"{scene_id}: visual_asset is missing")
        else:
            candidate = (episode_dir / visual).resolve()
            try:
                candidate.relative_to(episode_dir)
            except ValueError:
                errors.append(f"{scene_id}: asset path escapes episode folder")
            else:
                if candidate.suffix.lower() not in IMAGE_EXTENSIONS | VIDEO_EXTENSIONS:
                    errors.append(f"{scene_id}: unsupported visual type {candidate.suffix}")
                if not args.config_only and not candidate.is_file():
                    errors.append(f"{scene_id}: missing visual file {visual}")
        for line_index, line in enumerate(scene.get("dialogue", []), start=1):
            dialogue_lines += 1
            if line.get("speaker") not in cast:
                errors.append(f"{scene_id} line {line_index}: speaker is not declared in cast")
            if not str(line.get("text", "")).strip():
                errors.append(f"{scene_id} line {line_index}: empty dialogue text")

    fmt = episode.get("format", {})
    if int(fmt.get("height", 0)) <= int(fmt.get("width", 0)):
        errors.append("Expected a vertical video format (height greater than width)")

    if errors:
        print("EPISODE VALIDATION FAILED")
        for error in errors:
            print(f" - {error}")
        return 1

    print("EPISODE VALIDATION PASSED")
    print(f"Episode: {episode['id']} | Language: {language} | Scenes: {len(scenes)}")
    print(f"Dialogue lines: {dialogue_lines} | Minimum planned runtime: {total_minimum:.1f}s")
    if args.config_only:
        missing = [scene["visual_asset"] for scene in scenes if not (episode_dir / scene["visual_asset"]).is_file()]
        if missing:
            print("Visual files still required before rendering:")
            for path in missing:
                print(f" - {path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
