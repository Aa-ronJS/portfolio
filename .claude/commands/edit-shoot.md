---
description: Edit the latest houseboat shoot into a long video, shorts, thumbnail and publish sheet
---

Edit a houseboat shoot end to end. Read `houseboat/README.md` and
`houseboat/EDIT_FORMAT.md` first. Argument (optional): the shoot's folder
name in Drive. With none, take the newest folder in `Houseboat / 1 Footage
in` (id in the README) that has no `houseboat/shoots/<shoot>/publish.md`.

1. **Fetch.** List the Drive folder with the connector (names and ids
   only; never download video through the connector). Run
   `houseboat/pipeline/fetch.py houseboat/shoots/<shoot> NAME=ID ...`.
   Shoot folder name: date and two or three words, no spaces.
2. **Log.** `pip install -q faster-whisper pillow numpy pyyaml`, then
   `houseboat/pipeline/log.py`. Read `log/log.md` and look at every frame
   sheet. A voice memo (`v..`) is Aaron's direction for the edit: follow it.
3. **Find the story before cutting.** One sentence: what is this video
   about and why would a stranger watch to the end. Match it to an entry in
   `houseboat/IDEAS.md` if there is one.
4. **Long edit** (`edits/long.yaml`). Open on the strongest five to ten
   seconds in the footage, not on "hi guys". Then context, then the events
   in order, then the ending line. Cover talking with b-roll of what is
   being talked about. Cut anything that repeats. Set `chapter:` at each
   turn. Length is whatever the footage earns; never pad.
5. **Shorts** (`edits/short-1.yaml` ...). Two to four, 20 to 50 seconds,
   each one complete idea that makes sense with no context: first line is
   the hook, last line is the payoff. Use `focus_x` to keep the subject in
   the vertical frame; check on the frame sheet where they stand.
6. **Draft, look, fix.** Render with `--draft`, pull frames every few
   seconds with ffmpeg and look at them: framing, caption spelling, b-roll
   landing where it should, no black frames. Fix and repeat. Add recurring
   mis-hearings to `houseboat/words.yaml`. Then render final.
7. **Thumbnail.** Pick the frame with a face or the single most striking
   thing. Three or four words at most, not the title repeated. Make two
   options with `thumb.py` and look at both at small size.
8. **Publish sheet** (`publish.md`): three title options with the pick
   first (under 60 characters, the specific thing that happened, no
   clickbait the video doesn't pay off), description (two-line summary,
   chapters from `out/long.chapters.txt`, then a line about the channel),
   and for each short a caption and a title.
9. **Deliver.** Send the videos with SendUserFile. Upload thumbnails and
   the publish sheet to `Houseboat / 2 Ready to post / <shoot>`. Commit the
   edits, `publish.md` and `source.txt`; mark the idea done in `IDEAS.md`
   and add any new ideas the footage suggested.

Report what was made, anything in the footage that could not be saved
(wind noise, missing shot), and the one thing to film differently next
time. If something fails, find out why and fix the method; record the
lesson in the README's "Known limits".
