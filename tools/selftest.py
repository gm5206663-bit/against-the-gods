#!/usr/bin/env python3
"""tools/selftest.py — MUTATION RED-TESTS for every layer (the Red-Test Law, H2).

A checker that was edited into a no-op still prints green. So: build a small
synthetic project that passes every layer, then break it one way at a time
and confirm the right layer FAILs with the right message. If a mutation does
not turn its layer red, the checker is broken — do not trust its green.

The fixture lives in a temp directory; the real project is never touched.
The fixture OC 'Lan Ye' is a test dummy, not a story decision.

Usage: python3 tools/selftest.py        (also run by run_all.py --selftest)
"""
import sys as _sys
_sys.dont_write_bytecode = True  # a stale .pyc once hid a neutered checker (LESSONS H-series, 2026-12-01)
import importlib
import json
import pathlib
import re
import shutil
import sys
import tempfile

HERE = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import _common as C  # noqa: E402

CANON_LINE = "The wind over Azure Cloud City carried the smell of rain and old stone as the Xiao Clan gathered in the courtyard before the elders."

PROSE = """
Lan Ye crossed the courtyard before the bell, sleeves tied back, and set his palm against the cold training post. Frost Step answered him; the flagstones under his heel whitened in a thin ring.

"You came early," Yun Che said from the gate.

"I came to ask you something," Lan Ye answered, and lifted his chin toward the elders' hall. "If they move the duel to noon, you lose the shade and your footing. Ask for dawn."

Yun Che laughed, short and surprised, and pushed off the gatepost.

---

The elders sat in a row under the eaves. Lan Ye bowed, then spoke before the steward could dismiss him. "The duel belongs at dawn. Noon favours the challenger's sword and the clan loses face if the match looks bought."

The third elder frowned and turned the matter over with the others. Lan Ye held his ground; the old scar along his wrist itched in the damp, and he flexed the hand until it stopped.

"Dawn, then," the first elder decided. "And you will stand second."

"I accept," Lan Ye said. He took the wooden token from the steward and tucked it into his belt.

---

Night came down wet and grey. Lan Ye ran the Frost Step sequence nine times on the roof tiles, breath fogging, until the cold settled into his ankles. Below, Yun Che sharpened a borrowed blade and called up a question about the challenger's left side.

"He drops the shoulder before he cuts," Lan Ye called back. "Make him cut first."
"""

FOOTER = """
## Footer
### State
- Stage: 3
- Wounds: none
### Butterflies shown
- B1 Lan Ye argues for dawn (D01) -> the duel moves from noon to dawn
### Panels
- S1 · focal: Lan Ye · source: Ch.1
- S2 · focal: Lan Ye · source: AU O001
- S3 · focal: Lan Ye · source: AU D01
### Wires
SPENT: the token · ALIVE: the challenger's shoulder · RESTED: none
SPECTATOR TEST: PASS
COST TEST: PASS — the elders resent the change; the challenger is unbeaten
PERSONALITY TEST: PASS — Lan Ye overrules the steward and picks dawn himself
"""

CARD = """# Chapter 01 — Fixture

```card
STATUS: draft
CANON BASE: Ni Tian Xie Shen ch. 1 (fixture)
EVIDENCE: I
WITNESS: W-01
STAGING: the dawn duel is authored (O001)
OC PRESENT: yes
```
"""

OWN = "**Owns: fixture.**\n\n"
SYNC = "\n<!-- SYNC: Chapter 01 -->\n"

