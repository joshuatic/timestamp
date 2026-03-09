import argparse
import pygame
import os

from exporters.lrc import export_lrc
from exporters.srt import export_srt
from exporters.vtt import export_vtt


FORMATS = {
    "lrc": export_lrc,
    "srt": export_srt,
    "vtt": export_vtt
}


def ask_formats():

    print("\nWelcome To Timestamp!\n")

    print("You first need to specify an output format.")
    print("You can skip this prompt in the future using:")
    print("  --output srt")
    print("  --output srt,lrc\n")

    print("Available formats:\n")
    print("1. lrc  (Timestamped Lyric File)")
    print("2. srt  (SubRip Subtitle File)")
    print("3. vtt  (Web Video Text Tracks)\n")

    choice = input("Please select format(s): ").lower()
    choice = choice.replace(" ", "").split(",")

    mapping = {
        "1": "lrc",
        "2": "srt",
        "3": "vtt"
    }

    formats = []

    for item in choice:
        if item in mapping:
            formats.append(mapping[item])
        else:
            formats.append(item)

    return formats


def load_lyrics(path):

    with open(path, "r", encoding="utf8") as f:
        return [line.strip() for line in f if line.strip()]


def sync(audio_file, lyrics):

    pygame.mixer.init()
    pygame.mixer.music.load(audio_file)

    print(f"\nLoaded audio: {audio_file}")
    print(f"Detected {len(lyrics)} lyric lines\n")

    input("Press ENTER to start playback...")

    pygame.mixer.music.play()

    timestamps = []

    for line in lyrics:

        input(f"[ENTER] {line}")

        t = pygame.mixer.music.get_pos() / 1000

        timestamps.append({
            "time": t,
            "text": line
        })

    return timestamps


def main():

    parser = argparse.ArgumentParser(prog="timestamp")
    parser.add_argument("lyrics")
    parser.add_argument("audio")
    parser.add_argument("--output")

    args = parser.parse_args()

    if args.output:
        formats = args.output.replace(" ", "").split(",")
    else:
        formats = ask_formats()

    lyrics = load_lyrics(args.lyrics)

    data = sync(args.audio, lyrics)

    base = os.path.splitext(args.audio)[0]

    print("\nExporting...\n")

    for fmt in formats:

        if fmt not in FORMATS:
            print(f"Unknown format: {fmt}")
            continue

        outfile = f"{base}.{fmt}"

        FORMATS[fmt](data, outfile)

        print(f"✔ {outfile}")

    print("\nDone.")


if __name__ == "__main__":
    main()