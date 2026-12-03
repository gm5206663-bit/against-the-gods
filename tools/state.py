#!/usr/bin/env python3
"""tools/state.py — Layer 2: STATE CHAIN (the footer is a claim about the tree).

Lessons held: E13 all-or-nothing state line · G5 footer re-derived, not copied ·
E3 hard floors · G1 one source of truth.

  * every tracked line in tools/config.json "state_lines" appears in the
    ### State footer of every non-skeleton chapter — a hold is written 'HELD',
    never dropped (E13)
  * a line marked {"monotone": true} may not fall below its previous value
    unless the footer gives a cause in brackets, e.g. "3 [injury: C014]" (E3)
  * prints the derived current state (latest value per line) — this is the
    one source the docs must agree with; sync_audit.py compares STATUS to it

Usage: python3 tools/state.py [--quiet] [--current]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402


def lines_cfg():
    out = []
    for item in C.config().get("state_lines", []):
        out.append(item if isinstance(item, dict) else {"name": item})
    return out


REALMS = ["Elementary", "Nascent", "True", "Spirit", "Earth", "Sky", "Emperor", "Tyrant", "King"]


def lead_number(v):
    """The value a monotone line is compared by: a leading number, or a realm and level.

    W-93: 'Yuan realm' reads "True Profound 4, steady", which has no leading number,
    so the floor on it was never checked. A realm counts as ladder index * 10 + level.
    """
    m = re.match(r"\s*(-?\d+(?:\.\d+)?)", v)
    if m:
        return float(m.group(1))
    m = re.match(r"\s*(" + "|".join(REALMS) + r") Profound (\d+)", v)
    if m:
        return float(REALMS.index(m.group(1)) * 10 + int(m.group(2)))
    return None


def current():
    """Latest recorded value for every tracked line (HELD carries the last real value)."""
    cur = {}
    for ch in C.chapters(include_skeletons=False):
        for k, v in ch.state().items():
            if v.upper() != "HELD":
                cur[k] = (v, ch.num)
    return cur


def run():
    rep = C.Report("Layer 2: state.py (state chain)")
    cfg = lines_cfg()
    chs = C.chapters(include_skeletons=False)
    if not cfg:
        rep.warn("no state_lines configured yet — dormant until the OC brief arrives (P-001)")
        return rep
    if not chs:
        rep.ok("no drafted chapters yet — chain empty")
        return rep
    last = {}
    for ch in chs:
        st = ch.state()
        for item in cfg:
            n = item["name"]
            if n not in st:
                rep.bad(f"Chapter {ch.num:02d}: state line '{n}' missing from footer — write HELD, never drop (E13)")
                continue
            v = st[n]
            if v.upper() == "HELD":
                continue
            if item.get("monotone"):
                x = lead_number(v)
                if x is not None and n in last and x < last[n][0] and "[" not in v:
                    rep.bad(f"Chapter {ch.num:02d}: '{n}' fell {last[n][0]:g} -> {x:g} with no [cause] — floors hold (E3)")
                if x is not None:
                    last[n] = (x, ch.num)
    if not rep.fails:
        rep.ok(f"{len(cfg)} lines present in all {len(chs)} drafted footers")
    return rep


def main():
    if "--current" in sys.argv:
        for k, (v, n) in sorted(current().items()):
            print(f"{k}: {v}   (Chapter {n:02d})")
        return
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
