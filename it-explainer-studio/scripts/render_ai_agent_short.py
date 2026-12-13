#!/usr/bin/env python3
"""Build a 35-second Azerbaijani IT short with two neural voices and checked MP4 output."""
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

from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps
from pydub import AudioSegment
from pydub.effects import normalize

W, H, FPS = 1080, 1920, 30
DURATION_MS = 35_000
GAP_MS = 150
INTRO_MS = 500


def run(cmd: list[str]) -> None:
    p = subprocess.run(cmd, text=True, capture_output=True)
    if p.returncode:
        raise RuntimeError((p.stderr or p.stdout)[-5000:])


def require(name: str) -> str:
    value = shutil.which(name)
    if not value:
        raise RuntimeError(f"Required executable not found: {name}")
    return value


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for item in candidates:
        if Path(item).exists():
            return ImageFont.truetype(item, size)
    return ImageFont.load_default()


def fit_text(draw: ImageDraw.ImageDraw, text: str, max_width: int, start_size: int, bold: bool = True):
    size = start_size
    while size > 24:
        f = font(size, bold)
        if draw.textbbox((0, 0), text, font=f)[2] <= max_width:
            return f
        size -= 2
    return font(size, bold)


def wrap_text(draw: ImageDraw.ImageDraw, text: str, f, max_width: int) -> list[str]:
    words = text.split()
    lines: list[str] = []
    current = ""
    for word in words:
        test = f"{current} {word}".strip()
        if draw.textbbox((0, 0), test, font=f)[2] <= max_width or not current:
            current = test
        else:
            lines.append(current)
            current = word
    if current:
        lines.append(current)
    return lines


def draw_centered(draw, text, y, f, fill=(248, 251, 255, 255), max_width=920, spacing=18):
    lines = wrap_text(draw, text, f, max_width)
    yy = y
    for line in lines:
        box = draw.textbbox((0, 0), line, font=f, stroke_width=1)
        x = (W - (box[2] - box[0])) // 2
        draw.text((x, yy), line, font=f, fill=fill, stroke_width=1, stroke_fill=(5, 12, 27, 220))
        yy += box[3] - box[1] + spacing
    return yy


def backdrop(hero: Image.Image) -> Image.Image:
    bg = ImageOps.fit(hero, (W, H), method=Image.Resampling.LANCZOS)
    bg = bg.filter(ImageFilter.GaussianBlur(34))
    bg = ImageEnhance.Brightness(bg).enhance(0.34)
    shade = Image.new("RGBA", (W, H), (3, 10, 25, 155))
    return Image.alpha_composite(bg.convert("RGBA"), shade)


def glass_panel(canvas: Image.Image, box, radius=34, fill=(7, 20, 43, 215), outline=(45, 205, 255, 190), width=3):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle(box, radius=radius, fill=fill, outline=outline, width=width)
    return Image.alpha_composite(canvas.convert("RGBA"), layer)


def add_top_label(canvas: Image.Image, text: str, kicker="IT EXPLAINER"):
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.rounded_rectangle((52, 72, W - 52, 250), radius=40, fill=(3, 15, 34, 210), outline=(54, 202, 255, 210), width=3)
    d.text((92, 96), kicker, font=font(28, True), fill=(66, 219, 255, 255))
    f = fit_text(d, text, W - 180, 58, True)
    d.text((92, 145), text, font=f, fill=(250, 252, 255, 255))
    return Image.alpha_composite(canvas.convert("RGBA"), layer)


