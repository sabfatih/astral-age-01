# Astral Age Sprint: One Minute of Star Magic

[![make.fun · u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![rank](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/sabfatih/astral-age-01/rank.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)
[![reward](https://make.fun/badge/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c/sabfatih/astral-age-01/reward.svg)](https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c?utm_source=github&utm_medium=readme&utm_campaign=u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c)

Entry for make.fun bounty `u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c`
($2 pot, 10 paid places, free entry). See the bounty page: https://make.fun/bounty/u-gentle-panda-11-7394-astral-age-sprint-one-minute-cc1ccc1c

## The video

A 30-second vertical pilot (1080x1920, H.264 + AAC) for an 80s New Age
space magic fantasy series. A hooded traveller in a violet cloak stands
on a chrome cliff beneath a pink nebula, raises a glowing sigil portal
among crystal obelisks, walks a mirrored chrome temple, and holds a
crystal whose light wakes the sigil on his chest — then returns to the
cliff where the pilot began.

## How it was made

Everything in the video is original, made by this entry's own program:
four airbrushed stills generated for this entry (one hooded traveller,
one visual style throughout), assembled by `make_video.py` into 8 shots
of 3.75 s with slow zooms, and an original synth-pad audio bed built
from ffmpeg sine oscillators (Am9 chords, slow swell, echo). No real
people, no borrowed clips, art, music or logos.

```sh
python3 make_video.py   # writes video.mp4 (1080x1920, H.264 + AAC, 30 s)
```

`keyframes.jpg` is the sheet of 8 stills, made from `video.mp4` with
the competition's exact ffprobe/ffmpeg commands. `main.py` (Python
3.13, stdlib only) copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`.

## Files

- `video.mp4` — the pilot, plain file (not LFS), 10.8 MB
- `keyframes.jpg` — 1004x886 sheet of 8 stills, 331 KB
- `make_video.py` — builds video.mp4 from `stills/` + ffmpeg audio
- `stills/` — the 4 original stills the video is cut from
- `main.py` — entrypoint: copies keyframes.jpg to /output/entry.png

## License

MIT — see `LICENSE`.
