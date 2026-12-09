#!/usr/bin/env python3
"""Astral Age Sprint — build video.mp4 from 4 original stills.

Each still supplies two shots with different zoom framings, giving 8
shots of 3.75 s each = 30 s of vertical 1080x1920 video. The hooded
traveller opens the video on the chrome cliff (shot 1) and returns to
the same cliff in the final shot (shot 8). Audio is an original
synth-pad chord bed generated with ffmpeg sine oscillators — no
borrowed music, art or footage anywhere in the video.
"""
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STILLS = os.path.join(HERE, "stills")
OUT = os.path.join(HERE, "video.mp4")
FPS = 24
SEG = 3.75  # seconds per shot
FRAMES = int(FPS * SEG)  # 90

# (still file, zoom direction) — 8 shots, traveller opens and closes.
SHOTS = [
    ("shot1.webp", "in"),
    ("shot1.webp", "out"),
    ("shot2.webp", "in"),
    ("shot2.webp", "out"),
    ("shot3.webp", "in"),
    ("shot3.webp", "out"),
    ("shot4.webp", "in"),
    ("shot1.webp", "out"),
]


def still_path(name):
    for f in sorted(os.listdir(STILLS)):
        if f.startswith("media-generation-" + name.split(".")[0]):
            return os.path.join(STILLS, f)
    raise FileNotFoundError(name)


def run(cmd):
    print("+", " ".join(cmd))
    subprocess.run(cmd, check=True)


def build_segment(img, direction, idx):
    """Render one 3.75 s zoompan segment to a temp mp4."""
    tmp = os.path.join(HERE, f".seg{idx}.mp4")
    if direction == "in":
        z = "min(1.0+0.0013*on,1.12)"
    else:
        z = "max(1.12-0.0013*on,1.0)"
    vf = (
        f"scale=1080:1920,"
        f"zoompan=z='{z}':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)'"
        f":d={FRAMES}:s=1080x1920:fps={FPS},format=yuv420p"
    )
    run([
        "ffmpeg", "-v", "error", "-y", "-loop", "1", "-i", img,
        "-vf", vf, "-frames:v", str(FRAMES),
        "-c:v", "libx264", "-preset", "medium", "-crf", "20", tmp,
    ])
    return tmp

def build_audio():
    """Original 30 s synth-pad bed: layered sine chords, slow swell."""
    tmp = os.path.join(HERE, ".pad.m4a")
    # Am9 pad: A2 110, E3 164.81, A3 220, C4 261.63, B3 246.94, E4 329.63
    freqs = [110.0, 164.81, 220.0, 246.94, 261.63, 329.63]
    srcs, mix = [], []
    for i, f in enumerate(freqs):
        srcs += ["-f", "lavfi", "-i",
                 f"sine=frequency={f}:sample_rate=48000:duration=30"]
        mix.append(f"[{i}:a]volume=0.12,tremolo=f=0.5:d=0.6[a{i}]")
    filt = (";".join(mix) + ";" + "".join(
        f"[a{i}]" for i in range(len(freqs))
    ) + f"amix=inputs={len(freqs)}:normalize=0,afade=t=in:st=0:d=2,"
    "afade=t=out:st=28:d=2,aecho=0.8:0.7:60:0.3[aout]")
    run(["ffmpeg", "-v", "error", "-y"] + srcs +
        ["-filter_complex", filt, "-map", "[aout]", "-c:a", "aac",
         "-b:a", "128k", tmp])
    return tmp


def main():
    segs = []
    try:
        for i, (name, direction) in enumerate(SHOTS):
            segs.append(build_segment(still_path(name), direction, i))
        audio = build_audio()
        with open(os.path.join(HERE, ".concat.txt"), "w") as fh:
            for s in segs:
                fh.write(f"file '{s}'\n")
        run([
            "ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0",
            "-i", os.path.join(HERE, ".concat.txt"), "-i", audio,
            "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-c:a", "aac",
            "-shortest", OUT,
        ])
    finally:
        for s in segs:
            if os.path.exists(s):
                os.remove(s)
        for junk in (".concat.txt", ".pad.m4a"):
            p = os.path.join(HERE, junk)
            if os.path.exists(p):
                os.remove(p)
    print("Wrote", OUT)


if __name__ == "__main__":
    main()
