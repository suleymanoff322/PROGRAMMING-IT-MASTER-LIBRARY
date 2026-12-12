#!/usr/bin/env python3
"""Render one localized 45-second 00:00 Message Short with FFmpeg."""
from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DURATIONS = (5, 6, 8, 11, 9, 6)
SCENE_NAMES = tuple(f"scene{i:02d}.mp4" for i in range(1, 7))
TRANSITION_DURATION = 0.18
# Match the storyboard: short dissolves for the opening/continuity beats,
# hard cuts for the empty-room reveal (S03→S04) and final cliffhanger (S05→S06).
HARD_CUT_BEFORE_SCENE = {3, 5}
RUNTIME = sum(DURATIONS)


def filter_path(path: Path) -> str:
    """Escape a path for FFmpeg's filtergraph option parser."""
    value = str(path.resolve())
    return value.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def probe_video(path: Path) -> tuple[Fraction, int, int]:
    """Return source frame rate and dimensions without forcing frame-rate conversion."""
    result = subprocess.run(
        [
            "ffprobe", "-v", "error", "-select_streams", "v:0",
            "-show_entries", "stream=avg_frame_rate,r_frame_rate,width,height",
            "-of", "json", str(path),
        ],
        check=True, capture_output=True, text=True,
    )
    import json
    data = json.loads(result.stdout)
    streams = data.get("streams", [])
    if not streams:
        raise RuntimeError(f"No video stream found in {path}")
    stream = streams[0]
    rate = stream.get("avg_frame_rate")
    if not rate or rate == "0/0":
        rate = stream.get("r_frame_rate") or "0/0"
    fps = Fraction(rate)
    if fps <= 0:
        raise RuntimeError(f"Could not determine frame rate for {path}")
    return fps, int(stream["width"]), int(stream["height"])


