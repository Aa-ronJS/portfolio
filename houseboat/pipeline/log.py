#!/usr/bin/env python3
"""Log a shoot: make every clip readable without watching it.

    python3 houseboat/pipeline/log.py houseboat/shoots/<shoot> [--model small.en]

Reads everything in <shoot>/raw/ and writes into <shoot>/log/:

    clips.json   id -> file, duration, size, orientation   (c01.., v01.., p01..)
    cNN.json     word-level transcript of that clip
    cNN.jpg      contact sheet: a frame every few seconds, timestamped
    log.md       the whole shoot on one page: what was said, when, in which clip

ids are stable: re-running after adding files keeps the old ids and appends
new ones, so an edit written against c03 stays valid.
"""
import argparse
import json
import math
import os
import sys
import tempfile

from PIL import Image, ImageDraw, ImageFont

from common import (FONT_FILE, ffmpeg, fmt_t, kind_of, probe, sdr_filters)

PREFIX = {"video": "c", "audio": "v", "image": "p"}


def assign_ids(raw_dir, log_dir):
    path = os.path.join(log_dir, "clips.json")
    clips = {}
    if os.path.exists(path):
        with open(path) as f:
            clips = json.load(f)
    known = {c["file"] for c in clips.values()}
    new = []
    for name in sorted(os.listdir(raw_dir)):
        full = os.path.join(raw_dir, name)
        k = kind_of(full)
        if not k or name in known or name.startswith("."):
            continue
        info = {"duration": 0, "created": ""} if k == "image" else probe(full)
        new.append((info.get("created") or "", name, k, info))
    new.sort()
    for _, name, k, info in new:
        n = 1 + sum(1 for c in clips if c.startswith(PREFIX[k]))
        cid = "%s%02d" % (PREFIX[k], n)
        entry = {"file": name, "kind": k, "duration": round(info.get("duration", 0), 2)}
        if k == "video":
            entry.update(width=info["width"], height=info["height"], fps=info["fps"],
                         hdr=info["hdr"], has_audio=info["has_audio"])
        clips[cid] = entry
    # drop entries whose file was removed
    clips = {c: e for c, e in clips.items() if os.path.exists(os.path.join(raw_dir, e["file"]))}
    with open(path, "w") as f:
        json.dump(clips, f, indent=1)
    return clips


def transcribe(model, src, out_json, stamp):
    if os.path.exists(out_json):
        with open(out_json) as f:
            d = json.load(f)
        if d.get("stamp") == stamp:
            return d
    with tempfile.TemporaryDirectory() as td:
        wav = os.path.join(td, "a.wav")
        ffmpeg(["-i", src, "-vn", "-ac", "1", "-ar", "16000", wav])
        # decode ourselves: faster-whisper's own decoder breaks on some PyAV versions
        import numpy as np
        import wave
        with wave.open(wav) as wf:
            audio = np.frombuffer(wf.readframes(wf.getnframes()), dtype=np.int16)
        audio = audio.astype(np.float32) / 32768.0
        segs, _ = model.transcribe(audio, language="en", word_timestamps=True,
                                   vad_filter=True, condition_on_previous_text=False)
        segments, words = [], []
        for s in segs:
            segments.append({"start": round(s.start, 2), "end": round(s.end, 2),
                             "text": s.text.strip()})
            for w in s.words or []:
                words.append({"s": round(w.start, 2), "e": round(w.end, 2),
                              "w": w.word.strip()})
    d = {"stamp": stamp, "segments": segments, "words": words}
    with open(out_json, "w") as f:
        json.dump(d, f)
    return d


