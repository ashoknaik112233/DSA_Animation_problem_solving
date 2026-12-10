#!/usr/bin/env python3
"""Validate content folders: every level must pass its cases within the
animation budget, and meta/answer files must be well formed.

    python pipeline/validate.py              # all of content/problems
    python pipeline/validate.py two-sum 3sum # some
"""

from __future__ import annotations

import sys

from common import CONTENT, validate_folder

REQUIRED_HEADINGS = ["## Intuition", "## Brute force idea", "## Better idea", "## Optimal idea", "## Dry run", "## Complexity", "## Common pitfalls", "## Similar problems"]


def main() -> None:
    slugs = sys.argv[1:] or sorted(p.name for p in CONTENT.iterdir() if p.is_dir())
    bad = 0
    for slug in slugs:
        folder = CONTENT / slug
        problems = validate_folder(folder)
        answer = (folder / "answer.md")
        if answer.exists():
            text = answer.read_text(encoding="utf-8")
            pos = [text.find(h) for h in REQUIRED_HEADINGS]
            if -1 in pos:
                problems.append("answer.md missing: " + ", ".join(h for h, p in zip(REQUIRED_HEADINGS, pos) if p == -1))
            elif pos != sorted(pos):
                problems.append("answer.md headings out of order")
        if problems:
            bad += 1
            print(f"✗ {slug}")
            for p in problems:
                print(f"    {p}")
        else:
            print(f"✓ {slug}")
    print(f"\n{len(slugs) - bad}/{len(slugs)} valid")
    sys.exit(1 if bad else 0)


if __name__ == "__main__":
    main()
