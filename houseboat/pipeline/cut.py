#!/usr/bin/env python3
"""Render an edit file into a finished video.

    python3 houseboat/pipeline/cut.py houseboat/shoots/<shoot>/edits/<name>.yaml [--draft]

The edit file is the whole edit, in order. See houseboat/EDIT_FORMAT.md.
Output: <shoot>/out/<name>.mp4 plus <name>.chapters.txt when chapters are set.

What it does without being asked:
  - cuts the pauses out of talking (tighten), using the word timings from log.py
  - fits any clip to the frame (crop, or blurred fill when orientation differs)
  - converts phone HDR to normal colour
  - burns captions from the transcript (shorts by default)
  - ducks music under the voice and levels the whole thing to -14 LUFS
"""
import argparse
import hashlib
import json
import os
import re
import sys

import yaml

from common import (FONT_NAME, FONTS_DIR, ROOT, ffmpeg, fmt_t, load_clips,
                    load_words, probe, sdr_filters)

FORMATS = {"long": (1920, 1080), "short": (1080, 1920), "square": (1080, 1080)}
FPS = 30


# ---------------------------------------------------------------- pieces

def fit_graph(info, W, H, item, vin="0:v"):
    """filter_complex text that takes [vin] to a WxH frame labelled [v]."""
    pre = sdr_filters(info)
    speed = float(item.get("speed", 1))
    if speed != 1:
        pre.append("setpts=PTS/%g" % speed)
    pre.append("fps=%d" % FPS)
    src_portrait = info["height"] > info["width"]
    dst_portrait = H > W
    fit = item.get("fit") or ("crop" if src_portrait == dst_portrait or dst_portrait else "blur")
    fx, fy = float(item.get("focus_x", 0.5)), float(item.get("focus_y", 0.5))
    zoom = float(item.get("zoom", 1))
    post = []
    if item.get("grade", True):
        post.append("eq=saturation=1.10:contrast=1.04")
    post += ["setsar=1", "format=yuv420p"]
    if fit == "blur":
        g = ("[%s]%s,split[a][b];"
             "[a]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,boxblur=24:2,eq=brightness=-0.08[bg];"
             "[b]scale=%d:%d:force_original_aspect_ratio=decrease[fg];"
             "[bg][fg]overlay=(W-w)/2:(H-h)/2,%s[v]"
             % (vin, ",".join(pre), W, H, W, H, W, H, ",".join(post)))
    else:
        sw, sh = int(W * zoom / 2) * 2, int(H * zoom / 2) * 2
        g = ("[%s]%s,scale=%d:%d:force_original_aspect_ratio=increase,"
             "crop=%d:%d:(iw-%d)*%g:(ih-%d)*%g,%s[v]"
             % (vin, ",".join(pre), sw, sh, W, H, W, fx, H, fy, ",".join(post)))
    return g


def enc_args(draft):
    return ["-c:v", "libx264", "-preset", "ultrafast" if draft else "veryfast",
            "-crf", "20" if draft else "15", "-c:a", "pcm_s16le", "-ar", "48000", "-ac", "2"]


def cached(cache, key, make):
    h = hashlib.sha1(json.dumps(key, sort_keys=True).encode()).hexdigest()[:16]
    out = os.path.join(cache, h + ".mkv")
    if not os.path.exists(out):
        tmp = out + ".part.mkv"
        make(tmp)
        os.replace(tmp, out)
    return out


def video_piece(cache, src, info, t0, t1, W, H, item, draft, silent=False):
    st = os.stat(src)
    opts = {k: item.get(k) for k in ("speed", "fit", "focus_x", "focus_y", "zoom", "grade", "gain", "mute")}
    key = ["v", src, st.st_size, int(st.st_mtime), round(t0, 3), round(t1, 3), W, H, opts, draft, silent]

    def make(out):
        speed = float(item.get("speed", 1))
        dur = (t1 - t0) / speed
        g = fit_graph(info, W, H, item)
        args = ["-ss", "%.3f" % t0, "-t", "%.3f" % (t1 - t0), "-i", src]
        if info["has_audio"] and not item.get("mute") and not silent:
            af = []
            s = speed
            while s > 2.0:
                af.append("atempo=2.0"); s /= 2
            while s < 0.5:
                af.append("atempo=0.5"); s /= 0.5
            if s != 1:
                af.append("atempo=%g" % s)
            if item.get("gain"):
                af.append("volume=%gdB" % float(item["gain"]))
            fade = min(0.02, dur / 4)
            af += ["aresample=48000", "afade=t=in:d=%g" % fade,
                   "afade=t=out:st=%g:d=%g" % (max(0, dur - fade), fade), "apad"]
            g += ";[0:a]%s[a]" % ",".join(af)
        else:
            args += ["-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo"]
            g += ";[1:a]anull[a]"
        ffmpeg(args + ["-filter_complex", g, "-map", "[v]", "-map", "[a]",
                       "-t", "%.3f" % dur] + enc_args(draft) + [out])
    return cached(cache, key, make)


