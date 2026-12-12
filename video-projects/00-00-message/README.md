# 00:00 Message — Roblox Mystery Shorts

**Status:** Pre-production / bilingual localization complete  
**Format:** YouTube Shorts, 9:16 vertical, 1080×1920 target  
**Target duration:** 45 seconds  
**Visual style:** Cinematic animated cartoon with expressive Roblox-inspired block characters  
**Release languages:** English (EN) and German (DE), as separate versions

## Release design

The visual edit is shared. Dialogue, voice recording, subtitles and final export are separate:
- **EN version:** English dialogue + English on-screen message text + English subtitles.
- **DE version:** German dialogue + German on-screen message text + German subtitles.

Never mix English and German dialogue or subtitles in one export. Do not bake text into generated video frames; add phone messages and subtitles during editing so each language remains editable.

## Production stages
1. Concept & continuity — complete.
2. Script & localization — English and German packs prepared separately.
3. Storyboard & visual prompts — one shared, language-neutral visual sequence.
4. Voice production — record/generate two separate voice tracks.
5. Scene generation — six matching Roblox-style shots.
6. Editing — create two exports from the same visuals.
7. Quality check & release — validate both language versions independently.

## Project files
- story-bible.md — canon, characters, world and continuity.
- storyboard.json — language-neutral six-shot plan.
- script-en.md / script-de.md — separate timed scripts.
- locales/en/ — English captions and voice direction.
- locales/de/ — German captions and voice direction.
- production-notes.md — shared visual rules and separate audio/export settings.
- visual-prompts.md — locked Roblox character, location and six-scene prompts.
- blender_production.py — renders six shared cinematic Roblox-style 3D scenes in Blender EEVEE, with matching camera moves and stylized cel/toon materials.
- build_production.py — generates separate English/German neural dialogue WAVs, a procedural suspense score, a location ambience stem and timed procedural SFX. The Pillow scene builder remains a legacy fallback.
- render.py — FFmpeg renderer that outputs one selected language version; burns dialogue-only captions while phone messages are rendered inside the phone UI.
- assets/scenes/README.md — six shared clean video inputs required by the renderer.
- assets/audio/README.md — separate English/German dialogue stems plus shared score, ambience and SFX stems.
- validate_localization.py — checks scene timing and EN/DE subtitle alignment.
- GitHub Actions validates localization and Skill packages on project changes. A separate feature-branch workflow creates a low-resolution review preview; the full bilingual 3D render is manual-only and requires `approve_full_render=true`, then publishes the MP4s and editable audio stems as a downloadable Actions artifact.

## Important production rule
Keep Alex, Noah and UNKNOWN visually identical in both language versions. The only differences between EN and DE exports are spoken dialogue, localized phone messages, subtitles and language metadata.

## GitHub-only production path

The primary visual path uses Blender EEVEE to render six stylized, low-poly Roblox-inspired 3D scenes; Pillow remains only as a legacy fallback scene builder. FFmpeg assembles shots, dissolves, localized dialogue captions and audio stems into the final MP4. Edge TTS provides separate EN/DE neural dialogue voices. This is procedural stylized 3D with simple pose animation, not photorealistic animation or a professional phoneme-synced character rig. The `00:00 Message` story, character designs, scene order, localized messages and separate language masters remain unchanged.

## Independent audio deliverables

Each language export includes separate dialogue WAV files for Alex, UNKNOWN and Noah, plus shared suspense-score, location-ambience and SFX WAV files. The MP4 uses a balanced mix with music, ambience and effects ducked under speech; the source WAV stems remain individually editable for later voice, timing and volume changes.

## YouTube quality presets and final QC

The Blender generator now supports:
- `--quality youtube`: native 1080×1920 at 30 fps, 64 render samples.
- `--quality balanced`: 720×1280 at 24 fps, 32 samples; used by hosted GitHub Actions.
- `--quality preview`: 540×960 at 15 fps, for blocking/timing checks only.

Use the `youtube` preset locally on a capable machine for the highest-quality scene renders. The hosted workflow deliberately uses `balanced` to keep software rendering feasible. The final FFmpeg stage preserves the source frame rate, exports a 1080×1920 H.264/AAC master, burns dialogue-only captions into a mobile-safe lower area by default, applies loudness finishing, and invokes the shared YouTube QC gate.

See [YouTube Cinematic Production Pipeline](../youtube-cinematic-pipeline/README.md) for local commands, export profiles and quality-gate details. A 1080p final file made from balanced 720p source clips is an upscaled 1080p delivery, not a native 1080p render.

## Director-led production and quality gates

For future episodes, follow [DIRECTOR_WORKFLOW.md](../youtube-cinematic-pipeline/DIRECTOR_WORKFLOW.md): approve the story/script, storyboard, character references and audio plan before full generation; inspect a representative preview with picture and sound; then render the full cut, inspect the exact MP4 at normal speed and repair only failed shots/joins. Keep English and German dialogue, message text and subtitles as independent masters.

This project's existing six-shot Roblox 3D visual identity remains the source of truth. The Stickman Video Director source contributes a production workflow, not a replacement character style or an imported renderer.

## Preview-first GitHub Actions workflow

Use **Actions → Preview 00:00 Message — Review Before Full Render** to create a 540×960 / 15 fps language-specific MP4 and editable dialogue/score/ambience/SFX stems. Watch and listen to the preview before authorizing a full export. The full bilingual workflow is now manual-only and asks for `approve_full_render=true`; pushes no longer launch a full Blender render automatically.

The hosted full export uses the balanced 720p24 render preset and upscales the final delivery to 1080×1920 while preserving 24 fps. A native 1080p30 final is available through the local `--quality youtube` Blender preset on a capable system.
