#!/usr/bin/env python3
"""footer_quote_scan.py: report only (W-157).

cite_check.py reads the records (foundation/, characters/, canon/study/, STORY.md).
It does not read the chapter headers and footers, or canon/SCENE_COVERAGE_*.md,
and it counts a quote as "located" when its words stand in a chapter footer.
W-157 found canon paraphrases in quote marks in exactly those places
("lightning ought to strike you", "to make a friend"), copied into the records.

This scan takes every quoted phrase in
  - chapter CANON BASE lines and "- S<n> · focal" source lines,
  - every table row of canon/SCENE_COVERAGE_*.md,
and lists the ones whose words are found neither in the local canon English
nor in our chapter prose (footer lines excluded). A listed quote is not
necessarily wrong: manhua and donghua panel text, Chinese-original readings and
stray quote pairing also land here. Each must be read against its source.

Usage: python3 tools/footer_quote_scan.py [--count]
Exit 0 always (report only).
"""
import re, glob, os, sys

HERE = os.path.dirname(os.path.abspath(__file__))
src = open(os.path.join(HERE, 'cite_check.py'), encoding='utf-8').read()
__file__ = os.path.join(HERE, 'cite_check.py')
exec(src.split("located = {}")[0])  # norm, dedup, canon, allcanon, ROOT

FOOT = re.compile(r'^(- |[A-Z][A-Z /]+:)')
body = []
for f in sorted(glob.glob(ROOT + '/chapters/*.md')):
    for p in open(f, encoding='utf-8').read().split('\n'):
        if p.strip() and not FOOT.match(p):
            body.append(dedup(norm(p)))
allbody = ' '.join(body)

targets = []
for f in sorted(glob.glob(ROOT + '/chapters/*.md')):
    for ln, l in enumerate(open(f, encoding='utf-8'), 1):
        if re.match(r'^(CANON BASE:|- S\d+ · focal)', l):
            targets.append((f, ln, l))
for f in sorted(glob.glob(ROOT + '/canon/SCENE_COVERAGE_*.md')):
    for ln, l in enumerate(open(f, encoding='utf-8'), 1):
        if l.startswith('|'):
            targets.append((f, ln, l))

bad = []
for f, ln, l in targets:
    for m in re.finditer(r'"([^"\n]{8,300})"|“([^”\n]{8,300})”', l):
        q = m.group(1) or m.group(2)
        parts = [dedup(norm(p)).strip(' .,!?;:') for p in re.split(r'\.\.\.|…|~~|(?<=[.!?])\s+', q)]
        parts = [p for p in parts if len(p.split()) >= 3]
        if not parts:
            continue
        if all(p in allcanon for p in parts) or all(p in allbody for p in parts):
            continue
        bad.append((os.path.relpath(f, ROOT), ln, q))

if '--count' not in sys.argv:
    for r, ln, q in bad:
        print(f'{r}:{ln}  "{q[:140]}"')
print(f'footer_quote_scan: {len(targets)} lines read, {len(bad)} quotes found in neither local canon nor our prose')
sys.exit(0)
