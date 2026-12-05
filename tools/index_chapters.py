#!/usr/bin/env python3
"""tools/index_chapters.py — list chapters with number, status, words, scenes and CANON BASE.

Reads the card (never guesses status from loose words in the text).
Usage: python3 tools/index_chapters.py
"""
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402


def main():
    chs = C.chapters()
    print(f"{'#':>3}  {'status':<11} {'words':>6} {'scenes':>6}  canon base")
    for ch in chs:
        print(f"{ch.num:>3}  {ch.status:<11} {len(C.words(ch.prose)):>6} {len(ch.scenes()):>6}  {ch.card.get('CANON BASE', '—')[:60]}")
    print(f"\n{len(chs)} chapter(s) in {sum(len(c.files) for c in chs)} file(s) · {sum(1 for c in chs if c.status == 'accepted')} accepted")


if __name__ == "__main__":
    main()
