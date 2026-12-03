#!/usr/bin/env python3
"""tools/accept.py — record the AUTHOR's acceptance of a chapter.

Run ONLY when the author has explicitly accepted the chapter in words
(LESSONS G8: uploading is not acceptance; unaccepted is not accepted).
Records the body hash in chapters/ACCEPTED.json so check.py can protect the
accepted text from silent edits. Revisions to an accepted chapter need a
REVISION_*.md record that names the chapter and carries the first 12
characters of the new body hash (check.py prints it; W-93, L55).

Usage: python3 tools/accept.py Chapter_01.md --said "<the author's words, quoted>"
"""
import datetime
import json
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402
from check import body_hash  # noqa: E402


def main():
    args = sys.argv[1:]
    if len(args) < 3 or args[1] != "--said" or not args[2].strip():
        print(__doc__)
        sys.exit(2)
    name = args[0]
    ch = next((c for c in C.chapters() if c.name == name), None)
    if ch is None:
        print(f"no such chapter: {name}")
        sys.exit(2)
    if ch.status != "accepted":
        print(f"{name}: set the card STATUS to 'accepted' first, then record it here.")
        sys.exit(2)
    path = C.root() / "chapters" / "ACCEPTED.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    data[name] = {"sha256": body_hash(ch), "date": datetime.date.today().isoformat(), "author_said": args[2]}
    path.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Recorded acceptance of {name}. Now update HISTORY, STATUS and reseal.")


if __name__ == "__main__":
    main()
