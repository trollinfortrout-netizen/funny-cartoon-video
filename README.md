# Funny Cartoon Video — Starter Project

A starter kit for a short, colorful, funny 3D-cartoon video. The working concept is **The Monkey Who Stole the Show**.

## What's included

- `storyboard.md` — a six-scene comedy outline and narration/dialogue.
- `prompts.md` — consistent character and scene prompts for an AI image/video generator.
- `render_video.py` — combines rendered scene clips into one MP4, with optional narration and music.
- `requirements.txt` — Python dependencies.

## Create the video

1. Generate six short video clips using the scene prompts in `prompts.md`.
2. Save them in a folder named `clips` as `scene1.mp4` through `scene6.mp4`.
3. Optionally add `audio/narration.mp3` and `audio/music.mp3`.
4. Install dependencies: `python -m pip install -r requirements.txt`.
5. Run: `python render_video.py`.

The script writes `output/funny-cartoon-short.mp4`.

**Important:** GitHub stores the project files and code. The scene clips must be generated with a separate AI video or animation service before the script can assemble a finished video.
