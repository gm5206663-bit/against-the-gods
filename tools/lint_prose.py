#!/usr/bin/env python3
"""tools/lint_prose.py — Layer 4: PROSE LINT (zero-tolerance + rot detectors).

Scans PROSE only (the footer and card are excluded). FAILs are grep-able,
no judgment; WARNs are smells to read, not verdicts.

FAIL
  LOCKS        config "locks" regexes — banned cliffs, defensive narration,
               absolute immunity, author-winks (F5, F6, F11, E5)
  CONFESSION   sentences ABOUT the OC's absence (E9)
  SENTIENT     a non-sentient force (config "sentient_subjects_forbidden")
               speaking or deciding (E16)
  LECTURE      a character reciting the author's instruction sheet
               (config "lecture_fingerprints") (B9)
  WITHDRAWN    the claim text of a withdrawn/rejected fact row in prose (G7)
  DUPLICATE    the same long sentence or paragraph twice in one chapter —
               the seam of a two-pass build (F1)
  CANON COPY   12 consecutive words shared with canon text on disk in
               canon/text/*.txt, outside quotation marks (C14)
WARN
  CAMERA       screen furniture in novel prose (F9)
  NEGATION     'not/never/doesn't…' density per 1000 words (F7)
  ATTRIBUTION  one attribution phrase repeated past the limit (F8)
  OPENINGS     a chapter opening that repeats an earlier chapter's (F8)
  SUMMARY      time-skip summary markers — walk skips as scenes (F2)
  RUN-ON       sentences over the cap
  LENGTH       prose outside the chapter length (config style.chapter_words; 4–5k, W-34)
  THIN         prose under 900 words — read it for the summary disease (F3)
CANON STYLE (W-43; WRITING §8, measured on canon Ch.1–19: similes 0–2.2,
Profound terms 1.6–9.5 per 1000 words)
  SIMILE       'as if / as though / like a / the way a…' per 1000 words over
               style.simile_per_1000 — FAIL on a draft, WARN on an accepted chapter
  SUPERNATURAL Profound/meridian/dantian/aura terms per 1000 words under
               style.profound_per_1000_floor — WARN (the cultivation world is missing)
  CADENCE      words per sentence under style.sentence_words_floor (11.5; canon Ch.4–13
               11.5–17.9 by the same count) — WARN (W-55: "don't put modern style put canon style")
  ELLIPSIS     '…' per 1000 under style.ellipsis_per_1000_floor (3) — WARN
  EXCLAIM      '!' per 1000 under style.exclaim_per_1000_floor (3.5; canon Ch.1-60 median 7.0) — WARN (W-122)
  MODERN       modern idioms (okay, guys, stuff, "that's the point"…) — FAIL on a draft
  LIFE         each original scene (footer focal: Jiang Yuan) measured alone: '!' and '…'
               floors and no 'day N' in narration — FAIL from style.life_fail_from_chapter (W-150)
  GENERIC      the world read as a normal world (W-161, W-162; WRITING §14; canon/study/WORLD_SYSTEMS.md §0):
               (a) RATIO: bare beast nouns (wolf, beast, boar…) against named ones (species, Profound
               Beast + realm, Common beast) — 6 or more bare and more than 1.5 bare per named;
               canon Ch.1–205: no chapter (Ch.88 at most, 5 to 4; the wolf chapters 7 to 30);
               (b) FIRST: the first beast of a scene in narration with no species or class
               within six sentences (canon Ch.1–205: 6 hits, all idioms or a skill's image);
               (c) RETIRED: a generic place phrase that foundation/WORLD_DESIGN.md §11 replaced
               (config style.generic_retired). FAIL from style.generic_fail_from_chapter on a
               draft; WARN before it and on an accepted chapter
  PROOF        court logic ("no proof", "can't prove it", "see whose side the clan
               takes") — FAIL on a draft: in ATG power decides truth, not evidence
               (W-64; canon Ch.29; canon/study/POWER_SYSTEM.md §2)
  CLARITY      clipped, elliptical lines per 1000 words over style.clarity_per_1000
               (2.0; canon Ch.4–36 runs 0–2.9, median ~0.9 by the same count) — FAIL
               on a draft, WARN on an accepted chapter. Counts (a) narration
               fragments of one or two words ("Four left." "Twelve. Thirteen."),
               speech tags excepted, and (b) bare address lines, a one- or two-word
               quote followed by a narration beat and more speech ('"Yuan." Her eyes
               had opened. "…"'). W-98: "clear and clean and canon style but you do
               poetic"; WRITING §8.2. Lists every hit so each can be rewritten.
  FIGURE       personification ("the cold … knew", "the room waited"), feeling as matter
               ("the warmth curdled", "the smile thinned"), "something moved in her eyes",
               and listed image metaphors, in narration — FAIL on a draft, WARN on an accepted
               chapter. Canon Ch.4–36 on disk: 0 hits. W-100: the line-by-line read found these
               inside long sentences, where CLARITY's length count cannot see them.
  IMAGE        invented sensory images of a sword or a body that nobody established
               ("lightning along its spine", a sword that shivers, hums or glows, light
               running down a line, "a faint, sharp crackle", sheaths that ring, "a thread
               of something"), in narration AND speech — FAIL on a draft, WARN on an
               accepted chapter. W-121: "lighting along spine?, who even said that".
  SHORTHAND    compressed, metonymic shorthand that stands for a person, an event or a
               fact instead of saying it ("a fairy's word on the Clan Master's ear", "the
               eagles" for Xiao Ba and Xiao Jiu, "the porridge debt is yours to collect",
               "the silence was the answer", "the Sect's hands", "the city's heads"), in
               narration AND speech — FAIL on a draft, WARN on an accepted chapter. Canon
               Ch.1–38 on disk: 0 hits. W-104: "clear clean, readable and understandable".
NO FORCED PEACE (W-44; WRITING §9)
  COST         a draft footer without a 'COST TEST:' line — FAIL (WARN on an
               accepted chapter): say what the chapter's conflicts cost and what
               stays unresolved
  VISUAL       from style.visual_fail_from_chapter, a draft footer without 'VISUAL TEST: PASS — …'
               naming the manhua/donghua pages used for description — FAIL (W-151)
  PERSONALITY  a draft footer without a 'PERSONALITY TEST:' line — FAIL (WARN on
               an accepted chapter): where do his traits and philosophy show?
               (W-45; WRITING §10; foundation/OC.md Philosophy)
  HARMONY      peace/calm/balance/harmony/settled/steady/gentle/reconcile words
               per 1000 words over style.harmony_per_1000 (default 3.0) — WARN:
               read each one; is a conflict being smoothed over?

Usage: python3 tools/lint_prose.py [--quiet]
"""
import collections
import re
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

