#!/usr/bin/env python3
"""tools/term_check.py — Layer 17: TERMS (every term on the page is earned there).

The author, W-99: "you never use term Heavenly God's Spiritual Veins and now i knowing
this type of mistakes you do many places… i want you correct every type". A name, a
term, a title or a fact may reach the page only when the story has earned it: the
reader has been given it, canon has revealed it by this point (or an O/D row moves it
earlier for a shown reason), the point-of-view character can know it, and it is
always called by the same canon name.

Registry: foundation/TERMS.md
  ## Variants   | Variant | Use | Why |              never on the page
  ## Held       | Term | Not before | Speaker | Source |   held back until a chapter
  ## Ledger     | Term | Kind | Source | First on page | Introduced |

Checks (FAIL on a draft, WARN on an accepted or revised chapter unless noted)
  REGISTRY   foundation/TERMS.md exists with all three tables (FAIL)
  VARIANT    a forbidden variant in prose ("Clan Head", "Frozen Cloud Asgard",
             "Space affinity"…): use the canon / on-page name
  HELD       a held-back term before its chapter (Heavenly God's Spiritual Veins
             before Chapter 11, where Chu Yueli says it, as in canon Ch.37)
  UNREGISTERED  a multi-word capitalised term in prose with no Ledger row: register
             it with its source and how the page introduces it
  FIRST      a Ledger row whose 'First on page' is not the chapter where the term
             really first appears (the registry must stay true) (FAIL)
  CANON ORDER  a term whose first appearance in the canon novel text on disk comes
             after the canon chapters this chapter covers, used here without an
             'early:' reason in its Ledger Source cell (an O/D/S row or who knows it)
  POV        narration (dialogue stripped) in a scene whose focal character is
             listed under 'Does not know' for a KNOWLEDGE S-row contains one of that
             row's probes, with no discovery line moving them (FAIL)

Usage: python3 tools/term_check.py [--quiet]
"""
import glob
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

TERM = re.compile(r"\b[A-Z][a-z\-]+(?:'s)?(?:\s+(?:of\s+(?:the\s+)?)?[A-Z][a-z\-]+(?:'s)?)+")
LEAD = set("""The A An And But Then He She They It His Her I You We My Your Our In On At Of To For With As When If So
Not What Who Why How This That There Here Now Only Even Still Yet All Every After Before Once Beside From Between
Afterwards Later Whichever Tomorrow Today Behind Did Is Was Does Do Has Had Have Will Would Could Should Can Let Yes
No Oh Ah Heh Hmph Good Very Well Even Soon Outside Inside Somewhere Nobody Everyone Someone While Until Because Since
Though Although Where Whoever Whatever Rest Hush Cousin Run Go Come Take Tell Ask Look Listen Wait Stop Help Thank
Sorry Please Then""".split())
TITLES = set("Elder Master Brother Sister Clan Fairy Physician Lord Governor Miss Uncle Aunt Chief Madam Young Senior "
             "Doctor Grandfather Little Big Old Lady Fourth Third Second First Fifth Seventh Auntie".split())
