# Summer Cycle techniques — integration plan

## Goal

Evaluate reusable visual-production techniques from the pinned Summer Cycle source and adapt useful ideas to this library's AI video, cinematic editing, sound-design, localization and shot-continuity workflows.

This is not a port of the browser game. The upstream project is an interactive Three.js bicycle experience; this repository's established media workflows primarily create and edit short-form video. Keep those targets separate.

## Proposed additions to existing skills

### Visual generation and rendering
- Add an optional illustrated/toon visual profile: limited color bands, intentional dark outlines, painterly surfaces, controlled rim light and soft atmosphere.
- State that this profile is a creative preset, not a universal default.
- Require temporal consistency checks on moving textures, outlines, hair, foliage and fine details.

### Cinematography and continuity
- Add damped follow-camera guidance, subject-relative framing and motivated camera movement.
- Define a reusable shot sequence: establishing shot, medium tracking shot, detail insert, reaction close-up and transition shot.
- Maintain screen direction, eyelines, character scale, lens impression and motion continuity between generated clips.

### Color and atmosphere
- Use named lighting states (afternoon, golden hour, sunset, dusk) with explicit transition motivation.
- Preserve exposure and character color continuity across edits.
- Check for flicker, pumping, outline crawl and painterly-filter shimmer.

### Sound
- Plan ambience, wind, environmental details, Foley, score and dialogue as independent stems.
- Automate ambience and music around dialogue; do not let effects mask speech.
- Keep source stems editable and verify loudness/true-peak targets for the destination platform.

### Localization
- Preserve the same image edit for each language version.
- Keep dialogue, subtitles, UI/message text and voice direction locale-specific.
- Review German timing, pronunciation and mouth movement independently; do not simply reuse English timings where spoken duration differs.

## Acceptance checklist for a future implementation

- [ ] No upstream code copied before source-level review is complete.
- [ ] Every imported asset/code fragment has provenance and compatible license evidence.
- [ ] Existing project scripts and exports remain backward-compatible.
- [ ] Visual preset can be disabled without changing source footage.
- [ ] Camera/shot continuity checks produce actionable warnings.
- [ ] Audio stems remain separate and replaceable.
- [ ] English and German exports are independently validated.
- [ ] Automated checks run without requiring secrets or network downloads.
- [ ] A human reviews the final video with picture and sound enabled.

## Non-goals

- Do not turn this library into a bicycle game.
- Do not assume Three.js shaders can be applied directly to already-rendered MP4 footage.
- Do not copy the upstream deployment workflow into this repository.
- Do not claim procedural toon rendering will improve every AI-generated video.