NEG = re.compile(r"\b(not|never|no one|nobody|nothing|doesn't|don't|didn't|isn't|wasn't|won't|can't|couldn't|wouldn't|does not|did not)\b", re.I)
SIMILE = re.compile(r"\b(the way (?:a|an|the|two|some|he|she|they|it)\b|as if|as though|like an? \w+|like two|like the)\b", re.I)
PROFOUND = re.compile(r"(?i)profound|meridian|dantian|aura")
MODERN = re.compile(r"(?i)\b(okay|guys?\b|kiddo|awesome|weird\b|stuff\b|literally|basically|totally|for the record|that's the point|no big deal|the bill\b|the next best thing|bad at it|one way to|undersold|you bet|sort of|kind of a)")
PROOF = re.compile(r"(?i)\b(no proof|without proof|any proof|(can't|cannot|could not|couldn't) prove|prove it|whose side the clan)")
HARMONY = re.compile(r"(?i)\b(peace\w*|calm\w*|balanc\w*|harmon\w*|steady|steadied|settled|reconcil\w*|soothed|gentl\w*)\b")
SPEECH_VERBS = r"(said|says|spoke|speaks|warned|whispered|told|urged|murmured|asked|replied|announced|decided|chose|demanded)"
ATTRIB = re.compile(r"\b(?:he|she|they|[A-Z][a-z]+)\s+(says?|said|asks?|asked|murmurs?|murmured)\s+([a-z]+\s+){0,3}(to|into|at)\s+the\s+[a-z]+", re.I)


QUOTE = re.compile(r'"[^"\n]*"|\u201c[^\u201d\n]*\u201d')
TAG = re.compile(r"(?i)^(?:he|she|they|it|[A-Z][a-z]+(?: [A-Z][a-z]+)?|the \w+)\s+(?:said|asked|says|asks|mumbled|murmured|whispered|called|shouted|cried|answered|replied|added|breathed)\b")


