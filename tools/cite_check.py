#!/usr/bin/env python3
"""tools/cite_check.py — W-155: every quoted canon line in foundation/, characters/ and STORY.md
is looked up in the chapter it cites (private English text, Sara/study/novel/en).

Report only (not a run_all layer). Each quote in "double quotes" in a segment that cites Ch.N
is searched in canon Ch.N (normalised); quotes of our own chapters, typo-level matches, quotes found
in a different canon chapter, and quotes found nowhere are listed separately. A quote found nowhere is
either an old wording quoted on purpose (a correction log), the Chinese rendered, or a defect to fix.
Run it before writing any canon quote or citation into a record (L94).
"""
import re,glob,os
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
EN=ROOT+'/Sara/study/novel/en'
def norm(s):
    s=s.replace('’',"'").replace('‘',"'").replace('“','"').replace('”','"').replace('…','...')
    s=re.sub(r'\s+([.,!?;:])',r'\1',s)
    s=re.sub(r'[^a-z0-9 ]',' ',s.lower()); return re.sub(r'\s+',' ',s).strip()
canon={}
for f in glob.glob(EN+'/atg_ch*.txt'):
    n=int(re.search(r'atg_ch(\d+)',f).group(1)); canon[n]=norm(open(f,encoding='utf-8',errors='ignore').read())
files=glob.glob(ROOT+'/foundation/*.md')+glob.glob(ROOT+'/characters/*.md')+[ROOT+'/STORY.md']
files=[f for f in files if not f.endswith('SARA.md')]
miss=[];ok=0;skipped=0
for f in files:
    for ln,line in enumerate(open(f,encoding='utf-8'),1):
        # segments: split by ; or | to keep quote near its citation
        for seg in re.split(r'[|;]',line):
            cites=[int(x) for x in re.findall(r'Ch\.\s*(\d{1,4})(?![\d–-])',seg)]
            rng=re.findall(r'Ch\.\s*(\d{1,4})[–-](\d{1,4})',seg)
            for a,b in rng:
                a,b=int(a),int(b)
                if b-a<=12: cites+=list(range(a,b+1))
            more=re.findall(r'Ch\.\s*\d{1,4}((?:,\s*\d{1,4})+)',seg)
            for m in more: cites+=[int(x) for x in re.findall(r'\d+',m)]
            if not cites: continue
            quotes=re.findall(r'"([^"]{12,200})"',seg)+re.findall(r'“([^”]{12,200})”',seg)
            for q in quotes:
                nq=norm(q)
                if len(nq.split())<3: continue
                local=[c for c in cites if c in canon]
                if not local: skipped+=1; continue
                # allow ellipsis-split pieces
                parts=[p for p in re.split(r'\.\.\.|…',q) if len(norm(p).split())>=3] or [q]
                found=all(any(norm(p) in canon[c] for c in local) for p in parts)
                if found: ok+=1
                else: miss.append((os.path.relpath(f,ROOT),ln,local,q[:120]))
print('ok',ok,'skipped(no local text)',skipped,'MISS',len(miss))
for m in miss: print(m)

# ---- refine
ours=norm(' '.join(open(f,encoding='utf-8').read() for f in glob.glob(ROOT+'/chapters/*.md')))
def dedup(s): return re.sub(r'\b(\w+)( \1\b)+',r'\1',s)
allcanon=' '.join(canon.values())
real=[];ourq=[];fuzzy=[];elsewhere=[]
for (f,ln,local,q) in miss:
    parts=[p for p in re.split(r'\.\.\.|…|~~',q) if len(norm(p).split())>=3] or [q]
    if all(norm(p) in ours for p in parts): ourq.append((f,ln,q)); continue
    if all(any(dedup(norm(p)) in dedup(canon[c]) for c in local) for p in parts): fuzzy.append((f,ln,q)); continue
    if all(norm(p) in allcanon for p in parts): elsewhere.append((f,ln,local,q)); continue
    real.append((f,ln,local,q))
print('\nquotes of our own chapters:',len(ourq),' typo-level matches:',len(fuzzy))
print('\nIN CANON BUT A DIFFERENT CHAPTER:',len(elsewhere))
for r in elsewhere: print(' ',r)
print('\nNOT FOUND IN CITED CHAPTER (nor ours):',len(real))
for r in real: print(' ',r)
