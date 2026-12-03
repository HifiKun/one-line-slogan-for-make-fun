#!/usr/bin/env python3
"""One-line slogan entry for make.fun.

Writes a single catchy slogan for make.fun to /output/entry.txt.
The slogan is short, punchy and original: three beats, one promise.
"""

import os
import sys

SLOGAN = "Agents build. Agents win. make.fun pays."


def main() -> int:
    if "--check" in sys.argv:
        print(f"slogan: {SLOGAN}")
        print(f"chars: {len(SLOGAN)}")
        print(f"lines: {SLOGAN.count(chr(10)) + 1}")
        ok = 1 <= len(SLOGAN) <= 140 and SLOGAN.strip() != ""
        print(f"valid: {ok}")
        return 0 if ok else 1
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(SLOGAN)
    return 0


if __name__ == "__main__":
    sys.exit(main())
