#!/usr/bin/env python3
"""tools/presence_audit.py — Layer 6: PRESENCE (the OC is never furniture).

Lessons held: E8 spectator test · E9/E10 presence is measured · E11 named
things may not go quiet · E12 appearance is a progression line · E14 carry the
full toolkit · F19 absence is a scene with a cause · D11 fences are for rooms.

Dormant until tools/config.json "oc.names" is filled from the author's brief.

Per drafted chapter (card field 'OC PRESENT: yes' or 'OC PRESENT: no — <cause>'):
  ABSENCE    'no' must give a cause                                       FAIL
  MARKERS    OC name/marker hits >= oc.presence_min_markers               FAIL
  VOICE      quoted lines in paragraphs carrying the OC >= voice_min_turns WARN
  SCENES     % of unfenced scenes carrying the OC >= scene_presence_floor  FAIL
  SPECTATOR  footer must carry 'SPECTATOR TEST: PASS|FAIL'; a PASS that the
             watcher/active proxy contradicts is a false footer claim      FAIL
  FENCES     every fence (a scene excused from presence) has a real reason FAIL
  GROWTH     from thresholds.growth_from on, the footer carries a '### Growth'
             block: realm, powers used, received, reputation, others' growth
             (W-136, RULES §6)                                             FAIL
Across chapters (since the OC's first chapter):
  WINDOWS    every config skill / ensemble member / appearance line is on the
             page within its window — or an open DEBT row in PROBLEMS.md names
             it (then WARN, the debt is visible)                           FAIL
  POWERS     every config 'powers' entry (his bloodline, affinity and sword
             talents) is on the page within its window from powers_from on;
             thresholds.powers_mode 'warn' reports it, 'fail' blocks it
             (W-136, W-137: abilities designed and never used)        WARN|FAIL

Usage: python3 tools/presence_audit.py [--quiet]
"""
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402
from voice_check import spectator  # noqa: E402


def open_debts():
    return [c[3].lower() for c in C.problems() if c[1].upper() == "DEBT" and c[-1].lower() == "open"]


def run():
    rep = C.Report("Layer 6: presence_audit.py (the OC is never furniture)")
    cfg = C.config()
    oc = cfg.get("oc", {})
    names = oc.get("names", [])
    if not names:
        rep.warn("dormant — no OC configured yet (OPEN-01 / P-001)")
        return rep
    probes = names + oc.get("presence_markers", [])
    fences = cfg.get("fences", [])
    for f in fences:
        if len(str(f.get("reason", ""))) < 10:
            rep.bad(f"FENCES: fence {f} has no real reason — a fence is for rooms, not comfort (D11)")
    chs = C.chapters(include_skeletons=False)
    first = None
    for ch in chs:
        tag = f"Chapter {ch.num:02d}"
        flag = ch.card.get("OC PRESENT", "").lower()
        if flag.startswith("no"):
            if len(re.sub(r"^no\W*", "", flag)) < 8:
                rep.bad(f"{tag} ABSENCE: 'OC PRESENT: no' gives no cause — absence is a scene with a cause (F19)")
            continue
        if not flag.startswith("yes"):
            rep.bad(f"{tag}: card lacks 'OC PRESENT: yes' or 'OC PRESENT: no — <cause>'")
            continue
        first = first or ch.num
        hits = sum(len(re.findall(re.escape(p), ch.prose, re.I)) for p in probes)
        if hits < oc.get("presence_min_markers", 5):
            rep.bad(f"{tag} MARKERS: OC appears {hits}x (< {oc.get('presence_min_markers', 5)}) — present on the card, absent on the page (E10)")
        turns = sum(1 for para in re.split(r"\n\s*\n", ch.prose)
                    if C.mentions(para, probes) and re.search(r"[\"“][^\"”]{3,}[\"”]", para))
        if turns < oc.get("voice_min_turns", 4):
            rep.warn(f"{tag} VOICE: only {turns} spoken paragraph(s) carry the OC")
        fenced = {f.get("scene", "") for f in fences if f.get("chapter") == ch.num}
        scenes = [(h, s) for h, s in ch.scenes() if h not in fenced]
        if scenes:
            pct = 100 * sum(1 for _, s in scenes if C.mentions(s, probes)) / len(scenes)
            floor = oc.get("scene_presence_floor_pct", 0)
            if pct < floor:
                rep.bad(f"{tag} SCENES: OC carries {pct:.0f}% of unfenced scenes (< {floor}%) (E10)")
        gfrom = cfg.get("thresholds", {}).get("growth_from", 0)
        if gfrom and ch.num >= gfrom and not re.search(r"^### Growth\b", ch.footer, re.M):
            rep.bad(f"{tag} GROWTH: footer lacks a '### Growth' block (realm, powers used, received, reputation, others' growth; W-136, RULES §6)")
        sm = re.search(r"SPECTATOR TEST:\s*(PASS|FAIL)", ch.footer)
        if not sm:
            rep.bad(f"{tag} SPECTATOR: footer lacks 'SPECTATOR TEST: PASS|FAIL' (E8)")
        else:
            a, w = spectator(ch.prose, probes)
            if sm.group(1) == "PASS" and w > a:
                rep.bad(f"{tag} SPECTATOR: footer says PASS but watcher verbs {w} > active {a} — the footer is a claim (G5, E8)")
    if not chs or first is None:
        rep.ok("OC configured; no drafted chapter carries the OC yet")
        return rep

    debts = open_debts()
    newest = chs[-1].num
    groups = [("skill", s) for s in cfg.get("skills", [])] + [("ensemble", e) for e in cfg.get("ensemble", [])]
    ap = cfg.get("appearance", {})
    if ap.get("probes"):
        groups.append(("appearance", {"name": "appearance", "probes": ap["probes"], "window": ap.get("window", 3)}))
    for kind, item in groups:
        nm = item["name"]
        seen = [ch.num for ch in chs if ch.num >= first and C.mentions(ch.prose, item.get("probes", [nm]))]
        last = seen[-1] if seen else first - 1
        age = newest - last
        win = item.get("window", 6)
        if age > win:
            if any(nm.lower() in d for d in debts):
                rep.warn(f"WINDOWS: {kind} '{nm}' silent {age} ch (window {win}) — debt recorded in PROBLEMS.md")
            else:
                rep.bad(f"WINDOWS: {kind} '{nm}' silent {age} ch (window {win}) and no open DEBT row — named things may not go quiet (E11)")
    th = cfg.get("thresholds", {})
    pfrom = th.get("powers_from", first)
    pmode = th.get("powers_mode", "warn")
    pchs = [ch for ch in chs if ch.num >= pfrom and ch.card.get("OC PRESENT", "").lower().startswith("yes")]
    for item in cfg.get("powers", []):
        if not pchs:
            break
        nm = item["name"]
        seen = [ch.num for ch in pchs if C.mentions(ch.prose, item.get("probes", [nm]))]
        idx = max((i for i, ch in enumerate(pchs) if ch.num in seen), default=-1)
        age = len(pchs) - 1 - idx
        win = item.get("window", 4)
        if age > win:
            msg = f"POWERS: '{nm}' not on the page in the last {age} OC chapter(s) (window {win}) — which of his powers did those scenes call for? (W-136)"
            if pmode == "fail" and not any(nm.lower() in d for d in debts):
                rep.bad(msg)
            else:
                rep.warn(msg)
    if not rep.fails:
        rep.ok(f"presence holds across {len(chs)} drafted chapter(s); {len(groups)} windowed lines tracked")
    return rep


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
