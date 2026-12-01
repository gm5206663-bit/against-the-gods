#!/usr/bin/env python3
"""tools/knowledge_check.py — Layer 12: KNOWLEDGE (no one knows what they have not learned).

Lessons held: K4 track who knows, suspects and does not know · K5 a secret moves only
through a discovery on the page · K6 the Ancestral Will is not omniscient.

Ledger: foundation/KNOWLEDGE.md, table under '## Ledger':
  | ID | Secret | Label | Knows | Suspects | Does not know | Probes | Discovery path |
  names comma-separated; probes separated by ' / '

Checks
  LEDGER     every S-NN row has a secret, probes and a discovery path, and lists at
             least one person under Knows or Does not know
  LEAKS      in a drafted chapter, a paragraph containing dialogue that names a person
             listed under Does-not-know together with one of that secret's probes is a
             FAIL, unless a footer '### Discoveries' line '- S-NN <who> -> <how>' in
             this or an earlier chapter moved that person
  DISCOVERY  a footer discovery line must cite a real S-NN, name someone, and give a how

The LEAKS test is a heuristic: it finds *candidates* for a leak. A FAIL means "read
this paragraph"; a PASS does not prove the information state is right (H1).
Usage: python3 tools/knowledge_check.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

DIALOGUE = re.compile(r"[\"“”]")


def ledger():
    t = re.sub(r"<!--.*?-->", "", C.read("foundation/KNOWLEDGE.md"), flags=re.S)
    sec = re.search(r"## Ledger\s*\n(.*?)(?=\n## |\Z)", t, re.S)
    rows = {}
    if not sec:
        return None
    for line in sec.group(1).splitlines():
        if re.match(r"^\|\s*S-\d+\s*\|", line):
            c = [x.strip() for x in line.strip().strip("|").split("|")]
            c += [""] * (8 - len(c))
            split = lambda s: [n.strip() for n in re.sub(r"\(.*?\)", "", s).split(",") if n.strip() and n.strip() not in {"—", "-"}]  # noqa: E731
            rows[c[0]] = dict(id=c[0], secret=c[1], label=c[2], knows=split(c[3]), suspects=split(c[4]),
                              unaware=split(c[5]), probes=[p.strip() for p in c[6].split(" / ") if p.strip()], path=c[7])
    return rows


def discoveries(ch):
    out = []
    for line in ch.footer_section("Discoveries").splitlines():
        m = re.match(r"\s*-\s*(S-\d+)\s+(.+?)\s*(?:->|→)\s*(.+)$", line)
        if m:
            out.append((m.group(1), m.group(2).strip(), m.group(3).strip()))
        elif line.strip().startswith("-"):
            out.append((None, line.strip(), ""))
    return out


def run():
    rep = C.Report("Layer 12: knowledge_check.py (no one knows what they have not learned)")
    rows = ledger()
    if rows is None:
        rep.bad("foundation/KNOWLEDGE.md has no '## Ledger' table")
        return rep
    bad = 0
    for r in rows.values():
        if len(r["secret"]) < 6:
            rep.bad(f"LEDGER: {r['id']} has no secret text"); bad += 1
        if not r["probes"]:
            rep.bad(f"LEDGER: {r['id']} has no probes — the tool cannot see it spoken of"); bad += 1
        if len(r["path"]) < 6:
            rep.bad(f"LEDGER: {r['id']} has no discovery path — a secret no one can learn is a wall, not a secret (K5)"); bad += 1
        if not r["knows"] and not r["unaware"]:
            rep.bad(f"LEDGER: {r['id']} lists no one under Knows or Does not know"); bad += 1
    if not bad:
        rep.ok(f"LEDGER: {len(rows)} secrets, each with probes and a discovery path")

    learned = set()  # (S-NN, name lower)
    leaks = 0
    chs = C.chapters(include_skeletons=False)
    for ch in chs:
        for sid, who, how in discoveries(ch):
            if sid is None or sid not in rows:
                rep.bad(f"DISCOVERY: {ch.name} line '{who[:50]}' must read '- S-NN <who> -> <how>' with a real S-NN")
                continue
            if not how:
                rep.bad(f"DISCOVERY: {ch.name} {sid} gives no 'how' — a discovery needs an event (K5)")
            for r_name in rows[sid]["unaware"] + rows[sid]["suspects"]:
                if r_name.lower() in who.lower():
                    learned.add((sid, r_name.lower()))
        paras = [p for p in re.split(r"\n\s*\n", ch.prose) if p.strip()]
        for p in paras:
            if not DIALOGUE.search(p):
                continue
            low = p.lower()
            for r in rows.values():
                hit = next((pr for pr in r["probes"] if pr.lower() in low), None)
                if not hit:
                    continue
                for name in r["unaware"]:
                    if (r["id"], name.lower()) in learned:
                        continue
                    first = name.split()[-1] if len(name.split()) == 2 else name
                    if name.lower() in low or (len(first) > 3 and re.search(r"\b" + re.escape(first.lower()) + r"\b", low)):
                        rep.bad(f"LEAKS: {ch.name}: '{hit}' ({r['id']}) is spoken of beside {name}, who does not know it — show the discovery or move the line (K5)")
                        leaks += 1
    if not leaks:
        rep.ok(f"LEAKS: {len(chs)} drafted chapters, no candidate leaks")
    return rep


def main():
    rep = run()
    sys.exit(rep.print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
