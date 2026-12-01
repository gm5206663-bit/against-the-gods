#!/usr/bin/env python3
"""tools/world_tick.py — Layer 8: WORLD TICK (the world moves between chapters).

Lessons held: D6 public facts have public consequences · D7 silence must be a
decision · pressure proposes, never mandates.

Registry: foundation/WORLD_STATE.md, table under '## World registry':
  | ID | Entity | Kind | Probes | Goal | Implied move |
  ID   E01, E02 ...
  Kind near · object · due · far      Probes  name / alias / alias

Each entity's clock is recomputed from PROSE (footers are not life). Entities
past their kind's threshold (config thresholds.world) are printed as WORLD
PRESSURE: answer each before the next chapter with an off-page beat, a line,
or a knowing HOLD recorded in ADAPTATION_LOG. Fails only if the registry is
missing or a row is malformed — pressure is information, not verdict.

Usage: python3 tools/world_tick.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

KINDS = {"near", "object", "due", "far"}


def registry():
    t = C.read("foundation/WORLD_STATE.md")
    sec = re.search(r"## World registry\s*\n(.*?)(?=\n## |\Z)", t, re.S)
    rows, bad = [], []
    if sec:
        for line in sec.group(1).splitlines():
            if re.match(r"^\|\s*E\d+\s*\|", line):
                c = [x.strip() for x in line.strip().strip("|").split("|")]
                if len(c) < 6 or c[2].lower() not in KINDS:
                    bad.append(line.strip())
                    continue
                rows.append(dict(id=c[0], name=c[1], kind=c[2].lower(),
                                 probes=[p.strip() for p in c[3].split("/") if p.strip()],
                                 goal=c[4], move=c[5]))
    return rows, bad, bool(sec)


def pressure():
    rows, _, _ = registry()
    chs = C.chapters(include_skeletons=False)
    if not chs:
        return []
    newest = chs[-1].num
    th = C.config().get("thresholds", {}).get("world", {"near": 8, "object": 10, "due": 6})
    out = []
    for r in rows:
        seen = [ch.num for ch in chs if C.mentions(ch.prose, r["probes"])]
        age = newest - seen[-1] if seen else None
        lim = th.get(r["kind"])
        if lim is not None and (age is None or age >= lim):
            out.append((age, r))
    return out


def run():
    rep = C.Report("Layer 8: world_tick.py (silence must be a decision)")
    rows, bad, has = registry()
    if not has:
        rep.bad("foundation/WORLD_STATE.md has no '## World registry' table")
        return rep
    for b in bad:
        rep.bad(f"malformed registry row: {b[:80]}")
    kinds = {k: sum(1 for r in rows if r["kind"] == k) for k in sorted(KINDS)}
    rep.ok(f"registry: {len(rows)} entities — " + " · ".join(f"{v} {k}" for k, v in kinds.items()))
    for age, r in sorted(pressure(), key=lambda x: -(x[0] if x[0] is not None else 999)):
        rep.warn(f"PRESSURE {r['name']} ({r['kind']}) — {'never on the page' if age is None else f'silent {age} ch'} · goal: {r['goal'][:60]} · implied move: {r['move'][:60]}")
    return rep


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
