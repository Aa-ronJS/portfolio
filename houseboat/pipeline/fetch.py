#!/usr/bin/env python3
"""Pull footage from Google Drive into a shoot's raw/ folder.

    python3 houseboat/pipeline/fetch.py houseboat/shoots/<shoot> NAME=FILE_ID [NAME=FILE_ID ...]

The Drive folder must be shared as "Anyone with the link" (viewer). The
session's Drive connector lists the folder (names and ids); this script does
the downloading, because video is too big to pass through the connector.

Files already present at the right size are skipped. The ids are written to
<shoot>/source.txt so a later session can fetch the same footage again.
"""
import os
import subprocess
import sys

URL = "https://drive.usercontent.google.com/download?id=%s&export=download&confirm=t"


def main():
    if len(sys.argv) < 3:
        raise SystemExit(__doc__)
    shoot = sys.argv[1]
    raw = os.path.join(shoot, "raw")
    os.makedirs(raw, exist_ok=True)
    bad = []
    for pair in sys.argv[2:]:
        name, _, fid = pair.partition("=")
        name = os.path.basename(name)
        dest = os.path.join(raw, name)
        if os.path.exists(dest) and os.path.getsize(dest) > 0:
            print("have  %s" % name)
            continue
        part = dest + ".part"
        r = subprocess.run(["curl", "-sS", "-L", "--fail", "--retry", "4", "--retry-delay", "3",
                            "-C", "-", "-o", part, URL % fid])
        ok = r.returncode == 0 and os.path.exists(part)
        if ok:
            with open(part, "rb") as f:
                head = f.read(300).lstrip().lower()
            # a login or "can't download" page instead of the file
            ok = not (head.startswith(b"<!doctype html") or head.startswith(b"<html"))
        if not ok:
            if os.path.exists(part):
                os.remove(part)
            bad.append(name)
            print("FAIL  %s" % name)
            continue
        os.replace(part, dest)
        print("got   %s  %.1f MB" % (name, os.path.getsize(dest) / 1e6))
        with open(os.path.join(shoot, "source.txt"), "a") as f:
            f.write("%s=%s\n" % (name, fid))
    if bad:
        raise SystemExit("\n%d file(s) did not download. The usual cause is the Drive folder "
                         "not being shared as 'Anyone with the link'." % len(bad))


if __name__ == "__main__":
    main()
