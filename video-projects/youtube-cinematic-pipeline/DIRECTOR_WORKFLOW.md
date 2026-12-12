# Director-led YouTube production workflow

This workflow adapts the useful production process documented by Stickman Video Director to this library's existing Roblox 3D, Blender, AI-video and FFmpeg projects. It does **not** copy the upstream stickman visual grammar or import its rendering code/assets.

## 1. Director brief

Before creating assets, write one compact production brief:

- **Platform and format:** Shorts or long-form; 9:16 or 16:9; native output resolution and intended frame rate.
- **Audience and promise:** who should watch and what the video genuinely delivers.
- **Story:** one-sentence premise, opening hook, escalation, emotional high point and ending/payoff.
- **Language:** spoken language, locale, accent/formality, voice roles, caption language and any on-screen UI/message text.
- **Visual identity:** choose one visual grammar (cinematic Roblox 3D, stickman line art, hand-drawn, voxel, Ghibli-inspired background painting, etc.). Keep the selected style coherent rather than mixing unrelated styles.
- **Sound:** dialogue/narration, score, ambience, Foley and designed effects.
- **Budget and tools:** available video/image model access, local renderer, generation-credit limit and whether new paid calls are authorized.

Do not ask for optional details that can safely be inferred from the provided story. Ask only for a missing decision that changes the production result.

## 2. Director proposal — before production

Prepare the following as one reviewable package:

1. Logline and story summary.
2. Final spoken script, including speaker labels and approximate timing.
3. Storyboard with one row per intended edited shot, not necessarily per generation job.
4. Character and location visual bible.
5. Camera/lighting plan.
6. Independent audio plan and sound-cue map.
7. Localization notes for each requested language.
8. Delivery profile and expected output names.

### Storyboard row template

| Field | Required content |
|---|---|
| Shot ID / timeline | Start, end, duration |
| Story beat | Why this shot exists; what changes |
| Character / props | Identity lock and exact prop state |
| Action | Beginning pose → action → ending pose |
| Camera | Shot size, angle, lens impression, movement and focus target |
| Environment | Location, background, time of day |
| Lighting / grade | Key/fill/rim direction, palette, contrast and atmosphere |
| Dialogue | Exact line, speaker and approximate delivery timing |
| Sound | Foley, hard SFX, ambience, music cue and intended silence |
| Transition | Motivated cut, match-on-action, dissolve or sound bridge |
| Continuity | Incoming/outgoing screen direction, eyeline, pose and object state |

**Approval gate:** do not commit to a full expensive generation/render until the user has accepted the current script, storyboard, style, language and audio plan. A changed story, visual identity, aspect ratio or voice brief reopens the proposal gate.

## 3. Select the production engine

### Model Engine — video generation

Use when the selected model can deliver the required character acting, motion, environment and camera movement.

1. Prepare character sheets, location references, prop references and a locked style prompt.
2. Create self-contained prompts; repeat critical character/style invariants rather than assuming the model remembers earlier prompts.
3. State opening pose, one main action, camera intention and ending pose.
4. Generate a representative test at the least expensive useful setting only when a test is needed.
5. Review the actual generated output. A prompt that requests continuity does not prove continuity.
6. After preview acceptance, generate the remaining shots under the agreed budget.

Record the model/provider, mode, resolution, frame rate, duration, prompt version, reference IDs, generation ID, credits/cost and retrieval date. Keep generation clips distinct from the final edited shots.

### Code Engine — local animation/render

Use Blender, Python, approved artwork and FFmpeg when exact timing, repeatable character rigs, captions or local control are more important than model-generated natural motion.

1. Prepare reusable characters, locations and props.
2. Animate full poses/actions, facial/eye direction and prop interaction.
3. Use motivated camera moves and consistent lighting.
4. Render a low-cost preview before native full-quality output.
5. Keep scene assets, audio stems and project files editable.
6. Render the final export from approved settings and run the YouTube quality gate.

A code renderer is only as capable as its actual models/rigs, art, animation and runtime. Do not claim full 3D character acting from a static slideshow or call upscaled sources native 1080p/4K.

### Hybrid Engine

Combine model-generated clips with local Blender or 2D inserts, graphics, subtitles, sound design and final assembly. Keep a manifest recording each asset's origin, rights, generation ID and final timeline range.

## 4. Preview and approval

For a YouTube Short, preview the opening 10–20 seconds or one representative scene; for a long-form video, preview the opening 20–30 seconds and at least one representative later scene.

The preview must contain the intended visual style, character identity, camera movement, real dialogue/voice, music/ambience and representative effects. A silent still frame is not an audio/acting preview.

