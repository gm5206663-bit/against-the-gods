#!/usr/bin/env python3
"""tools/voice_check.py — Layer 5: VOICE PROFILE (reported, not enforced).

Lessons held: F3 length is natural · WRITING §3 dialogue dial · E8 spectator test.

For every drafted chapter prints: words, median sentence length, dialogue
share (% of words inside quotes), and — once the OC is configured — the
spectator proxy: how many OC sentences carry active verbs vs watcher verbs.
Nothing here fails on its own: numbers are information for the cold read.
presence_audit.py uses spectator() to test the footer's SPECTATOR TEST claim.

Usage: python3 tools/voice_check.py [--quiet]
"""
import re
import statistics
import sys

sys.path.insert(0, __import__("os").path.dirname(__import__("os").path.abspath(__file__)))
import _common as C  # noqa: E402

WATCHER = re.compile(r"\b(watch(?:es|ed|ing)?|listen(?:s|ed|ing)?|stood|stands?|wait(?:s|ed|ing)?|look(?:s|ed)? on|observ(?:es|ed|ing)|remain(?:s|ed) (?:silent|still|quiet)|said nothing|did not move|didn't move|kept (?:his|her) silence|was (?:\w+ed|seen|shown|left|taken))\b", re.I)
ACTIVE = re.compile(r"\b(\w+(?:ed|es)|struck|strikes|took|takes|broke|breaks|caught|catches|drew|draws|threw|throws|ran|runs|cut|cuts|grabbed|grabs|spoke|speaks|said|says|answered|answers|refused|refuses|stepped|steps|moved|moves|turned|turns|lifted|lifts|pushed|pushes|pulled|pulls|laughed|laughs|chose|chooses|decided|decides|gave|gives|held|holds|met|meets)\b", re.I)


def dialogue_share(text):
    total = max(1, len(C.words(text)))
    inside = sum(len(C.words(m)) for m in re.findall(r"[\"“]([^\"”]*)[\"”]", text))
    return 100.0 * inside / total


def spectator(text, names):
    """(active, watcher) counts over sentences where an OC name/marker is present."""
    act = wat = 0
    for s in C.sentences(text):
        if not C.mentions(s, names):
            continue
        if WATCHER.search(s):
            wat += 1
        elif ACTIVE.search(s):
            act += 1
    return act, wat


def run():
    rep = C.Report("Layer 5: voice_check.py (voice profile — reported, not enforced)")
    oc = C.config().get("oc", {})
    names = oc.get("names", []) + oc.get("presence_markers", [])
    chs = C.chapters(include_skeletons=False)
    for ch in chs:
        ss = C.sentences(ch.prose)
        lens = [len(C.words(s)) for s in ss if C.words(s)]
        med = statistics.median(lens) if lens else 0
        line = f"Chapter {ch.num:02d}: {len(C.words(ch.prose))} words · median sentence {med:g} · dialogue {dialogue_share(ch.prose):.0f}%"
        if names:
            a, w = spectator(ch.prose, names)
            line += f" · OC active {a} / watcher {w}"
            if w > a:
                rep.warn(line + " — watcher verbs outnumber active ones (E8 spectator test)")
                continue
        rep.ok(line)
    if not chs:
        rep.ok("no drafted chapters yet")
    return rep


def main():
    sys.exit(run().print(quiet="--quiet" in sys.argv))


if __name__ == "__main__":
    main()
