# Production Notes — 00:00 Message

## Visual direction
- Roblox blocky 3D look is mandatory: square heads, blocky limbs, recognizable Roblox proportions.
- Cinematic polish: controlled depth of field, dramatic practical lights, restrained glow and crisp silhouettes.
- Vertical 9:16 framing. Keep faces, phone screens and message text in the central safe area.
- Night palette: cool blue-gray shadows with restrained red accents only on UNKNOWN's eyes.
- Avoid photorealistic human anatomy; characters must clearly look like Roblox avatars.
- Generate clean phone screens and empty text areas. Do not render dialogue, subtitles or legible messages into the video model's frames.

## Character continuity
- Reuse the same reference image / character seed for Alex and UNKNOWN in every shot.
- Alex: black hair, white hoodie, blue trousers, white sneakers.
- Noah: sandy-blond hair, red jacket, dark trousers, black sneakers.
- UNKNOWN: black hooded outfit, featureless dark face, two faint red eye lights.
- Do not change hair, clothes, body scale or accessories between scenes.
- Reuse the same six visual shots for EN and DE exports.

## Phone UI
- Fictional generic smartphone chat interface. No real brand logos.
- Sender name: UNKNOWN.
- Add localized message text in post-production from the matching EN or DE caption track.
- Keep message design, font, placement and animation identical between languages.

## Editing rhythm
- No intro logo.
- First notification appears in the first second.
- Keep the first warning readable for at least 1.5 seconds.
- Use hard cuts for the reveal and final cliffhanger; use short motivated transitions elsewhere.
- Build tension from subtle ambience to a rising pulse; create a short silence before the final reveal.
- Make two independent exports; never put both language voice tracks in one timeline.

## Audio plan — EN master
- Dialogue: English, natural conversational delivery, consistent young male-presenting voice for Alex.
- Accent target: neutral international English; avoid exaggerated character acting.
- Record dialogue separately from music and effects.

## Audio plan — DE master
- Dialogue: German (Hochdeutsch), natural conversational delivery, same character identity and emotional performance as EN.
- Accent target: clear standard German; avoid regional dialect.
- Record a separate German dialogue track. Do not simply overlay German subtitles on English speech.

## Shared sound design
- Use original or properly licensed suspense music; do not assume copyrighted music is cleared.
- Keep dialogue above music, ambience and effects; independently duck all three under spoken lines.
- Use a continuous low bedroom room-tone bed, smoothly crossfaded into a quiet hallway air/hum bed, then back to bedroom ambience for Noah's closing shot.
- Use subtle notification, phone vibration, footsteps/impacts, electrical clicks and digital-glitch effects; retain separate editable WAV stems.
- No excessive jump-scare volume spikes.

## Export targets
- EN: The-00-00-Message-EN.mp4 + The-00-00-Message-EN.srt
- DE: Die-Nachricht-um-Mitternacht-DE.mp4 + Die-Nachricht-um-Mitternacht-DE.srt
- MP4, H.264 video, AAC audio.
- 1080×1920, 30 fps preferred (24 fps acceptable if all shots match).
- Target 45 seconds per version.
- Check captions, safe margins, audio clipping, language purity and character continuity independently.

## YouTube cinematic visual finish — updated

- Primary local render target: native 1080×1920, 30 fps, Blender Eevee, 64 samples, H.264 High Profile scene clips.
- Hosted GitHub Actions uses the documented balanced preset (720×1280 at 24 fps) because its software-rendered runner has limited GPU acceleration. The final export is 1080×1920 and preserves the source 24 fps; it must not be described as a native 1080p render.
- Apply a stylized three-band cel/toon lighting ramp to non-emissive materials, with a subtle facing-based rim light for character silhouettes. Keep phone displays and UNKNOWN's red eyes emissive and controlled.
- Keep the Roblox block-avatar silhouette: square bevelled head, block limbs, consistent hoodie colours and recognizable proportions. Do not replace characters with photoreal humans or round anime figures.
- Use one intentional camera move per shot: slow push-in for the phone hook, restrained push for dialogue, over-shoulder phone reveal, tracking move for the hallway run, and a tight insert for the final message.
- Use depth of field to separate the focal object from the room, not to blur the phone text or character eyes. Keep glow subtle so screen text remains readable.
- Preserve the midnight blue/cyan palette and warm practical lamp contrast throughout. Lighting can change with the story beat, but the scene remains at night.
- Dialogue-only captions are burned into a consistent lower safe area by default. Phone messages remain part of the scene artwork and are not duplicated in the caption track.
- Master audio is normalized after dialogue/music/ambience/SFX mixing; speech stays forward, all beds duck under dialogue, and notification impacts are kept below jump-scare levels.
- Keep dialogue, score, ambience and SFX as four distinct source stems. The score, ambience and effects are procedural FFmpeg-generated audio, not a professionally recorded Foley pack or composed soundtrack.
- Output: MP4, H.264 High, 4:2:0, BT.709 SDR, AAC-LC stereo 48 kHz, fast-start enabled. The export is automatically checked by the YouTube QC script.

## Local high-quality build

For native 1080p30 Blender rendering on a capable machine, use `--quality youtube`. For hosted/software rendering use `--quality balanced`. Do not convert the balanced 24 fps source to 30 fps in the final edit.

## Director approval and preview gate

- Freeze the approved story, German/English script, six-shot storyboard, character references and audio plan before full production.
- Preview the opening sequence with the actual visual style, character animation, dialogue, score, ambience and SFX. Review at normal speed and mobile size.
- A preview approval applies only to the exact script/style/reference/audio settings shown. Significant changes reopen review for the affected scope.
- Keep a timeline mapping each source clip to its retained range and final shot; a generated clip is not automatically one edited shot.
- Inspect the encoded MP4 from beginning to end with sound. Repair the defective shot/join/audio cue and its neighboring handles without rerendering accepted scenes unnecessarily.
- Do not mark the film accepted based only on successful render or ffprobe output. Technical QC and human picture/sound review are separate gates.
