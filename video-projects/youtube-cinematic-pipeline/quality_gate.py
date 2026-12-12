#!/usr/bin/env python3
"""Check a rendered MP4 against a YouTube-oriented delivery profile.

Uses ffprobe/ffmpeg only; it does not modify the input file.
"""
from __future__ import annotations

import argparse
import json
import shutil
import struct
import subprocess
import sys
from fractions import Fraction
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PROFILES_FILE = ROOT / "profiles.json"


def run_json(command: list[str]) -> dict:
    result = subprocess.run(command, check=True, capture_output=True, text=True)
    return json.loads(result.stdout)


def parse_rate(value: str | None) -> float | None:
    if not value or value in {"0/0", "N/A"}:
        return None
    try:
        return float(Fraction(value))
    except (ValueError, ZeroDivisionError):
        return None


def mp4_atom_order(path: Path) -> list[str]:
    atoms: list[str] = []
    file_size = path.stat().st_size
    with path.open("rb") as handle:
        offset = 0
        while offset + 8 <= file_size:
            handle.seek(offset)
            header = handle.read(8)
            if len(header) < 8:
                break
            size, kind = struct.unpack(">I4s", header)
            header_size = 8
            if size == 1:
                extended = handle.read(8)
                if len(extended) != 8:
                    break
                size = struct.unpack(">Q", extended)[0]
                header_size = 16
            elif size == 0:
                size = file_size - offset
            if size < header_size or offset + size > file_size:
                break
            atoms.append(kind.decode("ascii", errors="replace"))
            offset += size
    return atoms


def measure_loudness(path: Path) -> dict | None:
    if not shutil.which("ffmpeg"):
        return None
    command = [
        "ffmpeg", "-hide_banner", "-nostats", "-i", str(path),
        "-vn", "-af",
        "loudnorm=I=-14:TP=-1.0:LRA=11:print_format=json",
        "-f", "null", "-"
    ]
    result = subprocess.run(command, capture_output=True, text=True)
    if result.returncode != 0:
        return None
    # FFmpeg prints the loudnorm JSON object to stderr after the analysis pass.
    decoder = result.stderr
    start = decoder.rfind("{")
    end = decoder.rfind("}")
    if start < 0 or end <= start:
        return None
    try:
        return json.loads(decoder[start:end + 1])
    except json.JSONDecodeError:
        return None


