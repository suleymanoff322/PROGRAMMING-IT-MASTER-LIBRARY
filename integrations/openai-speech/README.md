# OpenAI Speech-to-Text Integration

This integration adds recorded-audio transcription to the IT Explainer Studio workflow.

## Model choice

New projects use `gpt-transcribe`, OpenAI's recommended model for transcribing completed recordings. The older `whisper-1` model is deprecated and scheduled to shut down on **February 26, 2027**. This is the current successor for this repository; it is not a change to ChatGPT's internal voice pipeline.

Official guide: https://developers.openai.com/api/docs/guides/speech-to-text

## What it does

- Transcribes a supplied audio/video file into text.
- Detects the spoken language automatically when no hint is supplied.
- Accepts one or more language hints for multilingual or code-switched recordings.
- Accepts keywords such as product names, programming languages, APIs, and technical terms.
- Saves a UTF-8 `.txt` transcript and can optionally save JSON metadata with detected languages.

Supported input formats: `flac`, `mp3`, `mp4`, `mpeg`, `mpga`, `m4a`, `ogg`, `wav`, and `webm`. File uploads are limited to 25 MB. For longer recordings, compress the audio or split it at natural pauses; do not cut sentences in half.

## Setup (Windows PowerShell)

Run these commands from the repository root:

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
py -m pip install -r integrations/openai-speech/requirements.txt
Copy-Item integrations/openai-speech/.env.example .env
notepad .env
```

Add your OpenAI Platform API key to the `.env` file:

```dotenv
OPENAI_API_KEY=your_api_key_here
```

The repository root `.env` file is ignored by Git. Never paste a real API key into source code, an episode manifest, or a GitHub commit.

## Run

Automatic language detection:

```powershell
py integrations/openai-speech/transcribe.py --input "recording.mp3"
```

Azerbaijani audio with IT vocabulary:

```powershell
py integrations/openai-speech/transcribe.py --input "lesson.mp4" --language az --prompt "Programming lesson." --keywords "API,Python,server,database,endpoint,JSON"
```

Azerbaijani and English code-switching:

```powershell
py integrations/openai-speech/transcribe.py --input "mixed-language.mp3" --languages az,en --keywords "OpenAI,Whisper,Python,GitHub,API"
```

Choose transcript and metadata paths:

```powershell
py integrations/openai-speech/transcribe.py --input "interview.wav" --output "output/interview.txt" --metadata-output "output/interview.json"
```

Review the transcript against the original recording before using it in a published video. Names, code identifiers, accents, and technical terms can still be misheard. The current `gpt-transcribe` workflow returns transcript text and detected-language metadata; this script does not fabricate word-level timing or claim to produce synchronized SRT captions.

## Cost and credentials

The script calls the OpenAI API, so it requires an API key and API billing/credits on the OpenAI Platform. ChatGPT subscription access does not automatically include API usage. Check current API pricing before processing long recordings.

## Automated tests

```powershell
py -m pip install -r integrations/openai-speech/requirements.txt
py -m unittest discover -s integrations/openai-speech/tests -v
```

The tests mock the API call and do not require an API key or paid transcription request.

## Related production workflow

Use the transcript to prepare accurate dialogue and review spoken wording for the two-presenter IT explainers. Creative Claw remains the separate provider for generated characters, video shots, voices, and lip-sync; this transcription utility does not generate video or voices.

- [Creative Claw integration](../creative-claw/README.md)
- [3D film production profile](../creative-claw/FILM-PRODUCTION-PROFILE.md)
- [IT Explainer Studio](../../it-explainer-studio/README.md)
