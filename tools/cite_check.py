#!/usr/bin/env python3
"""tools/cite_check.py — W-155/W-156: every quoted line in foundation/, characters/, canon/study/ and
STORY.md is looked up in the chapter it cites.

Report only (not a run_all layer). Canon text: the private English in Sara/study/novel/en
(atg_chN.txt, canon numbering). A quote "…" in a segment that cites Ch.N must be found in canon Ch.N;
a segment that cites "Chapter NN" (ours) must be found in chapters/Chapter_NN*.md.

Classes printed:
  OK            found in the chapter cited
  OURS-AS-CH    cited as Ch.N but the words are our chapter's, not canon's — write "Chapter N"
  ELSEWHERE     found in canon, but in another chapter — the citation is wrong
  NO-TEXT       the cited canon chapter is not saved locally — fetch and save it, then re-run
  MISSING       found nowhere — a made-up or paraphrased quote, unless listed in
                tools/cite_check_known.tsv with the reason it is quoted on purpose (an old wording in a
                correction log, the Chinese rendered)
  NOWHERE       a quote (three or more words) whose clause and line cite no chapter, and whose words are in
                none of: our chapters, local canon, Sara/AUTHOR_WORDS.md, tools/*.py, another record file
                (W-156: before this, such quotes were skipped silently). Same KNOWN rule.
Quotes with no chapter cited that are found somewhere are counted as "located, not attributed": the
words exist, but the checker cannot tell whether the speaker or chapter the record implies is right.
Run it before writing a quote or citation into a record (L94). Exit code 1 if any class but OK/KNOWN.
-v lists OK and KNOWN too.
"""
import re, glob, os, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN = ROOT + '/Sara/study/novel/en'

def norm(s):
    s = s.replace('’', "'").replace('‘', "'").replace('“', '"').replace('”', '"').replace('…', '...')
    s = re.sub(r'[^a-z0-9 ]', ' ', s.lower())
    return re.sub(r'\s+', ' ', s).strip()
def dedup(s): return re.sub(r'\b(\w+)( \1\b)+', r'\1', s)

canon = {}
for f in glob.glob(EN + '/atg_ch*.txt'):
    n = int(re.search(r'atg_ch(\d+)', f).group(1))
    canon[n] = dedup(norm(open(f, encoding='utf-8', errors='ignore').read()))
ours = {}
for f in glob.glob(ROOT + '/chapters/Chapter_*.md'):
    n = int(re.search(r'Chapter_(\d+)', f).group(1))
    ours[n] = ours.get(n, '') + ' ' + dedup(norm(open(f, encoding='utf-8').read()))
allcanon = ' '.join(canon.values()); allours = ' '.join(ours.values())
# W-157: chapter header and footer lines (CANON BASE, STAGING, '- S1 · focal', tests, ledgers) are our notes, not text.
# A quote found only there is FOOTER-ONLY: W-157 found canon paraphrases in quote marks in footers, copied into records.
FOOTLINE = re.compile(r'^(- |[A-Z][A-Z /]+:)')
oursbody = {}
for f in glob.glob(ROOT + '/chapters/Chapter_*.md'):
    n = int(re.search(r'Chapter_(\d+)', f).group(1))
    oursbody[n] = oursbody.get(n, '') + ' ' + ' '.join(dedup(norm(l)) for l in open(f, encoding='utf-8').read().split('\n') if l.strip() and not FOOTLINE.match(l))
allbody = ' '.join(oursbody.values())
# W-157: the logs repeat quotes while recording fixes; a quote found only in them locates nothing (LOG-ONLY).
LOGS = {'HISTORY.md', 'PROBLEMS.md', 'LESSONS.md', 'foundation/SARA.md', 'Sara/SARA.md'}

aw = norm(open(ROOT + '/Sara/AUTHOR_WORDS.md', encoding='utf-8').read()) if os.path.exists(ROOT + '/Sara/AUTHOR_WORDS.md') else ''
tooltext = ' '.join(norm(open(f, encoding='utf-8').read()) for f in glob.glob(ROOT + '/tools/*.py'))
recs = {os.path.relpath(f, ROOT): norm(open(f, encoding='utf-8').read())
        for f in glob.glob(ROOT + '/**/*.md', recursive=True) if '/chapters/' not in f}