FILES = {
    "README.md": "# Fixture\n" + OWN + "README.md OPEN.md PROBLEMS.md HISTORY.md STATUS.md STORY.md LESSONS.md foundation/ canon/ chapters/ tools/\n",
    "OPEN.md": "# OPEN\n" + OWN + "### OPEN-04 · First divergence — **RESOLVED (fixture)**\n",
    "PROBLEMS.md": "# PROBLEMS\n" + OWN + "| ID | Kind | Opened | Item | Owed by | Status |\n|---|---|---|---|---|---|\n",
    "HISTORY.md": "# HISTORY\n" + OWN + "## 2026-12-01 — fixture\n\n- Chapter 01 drafted.\n",
    "STATUS.md": "# STATUS\n" + OWN + "| # | Title | State |\n|---|---|---|\n| 01 | Fixture | draft |\n\n## Current state\n\n- Stage: 3\n- Wounds: none\n" + SYNC,
    "STORY.md": "# STORY\n" + OWN + SYNC,
    "LESSONS.md": "# LESSONS\n" + OWN + "| # | Lesson | Learned | Held by |\n|---|---|---|---|\n| A1 | fixture lesson | here | selftest |\n",
    "foundation/TIMELINE.md": "# T\n" + OWN + SYNC,
    "foundation/RELATIONSHIPS.md": "# R\n" + OWN + SYNC,
    "foundation/WORLD_STATE.md": "# W\n" + OWN + SYNC + "\n## World registry\n\n| ID | Entity | Kind | Probes | Goal | Implied move |\n|---|---|---|---|---|---|\n| E01 | Xiao Clan elders | near | elder / elders | keep the clan's face | call a hearing |\n",
    "foundation/ADAPTATION_LOG.md": "# A\n" + OWN + SYNC + "\n## Ledger\n\n| ID | Type | Status | Thread | Opened | Cause | Ruling | Last paid |\n|---|---|---|---|---|---|---|---|\n| D01 | bend | ACTIVE | duel timing | Chapter 01 | Lan Ye warns the elders | OPEN-04 | Chapter 01 |\n",
    "foundation/OC.md": "# OC\n" + OWN + "PLACED: Lan Ye\n",
    "foundation/SARA.md": "# SARA\n" + OWN + "## Ledger\n\n### 2026-12-01\n\n- fixture entry.\n",
    "canon/SCENE_COVERAGE_001.md": "# Coverage\n" + OWN + "## Source inventory\n\n| Beat | Type | Source | Status | Notes |\n|---|---|---|---|---|\n| Courtyard gathering | retained | C001 | read | — |\n| Duel timing | altered | C001 | read | O001, D01 |\n\n## Adaptation inventory\n\n| Adaptation | Span | Status | Used | Notes |\n|---|---|---|---|---|\n| manhua | ch.1 | viewed | adopted: the courtyard | — |\n| donghua | ep.1 | viewed | adopted: the dawn light | — |\n",
    "canon/text/source_001.txt": CANON_LINE + "\n",
    "chapters/Chapter_01.md": CARD + PROSE + FOOTER,
    "foundation/KNOWLEDGE.md": "# K\n" + OWN + "## Ledger\n\n| ID | Secret | Label | Knows | Suspects | Does not know | Probes | Discovery path |\n|---|---|---|---|---|---|---|---|\n| S-01 | Lan Ye carries a hidden frost vein | USER | Lan Ye | — | Yun Che | frost vein | Lan Ye shows it in the dawn duel |\n",
    "foundation/TERMS.md": "# TERMS\n" + OWN + "## Variants\n\n| Variant | Use | Why |\n|---|---|---|\n| Frost Stride | Frost Step | one name |\n\n## Held\n\n| Term | Not before | Speaker | Source |\n|---|---|---|---|\n| Hidden Ice Vein | Chapter 05 | the elder | the duel |\n\n## Ledger\n\n| Term | Kind | Source | First on page | Introduced |\n|---|---|---|---|---|\n| Lan Ye | person | AU | Chapter 01 | the OC |\n| Yun Che | person | canon Ch.1 | Chapter 01 | canon |\n| Frost Step | ability | AU O001 | Chapter 01 | the drill |\n",
    "foundation/TECHNIQUES.md": "# T\n" + OWN + "## Ledger\n\n| Technique | Type | Origin | Label | Grade | Mastery | Current execution | Requirements & cost | Growth path | Row |\n|---|---|---|---|---|---|---|---|---|---|\n| Frost Step | movement skill | self-taught | USER | no canon grade stated | initial | a ring of frost under the heel | cold-attribute energy | longer chains of steps | O001 |\n",
}

FACTS = {
    "witnesses": {"W-01": {"source": "novel", "class": "P"}},
    "facts": [
        {"id": "C001", "claim": "The clan gathers in the courtyard.", "witness": "W-01", "grade": "verified", "owner": "STORY.md"},
        {"id": "C002", "claim": "The elders cancelled the duel forever", "witness": "W-01", "grade": "withdrawn", "owner": "STORY.md"},
    ],
    "authored_facts": [
        {"id": "O001", "claim": "The duel moves to dawn.", "grade": "verified", "owner": "STORY.md", "ruling": "OPEN-04", "authority": "USER"},
        {"id": "O002", "claim": "The steward's token is lacquered black.", "grade": "provisional", "owner": "STORY.md", "ruling": "OPEN-11", "authority": "WORKING"},
    ],
}

CONFIG = {
    "oc": {"names": ["Lan Ye"], "presence_markers": [], "voice_min_turns": 3, "presence_min_markers": 5, "scene_presence_floor_pct": 60},
    "state_lines": [{"name": "Stage", "monotone": True}, "Wounds"],
    "ensemble": [{"name": "Yun Che", "probes": ["Yun Che"], "window": 3}],
    "skills": [{"name": "Frost Step", "probes": ["Frost Step"], "window": 2}],
    "appearance": {"probes": ["scar"], "window": 3},
    "fences": [],
    "sentient_subjects_forbidden": ["talent"],
    "locks": [{"pattern": "little did (he|she|they) know", "reason": "banned cliff"}],
    "confession_patterns": ["nobody (has )?(said|mentions?|mentioned) his name"],
    "lecture_fingerprints": ["the character law"],
    "style": {},
    "thresholds": {"world": {"near": 8, "object": 10, "due": 6}, "storm_clock_warn": 4},
}


