import re,sys,glob
sys.path.insert(0,'tools')
QUOTE=re.compile(r'["“][^"”]*["”]')
INAN=r"(cold|heat|warmth|silence|quiet|wind|light|air|blood|voice|smile|grin|laugh|fury|anger|rage|fear|hope|word|words|name|room|night|dark|darkness|dawn|morning|sky|frost|ice|fire|flame|candle|candles|lamp|thread|current|sword|sheath|pressure|aura|pain|thought|question|silence|look|gaze|eyes|face|heart|chest|body|meridians|veins|street|city|house|court|courtyard|hall|stone|stones|grass|lantern|shadow|footsteps|sound|noise|tea|wine|soup|pearl|token|jade|banner|screen|window|door|gate)"
HUMAN=r"(knew|decided|answered|told|asked|waited|remembered|wanted|learned|listened|refused|went looking|made up its mind|meant|said|spoke|chose|understood|forgot|believed|wondered|hesitated|agreed|argued|watched|kept (its|their) promise|held its breath|found (them|him|her|nothing|no)|had nowhere|had no right|had always known|did not ask|asked permission|recognised|recognized)"
PATS=[
 ("PERSONIFY", re.compile(r"\b(the|her|his|its|their|that|this)\s+(\w+\s+)?"+INAN+r"\s+"+HUMAN+r"\b",re.I)),
 ("VAGUE", re.compile(r"\b(something|somewhere|someone)\s+(in|moved|crossed|went|stirred|old|cold|close|like|that|surfaced|shifted|changed|flickered|passed|rose|broke|cracked|eased|loosened|tightened|settled)\b",re.I)),
 ("WENT", re.compile(r"\b(went|gone|go|going)\s+(still|quiet|out|flat|thin|soft|far away|cold|hard|small|tight|very still)\b",re.I)),
 ("THINNED", re.compile(r"\b(smile|grin|voice|laugh|face|eyes)\s+(thinned|cooled|curdled|cracked|sharpened|softened|darkened|dimmed|faded|died|went out|broke)\b",re.I)),
 ("ABSTRACT", re.compile(r"\b(the weight of|the shape of|the edge of (his|her) (voice|smile)|the colour of (cold|anger)|a kind of|some kind of|the sort of|the way (a|an|the)\s+\w+\s+(is|does|looks|steps|opens))\b",re.I)),
 ("NARR_ELLIPSIS", None),
 ("FRAG", None),
 ("POLY", None),
]
def sents(prose):
    for para in prose.split("\n"):
        p=para.strip()
        if not p or p.startswith(("#","|","<!--","- ")) or p=="* * *": continue
        for s in re.split(r"(?<=[.!?…])\s+(?=[A-Z\"“*])",p):
            yield s
def scan(prose):
    out=[]
    for s in sents(prose):
        n=QUOTE.sub(" ",s)
        for k,rx in PATS:
            if rx is None: continue
            if rx.search(n): out.append((k,s))
        if "…" in n and not n.strip().startswith("*") and len(n.split())>3: out.append(("NARR_ELLIPSIS",s))
        w=n.split()
        if 1<=len(w)<=4 and not re.search(r"\b(said|asked|says|replied|whispered|murmured|hissed|shouted|called)\b",n) and not s.startswith('"') and not s.startswith("“") and not s.startswith("*") and len(s.split())==len(w):
            out.append(("FRAG",s))
        if len(re.findall(r"\band\b",n))>=4: out.append(("POLY",s))
    return out
if __name__=="__main__":
    import _common as C
    mode=sys.argv[1] if len(sys.argv)>1 else "chapters"
    if mode=="canon":
        tot={}
        for f in sorted(glob.glob("Sara/study/novel/en/atg_ch*.txt"))[3:36]:
            t=open(f).read().replace("’","'").replace("“",'"').replace("”",'"')
            w=len(t.split()); h=scan(t); c={}
            for k,_ in h: c[k]=c.get(k,0)+1
            print(f[-8:-4], w, {k:round(v*1000/w,2) for k,v in c.items()})
    else:
        want=set(int(x) for x in sys.argv[2:]) if len(sys.argv)>2 else None
        for c in C.chapters(False):
            if want and c.num not in want: continue
            p=c.prose; w=len(C.words(p)); h=scan(p); cnt={}
            for k,_ in h: cnt[k]=cnt.get(k,0)+1
            print(f"== Ch{c.num:02d} {w}w", {k:round(v*1000/w,2) for k,v in cnt.items()})
            if mode=="list":
                for k,s in h: print(f"  {k}: {s[:230]}")
