#!/usr/bin/env python3
"""tools/_common.py — one reader for the whole tool suite.

Every tool reads chapters, the card, the prose, the footer, scenes and the
config through these functions, so a format change is made in one place
(LESSONS G1: one source of truth applies to code too).

Chapter file format (RULES §6):

    # Chapter NN — Title
    (W-140: a chapter over 5k words is two files. Chapter_NN_Part_1.md holds the title line
    '# Chapter NN — Title (Part One)', the card, the notes and '# Part One' with its scenes;
    Chapter_NN_Part_2.md holds '# Chapter NN — Title (Part Two)', '# Part Two', its scenes
    and the Footer for the whole chapter.)
    ```card
    STATUS: skeleton | draft | unaccepted | accepted
    CANON BASE: <novel chapter numbers + titles>
    EVIDENCE: I | II | III
    WITNESS: W-01, ...
    STAGING: <authored material declared, or "none">
    OC PRESENT: yes | no — <the cause, shown as a scene>
    ```
    <!-- optional comment: history, coverage pointer (not part of the prose) -->
    ## Scene Title
    <prose — scenes separated by a '## ' heading or a line '---'; '* * *' marks a focal break>
    ## Footer
    ### State
    - <Line>: <value>          (every line in config state_lines; 'HELD' allowed)
    ### Butterflies shown
    - B1 <cause> -> <effect>
    ### Wires
    SPENT: ... · ALIVE: ... · RESTED: ...
    ### Discoveries
    - S-NN <who> -> <how>
    ### Panels
    - S1 · focal: <name> · source: Ch.N / AU O###
    SPECTATOR TEST: PASS — ...
    PERSONALITY TEST: PASS — ...
    COST TEST: PASS — ...
"""
import json
import pathlib
import re

ROOT = pathlib.Path(__file__).resolve().parent.parent


def set_root(path):
    """Point every tool at another tree (used by self-tests on temp copies)."""
    global ROOT
    ROOT = pathlib.Path(path)


def root():
    return ROOT


def read(rel):
    p = ROOT / rel
    return p.read_text(encoding="utf-8") if p.exists() else ""


def problems():
    """Rows of PROBLEMS.md as cell lists (HTML comments — examples — ignored)."""
    text = re.sub(r"<!--.*?-->", "", read("PROBLEMS.md"), flags=re.S)
    out = []
    for line in text.splitlines():
        cells = [x.strip() for x in line.strip().strip("|").split("|")]
        if len(cells) >= 6 and re.fullmatch(r"P-\d+", cells[0]):
            out.append(cells)
    return out


def config():
    p = ROOT / "tools" / "config.json"
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def facts():
    p = ROOT / "canon" / "facts.json"
    if not p.exists():
        return {}
    return json.loads(p.read_text(encoding="utf-8"))


def fact_rows():
    data = facts()
    rows = {}
    for r in data.get("facts", []) + data.get("authored_facts", []):
        if isinstance(r, dict) and "id" in r:
            rows[r["id"]] = r
    return rows


SPLIT_RE = re.compile(r"^Chapter_(\d+)_Part_([12])\.md$")