def build(d):
    for rel, text in FILES.items():
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    (d / "canon" / "facts.json").write_text(json.dumps(FACTS, indent=1), encoding="utf-8")
    (d / "tools").mkdir(exist_ok=True)
    (d / "tools" / "config.json").write_text(json.dumps(CONFIG, indent=1), encoding="utf-8")


# ---------- mutation helpers ----------
def sub(rel, old, new, count=1):
    def f(d):
        p = d / rel
        t = p.read_text(encoding="utf-8")
        assert old in t, f"selftest bug: '{old[:30]}' not in {rel}"
        p.write_text(t.replace(old, new, count), encoding="utf-8")
    return f


def write(rel, text):
    def f(d):
        p = d / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(text, encoding="utf-8")
    return f


def jset(rel, fn):
    def f(d):
        p = d / rel
        data = json.loads(p.read_text(encoding="utf-8"))
        fn(data)
        p.write_text(json.dumps(data), encoding="utf-8")
    return f


def chain(*fs):
    def f(d):
        for x in fs:
            x(d)
    return f


def extra_chapters(n_from, n_to, transform=lambda t: t):
    def f(d):
        base = (d / "chapters" / "Chapter_01.md").read_text(encoding="utf-8")
        for n in range(n_from, n_to + 1):
            t = base.replace("# Chapter 01", f"# Chapter {n:02d}")
            t = t.replace("Night came down", f"Night {n} came down")
            (d / "chapters" / f"Chapter_{n:02d}.md").write_text(transform(t), encoding="utf-8")
            (d / "canon" / f"SCENE_COVERAGE_{n:03d}.md").write_text(FILES["canon/SCENE_COVERAGE_001.md"], encoding="utf-8")
    return f


def accept_then_edit(d):
    sub("chapters/Chapter_01.md", "STATUS: draft", "STATUS: accepted")(d)
    C.set_root(d)
    import check
    ch = [c for c in C.chapters() if c.num == 1][0]
    (d / "chapters" / "ACCEPTED.json").write_text(json.dumps({"Chapter_01.md": {"sha256": check.body_hash(ch)}}), encoding="utf-8")
    sub("chapters/Chapter_01.md", "Night came down wet", "Night came down cold")(d)



def revision_with_hash(d):
    C.set_root(d)
    import check
    ch = [c for c in C.chapters() if c.num == 1][0]
    (d / "REVISION_new.md").write_text("# Revision\n**Owns: the record.**\nChapter_01.md, body sha256 " + check.body_hash(ch)[:12] + "\n", encoding="utf-8")


def split_fixture(footer_in_part1=False):
    """W-140: store the fixture chapter as Chapter_01_Part_1.md + Chapter_01_Part_2.md."""
    def f(d):
        whole = d / "chapters" / "Chapter_01.md"
        text = whole.read_text(encoding="utf-8")
        head, foot = text.split("## Footer", 1)
        head = head.replace("# Chapter 01 — Fixture", "# Chapter 01 — Fixture (Part One)", 1)
        cut = head.index("```", head.index("```card") + 3) + 3
        head = head[:cut] + "\n\n# Part One\n" + head[cut:]
        part2 = "# Chapter 01 — Fixture (Part Two)\n\n# Part Two\n\n## The Wall\n\nLan Ye stood by the wall until the bell.\n\n"
        if footer_in_part1:
            p1, p2 = head + "## Footer" + foot, part2
        else:
            p1, p2 = head, part2 + "## Footer" + foot
        (d / "chapters" / "Chapter_01_Part_1.md").write_text(p1, encoding="utf-8")
        (d / "chapters" / "Chapter_01_Part_2.md").write_text(p2, encoding="utf-8")
        whole.unlink()
    return f


CH = "chapters/Chapter_01.md"
NO_FROST = lambda t: t.replace("Frost Step", "the drill")  # noqa: E731
WATCHER_PROSE = "\n".join(["Lan Ye watched the elders.", "Lan Ye listened to the rain.", "Lan Ye stood by the wall.",
                            "Lan Ye waited at the gate.", "Lan Ye watched the sword.", "Lan Ye stood in the yard.",
                            "Lan Ye watched the token.", "Lan Ye listened to the hall.", "Lan Ye waited.",
                            "Lan Ye stood still.", "Lan Ye watched Yun Che.", "Lan Ye watched the scar heal."])

