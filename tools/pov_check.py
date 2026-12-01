#!/usr/bin/env python3
"""tools/pov_check.py — Layer 14: POINT OF VIEW (canon style, one mind per unit, every panel sourced).

The author's ruling (OPEN-12, 2026-12-01): "canon style, naturally where needed."
Learned from his other projects (Soul Land 3 Perspective Panel Doctrine; Senior
Brother Steady focal breaks; the master self-file's POV-leak lessons):

  * one focal character per unit; a unit is a scene ('## ' heading or '---') or a
    focal break inside a scene, written as a line containing only  * * *
  * Yuan is the home viewpoint, but a canon beat that belongs to someone else is
    staged from that person's panel, read out of canon with the butterflies applied;
    a panel with no canon behind it is an AU invention and is labelled as one
  * a panel carries only what its focal character can perceive or know
  * there are no quotas: other minds are used where the story needs them

Footer section, one line per unit, in order:
  ### Panels
  - S1 · focal: Jiang Yuan · source: Ch.1
  - S2 · focal: Yun Che · source: Ch.1-2
  - S3 · focal: Xia Qingyue · source: AU O026

Checks (drafted chapters only)
  PANELS   the section exists; one line per unit; numbered S1..Sn in order
  FOCUS    the focal character is on the page in their own unit
  SOURCE   every panel cites Ch.N (a canon span) or AU with an O###/D## row;
           cited rows must exist (O### in canon/facts.json, D## in ADAPTATION_LOG)
  SHARE    WARN (reported, not enforced) when the OC holds fewer than half the units
           of a chapter in which he is present: the OC is the home viewpoint

Usage: python3 tools/pov_check.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

BREAK = re.compile(r"(?m)^\s*\*\s\*\s\*\s*$")
LINE = re.compile(r"^-\s*S(\d+)\s*·\s*focal:\s*(.+?)\s*·\s*source:\s*(.*?)\s*$", re.I)
CANON_SRC = re.compile(r"\bCh\.\s*\d+", re.I)
ROW_SRC = re.compile(r"\b([OD])(\d{2,3})\b")


def units(ch):
    out = []
    for _head, part in ch.scenes():
        for piece in BREAK.split(part):
            if piece.strip():
                out.append(piece)
    return out


def present(name, text):
    if name.lower() in text.lower():
        return True
    toks = [t for t in re.split(r"\s+", name.strip()) if len(t) >= 3]
    return any(re.search(r"\b" + re.escape(t) + r"\b", text) for t in toks)


def d_ids():
    t = C.read("foundation/ADAPTATION_LOG.md")
    return set(re.findall(r"(?m)^\|\s*(D\d+)\s*\|", t))


def run():
    rep = C.Report("Layer 14: pov_check.py (canon-style point of view)")
    oc_names = [n.lower() for n in C.config().get("oc", {}).get("names", [])]
    o_ids = set(C.fact_rows())
    dids = d_ids()
    chs = C.chapters(include_skeletons=False)
    if not chs:
        rep.ok("no drafted chapters yet")
        return rep
    for ch in chs:
        tag = f"Chapter {ch.num:02d}"
        us = units(ch)
        sec = ch.footer_section("Panels")
        if sec is None or not sec.strip():
            rep.bad(f"PANELS: {tag} has no '### Panels' footer section ({len(us)} unit(s) need a focal line each)")
            continue
        lines = [ln.strip() for ln in sec.splitlines() if ln.strip().startswith("-")]
        parsed = [LINE.match(ln) for ln in lines]
        for ln, m in zip(lines, parsed):
            if not m:
                rep.bad(f"PANELS: {tag} malformed panel line: {ln!r} (want '- S1 · focal: Name · source: Ch.N | AU O###')")
        parsed = [m for m in parsed if m]
        if len(parsed) != len(us):
            rep.bad(f"PANELS: {tag} declares {len(parsed)} panel(s) but the prose has {len(us)} unit(s) (scenes plus '* * *' breaks)")
        nums = [int(m.group(1)) for m in parsed]
        if nums != list(range(1, len(nums) + 1)):
            rep.bad(f"PANELS: {tag} panels must be numbered S1..S{len(nums)} in order, got {nums}")
        oc_units = 0
        bad_before = len(rep.fails)
        for m, text in zip(parsed, us):
            n, focal, src = m.group(1), m.group(2).strip(), m.group(3).strip()
            is_oc = focal.lower() in oc_names
            oc_units += 1 if is_oc else 0
            if not present(focal, text):
                rep.bad(f"FOCUS: {tag} S{n}: focal '{focal}' is not on the page in that unit (a panel is someone's lived experience)")
            has_canon = bool(CANON_SRC.search(src))
            rows = ROW_SRC.findall(src)
            if not has_canon and not (re.search(r"\bAU\b", src) and rows):
                who = "" if is_oc else " (non-OC panel: read it out of canon, or label the invention)"
                rep.bad(f"SOURCE: {tag} S{n}: '{src or '—'}' is neither Ch.N nor 'AU' with an O###/D## row{who}")
            for kind, num in rows:
                rid = f"{kind}{num}"
                if kind == "O" and rid not in o_ids:
                    rep.bad(f"SOURCE: {tag} S{n}: {rid} is not a row in canon/facts.json")
                if kind == "D" and rid not in dids:
                    rep.bad(f"SOURCE: {tag} S{n}: {rid} is not a row in foundation/ADAPTATION_LOG.md")
        if parsed and oc_names and ch.card.get("OC PRESENT", "").lower().startswith("yes") and oc_units * 2 < len(parsed):
            rep.warn(f"SHARE: {tag}: the OC holds {oc_units} of {len(parsed)} panels — he is the home viewpoint; confirm each other panel is a canon beat that belongs to its holder")
        if len(rep.fails) == bad_before and len(parsed) == len(us):
            rep.ok(f"{tag}: {len(us)} unit(s), {oc_units} OC-focal, every panel sourced")
    return rep


if __name__ == "__main__":
    r = run()
    r.print(quiet="--quiet" in sys.argv)
    sys.exit(1 if r.fails else 0)
