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

Rows in tools/footer_quote_known.tsv (W-158) are quotes already read against
their manhua, donghua or title source and found right; they are not listed.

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

# W-158: quotes read against their own source and found right, whose source is
# not local canon or our prose (manhua panel text, donghua subtitle cues, a
# canon title). path<TAB>quote-part<TAB>source. Keep a row only after the
# source has been read; the source column is required.
known = []
kp = os.path.join(HERE, 'footer_quote_known.tsv')
if os.path.exists(kp):
    for row in open(kp, encoding='utf-8'):
        if row.strip() and not row.startswith('#'):
            r, k, s = row.rstrip('\n').split('\t')
            assert s.strip(), row
            known.append((r, k))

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
    # W-158: match every pair of any length, then skip the short ones. Matching
    # only 8-300 characters let a short quote's closing mark open a false pair
    # with the next quote's opening mark (69 such fragments in the W-158 run).
    for m in re.finditer(r'"([^"\n]*)"|“([^”\n]*)”', l):
        q = m.group(1) or m.group(2) or ''
        if not 8 <= len(q) <= 300:
            continue
        if any(r == os.path.relpath(f, ROOT) and k in q for r, k in known):
            continue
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
