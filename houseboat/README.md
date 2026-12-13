# Houseboat channel: the system

Aaron films. Everything else happens here: ideas, shot lists, the edit,
captions, thumbnails, titles, descriptions.

## The loop

1. **Pick** an idea from `IDEAS.md`. Each one lists the shots to get.
2. **Film** it on the phone. `SHOTLIST.md` is the one-page way to film so
   the edit works. Optionally record a voice memo afterwards saying what
   happened and which bits were good.
3. **Drop** the clips in Google Drive: `Houseboat / 1 Footage in /`, in a
   new folder named for the shoot (`2026-12-20 first night`).
4. **Say** "edit the latest shoot" in a Claude session (or run
   `/edit-shoot`).
5. **Get back** one long video (16:9), two to four shorts (9:16), a
   thumbnail, and a publish sheet with the title, description, chapters and
   the caption for each short.
6. **Post** them. Uploading to YouTube / Instagram / TikTok is by hand;
   there is no connector for it.

## What is where

| | |
|---|---|
| `IDEAS.md` | the backlog: what to film next, hook, shots, title, thumbnail |
| `SHOTLIST.md` | how to film any of it so it cuts together |
| `EDIT_FORMAT.md` | the edit file the cutter reads |
| `words.yaml` | spellings the captions must get right (Goolwa, Coorong...) |
| `pipeline/fetch.py` | Drive -> `shoots/<shoot>/raw/` |
| `pipeline/log.py` | transcribes every clip and makes timestamped frame sheets |
| `pipeline/cut.py` | edit file -> finished mp4 |
| `pipeline/thumb.py` | frame + words -> 1280x720 thumbnail |
| `shoots/<shoot>/edits/*.yaml` | the edits (committed) |
| `shoots/<shoot>/publish.md` | title, description, chapters (committed) |
| `music/` | licensed tracks (not committed) |

Footage, logs and renders are not committed: the repo is public and the
files are large. `shoots/<shoot>/source.txt` records the Drive ids so any
session can fetch the same footage again.

## Setup in a fresh session

```bash
pip install -q faster-whisper pillow numpy pyyaml     # ffmpeg is already there
```

## Known limits (tested 2026-12-13)

- **Getting footage in.** Video is far too big to come through the Drive
  connector. `fetch.py` downloads by file id over the public link, so
  `1 Footage in` must be shared "Anyone with the link". Not yet run against
  real footage.
- **Getting videos out.** The Drive connector refuses uploads over about
  7 MB, so finished videos are sent to Aaron in the chat (`SendUserFile`),
  which worked for a 12 MB file. Thumbnails and the publish sheet are small
  and also go to `Houseboat / 2 Ready to post`. If a long video proves too
  big to send, render it at a lower bitrate before trying anything else.
- **Music.** None is bundled. Tracks must be ones Aaron has the right to
  use (YouTube Audio Library is free); he drops them in `Houseboat / Music`.
- **HDR.** iPhone HDR is converted to normal colour. Tested on a synthetic
  clip only; check the first real one by eye.
- Tested end to end on synthetic footage with real speech. Not yet on a
  real shoot.

Drive folder ids: Houseboat `1RLUxN0icoTPi5jJtfc0yRAO2mvHZ8vZx`,
1 Footage in `1JvPlJ41vXJIYdOB68PCde8zjqrgrby5x`,
2 Ready to post `1PNNNTVk5YkEPACepXGEop0qi_iVHLoI9`,
Music `1fF-VgWMPN64kik5N5us78P3dbu6Aq7jT`.