SURNAMES = {"Xiao", "Xia", "Jiang", "Chu", "Ling", "Situ", "Yun"}
QUOTE = re.compile(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d')
NAMEMAP = {"Jiang Yuan": ["Yuan", "Jiang Yuan"], "Yun Che": ["Xiao Che", "Che", "Yun Che"],
           "Xia Qingyue": ["Qingyue", "Xia Qingyue"], "Xiao Lingxi": ["Lingxi", "Xiao Lingxi"]}


def norm(s):
    return s.replace("\u2019", "'")


def split_names(words):
    """Break 'Xiao Sect Xiao Kuangyun' into 'Xiao Sect' + 'Xiao Kuangyun'."""
    out, cur = [], []
    for w in words:
        if cur and w in SURNAMES and cur[-1] not in TITLES and cur[-1] != "of":
            out.append(cur)
            cur = []
        cur.append(w)
    if cur:
        out.append(cur)
    return out


def extract(prose, keep=()):
    """Multi-word capitalised terms in prose (headings excluded). `keep` holds registered
    names that contain a possessive ("Cloud's End Cliff") and must stay whole."""
    p = norm(re.sub(r"(?m)^#.*$", "", prose))
    found = [k for k in keep if k in p]
    for k in keep:
        p = p.replace(k, " . ")
    for m in TERM.finditer(p):
        # a possessive ends a term: "Grandfather's Spirit Profound Energy" -> two terms
        raw = m.group(0).split()
        ws, groups = [], []
        for w in raw:
            ws.append(re.sub(r"'s$", "", w))
            if w.endswith("'s"):
                groups.append(ws)
                ws = []
        groups.append(ws)
        for ws in groups:
            found.extend(_terms(ws))
    return found


def _terms(ws):
    found = []
    while ws and ws[0] in LEAD:
        ws = ws[1:]
    for part in split_names(ws):
        while part and part[-1] in {"of", "the"}:
            part = part[:-1]
        if len(part) >= 2:
            found.append(" ".join(part))
    return found


def table(text, title):
    sec = re.search(r"## " + re.escape(title) + r"[^\n]*\n(.*?)(?=\n## |\Z)", text, re.S)
    if not sec:
        return None
    rows = []
    for line in sec.group(1).splitlines():
        if line.startswith("|") and not re.match(r"^\|\s*-", line):
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            rows.append(cells)
    return rows[1:] if rows else []


def canon_text():
    out = {}
    for d in ("Sara/study/novel/en", "canon/text"):
        for f in glob.glob(str(C.root() / d / "*.txt")):
            m = re.search(r"(\d+)\.txt$", f)
            if m:
                out[int(m.group(1))] = norm(open(f, encoding="utf-8").read()).lower()
    return out


def canon_first(term, ct):
    t = term.lower()
    for n in sorted(ct):
        if t in ct[n]:
            return n
    return None


def base_max(ch):
    m = re.search(r"CANON BASE:[^\n]*", ch.card_text)
    nums = [int(x) for x in re.findall(r"Ch\.(\d+)", m.group(0))] if m else []
    return max(nums) if nums else 0


def run():
    rep = C.Report("Layer 17: term_check.py (every term is earned on the page)")
    reg = C.read("foundation/TERMS.md")
    chs = C.chapters(include_skeletons=False)
    if not chs:
        rep.ok("no drafted chapters")
        return rep
    variants, held, ledger = (table(reg, t) for t in ("Variants", "Held", "Ledger"))
    if not reg or variants is None or held is None or ledger is None:
        rep.bad("REGISTRY: foundation/TERMS.md is missing or lacks its Variants, Held and Ledger tables (W-99)")
        return rep
    led = {norm(r[0]): r for r in ledger if r and r[0]}
    keep = [t for t in led if "'s " in t]
    ct = canon_text()

    def flag(ch, msg):
        (rep.warn if ch.status in ("accepted", "unaccepted") or ch.num in revised else rep.bad)(msg)

    revised = set()
    for p in C.root().glob("REVISION_*.md"):
        if "awaiting" in p.read_text(encoding="utf-8"):
            revised |= {int(n) for n in re.findall(r"Chapter[ _](\d\d)", p.read_text(encoding="utf-8"))}

    first_seen = {}
    know = None
    try:
        import knowledge_check as K
        know = K.ledger()
    except Exception:  # noqa: BLE001
        know = None
    disc = []
    for ch in chs:
        tag = f"Chapter {ch.num:02d}"
        prose = norm(ch.prose)
        for r in variants:
            if len(r) >= 2 and r[0] and re.search(r"(?<![\w-])" + re.escape(norm(r[0])) + r"(?![\w-])", prose):
                flag(ch, f"{tag} VARIANT: '{r[0]}' on the page — use '{r[1]}' ({r[2] if len(r) > 2 else 'W-99'})")
        for r in held:
            if len(r) >= 2 and r[0]:
                m = re.search(r"(\d+)", r[1])
                nb = int(m.group(1)) if m else 10 ** 6
                if ch.num < nb and re.search(re.escape(norm(r[0])), prose, re.I):
                    flag(ch, f"{tag} HELD: '{r[0]}' is held until {r[1]} ({r[2] if len(r) > 2 else ''}; {r[3] if len(r) > 3 else ''}) — the page has not earned it yet (W-99)")
        bm = base_max(ch)
        for t in extract(ch.prose, keep):
            if t not in first_seen:
                first_seen[t] = ch.num
                row = led.get(t)
                if row is None:
                    flag(ch, f"{tag} UNREGISTERED: '{t}' has no Ledger row in foundation/TERMS.md — register its source and how the page introduces it (W-99)")
                    continue
                cf = canon_first(t, ct) if ct else None
                src = row[2] if len(row) > 2 else ""
                if cf and bm and cf > bm and "early:" not in src.lower():
                    flag(ch, f"{tag} CANON ORDER: '{t}' first appears in canon at Ch.{cf}, after this chapter's canon base (to Ch.{bm}); give an 'early:' reason in its Ledger Source or hold it (W-99)")
        # POV: narration of a focal character who does not know a secret
        disc += [ln for ln in ch.footer_section("Discoveries").splitlines() if ln.strip().startswith("- S-")]
        if know:
            panels = [ln for ln in ch.footer_section("Panels").splitlines() if ln.strip().startswith("- S")]
            for i, (head, body) in enumerate(ch.scenes()):
                if i >= len(panels):
                    break
                m = re.search(r"focal:\s*([^\u00b7]+)", panels[i])
                foc = m.group(1).strip() if m else ""
                narr = QUOTE.sub(" ", norm(body))
                for s in know.values():
                    if not any(u == foc or foc in NAMEMAP.get(u, []) for u in s.get("unaware", [])):
                        continue
                    if any(s["id"] in d and foc.split()[-1] in d for d in disc):
                        continue
                    for pr in s.get("probes", []):
                        if pr and re.search(r"\b" + re.escape(pr) + r"\b", narr, re.I):
                            rep.bad(f"{tag} POV: scene {i + 1} is {foc}'s, who does not know {s['id']} ({s['secret'][:50]}), yet the narration names '{pr}' (W-99, K4)")
    for t, row in led.items():
        if len(row) > 3 and t in first_seen:
            m = re.search(r"(\d+)", row[3])
            if m and int(m.group(1)) != first_seen[t]:
                rep.bad(f"FIRST: Ledger says '{t}' is first on the page in Chapter {int(m.group(1)):02d}; it first appears in Chapter {first_seen[t]:02d}")
    rep.ok(f"{len(first_seen)} terms on the page; {len(led)} Ledger rows; {len(variants)} variants; {len(held)} held")
    return rep


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