Review at normal speed and mobile size:
- Is the first visual beat immediately understandable and compelling?
- Do characters move with clear intent and readable emotion?
- Does camera movement support the action instead of drifting for decoration?
- Is the dialogue natural and synchronized?
- Do music and sound effects support the scene without masking speech?
- Are text and phone/UI messages readable without relying on generated garbled text?

Fix the preview before rendering the whole film. Reuse approval only for unchanged assets/settings and the exact approved scope.

## 5. Editorial assembly and shot continuity

A generation clip is a source asset; an edited shot is the continuous view retained in the final cut. One generation clip may contain several usable shots, and an edited shot may use only a selected source range.

For every join, check:
- action phase: anticipation, contact, release, reaction and recovery;
- actor and prop state: pose, grip, location and condition;
- screen direction and eyeline;
- camera size, angle and momentum;
- lighting, contrast, grade and environment;
- audio timing, ambience continuity and music phrase.

Use motivated cuts, match-on-action, close-up inserts, brief dissolves and J/L sound edits. Do not add an effect to every cut. Avoid a dissolve that creates ghosted faces, extra hands or doubled objects. Repair the defective shot or the smallest set of neighboring handles, not the entire approved film.

Keep a timeline ledger mapping each source clip to the retained in/out range, final start/end, transition and continuity note. Confirm actual encoded runtime and frame-accurate timing.

## 6. Independent audio post-production

Do not bind all sound to the video-generation clip boundaries. Maintain separate final-timeline stems for:

1. Dialogue / ADR / narration.
2. Foley and hard effects.
3. Designed effects.
4. Location ambience / room tone.
5. Music / score.

Dialogue clarity comes first. Place Foley on visible actions, automate ambience with location and camera perspective, and use music ducking around spoken lines. Preserve continuous score/ambience across picture cuts when intended. Keep deliberate silence purposeful and documented.

For multiple languages, create separate language masters. Preserve the picture edit where possible, but localize spoken dialogue, on-screen phone/UI messages, subtitles and title metadata. Check each language's actual timing and lip sync; translated text can take longer than the source line.

Keep the original audio stems and the final mixed master. Verify sync, clipping, intelligibility, loudness and true peak on the encoded file, not only in the editor project.

## 7. Final actual-output review

Technical checks and creative acceptance are separate. After encoding, inspect the exact final MP4 from beginning to end at 1× with sound.

### Story and picture
- Opening hook, story clarity, pacing and payoff.
- Character identity, body/face integrity, action, contact and prop continuity.
- Camera movement, framing, lighting, grade and transitions.
- Flicker, morphing, duplicate limbs, unstable outlines, compression artefacts and black frames.
- Vertical safe areas and mobile readability.

### Audio and captions
- Every spoken line is present, natural and synchronized.
- No accidental repeated/omitted dialogue or mixed language tracks.
- Foley occurs with the visible action.
- Music and ambience are continuous where intended and never overpower speech.
- Captions match the actual spoken content and are correctly timed.

### Technical
- Use [profiles.json](profiles.json) for Shorts, standard 16:9 and 4K settings.
- Run [quality_gate.py](quality_gate.py) against the exported file.
- Confirm actual runtime, dimensions, frame rate, codecs, sample rate, audio channels, colour tags, MP4 fast-start and loudness.
- Keep all warnings visible; a PASS from a technical script does not prove story, acting, rights or sound quality.

Record reviewer, exact file, review date, scope, issues and fixes. If playback/listening was not possible, mark it pending instead of claiming a pass.

## 8. YouTube publishing kit

Only after the final video is accepted, prepare:

- A thumbnail that truthfully matches the story and remains legible on mobile.
- Five distinct title options in the publishing language.
- A ready-to-paste description and relevant tags/hashtags.
- One pinned comment that invites genuine discussion.
- A pre-publish checklist for visual accuracy, subtitle language, runtime, thumbnail/title fidelity and media rights.

Do not invent timestamps/chapters or claims. Do not promise views, virality, retention, monetization or algorithmic ranking. This kit does not publish or upload the video.

## 9. Production checkpoint

Keep a small project checkpoint with:

- current stage and last approved version;
- script/storyboard/style/ratio/language versions;
- character and location reference IDs;
- generation jobs and selected source ranges;
- asset/license manifest;
- audio stem and mix versions;
- preview/final MP4 path and fingerprint;
- review findings, targeted repairs and remaining blockers;
- publishing-kit status.

This makes work resumable without regenerating already approved assets.
