#!/usr/bin/env python3
"""Generate dist/SBOM.txt listing build toolchain and linked libraries."""

import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "dist" / "SBOM.txt"

def main():
    lines = ["MO_ExperienceEnhancements SBOM", ""]
    # compiler
    try:
        r = subprocess.run(["g++", "--version"], capture_output=True, text=True)
        lines.append("Compiler: " + r.stdout.splitlines()[0] if r.stdout else "g++ (unknown)")
    except FileNotFoundError:
        lines.append("Compiler: g++ (not found)")
    lines.append("")
    lines.append("Linked libraries: kernel32, user32, gdi32, imm32, ole32, gcc")
    lines.append("Runtime: Windows (gamemd.exe host)")
    lines.append("Architecture: i686 (32-bit)")
    lines.append("")
    lines.append("Source files: see obj/sources.txt")
    OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(f"Wrote {OUT}")

if __name__ == "__main__":
    sys.exit(main())
