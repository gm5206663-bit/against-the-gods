#!/usr/bin/env python3
"""tools/sync_audit.py — Layer 3: SYNC (appends are not updates).

Lessons held: G2 stale-core catch · G3 the sync ritual is part of the chapter ·
G12 the pass updates world, relationships and timeline · G1 one source of truth.

  * every living doc in config "sync_docs" carries a checkpoint marker
        <!-- SYNC: Chapter NN -->
    and its highest marker is >= the newest drafted chapter (a doc that only
    had rows appended below a stale core fails here)
  * STATUS.md's chapter ledger lists every chapter file
  * STATUS.md's "## Current state" section carries the value of every state
    line exactly as state.py derives it (two copies must agree)
  * HISTORY.md mentions the newest drafted chapter

Usage: python3 tools/sync_audit.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402
import state  # noqa: E402

DEFAULT_DOCS = ["STATUS.md", "STORY.md", "foundation/WORLD_STATE.md", "foundation/TIMELINE.md",
                "foundation/RELATIONSHIPS.md", "foundation/ADAPTATION_LOG.md"]


def run():
    rep = C.Report("Layer 3: sync_audit.py (appends are not updates)")
    cfg = C.config()
    docs = cfg.get("sync_docs", DEFAULT_DOCS)
    drafted = C.chapters(include_skeletons=False)
    newest = drafted[-1].num if drafted else 0
    tol = cfg.get("thresholds", {}).get("sync_lag_tolerance", 0)

    for d in docs:
        t = C.read(d)
        if not t:
            rep.bad(f"{d}: missing")
            continue
        marks = [int(x) for x in re.findall(r"<!--\s*SYNC:\s*Chapter\s*(\d+)", t)]
        if not marks:
            rep.bad(f"{d}: no '<!-- SYNC: Chapter NN -->' checkpoint marker")
        elif max(marks) + tol < newest:
            rep.bad(f"{d}: last synced at Chapter {max(marks):02d}, newest drafted is Chapter {newest:02d} — refresh the core, not just the tail (G2)")
        else:
            rep.ok(f"{d}: synced to Chapter {max(marks):02d}")

    status = C.read("STATUS.md")
    for ch in C.chapters():
        if not re.search(r"\|\s*0*%d\s*\|" % ch.num, status):
            rep.bad(f"STATUS.md: chapter ledger has no row for Chapter {ch.num:02d}")

    cur = state.current()
    sec = re.search(r"## Current state\s*\n(.*?)(?=\n## |\Z)", status, re.S)
    if cur:
        if not sec:
            rep.bad("STATUS.md: no '## Current state' section to mirror state.py")
        else:
            for k, (v, n) in cur.items():
                if v not in sec.group(1):
                    rep.bad(f"STATUS.md: current '{k}' should read '{v}' (Chapter {n:02d} footer) — two copies disagree (G1)")

    if newest and not re.search(r"Chapter\s*0*%d\b" % newest, C.read("HISTORY.md")):
        rep.bad(f"HISTORY.md: no entry mentions Chapter {newest:02d}")
    return rep


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
