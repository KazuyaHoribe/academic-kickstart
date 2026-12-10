#!/usr/bin/env python3
"""Check that files differ from <git_rev> only in HTML markup, and that <strong> tags balance per <li>.

Usage: check_text_unchanged.py <git_rev> <file>...
"""
import re
import subprocess
import sys


def visible_text(s: str) -> str:
    return re.sub(r"\s+", "", re.sub(r"<[^>]+>", "", s))


def main() -> int:
    rev, files = sys.argv[1], sys.argv[2:]
    bad = 0
    for f in files:
        old = subprocess.run(["git", "show", f"{rev}:{f}"], capture_output=True, text=True, check=True).stdout
        new = open(f, encoding="utf-8").read()
        if visible_text(old) != visible_text(new):
            print(f"TEXT CHANGED: {f}")
            bad += 1
        for li in re.findall(r"<li>(.*?)</li>", new, re.S):
            if li.count("<strong>") != li.count("</strong>"):
                print(f"UNBALANCED <strong> in {f}: {visible_text(li)[:60]}")
                bad += 1
    print("OK" if not bad else f"{bad} problem(s)")
    return 1 if bad else 0


if __name__ == "__main__":
    sys.exit(main())