def photo_piece(cache, src, dur, W, H, draft):
    key = ["p", src, os.stat(src).st_size, dur, W, H, draft]

    def make(out):
        n = int(dur * FPS)
        g = ("[0:v]scale=%d:%d:force_original_aspect_ratio=increase,crop=%d:%d,"
             "zoompan=z='1+0.10*on/%d':x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':d=%d:s=%dx%d:fps=%d,"
             "setsar=1,format=yuv420p[v];[1:a]anull[a]"
             % (W * 2, H * 2, W * 2, H * 2, n, n, W, H, FPS))
        ffmpeg(["-i", src, "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo",
                "-filter_complex", g, "-map", "[v]", "-map", "[a]", "-t", "%.3f" % dur]
               + enc_args(draft) + [out])
    return cached(cache, key, make)


def card_piece(cache, dur, W, H, colour, draft):
    key = ["card", dur, W, H, colour, draft]

    def make(out):
        ffmpeg(["-f", "lavfi", "-i", "color=c=%s:s=%dx%d:r=%d:d=%.3f" % (colour, W, H, FPS, dur),
                "-f", "lavfi", "-i", "anullsrc=r=48000:cl=stereo", "-t", "%.3f" % dur,
                "-pix_fmt", "yuv420p"] + enc_args(draft) + [out])
    return cached(cache, key, make)


def concat(cache, pieces, draft):
    if len(pieces) == 1:
        return pieces[0]
    key = ["cat", pieces]

    def make(out):
        lst = out + ".txt"
        with open(lst, "w") as f:
            for p in pieces:
                f.write("file '%s'\n" % os.path.abspath(p))
        ffmpeg(["-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", out])
        os.remove(lst)
    return cached(cache, key, make)


def overlay_broll(cache, base, brolls, draft):
    """brolls: [(piece, at_seconds, duration)] laid over base, base audio kept."""
    key = ["ov", base, brolls, draft]

    def make(out):
        args = ["-i", base]
        g, last = [], "0:v"
        for i, (p, at, d) in enumerate(brolls):
            args += ["-i", p]
            g.append("[%d:v]setpts=PTS-STARTPTS+%.3f/TB[b%d]" % (i + 1, at, i))
            g.append("[%s][b%d]overlay=enable='between(t,%.3f,%.3f)':eof_action=pass[o%d]"
                     % (last, i, at, at + d, i))
            last = "o%d" % i
        ffmpeg(args + ["-filter_complex", ";".join(g), "-map", "[%s]" % last, "-map", "0:a"]
               + enc_args(draft) + [out])
    return cached(cache, key, make)


def voice_piece(cache, vsrc, ranges, visuals, draft):
    """Narration: the voice note's kept ranges as audio, over silent visuals."""
    st = os.stat(vsrc)
    key = ["voice", vsrc, st.st_size, int(st.st_mtime), ranges, visuals, draft]

    def make(out):
        parts = []
        for i, (a, b) in enumerate(ranges):
            parts.append("[1:a]atrim=%.3f:%.3f,asetpts=PTS-STARTPTS,afade=t=in:d=0.02[s%d]" % (a, b, i))
        g = ";".join(parts) + ";" + "".join("[s%d]" % i for i in range(len(ranges)))
        g += "concat=n=%d:v=0:a=1,aresample=48000[a]" % len(ranges)
        total = sum(b - a for a, b in ranges)
        ffmpeg(["-i", visuals, "-i", vsrc, "-filter_complex", g, "-map", "0:v", "-map", "[a]",
                "-t", "%.3f" % total, "-c:v", "copy", "-c:a", "pcm_s16le", "-ar", "48000",
                "-ac", "2", out])
    return cached(cache, key, make)


