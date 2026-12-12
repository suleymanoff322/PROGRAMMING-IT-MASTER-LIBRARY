# YouTube Cinematic Production Pipeline

A reusable delivery and quality-control standard for cinematic YouTube Shorts and long-form videos. It combines the project library's existing character, story, editing, sound and localization workflows with selected visual techniques researched from the Summer Cycle Three.js reference.

This is a production toolkit, not a guarantee of views, retention or monetization.

## What the pipeline standardizes

- Story-first shot planning: hook, visual context, escalation, emotional beat, payoff and a clean ending/series hand-off.
- Consistent character identity, props, screen direction, eyelines, lighting and location geometry.
- Optional stylized 3D look: stepped cel/toon shading, restrained rim lighting, readable silhouettes, motivated depth of field and smooth camera movement.
- Picture-led transitions: motivated cuts, short dissolves, match-on-action and sound bridges instead of effects on every cut.
- Separate dialogue, music, ambience and Foley stems, with music ducking under speech.
- Localized dialogue and dialogue-only captions for each release language.
- A technical MP4 quality gate using ffprobe/ffmpeg.

## Delivery profiles

See [profiles.json](profiles.json) for machine-readable settings.

| Profile | Frame | Resolution | Frame rate | YouTube SDR bitrate reference |
|---|---:|---:|---|---|
| Shorts | 9:16 | 1080×1920 | Preserve source (common: 24/25/30; 48/50/60 also accepted) | 8 Mbps standard-rate / 12 Mbps high-rate |
| Standard | 16:9 | 1920×1080 | Preserve source | 8 Mbps standard-rate / 12 Mbps high-rate |
| 4K | 16:9 | 3840×2160 | Preserve source | 35–45 Mbps standard-rate / 53–68 Mbps high-rate |

For SDR, target BT.709. Recommended upload container is MP4, video H.264 High Profile, progressive, 4:2:0, with AAC-LC audio at 48 kHz. YouTube's published reference for stereo audio is 384 kbps. Upload the same frame rate as the source rather than converting 24 fps footage to 30 fps merely to match a preset.

These are YouTube's upload recommendations, not minimum acceptance requirements. The QC tool treats bitrate as a warning/reference and checks the core profile properties as blocking requirements.

Source: [YouTube recommended upload encoding settings](https://support.google.com/youtube/answer/1722171).

## Quality gate

Requires FFmpeg and ffprobe on PATH. It does not alter the video.

```bash
python quality_gate.py --profile shorts --expected-duration 45 output/short.mp4
python quality_gate.py --profile standard output/long-form.mp4
python quality_gate.py --profile 4k output/4k-master.mp4
```

The gate checks:
- MP4 container and fast-start atom placement.
- Resolution, H.264 codec/profile, pixel format, progressive scan and frame rate.
- BT.709 tags and square pixels.
- AAC audio, 48 kHz sample rate and stereo channel count.
- Reference bitrates and an FFmpeg loudness/true-peak measurement.

Warnings require a human decision. A passing report does not assess story quality, visual defects, intelligibility, rights, thumbnail/title accuracy or whether the video feels finished. Watch the full export with sound on before release.

## 00:00 Message — Roblox cinematic example

The project now has three Blender render presets:

- `youtube`: native 1080×1920, 30 fps, 64 render samples, higher-quality H.264 scene clips. Recommended for a capable local machine.
- `balanced`: 720×1280, 24 fps, 32 samples. Used by the hosted GitHub Actions runner to keep software rendering practical; final export is conformed to 1080×1920 while preserving 24 fps.
- `preview`: 540×960, 15 fps, 12 samples. For quick blocking and timing review only.

### Local high-quality render

From the repository root, with Blender, FFmpeg and Python dependencies installed:

```bash
blender --background --factory-startup --python-exit-code 1 \
  --python video-projects/00-00-message/blender_production.py \
  -- --locale both --quality youtube

python video-projects/00-00-message/build_production.py --locale both --skip-scenes

python video-projects/00-00-message/render.py --locale en \
  --scene-dir video-projects/00-00-message/assets/scenes/en \
  --output output/The-00-00-Message-EN.mp4

python video-projects/00-00-message/render.py --locale de \
  --scene-dir video-projects/00-00-message/assets/scenes/de \
  --output output/Die-Nachricht-um-Mitternacht-DE.mp4
```

The renderer burns each language's dialogue-only SRT into a lower safe area by default and keeps the matching SRT sidecar available. Use `--no-burn-captions` to export without burned-in captions.

The local `youtube` preset uses substantially more render time and memory than `balanced`. Start with one language or `preview` when checking a scene or when the machine cannot handle the full preset. The repository's hosted workflow intentionally uses `balanced`; it produces a clean 1080p delivery file from 720p scene sources, but it is not the same as a native 1080p Blender render.

## Editorial acceptance checklist

- First meaningful visual or story question appears immediately; avoid a logo intro.
- Every shot has one primary action and a motivated camera move.
- Characters, wardrobe, props, screen direction and environment match between cuts.
- Dialogue can be understood on phone speakers; music and effects never mask it.
- Captions are accurate, timed and placed clear of Shorts UI overlays.
- The opening, thumbnail, title and actual story promise the same thing.
- Watch the exported MP4 from beginning to end; review the opening and final frame on a phone-sized display.
- Confirm rights for voices, music, fonts, footage, models and reference images.

## How the Summer Cycle reference is used

Only reusable production ideas are adapted: stepped toon shading, silhouette rim light, atmospheric lighting, controlled camera motion and layered ambience. Its interactive bicycle game, controls and deployment code are not copied into the video pipeline. The source intake record remains under `sources/summer-cycle/` pending deeper static review.

## Director-led workflow

Follow [DIRECTOR_WORKFLOW.md](DIRECTOR_WORKFLOW.md) for the full pre-production approval gate, Model/Code/Hybrid Engine routing, representative preview, source-to-edited-shot ledger, independent sound timeline, actual-MP4 review, targeted repair and YouTube publishing kit. It is adapted from the Stickman Video Director project's process; its stickman art style and bundled assets are not imported into the Roblox 3D project.


## Preview-first release gate for the Roblox short

The 00:00 Message project has separate manual workflows:

1. Run **Actions → Preview 00:00 Message — Review Before Full Render** and choose EN or DE. It creates a 540×960 / 15 fps review MP4 with the matching language voice, score, SFX and captions. This is an internal preview, not a YouTube master.
2. Watch/listen to that artifact at normal speed on a phone-sized display. Check acting, scene joins, voice naturalness, captions and audio balance. Revise the affected shot if needed.
3. Only after the preview, script, storyboard and audio plan are approved, run **Actions → Build 00:00 Message — Animated Cartoon Cinematic EN and DE** and set `approve_full_render=true`. If the flag is false, the full-render job is skipped.

The hosted full render uses the balanced 720×1280 / 24 fps Blender preset and conforms it to a 1080×1920 / 24 fps export. It is an upscaled 1080p delivery, not a native 1080p render. For native 1080×1920 / 30 fps, 64-sample scene rendering, run the local `youtube` preset on a capable machine using the commands above.


## Implementation scope

The reusable profiles and QC tool cover Shorts, 16:9 and 4K delivery checks, but the current Blender/FFmpeg example renderer in `video-projects/00-00-message/` is a **9:16 Shorts renderer only**. The 16:9 and 4K profiles are upload/QC references; this PR does not claim to implement full landscape or 4K scene rendering. Those exporters require separate framing, composition and render tests.
