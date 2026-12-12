# Stickman Video Director — integration plan

## Objective

Adapt the upstream project's director-led production process to this library's existing AI video and YouTube pipeline, without replacing the current Roblox 3D / cinematic visual identity with stick figures.

The upstream project describes both model-generated shots and code-generated animation. Those are useful production paths for this library, but its style-specific drawing rules, asset pack and renderer are not drop-in components for the existing Blender/FFmpeg project.

## Proposed production state machine

1. **Brief** — topic, audience, platform, language, runtime, ratio, visual identity and delivery goal.
2. **Director proposal** — premise, hook, emotional arc, narration/dialogue draft, storyboard and audio plan.
3. **Approval gate** — freeze the current script/storyboard/audio brief. Any meaningful story/style/ratio revision reopens this gate.
4. **Visual bible** — canonical character sheets, wardrobe, props, location plates, palette, lighting, lens and camera movement rules.
5. **Representative preview** — render the opening 10–20 seconds (or one representative scene for a short) with the intended voice, music and SFX. Review at normal speed on a mobile-sized display.
6. **Full generation/render** — use the selected Model, Code or Hybrid Engine. Keep a generation-asset ID to final edited-shot mapping; do not assume one prompt equals one final shot.
7. **Editorial assembly** — select usable source ranges, match action entry/exit states, protect screen direction and shot geography, use motivated transitions and audio bridges.
8. **Sound post** — dialogue first, then Foley/hard effects, ambience and score. Maintain independent stems and automation on the final timeline.
9. **Localization** — reuse the approved picture edit; localize dialogue, on-screen messages, subtitles and metadata independently for each language.
10. **Actual-output review** — watch the encoded MP4 at 1× with sound. Review story, acting/motion, continuity, captions, audio, mobile readability and technical profile. Render success does not equal acceptance.
11. **Targeted repairs** — repair the affected shot, join, cue or caption and its handles; preserve previously accepted material.
12. **Publishing kit** — after final cut acceptance, prepare a thumbnail, five title options, description/tags, pinned comment and a pre-publish checklist. Do not upload/publish without an explicit request and authorization.

## Model / Code / Hybrid routing

### Model Engine
Use a video generation model for motion and performance when a tool is actually available and authorized. Deliver scene prompts and references first; generate a representative test; then generate approved shots. Preserve actual model settings, generation IDs, costs and retained source ranges. Do not promise hands-off browser generation if the connected tool cannot do it.

### Code Engine
Use the existing Blender/Python/FFmpeg toolchain for reproducible 2D/2.5D/3D animation, camera moves, captions and editing. Reuse approved assets and deterministic timelines. Do not claim it creates photorealistic or model-quality acting where it does not.

### Hybrid Engine
Combine selected model-generated source clips with locally authored Blender/2D assets, captions, audio stems and FFmpeg assembly. Keep a clear asset and timeline manifest.

## Character, shot and style continuity

- Freeze each recurring character's identity, proportions, hair, wardrobe, footwear and signature props.
- Give each shot one main action and one motivated camera intention.
- Record opening and closing pose, camera distance/angle, screen direction, eyeline and prop state.
- Reuse approved character and location references; do not regenerate or vary them without cause.
- Keep one chosen visual grammar per film. Toon/cel shading, painterly grading, Roblox 3D, stickman line art, voxel, pixel art and whiteboard are distinct visual identities, not effects to mix randomly.
- A shot's reference prompt is not proof that the generated shot actually matches it. Inspect the output.

## Sound and language continuity

Maintain separate final-timeline tracks for:
- dialogue / ADR / narration;
- Foley and hard effects;
- designed effects;
- ambience and room tone;
- music / score.

Picture trims must not automatically chop every audio track. Keep continuous music and ambience where the story requires it; place Foley at the visible action; duck score under speech. Localized versions must have their own spoken audio, message/UI text and subtitle timing. Never combine two spoken languages in a single language master unless explicitly requested.

## Quality gates

- Opening hook is immediate and honestly reflects the story.
- Every scene changes the story or adds an intentional emotional/visual beat.
- Action is readable; no idle loops or repeated camera drift used just to fill runtime.
- Character and prop identities survive all cuts.
- Joins preserve action phase, eyeline, camera momentum, screen direction and location.
- Dialogue is clear on phone speakers; no clipping or effects masking speech.
- Captions match spoken words and remain inside mobile safe areas.
- Technical QC passes for the selected YouTube profile.
- Human reviewer watches and listens to the exact encoded output from beginning to end.
- Rights for voices, music, SFX, fonts, reference art and generated assets are recorded.

## Non-goals

- Do not import the upstream stickman renderer or its large asset library as a prerequisite for this project's Roblox videos.
- Do not copy upstream audio, video, image or font assets as a bundle.
- Do not treat a style count, prompt count, passing technical validator or successful MP4 encode as proof of film quality.
- Do not claim guaranteed views, watch time, retention, monetization or algorithmic performance.