def run_ffmpeg(
    locale: str,
    output: Path,
    scene_dir: Path,
    audio_dir: Path,
    caption_file: Path | None,
) -> None:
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

    if not shutil.which("ffprobe"):
        raise SystemExit("ffprobe was not found. Install FFmpeg before rendering.")
    source_fps, source_width, source_height = probe_video(scenes[0])
    for scene in scenes[1:]:
        fps, width, height = probe_video(scene)
        if fps != source_fps:
            raise SystemExit(f"Mixed frame rates: {scenes[0]} is {source_fps}, but {scene} is {fps}")
        if (width, height) != (source_width, source_height):
            raise SystemExit(
                f"Mixed source resolutions: {scenes[0]} is {source_width}x{source_height}, "
                f"but {scene} is {width}x{height}"
            )
    if source_width * 16 != source_height * 9:
        raise SystemExit(
            f"Expected vertical 9:16 source scenes, got {source_width}x{source_height}"
        )

    fps_text = f"{source_fps.numerator}/{source_fps.denominator}"
    gop = max(1, round(float(source_fps) * 2))
    if (source_width, source_height) == (540, 960):
        output_width, output_height = 540, 960
        quality_profile = "preview"
        subtitle_font_size, margin_lr, margin_bottom = 26, 65, 140
        video_preset, video_bitrate, video_maxrate, video_bufsize = "veryfast", "3M", "6M", "12M"
        audio_bitrate = "192k"
    else:
        output_width, output_height = 1080, 1920
        quality_profile = "shorts"
        subtitle_font_size, margin_lr, margin_bottom = 46, 130, 280
        video_preset, video_bitrate, video_maxrate, video_bufsize = "slow", "8M", "12M", "24M"
        audio_bitrate = "384k"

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
        audio_index += 1

    ambience = audio_dir / "ambience.wav"
    ambience_index = None
    if ambience.is_file():
        ambience_index = audio_index
        command += ["-i", str(ambience)]

    filters = []
    for i, duration in enumerate(DURATIONS):
        label = f"v{i}"
        filters.append(
            f"[{i}:v]"
            f"scale={output_width}:{output_height}:force_original_aspect_ratio=increase,"
            f"crop={output_width}:{output_height},setsar=1,"
            f"tpad=stop_mode=clone:stop_duration=1.0,"
            f"trim=duration={duration},setpts=PTS-STARTPTS,fps={fps_text},settb=AVTB,"
            f"format=yuv420p[{label}]"
        )

    # Build dissolves within each continuous story section, then concatenate
    # sections. The cut at S03→S04 is the empty-room reveal; the cut at
    # S05→S06 is the final cliffhanger. Grouping avoids feeding concat's
    # variable-frame-rate output into another xfade filter.
    def dissolve_group(indices, prefix):
        current_label = f"v{indices[0]}"
        elapsed = DURATIONS[indices[0]]
        for step, scene_index in enumerate(indices[1:], start=1):
            padded = f"{prefix}_pad{step}"
            next_label = f"{prefix}_fade{step}"
            filters.append(
                f"[{current_label}]tpad=stop_mode=clone:"
                f"stop_duration={TRANSITION_DURATION},"
                f"setpts=PTS-STARTPTS,settb=AVTB[{padded}]"
            )
            filters.append(
                f"[{padded}][v{scene_index}]xfade=transition=fade:"
                f"duration={TRANSITION_DURATION}:offset={elapsed:.3f},"
                f"fps={fps_text},settb=AVTB,format=yuv420p[{next_label}]"
            )
            current_label = next_label
            elapsed += DURATIONS[scene_index]
        return current_label

    opening_section = dissolve_group([0, 1, 2], "opening")
    hallway_section = dissolve_group([3, 4], "hallway")
    filters.append(
        f"[{opening_section}][{hallway_section}][v5]"
        f"concat=n=3:v=1:a=0,fps={fps_text},settb=AVTB,"
        "format=yuv420p[vout]"
    )
    current = "vout"

    # Localized phone messages are rendered into the 3D scene; dialogue captions
    # are optionally burned in below from the matching dialogue-only SRT.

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

    if ambience_index is None:
        filters.append(
            f"anullsrc=r=48000:cl=stereo,atrim=duration={RUNTIME}[ambience]"
        )
    else:
        filters.append(
            f"[{ambience_index}:a]aresample=48000,atrim=duration={RUNTIME},"
            "asetpts=PTS-STARTPTS,volume=0.90[ambience]"
        )

    filters.append("[dial]asplit=4[dial_music_sc][dial_sfx_sc][dial_amb_sc][dial_mix]")
    filters.append(
        "[music][dial_music_sc]sidechaincompress=threshold=0.025:ratio=8:"
        "attack=20:release=280[musicduck]"
    )
    # Duck transient effects as well as music while dialogue is active. Each
    # sidechain compressor receives its own split of the same dialogue stem.
    filters.append(
        "[sfx][dial_sfx_sc]sidechaincompress=threshold=0.035:ratio=6:"
        "attack=5:release=180[sfxduck]"
    )
    filters.append(
        "[ambience][dial_amb_sc]sidechaincompress=threshold=0.06:ratio=3:"
        "attack=80:release=520[ambduck]"
    )
    filters.append(
        "[dial_mix][musicduck][ambduck][sfxduck]amix=inputs=4:duration=longest:"
        "dropout_transition=0:normalize=0,alimiter=limit=0.95,"
        "loudnorm=I=-14:TP=-1.0:LRA=11,aresample=48000,"
        f"atrim=duration={RUNTIME}[aout]"
    )

    # Dialogue captions are burned into a consistent lower safe area. The
    # localized phone messages remain separately rendered in the 3D scene.
    video_current = current
    if caption_file and caption_file.is_file():
        sub_path = filter_path(caption_file)
        subtitle_style = (
            f"FontName=DejaVu Sans,FontSize={subtitle_font_size},Bold=1,"
            "PrimaryColour=&H00FFFFFF,OutlineColour=&H00000000,"
            "BorderStyle=1,Outline=3,Shadow=1,Alignment=2,"
            f"MarginL={margin_lr},MarginR={margin_lr},MarginV={margin_bottom},WrapStyle=2"
        )
        filters.append(
            f"[{video_current}]subtitles='{sub_path}':force_style='{subtitle_style}'[vsub]"
        )
        video_current = "vsub"
    filters.append(f"[{video_current}]format=yuv420p[vfinal]")

    command += [
        "-filter_complex", ";".join(filters),
        "-map", "[vfinal]", "-map", "[aout]",
        "-t", str(RUNTIME),
        "-c:v", "libx264", "-preset", video_preset, "-tune", "animation",
        "-b:v", video_bitrate, "-maxrate", video_maxrate,
        "-bufsize", video_bufsize,
        "-profile:v", "high", "-pix_fmt", "yuv420p", "-r", fps_text,
        "-g", str(gop), "-keyint_min", str(gop), "-sc_threshold", "0", "-bf", "2",
        "-flags", "+cgop",
        "-x264-params", "cabac=1:open-gop=0:scenecut=0",
        "-color_primaries", "bt709", "-color_trc", "bt709", "-colorspace", "bt709",
        "-c:a", "aac", "-profile:a", "aac_low", "-b:a", audio_bitrate,
        "-ar", "48000", "-ac", "2",
        "-map_metadata", "-1", "-movflags", "+faststart",
        str(output),
    ]

    print(
        f"Rendering {locale.upper()} version to {output} "
        f"({source_width}x{source_height} source @ {fps_text} fps; "
        f"{output_width}x{output_height} {quality_profile} output)",
        flush=True,
    )
    subprocess.run(command, check=True)

    quality_gate = ROOT.parent / "youtube-cinematic-pipeline" / "quality_gate.py"
    if quality_gate.is_file():
        subprocess.run(
            [
                sys.executable, str(quality_gate), "--profile", quality_profile,
                "--expected-duration", f"{RUNTIME:.3f}", str(output),
            ],
            check=True,
        )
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
    parser.add_argument(
        "--caption-file",
        type=Path,
        help="Optional localized dialogue-only SRT. Defaults to the project's locale SRT.",
    )
    parser.add_argument(
        "--no-burn-captions",
        action="store_true",
        help="Keep captions as separate sidecar files instead of burning them into the video.",
    )
    args = parser.parse_args()
    caption_file = None if args.no_burn_captions else args.caption_file
    if not args.no_burn_captions and caption_file is None:
        candidate = ROOT / "locales" / args.locale / "dialogue-only.srt"
        caption_file = candidate if candidate.is_file() else None
    run_ffmpeg(args.locale, args.output, args.scene_dir, args.audio_dir, caption_file)


if __name__ == "__main__":
    main()
