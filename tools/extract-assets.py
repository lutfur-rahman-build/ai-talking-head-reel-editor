#!/usr/bin/env python3
"""Extract the bundled binary assets zip into place.

The GitHub repo ships icons/fonts/sounds/music as a single
*binaries*.zip in the repo root (GitHub web upload limit workaround).
Run this once after downloading/cloning:

    python tools/extract-assets.py

It extracts every file preserving paths (engine/assets/props/...,
engine/assets/sounds/..., fonts, music, banner, preview), with
zip-slip protection, then verifies the key folders exist.
Safe to run again; existing files are overwritten with the zip copy.
"""
import glob
import os
import sys
import zipfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def find_zip():
    cands = sorted(glob.glob(os.path.join(ROOT, "*binaries*.zip")))
    return cands[-1] if cands else None


def main():
    zpath = find_zip()
    if not zpath:
        # Already extracted?
        if os.path.isdir(os.path.join(ROOT, "engine", "assets", "props")):
            print("No binaries zip found, but assets already in place. OK.")
            return 0
        print("ERROR: no *binaries*.zip in repo root and assets missing.")
        print("Download the full repo ZIP from GitHub and try again.")
        return 1
    print("Extracting:", os.path.basename(zpath))
    root_real = os.path.realpath(ROOT)
    count = 0
    with zipfile.ZipFile(zpath) as z:
        for info in z.infolist():
            name = info.filename
            if name.endswith("/"):
                continue
            dest = os.path.realpath(os.path.join(ROOT, name))
            if not dest.startswith(root_real + os.sep):
                print("SKIP unsafe path:", name)
                continue
            os.makedirs(os.path.dirname(dest), exist_ok=True)
            with z.open(info) as src, open(dest, "wb") as out:
                while True:
                    chunk = src.read(1 << 20)
                    if not chunk:
                        break
                    out.write(chunk)
            count += 1
    print(f"Extracted {count} files.")
    checks = {
        "props (3D icons)": ("engine/assets/props", ".webp"),
        "sounds": ("engine/assets/sounds", ".ogg"),
        "sfx": ("engine/assets/sfx", ".ogg"),
        "music": ("engine/assets/music", ".ogg"),
        "fonts": ("engine/assets/fonts", ".ttf"),
    }
    ok = True
    for label, (rel, ext) in checks.items():
        d = os.path.join(ROOT, rel)
        n = len([f for f in os.listdir(d) if f.endswith(ext)]) if os.path.isdir(d) else 0
        print(f"  {label}: {n} files")
        if n == 0:
            ok = False
    if not ok:
        print("ERROR: some asset folders are empty after extract.")
        return 1
    print("Assets ready. You can now run the skill.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
