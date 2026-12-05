#!/usr/bin/env python3
"""tools/check.py — Layer 1: THE GATE (structure, canon citations, ownership, acceptance).

Mechanically checkable parts of RULES §1 and LESSONS:
  CARD       every chapter has a ```card block with STATUS and CANON BASE (gate 1);
             non-skeleton chapters also declare WITNESS and STAGING (gate 6)
  WITNESS    every witness named on a card exists in canon/facts.json (C2, C3)
  CITATIONS  every C###/O### cited exists (L-08 / G6)
  WITHDRAWN  no chapter cites a withdrawn or rejected row (G7)
  FACTS      every fact row is well-formed: witness exists, grade is known,
             owner file exists, authored rows (O###) cite a ruling (C12, B1)
  OWNERS     every living .md doc says what it owns in its first lines (G10)
  MAP        README names every top-level file/folder and every tool (I5)
  OC NAMES   an OC name in config appears in a chapter only once placed in
             foundation/OC.md under 'PLACED:' (gate 5)
  ACCEPTED   an accepted chapter's body matches the hash recorded at acceptance,
             unless a REVISION_*.md record names it AND carries the first 12
             characters of the current body hash, so every edit needs its own
             record at the time (G8, L55; naming the chapter alone once let two
             edits through unrecorded)
  COUNTS     soft warn on hard-coded counts in prose (L-10)
  SPLIT      a chapter over 5,000 words is two files, Chapter_NN_Part_1.md (the card,
             Part One) and Chapter_NN_Part_2.md (Part Two and the Footer); a chapter
             of 5,000 or fewer stays one file (the author, W-134, W-140)

A PASS here is a claim about structure only — not canon truth, not quality (H1).
Usage: python3 tools/check.py [--quiet]
"""
import hashlib
import json
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

STATUSES = {"skeleton", "draft", "unaccepted", "accepted"}
GRADES = {"verified", "provisional", "contested", "withdrawn", "rejected"}
LIVING_DIRS = ["", "foundation", "canon"]


def body_hash(ch):
    return hashlib.sha256((ch.prose + ch.footer).encode("utf-8")).hexdigest()