def create_visuals(hero_path: Path, visual_dir: Path) -> dict[str, Path]:
    hero_dir = Image.open(hero_path).convert("RGB")
    visual_dir.mkdir(parents=True, exist_ok=True)
    bg = backdrop(hero_dir)

    # The same two presenter designs are retained in every character shot.
    female_crop = hero_dir.crop((0, 70, 112, 365))
    male_crop = hero_dir.crop((95, 20, 224, 355))

    def portrait_scene(crop, title, filename, align="left"):
        canvas = bg.copy()
        pw, ph = (770, 1430)
        portrait = ImageOps.fit(crop, (pw, ph), method=Image.Resampling.LANCZOS, centering=(0.5, 0.45))
        portrait = portrait.filter(ImageFilter.UnsharpMask(radius=2, percent=115, threshold=3)).convert("RGBA")
        x = 55 if align == "left" else W - pw - 55
        y = 365
        mask = Image.new("L", (pw, ph), 0)
        ImageDraw.Draw(mask).rounded_rectangle((0, 0, pw, ph), radius=52, fill=255)
        canvas.paste(portrait, (x, y), mask)
        canvas = add_top_label(canvas, title)
        ImageDraw.Draw(canvas).rounded_rectangle((58, 1740, W - 58, 1846), radius=30,
                                                 fill=(3, 14, 31, 225), outline=(83, 190, 255, 130), width=2)
        d = ImageDraw.Draw(canvas)
        d.text((90, 1771), "MURAD  ×  LEYLA  |  PROGRAMMING & AI", font=font(26, True), fill=(223, 241, 255, 255))
        path = visual_dir / filename
        canvas.convert("RGB").save(path, quality=94)
        return path

    student = portrait_scene(female_crop, "AI AGENT NECƏ İŞLƏYİR?", "01-learner.jpg", "left")
    mentor = portrait_scene(male_crop, "CHATBOT, YOXSA AI AGENT?", "02-mentor.jpg", "right")

    # Flow infographic.
    flow = backdrop(hero_dir)
    flow = add_top_label(flow, "AI AGENTİN İŞ AXINI")
    d = ImageDraw.Draw(flow)
    stages = [
        ("01", "MƏQSƏD", "İstək və tapşırıq"),
        ("02", "PLAN", "Addımlara bölür"),
        ("03", "ALƏTLƏR", "Kod, brauzer, API"),
        ("04", "NƏTİCƏ", "Yoxlayır və təqdim edir"),
    ]
    y = 365
    for idx, (num, title, detail) in enumerate(stages):
        d.rounded_rectangle((105, y, 975, y + 250), radius=42,
                            fill=(9, 31, 62, 235), outline=(40, 197, 255, 210), width=4)
        d.ellipse((145, y + 63, 265, y + 183), fill=(17, 125, 183, 230), outline=(123, 228, 255, 255), width=3)
        d.text((174, y + 95), num, font=font(38, True), fill=(255, 255, 255, 255))
        d.text((310, y + 45), title, font=font(54, True), fill=(100, 226, 255, 255))
        d.text((310, y + 126), detail, font=font(34, False), fill=(231, 242, 255, 255))
        y += 330
        if idx < 3:
            cx = W // 2
            d.line((cx, y - 76, cx, y - 24), fill=(116, 219, 255, 255), width=8)
            d.polygon([(cx - 22, y - 38), (cx + 22, y - 38), (cx, y - 8)], fill=(116, 219, 255, 255))
    flow_path = visual_dir / "03-flow.jpg"
    flow.convert("RGB").save(flow_path, quality=94)

    # A code / browser work station with the same mentor character in the background.
    tools = backdrop(hero_dir)
    portrait = ImageOps.fit(male_crop, (690, 1240), method=Image.Resampling.LANCZOS, centering=(0.5, 0.42)).convert("RGBA")
    tools.paste(portrait, (390, 500), Image.new("L", portrait.size, 205))
    tools = add_top_label(tools, "ALƏTLƏR İŞİ GÖRÜR")
    tools = glass_panel(tools, (55, 430, 670, 1420), fill=(5, 15, 35, 237), outline=(58, 212, 255, 220), width=3)
    d = ImageDraw.Draw(tools)
    d.text((92, 480), "agent.py", font=font(35, True), fill=(100, 222, 255, 255))
    code = [
        "task = 'Build a website'",
        "plan = agent.make_plan(task)",
        "code = tools.write_code(plan)",
        "test = browser.check(code)",
        "if test.has_error:",
        "    code = tools.fix(test)",
        "return code",
    ]
    yy = 560
    for line in code:
        d.text((92, yy), line, font=font(26, False), fill=(233, 241, 255, 255))
        yy += 94
    d.rounded_rectangle((78, 1510, 1000, 1645), radius=30, fill=(5, 22, 44, 230), outline=(51, 196, 255, 180), width=3)
    d.text((112, 1548), "YAZ  →  TEST ET  →  SƏHVİ DÜZƏLT", font=font(35, True), fill=(246, 252, 255, 255))
    tools_path = visual_dir / "04-tools.jpg"
    tools.convert("RGB").save(tools_path, quality=94)

    # Three core components.
    modules = backdrop(hero_dir)
    modules = add_top_label(modules, "AGENTİN 3 ƏSAS HİSSƏSİ")
    # Draw a clean, legible AI core instead of a partial character crop.
    d = ImageDraw.Draw(modules)
    d.ellipse((325, 340, 755, 770), fill=(8, 34, 74, 235),
              outline=(70, 216, 255, 245), width=8)
    d.ellipse((400, 415, 680, 695), fill=(12, 67, 111, 245),
              outline=(117, 230, 255, 235), width=5)
    d.ellipse((455, 470, 625, 640), fill=(15, 102, 158, 245),
              outline=(172, 242, 255, 240), width=4)
    ai_font = font(96, True)
    ai_box = d.textbbox((0, 0), "AI", font=ai_font)
    d.text(((W - (ai_box[2] - ai_box[0])) // 2, 505), "AI",
           font=ai_font, fill=(248, 253, 255, 255))
    for x1, y1, x2, y2 in [
        (280, 555, 405, 555), (675, 555, 800, 555),
        (540, 285, 540, 345), (540, 765, 540, 835)
    ]:
        d.line((x1, y1, x2, y2), fill=(77, 211, 255, 230), width=7)
    for cx, cy in [(280,555),(800,555),(540,285),(540,835)]:
        d.ellipse((cx-15,cy-15,cx+15,cy+15),fill=(125,230,255,255))
    cards = [
        (95, 990, 985, 1180, "MODEL", "Növbəti addımı seçir"),
        (95, 1235, 985, 1425, "ALƏTLƏR", "Kod və əməliyyatları icra edir"),
        (95, 1480, 985, 1670, "YADDAŞ", "Konteksti qoruyur"),
    ]
    for x1, y1, x2, y2, title, detail in cards:
        d.rounded_rectangle((x1, y1, x2, y2), radius=34, fill=(8, 30, 61, 235), outline=(55, 202, 255, 210), width=3)
        d.text((x1 + 40, y1 + 30), title, font=font(46, True), fill=(97, 224, 255, 255))
        d.text((x1 + 40, y1 + 105), detail, font=font(31, False), fill=(239, 247, 255, 255))
    modules_path = visual_dir / "05-modules.jpg"
    modules.convert("RGB").save(modules_path, quality=94)

    # Closing shot: return to the same pair.
    closing = ImageOps.fit(hero_dir, (W, H), method=Image.Resampling.LANCZOS).convert("RGBA")
    shade = Image.new("RGBA", (W, H), (1, 8, 24, 80))
    closing = Image.alpha_composite(closing, shade)
    closing = glass_panel(closing, (55, 1320, W - 55, 1815), fill=(3, 14, 35, 225), outline=(85, 205, 255, 230), width=4)
    d = ImageDraw.Draw(closing)
    draw_centered(d, "AI AGENT", 1390, font(68, True), fill=(93, 225, 255, 255), max_width=900)
    draw_centered(d, "MƏQSƏD  +  PLAN  +  ALƏTLƏR", 1515, font(42, True), max_width=930)
    draw_centered(d, "NƏTİCƏNİ İNSAN YOXLAYIR", 1645, font(35, True), fill=(255, 223, 147, 255), max_width=930)
    outro_path = visual_dir / "06-outro.jpg"
    closing.convert("RGB").save(outro_path, quality=94)

    # Opening hook card with the same female presenter.
    hook = ImageOps.fit(hero_dir, (W, H), method=Image.Resampling.LANCZOS).convert("RGBA")
    hook = Image.alpha_composite(hook, Image.new("RGBA", (W, H), (2, 10, 28, 85)))
    d = ImageDraw.Draw(hook)
    d.rounded_rectangle((50, 75, W - 50, 330), radius=40, fill=(3, 15, 34, 220), outline=(57, 210, 255, 230), width=4)
    d.text((94, 112), "SUALIN VAR?", font=font(34, True), fill=(101, 222, 255, 255))
    draw_centered(d, "AI AGENT NECƏ İŞLƏYİR?", 182, font(53, True), max_width=900)
    hook_path = visual_dir / "00-hook.jpg"
    hook.convert("RGB").save(hook_path, quality=94)

    return {
        "hook": hook_path,
        "student": student,
        "mentor": mentor,
        "flow": flow_path,
        "tools": tools_path,
        "modules": modules_path,
        "outro": outro_path,
    }


async def synthesize(text: str, voice: str, target: Path, rate: str) -> None:
    import edge_tts
    communicator = edge_tts.Communicate(text=text, voice=voice, rate=rate, volume="+0%", pitch="+0Hz")
    await communicator.save(str(target))


def ass_time(ms: int) -> str:
    cs = max(0, round(ms / 10))
    h, rem = divmod(cs, 360000)
    m, rem = divmod(rem, 6000)
    s, c = divmod(rem, 100)
    return f"{h}:{m:02d}:{s:02d}.{c:02d}"


def make_subtitles(out: Path, cues: list[dict]) -> Path:
    srt_rows = []
    for i, cue in enumerate(cues, 1):
        srt_rows.extend([
            str(i),
            f"{srt_stamp(cue['start'])} --> {srt_stamp(cue['end'])}",
            textwrap.fill(cue["text"], 38),
            "",
        ])
    (out / "captions.srt").write_text("\n".join(srt_rows), encoding="utf-8-sig")

    ass = [
        "[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920",
        "WrapStyle: 2", "ScaledBorderAndShadow: yes", "",
        "[V4+ Styles]",
        "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
        "Style: Caption,DejaVu Sans,50,&H00FFFFFF,&H000000FF,&H0010192A,&HBE06182D,-1,0,0,0,100,100,0,0,3,12,0,2,70,70,170,1",
        "Style: Speaker,DejaVu Sans,27,&H0066E0FF,&H000000FF,&H0010192A,&HBE06182D,-1,0,0,0,100,100,0,0,3,8,0,2,70,70,255,1",
        "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"
    ]
    for cue in cues:
        caption = r"\N".join(textwrap.wrap(cue["text"], 32, break_long_words=False))
        who = cue["speaker_label"]
        ass.append(f"Dialogue: 0,{ass_time(cue['start'])},{ass_time(cue['end'])},Speaker,,0,0,0,,{who}")
        ass.append(f"Dialogue: 1,{ass_time(cue['start'])},{ass_time(cue['end'])},Caption,,0,0,0,,{caption}")
    path = out / "captions.ass"
    path.write_text("\n".join(ass) + "\n", encoding="utf-8")
    return path


def srt_stamp(ms: int) -> str:
    ms = max(0, int(ms))
    h, rem = divmod(ms, 3_600_000)
    m, rem = divmod(rem, 60_000)
    s, milli = divmod(rem, 1000)
    return f"{h:02d}:{m:02d}:{s:02d},{milli:03d}"


def synthesize_music(ffmpeg: str, target: Path) -> None:
    # Original, low-level synthetic technology bed; no third-party track.
    run([
        ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
        "-f", "lavfi", "-i", f"sine=frequency=110:sample_rate=48000:duration=35",
        "-f", "lavfi", "-i", f"sine=frequency=164.81:sample_rate=48000:duration=35",
        "-filter_complex",
        "[0:a]volume=0.12,lowpass=f=240[a0];[1:a]volume=0.08,lowpass=f=260[a1];"
        "[a0][a1]amix=inputs=2:normalize=0,afade=t=in:st=0:d=1.5,afade=t=out:st=31:d=4[out]",
        "-map", "[out]", "-ac", "2", "-ar", "48000", "-c:a", "pcm_s16le", str(target)
    ])


def render_clip(ffmpeg: str, image_path: Path, output_path: Path, duration_ms: int, index: int) -> None:
    dur = max(0.25, duration_ms / 1000)
    direction = index % 4
    if direction == 0:
        x_expr = "iw/2-(iw/zoom/2)"
        y_expr = "ih/2-(ih/zoom/2)"
    elif direction == 1:
        x_expr = "iw/2-(iw/zoom/2)+((iw-iw/zoom)*0.16)"
        y_expr = "ih/2-(ih/zoom/2)"
    elif direction == 2:
        x_expr = "iw/2-(iw/zoom/2)"
        y_expr = "ih/2-(ih/zoom/2)+((ih-ih/zoom)*0.15)"
    else:
        x_expr = "iw/2-(iw/zoom/2)-((iw-iw/zoom)*0.15)"
        y_expr = "ih/2-(ih/zoom/2)"
    vf = (
        f"zoompan=z='min(zoom+0.00042,1.055)':x='{x_expr}':y='{y_expr}':"
        f"d=1:s={W}x{H}:fps={FPS},setsar=1,format=yuv420p"
    )
    run([
        ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
        "-loop", "1", "-framerate", str(FPS), "-i", str(image_path),
        "-t", f"{dur:.3f}", "-vf", vf, "-an", "-c:v", "libx264",
        "-preset", "veryfast", "-crf", "19", "-pix_fmt", "yuv420p", str(output_path)
    ])


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument("--episode-dir", required=True)
    parser.add_argument("--output-dir", default="output")
    args = parser.parse_args()

    root = Path.cwd()
    episode_dir = Path(args.episode_dir).resolve()
    out = (root / args.output_dir / "ai-agent-explained-az").resolve()
    work = out / ".work"
    visuals_dir = work / "visuals"
    audio_dir = work / "audio"
    clips_dir = work / "clips"
    for folder in (out, visuals_dir, audio_dir, clips_dir):
        folder.mkdir(parents=True, exist_ok=True)

    ffmpeg = require("ffmpeg")
    ffprobe = require("ffprobe")
    manifest = json.loads((episode_dir / "episode.json").read_text(encoding="utf-8"))
    hero = episode_dir / "assets" / "hero.jpg"
    if not hero.is_file():
        raise RuntimeError(f"Presenter artwork missing: {hero}")
    voices = {
        "learner": {"voice": "az-AZ-BanuNeural", "rate": "+4%", "label": "LEYLA"},
        "mentor": {"voice": "az-AZ-BabekNeural", "rate": "+2%", "label": "MURAD"},
    }

    pictures = create_visuals(hero, visuals_dir)
    lines = manifest["dialogue"]
    mp3_paths = []
    for i, line in enumerate(lines, 1):
        target = audio_dir / f"line-{i:02d}-{line['speaker']}.mp3"
        profile = voices[line["speaker"]]
        print(f"[voice] {profile['label']}: {line['text']}")
        asyncio.run(synthesize(line["text"], profile["voice"], target, profile["rate"]))
        mp3_paths.append(target)

    decoded = [AudioSegment.from_file(p, format="mp3").set_frame_rate(48000).set_channels(2) for p in mp3_paths]
    total_speech = sum(len(a) for a in decoded)
    min_timeline = INTRO_MS + total_speech + GAP_MS * len(lines)
    if min_timeline > DURATION_MS - 500:
        raise RuntimeError(f"Dialogue needs {min_timeline/1000:.2f}s; shorten lines or raise TTS rate before 35s render.")

    mentor_track = AudioSegment.silent(duration=DURATION_MS).set_frame_rate(48000).set_channels(2)
    learner_track = AudioSegment.silent(duration=DURATION_MS).set_frame_rate(48000).set_channels(2)
    cues = []
    segment_specs = [(pictures["hook"], INTRO_MS)]
    cursor = INTRO_MS
    for i, (line, audio) in enumerate(zip(lines, decoded)):
        start, end = cursor, cursor + len(audio)
        cue = {
            "start": start, "end": end, "text": line["caption"],
            "speaker_label": voices[line["speaker"]]["label"]
        }
        cues.append(cue)
        if line["speaker"] == "mentor":
            mentor_track = mentor_track.overlay(audio, position=start)
        else:
            learner_track = learner_track.overlay(audio, position=start)
        duration = len(audio) + GAP_MS
        segment_specs.append((pictures[line["visual"]], duration))
        cursor += duration

    outro_ms = DURATION_MS - cursor
    if outro_ms < 500:
        raise RuntimeError(f"Not enough time for closing shot: {outro_ms} ms")
    segment_specs.append((pictures["outro"], outro_ms))

    # Independent speaker stems.
    mentor_track.export(out / "voice-mentor.wav", format="wav")
    learner_track.export(out / "voice-learner.wav", format="wav")
    dialogue = mentor_track.overlay(learner_track)
    dialogue.export(out / "dialogue-mix.wav", format="wav")

    music_path = audio_dir / "original-tech-bed.wav"
    synthesize_music(ffmpeg, music_path)
    music = AudioSegment.from_file(music_path, format="wav").set_frame_rate(48000).set_channels(2) - 1.0
    # short original UI pings, quietly mixed under dialogue
    sfx = AudioSegment.silent(duration=DURATION_MS).set_frame_rate(48000).set_channels(2)
    ping_path = audio_dir / "ui-ping.wav"
    run([ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
         "-f", "lavfi", "-i", "sine=frequency=880:sample_rate=48000:duration=0.16",
         "-af", "afade=t=out:st=0.05:d=0.11,volume=0.12", "-ac", "2", "-c:a", "pcm_s16le", str(ping_path)])
    ping = AudioSegment.from_file(ping_path, format="wav")
    sfx = sfx.overlay(ping, position=150)
    sfx = sfx.overlay(ping - 5, position=INTRO_MS + 12000)
    sfx.export(out / "sfx-stem.wav", format="wav")
    music.export(out / "music-stem.wav", format="wav")
    final_audio = normalize(dialogue.overlay(music).overlay(sfx), headroom=1.2)
    final_audio.export(out / "final-mix.wav", format="wav")
    ass_path = make_subtitles(out, cues)

    # Render intro, dialogue scenes and end card as separate moving shots.
    rendered = []
    for i, (image_path, duration) in enumerate(segment_specs, 1):
        target = clips_dir / f"clip-{i:02d}.mp4"
        render_clip(ffmpeg, image_path, target, duration, i)
        rendered.append(target)
    concat_file = work / "concat.txt"
    concat_file.write_text("".join(f"file '{p.resolve()}'\n" for p in rendered), encoding="utf-8")
    silent_video = work / "picture.mp4"
    run([ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
         "-f", "concat", "-safe", "0", "-i", str(concat_file),
         "-an", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19",
         "-pix_fmt", "yuv420p", "-r", str(FPS), str(silent_video)])
    final_path = out / "AI-Agent-Explained-35s-AZ.mp4"
    ass_filter = str(ass_path.resolve()).replace("\\", "\\\\").replace(":", "\\:").replace("'", "\\'")
    run([ffmpeg, "-y", "-hide_banner", "-loglevel", "error",
         "-i", str(silent_video), "-i", str(out / "final-mix.wav"),
         "-vf", f"ass='{ass_filter}'", "-map", "0:v:0", "-map", "1:a:0",
         "-c:v", "libx264", "-preset", "medium", "-crf", "18",
         "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
         "-ar", "48000", "-t", "35", "-movflags", "+faststart", str(final_path)])

    probe = json.loads(subprocess.check_output([
        ffprobe, "-v", "error", "-show_entries",
        "format=duration:stream=codec_type,codec_name,width,height",
        "-of", "json", str(final_path)
    ], text=True))
    video = next((s for s in probe["streams"] if s["codec_type"] == "video"), None)
    audio = next((s for s in probe["streams"] if s["codec_type"] == "audio"), None)
    duration = float(probe["format"]["duration"])
    if not video or not audio:
        raise RuntimeError("MP4 check failed: video and audio streams are both required.")
    if (int(video["width"]), int(video["height"])) != (W, H):
        raise RuntimeError(f"Unexpected resolution: {video.get('width')}x{video.get('height')}")
    if not 34.7 <= duration <= 35.2:
        raise RuntimeError(f"Unexpected final duration: {duration:.3f}s")
    # Decode the complete output once to catch broken packet tables or timestamps.
    run([ffmpeg, "-v", "error", "-i", str(final_path), "-f", "null", "-"])

    report = {
        "title": manifest["title"],
        "language": "Azerbaijani",
        "duration_seconds": round(duration, 3),
        "resolution": f"{W}x{H}",
        "fps": FPS,
        "video_codec": video["codec_name"],
        "audio_codec": audio["codec_name"],
        "audio_present": True,
        "video_present": True,
        "separate_voice_stems": ["voice-mentor.wav", "voice-learner.wav"],
        "dialogue_lines": len(lines),
        "caption_file": "captions.srt",
        "file_size_bytes": final_path.stat().st_size,
        "quality_check": "PASSED: decoded full MP4; video and audio streams present",
    }
    (out / "render-report.json").write_text(json.dumps(report, ensure_ascii=False, indent=2), encoding="utf-8")
    shutil.rmtree(work, ignore_errors=True)
    print(json.dumps(report, ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"[ERROR] {type(exc).__name__}: {exc}", file=sys.stderr)
        raise SystemExit(1)
