#!/usr/bin/env python3
"""Render 15 short clips into a vertical film with soft video/audio transitions."""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

FPS = 30
WIDTH, HEIGHT = 1080, 1920
TRANSITION = 0.35
CAPTION_FILE = Path(__file__).with_name("captions.json")


def run(cmd: list[str]) -> None:
    print("+", " ".join(cmd), flush=True)
    subprocess.run(cmd, check=True)


def probe_duration(path: Path) -> float:
    result = subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "format=duration",
         "-of", "default=noprint_wrappers=1:nokey=1", str(path)],
        check=True, capture_output=True, text=True
    )
    value = float(result.stdout.strip())
    if value <= 0:
        raise ValueError(f"Invalid duration for {path}")
    return value


def escape_sub_path(path: Path) -> str:
    # FFmpeg subtitles filter escaping for Windows and POSIX paths.
    return str(path.resolve()).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--input-dir", type=Path, required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--music", type=Path)
    parser.add_argument("--burn-captions", action="store_true", default=True)
    args = parser.parse_args()

    clips = [args.input_dir / f"scene{i:02d}.mp4" for i in range(1, 16)]
    missing = [str(p) for p in clips if not p.is_file()]
    if missing:
        raise FileNotFoundError("Missing source clips:\n" + "\n".join(missing))

    captions = json.loads(CAPTION_FILE.read_text(encoding="utf-8"))
    if len(captions) != len(clips):
        raise ValueError("captions.json must contain exactly 15 captions")

    durations = [probe_duration(p) for p in clips]
    # Keep transitions shorter than the shortest source clip.
    transition = min(TRANSITION, max(0.12, min(durations) / 4))
    timeline_starts: list[float] = [0.0]
    for i in range(1, len(durations)):
        timeline_starts.append(timeline_starts[-1] + durations[i - 1] - transition)

    total = sum(durations) - transition * (len(durations) - 1)
    args.output.parent.mkdir(parents=True, exist_ok=True)

    filters: list[str] = []
    for i in range(len(clips)):
        filters.append(
            f"[{i}:v]scale={WIDTH}:{HEIGHT}:force_original_aspect_ratio=increase,"
            f"crop={WIDTH}:{HEIGHT},setsar=1,fps={FPS},format=yuv420p,"
            f"settb=AVTB[v{i}]"
        )
        filters.append(
            f"[{i}:a]aresample=48000,aformat=sample_fmts=fltp:channel_layouts=stereo,"
            f"volume=1.0[a{i}]"
        )

    current = "[v0]"
    cumulative = durations[0]
    for i in range(1, len(clips)):
        offset = cumulative - transition
        out = f"[vx{i}]"
        filters.append(
            f"{current}[v{i}]xfade=transition=fade:duration={transition:.3f}:"
            f"offset={max(0.0, offset):.3f}{out}"
        )
        current = out
        cumulative += durations[i] - transition

    audio_current = "[a0]"
    for i in range(1, len(clips)):
        out = f"[ax{i}]"
        filters.append(
            f"{audio_current}[a{i}]acrossfade=d={transition:.3f}:c1=tri:c2=tri{out}"
        )
        audio_current = out

    if args.music:
        # Background score is mixed quietly under the existing clip audio.
        filters.append(
            f"[{len(clips)}:a]aresample=48000,volume=0.16,atrim=duration={total:.3f},"
            f"afade=t=in:st=0:d=1.0,afade=t=out:st={max(0,total-2):.3f}:d=2[music]"
        )
        filters.append(
            f"{audio_current}[music]amix=inputs=2:duration=first:dropout_transition=2,"
            f"loudnorm=I=-16:TP=-1.5:LRA=11[aout]"
        )
    else:
        filters.append(
            f"{audio_current}loudnorm=I=-16:TP=-1.5:LRA=11[aout]"
        )

    video_label = current
    if args.burn_captions:
        # One caption per source segment; timeline start times account for overlaps.
        draw = []
        for start, duration, caption in zip(timeline_starts, durations, captions):
            end = start + duration
            safe = caption.replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
            draw.append(
                "drawtext=text='" + safe + "':"
                "font=DejaVuSans:fontcolor=white:fontsize=54:"
                "borderw=3:bordercolor=black:box=1:boxcolor=black@0.38:"
                "boxborderw=18:x=(w-text_w)/2:y=h-text_h-210:"
                f"enable='between(t,{start:.3f},{end:.3f})'"
            )
        filters.append(f"{video_label}{','.join(draw)}[vout]")
        video_label = "[vout]"
    else:
        video_label = video_label

    cmd = ["ffmpeg", "-y"]
    for clip in clips:
        cmd += ["-i", str(clip)]
    if args.music:
        cmd += ["-stream_loop", "-1", "-i", str(args.music)]
    cmd += [
        "-filter_complex", ";".join(filters),
        "-map", video_label, "-map", "[aout]",
        "-t", f"{total:.3f}", "-c:v", "libx264", "-preset", "medium",
        "-crf", "19", "-pix_fmt", "yuv420p",
        "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart",
        str(args.output)
    ]
    run(cmd)
    if not args.output.is_file() or args.output.stat().st_size < 100_000:
        raise RuntimeError("Render did not produce a valid MP4")
    print(f"Rendered {args.output} ({args.output.stat().st_size:,} bytes)", flush=True)
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise
