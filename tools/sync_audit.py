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
  * CAST: every person on the page has a record; a person who carries scenes has an own
    file; a person's file names the newest chapter the person is on the page (W-146)
  * RECORDS: every record matched by config "records.files" either names the newest
    drafted chapter or says plainly that it is historical or standing rules
    (config "records.marker"), so no record ages silently (W-147)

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
    cast_check(rep, cfg, drafted)
    records_check(rep, cfg, newest)
    return rep


def records_check(rep, cfg, newest):
    """RECORDS (W-147): a record either keeps up with the chapters or says it is historical.

    A file matched by records.files must name the newest drafted chapter ("Chapter 21" or a span
    ending there) or carry records.marker (a plain statement that it is historical, frozen, or
    standing rules, with a pointer to where the current state lives).
    """
    rc = cfg.get("records")
    if not rc or not newest:
        return
    import fnmatch
    import glob
    import os
    marker = re.compile(rc.get("marker", r"Historical|Frozen at|Kind: standing rules"))
    skip = set(rc.get("skip", []))
    seen = set()
    for pat in rc.get("files", []):
        for path in sorted(glob.glob(os.path.join(C.ROOT, pat))):
            rel = os.path.relpath(path, C.ROOT)
            if rel in seen or any(fnmatch.fnmatch(rel, s) for s in skip):
                continue
            seen.add(rel)
            body = C.read(rel)
            if _names_chapter(body, newest) or marker.search(body):
                continue
            rep.bad(f"RECORDS: {rel} names no Chapter {newest:02d} and does not say it is historical "
                    f"— bring it to the newest chapter, or mark it historical with where the current state lives (W-147)")
    rep.ok(f"RECORDS: {len(seen)} records checked against Chapter {newest:02d}")


def _count(text, names):
    return sum(len(re.findall(r"(?<![A-Za-z])" + re.escape(n) + r"(?![A-Za-z])", text)) for n in names if n)


def _names_chapter(body, n):
    """True if the file names Chapter n, alone ("Chapter 21") or inside a span ("Chapters 10–21")."""
    if re.search(r"Chapters?\s*0*%d(?![\d–-])" % n, body):
        return True
    for a, b in re.findall(r"Chapters?\s*0*(\d+)\s*[–-]\s*0*(\d+)", body):
        if int(a) <= n <= int(b):
            return True
    return False


def cast_check(rep, cfg, drafted):
    """CAST (W-145/W-146): a person's file keeps up with the person.

      * every TERMS person on the page has a record in characters/ (own file or group row)
      * a person past the thresholds (mentions and chapters) has an own file, mapped in
        config cast.people, whose title line names them
      * a mapped file names the newest chapter in which its person is on the page
        (appear_min mentions or more) — a file that stops while its person goes on fails
    """
    cast = cfg.get("cast")
    if not cast:
        return
    people = cast.get("people", {})
    skip = set(cast.get("not_people", []))
    amin = cast.get("appear_min", 2)
    fmin_m, fmin_c = cast.get("own_file_min_mentions", 20), cast.get("own_file_min_chapters", 2)
    story = {c.num: "\n".join(t for h, t in c.scenes() if h) or c.prose for c in drafted}
    records = "\n".join(C.read(str(p.relative_to(C.root()))) for p in sorted((C.root() / "characters").glob("*.md")))
    records += "\n" + C.read("foundation/CAST.md")
    terms = [r.split("|")[1].strip() for r in C.read("foundation/TERMS.md").splitlines()
             if re.match(r"\|[^|]+\|\s*person\s*\|", r)]
    names = list(dict.fromkeys([n for n in terms if n not in skip] + list(people)))
    for n in names:
        meta = people.get(n, {})
        probes = [n] + meta.get("aliases", [])
        per = {k: _count(v, probes) for k, v in story.items()}
        total = sum(per.values())
        on = sorted(k for k, v in per.items() if v >= amin)
        if not total:
            continue
        if n not in records and not (meta.get("file") and n in C.read(meta["file"])):
            rep.bad(f"CAST: '{n}' is on the page ({total} mentions) but named in no file in characters/ or CAST.md")
            continue
        f = meta.get("file")
        if not f:
            if total >= fmin_m and len(on) >= fmin_c:
                rep.bad(f"CAST: '{n}' carries {total} mentions in {len(on)} chapters and has no own file (map it in config cast.people)")
            continue
        body = C.read(f)
        if not body:
            rep.bad(f"CAST: '{n}' is mapped to {f}, which is missing")
            continue
        title = body.splitlines()[0] if body else ""
        if not any(p in title for p in probes):
            rep.bad(f"CAST: {f} title line does not name '{n}'")
        if on and not _names_chapter(body, on[-1]):
            rep.bad(f"CAST: {f} stops before Chapter {on[-1]:02d}, where '{n}' is on the page — bring the file up to that chapter in the same pass")
        else:
            rep.ok(f"CAST: {n} -> {f} (on the page last in Chapter {on[-1] if on else 0:02d})")


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