# Report-only layers never FAIL by design, so they are proven by a WARN instead (H2 applies to them too).
# (name, layer, mutation, expected substring in a WARN)
WARN_PROBES = [
    ("power silence in warn mode is reported, not red (W-137)", "presence_audit",
     jset("tools/config.json", lambda d: d.setdefault("powers", []).append({"name": "Frost Breath", "probes": ["Frost Breath"], "window": 0})), "POWERS"),
    ("spectator chapter is reported", "voice_check", sub(CH, "Night came down", WATCHER_PROSE + "\nNight came down"), "watcher verbs outnumber"),
    ("OC loses the home viewpoint", "pov_check",
     chain(sub(CH, "- S1 · focal: Lan Ye · source: Ch.1", "- S1 · focal: Yun Che · source: Ch.1"),
           sub(CH, "- S3 · focal: Lan Ye · source: AU D01", "- S3 · focal: Yun Che · source: Ch.2")), "home viewpoint"),
]

# (name, layer, mutation, expected substring in a FAIL, expect_red)
MUTATIONS = [
    ("card without CANON BASE", "check", sub(CH, "CANON BASE: Ni Tian Xie Shen ch. 1 (fixture)\n", ""), "CANON BASE", True),
    ("broken citation", "check", sub(CH, "the token ·", "the token C999 ·"), "C999", True),
    ("cites withdrawn row", "check", sub(CH, "the token ·", "the token C002 ·"), "WITHDRAWN", True),
    ("README misses a file", "check", write("NEWFILE.md", "# x\n**Owns: x.**\n"), "MAP", True),
    ("doc without Owns line", "check", write("foundation/LOOSE.md", "# loose\nno owner here\n"), "OWNERS", True),
    ("OC named before placed", "check", sub("foundation/OC.md", "PLACED: Lan Ye", "PLACED:"), "OC NAMES", True),
    ("accepted body edited", "check", accept_then_edit, "body changed", True),
    ("old REVISION naming the chapter does not excuse a new edit (L55)", "check",
     chain(accept_then_edit, write("REVISION_old.md", "# Revision\\n**Owns: an old record.**\\nChapter_01.md was revised once.\\n")), "body changed", True),
    ("REVISION carrying the current hash is not red", "check", chain(accept_then_edit, revision_with_hash), "body changed", False),
    ("authored row without ruling", "check", jset("canon/facts.json", lambda d: d["authored_facts"][0].pop("ruling")), "authored row", True),
    ("state line dropped", "state", sub(CH, "- Wounds: none\n", ""), "missing from footer", True),
    ("realm falls a level (W-93)", "state",
     chain(sub(CH, "- Stage: 3\n", "- Stage: 3\n- Realm: True Profound 4\n"),
           jset("tools/config.json", lambda d: d["state_lines"].append({"name": "Realm", "monotone": True})),
           extra_chapters(2, 2, lambda t: t.replace("Realm: True Profound 4", "Realm: True Profound 3"))), "fell", True),
    ("monotone line falls", "state", extra_chapters(2, 2, lambda t: t.replace("- Stage: 3", "- Stage: 1")), "fell", True),
    ("doc not synced to new chapter", "sync_audit", extra_chapters(2, 2), "refresh the core", True),
    ("STATUS disagrees with footer", "sync_audit", sub("STATUS.md", "- Stage: 3", "- Stage: 2"), "two copies disagree", True),
    ("person's file stops before their newest chapter (W-146, P-019)", "sync_audit",
     jset("tools/config.json", lambda d: d.__setitem__("cast", {"people": {"Lan Ye": {"file": "foundation/OC.md"}}})),
     "stops before Chapter", True),
    ("person's file names the person and the chapter, not red (W-146)", "sync_audit",
     chain(jset("tools/config.json", lambda d: d.__setitem__("cast", {"people": {"Lan Ye": {"file": "foundation/OC.md"}}, "not_people": ["Yun Che"]})),
           sub("foundation/OC.md", "# OC\n", "# OC: Lan Ye\n\nOn the page through Chapters 01–01.\n")),
     "CAST", False),
    ("record that ages silently (W-147)", "sync_audit",
     chain(jset("tools/config.json", lambda d: d.__setitem__("records", {"files": ["foundation/AGED.md"]})),
           write("foundation/AGED.md", "# Aged\\n**Owns: a record.**\\nThe state at the wedding.\\n")),
     "names no Chapter", True),
    ("record marked historical with a pointer, not red (W-147)", "sync_audit",
     chain(jset("tools/config.json", lambda d: d.__setitem__("records", {"files": ["foundation/AGED.md"]})),
           write("foundation/AGED.md", "# Aged\\n**Owns: a record.**\\n> **Historical (W-147):** current state in STATUS.md.\\n")),
     "names no Chapter", False),
    ("person on the page with no record (W-146)", "sync_audit",
     jset("tools/config.json", lambda d: d.__setitem__("cast", {"people": {"Yun Che": {}}})),
     "named in no file", True),
    ("banned cliff", "lint_prose", sub(CH, "Night came down", "Little did they know it. Night came down"), "LOCK", True),
    ("duplicate paragraph", "lint_prose", sub(CH, "\n---\n\nThe elders", "\nLan Ye crossed the courtyard before the bell, sleeves tied back, and set his palm against the cold training post. Frost Step answered him; the flagstones under his heel whitened in a thin ring.\n\n---\n\nThe elders"), "DUPLICATE", True),
    ("chapter over 5,000 words kept in one file (W-140)", "check", sub(CH, "Night came down", "Lan Ye walked on. " * 1700 + "Night came down"), "SPLIT", True),
    ("split chapter with its Footer in Part_1 (W-140)", "check", split_fixture(footer_in_part1=True), "Footer belongs", True),
    ("split chapter in two files is read as one, not red (W-140)", "check", split_fixture(), "SPLIT", False),
    ("split chapter with three parts (W-134)", "lint_prose", sub(CH, "Night came down", "\n# Part One\n\n# Part Two\n\n# Part Two\n\nNight came down"), "PARTS", True),
    ("sentient talent", "lint_prose", sub(CH, "Night came down", "The talent whispered a warning. Night came down"), "SENTIENT", True),
    ("canon copied into narration", "lint_prose", sub(CH, "Night came down", CANON_LINE + " Night came down"), "CANON COPY", True),
    ("flat original scene dated by day number (W-150)", "lint_prose",
     chain(jset("tools/config.json", lambda d: d["style"].update(life_fail_from_chapter=1)),
           sub(CH, "Night came down wet and grey.", "## The Roof\n\nOn day 12 night came down wet and grey.")), "LIFE", True),
    ("normal-world beasts in a draft: bare wolves, no species or realm (W-161, W-162)", "lint_prose",
     chain(jset("tools/config.json", lambda d: d["style"].update(generic_fail_from_chapter=1)),
           sub(CH, "Night came down", "A wolf came out of the trees. The wolf circled. A second wolf followed it. The wolves howled. Lan Ye cut the first wolf. The other wolf ran. Night came down")),
     "GENERIC", True),
    ("beasts named as canon names them, not red (W-161, W-162)", "lint_prose",
     chain(jset("tools/config.json", lambda d: d["style"].update(generic_fail_from_chapter=1)),
           sub(CH, "Night came down", "An Ironback Blue Wolf at the first level of the Spirit Profound Realm came out of the trees. The Ironback Blue Wolf circled, and Lan Ye cut it. Night came down")),
     "GENERIC", False),
    ("retired generic place phrase in a draft (W-162)", "lint_prose",
     chain(jset("tools/config.json", lambda d: d["style"].update(generic_fail_from_chapter=1, generic_retired=[{"pattern": "\\bpellet store\\b", "use": "the Profound Pellet Pavilion"}])),
           sub(CH, "Night came down", "Lan Ye took his token to the pellet store. Night came down")),
     "RETIRED", True),
    ("draft footer with no VISUAL TEST line (W-151)", "lint_prose",
     jset("tools/config.json", lambda d: d["style"].update(visual_fail_from_chapter=1)), "VISUAL", True),
    ("canon text gone: the copy check must not pass blind (W-93)", "lint_prose", lambda d: (d / "canon/text/source_001.txt").unlink(), "no canon text", True),
    ("canon text in the study folder is read (W-93)", "lint_prose",
     chain(lambda d: (d / "canon/text/source_001.txt").unlink(), write("Sara/study/novel/en/atg_ch01.txt", CANON_LINE + "\n"),
           sub(CH, "Night came down", CANON_LINE + " Night came down")), "runs shared with canon text", True),
    ("simile-heavy draft prose (W-43)", "lint_prose", sub(CH, "Night came down", "He moved as if in a dream, like a ghost, as though the yard were water, the way a fish swims, like a reed, as if lost, like a lamp, as though asleep, like a stone, as if gone, like a bell, as though drowned. " * 3 + "Night came down"), "SIMILE", True),
    ("clipped, elliptical draft prose (W-98)", "lint_prose", sub(CH, "Night came down", ('"Lan." Her eyes opened. "Tomorrow she looks." Four left. Then cold. Twelve. Thirteen. Gone. ' * 6) + "Night came down"), "CLARITY", True),
    ("figurative draft prose: personification (W-101)", "lint_prose", sub(CH, "Night came down", "The room waited, and the cold answered. Night came down"), "FIGURE", True),
    ("figurative draft prose: vague something (W-101)", "lint_prose", sub(CH, "Night came down", "Something moved in her cold eyes. Night came down"), "FIGURE", True),
    ("compressed shorthand in speech (W-104)", "lint_prose", sub(CH, "Night came down", '"We have a fairy\'s word on the Clan Master\'s ear," he said. Night came down'), "SHORTHAND", True),
    ("person called by an emblem (W-104)", "lint_prose", sub(CH, "Night came down", "The second eagle stepped off the stairs. Night came down"), "SHORTHAND", True),
    ("invented sword image in speech (W-121)", "lint_prose", sub(CH, "Night came down", '"That is why there is lightning along its spine," he said. Night came down'), "IMAGE", True),
    ("term registry missing (W-99)", "term_check", lambda d: (d / "foundation/TERMS.md").unlink(), "REGISTRY", True),
    ("variant name on the page (W-99)", "term_check", sub(CH, "Night came down", "Frost Stride flared. Night came down"), "VARIANT", True),
    ("held term before its chapter (W-99)", "term_check", sub(CH, "Night came down", "The Hidden Ice Vein woke. Night came down"), "HELD", True),
    ("unregistered term on the page (W-99)", "term_check", sub(CH, "Night came down", "Elder Mo Han nodded. Night came down"), "UNREGISTERED", True),
    ("ledger first-on-page untrue (W-99)", "term_check", sub("foundation/TERMS.md", "| Frost Step | ability | AU O001 | Chapter 01 |", "| Frost Step | ability | AU O001 | Chapter 03 |"), "FIRST", True),
    ("POV narration names a secret its holder lacks (W-99)", "term_check", chain(sub(CH, "focal: Lan Ye", "focal: Yun Che", 3), sub(CH, "Night came down", "Yun Che thought of the frost vein. Night came down")), "POV", True),
    ("draft footer without a cost test (W-44)", "lint_prose", sub(CH, "COST TEST: PASS", "COSTS: none"), "COST", True),
    ("draft footer without a personality test (W-45)", "lint_prose", sub(CH, "PERSONALITY TEST: PASS", "TRAITS: none"), "PERSONALITY", True),
    ("court logic instead of power (W-64)", "lint_prose", sub(CH, "Night came down", "\"You have no proof,\" he sneered. Night came down"), "PROOF", True),
    ("confession of absence", "lint_prose", sub(CH, "Night came down", "Nobody has said his name all day. Night came down"), "CONFESSION", True),
    ("character recites the law", "lint_prose", sub(CH, "\"Dawn, then,\"", "\"By the character law, dawn,\""), "LECTURE", True),
    ("OC off the page", "presence_audit", sub(CH, "Lan Ye", "the boy", 99), "MARKERS", True),
    ("footer lacks spectator line", "presence_audit", sub(CH, "SPECTATOR TEST: PASS\n", ""), "SPECTATOR", True),
    ("false SPECTATOR PASS", "presence_audit", sub(CH, "Night came down", WATCHER_PROSE + "\nNight came down"), "footer says PASS", True),
    ("absence without cause", "presence_audit", sub(CH, "OC PRESENT: yes", "OC PRESENT: no"), "ABSENCE", True),
    ("skill silent past window", "presence_audit", extra_chapters(2, 4, NO_FROST), "Frost Step", True),
    ("silent skill WITH debt is not red", "presence_audit",
     chain(extra_chapters(2, 4, NO_FROST), sub("PROBLEMS.md", "|---|---|---|---|---|---|\n", "|---|---|---|---|---|---|\n| P-001 | DEBT | 2026-12-01 | skill Frost Step silent — pay by ch6 | Sara | open |\n")),
     "Frost Step", False),
    ("debt hidden in a comment does not count", "presence_audit",
     chain(extra_chapters(2, 4, NO_FROST), sub("PROBLEMS.md", "|---|---|---|---|---|---|\n", "|---|---|---|---|---|---|\n<!--\n| P-001 | DEBT | 2026-12-01 | skill Frost Step silent | Sara | open |\n-->\n")),
     "Frost Step", True),
    ("growth block missing (W-136)", "presence_audit",
     jset("tools/config.json", lambda d: d["thresholds"].update(growth_from=1)), "GROWTH", True),
    ("power never on the page, fail mode (W-136)", "presence_audit",
     jset("tools/config.json", lambda d: (d.setdefault("powers", []).append({"name": "Frost Breath", "probes": ["Frost Breath"], "window": 0}), d["thresholds"].update(powers_mode="fail"))), "POWERS", True),
    ("no butterfly shown", "divergence_engine", sub(CH, "- B1 Lan Ye argues for dawn (D01) -> the duel moves from noon to dawn\n", ""), "no butterfly", True),
    ("ripple owed past its chapter (W-96)", "divergence_engine",
     write("foundation/BUTTERFLY_EFFECTS.md", "# B\n**Owns: fixture.**\n<!-- SYNC: Chapter 01 -->\n\n| # | Cause | Ripple | Reaches | Kind | Status |\n|---|---|---|---|---|---|\n| B-01 | D01 | the duel moves | Yun Che | new | owed (Chapter 00) |\n"), "never carried", True),
    ("butterfly ledger left behind (W-96)", "divergence_engine",
     write("foundation/BUTTERFLY_EFFECTS.md", "# B\n**Owns: fixture.**\n<!-- SYNC: Chapter 00 -->\n\n| # | Cause | Ripple | Reaches | Kind | Status |\n|---|---|---|---|---|---|\n| B-01 | D01 | the duel moves | Yun Che | new | carried (Chapter 01) |\n"), "update the ripples", True),
    ("footer cites a ghost B-row (W-96)", "divergence_engine",
     chain(write("foundation/BUTTERFLY_EFFECTS.md", "# B\n**Owns: fixture.**\n<!-- SYNC: Chapter 01 -->\n\n| # | Cause | Ripple | Reaches | Kind | Status |\n|---|---|---|---|---|---|\n| B-01 | D01 | the duel moves | Yun Che | new | carried (Chapter 01) |\n"),
           sub(CH, "(D01)", "(D01, B-99)")), "B-99", True),
    ("footer cites no B-row once required (W-96)", "divergence_engine",
     chain(write("foundation/BUTTERFLY_EFFECTS.md", "# B\n**Owns: fixture.**\n<!-- SYNC: Chapter 01 -->\n\n| # | Cause | Ripple | Reaches | Kind | Status |\n|---|---|---|---|---|---|\n| B-01 | D01 | the duel moves | Yun Che | new | carried (Chapter 01) |\n"),
           jset("tools/config.json", lambda d: d["thresholds"].update(bledger_from=1))), "cites no B-row", True),
    ("divergence without ruling", "divergence_engine", sub("foundation/ADAPTATION_LOG.md", "| OPEN-04 |", "| |"), "no ruling", True),
    ("butterfly cites ghost row", "divergence_engine", sub(CH, "(D01)", "(D09)"), "D09", True),
    ("malformed world row", "world_tick", sub("foundation/WORLD_STATE.md", "| near |", "| weird |"), "malformed", True),
    ("coverage still pending", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| C001 | read | — |", "| C001 | pending read | — |"), "pending read", True),
    ("altered beat unpaid", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "O001, D01", "because"), "unpaid", True),
    ("ghost witness in a list", "check", jset("canon/facts.json", lambda d: d["facts"][0].update(witness="W-01, W-09")), "W-09", True),
    ("adaptation located but not viewed", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| manhua | ch.1 | viewed |", "| manhua | ch.1 | located |"), "unread source", True),
    ("no donghua row", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "| donghua | ep.1 | viewed | adopted: the dawn light | — |\n", ""), "no donghua row", True),
    ("no adaptation inventory", "coverage_check", sub("canon/SCENE_COVERAGE_001.md", "## Adaptation inventory", "## Other notes"), "Adaptation inventory", True),
    ("wrong name", "check_sara", sub("HISTORY.md", "- Chapter 01 drafted.", "- Chapter 01 drafted by Sarah."), "name is Sara", True),
    ("machine voice in Sara file", "check_sara", sub("foundation/SARA.md", "fixture entry.", "As an AI I logged this."), "answers as Sara", True),
    ("session without ledger entry", "check_sara", sub("HISTORY.md", "## 2026-12-01", "## 2026-12-02 — later\n\n## 2026-12-01"), "no ledger entry", True),
    ("new-style HISTORY heading without ledger entry (W-93)", "check_sara", sub("HISTORY.md", "## 2026-12-01", "## 71st pass · W-93 · 2026-12-03 · audit\n\n## 2026-12-01"), "no ledger entry", True),
    ("lessons dropped below floor", "check_sara", write("tools/floors.json", json.dumps({"lesson_rows": 5})), "floor", True),
    ("authored row without authority", "label_gate", jset("canon/facts.json", lambda d: d["authored_facts"][0].pop("authority")), "authority", True),
    ("working design graded verified", "label_gate", jset("canon/facts.json", lambda d: d["authored_facts"][1].update(grade="verified")), "never verified", True),
    ("working row used, not staged", "label_gate", sub(CH, "the token ·", "the token O002 ·"), "STAGING", True),
    ("bad label in a table", "label_gate", sub("foundation/KNOWLEDGE.md", "| USER |", "| MAYBE |"), "TABLES", True),
    ("character file labels a row with only a chapter (W-93)", "label_gate",
     write("characters/SOMEONE.md", "# Someone\n**Owns: a fixture card.**\n\n| Change | Cause | Label |\n|---|---|---|\n| He waits | the plan | Chapter 02 |\n"), "TABLES", True),
    ("secret spoken beside the unaware", "knowledge_check", sub(CH, "Night came down", "\"Is that a frost vein?\" Yun Che asked.\n\nNight came down"), "LEAKS", True),
    ("leak WITH a recorded discovery is not red", "knowledge_check",
     chain(sub(CH, "Night came down", "\"Is that a frost vein?\" Yun Che asked.\n\nNight came down"),
           sub(CH, "### Wires", "### Discoveries\n- S-01 Yun Che -> sees the frost ring in the duel\n### Wires")), "LEAKS", False),
    ("secret without discovery path", "knowledge_check", sub("foundation/KNOWLEDGE.md", "| Lan Ye shows it in the dawn duel |", "| |"), "discovery path", True),
    ("config skill unclassified", "technique_ledger", jset("tools/config.json", lambda d: d["skills"].append({"name": "Ice Lotus", "probes": ["Ice Lotus"], "window": 3})), "SKILLS", True),
    ("invented grade", "technique_ledger", sub("foundation/TECHNIQUES.md", "| no canon grade stated |", "| High-grade |"), "grade", True),
    ("rank stated for a feat", "technique_ledger", sub(CH, "Night came down", "It was a Spirit Profound 2 attack. Night came down"), "RANKS", True),
    ("chapter without panels", "pov_check", sub(CH, "### Panels\n", "### Notes\n"), "PANELS", True),
    ("focal break without a panel", "pov_check", sub(CH, "\"Dawn, then,\" the first", "* * *\n\nYun Che waited outside the hall.\n\n\"Dawn, then,\" the first"), "PANELS", True),
    ("non-OC panel unsourced", "pov_check", sub(CH, "- S1 · focal: Lan Ye · source: Ch.1", "- S1 · focal: Yun Che · source: —"), "SOURCE", True),
    ("panel cites a ghost row", "pov_check", sub(CH, "source: AU O001", "source: AU O999"), "O999", True),
    ("focal character absent from the unit", "pov_check", sub(CH, "- S2 · focal: Lan Ye", "- S2 · focal: Xia Qingyue"), "FOCUS", True),
    ("pointer to a missing file", "coherence_check", sub("STORY.md", "**Owns: fixture.**", "**Owns: fixture.** See `foundation/GHOST.md`."), "PATHS", True),
    ("resolved question still awaited", "coherence_check", sub("STORY.md", "**Owns: fixture.**", "**Owns: fixture.** Blocked until OPEN-04 resolves."), "STALE", True),
    ("folder index forgets a file", "coherence_check", write("foundation/FOUNDATION.md", "# F\n**Owns: fixture.**\n\n`TIMELINE.md` only\n"), "INDEX", True),
    ("heading framed as a question", "coherence_check", write("foundation/ASKED.md", "# ASKED: what the fixture is\n**Owns: fixture.**\n"), "QFORM", True),
    ("token planted in a chapter", "publish_check", sub(CH, "Night came down", "Night came down " + "gh" + "p_" + "A" * 36 + "."), "SECRETS", True),
    ("e-mail address in a chapter", "publish_check", sub(CH, "Night came down", "Write to lan" + "@" + "example.com. Night came down"), "EMAILS", True),
    ("private workshop not ignored", "publish_check", write(".gitignore", "__pycache__/\n"), "PRIVATE", True),
]


