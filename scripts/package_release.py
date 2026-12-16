#!/usr/bin/env python3
"""Create a release zip from dist/ (dll + ini + locales)."""

import sys
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DIST = ROOT / "dist"
OUT = ROOT / "dist" / "MOExperience-release.zip"

def main():
    if not (DIST / "MOExperience.dll").is_file():
        print("Missing dist/MOExperience.dll; build first.", file=sys.stderr)
        return 1
    with zipfile.ZipFile(OUT, "w", zipfile.ZIP_DEFLATED) as z:
        z.write(DIST / "MOExperience.dll", "MOExperience.dll")
        if (DIST / "MOExperience.ini").is_file():
            z.write(DIST / "MOExperience.ini", "MOExperience.ini")
        res = DIST / "MOExperienceResources"
        if res.is_dir():
            for f in res.glob("*.ini"):
                z.write(f, f"MOExperienceResources/{f.name}")
    print(f"Wrote {OUT}")
    return 0

if __name__ == "__main__":
    sys.exit(main())
