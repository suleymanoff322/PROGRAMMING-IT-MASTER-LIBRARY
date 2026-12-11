# The Glowing Shoes — automated short-film edit

This project renders a 15-scene vertical short for YouTube Shorts / Instagram Reels.

## Output
- 1080x1920 (9:16), H.264 MP4, AAC audio, 30 fps.
- Smooth visual transitions (cross-dissolves) between consecutive scenes.
- Per-scene audio crossfades and loudness normalization.
- Azerbaijani captions burned into the picture and a separate SRT sidecar.

## Add your source clips
Upload the 15 MP4 source clips as a ZIP file to a GitHub Actions run:
1. Open **Actions → The Glowing Shoes — Render**.
2. Choose **Run workflow**.
3. In `source_zip_url`, enter a direct HTTPS download URL to a ZIP containing `scene01.mp4` … `scene15.mp4`.
4. Optionally provide a direct URL to a licensed background music file in `music_url`.
5. Start the workflow. The final MP4 and SRT are uploaded as a downloadable workflow artifact.

The ZIP must contain the 15 clips at its root, named exactly `scene01.mp4` through `scene15.mp4`. It can be hosted in a private file service only if the URL is publicly downloadable by GitHub Actions. Do not put access tokens or private credentials in the URL. For authenticated storage, add a GitHub Actions secret and adapt the download step.

## Local rendering
Install FFmpeg and Python 3.11+, then run:

```bash
python render.py --input-dir ./clips --output ./The-Glowing-Shoes-Reels.mp4
```

For local rendering, place the same 15 filenames in `clips/`.

## Editorial notes
Captions are authored in Azerbaijani and timed to a 3-second scene rhythm. The renderer uses actual clip durations when building the timeline. Original scene audio is retained and crossfaded; optional music is mixed underneath at a reduced level. A generated soundtrack is not included.
