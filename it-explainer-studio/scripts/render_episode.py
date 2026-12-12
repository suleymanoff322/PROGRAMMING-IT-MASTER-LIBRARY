#!/usr/bin/env python3
"""Create a captioned vertical explainer from an episode JSON and approved scene assets."""
from __future__ import annotations

import argparse
import asyncio
import json
import math
import shutil
import subprocess
import sys
import textwrap
from pathlib import Path

from pydub import AudioSegment
from pydub.effects import normalize

IMAGE_EXTS = {".png", ".jpg", ".jpeg", ".webp"}
VIDEO_EXTS = {".mp4", ".mov", ".m4v"}


def run(args: list[str]) -> None:
    result = subprocess.run(args, text=True, capture_output=True)
    if result.returncode:
        raise RuntimeError(result.stderr[-5000:] or result.stdout[-5000:] or "External command failed")


def inside(folder: Path, value: str) -> Path:
    target = (folder / value).resolve()
    try:
        target.relative_to(folder.resolve())
    except ValueError:
        raise RuntimeError(f"Asset path escapes episode folder: {value}")
    return target


def stamp(ms: int, ass: bool = False) -> str:
    ms = max(0, int(ms))
    h, r = divmod(ms, 3_600_000)
    m, r = divmod(r, 60_000)
    s, milli = divmod(r, 1_000)
    return f"{h:02d}:{m:02d}:{s:02d}.{milli // 10:02d}" if ass else f"{h:02d}:{m:02d}:{s:02d},{milli:03d}"


def ass_text(value: str, width: int = 30) -> str:
    flat = str(value).replace("\n", " / ").replace("{", "").replace("}", "")
    return r"\N".join(textwrap.wrap(flat, width=width, break_long_words=False)) or " "


def save_captions(out: Path, cues: list[dict], labels: list[dict]) -> tuple[Path, Path]:
    srt = []
    for i, cue in enumerate(cues, 1):
        srt += [str(i), f"{stamp(cue['start'])} --> {stamp(cue['end'])}",
                textwrap.fill(cue["text"], 42), ""]
    srt_path = out / "captions.srt"
    srt_path.write_text("\n".join(srt), encoding="utf-8-sig")

    ass = [
        "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920",
        "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Caption,DejaVu Sans,53,&H00FFFFFF,&H000000FF,&H003B4ECF,&H80000000,-1,0,0,0,100,100,0,0,3,13,0,2,65,65,150,1",
        "Style: Label,DejaVu Sans,39,&H00FFFFFF,&H000000FF,&H00262B31,&H90000000,-1,0,0,0,100,100,0,0,3,9,0,8,70,70,130,1",
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]
    for cue in labels:
        ass.append(f"Dialogue: 0,{stamp(cue['start'], True)},{stamp(cue['end'], True)},Label,,0,0,0,,{ass_text(cue['text'], 32)}")
    for cue in cues:
        ass.append(f"Dialogue: 1,{stamp(cue['start'], True)},{stamp(cue['end'], True)},Caption,,0,0,0,,{ass_text(cue['text'], 30)}")
    ass_path = out / "captions.ass"
    ass_path.write_text("\n".join(ass) + "\n", encoding="utf-8")
    return srt_path, ass_path


async def say(text: str, profile: dict, target: Path) -> None:
    import edge_tts
    tts = edge_tts.Communicate(
        text=text, voice=profile["voice"],
        rate=profile.get("rate", "+0%"),
        pitch=profile.get("pitch", "+0Hz"),
        volume=profile.get("volume", "+0%"),
    )
    await tts.save(str(target))


def load_audio(path: Path) -> AudioSegment:
    return AudioSegment.from_file(path).set_frame_rate(48_000).set_channels(2)


def make_picture(ffmpeg: str, asset: Path, target: Path, duration_ms: int,
                 width: int, height: int, fps: int) -> None:
    duration = duration_ms / 1000
    if asset.suffix.lower() in IMAGE_EXTS:
        vf = (
            f"scale={width}:{height}:force_original_aspect_ratio=increase,"
            f"crop={width}:{height},zoompan=z='min(zoom+0.00035,1.045)':"
            f"x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f"d=1:s={width}x{height}:fps={fps},setsar=1,format=yuv420p"
        )
        args = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
                "-loop", "1", "-framerate", str(fps), "-i", str(asset),
                "-t", f"{duration:.3f}", "-vf", vf, "-an", "-c:v", "libx264",
                "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", str(target)]
    else:
        vf = f"scale={width}:{height}:force_original_aspect_ratio=increase,crop={width}:{height},fps={fps},setsar=1,format=yuv420p"
        args = [ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
                "-stream_loop", "-1", "-i", str(asset), "-t", f"{duration:.3f}",
                "-vf", vf, "-an", "-c:v", "libx264", "-preset", "veryfast",
                "-crf", "19", "-pix_fmt", "yuv420p", str(target)]
    run(args)


