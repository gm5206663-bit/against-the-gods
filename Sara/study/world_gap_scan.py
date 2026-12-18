#!/usr/bin/env python3
"""Sara/study/world_gap_scan.py: study scan for W-161, report only.

The author (W-161), on Zhuang Kui's "killed nine wolves" (Chapter 22 Part 1):
"when i read this, i feel like I'm reading normal World… There is no normal
wolves… there name of type, rank and others All things… not in just beast name
but writing style and others All things."

None of the gates see this fault. term_check makes a capitalised name earn a
Ledger row, and the WRITING rules since W-98 remove figures and padding. A
generic noun ("wolf", "herbs", "the practice ground", "a man") costs nothing and
passes every check. This scan lists the lines where the world's things are
named as if this were an ordinary world:

  A  creature   wolf/beast/horse/mule/bird… where the paragraph gives no species
                name, no "Profound Beast" and no realm
  B  medicine   herbs/medicine/pills/powder/pellets with no capitalised name in
                the sentence
  C  weapon     sword/blade/dagger/spear/knife with no name and no grade in the
                sentence (Hengliu counts as a name)
  D  place      the Villa's and the clans' places and offices under generic
                names (practice ground, main peak, southern valleys, pellet store…)
  E  person     a man / men / a boy / a youth / a servant / a guard / an elder
                with no name, realm or title in the sentence
  F  daily      diary time and household texture (morning, dawn, breakfast,
                buns, porridge, tea): counted per chapter, not listed
  G  lens       canon's power-measuring narration ("a mere", "impossible",
                "how could", "genius", "number one", "shocked", "terrifying",
                "extremely"…): counted per chapter against canon Ch.1–260

Prose only: footers, headers and table rows are skipped. A listed line is a
place to read, not proof of a fault: canon itself says "wild wolf" for a normal
beast (Ch.42) and rides horses at the wedding (Ch.2–5).

Usage: python3 Sara/study/world_gap_scan.py [--lines]
"""
import glob
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
FOOT = re.compile(r'^(- |[A-Z][A-Z /]+:|#|\|)')

CREATURE = r'\b(wolf|wolves|beasts?|horses?|mules?|birds?|snakes?|serpents?|(?<=a )bear|(?<=the )bear|boars?|tigers?|eagles?|hawks?|crows?|dogs?|foxes|fox|deer|insects?|creatures?)\b'
SPECIES = r'(Ironback Blue Wol|Wild Wol|Profound Beast|Profound beast|Flame Dragon|Profound Realm|first-rank|level of the|Profound horse|profound horse|zhengtu|Black Wolf|Sky Wolf)'
MED = r'\b(herbs?|medicine|pills?|powders?|pellets?|elixirs?|salve|ointment)\b'
WEAPON = r'\b(swords?|blades?|daggers?|spears?|knives|knife|sabres?|sabers?)\b'
WEAPON_NAMED = r'(Hengliu|Profound Artifact|Spirit Profound|Earth Profound|Sky Profound|grade|Sword Art|Heaven\'s Might|Dragon|Scarlet Flame Sword|sword aura|Sword Intent|Sword Heart|[A-Z][a-z]+ [A-Z][a-z]+ Sword)'
PLACE = r'\b(practice ground|training grounds?|trial grounds?|main peak|southern valleys?|outer valleys?|inner ground|closed ground|pellet store|forging hall|cultivation room|cultivation chamber|steward\'s lodge|beast stewards?|beast register|the register|infirmary|physician\'s hall|feed store|stable yard|the lodge|the store|the summit|the terrace|the slope)\b'
PERSON = r'\b(a man|the man|men|a boy|the boy|boys|a youth|the youth|a servant|servants|a guard|guards|an elder|the elder|an old man|a woman|a girl)\b'
PERSON_NAMED = r'(Profound Realm|level|Elder [A-Z]|Senior|Junior|Young Master|Clan Master|Villa Master|disciple|[A-Z][a-z]+ [A-Z][a-z]+)'
DAILY = r'\b(morning|mornings|dawn|breakfast|buns?|porridge|tea|lunch|supper|dinner)\b'
LENS = r'\b(a mere|merely|impossible|how could|genius|number one|shock(?:ed|ing)?|stunned|dumbfounded|stupefied|terrif\w*|frighten\w*|extreme\w*|colossal|incomparabl\w*|unprecedented|heaven-defying|monstrous|complexion)\b'