def contact_sheet(src, info, out_jpg):
    dur = info["duration"]
    step = max(2.0, dur / 30.0)
    step = float(math.ceil(step))
    with tempfile.TemporaryDirectory() as td:
        vf = sdr_filters(info) + ["fps=1/%g" % step, "scale=-2:240"]
        ffmpeg(["-i", src, "-vf", ",".join(vf), "-q:v", "4", os.path.join(td, "f%04d.jpg")])
        frames = sorted(os.listdir(td))
        if not frames:
            return step
        ims = [Image.open(os.path.join(td, f)).convert("RGB") for f in frames]
        w, h = ims[0].size
        cols = max(1, min(len(ims), 1560 // w))
        rows = math.ceil(len(ims) / cols)
        sheet = Image.new("RGB", (cols * w, rows * h), (20, 20, 20))
        font = ImageFont.truetype(FONT_FILE, 22)
        d = ImageDraw.Draw(sheet)
        for i, im in enumerate(ims):
            x, y = (i % cols) * w, (i // cols) * h
            sheet.paste(im, (x, y))
            # the fps filter emits the frame from the middle of each window
            label = fmt_t(min(dur, i * step + step / 2))
            d.rectangle([x, y, x + 12 + 13 * len(label), y + 30], fill=(0, 0, 0))
            d.text((x + 6, y + 3), label, font=font, fill=(255, 235, 60))
        sheet.save(out_jpg, quality=80)
    return step


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shoot")
    ap.add_argument("--model", default="small.en",
                    help="faster-whisper model (base.en is faster, medium.en is better)")
    a = ap.parse_args()
    raw = os.path.join(a.shoot, "raw")
    log = os.path.join(a.shoot, "log")
    if not os.path.isdir(raw) or not os.listdir(raw):
        raise SystemExit("Put the footage in %s first." % raw)
    os.makedirs(log, exist_ok=True)
    clips = assign_ids(raw, log)

    model = None
    lines = ["# Shoot log: %s" % os.path.basename(os.path.abspath(a.shoot)), ""]
    total = 0.0
    for cid, c in clips.items():
        src = os.path.join(raw, c["file"])
        st = os.stat(src)
        stamp = "%d-%d" % (st.st_size, int(st.st_mtime))
        if c["kind"] == "image":
            lines += ["## %s  photo  %s" % (cid, c["file"]), ""]
            continue
        info = probe(src)
        total += info["duration"]
        head = "## %s  %s  %s" % (cid, fmt_t(info["duration"]), c["file"])
        if c["kind"] == "video":
            orient = "portrait" if info["height"] > info["width"] else "landscape"
            head += "  %dx%d %s %gfps%s" % (info["width"], info["height"], orient,
                                            info["fps"], " HDR" if info["hdr"] else "")
            sheet = os.path.join(log, cid + ".jpg")
            if not os.path.exists(sheet) or os.path.getmtime(sheet) < st.st_mtime:
                contact_sheet(src, info, sheet)
            lines += [head, "", "frames: log/%s.jpg" % cid, ""]
        else:
            lines += [head + "  (voice note)", ""]
        if info["has_audio"]:
            if model is None:
                from faster_whisper import WhisperModel
                model = WhisperModel(a.model, device="cpu", compute_type="int8")
            sys.stderr.write("transcribing %s (%s)\n" % (cid, fmt_t(info["duration"])))
            t = transcribe(model, src, os.path.join(log, cid + ".json"), stamp)
            if not t["segments"]:
                lines += ["(no speech)", ""]
            prev = 0.0
            for s in t["segments"]:
                if s["start"] - prev > 4:
                    lines.append("    ... %s to %s no speech" % (fmt_t(prev), fmt_t(s["start"])))
                lines.append("    [%s - %s] %s" % (fmt_t(s["start"]), fmt_t(s["end"]), s["text"]))
                prev = s["end"]
            if t["segments"] and info["duration"] - prev > 4:
                lines.append("    ... %s to %s no speech" % (fmt_t(prev), fmt_t(info["duration"])))
            lines.append("")
        else:
            lines += ["(no audio track)", ""]
    lines.insert(2, "%d files, %s of footage.\n" % (len(clips), fmt_t(total)))
    with open(os.path.join(log, "log.md"), "w") as f:
        f.write("\n".join(lines))
    print("wrote %s" % os.path.join(log, "log.md"))


if __name__ == "__main__":
    main()
