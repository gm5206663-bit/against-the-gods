#!/usr/bin/env python3
"""tools/ensemble_brief.py — one sheet that puts everything together before a chapter is written.

W-78/W-79: "use everything together, completely". brief.py lists what to read; this sheet
collects what must be *carried*: the last footer's state and live wires, every cast member's
wants, fears, voice and knowledge, the open butterflies, the author's newest rulings, and the
two questions of L51. Write from this sheet; tick every line in the chapter's
SCENE_COVERAGE "Where everyone is" table.

    python3 tools/ensemble_brief.py            # for the chapter after the newest drafted one
    python3 tools/ensemble_brief.py > Sara/drafts/ENSEMBLE_CHNN.md
"""
import json
import re
import sys

import _common as C

CAST = [
    ("Jiang Yuan", "foundation/OC.md", ["Voice law", "Never-list"]),
    ("Xia Qingyue", "characters/XIA_QINGYUE.md", ["Wants and fears", "Voice", "Knows / does not know"]),
    ("Xiao Che", "characters/XIAO_CHE.md", ["Wants and fears", "Voice", "Knows / does not know", "Bonds"]),
    ("Xiao Lingxi", "characters/XIAO_LINGXI.md", ["Wants and fears", "Voice", "Knows / does not know"]),
    ("Xiao Lie", "characters/XIAO_LIE.md", ["Wants and fears", "Voice", "Knows / does not know"]),
    ("Xiao Yulong / Xiao Yang", "characters/XIAO_YULONG.md", ["In this AU", "What they know"]),
    ("Xiao Kuangyun and party", "characters/XIAO_KUANGYUN.md", ["In the novel", "Voice"]),
    ("Chu Yueli", "characters/CHU_YUELI.md", ["Voice", "Wants"]),
    ("Xia Hongyi", "characters/XIA_HONGYI.md", ["Voice", "Bonds"]),
    ("Xia Yuanba", "characters/XIA_YUANBA.md", ["Voice", "Bonds"]),
]


def section(text, title):
    m = re.search(r"^##\s+(?:\d+\s*·\s*)?" + re.escape(title) + r".*?$", text, re.M | re.I)
    if not m:
        return ""
    rest = text[m.end():]
    n = re.search(r"^##\s", rest, re.M)
    return rest[: n.start()].strip() if n else rest.strip()


def footer_block(ch, name):
    f = ch.text.split("## Footer", 1)[-1] if hasattr(ch, "text") else ""
    m = re.search(r"^###\s+" + re.escape(name) + r"\s*$(.*?)(?=^###\s|\Z)", f, re.M | re.S)
    return m.group(1).strip() if m else ""


def main():
    chs = C.chapters(include_skeletons=False)
    last = chs[-1]
    text = C.read(f"chapters/Chapter_{last.num:02d}.md")
    out = [f"# ENSEMBLE BRIEF — for Chapter {last.num + 1:02d}", "",
           f"Built from Chapter {last.num:02d}'s footer and the cast cards. Every line below is either "
           "carried onto the page, placed offstage on purpose, or held with a reason in "
           "SCENE_COVERAGE \"Where everyone is\" (L51).", ""]
    foot = text.split("## Footer", 1)[-1]
    for name in ("State", "Wires"):
        m = re.search(r"^###\s+" + name + r"\s*$(.*?)(?=^###\s|\Z)", foot, re.M | re.S)
        out += [f"## Last {name.lower()} (Chapter {last.num:02d})", "", (m.group(1).strip() if m else "(none)"), ""]
    out += ["## The two questions (L51)", "",
            "1. For every canon line a character speaks or thinks: is it still true in THIS story? (O011, D01, D04, the cards)",
            "2. For every canon beat removed: where is that person now, what do they want today, and should the page show it?", ""]
    out += ["## Who would naturally be there (L54)", "",
            "- Household and attendants: Xia Dongling (Qingyue's maid since childhood, lives in the courtyard), Uncle Hong (Xiao Lie's steward), the maids and kitchens.",
            "- Family outside the clan: Xia Hongyi (always cared for Xiao Che, canon), Xia Yuanba (Che's only friend; at home until Qingyue leaves, canon Ch.38).",
            "- Backers and their eyes: Heavenly Sword Villa (Gu Yunting, Ling Wugou), Frozen Cloud (Chu Yueli). Who stands behind whom: POWER_MAP §3b.",
            "- Customs of the day: wedding day 1; bride's tea to the elders on the morning of day 2; the bride's return to her family on day 3; meals, mourning, festivals, seasons.",
            "- For each: where are they today, what do they want, would they hear the news, and would they come? Put them on the page or note why not.", ""]
    out += ["## Cast: wants, voice, knowledge", ""]
    for who, path, secs in CAST:
        try:
            t = C.read(path)
        except Exception:
            continue
        out.append(f"### {who}  (`{path}`)")
        for s in secs:
            body = section(t, s)
            if body:
                out += [f"**{s}.**", body, ""]
    try:
        b = C.read("foundation/BUTTERFLY_EFFECTS.md")
        rows = [l for l in b.splitlines() if l.startswith("| B-") and re.search(r"open|owed", l.split("|")[-2] if l.count("|") > 2 else "", re.I)]
        out += ["## Open butterflies", ""] + rows + [""]
    except Exception:
        pass
    try:
        aw = C.read("Sara/AUTHOR_WORDS.md")
        heads = [m.start() for m in re.finditer(r"^## W-\d+", aw, re.M)]
        out += ["## The author's newest words (last five)", "", aw[heads[-5]:].strip() if len(heads) >= 5 else aw.strip(), ""]
    except Exception:
        pass
    sys.stdout.write("\n".join(out) + "\n")


if __name__ == "__main__":
    main()
