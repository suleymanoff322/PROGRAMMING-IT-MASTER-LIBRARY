---
name: ai-video-generation-production
description: Plan, generate, direct, and quality-check AI-assisted video clips using consistent characters, scenes, motion, camera language, and production references.
---

# AI Video Generation and Production

## Purpose
Guide end-to-end AI-assisted video creation, from concept and references to coherent, editable clips. This skill is tool-agnostic and can be adapted to platforms such as OpenArt, Kling, Runway, and comparable systems; verify current platform capabilities and settings before relying on them.

## Pre-production
1. Define audience, platform, language, runtime, aspect ratio, resolution, frame rate, visual style, and delivery format.
2. Write a concise premise, hook, story arc, and ending appropriate to the runtime.
3. Break the script into a numbered shot list. Assign each shot a purpose, duration, location, characters, action, camera movement, and transition.
4. Create a visual bible: character appearance, clothing, props, color palette, lighting, environment, camera style, and details that must not change.
5. Create approved reference images for recurring characters, costumes, locations, and hero props. Label reference versions and keep them organized.
6. Define a continuity sheet for character identity, screen direction, object position, lighting, time of day, and scene geography.

## Prompt and generation workflow
- Write prompts in layers: subject and identity, action, environment, framing/lens language, camera movement, lighting, atmosphere, motion constraints, and visual style.
- State identity invariants explicitly. Avoid changing multiple major variables between adjacent shots.
- Give each clip one principal action and one clear camera intention.
- Specify opening pose, action progression, and ending pose so clips can be joined.
- Use reference images or platform-specific character controls when available; do not assume reference adherence is perfect.
- Generate short, reviewable shots before creating long sequences. Produce alternate takes only for shots with clear acceptance criteria.
- Record model, mode, settings, prompt version, reference IDs, aspect ratio, resolution, and generation date.

## Continuity and editing handoff
Check face, hair, clothing, height, body proportions, props, background geometry, lighting direction, color, screen direction, and motion across cuts. Match the last frame of one clip to the first frame of the next where possible. Note any continuity defect that post-production cannot reasonably repair.

## Quality gate
Reject or regenerate clips with identity drift, malformed hands/faces, unintended text, temporal flicker, warped objects, inconsistent physics, camera jumps, or motion that contradicts the scene. Review the full clip at normal speed and inspect problem frames individually.

## Deliverables
Story outline, visual bible, shot list, reference pack, prompt log, selected takes, continuity notes, and an edit-ready media folder.

## Safety and rights
Use authorized reference images and voices. Do not imitate a real person's voice or likeness without permission. Use properly licensed music, footage, fonts, and images. Treat generated output as requiring human review; never claim that AI generation guarantees factual accuracy or continuity.
