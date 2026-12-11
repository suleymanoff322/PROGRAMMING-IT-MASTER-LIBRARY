#!/usr/bin/env python3
"""Render one localized 45-second 00:00 Message Short with FFmpeg."""
from __future__ import annotations

import argparse
import shutil
import subprocess
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DURATIONS = (5, 6, 8, 11, 9, 6.9)
SCENE_NAMES = tuple(f"scene{i:02d}.mp4" for i in range(1, 7))
TRANSITION_DURATION = 0.18
RUNTIME = sum(DURATIONS) - TRANSITION_DURATION * (len(DURATIONS) - 1)


def filter_path(path: Path) -> str:
    """Escape a path for FFmpeg's filtergraph option parser."""
    value = str(path.resolve())
    return value.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def run_ffmpeg(locale: str, output: Path, scene_dir: Path, audio_dir: Path) -> None:
    if not shutil.which("ffmpeg"):
        raise SystemExit("FFmpeg was not found. Install FFmpeg before rendering.")

    scenes = [scene_dir / name for name in SCENE_NAMES]
    missing = [str(path) for path in scenes if not path.is_file()]
    dialogue = audio_dir / f"dialogue-{locale}.wav"
    if not dialogue.is_file():
        missing.append(str(dialogue))
    if missing:
        joined = "\n  - ".join(missing)
        raise SystemExit("Required render inputs are missing:\n  - " + joined)

    output.parent.mkdir(parents=True, exist_ok=True)
    command = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "warning"]
    for path in scenes:
        command += ["-i", str(path)]

    dialogue_index = len(scenes)
    command += ["-i", str(dialogue)]
    audio_index = dialogue_index + 1

    music = audio_dir / "music.wav"
    music_index = None
    if music.is_file():
        music_index = audio_index
        command += ["-i", str(music)]
        audio_index += 1

    sfx = audio_dir / "sfx.wav"
    sfx_index = None
    if sfx.is_file():
        sfx_index = audio_index
        command += ["-i", str(sfx)]

    filters = []
    for i, duration in enumerate(DURATIONS):
        label = f"v{i}"
        filters.append(
            f"[{i}:v]"
            f"scale=1080:1920:force_original_aspect_ratio=increase,"
            f"crop=1080:1920,setsar=1,"
            f"tpad=stop_mode=clone:stop_duration=1.0,"
            f"trim=duration={duration},setpts=PTS-STARTPTS,fps=30,settb=AVTB,"
            f"format=yuv420p[{label}]"
        )

    # Short dissolves keep the six story beats connected and remove the abrupt
    # black/flash gaps. The climax cuts remain readable because the blend is brief.
    current = "v0"
    elapsed = DURATIONS[0]
    for i in range(1, len(DURATIONS)):
        offset = elapsed - i * TRANSITION_DURATION
        next_label = f"vx{i}"
        filters.append(
            f"[{current}][v{i}]xfade=transition=fade:"
            f"duration={TRANSITION_DURATION}:offset={offset:.3f},"
            f"format=yuv420p[{next_label}]"
        )
        current = next_label
        elapsed += DURATIONS[i]

    # Keep dialogue captions in the matching .srt sidecar; the localized phone
    # messages remain part of the artwork and stay visible in the image itself.
    filters.append(f"[{current}]format=yuv420p[vout]")

    filters.append(
        f"[{dialogue_index}:a]aresample=48000,atrim=duration={RUNTIME},"
        "asetpts=PTS-STARTPTS,volume=1.0[dial]"
    )

    if music_index is None:
        filters.append(
            f"anullsrc=r=48000:cl=stereo,atrim=duration={RUNTIME}[music]"
        )
    else:
        filters.append(
            f"[{music_index}:a]aresample=48000,atrim=duration={RUNTIME},"
            "asetpts=PTS-STARTPTS,volume=0.24[music]"
        )

    if sfx_index is None:
        filters.append(
            f"anullsrc=r=48000:cl=stereo,atrim=duration={RUNTIME}[sfx]"
        )
    else:
        filters.append(
            f"[{sfx_index}:a]aresample=48000,atrim=duration={RUNTIME},"
            "asetpts=PTS-STARTPTS,volume=0.85[sfx]"
        )

    filters.append("[dial]asplit=2[dial_sc][dial_mix]")
    filters.append(
        "[music][dial_sc]sidechaincompress=threshold=0.025:ratio=8:"
        "attack=20:release=280[musicduck]"
    )
    filters.append(
        "[dial_mix][musicduck][sfx]amix=inputs=3:duration=longest:"
        "dropout_transition=0:normalize=0,alimiter=limit=0.95,"
        f"atrim=duration={RUNTIME}[aout]"
    )

    command += [
        "-filter_complex", ";".join(filters),
        "-map", "[vout]", "-map", "[aout]",
        "-t", str(RUNTIME),
        "-c:v", "libx264", "-preset", "medium", "-crf", "19",
        "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", "30",
        "-c:a", "aac", "-b:a", "192k",
        "-movflags", "+faststart",
        str(output),
    ]

    print(f"Rendering {locale.upper()} version to {output}", flush=True)
    subprocess.run(command, check=True)
    print(f"Done: {output}", flush=True)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--locale", choices=("en", "de"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument(
        "--scene-dir",
        type=Path,
        default=ROOT / "assets" / "scenes",
    )
    parser.add_argument(
        "--audio-dir",
        type=Path,
        default=ROOT / "assets" / "audio",
    )
    args = parser.parse_args()
    run_ffmpeg(args.locale, args.output, args.scene_dir, args.audio_dir)


if __name__ == "__main__":
    main()
