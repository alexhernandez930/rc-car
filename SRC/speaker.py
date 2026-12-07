
import subprocess
import os
from pathlib import Path

music_process = None

MUSIC_FILE = Path(__file__).resolve().parent.parent / "assets/music/song.mp3"


def play_music():
    global music_process

    if music_process is not None and music_process.poll() is None:
        return

    if not MUSIC_FILE.exists():
        print("Music file not found")
        return

    env = os.environ.copy()
    env["SDL_AUDIODRIVER"] = "pulseaudio"

    music_process = subprocess.Popen(
        [
            "ffplay",
            "-nodisp",
            "-autoexit",
            "-loglevel", "error",
            str(MUSIC_FILE)
        ],
        env=env
    )

    print("Music started")


def stop_music():
    global music_process

    if music_process is not None:
        if music_process.poll() is None:
            music_process.terminate()

        music_process = None
        print("Music stopped")


def toggle_music():
    if music_process is not None and music_process.poll() is None:
        stop_music()
    else:
        play_music()
