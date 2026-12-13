import subprocess
import os

from config import (
    AUDIO_ENABLED,
    AUDIO_PLAYER,
    AUDIO_DRIVER,
    MUSIC_FILE,
    MUSIC_VOLUME,
    MUSIC_ENABLED,
    REVERSE_SOUND_FILE,
    REVERSE_VOLUME,
    REVERSE_SOUND_ENABLED
)

music_process = None
reverse_process = None


# GENERAL AUDIO PLAYER

def is_playing(process):
    return process is not None and process.poll() is None


def play_audio(file, volume, loop=False):

    if not AUDIO_ENABLED:
        return None

    if not file.exists():
        print(f"File not found: {file}")
        return None

    env = os.environ.copy()
    env["SDL_AUDIODRIVER"] = AUDIO_DRIVER

    command = [
        AUDIO_PLAYER,
        "-nodisp",
        "-autoexit",
        "-loglevel", "error",
        "-volume", str(volume)
    ]

    if loop:
        command.extend(["-loop", "0"])

    command.append(str(file))

    try:
        return subprocess.Popen(command, env=env)

    except OSError as error:
        print(f"Audio error: {error}")
        return None


# MUSIC - L1 + R1

def play_music():

    global music_process

    if not MUSIC_ENABLED:
        return

    if is_playing(music_process):
        return

    music_process = play_audio(
        MUSIC_FILE,
        MUSIC_VOLUME
    )

    if music_process is not None:
        print("Music started")


def stop_music():

    global music_process

    if is_playing(music_process):
        music_process.terminate()

    music_process = None

    print("Music stopped")


def toggle_music():

    if is_playing(music_process):
        stop_music()
    else:
        play_music()


# REVERSE BEEPING - L2

def play_reverse():

    global reverse_process

    if not REVERSE_SOUND_ENABLED:
        return

    if is_playing(reverse_process):
        return

    reverse_process = play_audio(
        REVERSE_SOUND_FILE,
        REVERSE_VOLUME,
        loop=True
    )

    if reverse_process is not None:
        print("Reverse beeping started")


def stop_reverse():

    global reverse_process

    if reverse_process is not None:

        if is_playing(reverse_process):
            reverse_process.terminate()

        reverse_process = None

        print("Reverse beeping stopped")



# STOP ALL AUDIO

def stop_all_audio():

    stop_music()
    stop_reverse()
