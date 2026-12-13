# OpenAI Speech-to-Text Integration

This integration adds recorded-audio transcription to the IT Explainer Studio workflow.

## Model choice

New projects use `gpt-transcribe`, the current recommended OpenAI model for transcribing completed audio recordings. The legacy `whisper-1` model is deprecated and is scheduled to shut down on **February 26, 2027**. Do not start new production integrations on `whisper-1`.

This is an API integration for the repository's own scripts. It does **not** modify ChatGPT's internal runtime or automatically route voice messages in this chat through Whisper.

## What it does

- Transcribes a supplied audio/video file into its spoken language.
- Supports multilingual recordings; language detection is automatic by default.
- Accepts an optional language hint and terminology/context prompt.
- Saves a UTF-8 `.txt` transcript for scriptwriting, editing, captions preparation, or review.

Supported input formats and file-size constraints follow the OpenAI transcription API documentation. Current guide: https://developers.openai.com/api/docs/guides/speech-to-text

## Setup (Windows PowerShell)

From the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r integrations/openai-speech/requirements.txt
$env:OPENAI_API_KEY = "YOUR_OPENAI_API_KEY"
```

Keep the key private. Never commit it to GitHub, episode JSON, or source code. For local convenience, copy `.env.example` to `.env` and keep `.env` out of version control.

## Run

```powershell
py integrations/openai-speech/transcribe.py --input "recording.mp3"
```

With a language hint and IT vocabulary context:

```powershell
py integrations/openai-speech/transcribe.py --input "lesson.mp4" --language az --prompt "Programming lesson. Terms: API, Python, server, database, endpoint, JSON."
```

Choose an output path:

```powershell
py integrations/openai-speech/transcribe.py --input "interview.wav" --output "output/interview-transcript.txt"
```

If no language is provided, the model detects it. Review the transcript against the original audio before using it in a published video. Names, code identifiers, accents, and technical terms can be misheard.

## Cost and credentials

The script calls the OpenAI API, so it requires an API key and API billing/credits on the OpenAI Platform. ChatGPT plan access does not automatically provide an API key or cover API usage. Check current API pricing before processing long recordings.

## Related production workflow

Use the transcript to prepare accurate dialogue and subtitles for the two-presenter IT explainers. The Creative Claw integration remains responsible for generated characters, video shots, and lip-sync; this transcription utility does not generate video or voices.

- [Creative Claw integration](../creative-claw/README.md)
- [3D film production profile](../creative-claw/FILM-PRODUCTION-PROFILE.md)
- [IT Explainer Studio](../../it-explainer-studio/README.md)
