# IT Explainer Video Studio

A reusable, cinematic short-video production pipeline for programming, software engineering, AI, cybersecurity, networking, hardware and other technology topics.

It follows the reference video structure: two recurring presenters open with a natural conversation; the edit cuts to visual metaphors, diagrams, code, interfaces and close-up shots; concise subtitles and key labels stay on screen; dialogue, music and effects are mixed as separate stems.

## What the pipeline automates

- Generates each speaker's dialogue with a separate neural voice profile.
- Keeps each character's dialogue in its own editable WAV stem.
- Derives caption timing from the actual generated speech, rather than guessed timings.
- Creates a timed SRT file and a styled ASS subtitle file.
- Turns still images into slow cinematic push-in shots and accepts supplied video clips.
- Cuts the sequence to a vertical 1080×1920, 30 fps timeline.
- Adds optional licensed music and sound effects, then mixes the audio.
- Exports the final captioned MP4, subtitle files, dialogue stems, SFX/music stems, and a render report.
- Runs from GitHub Actions and publishes all deliverables as a downloadable workflow artifact.

## What still needs a visual-generation step

This repository does **not** claim to generate high-quality AI footage without a connected image/video model. For every scene, create one approved image or video in OpenArt, Kling, Runway or another tool, then put it at the exact `visual_asset` path in the episode folder. The included prompt pack provides a shot-by-shot prompt and continuity lock. The render pipeline handles dialogue, scene timing, captions, edit, sound mix and final export.

No OpenArt/Kling API key is assumed or stored. A model API integration can be added later if you choose a provider and provide its approved API credentials through GitHub Actions secrets.

## First episode included

`episodes/api-explained/` is a complete Azerbaijani sample about APIs:

1. A student asks how a food-ordering app talks to a restaurant.
2. The mentor explains the API concept.
3. The waiter metaphor makes the idea memorable.
4. A clean App → API → Server → Database diagram explains the request flow.
5. GET and POST are contrasted.
6. A Python example introduces a real request.
7. Authentication tokens explain why APIs need protection.
8. The two presenters close with a recap and a next-episode hook.

The scene manifest, dialogue, captions, voice casting and visual prompts are prepared. Add the eight approved scene visuals named in `episodes/api-explained/assets/scenes/README.md` before rendering.

## Voice casting

Default voice profiles are in `config/voices.json`:

| Language | Mentor | Learner |
|---|---|---|
| Azerbaijani | `az-AZ-BabekNeural` | `az-AZ-BanuNeural` |
| English | `en-US-GuyNeural` | `en-US-AriaNeural` |
| German | `de-DE-ConradNeural` | `de-DE-KatjaNeural` |
| Russian | `ru-RU-DmitryNeural` | `ru-RU-SvetlanaNeural` |

The male and female voices have different voice identities, speaking rates and pitches. Adjust the profiles to suit each recurring character. Voice availability and third-party service terms can change; review the selected service's terms before commercial publishing. Do not clone or imitate a real person's voice without permission.

## Local setup

Requirements: Python 3.11+, FFmpeg and FFprobe, and network access for neural TTS.

```bash
python -m venv .venv
# Windows:
.venv\Scripts\activate
# macOS / Linux:
source .venv/bin/activate

python -m pip install -r it-explainer-studio/requirements.txt
python it-explainer-studio/scripts/validate_episode.py \\
  --episode-dir it-explainer-studio/episodes/api-explained \\
  --config-only
```

After adding the eight scene assets, render:

```bash
python it-explainer-studio/scripts/render_episode.py \\
  --episode-dir it-explainer-studio/episodes/api-explained \\
  --voice-config it-explainer-studio/config/voices.json \\
  --output-dir output
```

Files are written to `output/api-explained-az/`.

## GitHub Actions

1. Add the scene visuals at the paths listed in the episode's asset README.
2. Commit the episode JSON, prompts and assets to the repository.
3. Open **Actions → Render IT Explainer Video**.
4. Run it with `api-explained` (or the name of another episode folder).
5. Download the `it-explainer-<episode>` artifact from the completed workflow.

A push to the project folder also triggers validation and rendering automatically. The workflow uses read-only repository permissions; it does not publish to YouTube or request write access to the repository.

## Create another topic

Duplicate `episodes/api-explained/` and rename the copy, for example `episodes/python-loops/`. Replace:

- `episode.json`: title, language, speaker dialogue, scene order, durations, overlays and visual asset paths.
- `prompts.md`: character reference, global style lock and one prompt per scene.
- `assets/scenes/`: one clean visual for every scene.

Keep the speaker IDs `mentor` and `learner` to reuse the default voice profiles, or add speaker mappings in `config/voices.json`. Use the same recurring character references in every episode so the channel develops a recognizable visual identity. Ask the assistant to prepare a new episode manifest and prompt pack for any IT topic, then add the generated visuals and render.

## Production rules

- Write a real hook in the first 1–2 seconds; avoid slow logo intros.
- Make the two speakers sound and behave differently. Do not merge all lines into one narrator.
- Use a conversational explanation, then show the actual diagram/code/UI that proves the point.
- Keep generated visual text-free. Add code labels, technical terms and subtitles in post so spelling stays correct.
- Use short, motivated cuts; retain enough time for viewers to read the diagram and captions.
- Preserve character identity, costume, screen direction, lighting and location continuity.
- Keep music below speech. Use licensed tracks and effects only.
- Check every final export with picture and sound enabled before publishing.
- Verify technical claims and code examples before release; AI-assisted scripts and images can contain errors.

## Output files

- `*.mp4` — final vertical video with styled captions.
- `captions.srt` — editable timed captions.
- `captions.ass` — styled subtitle source used in the final export.
- `voice-*.wav` — one independent voice stem per speaker.
- `dialogue-mix.wav` — all dialogue combined.
- `sfx-stem.wav` and `music-stem.wav` — independent optional audio stems.
- `final-mix.wav` — final audio master before MP4 encoding.
- `render-report.json` — technical output details and episode metadata.

## Rights and privacy
Use images, characters, recordings, music, sound effects and fonts that you own or are licensed to use. Keep API credentials in GitHub Actions secrets, never in JSON files or commits. This pipeline does not auto-upload or publish any video.


## Real 3D animated film generation (Creative Claw)

For multi-shot animated films with reusable characters, native AI video clips, character voices and lip-sync workflows, see the Creative Claw integration:

- [Integration setup and connection](../integrations/creative-claw/README.md)
- [3D animation production profile for Leyla and Murad](../integrations/creative-claw/FILM-PRODUCTION-PROFILE.md)
- [Creative Claw MCP config](../integrations/creative-claw/openai/mcp.json)

Important: the included files are official open-source workflow instructions and the MCP endpoint config. The image/video/speech models run on Creative Claw's hosted service and require a connected Creative Claw account. A GitHub Actions workflow cannot inherit the ChatGPT OAuth session automatically. This integration does not turn the local still-image renderer into a 3D video model; use the Creative Claw Film and Character workflows to generate actual moving character footage, then use this repository for production guidance and project organization.

## Speech-to-text (OpenAI)

For transcribing recorded voice notes, lessons, interviews, and other source media before scriptwriting, see [OpenAI Speech-to-Text integration](../integrations/openai-speech/README.md). New work uses the current `gpt-transcribe` model rather than deprecated `whisper-1`. This API integration requires an OpenAI API key and does not alter ChatGPT's internal voice pipeline.
