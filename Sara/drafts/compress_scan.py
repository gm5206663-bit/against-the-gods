"""compress_scan.py — find compressed, figurative phrasing (W-104).
The class: a phrase that stands for an event instead of saying it
("a fairy's word on the Clan Master's ear" = Fairy Chu has told the Clan
Master...). Prints every candidate sentence of every chapter body; judge by hand.
Usage: python3 Sara/drafts/compress_scan.py [chapter numbers...]
"""
import re, sys, glob
BODY_PARTS=r"(word|words|name|voice|eye|eyes|ear|ears|hand|hands|tongue|back|shadow|silence|smile|look|gaze|breath|heart|face|promise|oath|answer|question|anger|fear|grief|shame|hatred|pride|warmth|cold|calm|weight)"
PREP=r"(on|over|in|across|between|behind|at|against|under|above|around|upon|inside)"
P={
 'METONYMY': re.compile(r"\b\w+(?:'s|s') (?:own )?"+BODY_PARTS+r" "+PREP+r" (?:the |a |an |his |her |their |my |your |our |its |this |that )?\w+", re.I),
 'HAVE_ABSTRACT': re.compile(r"\b(have|has|had|with|carry|carries|carried|keep|keeps|kept|hold|holds|held|left)\b (?:a |an |the |his |her |their )?\w+(?:'s)? (word|name|promise|silence|oath|favour|shadow|weight|debt) (on|in|over|at|behind)\b", re.I),
 'ABSTRACT_AGENT': re.compile(r"\b(the )?(silence|quiet|word|news|name|fear|grief|anger|shame|hatred|cold|warmth|calm|joy|pride|doubt|hope|rumour|the city|the hall|the courtyard|the crowd|the room|the house|the clan)\s+(went|fell|hung|settled|spread|ran|filled|sat|lay|stood|waited|carried|held|reached|followed|turned|answered|swallowed|watched|knew|remembered|breathed|closed|opened|broke|died|grew|leaned|pressed|weighed)\b", re.I),
 'GENITIVE': re.compile(r"\b(weight|shape|ghost|edge|taste|colour|color|echo|memory|sound|smell|flavour|thread|line|air) of (a |an |the |his |her |their |that |this )?(smile|voice|word|words|name|grief|anger|fear|silence|laugh|laughter|promise|joke|threat|warning|apology|lie|truth|doubt|pride)\b", re.I),
 'NAME_AS_THING': re.compile(r"\b(his|her|their|my|your|the Villa's|the Villa Master's|a fairy's|Frozen Cloud's)\s+(name|word|title|seal)\s+(was|is|stood|stands|sat|sits|lay|lies|hung|hangs|kept|keeps|guarded|guards|protected|protects|covered|covers)\b", re.I),
 'LIKE_IDIOM': re.compile(r"\b(on (his|her|their) (ear|shoulders)|in (his|her) ear|under (his|her) skin|in (his|her|their) bones|at (his|her) back|over (his|her|their) heads?)\b", re.I),
}
def body(t):
    t=re.sub(r"```card.*?```","",t,flags=re.S); t=re.sub(r"<!--.*?-->","",t,flags=re.S)
    return t.split("## Footer")[0]
nums=sys.argv[1:] or [f"{i:02d}" for i in range(1,30)]
for n in nums:
    fs=glob.glob(f"chapters/Chapter_{int(n):02d}.md")
    if not fs: continue
    t=body(open(fs[0]).read())
    for ln,line in enumerate(t.split("\n"),1):
        for sent in re.split(r"(?<=[.!?…\"])\s+",line):
            for k,r in P.items():
                m=r.search(sent)
                if m: print(f"Ch{int(n):02d} {k}: [{m.group(0)}] {sent.strip()[:220]}")
