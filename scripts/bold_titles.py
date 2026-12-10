#!/usr/bin/env python3
"""Wrap the first quoted title in each <li> with <strong>, leaving quote marks outside the tag.

Usage: bold_titles.py <file>...
Quotes recognised: "...", “...” (or “...”” typos), 「...」. Entries already bold are skipped.
"""
import re
import sys

OPEN = '"“「'
CLOSE = {'"': '"”', '“': '”"', '「': '」'}


def bold_li(li: str) -> str:
    """Bold the first quoted title found in visible text (tags masked so URLs never match)."""
    if "<strong>" in li:
        return li
    masked = re.sub(r"<[^>]+>", lambda m: "\0" * len(m.group(0)), li)
    for i, ch in enumerate(masked):
        if ch not in OPEN:
            continue
        stop = masked.find("\0", i)  # title must not cross a tag
        stop = len(masked) if stop == -1 else stop
        seg = masked[i + 1:stop]
        # 「…」 may nest, so take the last closer; ASCII/curly quotes take the first closer.
        idx = max(seg.rfind(c) for c in CLOSE[ch]) if ch == "「" else min(
            (p for p in (seg.find(c) for c in CLOSE[ch]) if p != -1), default=-1)
        if idx <= 0:
            continue
        a, b = i + 1, i + 1 + idx
        return li[:a] + "<strong>" + li[a:b] + "</strong>" + li[b:]
    return li


def main() -> None:
    for f in sys.argv[1:]:
        s = open(f, encoding="utf-8").read()
        def repl(m):
            new = bold_li(m.group(1))
            if new == m.group(1):
                print(f"no title bolded in {f}: {re.sub(r'<[^>]+>', '', m.group(1)).strip()[:70]}")
            return f"<li>{new}</li>"
        s = re.sub(r"<li>(.*?)</li>", repl, s, flags=re.S)
        open(f, "w", encoding="utf-8").write(s)


if __name__ == "__main__":
    main()
