#!/usr/bin/env python3
"""Check every "quoted" canon phrase in a study file against the chapters cited on the same line.
Usage: quote_check.py FILE   (report only; exit 1 if any quote is not found)"""
import re,glob,sys
def norm(s):
    s=s.replace('\u2018',"'").replace('\u2019',"'").replace('\u201c','"').replace('\u201d','"').replace('\u2026','...')
    s=re.sub(r"[^\w']+",' ',s.lower())
    s=re.sub(r"(?<!\w)'|'(?!\w)",' ',s)
    return re.sub(r'\s+',' ',s)
T={int(re.findall(r'\d+',p)[-1]):norm(open(p).read()) for p in glob.glob('Sara/study/novel/en/atg_ch*.txt')}
def chs(line):
    out=set()
    for m in re.finditer(r'Ch\.\s*([\d–\-, ]+)',line):
        for part in re.split(r',\s*',m.group(1)):
            part=part.strip()
            if not part: continue
            if re.match(r'^\d+[–-]\d+$',part):
                a,b=map(int,re.split('[–-]',part)); out|=set(range(a,b+1))
            elif part.isdigit(): out.add(int(part))
    return out
bad=0
for i,line in enumerate(open(sys.argv[1]),1):
    cs=chs(line)
    for q in re.findall(r'"([^"]{12,}?)"(?=[\s,.;:)\]—]|$)',line):
        if not cs: print(f'{i}: NO CITE: {q[:70]}'); bad+=1; continue
        pieces=[norm(x).strip(" '") for x in re.split(r'…|\.\.\.|\[[^\]]*\]',q)]
        pieces=[x for x in pieces if len(x)>=8]
        miss=[x for x in pieces if not any(x in T.get(c,'') for c in cs)]
        if miss: print(f'{i}: NOT IN Ch{sorted(cs)}: {miss[0][:90]}'); bad+=1
print('BAD',bad); sys.exit(1 if bad else 0)
