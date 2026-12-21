"""Assemble pre-generated cartoon scene clips into a vertical MP4.

Expected files:
  clips/scene1.mp4 ... clips/scene6.mp4
Optional:
  audio/narration.mp3
  audio/music.mp3

Run: python render_video.py
"""
from pathlib import Path
from moviepy import VideoFileClip, AudioFileClip, concatenate_videoclips, CompositeAudioClip

ROOT = Path(__file__).parent
CLIPS_DIR = ROOT / "clips"
AUDIO_DIR = ROOT / "audio"
OUTPUT_DIR = ROOT / "output"
OUTPUT_FILE = OUTPUT_DIR / "funny-cartoon-short.mp4"


def main():
    scene_paths = [CLIPS_DIR / f"scene{i}.mp4" for i in range(1, 7)]
    missing = [str(path) for path in scene_paths if not path.exists()]
    if missing:
        print("Add your six generated scene clips first:")
        for path in missing:
            print(f"  - {path}")
        return

    OUTPUT_DIR.mkdir(exist_ok=True)
    clips = [VideoFileClip(str(path)) for path in scene_paths]
    final_video = concatenate_videoclips(clips, method="compose")

    # Normalize the canvas to a vertical 1080x1920 frame while preserving aspect ratio.
    final_video = final_video.resized(height=1920)
    if final_video.w > 1080:
        final_video = final_video.cropped(x_center=final_video.w / 2, width=1080)
    elif final_video.w < 1080:
        final_video = final_video.resized(width=1080)

    audio_layers = []
    narration_path = AUDIO_DIR / "narration.mp3"
    music_path = AUDIO_DIR / "music.mp3"

    if narration_path.exists():
        narration = AudioFileClip(str(narration_path))
        audio_layers.append(narration.with_start(0))

    if music_path.exists():
        music = AudioFileClip(str(music_path))
        music = music.with_volume_scaled(0.18)
        if music.duration > final_video.duration:
            music = music.subclipped(0, final_video.duration)
        audio_layers.append(music.with_start(0))

    if audio_layers:
        final_video = final_video.with_audio(
            CompositeAudioClip(audio_layers).with_duration(final_video.duration)
        )

    final_video.write_videofile(
        str(OUTPUT_FILE),
        codec="libx264",
        audio_codec="aac",
        fps=30,
        preset="medium",
    )

    print(f"Finished: {OUTPUT_FILE}")


if __name__ == "__main__":
    main()