def clarity_hits(prose):
    """W-98 / WRITING §8.2: clipped narration fragments and bare address lines."""
    hits = []
    for para in prose.split("\n"):
        para = para.strip()
        if not para or para.startswith(("#", "*", "|", ">", "-", "<!--")):
            continue
        for m in QUOTE.finditer(para):
            q = m.group(0)
            rest = para[m.end():]
            if 1 <= len(C.words(q)) <= 2 and re.search(r"\.[\"\u201d]$", q) and re.match(r"\s*[A-Z]", rest) and QUOTE.search(rest):
                hits.append(("address", para[:90]))
        for sent in re.split(r"(?<=[.!?\u2026])\s+", QUOTE.sub(" ", para)):
            sent = sent.strip()
            n = len(C.words(sent))
            if 1 <= n <= 2 and not sent.startswith("*") and not TAG.match(sent):
                hits.append(("fragment", sent[:60]))
    return hits


# FIGURE (W-100): figurative lines that CLARITY's length count cannot see. Calibrated on
# canon Ch.4-36 on disk: 0 hits in all 33 chapters. Each pattern is one of the shapes the
# author's W-98 correction named (poetic, abstract metaphor, personification) as found
# inside long sentences by the W-100 line-by-line read.
_INAN = (r"cold|heat|warmth|silence|quiet|wind|air|blood|fury|anger|rage|room|night|dark|darkness|"
         r"sky|frost|ice|fire|candles?|lamp|lantern|thread|current|banner|window|pressure|jade|token|pearl")
_MIND = (r"answered|told|knew|decided|waited|remembered|wanted|learned|listened|asked|refused|"
         r"understood|forgot|made up its mind|went looking|did not ask|had nowhere left|had no right")
FIGURE = [
    ("personification", re.compile(r"(?<!\bin )(?<!\bof )(?<!\bfrom )\b(?:the|her|his|its|their|that|this)\s+(?:\w+\s+)?(?:" + _INAN + r")\s+(?:" + _MIND + r")\b", re.I)),
    ("feeling as matter", re.compile(r"\b(?:warmth|smile|grin|laugh|cheer|anger|fury|hope)\s+(?:curdled|thinned|surfaced|sank again|went out of (?:him|her))\b", re.I)),
    ("vague something", re.compile(r"\bsomething\s+(?:moved|crossed|stirred|surfaced|shifted|flickered|old and cold|cracked)\s+(?:in|across|at|through|over|under)\s+(?:his|her|their|the)\s+(?:\w+\s+)?(?:eyes|face|chest|heart|voice|mouth)\b", re.I)),
    ("vague something", re.compile(r"\bsomething in (?:his|her|their) (?:face|eyes|voice|chest|heart) (?:warmed|moved|changed|cracked|eased|broke|softened)\b", re.I)),
    ("image metaphor", re.compile(r"\b(?:like a map drawn in|the gap had no bottom|was a nail|meant less than the wind|stars over a winter|the colour of (?:cold|anger|grief|fear)(?![ ]\w))\b", re.I)),
]


def figure_hits(prose):
    """W-100 / WRITING §8.2: personification and abstract metaphor inside narration."""
    hits = []
    for para in prose.split("\n"):
        para = para.strip()
        if not para or para.startswith(("#", "|", ">", "-", "<!--")):
            continue
        narr = QUOTE.sub(" ", para)
        for kind, rx in FIGURE:
            for m in rx.finditer(narr):
                hits.append((kind, narr[max(0, m.start() - 30):m.end() + 30].strip()))
    return hits


# SHORTHAND (W-104): compressed or metonymic shorthand, in speech as well as narration.
# Each pattern is a shape the W-104 read corrected. Calibrated: canon Ch.1-38 on disk, 0 hits.
SHORTHAND = [
    ("word on an ear", re.compile(r"\b\w+'s word (?:on|in) (?:the |his |her |their )?(?:[\w ]+?'s )?ears?\b", re.I)),
    ("eagle as a nickname", re.compile(r"\b(?:the|an?|one of the|second|two|other) (?:second |two |other )?eagles?\b(?![-]| (?:mark|seal|embroider|pattern))", re.I)),
    ("eagle as a nickname", re.compile(r"\beagle's (?:path|road|way|brother)\b", re.I)),
    ("debt collected", re.compile(r"\bcollect(?:s|ed|ing)? (?:the |that |this )?porridge debt\b|\bdebt (?:is |was )?(?:still )?(?:\w+ )?to collect\b", re.I)),
    ("smile as a thing", re.compile(r"\b(?:smile|grin) (?:did not move|stayed exactly where|was perfectly in place|held)\b|\bface held its smile\b", re.I)),
    ("silence as answer", re.compile(r"\bsilence (?:itself )?(?:was the answer|answer(?:s|ed)?\b)|\banswer enough\b", re.I)),
    ("hands for people", re.compile(r"\bSect's hands\b|\bhands? (?:do|does|did|can|cannot|can't) (?:not )?go (?:through|round)\b", re.I)),
    ("place for people", re.compile(r"(?<!\bon )(?<!\bat )\bthe (?:balcony|table|stable|gate) (?:shrieked|laughed|gasped|went quiet)\b|\bthe city's heads\b", re.I)),
    ("abstract exchange", re.compile(r"\bcirculations answer each other\b|\bwhose silver\b|\bwas not my bowl\b|\bit wasn't my bowl\b", re.I)),
]


