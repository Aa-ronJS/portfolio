# The edit file

One yaml file is one finished video. `cut.py` plays the timeline top to
bottom. Clip ids (`c01`, `v01`, `p01`) and all times come from
`shoots/<shoot>/log/log.md`; times are seconds into the original clip.

```yaml
format: long          # long 1920x1080 | short 1080x1920 | square
captions: false       # default: on for short, off for long
caps: false           # captions in capitals (default: on for short)
max_pause: 0.45       # pauses longer than this are cut out of talking
music: calm.mp3       # a file in houseboat/music/ (optional)
music_db: -19         # music level; it ducks under speech by itself
fix: {gulwa: Goolwa}  # caption spelling fixes for this video (plus words.yaml)

timeline:
  - card: "WEEK ONE"            # title card
    dur: 2

  - clip: c01                   # talking to camera
    in: 3.2
    out: 41.0
    chapter: Moving in          # starts a YouTube chapter here
    text: "Day 1"               # title over the first few seconds
    broll:                      # pictures over the talking, voice kept
      - {clip: c04, in: 2, out: 6, at: 5}     # at = seconds into this item
      - {clip: p01, dur: 3, at: 14}           # a photo, slow zoom

  - clip: c05                   # scenery: keep the pause, speed it up
    in: 0
    out: 20
    speed: 4
    tighten: false
    mute: true

  - voice: v01                  # narration from a voice memo...
    in: 0
    out: 30
    over:                       # ...over these pictures, in order
      - {clip: c06, in: 0, out: 12}
      - {clip: c07, in: 4, out: 30}
```

Per-clip options: `speed`, `mute`, `gain` (dB), `tighten: false` (keep
pauses), `captions: false`, `fit: crop|blur`, `focus_x` / `focus_y` (0 to
1, where the crop sits; use when turning a wide shot into a short),
`zoom`, `grade: false`.

A clip whose shape does not match the video is cropped for shorts and set
on a blurred copy of itself for long videos, unless `fit` says otherwise.

```bash
python3 houseboat/pipeline/cut.py houseboat/shoots/<shoot>/edits/long.yaml --draft   # fast check
python3 houseboat/pipeline/cut.py houseboat/shoots/<shoot>/edits/long.yaml           # final
```

Pieces are cached, so changing one item only re-renders that item.