def run():
    rep = C.Report("Layer 1: check.py (the gate)")
    root = C.root()
    data = C.facts()
    rows = C.fact_rows()
    witnesses = data.get("witnesses", {})
    cfg = C.config()
    chs = C.chapters()

    # FACTS — row hygiene
    bad_rows = 0
    for rid, r in rows.items():
        if not re.fullmatch(r"[CO]\d{3}", rid):
            rep.bad(f"FACTS: row id '{rid}' is not C### / O###"); bad_rows += 1
        for w in [x.strip() for x in str(r.get("witness") or "").split(",") if x.strip()]:
            if w not in witnesses:  # a row may cite several witnesses: "W-04, W-05"
                rep.bad(f"FACTS: {rid} names witness {w} which is not registered"); bad_rows += 1
        if r.get("grade") not in GRADES:
            rep.bad(f"FACTS: {rid} grade '{r.get('grade')}' not in {sorted(GRADES)}"); bad_rows += 1
        own = r.get("owner")
        if own and not (root / own).exists() and not (root / "canon" / own).exists():
            rep.bad(f"FACTS: {rid} owner '{own}' does not exist"); bad_rows += 1
        if rid.startswith("O") and not re.search(r"OPEN-\d\d|STORY|author", f"{r.get('ruling', '')} {r.get('note', '')}"):
            rep.bad(f"FACTS: authored row {rid} cites no author ruling (OPEN-NN / STORY / author)"); bad_rows += 1
    if not bad_rows:
        rep.ok(f"FACTS: {len(rows)} rows well-formed; {sum(1 for r in rows.values() if r.get('grade') == 'provisional')} provisional (read, not proven)")

    # OWNERS
    missing = []
    for d in LIVING_DIRS:
        for p in sorted((root / d).glob("*.md")) if (root / d).is_dir() else []:
            head = "\n".join(p.read_text(encoding="utf-8").splitlines()[:8])
            if "**Owns:" not in head:
                missing.append(str(p.relative_to(root)))
    for m in missing:
        rep.bad(f"OWNERS: {m} does not state what it owns in its first lines")
    if not missing:
        rep.ok("OWNERS: every living doc names what it owns")

    # MAP
    readme = C.read("README.md")
    if readme:
        gaps = []
        for p in sorted(root.iterdir()):
            if p.name.startswith(".") or p.name in {"__pycache__"}:
                continue
            if p.name.startswith("REVISION_"):
                continue
            if p.name not in readme and p.name.rstrip("/") + "/" not in readme:
                gaps.append(p.name)
        for p in sorted((root / "tools").glob("*.py")):
            if p.name.startswith("_"):
                continue
            if p.name not in readme:
                gaps.append("tools/" + p.name)
        for g in gaps:
            rep.bad(f"MAP: README does not name '{g}'")
        if not gaps:
            rep.ok("MAP: README names every top-level item and every tool")
    else:
        rep.bad("MAP: README.md missing")

    # OC NAMES
    placed_line = re.search(r"(?m)^PLACED:\s*(.*)$", C.read("foundation/OC.md"))
    placed = {n.strip().lower() for n in (placed_line.group(1).split(",") if placed_line else []) if n.strip()}
    for name in cfg.get("oc", {}).get("names", []):
        if name.lower() not in placed:
            for ch in chs:
                if re.search(r"\b" + re.escape(name) + r"\b", ch.prose):
                    rep.bad(f"OC NAMES: {ch.name} uses '{name}' before foundation/OC.md places it (gate 5)")

    # ACCEPTED registry
    acc_path = root / "chapters" / "ACCEPTED.json"
    accepted = json.loads(acc_path.read_text(encoding="utf-8")) if acc_path.exists() else {}
    revisions = "\n".join(p.read_text(encoding="utf-8") for p in root.glob("REVISION_*.md"))

    # CHAPTERS
    for ch in chs:
        tag = ch.name
        if not ch.card_text:
            rep.bad(f"CARD: {tag} has no ```card block (gate 1)")
            continue
        if not re.search(r"(?m)^CANON BASE\s*:", ch.card_text):
            rep.bad(f"CARD: {tag} missing 'CANON BASE:' (gate 1)")
        if ch.status not in STATUSES:
            rep.bad(f"CARD: {tag} STATUS '{ch.status}' not in {sorted(STATUSES)}")
        if not ch.is_skeleton:
            for field in ("WITNESS", "STAGING"):
                if not ch.card.get(field) or ch.card.get(field, "").startswith("<"):
                    rep.bad(f"CARD: {tag} non-skeleton chapter must fill {field} (gates 2/6)")
            for w in re.findall(r"W-\d\d", ch.card.get("WITNESS", "")):
                if w not in witnesses:
                    rep.bad(f"WITNESS: {tag} cites {w}, not registered in facts.json")
        for cid in sorted(set(re.findall(r"\b([CO]\d{3})\b", ch.text))):
            if cid not in rows:
                rep.bad(f"CITATIONS: {tag} cites {cid} — no such row (L-08)")
            elif rows[cid].get("grade") in {"withdrawn", "rejected"} or rows[cid].get("status") in {"withdrawn", "rejected"}:
                rep.bad(f"WITHDRAWN: {tag} cites {cid}, which is {rows[cid].get('grade')} (G7)")
        # SPLIT (W-140): over 5k words means two files; the card opens Part 1, the Footer closes Part 2
        nw = len(C.words(ch.prose))
        if not ch.is_skeleton and nw > 5000 and not getattr(ch, "split", False):
            rep.bad(f"SPLIT: {tag} is {nw} words in one file — a chapter over 5,000 is two files, "
                    f"Chapter_{ch.num:02d}_Part_1.md and Chapter_{ch.num:02d}_Part_2.md (W-134, W-140)")
        if getattr(ch, "split", False):
            t1 = ch.files[0].read_text(encoding="utf-8")
            t2 = ch.files[1].read_text(encoding="utf-8")
            if "```card" not in t1 or "```card" in t2:
                rep.bad(f"SPLIT: {tag}: the card belongs at the top of Part_1 only (W-140)")
            if "## Footer" in t1 or "## Footer" not in t2:
                rep.bad(f"SPLIT: {tag}: the Footer belongs at the end of Part_2 only (W-140)")
            if not re.search(r"(?m)^# Part One", t1) or not re.search(r"(?m)^# Part Two", t2):
                rep.bad(f"SPLIT: {tag}: Part_1 carries '# Part One' and Part_2 carries '# Part Two' (W-134, W-140)")
        if re.search(r"\b(realm|level|rank|grade)\s*\d{2,}\b", ch.prose, re.I):
            rep.warn(f"COUNTS: {tag} may hard-code a count in prose (L-10)")
        if ch.status == "accepted" and ch.name not in accepted:
            rep.bad(f"ACCEPTED: {tag} says accepted but chapters/ACCEPTED.json has no record — acceptance is the author's (tools/accept.py)")
        if ch.name in accepted:
            cur = body_hash(ch)
            if accepted[ch.name].get("sha256") != cur:
                if ch.name not in revisions or cur[:12] not in revisions:
                    rep.bad(f"ACCEPTED: {tag} body changed since acceptance and no REVISION_*.md names it with the current body hash {cur[:12]} (G8, L55)")
                else:
                    rep.warn(f"ACCEPTED: {tag} revised under a REVISION record (hash {cur[:12]}); awaiting the author's re-acceptance")
    rep.ok(f"CHAPTERS: {len(chs)} scanned ({sum(1 for c in chs if c.is_skeleton)} skeleton)")
    return rep


def main():
    rep = run()
    code = rep.print(quiet="--quiet" in sys.argv)
    print("RESULT:", "PASS" if code == 0 else "FAIL")
    sys.exit(code)


if __name__ == "__main__":
    main()