# IMAGE (W-121): invented sensory images of a weapon or a body that nobody established ("lightning along
# its spine", a sword that shivers or glows, light running down a line, a faint crackle of far thunder,
# sheaths that ring, "a thread of something"). Canon names the thing and states its effect. Narration AND speech.
IMAGE = [
    ("image on a sword", re.compile(r"\b(?:light|lightning|thunder)\s+(?:still\s+)?(?:ran|runs|running|moved|moving|showed|shows)\s+(?:down|along)\b", re.I)),
    ("image on a sword", re.compile(r"\balong (?:its|the sword's|the|Hengliu's|the blade's) (?:dark )?spine\b|\bspine line\b|\bnear (?:the|its) spine\b", re.I)),
    ("image on a sword", re.compile(r"\b(?:Hengliu|the sword|the blade|sheaths?)\s+(?:shivered|shivers|glowed|glows|hummed|hums|sang|sings)\b", re.I)),
    ("image on a sword", re.compile(r"\bsheaths\s+(?:had\s+)?(?:\w+\s+)?(?:rang|ringing|ring)\b", re.I)),
    ("vague image", re.compile(r"\bthread of (?:white |pale )?light\b|\bthread of something\b|\bfaint, sharp crackle\b|\bthunder heard from (?:very )?far away\b", re.I)),
]


def image_hits(prose):
    """W-121: invented imagery nobody established, in narration and in speech."""
    hits = []
    for para in prose.split("\n"):
        para = para.strip()
        if not para or para.startswith(("#", "|", ">", "<!--")):
            continue
        for kind, rx in IMAGE:
            for m in rx.finditer(para):
                hits.append((kind, para[max(0, m.start() - 30):m.end() + 30].strip()))
    return hits


def shorthand_hits(prose):
    """W-104 / WRITING §8.2: shorthand that stands for a person, an event or a fact."""
    hits = []
    for para in prose.split("\n"):
        para = para.strip()
        if not para or para.startswith(("#", "|", ">", "<!--")):
            continue
        for kind, rx in SHORTHAND:
            for m in rx.finditer(para):
                hits.append((kind, para[max(0, m.start() - 30):m.end() + 30].strip()))
    return hits


GENERIC_BARE = re.compile(r"\b(wolf|wolves|beasts?|boars?|snakes?|serpents?|lizards?|apes?|leopards?|hawks?|eagles?|pythons?)\b")
GENERIC_NAMED_CORE = (r"(?i:snow eagle|divine beast)|Profound Beasts?|Profound beasts?|profound beasts?|Common beasts?|normal beasts?|"
                      r"ordinary (?:wild )?(?:wolf|beast)|wild (?:wolf|beast)|"
                      r"Ironback|Stoneback|Scarlet Drill|Armored Lizard|Armor Plated|Flame Dragon|Snow Eagle|Storm Hawk|Purgatory|"
                      r"Black Thread|Single-Horned|String Snake|Flower Carved|Iron-Horn|Blade-Feather|Copper-Tusk|Green Mist|"
                      r"Rending Claw|Shadow-Step|Stone-Breaking|gr[ae]y wolf|"
                      r"(?:Elementary|Nascent|True|Spirit|Earth|Sky|Emperor|Tyrant) Profound (?:Beast|beast)|"
                      r"(?:Elementary|Nascent|True|Spirit|Earth|Sky|Emperor|Tyrant) Profound Realm(?:'s)? beasts?")
GENERIC_REALM = r"|(?:Elementary|Nascent|True|Spirit|Earth|Sky|Emperor|Tyrant) Profound"


