# Creative Claw integration for IT Explainer Studio

This folder vendors a small, relevant subset of the official Creative Claw open-source marketplace package so this repository can use its Creative Claw workflow instructions.

## What was added

- `openai/mcp.json` — official OpenAI/ChatGPT MCP endpoint configuration.
- `skills/creativeclaw/` — workflow router and Creative Claw usage guidance.
- `skills/creativeclaw-build-film/` — multi-shot film workflow.
- `skills/creativeclaw-create-character/` — create and save reusable characters and voices.
- `skills/creativeclaw-generate-video/` — generate moving clips from prompts and approved references.
- `skills/creativeclaw-generate-voiceover/` — dialogue and voice generation.
- `skills/creativeclaw-captions/` — timed captions.
- `skills/creativeclaw-plan-video/` — script, shot list and storyboard planning.
- `LICENSE` — upstream Apache License 2.0.

Upstream: https://github.com/CreativeClawCo/creative-claw-marketplace

The copied skill files are retained from upstream. The IT animation production profile specific to this repository is in `FILM-PRODUCTION-PROFILE.md`.

## Important architecture boundary

This is an integration package, **not a copy of Creative Claw's private video-generation backend**.

The upstream repository supplies plugin manifests, MCP connection configuration, skills/workflows and a lightweight directory wrapper. Actual image/video/speech generation runs on Creative Claw's hosted MCP service and the model providers it routes to. The full generation server is not included here.

The OpenAI MCP endpoint configured here is:

`https://app.creativeclaw.co/mcp/chatgpt`

A Creative Claw account and OAuth connection are required. GitHub stores the prompts, production profile and integration config; GitHub Actions cannot magically inherit a ChatGPT/Creative Claw sign-in session. Do not put OAuth tokens, cookies or passwords in this repository. A non-interactive GitHub Actions integration would require a vendor-supported service credential or an approved OAuth token-refresh method, neither of which is included in the public marketplace package.

## Connect and use

1. Open the official [Creative Claw plugin page](https://chatgpt.com/plugins/creativeclaw).
2. Add/connect Creative Claw and sign in to your Creative Claw account.
3. Review the plugin's permissions and credit estimate before generation.
4. Use the relevant skills in this folder. For a film over 30 seconds or with multiple locations, start with `creativeclaw-build-film`; save the character identities first with `creativeclaw-create-character`.
5. Use the repo's `FILM-PRODUCTION-PROFILE.md` as the production brief.

For local MCP clients that support Streamable HTTP and OAuth, use the endpoint from `openai/mcp.json` or the upstream client-specific configuration. Follow the client's OAuth flow; do not copy secrets into Git.

## Credits and cost

Creative Claw uses usage-based credits. Model, resolution, duration, number of shots, reference images, voice and finishing operations affect cost. Ask the service for a generation estimate and review the shot plan before approving generation. Do not assume that the GitHub project makes video generation free.

## Quality gate

Do not accept a still-image slideshow as a completed animated film. Every story shot must be generated as a moving video clip with visible character motion. Before delivery, inspect every clip and the assembled MP4 for character continuity, lip-sync, dialogue clarity, captions, audio/video tracks, resolution and duration.
