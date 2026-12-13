#!/usr/bin/env python3
"""Make a YouTube thumbnail (1280x720) from a frame of the footage.

    python3 houseboat/pipeline/thumb.py <shoot> --clip c03 --t 12.4 \
        --text "I LIVE HERE NOW" [--accent NOW] [--side left|right|bottom] \
        [--focus-x 0.5 --focus-y 0.4] [--zoom 1.0] -o <shoot>/out/thumb.jpg

It grabs the sharpest frame within half a second of --t, pushes colour and
contrast, darkens the side the words sit on, and sets the words huge with a
heavy outline. --accent names the word(s) to paint yellow.

    --photo p01     use a photo from the shoot instead of a video frame
"""
import argparse
import os
import subprocess
import tempfile

import numpy as np
from PIL import Image, ImageDraw, ImageEnhance, ImageFilter, ImageFont, ImageOps

from common import FONT_FILE, load_clips, probe, sdr_filters

W, H = 1280, 720
YELLOW = (255, 222, 40)


def sharpness(im):
    g = np.asarray(im.convert("L").resize((480, 270)), dtype=np.float32)
    lap = (g[:-2, 1:-1] + g[2:, 1:-1] + g[1:-1, :-2] + g[1:-1, 2:] - 4 * g[1:-1, 1:-1])
    return float(lap.var())


def best_frame(src, t):
    info = probe(src)
    best, score = None, -1
    with tempfile.TemporaryDirectory() as td:
        for i, dt in enumerate((-0.45, -0.3, -0.15, 0, 0.15, 0.3, 0.45)):
            tt = min(max(0, t + dt), max(0, info["duration"] - 0.05))
            p = os.path.join(td, "%d.png" % i)
            vf = ",".join(sdr_filters(info)) or "null"
            subprocess.run(["ffmpeg", "-loglevel", "error", "-y", "-ss", "%.3f" % tt, "-i", src,
                            "-frames:v", "1", "-vf", vf, p], check=False)
            if os.path.exists(p):
                im = Image.open(p).convert("RGB")
                s = sharpness(im)
                if s > score:
                    best, score = im.copy(), s
    if best is None:
        raise SystemExit("could not read a frame at %.2fs" % t)
    return best


def font(size):
    f = ImageFont.truetype(FONT_FILE, size)
    try:
        f.set_variation_by_axes([900])
    except Exception:
        pass
    return f


def wrap(words, per_line):
    lines, cur = [], []
    for w in words:
        if cur and len(" ".join(cur + [w])) > per_line:
            lines.append(cur)
            cur = []
        cur.append(w)
    if cur:
        lines.append(cur)
    return lines


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("shoot")
    ap.add_argument("--clip")
    ap.add_argument("--t", type=float, default=0)
    ap.add_argument("--photo")
    ap.add_argument("--text", default="")
    ap.add_argument("--accent", default="")
    ap.add_argument("--side", default="left", choices=["left", "right", "bottom"])
    ap.add_argument("--focus-x", type=float, default=0.5)
    ap.add_argument("--focus-y", type=float, default=0.5)
    ap.add_argument("--zoom", type=float, default=1.0)
    ap.add_argument("-o", "--out")
    a = ap.parse_args()

    clips = load_clips(a.shoot)
    cid = a.photo or a.clip
    if cid not in clips:
        raise SystemExit("no %r in this shoot" % cid)
    src = os.path.join(a.shoot, "raw", clips[cid]["file"])
    im = ImageOps.exif_transpose(Image.open(src)).convert("RGB") if a.photo else best_frame(src, a.t)

    # fill 1280x720, optionally zoomed, centred on the focus point
    scale = max(W / im.width, H / im.height) * a.zoom
    im = im.resize((round(im.width * scale), round(im.height * scale)), Image.LANCZOS)
    x = round((im.width - W) * a.focus_x)
    y = round((im.height - H) * a.focus_y)
    im = im.crop((x, y, x + W, y + H))

    im = ImageEnhance.Color(im).enhance(1.35)
    im = ImageEnhance.Contrast(im).enhance(1.15)
    im = im.filter(ImageFilter.UnsharpMask(radius=2, percent=70))

    text = a.text.strip()
    if text:
        # darken behind the words so they read at phone size
        grad = np.zeros((H, W), dtype=np.float32)
        if a.side == "bottom":
            grad[:] = np.clip((np.arange(H)[:, None] - H * 0.40) / (H * 0.5), 0, 1)
        else:
            ramp = np.clip(1 - np.arange(W)[None, :] / (W * 0.72), 0, 1)
            grad[:] = ramp if a.side == "left" else ramp[:, ::-1]
        shade = Image.fromarray((grad * 190).astype(np.uint8))
        im = Image.composite(Image.new("RGB", (W, H), (0, 0, 0)), im, shade)

        words = text.upper().split()
        accent = {w.upper().strip(".,!?") for w in a.accent.split()}
        box_w = W * (0.90 if a.side == "bottom" else 0.56)
        # largest size at which the text fits in 3 lines or fewer
        for size in range(190, 60, -6):
            f = font(size)
            per = max(4, int(box_w / (size * 0.56)))
            lines = wrap(words, per)
            widest = max(f.getlength(" ".join(l)) for l in lines)
            if len(lines) <= 3 and widest <= box_w and len(lines) * size * 1.02 <= H * 0.86:
                break
        d = ImageDraw.Draw(im)
        lh = size * 1.02
        block = len(lines) * lh
        y0 = (H - block - 40) if a.side == "bottom" else (H - block) / 2
        stroke = max(6, size // 11)
        for i, line in enumerate(lines):
            lw = f.getlength(" ".join(line))
            if a.side == "left":
                x0 = 48
            elif a.side == "right":
                x0 = W - 48 - lw
            else:
                x0 = (W - lw) / 2
            for w in line:
                col = YELLOW if w.strip(".,!?") in accent else (255, 255, 255)
                d.text((x0, y0 + i * lh), w, font=f, fill=col,
                       stroke_width=stroke, stroke_fill=(0, 0, 0))
                x0 += f.getlength(w + " ")

    out = a.out or os.path.join(a.shoot, "out", "thumb.jpg")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    im.save(out, quality=92)
    print(out)


if __name__ == "__main__":
    main()