def generic_named(extra=(), realm=False):
    """Species and beast classes; with realm=True also any realm phrase (enough to classify at first sight)."""
    alts = GENERIC_NAMED_CORE + (GENERIC_REALM if realm else "") + "".join("|" + re.escape(e) for e in extra)
    return re.compile("(" + alts + ")")


def _figurative(sent, m):
    pre = sent[max(0, m.start() - 40):m.start()].lower()
    post = sent[m.end():m.end() + 25].lower()
    return bool(re.search(r"(like|as|than|similar to|resembl\w*|of) (an? |the )?([\w-]+ ){0,3}$", pre)
                or re.search(r"^ ?(-?like|pattern|seal|mark|image|emblem|battle|howling at the sky|roaring|stewards?\b|register|areas?\b|cores?\b)", post)
                or re.search(r"\b(what|which) (kind of |sort of )?$", pre)
                or re.search(r"(illusion\w*|image) of an? ([\w-]+ ){0,2}$", pre))


def generic_hits(prose, named, retired, named_realm=None, parts=None):
    """W-161/W-162: the world written as a normal world. Returns (kind, text) pairs."""
    out = []
    text = prose.replace("\u2019", "'")
    # (a) RATIO in each part (or the whole chapter), speech included: canon's speakers name the beast too (Ch.171)
    for ptitle, body in (parts or [("", text)]):
        body = body.replace("\u2019", "'")
        n_named = len(named.findall(body))
        stripped = named.sub(" ", body)
        bare = [m for m in GENERIC_BARE.finditer(stripped)
                if not re.match(r" ?(stewards?|register|areas?|cores?)\b", stripped[m.end():m.end() + 12])]
        if len(bare) >= 6 and len(bare) > 1.5 * n_named:
            out.append(("RATIO", f"{ptitle + ': ' if ptitle else ''}{len(bare)} bare beast nouns against {n_named} named"))
    # (b) FIRST sight in each scene, narration only
    for scene in re.split(r"(?m)^#+ .*$", text):
        narr = re.sub(r'["\u201c][^"\u201d]*["\u201d]', " ", scene)
        ss = [x for x in re.split(r'(?<=[.!?\u2026])\s+', narr) if x.strip()]
        for i, sent in enumerate(ss):
            ms = [m for m in GENERIC_BARE.finditer(sent) if not _figurative(sent, m)]
            if not ms:
                continue
            ctx = " ".join(ss[max(0, i - 6):i + 7])
            if not (named_realm or named).search(ctx):
                out.append(("FIRST", sent.strip()[:120]))
            break
    # (c) RETIRED generic place phrases
    for r in retired:
        for m in re.finditer(r["pattern"], text):
            out.append(("RETIRED", f"'{m.group(0)}' → {r.get('use', '')}"))
    return out


def unquoted(text):
    return re.sub(r"[\"“][^\"”]*[\"”]", " ", text)


def ngrams(ws, n=12):
    return {" ".join(ws[i:i + n]) for i in range(len(ws) - n + 1)}


CANON_TEXT_DIRS = ["canon/text", "Sara/study/novel/en"]  # W-93: only canon/text was read, and it never existed, so CANON COPY sat idle through Chapters 01–07


def canon_grams():
    grams = set()
    for rel in CANON_TEXT_DIRS:
        d = C.root() / rel
        if d.is_dir():
            for p in d.glob("*.txt"):
                grams |= ngrams([w.lower() for w in C.words(p.read_text(encoding="utf-8"))])
    return grams


