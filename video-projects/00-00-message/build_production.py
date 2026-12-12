#!/usr/bin/env python3
"""Build dialogue and audio stems for the bilingual Roblox cinematic short.

Creates separate EN/DE neural voices plus procedural score, ambience and SFX.
The Pillow scene builder is retained only as a legacy fallback; Blender EEVEE
is the primary visual renderer for the project.
"""
from __future__ import annotations

import argparse
import asyncio
import math
import subprocess
import textwrap
from pathlib import Path

import edge_tts
from PIL import Image, ImageDraw, ImageFilter, ImageFont

ROOT = Path(__file__).resolve().parent
W, H = 720, 1280
FPS = 24
BACKGROUND_CACHE = {}
DURATIONS = (5, 6, 8, 11, 9, 6)
MESSAGES = {
    "en": {
        "warning": "DON'T LOOK\nBEHIND YOU!",
        "room": "I'M IN YOUR ROOM.",
        "never": "I'VE NEVER\nLEFT YOU.",
        "friend": "NOW CHECK YOUR\nFRIEND'S PHONE.",
    },
    "de": {
        "warning": "SIEH NICHT\nHINTER DICH!",
        "room": "ICH BIN IN DEINEM ZIMMER.",
        "never": "ICH HABE DICH\nNIE VERLASSEN.",
        "friend": "SCHAU JETZT AUF DAS HANDY\nDEINES FREUNDES.",
    },
}
DIALOGUE = {
    "en": {
        "alex": [(5200, "Who is this? Noah... is that you?"), (13000, "This… can't be real."), (21000, "There's nobody here!")],
        "unknown": [(33200, "I've never left you.")],
        "noah": [(40200, "Alex...? I'm getting the same message.")],
    },
    "de": {
        "alex": [(5200, "Wer ist das? Noah... bist du das?"), (13000, "Das ... kann nicht sein."), (21000, "Hier ist niemand!")],
        "unknown": [(33200, "Ich habe dich nie verlassen.")],
        "noah": [(40200, "Alex...? Ich bekomme dieselbe Nachricht.")],
    },
}
VOICES = {
    "en": {"alex": "en-US-GuyNeural", "unknown": "en-US-ChristopherNeural", "noah": "en-US-RyanNeural"},
    "de": {"alex": "de-DE-ConradNeural", "unknown": "de-DE-KillianNeural", "noah": "de-DE-BerndNeural"},
}
ANIM_FPS = 15


def font(size: int, bold: bool = False) -> ImageFont.FreeTypeFont:
    candidates = [
        "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
        "/usr/share/fonts/truetype/liberation2/LiberationSans-Bold.ttf" if bold else "/usr/share/fonts/truetype/liberation2/LiberationSans-Regular.ttf",
    ]
    for candidate in candidates:
        if Path(candidate).exists():
            return ImageFont.truetype(candidate, size)
    return ImageFont.load_default()


def centered(draw: ImageDraw.ImageDraw, xy, text: str, fnt, fill, spacing: int = 6) -> None:
    draw.multiline_text(xy, text, font=fnt, fill=fill, anchor="mm", align="center", spacing=spacing, stroke_width=1, stroke_fill=(5, 10, 22, 180))


