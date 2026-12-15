---
name: read-along-subtitles
description: Use when burning subtitles into a talking-head Reel or TikTok in a fixed style (font, colour, highlighted word, box, position, animation) from a style file, with ffmpeg and no paid services.
---

# Read-along subtitles

Short subtitle cues with one highlighted word, burned into the video with ffmpeg in the same style every time. The style lives in one JSON file, so every video matches.

## Inputs

- The video file.
- A transcript with word timestamps, or an SRT. If you have neither, ask for one; don't guess timings.
- A style file shaped like `templates/subtitle-style.json`.

## Steps

1. Read the style file. Respect every field: `case`, `punctuation`, `emoji` (never add emoji unless it says yes), `wordsPerLine`, `highlight`, `animation`, `position`.
2. Split the transcript into cues of at most `wordsPerLine` words, on phrase boundaries, never mid-number.
3. Write an ASS subtitle file. Use the style's `styleLine` as the `Main` style, and add a `Hi` style that is the same with `PrimaryColour` set to `highlightColour`.
4. Highlight:
   - `key-word`: wrap the number or the decision word of each cue in `{\rHi}…{\rMain}`. One highlighted word per cue at most.
   - `whole-line`: use `Hi` for the cue.
   - `none`: use `Main` only.
5. Animation:
   - `word-pop`: one cue per word, building the line, each new word fading and scaling in.
   - `karaoke`: one cue per line with `\k` tags per word.
   - `typewriter`: one cue per word, no fade.
6. Keep every cue inside the safe zone: away from the top 220 px and bottom 380 px of a 1080×1920 frame, where app buttons sit.
7. Check three stills before rendering the whole video: `ffmpeg -ss <time> -i in.mp4 -vf "ass=subs.ass" -frames:v 1 still.png`.
8. Render once: `ffmpeg -i in.mp4 -vf "ass=subs.ass" -c:a copy out.mp4`.

## Output

The subtitled file, the `.ass` file next to it, and a three-line note: which words were highlighted, anything that didn't fit the safe zone, any place the transcript was unclear.

## Self-check

- No cue covers the app's buttons in the three stills.
- No word was changed from the transcript.