def run():
    rep = C.Report("Layer 4: lint_prose.py (prose lint)")
    cfg = C.config()
    style = cfg.get("style", {})
    locks = cfg.get("locks", [])
    conf = [re.compile(p, re.I) for p in cfg.get("confession_patterns", [])]
    lect = cfg.get("lecture_fingerprints", [])
    subjects = cfg.get("sentient_subjects_forbidden", [])
    sentient = re.compile(r"\b(?:the\s+)?(" + "|".join(re.escape(s) for s in subjects) + r")\s+" + SPEECH_VERBS, re.I) if subjects else None
    withdrawn = [r.get("claim", "") for r in C.fact_rows().values()
                 if r.get("grade") in {"withdrawn", "rejected"} and len(r.get("claim", "")) > 15]
    cgrams = canon_grams()
    openings = {}
    chs = C.chapters(include_skeletons=False)
    for ch in chs:
        tag = f"Chapter {ch.num:02d}"
        p = ch.prose
        low = p.lower()
        for lk in locks:
            for m in re.finditer(lk["pattern"], p, re.I):
                rep.bad(f"{tag} LOCK: '{m.group(0)}' — {lk.get('reason', '')}")
        for c in conf:
            for m in c.finditer(p):
                rep.bad(f"{tag} CONFESSION: '{m.group(0)}' — if I have to tell the reader he is there, he is not there (E9)")
        if sentient:
            for m in sentient.finditer(p):
                rep.bad(f"{tag} SENTIENT: '{m.group(0)}' — a non-sentient force never speaks or decides (E16)")
        for f in lect:
            if f.lower() in low:
                rep.bad(f"{tag} LECTURE: a character recites the instruction sheet: '{f}' (B9)")
        for w in withdrawn:
            if w.lower() in low:
                rep.bad(f"{tag} WITHDRAWN: prose restates withdrawn claim '{w[:60]}' (G7)")
        sents = [s.strip() for s in C.sentences(p) if len(C.words(s)) >= 9]
        for s, k in collections.Counter(sents).items():
            if k > 1:
                rep.bad(f"{tag} DUPLICATE sentence x{k}: '{s[:70]}' (F1)")
        paras = [x.strip() for x in re.split(r"\n\s*\n", p) if len(C.words(x)) >= 25]
        for x, k in collections.Counter(paras).items():
            if k > 1:
                rep.bad(f"{tag} DUPLICATE paragraph x{k}: '{x[:60]}' (F1)")
        if cgrams:
            ws = [w.lower() for w in C.words(unquoted(p))]
            hits = ngrams(ws) & cgrams
            if hits:
                rep.bad(f"{tag} CANON COPY: {len(hits)} 12-word runs shared with canon text outside quotes, e.g. '{sorted(hits)[0]}' (C14)")
        # WARN layer
        for cw in style.get("camera_words", []):
            if cw.lower() in low:
                rep.warn(f"{tag} CAMERA: '{cw}' in prose (F9)")
        nw = max(1, len(C.words(p)))
        neg = len(NEG.findall(p)) * 1000 / nw
        if neg > style.get("negation_per_1000_warn", 14):
            rep.warn(f"{tag} NEGATION: {neg:.1f} per 1000 words — write what they do (F7)")
        att = collections.Counter(m.group(0).lower() for m in ATTRIB.finditer(p))
        for a, k in att.items():
            if k >= style.get("attribution_repeat_warn", 8):
                rep.warn(f"{tag} ATTRIBUTION: '{a}' x{k} (F8)")
        op = " ".join(C.words(p)[:30]).lower()
        if op and op in openings:
            rep.warn(f"{tag} OPENINGS: opens like Chapter {openings[op]:02d} (F8)")
        openings.setdefault(op, ch.num)
        for sm in style.get("summary_markers", []):
            if sm.lower() in low:
                rep.warn(f"{tag} SUMMARY: '{sm}' — walk the skip as a scene (F2)")
        cap = style.get("sentence_cap", 70)
        long_ = [s for s in C.sentences(p) if len(C.words(s)) > cap]
        if long_:
            rep.warn(f"{tag} RUN-ON: {len(long_)} sentence(s) over {cap} words")
        sim = len(SIMILE.findall(p)) * 1000 / nw
        if sim > style.get("simile_per_1000", 2.5):
            msg = f"{tag} SIMILE: {sim:.1f} per 1000 words (canon runs 0–2.2) — say what happens, in canon style (W-43, WRITING §8)"
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        prof = len(PROFOUND.findall(p)) * 1000 / nw
        if prof < style.get("profound_per_1000_floor", 3.0):
            rep.warn(f"{tag} SUPERNATURAL: {prof:.1f} Profound terms per 1000 words (canon runs 1.6–9.5) — show the cultivation world (W-43, WRITING §8)")
        if "COST TEST:" not in ch.footer:
            msg = f"{tag} COST: the footer has no 'COST TEST:' line — what did the conflicts cost, what stays open? (W-44, WRITING §9)"
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        if "PERSONALITY TEST:" not in ch.footer:
            msg = f"{tag} PERSONALITY: the footer has no 'PERSONALITY TEST:' line — where do his traits and philosophy show? (W-45, WRITING §10)"
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        # VISUAL (W-151, corrected W-152): from style.visual_fail_from_chapter on, a draft footer must
        # say which manhua/donghua pages were actually checked (or why none could be). The novel governs
        # description; an adaptation checks beats and staging and adds no look the novel does not give.
        if ch.num >= style.get("visual_fail_from_chapter", 10**6) and ch.status != "accepted":
            vm = re.search(r"VISUAL TEST:\s*(PASS|FAIL)\s*—\s*(.+)", ch.footer)
            if not vm:
                rep.bad(f"{tag} VISUAL: the footer has no 'VISUAL TEST: PASS — …' line — which manhua/donghua pages were actually checked against the novel's own description? (W-151, W-152, WRITING §13)")
            elif not re.search(r"manhua|donghua", vm.group(2), re.I):
                rep.bad(f"{tag} VISUAL: the VISUAL TEST line names no manhua or donghua source (W-151, WRITING §13)")
        # CANON CADENCE (W-55): canon Ch.4-13 runs 11.5-17.9 words per sentence by this count
        # (median ~15) and ~7 ellipses per 1000 (WRITING §8.1); clipped modern beats read as modern style.
        sl = nw / max(1, len(re.findall(r"[.!?\u2026]+[\"\u201d*]?(?=\s|$)", p)))
        if sl < style.get("sentence_words_floor", 11.5):
            rep.warn(f"{tag} CADENCE: {sl:.1f} words per sentence by this count (canon Ch.4-13: 11.5-17.9, median ~15) — join clipped narration beats (W-55, WRITING §8)")
        ell = p.count("\u2026") * 1000 / nw
        # EXCLAIM (W-122): canon Ch.1-60 on disk runs 0.4-27 '!' per 1000 words, median 7.0; a flat,
        # subdued chapter with no exclamation is not canon style ("You completely put aside canon style")
        exc = p.count("!") * 1000 / nw
        if exc < style.get("exclaim_per_1000_floor", 3.5):
            rep.warn(f"{tag} EXCLAIM: {exc:.1f} '!' per 1000 (canon median ~7) — canon's people shout, gasp and boast; a subdued chapter is not canon style (W-122, L74)")
        if ell < style.get("ellipsis_per_1000_floor", 3.0):
            rep.warn(f"{tag} ELLIPSIS: {ell:.1f} per 1000 (canon median ~7) — canon trails speech and thought with '…' (W-55, WRITING §8)")
        # LIFE (W-150): the chapter averages hid it. The canon-derived scenes carry the exclamations and
        # ellipses, and Sara's original scenes (focal: Jiang Yuan) ran flat, with dates in the narration.
        # Each original scene is measured on its own. FAIL from style.life_fail_from_chapter on; WARN before.
        focal = dict(re.findall(r"^- S(\d+) · focal: ([^·]+?) ·", ch.footer, re.M))
        oc_names = [n.lower() for n in cfg.get("oc", {}).get("names", [])]
        for i, sc in enumerate(re.split(r"^## ", p, flags=re.M)[1:], 1):
            if focal.get(str(i), "").strip().lower() not in oc_names:
                continue
            title = sc.split("\n")[0].strip()[:40]
            sw = max(1, len(C.words(sc)))
            problems = []
            e1 = sc.count("!") * 1000 / sw
            if e1 < style.get("life_exclaim_floor", 3.5):
                problems.append(f"{e1:.1f} '!' per 1000")
            e2 = sc.count("\u2026") * 1000 / sw
            if e2 < style.get("life_ellipsis_floor", 1.5):
                problems.append(f"{e2:.1f} '…' per 1000")
            dn = re.findall(r"\bday \d+", unquoted(sc))
            if dn:
                problems.append(f"{len(dn)} 'day N' date(s) in the narration")
            if problems:
                msg = (f"{tag} LIFE: original scene S{i} '{title}' runs flat ({'; '.join(problems)}) — "
                       f"canon's people shout, trail off, laugh and boast, and canon dates nothing by day number; "
                       f"read it beside canon's own scene (W-150, WRITING §12)")
                rep.bad(msg) if (ch.num >= style.get("life_fail_from_chapter", 23) and ch.status != "accepted") else rep.warn(msg)
        mods = [m.group(0) for m in MODERN.finditer(p)]
        if mods:
            msg = f"{tag} MODERN: {len(mods)} modern idiom(s), e.g. '{mods[0]}' — use the canon register (W-55, WRITING §8)"
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        prf = [m.group(0) for m in PROOF.finditer(p)]
        if prf:
            msg = f"{tag} PROOF: court logic ('{prf[0]}') — in ATG power decides truth, not evidence; let strength answer (W-64, canon/study/POWER_SYSTEM.md §2)"
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        # GENERIC (W-161, W-162): the world read as a normal world
        gx = style.get("generic_species_extra", [])
        gn = generic_hits(p, generic_named(gx), style.get("generic_retired", []), generic_named(gx, realm=True), getattr(ch, "parts", None) or None)
        if gn:
            eg = "; ".join(f"{k}: {t}" for k, t in gn[:6])
            msg = (f"{tag} GENERIC: {len(gn)} normal-world line(s) — give the beast its species, realm and level at first sight, "
                   f"name the Villa's places as foundation/WORLD_DESIGN.md names them (W-161, W-162, WRITING §14), e.g. {eg}")
            rep.bad(msg) if (ch.num >= style.get("generic_fail_from_chapter", 24) and ch.status != "accepted") else rep.warn(msg)
        # CLARITY (W-98): clipped, elliptical, poetic lines; canon states things in full sentences
        ch_hits = clarity_hits(p)
        cl = len(ch_hits) * 1000 / nw
        if cl > style.get("clarity_per_1000", 2.0):
            eg = "; ".join(f"{k}: '{t}'" for k, t in ch_hits[:6])
            msg = (f"{tag} CLARITY: {cl:.1f} clipped/elliptical lines per 1000 (canon 0–2.9, median ~0.9) — "
                   f"name who, what and why in full canon sentences (W-98, WRITING §8.2). {len(ch_hits)} hit(s), e.g. {eg}")
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        # FIGURE (W-100): personification and abstract metaphor; canon Ch.4-36 has none by this count
        fg = figure_hits(p)
        if fg:
            eg = "; ".join(f"{k}: '{t}'" for k, t in fg[:6])
            msg = (f"{tag} FIGURE: {len(fg)} figurative line(s) (canon Ch.4-36: 0) — say plainly who feels or does what "
                   f"(W-98, W-100, WRITING §8.2), e.g. {eg}")
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        # SHORTHAND (W-104): metonymic shorthand in speech or narration; canon Ch.1-38 has none
        sh = shorthand_hits(p)
        if sh:
            eg = "; ".join(f"{k}: '{t}'" for k, t in sh[:6])
            msg = (f"{tag} SHORTHAND: {len(sh)} compressed line(s) (canon: 0) — say plainly what happened and who did it "
                   f"(W-104, WRITING §8.2), e.g. {eg}")
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        # IMAGE (W-121): invented images of a sword or body that no one established
        im = image_hits(p)
        if im:
            eg = "; ".join(f"{k}: '{t}'" for k, t in im[:6])
            msg = (f"{tag} IMAGE: {len(im)} invented image(s) (canon: 0) — state plainly what happened and what it did, "
                   f"the way canon states an effect; no image nobody established (W-121, L73), e.g. {eg}")
            rep.warn(msg) if ch.status == "accepted" else rep.bad(msg)
        har = len(HARMONY.findall(p)) * 1000 / nw
        if har > style.get("harmony_per_1000", 3.0):
            rep.warn(f"{tag} HARMONY: {har:.1f} peace/calm/balance words per 1000 — is a conflict being smoothed over? (W-44, WRITING §9)")
        lo, hi = style.get("chapter_words", [3500, 5500])
        parts = getattr(ch, "parts", [])
        if parts and len(parts) != 2:
            rep.bad(f"{tag} PARTS: {len(parts)} part marker(s) — a split chapter has exactly Part One and Part Two (W-134)")
        if nw < 900:
            rep.warn(f"{tag} THIN: {nw} words — check for the summary disease (F3)")
        elif parts:
            # W-134: a chapter over 5k is split into two parts; each part is measured by itself
            plo, phi = style.get("part_words", [1800, 5000])
            for title, body in parts:
                pw = len(C.words(body))
                if not plo <= pw <= phi:
                    rep.warn(f"{tag} LENGTH: {title} is {pw} words — a part runs {plo}–{phi} (WRITING §2, W-34, W-134)")
        elif not lo <= nw <= hi:
            rep.warn(f"{tag} LENGTH: {nw} words — the chapter norm is 4–5k; over 5k it is split in two parts (WRITING §2, W-34, W-134)")
    if chs and not cgrams:
        rep.bad(f"CANON COPY: no canon text found in {', '.join(CANON_TEXT_DIRS)}; the 12-word check would pass blind (C14, W-93)")
    rep.ok(f"{len(chs)} drafted chapter(s) linted; canon text on disk: {'yes' if cgrams else 'NONE'}")
    return rep


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
