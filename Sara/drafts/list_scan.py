"""list_scan.py — sentences that are lists of noun phrases standing for events (W-104)."""
import re,glob,sys
def body(t):
    t=re.sub(r"```card.*?```","",t,flags=re.S); t=re.sub(r"<!--.*?-->","",t,flags=re.S)
    return t.split("## Footer")[0]
V=re.compile(r"\b(\w+ed|was|were|is|are|am|had|has|have|did|does|do|said|says|went|go|goes|came|come|took|take|saw|see|knew|know|felt|feel|made|make|stood|sat|ran|held|left|got|gave|give|put|let|set|told|tell|thought|think|found|kept|keep|heard|began|brought|turned|looked|could|would|should|will|can|might|must|shall|want|wants|need|needs|lay|fell|spoke|wrote|rose|drew|threw|caught|meant|ate|bought|sent|stood|grew|hung|struck|became|shook|broke|chose)\b",re.I)
for f in sorted(glob.glob('chapters/Chapter_*.md')):
    n=f[-5:-3]
    if len(sys.argv)>1 and n not in sys.argv[1:]: continue
    t=body(open(f).read())
    for sent in re.split(r"(?<=[.!?…])\s+|\n+",t):
        w=sent.split()
        if len(w)<12: continue
        c=sent.count(',')+sent.count(';')
        v=len(V.findall(sent))
        if c>=3 and v<=c//2: print(f"Ch{n} [c{c} v{v}]: {sent.strip()[:280]}")