class Chapter:
    """One chapter. W-140: a chapter over 5k words is stored as two files,
    Chapter_NN_Part_1.md (title, card, notes, '# Part One' and its scenes) and
    Chapter_NN_Part_2.md (title, '# Part Two', its scenes and the Footer for the whole
    chapter). The tools read the two files as one text in part order, so every gate
    sees the chapter whole. self.name stays the chapter's logical name, Chapter_NN.md
    (the key in ACCEPTED.json); self.files lists the files actually on disk."""

    def __init__(self, path, parts=None):
        files = list(parts) if parts else [path]
        self.path = files[0]
        self.files = files
        m = re.search(r"Chapter_(\d+)", files[0].name)
        self.num = int(m.group(1)) if m else 0
        self.name = f"Chapter_{self.num:02d}.md" if parts else files[0].name
        self.split = bool(parts)
        self.text = "\n".join(f.read_text(encoding="utf-8") for f in files)
        # card: the first ```card fenced block
        cm = re.search(r"```card\s*\n(.*?)```", self.text, re.S)
        self.card_text = cm.group(1) if cm else ""
        self.card = {}
        for line in self.card_text.splitlines():
            if ":" in line:
                k, v = line.split(":", 1)
                self.card[k.strip().upper()] = v.strip()
        self.status = self.card.get("STATUS", "draft").lower()
        body = self.text[cm.end():] if cm else self.text
        cut = body.find("## Footer")
        self.prose = body[:cut] if cut != -1 else body
        self.footer = body[cut:] if cut != -1 else ""
        # strip title line and HTML comments from prose
        self.prose = re.sub(r"<!--.*?-->", "", self.prose, flags=re.S)
        # every '# Chapter' title line (a split chapter has one at the top of each file)
        self.prose = re.sub(r"(?m)^# Chapter[^\n]*\n", "", self.prose)
        # W-134: a long chapter is split into two parts ("# Part One" / "# Part Two" lines before a
        # titled scene). The markers are structure, not prose: they are cut from the prose and kept
        # as the list self.parts (title, prose) so that length can be measured part by part.
        part_re = r"(?m)^# Part (One|Two)[^\n]*\n"
        pieces = re.split(part_re, self.prose)
        self.parts = []
        if len(pieces) > 1:
            for i in range(1, len(pieces), 2):
                self.parts.append(("Part " + pieces[i], pieces[i + 1]))
        self.prose = re.sub(part_re, "", self.prose)

    @property
    def is_skeleton(self):
        return self.status == "skeleton"

    def scenes(self):
        """Split prose into scenes on '---' lines, '* * *' breaks or '## ' headings.
        W-121: '* * *' was not a break, so Chapter 17's ten scenes read as four and the
        term check matched S7-S10 against S4's panel."""
        parts = re.split(r"(?m)^\s*(?:---\s*|\* \* \*\s*|## [^\n]*)$", self.prose)
        heads = re.findall(r"(?m)^\s*(?:---\s*|\* \* \*\s*|## ([^\n]*))$", self.prose)
        out = []
        for i, part in enumerate(parts):
            if part.strip():
                head = heads[i - 1] if 0 < i <= len(heads) else ""
                out.append((head.strip() if head else "", part))
        return out

    def footer_section(self, title):
        m = re.search(r"### " + re.escape(title) + r"\s*\n(.*?)(?=\n### |\Z)", self.footer, re.S | re.I)
        return m.group(1) if m else ""

    def state(self):
        out = {}
        for line in self.footer_section("State").splitlines():
            m = re.match(r"\s*-\s*\**([^:*]+?)\**\s*:\s*(.+)$", line)
            if m:
                out[m.group(1).strip()] = m.group(2).strip()
        return out

    def butterflies(self):
        return re.findall(r"(?m)^\s*-\s*\**B\d+\**\s+.+$", self.footer_section("Butterflies shown"))


def chapters(include_skeletons=True):
    d = ROOT / "chapters"
    if not d.is_dir():
        return []
    singles, split = {}, {}
    for p in sorted(d.glob("Chapter_*.md")):
        m = SPLIT_RE.match(p.name)
        if m:
            split.setdefault(int(m.group(1)), {})[int(m.group(2))] = p
        else:
            mm = re.match(r"^Chapter_(\d+)\.md$", p.name)
            if mm:
                singles[int(mm.group(1))] = p
    chs = []
    for n, p in singles.items():
        if n in split:
            raise SystemExit(f"chapters/: Chapter {n:02d} exists both whole ({p.name}) and split into parts — keep one form (W-140)")
        chs.append(Chapter(p))
    for n, ps in split.items():
        if sorted(ps) != [1, 2]:
            raise SystemExit(f"chapters/: Chapter {n:02d} is split but has part file(s) {sorted(ps)} — a split chapter has Part_1 and Part_2 (W-140)")
        chs.append(Chapter(ps[1], parts=[ps[1], ps[2]]))
    chs.sort(key=lambda c: c.num)
    return chs if include_skeletons else [c for c in chs if not c.is_skeleton]


def words(text):
    return re.findall(r"[A-Za-z\u00C0-\u024F\u4e00-\u9fff'’-]+", text)


def sentences(text):
    text = re.sub(r"\b(Mr|Mrs|Ms|Dr|St)\.", r"\1", text)
    return [s for s in re.split(r"(?<=[.!?…])\s+|\n{2,}", text) if s.strip()]


def mentions(text, probes):
    low = text.lower()
    return any(p.lower() in low for p in probes if p)


class Report:
    """Uniform PASS/WARN/FAIL output so run_all can aggregate honestly."""

    def __init__(self, layer):
        self.layer = layer
        self.passes, self.warns, self.fails = [], [], []

    def ok(self, m):
        self.passes.append(m)

    def warn(self, m):
        self.warns.append(m)

    def bad(self, m):
        self.fails.append(m)

    def print(self, quiet=False):
        print(f"== {self.layer} ==")
        if not quiet:
            for m in self.passes:
                print("  PASS ", m)
        for m in self.warns:
            print("  WARN ", m)
        for m in self.fails:
            print("  FAIL ", m)
        print(f"  {self.layer}: {len(self.fails)} FAIL · {len(self.warns)} WARN · {len(self.passes)} PASS")
        return 1 if self.fails else 0
