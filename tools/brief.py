#!/usr/bin/env python3
"""tools/brief.py — the NEXT-CHAPTER COCKPIT and USE-EVERYTHING BOARD.

Run before drafting. Prints (and with --write saves to Sara/BRIEF_NEXT.md,
private and unsealed) everything the next chapter must answer, derived fresh
from the files — never from memory (C1, G5, "check everything, use everything").

  1 position      newest chapter, its status and CANON BASE; the next number
  2 blockers      OPEN-NN still awaiting the author · open PROBLEMS rows
  3 state         the derived current state (state.py) — start from what the OC
                  has already become (RULES §4.1)
  4 owed beats    deferred source beats not yet dramatized (coverage_check)
  5 threads       active / held divergence rows and storm clocks
  6 world         world pressure: entities whose silence needs a decision
  7 board         every named skill, ensemble member, appearance line and
                  state line with its last on-page chapter: USE or HOLD (say why)
  8 cliff         how the last chapter ended; rotate the weapon (F12)

Usage: python3 tools/brief.py [--write]
"""
import io
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402
import coverage_check  # noqa: E402
import divergence_engine  # noqa: E402
import state  # noqa: E402
import world_tick  # noqa: E402


def cliff_kind(prose):
    paras = [p for p in re.split(r"\n\s*\n", prose.strip()) if C.words(p)]
    if not paras:
        return "none"
    n = len(C.words(paras[-1]))
    if n <= 12:
        return f"short-stark ({n} words)"
    if n >= 35:
        return f"long-lyrical ({n} words)"
    return f"mid / ongoing-process ({n} words)"


def build():
    out = io.StringIO()
    w = lambda s="": out.write(s + "\n")  # noqa: E731
    cfg = C.config()
    allc = C.chapters()
    drafted = C.chapters(include_skeletons=False)
    newest = allc[-1] if allc else None
    w("# BRIEF — next chapter cockpit")
    w()
    w("## 0 · Read before writing (W-65: understand everything properly)")
    for path, why in cfg.get("read_first", []):
        mark = "" if (C.root() / path.split(" ")[0]).exists() else "  [MISSING]"
        w(f"- {path} — {why}{mark}")
    if not cfg.get("read_first"):
        w("- none configured (tools/config.json read_first)")
    w()
    w("## 0b · Then run `python3 tools/ensemble_brief.py` (L52, L54)")
    w("- answer its \"Who would naturally be there\" list and fill SCENE_COVERAGE \"The ensemble's places\"; read POWER_MAP §3b before any power acts (L53)")
    w()
    w("## 1 · Position")
    if newest:
        w(f"- Newest file: {newest.name} · STATUS {newest.status} · CANON BASE: {newest.card.get('CANON BASE', '—')}")
    w(f"- Drafted chapters: {len(drafted)} · next to write: Chapter {(drafted[-1].num + 1) if drafted else 1:02d}")
    w()
    w("## 2 · Blockers")
    settled = 0
    for m in re.finditer(r"(?m)^### (OPEN-\d\d) · (.+?) — \*\*(.+?)\*\*", C.read("OPEN.md")):
        st = m.group(3).upper()
        if any(k in st for k in ("RESOLVED", "DECIDED", "STANDING")):
            settled += 1
            continue
        w(f"- {m.group(1)} {m.group(2)} — {m.group(3)}")
    w(f"- ({settled} OPEN items resolved, decided or standing; not listed)")
    for c in C.problems():
        if c[-1].lower() == "open":
            w(f"- {c[0]} [{c[1]}] {c[3][:90]} — owed by {c[4]}")
    w()
    w("## 3 · Current state (derived from footers)")
    cur = state.current()
    for k, (v, n) in sorted(cur.items()):
        w(f"- {k}: {v} (Chapter {n:02d})")
    if not cur:
        w("- none recorded yet")
    w()
    w("## 4 · Owed source beats")
    picked = set()
    owed = []
    for ch in drafted:
        for r in coverage_check.inventory(ch.num) or []:
            if r["type"] in {"retained", "altered"}:
                picked.add(r["beat"].lower())
            if r["type"] == "deferred":
                owed.append((ch.num, r["beat"]))
    owed = [(n, b) for n, b in owed if b.lower() not in picked]
    for n, b in owed:
        w(f"- from Chapter {n:02d}: {b}")
    if not owed:
        w("- none")
    w()
    w("## 5 · Divergence threads")
    rows, _ = divergence_engine.ledger()
    live = [r for r in rows if r["status"] in {"ACTIVE", "HELD"}]
    for r in live:
        w(f"- {r['id']} [{r['type']}/{r['status']}] {r['thread'][:70]} — last paid {r['paid'] or '—'}")
    if not live:
        w("- none open")
    w()
    w("## 6 · World pressure")
    pr = world_tick.pressure()
    for age, r in pr:
        w(f"- {r['name']} ({r['kind']}): {'never on page' if age is None else f'silent {age} ch'} → {r['move'][:70]}  [beat / line / HOLD + why]")
    if not pr:
        w("- no entity past its threshold")
    w()
    w("## 7 · Use-everything board")
    sp = cfg.get("state_probes", {})
    names = []
    for s in cfg.get("state_lines", []):
        nm = s if isinstance(s, str) else s["name"]
        names.append(("state", nm, sp.get(nm, [nm])))
    names += [("skill", s["name"], s.get("probes", [s["name"]])) for s in cfg.get("skills", [])]
    names += [("ensemble", e["name"], e.get("probes", [e["name"]])) for e in cfg.get("ensemble", [])]
    if cfg.get("appearance", {}).get("probes"):
        names.append(("appearance", "appearance", cfg["appearance"]["probes"]))
    for kind, nm, probes in names:
        seen = [ch.num for ch in drafted if C.mentions(ch.prose, probes)]
        w(f"- [ ] {kind}: {nm} — last on page {('Chapter %02d' % seen[-1]) if seen else 'never'} → USE / HOLD (why)")
    if not names:
        w("- board empty until the OC brief fills tools/config.json")
    w()
    w("## 8 · Cliff rotation")
    if drafted:
        k = cliff_kind(drafted[-1].prose)
        w(f"- Chapter {drafted[-1].num:02d} ended {k}. Use a different weapon next: short-stark · long-lyrical · ongoing-process.")
    else:
        w("- no previous ending")
    return out.getvalue()


def main():
    text = build()
    print(text)
    if "--write" in sys.argv:
        p = C.root() / "Sara" / "BRIEF_NEXT.md"
        p.parent.mkdir(exist_ok=True)
        p.write_text(text, encoding="utf-8")
        print(f"(written to {p.relative_to(C.root())})")


if __name__ == "__main__":
    main()
