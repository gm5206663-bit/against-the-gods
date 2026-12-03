#!/usr/bin/env python3
"""tools/label_gate.py — Layer 11: LABELS (author's word · canon · working design are never confused).

Lessons held: K1 every claim carries its authority · K2 a working design is never
called canon or "verified" · B1 the author decides · C2 keep source facts distinct
from authored additions.

Checks
  ROWS     every authored row (O###) has authority USER | WORKING | INFERENCE;
           USER rows cite 'USER-CONFIRMED' (or an OPEN-NN ruling); WORKING rows cite an
           OPEN-NN and are never graded 'verified'; canon rows (C###) carry no authority
  TABLES   every table under foundation/, characters/ and canon/study/ that has a
           'Label' column uses only USER · CANON · WORKING · INFERENCE · OPEN · SARA
           (combinations allowed); a bare chapter number is not an authority
  STAGING  a chapter citing a WORKING row must name that row on its card's STAGING line,
           because authored staging is declared, never smuggled in as fact (gate 16)

A PASS means labels are present and consistent. It does not mean a label is *true*:
whether the author really ruled something is read from the author, not the file (H1).
Usage: python3 tools/label_gate.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

AUTH = {"USER", "WORKING", "INFERENCE"}
# SARA = "decided by Sara where the author said to decide" (characters/README.md § Labels; W-35, W-83).
LABELS = {"USER", "CANON", "WORKING", "INFERENCE", "OPEN", "SARA"}
# W-93: the list named six files, but Label columns stand in every character file and in
# MARRIAGE, TIMELINE and canon/study too. Unchecked, a row labelled only "Chapter 02" and a
# row calling an inference USER had gone unseen. Now every Label table in these folders is read.
TABLE_GLOBS = ["foundation/*.md", "characters/*.md", "canon/study/*.md"]


def table_files():
    return sorted({p.relative_to(C.root()).as_posix() for g in TABLE_GLOBS for p in C.root().glob(g)})


def label_ok(cell):
    words = re.findall(r"[A-Z]{4,}", cell)
    return bool(words) and all(w in LABELS for w in words)


def tables(text):
    """Yield (header_cells, row_cells) for every markdown table row (comments ignored)."""
    text = re.sub(r"<!--.*?-->", "", text, flags=re.S)
    head = None
    for line in text.splitlines():
        s = line.strip()
        if not s.startswith("|"):
            head = None
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if head is None:
            head = cells
            continue
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
            continue
        yield head, cells


def run():
    rep = C.Report("Layer 11: label_gate.py (author · canon · working are never confused)")
    data = C.facts()
    bad = 0
    working = set()
    for r in data.get("authored_facts", []):
        if not isinstance(r, dict) or "id" not in r:
            continue
        rid, auth = r["id"], r.get("authority", "")
        ruling = f"{r.get('ruling', '')} {r.get('note', '')}"
        if auth not in AUTH:
            rep.bad(f"ROWS: {rid} authority '{auth}' not in {sorted(AUTH)}"); bad += 1
            continue
        if auth == "USER" and not re.search(r"USER-CONFIRMED|OPEN-\d\d", ruling):
            rep.bad(f"ROWS: {rid} is USER but cites no USER-CONFIRMED / OPEN-NN ruling"); bad += 1
        if auth == "WORKING":
            working.add(rid)
            if r.get("grade") == "verified":
                rep.bad(f"ROWS: {rid} is a WORKING design graded 'verified' — a working design is never verified (K2)"); bad += 1
            if not re.search(r"OPEN-\d\d", ruling):
                rep.bad(f"ROWS: {rid} is WORKING but names no OPEN-NN where the author can overrule it"); bad += 1
    for r in data.get("facts", []):
        if isinstance(r, dict) and r.get("authority"):
            rep.bad(f"ROWS: canon row {r.get('id')} carries authority '{r['authority']}' — canon rows are canon (K2)"); bad += 1
    if not bad:
        rep.ok(f"ROWS: {len(data.get('authored_facts', []))} authored rows labelled ({len(working)} WORKING)")

    tbad = checked = 0
    for rel in table_files():
        text = C.read(rel)
        if not text:
            continue
        for head, cells in tables(text):
            idx = [i for i, h in enumerate(head) if h.strip().lower() == "label"]
            if not idx or idx[0] >= len(cells):
                continue
            checked += 1
            cell = cells[idx[0]]
            if not label_ok(cell):
                rep.bad(f"TABLES: {rel} row '{cells[0][:40]}' has label '{cell}' — use {'/'.join(sorted(LABELS))}"); tbad += 1
    if not tbad:
        rep.ok(f"TABLES: {checked} labelled rows use the five labels")

    sbad = 0
    for ch in C.chapters(include_skeletons=False):
        staging = ch.card.get("STAGING", "")
        body = ch.prose + ch.footer
        for rid in sorted(set(re.findall(r"\b(O\d{3})\b", body)) & working):
            if rid not in staging:
                rep.bad(f"STAGING: {ch.name} uses WORKING row {rid} but its card STAGING line does not declare it (gate 16)"); sbad += 1
    if not sbad:
        rep.ok("STAGING: every WORKING row used on the page is declared on its card")
    return rep


def main():
    rep = run()
    sys.exit(rep.print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
