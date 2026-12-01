#!/usr/bin/env python3
"""tools/coverage_check.py — Layer 9: SOURCE COVERAGE (every beat is considered).

Lessons held: C10 mine the whole canon chapter · G13 a clean audit is not
coverage · C8 the room is canon too · D3 altered beats are paid.

For every drafted chapter NN there must be canon/SCENE_COVERAGE_NNN.md whose
'## Source inventory' table rows read:
  | Beat | Type | Source | Status | Notes |
  Type    retained · altered · deferred · shown-earlier
  Status  read (the source was read for this beat) · pending read

FAIL  drafted chapter with no coverage file
FAIL  a drafted (non-skeleton) chapter's coverage still has 'pending read' rows
FAIL  an 'altered' beat whose Notes cite no O### / D## row (unpaid change)
FAIL  a coverage row citing a C###/O### that does not exist
WARN  'deferred' beats never later picked up as retained/altered — owed beats listed

Usage: python3 tools/coverage_check.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

TYPES = {"retained", "altered", "deferred", "shown-earlier"}


def inventory(n):
    t = C.read(f"canon/SCENE_COVERAGE_{n:03d}.md")
    if not t:
        return None
    sec = re.search(r"## Source inventory\s*\n(.*?)(?=\n## |\Z)", t, re.S)
    rows = []
    for line in (sec.group(1) if sec else "").splitlines():
        c = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(c) >= 5 and c[1].lower() in TYPES and c[0] not in {"—", "-", ""}:
            rows.append(dict(beat=c[0], type=c[1].lower(), source=c[2], status=c[3].lower(), notes=c[4]))
    return rows


def run():
    rep = C.Report("Layer 9: coverage_check.py (every source beat considered)")
    facts = C.fact_rows()
    deferred, picked = [], set()
    chs = C.chapters(include_skeletons=False)
    for ch in chs:
        inv = inventory(ch.num)
        tag = f"Chapter {ch.num:02d}"
        if inv is None:
            rep.bad(f"{tag}: no canon/SCENE_COVERAGE_{ch.num:03d}.md (G13)")
            continue
        if not inv:
            rep.bad(f"{tag}: coverage inventory is empty — mine the whole source chapter (C10)")
        for r in inv:
            if "pending" in r["status"]:
                rep.bad(f"{tag}: beat '{r['beat'][:50]}' still 'pending read' — read the source before writing (C1)")
            if r["type"] == "altered" and not re.search(r"\b(O\d{3}|D\d+)\b", r["notes"]):
                rep.bad(f"{tag}: altered beat '{r['beat'][:50]}' cites no O###/D## — an unpaid change (D3)")
            for cid in re.findall(r"\b[CO]\d{3}\b", r["source"] + " " + r["notes"]):
                if cid not in facts:
                    rep.bad(f"{tag}: coverage cites {cid}, which has no row")
            if r["type"] == "deferred":
                deferred.append((ch.num, r["beat"]))
            if r["type"] in {"retained", "altered"}:
                picked.add(r["beat"].lower())
        if inv:
            rep.ok(f"{tag}: {len(inv)} beats inventoried")
    for n, b in deferred:
        if b.lower() not in picked:
            rep.warn(f"owed beat from Chapter {n:02d}: '{b[:60]}' (deferred, not yet dramatized)")
    if not chs:
        rep.ok("no drafted chapters — template canon/SCENE_COVERAGE_001.md ready")
    return rep


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
