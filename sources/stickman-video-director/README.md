# Stickman Video Director — source intake record

- Repository: https://github.com/kaomei/stickman-video-director
- Owner: kaomei
- Default branch: main
- Pinned source commit: 638c095e301c4836c9d498816b77746dee65510e
- Retrieval date: 2026-12-11 (UTC)
- License evidence: repository LICENSE declares MIT License (Copyright (c) 2026 Stickman Video Director contributors).
- Intake decision: reference-only; no upstream code, Skill text, examples, audio, images or video assets copied.
- Review status: QUARANTINED pending file-level static review and an explicit adaptation decision.
- Preliminary risk: MEDIUM. The upstream repository contains executable renderers, scripts, local assets and a large audio library with individual attribution/license records. No upstream code was executed during intake.

## What the source provides

The README and its installed Skill describe two different creation modes:

- Model Engine: story and storyboard planning, standalone video prompts, optional representative tests, authorized generation and finishing.
- Code Engine: locally rendered animation with reusable assets, timeline control, voiceover, captions, SFX, music and final MP4.

It also documents around 20 drawing/animation styles, a large set of style-specific guides and acceptance checks, and an optional thumbnail/publishing workflow. Style identity and acceptance rules differ; the style catalog is not a generic effect preset.

## Best-fit ideas for this library

1. Director proposal first: script, story arc, visual style, storyboard and audio plan.
2. Approval and preview gates before full production.
3. Distinguish generated source clips from actual edited shots and keep a timeline ledger.
4. Use fixed character/reference packs while varying only scene action, camera and environment.
5. Maintain a separate final audio timeline for dialogue, music, Foley, ambience and effects.
6. Perform actual-output review on the encoded MP4; a successful render or technical probe is not creative acceptance.
7. Repair only defective shots or joins and preserve already approved work.
8. After final acceptance, prepare the thumbnail, multiple accurate titles, description, tags, pinned comment and pre-publish checklist.

These ideas are adapted into this library's own production documents; they are not a claim that the upstream Skill or its renderers have been installed.

## Licensing and asset boundary

The upstream root LICENSE declares MIT for repository software. Its own documentation separately calls out third-party music, sound effects and other asset notices. The MIT license does not automatically clear every bundled or referenced audio, image, video, font, model or reference asset for reuse. This intake copies none of those assets. Verify each asset's exact attribution and permitted use before any future import.

## Upstream links

- Repository: https://github.com/kaomei/stickman-video-director
- Pinned commit: https://github.com/kaomei/stickman-video-director/commit/638c095e301c4836c9d498816b77746dee65510e
- Skill entrypoint: https://github.com/kaomei/stickman-video-director/blob/main/skills/directing-stickman-videos/SKILL.md
- README: https://github.com/kaomei/stickman-video-director/blob/main/README.en.md
- License: https://github.com/kaomei/stickman-video-director/blob/main/LICENSE