def main() -> int:
    parser = argparse.ArgumentParser(description="Render one IT explainer episode.")
    parser.add_argument("--episode-dir", required=True)
    parser.add_argument("--voice-config", default="it-explainer-studio/config/voices.json")
    parser.add_argument("--output-dir", default="output")
    parser.add_argument("--config-only", action="store_true")
    args = parser.parse_args()

    episode_dir = Path(args.episode_dir).resolve()
    root = Path.cwd().resolve()
    manifest = json.loads((episode_dir / "episode.json").read_text(encoding="utf-8"))
    voices = json.loads((root / args.voice_config).resolve().read_text(encoding="utf-8"))
    lang = manifest["language"]
    if lang not in voices:
        raise RuntimeError(f"No voice settings for language {lang}")
    profiles = voices[lang]["speakers"]
    scenes = manifest["scenes"]
    if not scenes:
        raise RuntimeError("Episode has no scenes")
    for speaker in manifest["cast"]:
        if speaker not in profiles:
            raise RuntimeError(f"Missing voice profile for speaker: {speaker}")
    assets = []
    for scene in scenes:
        asset = inside(episode_dir, scene["visual_asset"])
        if asset.suffix.lower() not in IMAGE_EXTS | VIDEO_EXTS:
            raise RuntimeError(f"Unsupported scene type: {asset.name}")
        if not asset.is_file():
            if args.config_only:
                continue
            raise RuntimeError(f"Missing scene visual: {asset}. Generate it from prompts.md first.")
        assets.append(asset)
    if args.config_only:
        print(f"Configuration OK: {manifest['id']} / {lang} / {len(scenes)} scenes")
        return 0
    if len(assets) != len(scenes):
        raise RuntimeError("Not all scene visuals exist yet.")

    ffmpeg = shutil.which("ffmpeg")
    if not ffmpeg:
        raise RuntimeError("FFmpeg is required and must be available on PATH.")
    out = (root / args.output_dir / f"{manifest['id']}-{lang}").resolve()
    work = out / ".work"
    tts_dir, shot_dir = work / "tts", work / "shots"
    tts_dir.mkdir(parents=True, exist_ok=True)
    shot_dir.mkdir(parents=True, exist_ok=True)
    out.mkdir(parents=True, exist_ok=True)

    jobs = []
    for si, scene in enumerate(scenes, 1):
        for li, line in enumerate(scene.get("dialogue", []), 1):
            path = tts_dir / f"{si:02d}-{li:02d}-{line['speaker']}.mp3"
            jobs.append((scene, line, path))

    async def synthesize_all():
        for _scene, line, path in jobs:
            who = line["speaker"]
            print(f"[voice] {who}: {line['text'][:75]}")
            await say(line["text"], profiles[who], path)

    asyncio.run(synthesize_all())
    decoded = [load_audio(path) for _scene, _line, path in jobs]
    by_scene: list[list[tuple[dict, AudioSegment]]] = []
    pos = 0
    for scene in scenes:
        items = []
        for line in scene.get("dialogue", []):
            items.append((line, decoded[pos]))
            pos += 1
        by_scene.append(items)

    fmt = manifest.get("format", {})
    width, height, fps = int(fmt.get("width", 1080)), int(fmt.get("height", 1920)), int(fmt.get("fps", 30))
    durations = []
    for scene, items in zip(scenes, by_scene):
        speech = sum(len(audio) + int(line.get("pause_after_ms", 280)) for line, audio in items)
        minimum = int(float(scene.get("minimum_duration_seconds", 5)) * 1000)
        tail = int(float(scene.get("tail_seconds", 0.45)) * 1000)
        durations.append(max(minimum, speech + tail))
    timeline = sum(durations) + 400

    tracks = {speaker: AudioSegment.silent(duration=timeline).set_frame_rate(48_000).set_channels(2)
              for speaker in manifest["cast"]}
    cues, labels, starts = [], [], []
    scene_start = 0
    for scene, items, duration in zip(scenes, by_scene, durations):
        starts.append(scene_start)
        local = 0
        for line, audio in items:
            begin, end = scene_start + local, scene_start + local + len(audio)
            who = line["speaker"]
            tracks[who] = tracks[who].overlay(audio, position=begin)
            cues.append({"start": begin, "end": end, "text": line.get("caption", line["text"])})
            local += len(audio) + int(line.get("pause_after_ms", 280))
        if scene.get("on_screen_text"):
            labels.append({"start": scene_start + 200,
                           "end": max(scene_start + 800, scene_start + duration - 250),
                           "text": scene["on_screen_text"]})
        scene_start += duration

    dialogue = AudioSegment.silent(duration=timeline).set_frame_rate(48_000).set_channels(2)
    for speaker, track in tracks.items():
        name = "".join(ch if ch.isalnum() or ch in "-_" else "-" for ch in speaker.lower())
        track.export(out / f"voice-{name}.wav", format="wav")
        dialogue = dialogue.overlay(track)
    dialogue.export(out / "dialogue-mix.wav", format="wav")

    effects = AudioSegment.silent(duration=timeline).set_frame_rate(48_000).set_channels(2)
    for scene, start in zip(scenes, starts):
        for sfx in scene.get("sfx", []):
            path = inside(episode_dir, sfx["asset"])
            if path.is_file():
                clip = load_audio(path) + float(sfx.get("gain_db", 0))
                offset = start + int(float(sfx.get("offset_seconds", 0)) * 1000)
                if 0 <= offset < timeline:
                    effects = effects.overlay(clip[:timeline-offset], position=offset)
    music = AudioSegment.silent(duration=timeline).set_frame_rate(48_000).set_channels(2)
    audio_cfg = manifest.get("audio", {})
    music_path = audio_cfg.get("music_file")
    if music_path:
        path = inside(episode_dir, music_path)
        if path.is_file():
            source = load_audio(path)
            if len(source):
                music = (source * math.ceil(timeline / len(source)))[:timeline]
                music += float(audio_cfg.get("music_gain_db", -25))
                fade = min(int(float(audio_cfg.get("music_fade_seconds", 1.0))*1000), timeline)
                if fade:
                    music = music.fade_in(fade).fade_out(fade)
        else:
            print(f"[info] Optional music not found: {path}")
    effects.export(out / "sfx-stem.wav", format="wav")
    music.export(out / "music-stem.wav", format="wav")
    final_audio = normalize(dialogue.overlay(effects).overlay(music),
                            headroom=float(audio_cfg.get("master_headroom_db", 1.5)))
    final_audio.export(out / "final-mix.wav", format="wav")
    srt, ass = save_captions(out, cues, labels)

    shots = []
    for i, (scene, asset, duration) in enumerate(zip(scenes, assets, durations), 1):
        target = shot_dir / f"shot-{i:02d}.mp4"
        print(f"[picture] {scene['id']} ({duration/1000:.1f}s)")
        make_picture(ffmpeg, asset, target, duration, width, height, fps)
        shots.append(target)
    concat = work / "concat.txt"
    concat.write_text("".join(f"file '{p.resolve()}'\n" for p in shots), encoding="utf-8")
    silent = work / "picture-only.mp4"
    run([ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-f", "concat",
         "-safe", "0", "-i", str(concat), "-an", "-c:v", "libx264",
         "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
         "-r", str(fps), str(silent)])
    final = out / f"{manifest['id']}-{lang}.mp4"
    ass_filter = str(ass.resolve()).replace("\\", "\\\\").replace(":", "\\:")
    run([ffmpeg, "-y", "-hide_banner", "-loglevel", "error", "-i", str(silent),
         "-i", str(out / "final-mix.wav"), "-vf", f"ass='{ass_filter}'",
         "-map", "0:v:0", "-map", "1:a:0", "-c:v", "libx264",
         "-preset", "medium", "-crf", "19", "-pix_fmt", "yuv420p",
         "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-movflags", "+faststart", str(final)])
    report = {
        "episode": manifest["id"], "title": manifest["title"], "language": lang,
        "file": final.name, "resolution": f"{width}x{height}", "fps": fps,
        "duration_seconds": round(sum(durations)/1000, 2), "scenes": len(scenes),
        "dialogue_lines": len(cues), "speakers": list(manifest["cast"]),
    }
    (out / "render-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    shutil.rmtree(work, ignore_errors=True)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except (RuntimeError, KeyError, ValueError, OSError) as error:
        print(f"[error] {error}", file=sys.stderr)
        raise SystemExit(1)
