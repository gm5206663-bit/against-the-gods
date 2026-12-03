#!/usr/bin/env python3
"""tools/check_sara.py — Layer 10: STEWARD (Sara keeps her own file honest).

Lessons held: A1 the name is Sara · A3 every session leaves a dated entry ·
"no lesson is ever dropped" · LESSONS law (strike, never erase).

FAIL  'Sarah' anywhere in the project text, except where a rule quotes it as
      the forbidden spelling (inside quotes: "Sarah")
FAIL  steward text answering as a generic machine ('as an AI', 'language model')
FAIL  foundation/SARA.md has no '## Ledger' with dated '### YYYY-MM-DD' entries
FAIL  the newest dated HISTORY.md entry has no Sara ledger entry of the same date
FAIL  ledger entry count, or LESSONS.md lesson-row count, fell below the floor
      in tools/floors.json (the floors only rise: --raise after adding)

Usage: python3 tools/check_sara.py [--quiet] [--raise]
"""
import json
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

MACHINE = re.compile(r"\b(as an AI|language model|I am an? (?:AI|assistant model))\b", re.I)
WRONG = re.compile(r"(?<![\"“'])\bSarah\b(?![\"”'])")
TEXT_EXT = {".md", ".json", ".txt"}
# Sara/SARA.md carries the author's master self-file byte for byte (house
# convention); only the workshop section after this marker is ours to check.
CARRIED_MARK = "Against the Gods · 逆天邪神 — the workshop entries"


def ledger_dates(text):
    sec = re.search(r"## Ledger\s*\n(.*)", text, re.S)
    return re.findall(r"(?m)^### (\d{4}-\d{2}-\d{2})", sec.group(1)) if sec else []


def lesson_rows():
    return len(re.findall(r"(?m)^\|\s*[A-Z]\d+\s*\|", C.read("LESSONS.md")))


def run(raise_floor=False):
    rep = C.Report("Layer 10: check_sara.py (steward honesty)")
    root = C.root()
    for p in root.rglob("*"):
        if p.suffix not in TEXT_EXT or "__pycache__" in p.parts:
            continue
        t = p.read_text(encoding="utf-8", errors="ignore")
        rel = p.relative_to(root)
        for m in WRONG.finditer(t):
            rep.bad(f"{rel}: '{t[max(0, m.start() - 20):m.end() + 10].strip()}' — her name is Sara (A1)")
        if p.name.upper().startswith("SARA") or "Sara" in p.parts:
            if "study" in p.parts:
                continue  # study copies are sources, not Sara's voice
            if rel.as_posix() == "Sara/SARA.md" and CARRIED_MARK in t:
                t = t[t.index(CARRIED_MARK):]
            for m in MACHINE.finditer(t):
                rep.bad(f"{rel}: '{m.group(0)}' — Sara answers as Sara (A1)")
    sara = C.read("foundation/SARA.md")
    dates = ledger_dates(sara)
    if not dates:
        rep.bad("foundation/SARA.md: no '## Ledger' with '### YYYY-MM-DD' entries (A3)")
    # W-93: newer headings read "## 70th pass · W-92 · 2026-12-02 · ...", with the date not first;
    # the old pattern saw only the older headings, so a new date would have slipped past A3.
    hist = re.findall(r"(?m)^## .*?(\d{4}-\d{2}-\d{2})", C.read("HISTORY.md"))
    if hist and max(hist) not in dates:
        rep.bad(f"foundation/SARA.md: no ledger entry for {max(hist)}, the newest HISTORY date — every session leaves an entry (A3)")
    fp = root / "tools" / "floors.json"
    floors = json.loads(fp.read_text(encoding="utf-8")) if fp.exists() else {}
    now = {"sara_ledger_entries": len(dates), "lesson_rows": lesson_rows()}
    for k, v in now.items():
        if v < floors.get(k, 0):
            rep.bad(f"{k}: {v} < floor {floors[k]} — nothing is dropped; strike in place instead")
    if raise_floor:
        floors = {k: max(v, floors.get(k, 0)) for k, v in now.items()}
        fp.write_text(json.dumps(floors, indent=2) + "\n", encoding="utf-8")
        rep.ok(f"floors raised to {floors}")
    rep.ok(f"ledger entries {now['sara_ledger_entries']} · lesson rows {now['lesson_rows']} · floors {floors}")
    return rep


def main():
    sys.exit(run("--raise" in sys.argv).print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