def run_layer(name, d):
    C.set_root(d)
    mod = importlib.import_module(name)
    return mod.run()


def main(exit_=True):
    real_root = C.root()
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="atg_selftest_"))
    base = tmp / "base"
    build(base)
    bad = 0
    print("== SELFTEST: mutation red-tests (H2) ==")
    layers = sorted({m[1] for m in MUTATIONS})
    for name in layers:
        rep = run_layer(name, base)
        if rep.fails:
            bad += 1
            print(f"  BROKEN baseline: {name} fails on the clean fixture: {rep.fails[:2]}")
    if not bad:
        print(f"  baseline clean across {len(layers)} layers")
    for title, layer, mut, needle, expect_red in MUTATIONS:
        d = tmp / re.sub(r"\W+", "_", title)
        shutil.copytree(base, d)
        C.set_root(d)
        mut(d)
        rep = run_layer(layer, d)
        red = any(needle.lower() in f.lower() for f in rep.fails)
        ok = red == expect_red
        bad += 0 if ok else 1
        print(f"  {'ok  ' if ok else 'MISS'}  {layer:<18} {title}{'' if ok else '  <-- checker did not respond as expected'}")
    for title, layer, mut, needle in WARN_PROBES:
        clean = run_layer(layer, base)
        d = tmp / ("warn_" + re.sub(r"\W+", "_", title))
        shutil.copytree(base, d)
        C.set_root(d)
        mut(d)
        rep = run_layer(layer, d)
        ok = (not clean.fails and not any(needle.lower() in w.lower() for w in clean.warns)
              and not rep.fails and any(needle.lower() in w.lower() for w in rep.warns))
        bad += 0 if ok else 1
        print(f"  {'ok  ' if ok else 'MISS'}  {layer:<18} {title} (warn probe){'' if ok else '  <-- report-only layer did not respond'}")
    C.set_root(real_root)
    shutil.rmtree(tmp, ignore_errors=True)
    covered = len({m[1] for m in MUTATIONS} | {w[1] for w in WARN_PROBES})
    print(f"  selftest: {len(MUTATIONS)} mutations + {len(WARN_PROBES)} warn probe(s) across {covered} layers · {bad} problem(s)")
    if exit_:
        sys.exit(1 if bad else 0)
    return bad


if __name__ == "__main__":
    main()