def sentences(p):
    return re.split(r'(?<=[.!?…"])\s+', p)


def scan_text(paras):
    rows = {k: [] for k in 'ABCDE'}
    for ln, p in paras:
        if re.search(CREATURE, p, re.I) and not re.search(SPECIES, p):
            rows['A'].append((ln, p))
        for s in sentences(p):
            if re.search(MED, s, re.I) and not re.search(r'[A-Z][a-z]+ [A-Z][a-z]+ (Pellet|Pill|Powder|Vine|Flower|Grass|Medicine)s?|[A-Z][a-z]+ (Pellet|Pill|Powder)s?', s):
                rows['B'].append((ln, s))
            if re.search(WEAPON, s, re.I) and not re.search(WEAPON_NAMED, s):
                rows['C'].append((ln, s))
            if re.search(PLACE, s, re.I):
                rows['D'].append((ln, s))
            if re.search(PERSON, s) and not re.search(PERSON_NAMED, s):
                rows['E'].append((ln, s))
    return rows


def main():
    show = '--lines' in sys.argv
    tot = {k: 0 for k in 'ABCDEFG'}
    words_all = 0
    out = []
    for f in sorted(glob.glob(os.path.join(ROOT, 'chapters', '*.md'))):
        paras = [(i, p) for i, p in enumerate(open(f, encoding='utf-8').read().split('\n'), 1)
                 if p.strip() and not FOOT.match(p)]
        text = ' '.join(p for _, p in paras)
        w = len(text.split())
        words_all += w
        rows = scan_text(paras)
        daily = len(re.findall(DAILY, text, re.I))
        lens = len(re.findall(LENS, text, re.I))
        name = os.path.basename(f)[:-3]
        out.append((name, w, {k: len(v) for k, v in rows.items()}, daily, lens, rows))
        for k in 'ABCDE':
            tot[k] += len(rows[k])
        tot['F'] += daily
        tot['G'] += lens

    canon = ''
    for f in glob.glob(os.path.join(ROOT, 'Sara', 'study', 'novel', 'en', 'atg_ch*.txt')):
        n = int(re.search(r'ch(\d+)', f).group(1))
        if n <= 260:
            canon += open(f, encoding='utf-8').read().replace('\u2019', "'") + '\n'
    cw = len(canon.split()) or 1
    c_daily = len(re.findall(DAILY, canon, re.I)) * 1000 / cw
    c_lens = len(re.findall(LENS, canon, re.I)) * 1000 / cw

    print(f'{"chapter":22}{"words":>7}{"A beast":>9}{"B med":>7}{"C weap":>8}{"D place":>9}{"E pers":>8}{"F daily/1k":>12}{"G lens/1k":>11}')
    for name, w, c, daily, lens, _ in out:
        print(f'{name:22}{w:7}{c["A"]:9}{c["B"]:7}{c["C"]:8}{c["D"]:9}{c["E"]:8}{daily*1000/w:12.2f}{lens*1000/w:11.2f}')
    print(f'{"TOTAL":22}{words_all:7}{tot["A"]:9}{tot["B"]:7}{tot["C"]:8}{tot["D"]:9}{tot["E"]:8}'
          f'{tot["F"]*1000/words_all:12.2f}{tot["G"]*1000/words_all:11.2f}')
    print(f'{"canon Ch.1-260":22}{cw:7}{"":9}{"":7}{"":8}{"":9}{"":8}{c_daily:12.2f}{c_lens:11.2f}')
    if show:
        lab = {'A': 'creature', 'B': 'medicine', 'C': 'weapon', 'D': 'place', 'E': 'person'}
        for name, w, c, daily, lens, rows in out:
            for k in 'ABCDE':
                for ln, s in rows[k]:
                    print(f'{name}:{ln}\t{lab[k]}\t{s[:220]}')
    return 0


if __name__ == '__main__':
    sys.exit(main())