known = []
kf = ROOT + '/tools/cite_check_known.tsv'
if os.path.exists(kf):
    for line in open(kf, encoding='utf-8'):
        if line.strip() and not line.startswith('#'):
            p, q, why = line.rstrip('\n').split('\t')
            known.append((p, norm(q)))

def nums(seg, pat):
    out = []
    for m in re.finditer(pat + r'\s*(\d{1,4})((?:\s*[–-]\s*\d{1,4})?)((?:\s*(?:,|and)\s*\d{1,4}(?:\s*[–-]\s*\d{1,4})?)*)', seg):
        a = int(m.group(1))
        if m.group(2):
            b = int(re.search(r'\d+', m.group(2)).group()); out += list(range(a, b + 1)) if 0 < b - a <= 15 else [a, b]
        else: out.append(a)
        for x in re.findall(r'(\d{1,4})(?:\s*[–-]\s*(\d{1,4}))?', m.group(3)):
            c = int(x[0]); out += list(range(c, int(x[1]) + 1)) if x[1] and 0 < int(x[1]) - c <= 15 else [c]
    return out


def bad(c):
    # a pairing that runs between two separate quotes: starts or ends with space/punctuation
    return (not c) or c[0] in ' ;:,).]' or c[-1] == ' ' or '\n' in c
def pair_quotes(line):
    """Pair straight and curly double quotes; a stray quote (an excerpt cut mid-speech) is skipped
    instead of shifting every later pair."""
    pos = [i for i, ch in enumerate(line) if ch in '"“”']
    qs, out, last, i = [], [], 0, 0
    while i + 1 < len(pos):
        a, b = pos[i], pos[i + 1]
        c = line[a + 1:b]
        if bad(c) or (line[a] == '”') or (line[b] == '“'):
            i += 1; continue
        if len(c) >= 12:
            out.append(line[last:a]); out.append(f'\x00{len(qs)}\x00'); qs.append(c); last = b + 1
        i += 2
    out.append(line[last:])
    return qs, ''.join(out)

def split_top(s):
    """Split a record line into segments at | and <br> always, and at ; only outside brackets."""
    out, cur, depth, i = [], [], 0, 0
    while i < len(s):
        ch = s[i]
        if s.startswith('<br>', i): out.append(''.join(cur)); cur = []; i += 4; continue
        if ch in '([': depth += 1
        elif ch in ')]': depth = max(0, depth - 1)
        if ch == '|' or (ch == ';' and depth == 0):
            out.append(''.join(cur)); cur = []; depth = 0 if ch == '|' else depth
        else: cur.append(ch)
        i += 1
    out.append(''.join(cur))
    return out

QRE = re.compile(r'"([^"\n]{12,400})"|“([^”\n]{12,400})”')
files = [f for f in glob.glob(ROOT + '/foundation/*.md') + glob.glob(ROOT + '/characters/*.md')
         + glob.glob(ROOT + '/canon/study/*.md') + [ROOT + '/STORY.md'] if not f.endswith('/SARA.md')]