def glow(image: Image.Image, box, color=(50, 135, 255), blur=42, opacity=150) -> None:
    layer = Image.new("RGBA", image.size, (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    d.ellipse(box, fill=(*color, opacity))
    image.alpha_composite(layer.filter(ImageFilter.GaussianBlur(blur)))


def background(kind: str) -> Image.Image:
    if kind in BACKGROUND_CACHE:
        return BACKGROUND_CACHE[kind].copy()
    im = Image.new("RGBA", (W, H))
    px = im.load()
    for y in range(H):
        t = y / H
        base = (int(8 + 9*t), int(15 + 16*t), int(34 + 24*t), 255)
        for x in range(W):
            # Subtle cool centre light and dark edge falloff.
            edge = max(0.72, 1 - abs(x-W/2)/(W*1.25))
            px[x, y] = (int(base[0]*edge), int(base[1]*edge), int(base[2]*edge), 255)
    d = ImageDraw.Draw(im, "RGBA")
    if kind in ("bedroom", "noah"):
        d.rectangle((0, 780, W, H), fill=(12, 20, 39, 255))
        d.polygon([(0, 760), (W, 760), (W, H), (0, H)], fill=(17, 25, 46, 255))
        d.rectangle((55, 180, 310, 555), fill=(7, 17, 36, 255), outline=(43, 74, 112, 255), width=8)
        d.line((182, 183, 182, 550), fill=(39, 70, 107, 255), width=6)
        d.line((58, 365, 307, 365), fill=(39, 70, 107, 255), width=6)
        d.rectangle((405, 740, 690, 1000), fill=(15, 26, 47, 255))
        d.rectangle((385, 710, 700, 770), fill=(32, 50, 76, 255))
        d.rectangle((430, 660, 690, 740), fill=(20, 31, 52, 255))
        glow(im, (20, 60, 330, 500), (25, 90, 170), 65, 75)
    elif kind == "hall":
        d.polygon([(0, 0), (W, 0), (W, H), (0, H)], fill=(8, 14, 30, 255))
        d.polygon([(100, 0), (620, 0), (720, H), (0, H)], fill=(16, 27, 48, 255))
        d.polygon([(100, 0), (620, 0), (720, 1280), (0, 1280)], outline=(40, 61, 91, 160), width=5)
        for y in range(260, 1080, 170):
            d.line((0, y, W, y+int((y-260)*0.23)), fill=(34, 50, 75, 120), width=3)
        for x in (160, 360, 560):
            d.rectangle((x-36, 80, x+36, 116), fill=(70, 91, 120, 150))
        glow(im, (250, 50, 480, 250), (75, 115, 180), 75, 75)
    BACKGROUND_CACHE[kind] = im.copy()
    return im


def cuboid(draw, x, y, w, h, depth, front, side=None, top=None, outline=(5, 11, 22, 255)):
    side = side or tuple(max(0, c-35) for c in front[:3]) + (255,)
    top = top or tuple(min(255, c+22) for c in front[:3]) + (255,)
    draw.polygon([(x, y), (x+depth, y-depth), (x+w+depth, y-depth), (x+w, y)], fill=top, outline=outline)
    draw.polygon([(x+w, y), (x+w+depth, y-depth), (x+w+depth, y+h-depth), (x+w, y+h)], fill=side, outline=outline)
    draw.rectangle((x, y, x+w, y+h), fill=front, outline=outline, width=3)


def avatar(im: Image.Image, x: int, y: int, scale: float = 1.0, outfit="white", hair="black", running=False, unknown=False, motion: float = 0.0):
    d = ImageDraw.Draw(im, "RGBA")
    s = scale
    bob = int(4 * math.sin(motion * math.tau)) if motion else 0
    y += bob
    if unknown:
        skin=(4, 7, 15, 255); torso=(3, 5, 12, 255); pants=(2, 4, 10, 255); hairc=(1, 2, 7, 255)
    else:
        skin=(195, 150, 116, 255); torso=(238, 241, 247, 255) if outfit=="white" else (173, 42, 51, 255)
        pants=(29, 68, 132, 255) if outfit=="white" else (29, 35, 53, 255)
        hairc=(12, 14, 21, 255) if hair=="black" else (186, 142, 73, 255)
    # Block legs / shoes.
    leg_y=y+int(225*s)
    stride=int((15 + 13*math.sin(motion * math.tau))*s) if running else int(3*math.sin(motion * math.tau)*s)
    arm_swing=int(18*math.sin(motion * math.tau)*s) if running else int(4*math.sin(motion * math.tau)*s)
    cuboid(d, x+int(18*s), leg_y, int(38*s), int(105*s), int(13*s), pants)
    cuboid(d, x+int(65*s), leg_y-stride, int(38*s), int(105*s), int(13*s), pants)
    shoe=(239,242,248,255) if outfit=="white" else (13,17,27,255)
    d.rounded_rectangle((x+int(9*s), y+int(318*s), x+int(68*s), y+int(350*s)), radius=int(7*s), fill=shoe, outline=(5,9,17,255), width=max(1,int(2*s)))
    d.rounded_rectangle((x+int(58*s), y+int(318*s)-stride, x+int(122*s), y+int(350*s)-stride), radius=int(7*s), fill=shoe, outline=(5,9,17,255), width=max(1,int(2*s)))
    # Torso and block arms.
    cuboid(d, x+int(8*s), y+int(105*s), int(105*s), int(124*s), int(18*s), torso)
    arm_y=y+int(120*s)
    d.rounded_rectangle((x-int(14*s), arm_y+arm_swing, x+int(14*s), y+int(224*s)+arm_swing), radius=int(5*s), fill=skin if not unknown else torso, outline=(4,8,17,255), width=max(1,int(2*s)))
    d.rounded_rectangle((x+int(109*s), arm_y-arm_swing, x+int(137*s), y+int(224*s)-arm_swing), radius=int(5*s), fill=skin if not unknown else torso, outline=(4,8,17,255), width=max(1,int(2*s)))
    # Square head with bevel.
    cuboid(d, x+int(9*s), y, int(103*s), int(99*s), int(16*s), skin, outline=(5,9,18,255))
    d.rectangle((x+int(7*s), y-int(10*s), x+int(115*s), y+int(16*s)), fill=hairc, outline=(2,4,8,255), width=max(1,int(2*s)))
    if not unknown:
        d.rectangle((x+int(28*s), y+int(44*s), x+int(39*s), y+int(55*s)), fill=(17,23,36,255))
        d.rectangle((x+int(77*s), y+int(44*s), x+int(88*s), y+int(55*s)), fill=(17,23,36,255))
        d.line((x+int(50*s), y+int(72*s), x+int(73*s), y+int(72*s)), fill=(72,35,39,255), width=max(1,int(3*s)))
    elif unknown:
        d.ellipse((x+int(25*s), y+int(42*s), x+int(43*s), y+int(60*s)), fill=(255, 22, 35, 255))
        d.ellipse((x+int(77*s), y+int(42*s), x+int(95*s), y+int(60*s)), fill=(255, 22, 35, 255))
        glow(im, (x+int(12*s), y+int(22*s), x+int(108*s), y+int(85*s)), (245, 15, 30), 20, 115)


def phone(im: Image.Image, x: int, y: int, w: int, h: int, message: str | None, clock="00:00"):
    d = ImageDraw.Draw(im, "RGBA")
    d.rounded_rectangle((x+10,y+14,x+w+10,y+h+14), radius=34, fill=(0,0,0,160))
    d.rounded_rectangle((x,y,x+w,y+h), radius=34, fill=(4,7,15,255), outline=(104,130,166,255), width=5)
    d.rounded_rectangle((x+15,y+18,x+w-15,y+h-18), radius=24, fill=(12,22,41,255))
    d.rounded_rectangle((x+w*.39,y+19,x+w*.61,y+29), radius=5, fill=(1,3,8,255))
    centered(d,(x+w/2,y+70),clock,font(max(18,int(w*.12)),True),(232,241,255,255))
    d.line((x+28,y+105,x+w-28,y+105),fill=(55,83,121,255),width=2)
    centered(d,(x+w/2,y+145),"UNKNOWN",font(max(13,int(w*.065)),True),(131,174,224,255))
    if message:
        d.rounded_rectangle((x+22,y+190,x+w-22,y+h-65), radius=18, fill=(22,44,75,255), outline=(63,101,151,255), width=2)
        message_font_size=max(15,int(w*.075))
        max_chars=max(9,int((w-58)/(message_font_size*0.58)))
        wrapped="\n".join(textwrap.fill(line,width=max_chars) for line in message.splitlines())
        centered(d,(x+w/2,y+h*.59),wrapped,font(message_font_size,True),(246,249,255,255),spacing=10)
    d.ellipse((x+w*.47,y+h-42,x+w*.53,y+h-36),fill=(126,146,174,255))


def room_label(im: Image.Image, label: str):
    d=ImageDraw.Draw(im,"RGBA")
    d.rounded_rectangle((28,35,290,88),radius=18,fill=(3,9,22,170),outline=(54,90,135,120),width=2)
    d.text((48,48),label,font=font(22,True),fill=(182,210,245,220))


def make_scene(index: int, locale: str, phase: float = 0.0) -> Image.Image:
    msg=MESSAGES[locale]
    if index in (1,2,3):
        im=background("bedroom")
        room_label(im,"ALEX'S ROOM  •  00:00")
    elif index==4 or index==5:
        im=background("hall")
        room_label(im,"APARTMENT HALLWAY")
    else:
        im=background("noah")
        room_label(im,"NOAH'S ROOM")
    d=ImageDraw.Draw(im,"RGBA")

    if index==1:
        # Desk foreground and the first phone alert.
        d.polygon([(0,850),(W,785),(W,H),(0,H)],fill=(37,43,59,255))
        d.line((0,850,W,785),fill=(104,120,146,190),width=5)
        glow(im,(120,280,630,910),(40,115,210),75,125)
        phone(im,205,360+int(7*math.sin(phase*math.tau)),310,630,msg["warning"])
        d.text((45,1080),"00:00",font=font(46,True),fill=(117,156,210,220))
    elif index==2:
        avatar(im,445+int(5*math.sin(phase*math.tau)),575,0.95,"white","black",motion=phase)
        # dark door behind Alex
        d.rectangle((55,330,285,930),fill=(5,10,22,255),outline=(47,69,101,255),width=8)
        d.ellipse((240,620,258,638),fill=(174,192,214,255))
        phone(im,55,710,205,390,msg["room"])
        glow(im,(380,520,700,930),(25,84,166),55,75)
    elif index==3:
        # A phone camera preview with Alex in front and UNKNOWN behind.
        glow(im,(280,300,700,1000),(245,15,35),75,90)
        phone(im,245,300,395,820,None)
        d.rounded_rectangle((275,490,610,1010),radius=12,fill=(6,11,20,255),outline=(77,103,143,255),width=3)
        d.rectangle((290,505,595,995),fill=(9,19,34,255))
        avatar(im,345,710+int(4*math.sin(phase*math.tau)),0.62,"white","black",motion=phase)
        avatar(im,490+int(18*math.sin(phase*math.tau)),560,0.56,"black","black",unknown=True,motion=phase)
        d.rounded_rectangle((302,520,580,570),radius=10,fill=(0,0,0,135))
        centered(d,(440,545),"CAMERA PREVIEW",font(16,True),(210,225,246,255))
        d.rectangle((390,950,500,965),fill=(18,27,43,255))
    elif index==4:
        # Running Alex, with the far ceiling light shutting down into darkness.
        for x in (100,340,580):
            d.rounded_rectangle((x-40,120,x+40,150),radius=10,fill=(90,131,184,170))
            glow(im,(x-105,110,x+105,300),(56,120,200),50,65)
        # Darken two lamps behind the runner.
        d.rectangle((0,0,210,420),fill=(0,0,0,75))
        avatar(im,250+int(48*phase),520+int(5*math.sin(phase*math.tau)),1.05,"white","black",running=True,motion=phase)
        d.polygon([(0,900),(720,850),(720,1280),(0,1280)],fill=(8,14,27,170))
        d.line((0,1010,720,940),fill=(55,77,106,120),width=4)
    elif index==5:
        # A dark reflection behind the message, only a faint silhouette.
        avatar(im,485+int(14*math.sin(phase*math.tau)),410,1.18,"black","black",unknown=True,motion=phase)
        d.rectangle((0,930,W,H),fill=(4,8,18,160))
        glow(im,(130,230,620,950),(180,28,42),75,95)
        phone(im,180,320+int(5*math.sin(phase*math.tau)),360,700,msg["never"])
        d.rounded_rectangle((40,1080,680,1160),radius=20,fill=(3,7,16,170))
        centered(d,(360,1120),"YOU ARE NOT ALONE.",font(21,True),(163,187,218,220))
    else:
        # Noah remains off-screen in Part 1; only his red jacket sleeve and
        # hand enter the phone close-up, matching the storyboard reference.
        d.rounded_rectangle((20, 850, 330, 1010), radius=48, fill=(155, 30, 43, 255), outline=(4, 8, 17, 255), width=4)
        d.rounded_rectangle((285, 825, 390, 900), radius=24, fill=(195, 150, 116, 255), outline=(4, 8, 17, 255), width=3)
        phone(im,390,420+int(6*math.sin(phase*math.tau)),260,600,msg["friend"])
        glow(im,(365,360,680,1010),(185,28,40),75,95)
        d.rectangle((0,1120,W,H),fill=(3,6,14,150))
        centered(d,(360,1180),"UNKNOWN IS ONLINE",font(20,True),(183,201,225,230))

    # Gentle cinematic grain and a restrained vignette.
    vignette=Image.new("L",(W,H),0)
    vd=ImageDraw.Draw(vignette)
    vd.ellipse((-120,-130,W+120,H+160),fill=225)
    vignette=vignette.filter(ImageFilter.GaussianBlur(100))
    dark=Image.new("RGBA",(W,H),(0,0,0,95))
    dark.putalpha(Image.eval(vignette,lambda v: 95-int(v*0.32)))
    im.alpha_composite(dark)
    return im.convert("RGB")


def run(command: list[str]) -> None:
    subprocess.run(command, check=True)


def build_scene_clips(locale: str) -> None:
    out_dir=ROOT/"assets"/"scenes"/locale
    still_dir=ROOT/"assets"/"stills"/locale
    out_dir.mkdir(parents=True,exist_ok=True)
    still_dir.mkdir(parents=True,exist_ok=True)
    for index,duration in enumerate(DURATIONS, start=1):
        still=still_dir/f"scene{index:02d}.png"
        make_scene(index,locale,0.0).save(still,optimize=True)
        clip=out_dir/f"scene{index:02d}.mp4"
        frame_dir=out_dir/f"scene{index:02d}-frames"
        frame_dir.mkdir(parents=True,exist_ok=True)
        frame_count=duration*ANIM_FPS
        for frame in range(frame_count):
            phase=frame/max(1,frame_count-1)
            frame_image=make_scene(index,locale,phase)
            frame_image.save(frame_dir/f"frame{frame:04d}.png",optimize=True)
        # Frame-by-frame character acting, conformed to 24fps and finished
        # with a subtle push-in; the chase shot receives a little more sway.
        zoom="min(zoom+0.00018,1.045)"
        pan_x = "iw/2-(iw/zoom/2)+9*sin(on/90)"
        pan_y = "ih/2-(ih/zoom/2)+7*sin(on/110)"
        if index == 4:
            pan_x = "iw/2-(iw/zoom/2)+15*sin(on/38)"
            pan_y = "ih/2-(ih/zoom/2)+11*sin(on/52)"
        vf=(f"fps={FPS},zoompan=z='{zoom}':x='max(0,min(iw-iw/zoom,{pan_x}))':"
            f"y='max(0,min(ih-ih/zoom,{pan_y}))':d=1:s={W}x{H}:fps={FPS},"
            "eq=contrast=1.08:saturation=1.08:brightness=-0.006,format=yuv420p")
        run(["ffmpeg","-y","-hide_banner","-loglevel","error",
             "-framerate",str(ANIM_FPS),"-i",str(frame_dir/"frame%04d.png"),
             "-vf",vf,"-frames:v",str(duration*FPS),"-r",str(FPS),
             "-c:v","libx264","-preset","veryfast","-crf","20",
             "-pix_fmt","yuv420p",str(clip)])
        for frame_file in frame_dir.glob("*.png"):
            frame_file.unlink()
        frame_dir.rmdir()


async def synthesize_line(text: str, voice: str, output_path: Path, rate: str, pitch: str) -> None:
    """Generate a separate, consistent neural voice line."""
    speaker = edge_tts.Communicate(text, voice=voice, rate=rate, pitch=pitch, volume="+0%")
    await speaker.save(str(output_path))


def build_dialogue(locale: str) -> None:
    audio_dir=ROOT/"assets"/"audio"
    audio_dir.mkdir(parents=True,exist_ok=True)
    # Keep the source speech close to a real actor: almost-natural speed/pitch,
    # gentle dynamics only, and no metallic modulation or heavy synthetic effects.
    voice_specs = {
        "alex": ("-2%", "+0Hz", "highpass=f=65,lowpass=f=15500,acompressor=threshold=0.20:ratio=1.5:attack=18:release=190,alimiter=limit=0.96"),
        "unknown": ("-7%", "-4Hz", "highpass=f=70,lowpass=f=9000,acompressor=threshold=0.20:ratio=1.6:attack=20:release=210,aecho=0.8:0.16:110:0.10,alimiter=limit=0.94"),
        "noah": ("-1%", "+0Hz", "highpass=f=65,lowpass=f=15500,acompressor=threshold=0.20:ratio=1.5:attack=18:release=190,alimiter=limit=0.96"),
    }
    stem_files=[]
    for speaker, lines in DIALOGUE[locale].items():
        line_files=[]
        mp3_files=[]
        delays=[]
        rate,pitch,voice_filter=voice_specs[speaker]
        for i,(delay,line) in enumerate(lines,start=1):
            mp3_path=audio_dir/f".{locale}-{speaker}-line-{i}.mp3"
            wav_path=audio_dir/f".{locale}-{speaker}-line-{i}.wav"
            asyncio.run(synthesize_line(line, VOICES[locale][speaker], mp3_path, rate, pitch))
            run([
                "ffmpeg","-y","-hide_banner","-loglevel","error","-i",str(mp3_path),
                "-af",voice_filter,"-ac","2","-ar","48000","-c:a","pcm_s16le",str(wav_path)
            ])
            line_files.append(wav_path)
            mp3_files.append(mp3_path)
            delays.append(delay)
        args=["ffmpeg","-y","-hide_banner","-loglevel","error","-f","lavfi","-t","45","-i","anullsrc=r=48000:cl=stereo"]
        for wav_path in line_files:
            args += ["-i",str(wav_path)]
        filters=[]
        labels=[]
        for i,delay in enumerate(delays,start=1):
            label=f"v{i}"
            filters.append(f"[{i}:a]aresample=48000,aformat=channel_layouts=stereo,adelay={delay}|{delay}[{label}]")
            labels.append(f"[{label}]")
        filters.append("[0:a]"+"".join(labels)+f"amix=inputs={len(line_files)+1}:duration=first:normalize=0,alimiter=limit=0.92[out]")
        stem=audio_dir/f"dialogue-{locale}-{speaker}.wav"
        args += ["-filter_complex",";".join(filters),"-map","[out]","-t","45","-c:a","pcm_s16le",str(stem)]
        run(args)
        stem_files.append(stem)
        for temporary in line_files+mp3_files:
            temporary.unlink(missing_ok=True)

    args=["ffmpeg","-y","-hide_banner","-loglevel","error"]
    for stem in stem_files:
        args += ["-i",str(stem)]
    inputs="".join(f"[{i}:a]" for i in range(len(stem_files)))
    mix=audio_dir/f"dialogue-{locale}.wav"
    args += ["-filter_complex",f"{inputs}amix=inputs={len(stem_files)}:duration=longest:normalize=0,alimiter=limit=0.95[out]",
             "-map","[out]","-t","45","-c:a","pcm_s16le",str(mix)]
    run(args)


def build_music_and_sfx() -> None:
    """Create an original layered suspense bed and timed procedural SFX stems."""
    audio_dir = ROOT / "assets" / "audio"
    audio_dir.mkdir(parents=True, exist_ok=True)

    # A restrained D-minor-inspired pad made entirely from generated tones:
    # low drone, harmonic layers, slow modulation and filtered air texture.
    music_sources = [
        "sine=frequency=55:sample_rate=48000:duration=45",
        "sine=frequency=73.42:sample_rate=48000:duration=45",
        "sine=frequency=110:sample_rate=48000:duration=45",
        "sine=frequency=146.83:sample_rate=48000:duration=45",
        "sine=frequency=174.61:sample_rate=48000:duration=45",
        "sine=frequency=220:sample_rate=48000:duration=45",
        "anoisesrc=color=pink:sample_rate=48000:duration=45",
    ]
    music_args = ["ffmpeg", "-y", "-hide_banner", "-loglevel", "error"]
    for source in music_sources:
        music_args += ["-f", "lavfi", "-i", source]
    music_filter = [
        "[0:a]lowpass=f=95,volume=0.26,tremolo=f=0.10:d=0.42[bass]",
        "[1:a]lowpass=f=180,volume=0.13,tremolo=f=0.12:d=0.36[sub]",
        "[2:a]lowpass=f=330,volume=0.075,tremolo=f=0.11:d=0.32[lowpad]",
        "[3:a]lowpass=f=620,volume=0.045,tremolo=f=0.10:d=0.44[midpad]",
        "[4:a]lowpass=f=1000,volume=0.026,tremolo=f=0.13:d=0.28[upperpad]",
        "[5:a]lowpass=f=1700,volume=0.012,tremolo=f=0.10:d=0.50[shimmer]",
        "[6:a]highpass=f=420,lowpass=f=2600,volume=0.003,tremolo=f=0.10:d=0.55[air]",
        "[bass][sub][lowpad][midpad][upperpad][shimmer][air]"
        "amix=inputs=7:duration=longest:normalize=0,"
        "lowpass=f=2400,aecho=0.8:0.12:85:0.06,"
        "afade=t=in:st=0:d=2,afade=t=out:st=41:d=4,volume=0.68,"
        "alimiter=limit=0.80[out]"
    ]
    music_args += [
        "-filter_complex", ";".join(music_filter),
        "-map", "[out]", "-t", "45", "-ar", "48000", "-ac", "2",
        "-c:a", "pcm_s16le", str(audio_dir / "music.wav")
    ]
    run(music_args)

    # Every effect is synthesized locally; there are no bundled third-party
    # recordings. The final renderer ducks this SFX stem below active dialogue.
    events = [
        # Notification pings at the authored message beats.
        (350, "sine=frequency=880:sample_rate=48000:duration=0.16",
         "afade=t=out:st=0.08:d=0.08,volume=0.18"),
        (5100, "sine=frequency=1040:sample_rate=48000:duration=0.16",
         "afade=t=out:st=0.08:d=0.08,volume=0.16"),
        (30500, "sine=frequency=880:sample_rate=48000:duration=0.16",
         "afade=t=out:st=0.08:d=0.08,volume=0.14"),
        (39800, "sine=frequency=1040:sample_rate=48000:duration=0.16",
         "afade=t=out:st=0.08:d=0.08,volume=0.16"),
        (40700, "sine=frequency=880:sample_rate=48000:duration=0.16",
         "afade=t=out:st=0.08:d=0.08,volume=0.14"),

        # Eight soft impacts create a readable hallway running rhythm.
        (21000, "sine=frequency=72:sample_rate=48000:duration=0.13",
         "lowpass=f=150,afade=t=out:st=0.025:d=0.105,volume=0.28"),
        (21600, "sine=frequency=78:sample_rate=48000:duration=0.13",
         "lowpass=f=160,afade=t=out:st=0.025:d=0.105,volume=0.25"),
        (22200, "sine=frequency=72:sample_rate=48000:duration=0.13",
         "lowpass=f=150,afade=t=out:st=0.025:d=0.105,volume=0.28"),
        (22800, "sine=frequency=78:sample_rate=48000:duration=0.13",
         "lowpass=f=160,afade=t=out:st=0.025:d=0.105,volume=0.25"),
        (23400, "sine=frequency=72:sample_rate=48000:duration=0.13",
         "lowpass=f=150,afade=t=out:st=0.025:d=0.105,volume=0.28"),
        (24000, "sine=frequency=78:sample_rate=48000:duration=0.13",
         "lowpass=f=160,afade=t=out:st=0.025:d=0.105,volume=0.25"),
        (24600, "sine=frequency=72:sample_rate=48000:duration=0.13",
         "lowpass=f=150,afade=t=out:st=0.025:d=0.105,volume=0.28"),
        (25200, "sine=frequency=78:sample_rate=48000:duration=0.13",
         "lowpass=f=160,afade=t=out:st=0.025:d=0.105,volume=0.25"),

        # Lighting clicks, phone vibration, a low reveal impact and a short
        # digital-glitch burst. Their levels are intentionally restrained.
        (19000, "sine=frequency=1800:sample_rate=48000:duration=0.055",
         "highpass=f=900,afade=t=out:st=0.008:d=0.047,volume=0.12"),
        (22000, "sine=frequency=1550:sample_rate=48000:duration=0.055",
         "highpass=f=800,afade=t=out:st=0.008:d=0.047,volume=0.11"),
        (26000, "sine=frequency=1350:sample_rate=48000:duration=0.055",
         "highpass=f=750,afade=t=out:st=0.008:d=0.047,volume=0.10"),
        (30000, "sine=frequency=82:sample_rate=48000:duration=0.65",
         "bandpass=f=90:w=55,tremolo=f=18:d=0.72,afade=t=out:st=0.30:d=0.35,volume=0.20"),
        (30000, "sine=frequency=48:sample_rate=48000:duration=0.9",
         "lowpass=f=85,afade=t=out:st=0.18:d=0.72,volume=0.24"),
        (11200, "anoisesrc=color=white:sample_rate=48000:duration=0.32",
         "highpass=f=700,lowpass=f=5200,afade=t=in:st=0:d=0.04,afade=t=out:st=0.10:d=0.22,volume=0.055"),
    ]

    sfx_args = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "lavfi", "-t", "45", "-i", "anullsrc=r=48000:cl=stereo",
    ]
    filters = []
    labels = []
    for index, (delay_ms, source, effect_filter) in enumerate(events, start=1):
        sfx_args += ["-f", "lavfi", "-i", source]
        label = f"s{index}"
        filters.append(
            f"[{index}:a]{effect_filter},aresample=48000,"
            f"aformat=channel_layouts=stereo,adelay={delay_ms}|{delay_ms}[{label}]"
        )
        labels.append(f"[{label}]")
    filters.append(
        "[0:a]" + "".join(labels)
        + f"amix=inputs={len(events) + 1}:duration=first:normalize=0,"
        "alimiter=limit=0.80[out]"
    )
    sfx_args += [
        "-filter_complex", ";".join(filters),
        "-map", "[out]", "-t", "45", "-ar", "48000", "-ac", "2",
        "-c:a", "pcm_s16le", str(audio_dir / "sfx.wav")
    ]
    run(sfx_args)

    # Build an independent 45-second ambience stem. Bedroom room tone is
    # crossfaded into a low hallway air/hum bed, then back into a quiet room
    # tone for Noah's final phone shot. It is mixed and ducked separately.
    ambience_args = [
        "ffmpeg", "-y", "-hide_banner", "-loglevel", "error",
        "-f", "lavfi", "-i", "anoisesrc=color=pink:sample_rate=48000:duration=45",
        "-f", "lavfi", "-i", "sine=frequency=58:sample_rate=48000:duration=45",
    ]
    ambience_filter = [
        "[0:a]highpass=f=110,lowpass=f=900,volume=0.012,"
        "volume='if(lt(t,18),1,if(lt(t,20),(20-t)/2,if(lt(t,38),0,if(lt(t,40),(t-38)/2,1))))':eval=frame[room]",
        "[1:a]lowpass=f=90,volume=0.006,"
        "volume='if(lt(t,18),0,if(lt(t,20),(t-18)/2,if(lt(t,38),1,if(lt(t,40),(40-t)/2,0))))':eval=frame[hall]",
        "[room][hall]amix=inputs=2:duration=longest:normalize=0,"
        "afade=t=in:st=0:d=1.5,afade=t=out:st=43:d=2,"
        "alimiter=limit=0.80[out]",
    ]
    ambience_args += [
        "-filter_complex", ";".join(ambience_filter),
        "-map", "[out]", "-t", "45", "-ar", "48000", "-ac", "2",
        "-c:a", "pcm_s16le", str(audio_dir / "ambience.wav")
    ]
    run(ambience_args)


def main() -> None:
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--locale",choices=("en","de","both"),default="both")
    parser.add_argument("--skip-scenes",action="store_true",
                        help="Skip the legacy Pillow scenes because Blender has already rendered the 3D clips.")
    args=parser.parse_args()
    locales=("en","de") if args.locale=="both" else (args.locale,)
    for locale in locales:
        if not args.skip_scenes:
            print(f"Building {locale.upper()} legacy visual scenes...",flush=True)
            build_scene_clips(locale)
        print(f"Building {locale.upper()} dialogue...",flush=True)
        build_dialogue(locale)
    build_music_and_sfx()
    print("Dialogue, score, ambience and SFX assets are ready.",flush=True)


if __name__=="__main__":
    main()
