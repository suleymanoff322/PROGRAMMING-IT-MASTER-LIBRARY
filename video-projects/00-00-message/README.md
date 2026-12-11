# 00:00 Message — Roblox Mystery Shorts

**Status:** Pre-production / bilingual localization complete  
**Format:** YouTube Shorts, 9:16 vertical, 1080×1920 target  
**Target duration:** 45 seconds  
**Visual style:** Cinematic Roblox blocky 3D machinima  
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
- render.py — FFmpeg renderer that outputs one selected language version.
- assets/scenes/README.md — six shared clean video inputs required by the renderer.
- assets/audio/README.md — separate English/German dialogue stems and optional shared music/SFX.
- validate_localization.py — checks scene timing and EN/DE subtitle alignment.
- GitHub Actions validates localization and Python syntax on project changes; a manual workflow renders both MP4 versions once source assets are present.

## Important production rule
Keep Alex, Noah and UNKNOWN visually identical in both language versions. The only differences between EN and DE exports are spoken dialogue, localized phone messages, subtitles and language metadata.