def inspect(path: Path, profile_name: str, expected_duration: float | None) -> int:
    if not path.is_file():
        print(f"FAIL: file not found: {path}")
        return 1
    if not shutil.which("ffprobe"):
        print("FAIL: ffprobe is required; install FFmpeg.")
        return 1

    profiles = json.loads(PROFILES_FILE.read_text(encoding="utf-8"))["profiles"]
    if profile_name not in profiles:
        print(f"FAIL: unknown profile: {profile_name}")
        return 1
    profile = profiles[profile_name]

    data = run_json([
        "ffprobe", "-v", "error", "-show_format", "-show_streams",
        "-of", "json", str(path)
    ])
    streams = data.get("streams", [])
    video = next((stream for stream in streams if stream.get("codec_type") == "video"), None)
    audio = next((stream for stream in streams if stream.get("codec_type") == "audio"), None)
    errors: list[str] = []
    warnings: list[str] = []

    if not video:
        errors.append("no video stream")
    else:
        width, height = video.get("width"), video.get("height")
        if (width, height) != (profile["width"], profile["height"]):
            errors.append(
                f"expected {profile['width']}x{profile['height']}, got {width}x{height}"
            )
        if video.get("codec_name") != profile["video_codec"]:
            errors.append(f"video codec should be {profile['video_codec']}, got {video.get('codec_name')}")
        if video.get("pix_fmt") != profile["pixel_format"]:
            errors.append(f"pixel format should be {profile['pixel_format']}, got {video.get('pix_fmt')}")
        if video.get("profile", "").lower() != profile["video_profile"].lower():
            errors.append(f"video profile is {video.get('profile')}, expected {profile['video_profile']}")
        fps = parse_rate(video.get("avg_frame_rate")) or parse_rate(video.get("r_frame_rate"))
        allowed_fps = profile.get("allowed_frame_rates")
        if fps is None:
            errors.append(f"unsupported or unknown frame rate: {video.get('avg_frame_rate')}")
        elif allowed_fps:
            if not any(abs(fps - float(target)) <= 0.15 for target in allowed_fps):
                errors.append(f"frame rate {fps:.3f} fps is not allowed for profile {profile_name}: {allowed_fps}")
        elif not (23.0 <= fps <= 60.1):
            errors.append(f"unsupported frame rate: {fps:.3f} fps")
        field_order = video.get("field_order", "unknown")
        if field_order not in {"progressive", "unknown", None}:
            errors.append(f"video is not progressive: field_order={field_order}")
        if video.get("sample_aspect_ratio") not in {None, "1:1"}:
            errors.append(f"non-square pixels detected: {video.get('sample_aspect_ratio')}")
        video_bitrate = int(video.get("bit_rate") or 0)
        standard = profile.get("standard_fps", allowed_fps or [])
        high = profile.get("high_fps", [])
        recommended = (
            profile["recommended_video_bitrate_mbps"]["high_fps"]
            if fps and any(abs(fps - target) < 0.2 for target in high)
            else profile["recommended_video_bitrate_mbps"]["standard_fps"]
        )
        if video_bitrate and video_bitrate < recommended * 1_000_000:
            warnings.append(
                f"video bitrate {video_bitrate / 1_000_000:.1f} Mbps is below "
                f"YouTube's {recommended} Mbps reference for this resolution/frame-rate tier"
            )
        expected_color = profile.get("color_space", "bt709")
        for field, label in (
            ("color_space", "matrix"),
            ("color_transfer", "transfer"),
            ("color_primaries", "primaries"),
        ):
            actual = video.get(field)
            if actual != expected_color:
                errors.append(
                    f"color {label} tag is {actual!r}, expected {expected_color!r}"
                )

    if not audio:
        errors.append("no audio stream")
    else:
        if audio.get("codec_name") != profile["audio_codec"]:
            errors.append(f"audio codec should be {profile['audio_codec']}, got {audio.get('codec_name')}")
        if audio.get("profile", "").lower() != profile["audio_profile"].lower():
            errors.append(f"audio profile should be {profile['audio_profile']}, got {audio.get('profile')}")
        if int(audio.get("sample_rate") or 0) != profile["audio_sample_rate"]:
            errors.append(f"audio sample rate should be {profile['audio_sample_rate']} Hz")
        if int(audio.get("channels") or 0) != profile["audio_channels"]:
            warnings.append(f"audio has {audio.get('channels')} channels; stereo is the target")
        audio_bitrate = int(audio.get("bit_rate") or 0)
        target_audio = profile["recommended_audio_bitrate_kbps"] * 1000
        if audio_bitrate and audio_bitrate < target_audio:
            warnings.append(
                f"audio bitrate {audio_bitrate / 1000:.0f} kbps is below "
                f"the {target_audio / 1000:.0f} kbps stereo reference"
            )

    format_data = data.get("format", {})
    duration = float(format_data.get("duration") or 0)
    if duration <= 0:
        errors.append("invalid duration")
    if expected_duration is not None and abs(duration - expected_duration) > 0.25:
        errors.append(f"expected about {expected_duration:.2f}s, got {duration:.2f}s")
    if "mp4" not in (format_data.get("format_name") or ""):
        errors.append(f"container should be MP4, got {format_data.get('format_name')}")

    atoms = mp4_atom_order(path)
    if "moov" not in atoms or "mdat" not in atoms:
        errors.append("MP4 moov/mdat atoms could not be verified")
    elif atoms.index("moov") > atoms.index("mdat"):
        errors.append("moov atom is after mdat; re-export with fast-start enabled")

    loudness = measure_loudness(path)
    if loudness:
        try:
            input_lufs = float(loudness["input_i"])
            input_tp = float(loudness["input_tp"])
            if input_lufs < -18 or input_lufs > -10:
                warnings.append(f"integrated loudness measures {input_lufs:.1f} LUFS; review dialogue/music balance")
            if input_tp > -1.0:
                warnings.append(f"true peak measures {input_tp:.1f} dBTP; target no higher than -1.0 dBTP")
        except (KeyError, TypeError, ValueError):
            warnings.append("could not interpret loudness measurement; review audio manually")
    else:
        warnings.append("loudness measurement unavailable; perform a full audio listen/QC")

    report_label = "Preview QC" if profile_name == "preview" else "YouTube QC"
    print(f"\n{report_label} — {path.name} [{profile_name}]")
    video_size = f"{video.get('width')}x{video.get('height')}" if video else "none"
    print(f"Duration: {duration:.2f}s | Video: {video_size} | Audio: {audio.get('codec_name') if audio else 'none'}")
    if video:
        print(f"Frame rate: {video.get('avg_frame_rate')} | Video bitrate: {int(video.get('bit_rate') or 0) / 1_000_000:.2f} Mbps")
    if audio:
        print(f"Audio: {audio.get('sample_rate')} Hz / {audio.get('channels')} ch / {int(audio.get('bit_rate') or 0) / 1000:.0f} kbps")
    for item in warnings:
        print(f"WARN: {item}")
    for item in errors:
        print(f"FAIL: {item}")
    if errors:
        print(f"\nResult: FAIL ({len(errors)} blocking issue(s), {len(warnings)} warning(s))")
        return 1
    print(f"\nResult: PASS ({len(warnings)} warning(s))")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("video", type=Path)
    parser.add_argument("--profile", choices=("preview", "shorts", "standard", "4k"), default="shorts")
    parser.add_argument("--expected-duration", type=float)
    args = parser.parse_args()
    try:
        return inspect(args.video, args.profile, args.expected_duration)
    except subprocess.CalledProcessError as exc:
        print(f"FAIL: media probe failed: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