uncited = 0
located = {}
res = {k: [] for k in ('OK', 'KNOWN', 'OURS-AS-CH', 'ELSEWHERE', 'NO-TEXT', 'MISSING', 'NOWHERE', 'FOOTER-ONLY', 'LOG-ONLY')}
for f in sorted(files):
    rel = os.path.relpath(f, ROOT)
    for ln, line in enumerate(open(f, encoding='utf-8'), 1):
        qs, masked = pair_quotes(line)
        for seg in split_top(masked):
            ids = [int(x) for x in re.findall(r'\x00(\d+)\x00', seg)]
            if not ids: continue
            cc = nums(seg, r'(?<![A-Za-z])Ch\.'); oc = nums(seg, r'Chapters?')
            if not cc and not oc:  # a table row often cites in its last cell: fall back to the whole line
                cc = nums(masked, r'(?<![A-Za-z])Ch\.'); oc = nums(masked, r'Chapters?')
            if not cc and not oc:
                for i in ids:
                    q = qs[i]
                    parts = [dedup(norm(p)) for p in re.split(r'\.\.\.|…|~~|(?<=[.!?])\s+', q) if len(norm(p).split()) >= 3]
                    if not parts: continue
                    uncited += 1
                    def inn(t): return all(p in t for p in parts)
                    if inn(allbody): w = 'our chapters'
                    elif inn(allcanon): w = 'local canon'
                    elif inn(allours):
                        if any(p == rel and kq in norm(q) for p, kq in known): res['KNOWN'].append((rel, ln, q[:110])); continue
                        res['FOOTER-ONLY'].append((rel, ln, q[:110])); continue
                    elif inn(allcanon): w = 'local canon'
                    elif inn(aw): w = 'AUTHOR_WORDS'
                    elif inn(tooltext): w = 'tools'
                    elif any(r != rel and r not in LOGS and inn(t) for r, t in recs.items()): w = 'another record'
                    elif any(r != rel and inn(t) for r, t in recs.items()):
                        if any(p == rel and kq in norm(q) for p, kq in known): res['KNOWN'].append((rel, ln, q[:110])); continue
                        res['LOG-ONLY'].append((rel, ln, q[:110])); continue
                    elif any(p == rel and kq in norm(q) for p, kq in known): res['KNOWN'].append((rel, ln, q[:110])); continue
                    else: res['NOWHERE'].append((rel, ln, q[:110])); continue
                    located[w] = located.get(w, 0) + 1
                continue
            for i in ids:
                q = qs[i]
                parts = [dedup(norm(p)) for p in re.split(r'\.\.\.|…|~~|(?<=[.!?])\s+', q) if len(norm(p).split()) >= 3]  # a quote stitched across a speech tag is checked sentence by sentence
                if not parts: continue
                item = (rel, ln, q[:110])
                def found(texts): return all(any(p in t for t in texts) for p in parts)
                if (cc and found([canon[c] for c in cc if c in canon])) or (oc and found([oursbody[c] for c in oc if c in oursbody])):
                    res['OK'].append(item); continue
                if any(p == rel and kq in norm(q) for p, kq in known): res['KNOWN'].append(item); continue  # only what fails the text check
                if cc and found([ours[c] for c in cc if c in ours]) and not found([allcanon]):
                    res['OURS-AS-CH'].append(item + (cc,)); continue
                if found([allcanon]):
                    where = [n for n in sorted(canon) if found([canon[n]])][:4]
                    if cc and any(c not in canon for c in cc) and not any(c in canon for c in cc):
                        res['NO-TEXT'].append(item + (cc, 'also in local', where)); continue
                    res['ELSEWHERE'].append(item + (cc or oc, 'found in', where)); continue
                if cc and not any(c in canon for c in cc):
                    res['NO-TEXT'].append(item + (cc,)); continue
                if oc and found([ours[c] for c in oc if c in ours]):
                    res['FOOTER-ONLY'].append(item + (oc,)); continue
                if found([allours]):
                    res['OURS-AS-CH'].append(item + (cc or oc, 'ours, other chapter')); continue
                res['MISSING'].append(item + (cc or oc,))
for k, v in res.items():
    print(f'{k}: {len(v)}')
    if k not in ('OK', 'KNOWN') or '-v' in sys.argv:
        for x in v: print('   ', x)
print(f'(no chapter cited: {uncited} quotes of three or more words; located, not attributed: '
      + ', '.join(f'{v} in {k}' for k, v in sorted(located.items())) + '; the rest are in NOWHERE or KNOWN above)')
sys.exit(1 if any(res[k] for k in ('OURS-AS-CH', 'ELSEWHERE', 'NO-TEXT', 'MISSING', 'NOWHERE', 'FOOTER-ONLY', 'LOG-ONLY')) else 0)
