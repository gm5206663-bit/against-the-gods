#!/usr/bin/env python3
"""tools/technique_ledger.py — Layer 13: TECHNIQUES (no ability is just a name; no invented ranks).

Lessons held: K7 classify every ability (type, origin, grade-or-none, mastery,
execution, cost, growth) · K8 realm is not combat strength · K9 unsupported exact
attack ranks are withdrawn · E-rules: no immunity, no automatic victory, no nerf.

Ledger: foundation/TECHNIQUES.md, table under '## Ledger':
  | Technique | Type | Origin | Label | Grade | Mastery | Current execution |
  | Requirements & cost | Growth path | Row |

Checks
  ROWS       every cell filled ('—' allowed only in Row); Grade either contains
             'no canon grade stated', names a Profound Artifact grade, or is
             'AU-defined:' with an O-row; Mastery uses a defined word; the Row cell's
             ids exist in canon/facts.json
  SKILLS     every tools/config.json skill has a ledger row (a skill on the page must
             be classified first)
  RANKS      no '<Realm> Profound (level) N attack/strike/technique' equivalence, in
             the ledger or in drafted prose: the withdrawn precision (K9)

Usage: python3 tools/technique_ledger.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

COLS = ["technique", "type", "origin", "label", "grade", "mastery", "current execution", "requirements & cost", "growth path", "row"]
MASTERY = re.compile(r"\b(unpractised|unpracticed|comprehended|initial|minor|great|complete|passed|tier [1-7]|weapon)\b", re.I)
GRADE_OK = re.compile(r"no canon grade stated|Profound Artifact|AU-defined:\s*O\d{3}", re.I)
RANK = re.compile(r"\b(Elementary|Nascent|True|Spirit|Earth|Sky|Emperor|Tyrant|King|Sovereign)\s+Profound(?:\s+Realm)?\s*(?:level\s*)?\d+(?:\s*[-–]\s*\d+)?\s+(attack|strike|technique|skill|level attack)\b", re.I)


def ledger():
    t = re.sub(r"<!--.*?-->", "", C.read("foundation/TECHNIQUES.md"), flags=re.S)
    sec = re.search(r"## Ledger\s*\n(.*?)(?=\n## |\Z)", t, re.S)
    if not sec:
        return None, ""
    rows, head = [], None
    for line in sec.group(1).splitlines():
        s = line.strip()
        if not s.startswith("|"):
            continue
        cells = [c.strip() for c in s.strip("|").split("|")]
        if head is None:
            head = [c.lower() for c in cells]
            continue
        if all(re.fullmatch(r":?-{3,}:?", c) for c in cells if c):
            continue
        cells += [""] * (len(COLS) - len(cells))
        rows.append(dict(zip(COLS, cells)))
    return rows, sec.group(1)


def run():
    rep = C.Report("Layer 13: technique_ledger.py (no ability is just a name)")
    rows, raw = ledger()
    if rows is None:
        rep.bad("foundation/TECHNIQUES.md has no '## Ledger' table")
        return rep
    facts = C.fact_rows()
    bad = 0
    for r in rows:
        name = r["technique"] or "(unnamed)"
        for col in COLS:
            v = r.get(col, "").strip()
            if col == "row":
                continue
            if not v or v in {"—", "-", "?", "TBD"}:
                rep.bad(f"ROWS: '{name}' has no {col} (K7)"); bad += 1
        if r["grade"] and not GRADE_OK.search(r["grade"]):
            rep.bad(f"ROWS: '{name}' grade '{r['grade'][:40]}' — write 'no canon grade stated', an artifact grade, or 'AU-defined: O###' (K7)"); bad += 1
        if r["mastery"] and not MASTERY.search(r["mastery"]):
            rep.bad(f"ROWS: '{name}' mastery '{r['mastery'][:40]}' uses no defined mastery word"); bad += 1
        for rid in re.findall(r"\b[CO]\d{3}\b", r.get("row", "")):
            if rid not in facts:
                rep.bad(f"ROWS: '{name}' cites {rid}, which has no fact row"); bad += 1
    if not bad:
        rep.ok(f"ROWS: {len(rows)} techniques fully classified")

    names = {r["technique"].lower() for r in rows}
    sk_bad = 0
    for s in C.config().get("skills", []):
        nm = s["name"] if isinstance(s, dict) else str(s)
        if not any(nm.lower() in n or n.startswith(nm.lower()) for n in names):
            rep.bad(f"SKILLS: config skill '{nm}' has no TECHNIQUES.md row — classify before it goes on the page (K7)"); sk_bad += 1
    if not sk_bad:
        rep.ok(f"SKILLS: all {len(C.config().get('skills', []))} config skills classified")

    rk = 0
    for m in RANK.finditer(raw):
        rep.bad(f"RANKS: TECHNIQUES.md states '{m.group(0)}' — exact attack ranks were withdrawn; describe the demonstrated effect (K9)"); rk += 1
    for ch in C.chapters(include_skeletons=False):
        for m in RANK.finditer(ch.prose):
            rep.bad(f"RANKS: {ch.name} states '{m.group(0)}' — a feat is shown, not ranked (K8, K9)"); rk += 1
    if not rk:
        rep.ok("RANKS: no withdrawn rank-equivalence wording")
    return rep


def main():
    rep = run()
    sys.exit(rep.print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
