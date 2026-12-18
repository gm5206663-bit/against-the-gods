#!/usr/bin/env python3
"""Keyword in context over the local canon text (Sara/study/novel/en). Report only.
Usage: canon_kwic.py 'regex' [per_chapter] [max_hits] [width]
Or exec() the part before __main__ and call kw(pat, maxper, maxn, w, rng=(lo, hi))."""
import re,glob,sys,os
C={}
for f in glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)),'novel','en','atg_ch*.txt')):
    n=int(re.search(r'ch(\d+)',f).group(1)); C[n]=re.sub(r'\s+',' ',open(f).read().replace('’',"'").replace('“','"').replace('”','"').replace(' .','.'))
def kw(pat,maxper=2,maxn=40,w=200,rng=(1,10**5)):
    out=0
    for n in sorted(C):
        if not rng[0]<=n<=rng[1]: continue
        k=0
        for m in re.finditer(pat,C[n]):
            print(f'[{n}] …{C[n][max(0,m.start()-w):m.end()+w]}…'); k+=1; out+=1
            if k>=maxper: break
        if out>=maxn: break
if __name__=='__main__':
    kw(sys.argv[1],int(sys.argv[2]) if len(sys.argv)>2 else 1,int(sys.argv[3]) if len(sys.argv)>3 else 30,int(sys.argv[4]) if len(sys.argv)>4 else 180)
