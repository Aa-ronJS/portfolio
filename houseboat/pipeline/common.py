"""Shared helpers for the houseboat video pipeline."""
import json
import os
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
FONTS_DIR = os.path.join(os.path.dirname(ROOT), "animation-pipeline", "fonts")
FONT_FILE = os.path.join(FONTS_DIR, "satoshi-var.ttf")
FONT_NAME = "Satoshi Variable"

VIDEO_EXT = {".mp4", ".mov", ".m4v", ".mts", ".mkv", ".avi", ".webm", ".3gp"}
AUDIO_EXT = {".m4a", ".mp3", ".wav", ".aac", ".ogg", ".flac"}
IMAGE_EXT = {".jpg", ".jpeg", ".png", ".heic", ".webp"}

HDR_TRANSFERS = {"arib-std-b67", "smpte2084"}


def run(cmd, quiet=True):
    """Run a command; on failure show the tail of stderr and stop."""
    p = subprocess.run(cmd, stdout=subprocess.PIPE, stderr=subprocess.PIPE)
    if p.returncode != 0:
        sys.stderr.write("\nFAILED: %s\n%s\n" % (" ".join(map(str, cmd))[:2000],
                                                 p.stderr.decode("utf8", "replace")[-3000:]))
        raise SystemExit(1)
    return p.stdout


def ffmpeg(args):
    return run(["ffmpeg", "-hide_banner", "-loglevel", "error", "-y"] + list(args))


def probe(path):
    """Return the facts the pipeline needs about one media file."""
    raw = run(["ffprobe", "-v", "error", "-print_format", "json",
               "-show_format", "-show_streams", path])
    d = json.loads(raw)
    out = {"path": path, "duration": float(d.get("format", {}).get("duration", 0) or 0),
           "has_video": False, "has_audio": False, "hdr": False,
           "created": d.get("format", {}).get("tags", {}).get("creation_time", "")}
    for s in d.get("streams", []):
        if s.get("codec_type") == "video" and not out["has_video"]:
            if s.get("disposition", {}).get("attached_pic"):
                continue
            w, h = int(s["width"]), int(s["height"])
            rot = 0
            for sd in s.get("side_data_list", []):
                if "rotation" in sd:
                    rot = int(sd["rotation"])
            if "rotate" in s.get("tags", {}):
                rot = int(s["tags"]["rotate"])
            if abs(rot) % 180 == 90:
                w, h = h, w
            num, den = (s.get("avg_frame_rate") or "30/1").split("/")
            fps = float(num) / float(den) if float(den) else 30.0
            out.update(has_video=True, width=w, height=h, fps=round(fps, 2),
                       hdr=s.get("color_transfer") in HDR_TRANSFERS)
        elif s.get("codec_type") == "audio":
            out["has_audio"] = True
    return out


def sdr_filters(info):
    """Filters that turn phone HDR (HLG / PQ) into normal-looking SDR.

    Without this an iPhone clip comes out grey and washed.
    """
    if not info.get("hdr"):
        return []
    return ["zscale=t=linear:npl=100", "format=gbrpf32le", "zscale=p=bt709",
            "tonemap=tonemap=hable:desat=0", "zscale=t=bt709:m=bt709:r=tv",
            "format=yuv420p"]


def kind_of(path):
    ext = os.path.splitext(path)[1].lower()
    if ext in VIDEO_EXT:
        return "video"
    if ext in AUDIO_EXT:
        return "audio"
    if ext in IMAGE_EXT:
        return "image"
    return None


def fmt_t(t):
    m, s = divmod(max(0.0, t), 60)
    return "%d:%04.1f" % (int(m), s)


def load_clips(shoot):
    p = os.path.join(shoot, "log", "clips.json")
    if not os.path.exists(p):
        raise SystemExit("No log yet. Run: python3 houseboat/pipeline/log.py %s" % shoot)
    with open(p) as f:
        return json.load(f)


def load_words(shoot, cid):
    p = os.path.join(shoot, "log", cid + ".json")
    if not os.path.exists(p):
        return []
    with open(p) as f:
        return json.load(f).get("words", [])
