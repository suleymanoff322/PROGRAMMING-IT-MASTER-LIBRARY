# Scene assets

Place one approved image or video for every `visual_asset` path in `episode.json`.

Required files: `01-hook.png`, `02-two-hosts.png`, `03-waiter-metaphor.png`, `04-api-flow.png`, `05-http-request.png`, `06-code-example.png`, `07-security.png`, `08-recap.png`.

Recommended: generate a clean 9:16 image or clip for each shot, 1080×1920 or larger. Use the same mentor/learner character reference images for every scene. Avoid baked-in words, subtitles, logos and watermarks; captions and labels are added during the final render. Use the exact scene prompt in `prompts.md` as the starting point, then append the shared character/style reference block.

Accepted extensions: PNG, JPG, JPEG, WEBP, MP4, MOV and M4V. For video assets, the renderer loops or trims the clip to the scene duration. The pipeline does not fabricate missing AI footage: it stops with a clear missing-asset error instead of silently producing a fake final video.
