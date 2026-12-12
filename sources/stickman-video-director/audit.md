# Initial static intake audit — Stickman Video Director

- Source: https://github.com/kaomei/stickman-video-director
- Pinned commit: 638c095e301c4836c9d498816b77746dee65510e
- Review date: 2026-12-11
- Reviewer: repository intake
- Scope: root README, English README, Skill entrypoint, selected workflow/reference documents, LICENSE and repository tree listing.
- Execution: NOT EXECUTED. No scripts, dependency installation, audio/video playback, or local rendering from the upstream repository was performed.

## Findings

- The project documents Model Engine and Code Engine routes for video production.
- The Skill requires style-specific workflow, character/reference continuity, timeline mapping, audio review and actual-output acceptance.
- The repo contains many scripts and substantial reference media, including a bundled audio library.
- The root LICENSE declares MIT for repository software, while the README notes that third-party music, SFX and other assets can have separate licensing and attribution requirements.
- No upstream executable code, Skill text, audio, image or video assets have been copied into this repository.

## Preliminary risk

MEDIUM — large executable and media surface area, including scripts, external provider pathways and a bundled sound library. This is a preliminary intake rating, not a completed security or rights audit.

## Outstanding work

- Review scripts for subprocesses, network calls, file-system writes, credential access and dynamic execution.
- Review every candidate asset's original source, license and attribution evidence before reuse.
- Keep the source quarantined until those reviews are complete.
- Reassess only for a specific, narrowly scoped future import.
