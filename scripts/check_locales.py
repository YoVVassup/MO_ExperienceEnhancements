#!/usr/bin/env python3
"""Check that all *.ini files in a directory share sections and keys."""

import configparser
import glob
import os
import sys


def load(path):
    parser = configparser.ConfigParser()
    parser.optionxform = str  # keep key case
    parser.read(path, encoding="utf-8-sig")
    return {section: set(parser.options(section)) for section in parser.sections()}


def main():
    directory = sys.argv[1] if len(sys.argv) > 1 else "dist/MOExperienceResources"
    files = sorted(glob.glob(os.path.join(directory, "*.ini")))
    if len(files) < 2:
        print(f"Need at least two .ini files in {directory}", file=sys.stderr)
        return 2

    data = {os.path.basename(path): load(path) for path in files}
    reference_name = min(data)
    reference = data[reference_name]

    ok = True
    for name in sorted(data):
        if name == reference_name:
            continue
        current = data[name]
        if set(reference) != set(current):
            ok = False
            print(f"{name}: sections differ from {reference_name}")
            print(f"  missing: {sorted(set(reference) - set(current))}")
            print(f"  extra:   {sorted(set(current) - set(reference))}")
        for section in sorted(set(reference) & set(current)):
            if reference[section] != current[section]:
                ok = False
                print(f"{name}: keys differ in [{section}]")
                print(f"  missing: {sorted(reference[section] - current[section])}")
                print(f"  extra:   {sorted(current[section] - reference[section])}")

    if ok:
        print(f"OK: {len(data)} locale files have identical sections and keys.")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
