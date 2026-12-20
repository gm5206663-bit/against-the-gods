#!/usr/bin/env python3
"""tools/coherence_check.py — Layer 15: COHERENCE (the files work as one system).

The author's order (2026-12-01): organise every file systematically and in synergy.
A project of many documents rots at the joins: a pointer to a file that moved, a
question answered in OPEN.md but still "awaited" elsewhere, a folder whose index
forgot a file. This layer checks the joins.

Checks (living docs only: root, foundation/, canon/, chapters/ — not HISTORY.md,
LESSONS.md, OPEN.md itself, dated audits (*_YYYY-MM-DD.md), archive/ or Sara/:
those are records of a moment and are never rewritten)
  PATHS    every backticked project path (`foundation/OC.md`, `tools/x.py`,
           `STORY.md` …) exists. Placeholders (<…>, NN, *) and Sara/ paths
           (private, absent from a public clone) are skipped
  STALE    a line that names a RESOLVED or DECIDED OPEN-NN must not call it awaiting,
           pending, blocking, unplaced or "until … resolves" (G1, G3)
  INDEX    every file in foundation/ is named in foundation/FOUNDATION.md, every file in characters/ in characters/README.md, and
           every file in canon/ is named in CANON.md (one index per folder)
  TALENT   the Talent's Current tier in foundation/TALENT.md fits Yuan's realm in STATUS.md (G1)
  LEVEL    that line names the same realm and level as STATUS.md (W-38)
  VERDICT  no living design file compresses Yuan's power into a realm-equivalent
           verdict ("beats Spirit 3", "on par with True 9"); fights go by the ten axes
           (W-41, CHARACTER_STATS §5; W-93 widened it from Spirit–Emperor to every realm)
  QFORM    no living doc is framed as questions and answers (the author, W-165: "don't
           make it like questions and answers"): no title, heading or Owns line that
           opens with what / how / where / why / who / when / which, and no heading
           that ends in a question mark. A file states its subject; it answers nobody

Usage: python3 tools/coherence_check.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

RECORDS = {"HISTORY.md", "LESSONS.md", "OPEN.md"}
LIVING = ["", "foundation", "canon", "characters", "chapters"]
DATED = re.compile(r"\d{4}-\d{2}-\d{2}")
PATH = re.compile(r"`([A-Za-z0-9_./-]+\.(?:md|py|json|sha256))`")
STALE_WORDS = re.compile(
    r"\b(awaiting|pending|blocked|blocks (?:the|all|any|Chapter|chapter)|blocking (?:the|all|any|Chapter|chapter)|unplaced|unseated|"
    r"not yet (?:ruled|resolved|decided)|until OPEN-\d\d|when OPEN-\d\d resolves|set when)\b", re.I)


def living_docs(root):
    for d in LIVING:
        base = root / d if d else root
        if not base.is_dir():
            continue
        for p in sorted(base.glob("*.md")):
            if not d and p.name in RECORDS:
                continue
            if DATED.search(p.name):  # a dated audit is a point-in-time record, never rewritten
                continue
            yield p


def resolved_opens():
    t = C.read("OPEN.md")
    # W-93: DECIDED rows (OPEN-16, 17, 19) are settled too; only RESOLVED was counted, so a doc
    # still calling a decided question "pending" passed. STANDING (OPEN-18, the delegation) stays live.
    return set(re.findall(r"(?m)^### (OPEN-\d\d) · .*?\*\*(?:RESOLVED|(?:DIRECTION )?DECIDED)", t))


def exists(root, rel):
    if (root / rel).exists():
        return True
    if "/" not in rel:  # a bare file name may live in any folder
        return any(root.rglob(rel))
    return False


def run():
    rep = C.Report("Layer 15: coherence_check.py (the files work as one system)")
    root = C.root()
    resolved = resolved_opens()
    pbad = sbad = 0
    for p in living_docs(root):
        rel_doc = str(p.relative_to(root))
        text = re.sub(r"<!--.*?-->", "", p.read_text(encoding="utf-8"), flags=re.S)
        for m in PATH.finditer(text):
            ref = m.group(1)
            if re.search(r"NN|\*|<|>", ref) or ref.startswith("Sara/"):
                continue
            if not exists(root, ref):
                rep.bad(f"PATHS: {rel_doc} points to `{ref}`, which does not exist")
                pbad += 1
        for line in text.splitlines():
            ids = set(re.findall(r"OPEN-\d\d", line)) & resolved
            if ids and STALE_WORDS.search(line):
                rep.bad(f"STALE: {rel_doc} still treats {', '.join(sorted(ids))} as open: '{line.strip()[:90]}'")
                sbad += 1
    if not pbad:
        rep.ok("PATHS: every project path named in a living doc exists")
    if not sbad:
        rep.ok(f"STALE: no living doc treats a resolved question as open ({len(resolved)} resolved)")

    ibad = 0
    for folder, index in (("foundation", "foundation/FOUNDATION.md"), ("canon", "CANON.md"), ("characters", "characters/README.md")):
        idx = C.read(index)
        if not idx or not (root / folder).is_dir():
            continue
        for p in sorted((root / folder).iterdir()):
            if p.is_file() and str(p.relative_to(root)) != index and p.name not in idx:
                rep.bad(f"INDEX: {index} does not name {folder}/{p.name}")
                ibad += 1
    if not ibad:
        rep.ok("INDEX: every foundation/, canon/ and characters/ file is named in its folder index")

    # TALENT: the Talent's current tier must match Yuan's realm in STATUS (TALENT.md Part III, law G1)
    tiers = {1: ("Elementary", "Nascent", "True"), 2: ("Spirit", "Earth", "Sky"),
             3: ("Emperor", "Tyrant", "King", "Monarch", "Sovereign"), 4: ("Divine Origin", "Divine Soul", "Divine Tribulation",
             "Divine Spirit", "Divine King", "Divine Sovereign", "Divine Master"),
             5: ("Divine Extinction", "True God"), 6: ("Creation God",), 7: ("Ancestral God",)}
    talent, status = C.read("foundation/TALENT.md"), C.read("STATUS.md")
    if talent and status:
        mt = re.search(r"\*\*Current tier:\*\*\s*Tier (\d)", talent)
        ms = re.search(r"Yuan realm:\s*([A-Z][A-Za-z ]+?) Profound|Yuan realm:\s*(Divine [A-Z][a-z]+|True God|Creation God|Ancestral God)", status)
        realm = (ms.group(1) or ms.group(2)).strip() if ms else None
        if not mt or not realm:
            rep.bad("TALENT: cannot read the Current tier line in TALENT.md or the Yuan realm line in STATUS.md")
        elif realm not in tiers.get(int(mt.group(1)), ()):
            rep.bad(f"TALENT: TALENT.md says Tier {mt.group(1)}, but STATUS puts Yuan at {realm}")
        else:
            rep.ok(f"TALENT: Tier {mt.group(1)} matches Yuan's realm ({realm})")
        # LEVEL (W-38): the realm *and level* named on the Current tier line must equal STATUS's,
        # so a breakthrough cannot leave TALENT.md's ledger a level behind the page
        line = re.search(r"\*\*Current tier:\*\*[^\n]*", talent)
        lt = re.search(r"([A-Z][a-z]+) Profound (\d+)", line.group(0)) if line else None
        ls = re.search(r"Yuan realm:\s*([A-Z][a-z]+) Profound (\d+)", status)
        if lt and ls and lt.groups() != ls.groups():
            rep.bad(f"LEVEL: TALENT.md's Current tier line says {lt.group(1)} Profound {lt.group(2)}, "
                    f"but STATUS puts Yuan at {ls.group(1)} Profound {ls.group(2)}; update TALENT.md §9")
        elif lt and ls:
            rep.ok(f"LEVEL: TALENT.md and STATUS agree on {ls.group(1)} Profound {ls.group(2)}")

    # VERDICT (W-41; the author's archive 38 §9, 29 §9, 40 item 3): Yuan's power is never compressed
    # into a realm-equivalent "combat level" or a realm-gap verdict in a living design file
    _r = r"(?:Elementary|Nascent|True|Spirit|Earth|Sky|Emperor|Tyrant|King|Sovereign)(?: Profound)? \(?\d"
    _v = r"\b(?:wins?|win against|beats?|loses?|survives?|outclass\w*|fights? (?:like|at)|equal to|on par with)\b"
    verdict = re.compile(rf"(?i){_v}[^.\n]{{0,40}}{_r}|{_r}[^.\n]{{0,40}}{_v}")
    vbad = 0
    for rel in ("foundation/CHARACTER_STATS.md", "foundation/POWER_MAP.md", "foundation/TALENT.md",
                "foundation/OC.md", "foundation/NATURAL_TALENTS.md", "foundation/TECHNIQUES.md", "foundation/SWORD_PATH.md"):
        for n, line in enumerate((C.read(rel) or "").splitlines(), 1):
            if verdict.search(line) and "Yuanba" not in line and "Yun Che" not in line:
                rep.bad(f"VERDICT: {rel}:{n} gives a realm-equivalent combat verdict; use the ten-axis protocol (CHARACTER_STATS §5): '{line.strip()[:80]}'")
                vbad += 1
    if not vbad:
        rep.ok("VERDICT: no living design file compresses Yuan's power into a realm-equivalent verdict")

    # QFORM (the author, W-165): files state their subject; they are never framed as questions and answers
    qw = r"(?:what|how|where|why|who|when|which)\b"
    head_q = re.compile(rf"^#+\s+(?:[0-9][0-9a-z.]*\s*·\s*)?{qw}|^#+\s+[A-Z][A-Z_ ]+\s*[:—-]\s*{qw}|^#+ .*\?\s*$", re.I)
    owns_q = re.compile(rf"^\*\*Owns:\s*{qw}", re.I)
    qbad = 0
    study = sorted((C.ROOT / "canon" / "study").glob("*.md")) if (C.ROOT / "canon" / "study").is_dir() else []
    for p in list(living_docs(C.ROOT)) + study:
        rel = p.relative_to(C.ROOT).as_posix()
        if rel.startswith("chapters/"):
            continue
        for n, line in enumerate(p.read_text(encoding="utf-8").splitlines(), 1):
            if rel == "foundation/SARA.md" and line.startswith("### 20"):
                continue  # dated ledger titles are records of a moment
            if head_q.search(line) or owns_q.search(line):
                rep.bad(f"QFORM: {rel}:{n} is framed as a question; state the subject instead: '{line.strip()[:80]}'")
                qbad += 1
    if not qbad:
        rep.ok("QFORM: no living doc is framed as questions and answers")
    return rep


def main():
    rep = run()
    sys.exit(rep.print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