# ---------------------------------------------------------------- tighten

def keep_ranges(words, t0, t1, max_gap, pad_in=0.10, pad_out=0.18):
    """Ranges of [t0,t1] that contain speech, pauses longer than max_gap removed."""
    ws = [w for w in words if w["e"] > t0 and w["s"] < t1]
    if not ws:
        return [(t0, t1)]
    out = []
    a, b = ws[0]["s"], ws[0]["e"]
    for w in ws[1:]:
        if w["s"] - b > max_gap:
            out.append((a, b))
            a = w["s"]
        b = max(b, w["e"])
    out.append((a, b))
    res = []
    for a, b in out:
        a, b = max(t0, a - pad_in), min(t1, b + pad_out)
        if res and a <= res[-1][1]:
            res[-1] = (res[-1][0], b)
        elif b - a > 0.15:
            res.append((a, b))
    return res or [(t0, t1)]


# ---------------------------------------------------------------- text (ASS)

def ass_time(t):
    t = max(0, t)
    h, r = divmod(t, 3600)
    m, s = divmod(r, 60)
    return "%d:%02d:%05.2f" % (h, m, s)


def ass_escape(s):
    return s.replace("\\", "").replace("{", "(").replace("}", ")").replace("\n", "\\N")


def build_ass(path, W, H, events):
    """events: [(style, start, end, text)]"""
    portrait = H > W
    cap = int(H * (0.050 if portrait else 0.058))
    title = int(H * (0.060 if portrait else 0.095))
    card = int(H * (0.065 if portrait else 0.11))
    capv = int(H * (0.24 if portrait else 0.07))
    titlev = int(H * (0.16 if portrait else 0.08))
    side = int(W * 0.07)
    head = """[Script Info]
ScriptType: v4.00+
PlayResX: %d
PlayResY: %d
WrapStyle: 0
ScaledBorderAndShadow: yes

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Cap,%s,%d,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,%d,1,2,%d,%d,%d,1
Style: Title,%s,%d,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,1,0,0,0,100,100,0,0,1,%d,2,8,%d,%d,%d,1
Style: Card,%s,%d,&H00FFFFFF,&H00FFFFFF,&H00101010,&H00000000,1,0,0,0,100,100,0,0,1,0,0,5,%d,%d,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" % (W, H, FONT_NAME, cap, max(3, cap // 12), side, side, capv,
       FONT_NAME, title, max(4, title // 12), side, side, titlev,
       FONT_NAME, card, side, side)
    with open(path, "w") as f:
        f.write(head)
        for style, s, e, text in events:
            fx = "{\\fad(120,120)}" if style != "Cap" else ""
            f.write("Dialogue: 0,%s,%s,%s,,0,0,0,,%s%s\n"
                    % (ass_time(s), ass_time(e), style, fx, ass_escape(text)))


def caption_events(words, fixes, upper):
    """Group output-timed words into short caption lines."""
    ev, cur = [], []

    def flush():
        if cur:
            text = " ".join(w[2] for w in cur)
            ev.append(("Cap", cur[0][0], cur[-1][1], text.upper() if upper else text))
            del cur[:]

    for s, e, w in words:
        w = fixes.get(re.sub(r"[^\w']", "", w).lower(), None) or w
        if cur and (s - cur[-1][1] > 0.55 or len(cur) >= 4
                    or sum(len(x[2]) + 1 for x in cur) + len(w) > 24):
            flush()
        cur.append((s, e, w))
        if re.search(r"[.?!]$", w):
            flush()
    flush()
    # hold each line until the next starts (max 0.4s) so text doesn't flicker
    for i in range(len(ev) - 1):
        st, s, e, t = ev[i]
        ev[i] = (st, s, min(ev[i + 1][1], e + 0.4), t)
    return ev


# ---------------------------------------------------------------- main

def load_fixes(edit):
    fixes = {}
    p = os.path.join(ROOT, "words.yaml")
    if os.path.exists(p):
        with open(p) as f:
            fixes.update(yaml.safe_load(f) or {})
    fixes.update(edit.get("fix") or {})
    return {str(k).lower(): str(v) for k, v in fixes.items()}


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("edit")
    ap.add_argument("--draft", action="store_true", help="half size, fast, for checking the cut")
    a = ap.parse_args()

    with open(a.edit) as f:
        edit = yaml.safe_load(f)
    shoot = os.path.dirname(os.path.dirname(os.path.abspath(a.edit)))
    name = os.path.splitext(os.path.basename(a.edit))[0]
    clips = load_clips(shoot)
    cache = os.path.join(shoot, ".cache")
    outdir = os.path.join(shoot, "out")
    os.makedirs(cache, exist_ok=True)
    os.makedirs(outdir, exist_ok=True)

    fmt = edit.get("format", "long")
    W, H = FORMATS[fmt]
    if a.draft:
        W, H = W // 2, H // 2
    captions = edit.get("captions", fmt != "long")
    max_gap = float(edit.get("max_pause", 0.45))
    fixes = load_fixes(edit)

    pieces, events, out_words, chapters = [], [], [], []
    t = 0.0  # running output time
    for n, item in enumerate(edit["timeline"]):
        if item.get("chapter"):
            chapters.append((t, item["chapter"]))
        if "card" in item:
            dur = float(item.get("dur", 2.0))
            pieces.append(card_piece(cache, dur, W, H, item.get("colour", "0x0b2530"), a.draft))
            events.append(("Card", t, t + dur, str(item["card"])))
            t += dur
            continue
        if "voice" in item:
            vid = item["voice"]
            if vid not in clips:
                raise SystemExit("timeline item %d: no %r in this shoot" % (n + 1, vid))
            vsrc = os.path.join(shoot, "raw", clips[vid]["file"])
            vinfo = probe(vsrc)
            v0 = float(item.get("in", 0))
            v1 = min(float(item.get("out", vinfo["duration"])), vinfo["duration"])
            words = load_words(shoot, vid)
            ranges = keep_ranges(words, v0, v1, max_gap) if item.get("tighten", True) else [(v0, v1)]
            need = sum(b - a for a, b in ranges)
            vis, have = [], 0.0
            for o in item.get("over") or []:
                if have >= need:
                    break
                oc = clips[o["clip"]]
                osrc = os.path.join(shoot, "raw", oc["file"])
                if oc["kind"] == "image":
                    od = min(float(o.get("dur", 3.0)), need - have)
                    op = photo_piece(cache, osrc, round(od, 3), W, H, a.draft)
                else:
                    oinfo = probe(osrc)
                    o0 = float(o.get("in", 0))
                    o1 = min(float(o.get("out", oinfo["duration"])), oinfo["duration"])
                    o1 = min(o1, o0 + (need - have) * float(o.get("speed", 1)))
                    op = video_piece(cache, osrc, oinfo, o0, o1, W, H, o, a.draft, silent=True)
                vis.append(op)
                have += probe(op)["duration"]
            if have < need - 0.2:
                raise SystemExit("timeline item %d: narration %s runs %.1fs but the pictures under "
                                 "'over:' only cover %.1fs. Add %.1fs more."
                                 % (n + 1, vid, need, have, need - have))
            piece = voice_piece(cache, vsrc, ranges, concat(cache, vis, a.draft), a.draft)
            off = 0.0
            for r0, r1 in ranges:
                for w in words:
                    if r0 <= w["s"] < r1:
                        out_words.append((t + off + w["s"] - r0, t + off + min(w["e"], r1) - r0, w["w"]))
                off += r1 - r0
            dur = probe(piece)["duration"]
            if item.get("text"):
                events.append(("Title", t + 0.15, t + min(dur, 3.5), str(item["text"])))
            pieces.append(piece)
            t += dur
            continue
        cid = item["clip"]
        if cid not in clips:
            raise SystemExit("timeline item %d: no clip %r in this shoot" % (n + 1, cid))
        c = clips[cid]
        src = os.path.join(shoot, "raw", c["file"])
        start = t
        if c["kind"] == "image":
            dur = float(item.get("dur", 3.0))
            piece = photo_piece(cache, src, dur, W, H, a.draft)
        elif c["kind"] == "audio":
            raise SystemExit("timeline item %d: %s is a voice note, not video. Use "
                             "'voice: %s' with pictures under 'over:'." % (n + 1, cid, cid))
        else:
            info = probe(src)
            t0 = float(item.get("in", 0))
            t1 = min(float(item.get("out", info["duration"])), info["duration"])
            if t1 <= t0:
                raise SystemExit("timeline item %d (%s): out must be after in" % (n + 1, cid))
            words = load_words(shoot, cid)
            speed = float(item.get("speed", 1))
            talk = item.get("tighten", True) and speed == 1 and not item.get("mute")
            ranges = keep_ranges(words, t0, t1, max_gap) if talk else [(t0, t1)]
            sub, off = [], 0.0
            for r0, r1 in ranges:
                p = video_piece(cache, src, info, r0, r1, W, H, item, a.draft)
                d = probe(p)["duration"]
                if not item.get("mute") and item.get("captions", True):
                    for w in words:
                        if r0 <= w["s"] < r1:
                            out_words.append((start + off + (w["s"] - r0) / speed,
                                              start + off + (min(w["e"], r1) - r0) / speed,
                                              w["w"]))
                sub.append(p)
                off += d
            piece = concat(cache, sub, a.draft)
            brolls = []
            for b in item.get("broll") or []:
                bc = clips[b["clip"]]
                bsrc = os.path.join(shoot, "raw", bc["file"])
                at = float(b.get("at", 0))
                if bc["kind"] == "image":
                    bd = float(b.get("dur", 3.0))
                    bp = photo_piece(cache, bsrc, bd, W, H, a.draft)
                else:
                    binfo = probe(bsrc)
                    b0 = float(b.get("in", 0))
                    b1 = min(float(b.get("out", binfo["duration"])), binfo["duration"])
                    bp = video_piece(cache, bsrc, binfo, b0, b1, W, H, b, a.draft, silent=True)
                    bd = probe(bp)["duration"]
                bd = min(bd, off - at)
                if bd > 0.2:
                    brolls.append((bp, at, bd))
            if brolls:
                piece = overlay_broll(cache, piece, brolls, a.draft)
        dur = probe(piece)["duration"]
        if item.get("text"):
            events.append(("Title", start + 0.15, start + min(dur, float(item.get("text_dur", 3.5))),
                           str(item["text"])))
        pieces.append(piece)
        t = start + dur

    if captions:
        events += caption_events(sorted(out_words), fixes, edit.get("caps", fmt != "long"))

    body = concat(cache, pieces, a.draft)
    total = probe(body)["duration"]
    ass = os.path.join(cache, name + ".ass")
    build_ass(ass, W, H, events)
    out = os.path.join(outdir, name + ("-draft" if a.draft else "") + ".mp4")

    args = ["-i", body]
    vf = "[0:v]ass='%s':fontsdir='%s'[v]" % (ass.replace("'", r"\'"), FONTS_DIR)
    music = edit.get("music")
    if music:
        mpath = music if os.path.isabs(music) else os.path.join(ROOT, "music", music)
        if not os.path.exists(mpath):
            raise SystemExit("music file not found: %s" % mpath)
        args += ["-stream_loop", "-1", "-i", mpath]
        mdb = float(edit.get("music_db", -19))
        af = ("[0:a]asplit[voice][key];"
              "[1:a]aresample=48000,volume=%gdB,afade=t=in:d=1,afade=t=out:st=%.2f:d=2.5[m];"
              "[m][key]sidechaincompress=threshold=0.03:ratio=8:attack=20:release=450[duck];"
              "[voice][duck]amix=inputs=2:duration=first:normalize=0,"
              "loudnorm=I=-14:TP=-1.5:LRA=11[a]" % (mdb, max(0, total - 2.5)))
    else:
        af = "[0:a]loudnorm=I=-14:TP=-1.5:LRA=11[a]"
    ffmpeg(args + ["-filter_complex", vf + ";" + af, "-map", "[v]", "-map", "[a]",
                   "-t", "%.3f" % total,
                   "-c:v", "libx264", "-preset", "ultrafast" if a.draft else "medium",
                   "-crf", "24" if a.draft else "19", "-pix_fmt", "yuv420p",
                   "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
                   "-movflags", "+faststart", out])

    if chapters:
        if chapters[0][0] > 0.01:
            chapters.insert(0, (0.0, "Intro"))
        with open(os.path.join(outdir, name + ".chapters.txt"), "w") as f:
            for ct, cn in chapters:
                f.write("%d:%02d %s\n" % (int(ct // 60), int(ct % 60), cn))
    print("%s  %s  %dx%d" % (out, fmt_t(total), W, H))


if __name__ == "__main__":
    main()
