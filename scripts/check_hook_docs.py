#!/usr/bin/env python3
"""Check that every SYHOOK in src/core/SyringeHooks.cpp is documented in
docs/HookAddresses.md. Fails (exit 1) on any undocumented hook."""

import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "src" / "core" / "SyringeHooks.cpp"
DOC = ROOT / "docs" / "HookAddresses.md"

HOOK_RE = re.compile(r'SYHOOK\((0x[0-9A-Fa-f]+)u,\s*(\d+)u,\s*"([^"]+)"\)')


def source_hooks():
    text = SOURCE.read_text(encoding="utf-8")
    return {(m.group(3), m.group(1).lower()) for m in HOOK_RE.finditer(text)}


def doc_hooks():
    text = DOC.read_text(encoding="utf-8")
    result = set()
    for line in text.splitlines():
        if not line.strip().startswith("|") or "---" in line:
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        name = cells[1].strip("`").strip()
        addr = cells[2].strip().strip("`").lower()
        if name and addr.startswith("0x"):
            result.add((name, addr))
    return result


def main():
    src = source_hooks()
    doc = doc_hooks()
    missing = sorted(src - doc)
    if missing:
        print("Undocumented hooks (present in SyringeHooks.cpp but missing from HookAddresses.md):")
        for name, addr in missing:
            print(f"  {name} {addr}")
        return 1
    print(f"OK: all {len(src)} hooks documented in HookAddresses.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
