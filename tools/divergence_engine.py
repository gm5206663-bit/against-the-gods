#!/usr/bin/env python3
"""tools/divergence_engine.py — Layer 7: DIVERGENCE (canon is the spine, not the script).

Lessons held: D1 Butterfly Law · D2 butterflies live in the prose ·
D3 every divergence has a paid cause · D5 never force the old result back ·
D8 a break is dead · B1 the author decides.

Ledger: foundation/ADAPTATION_LOG.md, table under '## Ledger':
  | ID | Type | Status | Thread | Opened | Cause | Ruling | Last paid |
  Type   ∈ break · bend · current · storm · object · held
  Status ∈ ACTIVE · HELD · PAID · DEAD

FAIL  a row with an unknown type/status, no cause, or no ruling (OPEN-NN / STORY / author)
FAIL  a chapter carrying the OC with no '### Butterflies shown' line (D2)
FAIL  a butterfly line without 'cause -> effect' shape, or citing a D-row that does not exist
FAIL  a DEAD (break) thread's canon probe re-appearing in later prose as if it happened (D8)
      — probes listed in the Thread cell after 'probe:'
WARN  storm clock: an ACTIVE storm unpaid for more than thresholds.storm_clock_warn chapters
      (a smell, not a verdict — pressure proposes)

B-LEDGER (foundation/BUTTERFLY_EFFECTS.md, when it exists; added W-96 after Chapter 09
replayed canon's sentence over a house whose backing had changed):
FAIL  the ledger's '<!-- SYNC: Chapter NN -->' marker is behind the newest drafted chapter
      (the file says "update after every chapter")
FAIL  a ledger row whose status reads 'owed (Chapter NN' with NN before the newest drafted
      chapter — a ripple created and never carried (BUTTERFLY_EFFECTS §4)
FAIL  a ledger row marked 'owed' that names no 'Chapter NN' deadline
FAIL  a footer butterfly citing a B-row that is not in the ledger
FAIL  a footer (from thresholds.bledger_from on) that cites no B-row at all

Usage: python3 tools/divergence_engine.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

TYPES = {"break", "bend", "current", "storm", "object", "held"}
STATUSES = {"ACTIVE", "HELD", "PAID", "DEAD"}


def ledger():
    t = C.read("foundation/ADAPTATION_LOG.md")
    sec = re.search(r"## Ledger\s*\n(.*?)(?=\n## |\Z)", t, re.S)
    rows = []
    if sec:
        for line in sec.group(1).splitlines():
            if re.match(r"^\|\s*D\d+\s*\|", line):
                c = [x.strip() for x in line.strip().strip("|").split("|")]
                c += [""] * (8 - len(c))
                rows.append(dict(id=c[0], type=c[1].lower(), status=c[2].upper(), thread=c[3],
                                 opened=c[4], cause=c[5], ruling=c[6], paid=c[7]))
    return rows, bool(sec)


def num(s):
    m = re.search(r"\d+", s or "")
    return int(m.group(0)) if m else None


def run():
    rep = C.Report("Layer 7: divergence_engine.py (canon is the spine, not the script)")
    rows, has = ledger()
    if not has:
        rep.bad("foundation/ADAPTATION_LOG.md has no '## Ledger' table")
        return rep
    ids = {r["id"] for r in rows}
    for r in rows:
        if r["type"] not in TYPES:
            rep.bad(f"{r['id']}: type '{r['type']}' not in {sorted(TYPES)}")
        if r["status"] not in STATUSES:
            rep.bad(f"{r['id']}: status '{r['status']}' not in {sorted(STATUSES)}")
        if len(r["cause"]) < 6:
            rep.bad(f"{r['id']}: no cause — a divergence without a paid cause is invention (D3)")
        if not re.search(r"OPEN-\d\d|STORY|author", r["ruling"], re.I):
            rep.bad(f"{r['id']}: no ruling — the author decides divergences (B1)")
    chs = C.chapters(include_skeletons=False)
    newest = chs[-1].num if chs else 0
    for ch in chs:
        tag = f"Chapter {ch.num:02d}"
        bl = ch.butterflies()
        if ch.card.get("OC PRESENT", "").lower().startswith("yes") and not bl:
            rep.bad(f"{tag}: OC on the page but no butterfly shown — replaying canon with him in the corner is forcing canon (D1, D2)")
        for b in bl:
            if "->" not in b and "→" not in b:
                rep.bad(f"{tag}: butterfly line lacks 'cause -> effect': {b.strip()[:70]}")
            for d in re.findall(r"\bD\d+\b", b):
                if d not in ids:
                    rep.bad(f"{tag}: butterfly cites {d}, not in the ledger")
    for r in rows:
        if r["status"] == "DEAD":
            for probe in re.findall(r"probe:\s*([^;|]+)", r["thread"]):
                start = num(r["opened"]) or 0
                for ch in chs:
                    if ch.num > start and probe.strip().lower() in ch.prose.lower():
                        rep.bad(f"Chapter {ch.num:02d}: '{probe.strip()}' re-appears after {r['id']} killed it — never resurrect a break (D8)")
        if r["type"] == "storm" and r["status"] == "ACTIVE":
            last = num(r["paid"]) or num(r["opened"]) or 0
            lim = C.config().get("thresholds", {}).get("storm_clock_warn", 4)
            if newest - last > lim:
                rep.warn(f"{r['id']}: storm unpaid {newest - last} chapters — pay it or HOLD it knowingly")
    bledger(rep, chs, newest)
    rep.ok(f"ledger: {len(rows)} rows · {sum(1 for r in rows if r['status'] == 'ACTIVE')} active · {sum(1 for r in rows if r['status'] == 'HELD')} held · {sum(1 for r in rows if r['status'] == 'DEAD')} dead")
    return rep


def bledger(rep, chs, newest):
    t = C.read("foundation/BUTTERFLY_EFFECTS.md")
    if not t:
        return
    marks = [int(x) for x in re.findall(r"<!--\s*SYNC:\s*Chapter\s*(\d+)", t)]
    if not marks or max(marks) < newest:
        rep.bad(f"BUTTERFLY_EFFECTS.md: SYNC marker at Chapter {max(marks) if marks else 0:02d}, newest drafted is Chapter {newest:02d} — update the ripples after every chapter")
    bids = {}
    for line in t.splitlines():
        m = re.match(r"^\|\s*(B-\d+)\s*\|", line)
        if m:
            bids[m.group(1)] = [x.strip() for x in line.strip().strip("|").split("|")][-1]
    for bid, status in bids.items():
        low = status.lower()
        if "owed" in low:
            dl = [int(x) for x in re.findall(r"owed[^;]*?\(Chapter\s*(\d+)", status, re.I)]
            if not dl:
                rep.bad(f"{bid}: marked owed with no 'owed (Chapter NN' deadline")
            elif min(dl) < newest:
                rep.bad(f"{bid}: owed (Chapter {min(dl):02d}) but Chapter {newest:02d} is drafted — a ripple created and never carried")
    start = C.config().get("thresholds", {}).get("bledger_from", 9999)
    for ch in chs:
        cited = set()
        for b in ch.butterflies():
            cited |= set(re.findall(r"\bB-\d+\b", b))
        for bid in sorted(cited - set(bids)):
            rep.bad(f"Chapter {ch.num:02d}: butterfly cites {bid}, not in BUTTERFLY_EFFECTS.md")
        if ch.num >= start and not cited:
            rep.bad(f"Chapter {ch.num:02d}: footer cites no B-row — carry the ripples by name (BUTTERFLY_EFFECTS §4)")
    rep.ok(f"B-ledger: {len(bids)} rows")


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
