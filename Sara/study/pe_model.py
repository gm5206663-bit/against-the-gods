"""Profound Energy model (W-163). Reproduces every number in Sara/study/PE_ARITHMETIC_W163.md (retired W-164: a private consistency check, not a definition).

Usage: python3 Sara/study/pe_model.py [ladder|cast|bt|life|yuan|before|all]

All constants are SARA design; each is named and justified in PROFOUND_ENERGY.md,
with the canon line it is fitted to. Change a constant here and in the file together.
"""
import sys

REALMS = ["Elementary", "Nascent", "True", "Spirit", "Earth", "Sky", "Emperor", "Tyrant", "Sovereign"]
LV_V, LV_R = 1.15, 1.04                       # one level: volume x1.15, density x1.04
RM_V = 1.10                                   # one realm gate: volume x1.10
RM_R = {1: 2.0, 2: 2.0, 3: 2.0, 4: 2.0, 5: 2.5, 6: 3.0, 7: 3.5, 8: 4.0}   # density at the gate INTO realm r
WALL_LV = {0: 0.00, 1: 0.05, 2: 0.10, 3: 0.15, 4: 0.25, 5: 0.35, 6: 0.50, 7: 0.70, 8: 1.00}
WALL_GATE = {1: 0.00, 2: 0.25, 3: 0.40, 4: 0.60, 5: 0.80, 6: 1.20, 7: 1.60, 8: 2.00}
PI0 = 0.80                                    # ordinary purity
RECOVER_H = 24.0                              # ordinary (10 entrances, factor 1, open land): empty to full
C_IN, ALPHA, ELEM = 1/330, 0.76, 0.30         # intake, fitted to Ch.73 and Ch.80
BREATH_S = 4                                  # one breath, in seconds


def std(realm, level):
    """standard (ordinary) volume and density at realm index and level 1-10"""
    V, R = 1.0, 1.0
    for r in range(realm + 1):
        if r > 0:
            V *= RM_V
            R *= RM_R[r]
        top = level if r == realm else 10
        for _ in range(1, top):
            V *= LV_V
            R *= LV_R
    return V, R


def ps(V, R, pi=PI0):
    return V * R * pi / PI0


def ladder():
    print("| Realm · level | Volume (fills) | Density | Profound Strength (measures) | × the row above | wall to enter (extra %) |")
    print("|---|---|---|---|---|---|")
    prev = None
    for r, name in enumerate(REALMS):
        for l in (1, 5, 10):
            V, R = std(r, l)
            p = ps(V, R)
            wall = WALL_GATE.get(r, 0) if l == 1 else WALL_LV[r]
            print(f"| {name} {l} | {V:,.2f} | {R:,.2f} | {p:,.1f} | {'' if prev is None else f'{p/prev:.2f}'} | {wall*100:.0f} |")
            prev = p


def person(name, realm, level, n, m, vmul, rmul, pi, sheath=0.0):
    V, R = std(realm, level)
    V *= vmul
    R *= rmul
    p = ps(V, R, pi)
    q = n / 100 * m                              # share of the reserve that can go out in one breath
    return dict(name=name, realm=f"{REALMS[realm]} {level}", n=n, m=m, V=V, R=R, pi=pi, PS=p,
                q=q, out=p * q, stroke=p * q * 0.5, sheath=p * sheath)


def recover_hours(n, m, E):
    return RECOVER_H * (10 / (n * m)) / E


def intake(PS, n, E, A, elementary=False):
    return C_IN * (n / 10) * E * A * PS ** ALPHA * (ELEM if elementary else 1)


def need(realm, level):
    prev = (realm, level - 1) if level > 1 else (realm - 1, 10)
    p0 = ps(*std(*prev))
    p1 = ps(*std(realm, level))
    wall = WALL_GATE[realm] if level == 1 else WALL_LV[realm]
    return p0, (p1 - p0) + wall * p0


# Yuan. vmul: True Dragon blood x1.30, each Sword Tribulation x1.08. rmul: Talent Tier 1 Perfected x1.20;
# Tier 2 Nascent x1.35 and a realm founded under thunder x1.10. sheath: share of the reserve held in the sheaths.
YUAN_T10 = dict(realm=2, level=10, n=54, m=0.85, vmul=1.30 * 1.08 ** 3, rmul=1.20, pi=0.92, sheath=0.27)
YUAN_S1 = dict(realm=3, level=1, n=54, m=1.25, vmul=1.30 * 1.08 ** 4, rmul=1.35 * 1.10, pi=0.97, sheath=0.43)


def yuan(level):
    d = dict(YUAN_S1)
    d["level"] = level
    return d


CAST = [
    ("Jiang Yuan, True 10 (day 138)", YUAN_T10),
    ("Jiang Yuan, Spirit 1 (day 143)", YUAN_S1),
    ("Jiang Yuan, Spirit 4 (now, day 235)", yuan(4)),
    ("Xia Qingyue, Spirit 3", dict(realm=3, level=3, n=54, m=1.50, vmul=1.0, rmul=1.35, pi=0.95)),
    ("Yun Che, Nascent 1 (canon's path)", dict(realm=1, level=1, n=54, m=1.0, vmul=1.0, rmul=1.30, pi=0.98)),
    ("Xiao Lie, Spirit 10", dict(realm=3, level=10, n=13, m=1.0, vmul=1.0, rmul=1.0, pi=0.80)),
    ("Ling Jie, Spirit 1", dict(realm=3, level=1, n=18, m=1.15, vmul=1.05, rmul=1.15, pi=0.86)),
    ("an ordinary inner disciple, Spirit 1", dict(realm=3, level=1, n=14, m=1.05, vmul=1.0, rmul=1.10, pi=0.83)),
    ("Fang Lie, Spirit 3", dict(realm=3, level=3, n=14, m=1.05, vmul=1.0, rmul=1.10, pi=0.83)),
    ("Shao Kuan, Spirit 4", dict(realm=3, level=4, n=15, m=1.05, vmul=1.0, rmul=1.10, pi=0.83)),
    ("Zhuang Yifan, Spirit 7", dict(realm=3, level=7, n=16, m=1.10, vmul=1.0, rmul=1.10, pi=0.85)),
    ("Ling Yun, Earth 1", dict(realm=4, level=1, n=20, m=1.20, vmul=1.10, rmul=1.15, pi=0.88)),
    ("Zhuang Kui, Earth 5", dict(realm=4, level=5, n=16, m=1.05, vmul=1.0, rmul=1.10, pi=0.85)),
    ("Han Song, Earth 8", dict(realm=4, level=8, n=15, m=1.05, vmul=1.0, rmul=1.10, pi=0.85)),
]


def cast():
    s1 = ps(*std(3, 1))
    print("| Person | Realm | Entrances | Meridians | Volume (fills) | Density | Purity | Profound Strength (measures) | ÷ standard Spirit 1 | Flow (share of reserve per breath) | Full stroke (measures) | Empty to full at the Villa |")
    print("|---|---|---|---|---|---|---|---|---|---|---|---|")
    for name, d in CAST:
        p = person(name, **d)
        h = recover_hours(p['n'], p['m'], 1.6)
        print(f"| {name} | {p['realm']} | {p['n']} | {p['m']:.2f} | {p['V']:,.1f} | {p['R']:,.2f} | {p['pi']:.2f} | {p['PS']:,.0f} | {p['PS']/s1:.2f} | {p['q']*100:.1f}% | {p['stroke']:,.0f} | {int(h)} h {round((h-int(h))*60):02d} min |")


def breakthrough():
    a = person("T10", **YUAN_T10)
    b = person("S1", **YUAN_S1)
    sa = ps(*std(2, 10))
    sb = ps(*std(3, 1))
    for k in ("V", "R", "pi", "PS", "q", "out", "stroke", "sheath"):
        print(f"{k:7s} before {a[k]:12,.3f}  after {b[k]:12,.3f}  x{b[k]/a[k]:6.2f}")
    print("vs standard same level: before %.2f  after %.2f" % (a['PS'] / sa, b['PS'] / sb))
    print("standard True 10 PS %.1f, standard Spirit 1 PS %.1f" % (sa, sb))
    for E, lab in ((1.6, "Villa courtyard"), (4.0, "Sky Vein Chamber")):
        print("recovery %s: before %.2f h  after %.2f h" % (lab, recover_hours(54, .85, E), recover_hours(54, 1.25, E)))
    print("per sheath: before %.1f  after %.1f" % (a['sheath'] / 54, b['sheath'] / 54))
    A1 = 1.20 * 1.25 * 1.10 * 1.55  # Tier 1 talent factor 1.25
    print("intake/day courtyard: before %.1f  after %.1f" % (intake(a['PS'], 54, 1.6, A1), intake(b['PS'], 54, 1.6, yuan_A())))


def lifetimes():
    """age at entering each realm; Elementary 1 reached at ten (the first fill, Ch.47)"""
    for label, n, E, A in (("ordinary: 10 entrances, open land, a common art", 10, 1.0, 1.0),
                           ("talented: 15 entrances, good land, a sect art (fits Ch.80's speaker)", 15, 1.2, 1.1),
                           ("ordinary in thin land (0.7, as Floating Cloud City)", 10, 0.7, 1.0)):
        age = 10 * 365
        out = []
        for r in range(0, 6):
            for l in range(1, 11):
                if r == 0 and l == 1:
                    continue
                p0, nd = need(r, l)
                prev_realm = r if l > 1 else r - 1
                age += nd / intake(p0, n, E, A, elementary=(prev_realm == 0))
                if l == 1:
                    out.append(f"{age/365:.1f}")
        print("|", label, "|", " | ".join(out), "|")


YUAN_A = dict(art=1.20, talent2=1.50, blood=1.10, cores_and_fights=1.55)
YUAN_WALL = 0.5   # the Adaptation Talent: the work spent pressing on a wall is kept (TALENT "walls break wide")


def yuan_A():
    A = 1.0
    for v in YUAN_A.values():
        A *= v
    return A


def yuan_days(start_day=219):
    A = yuan_A()
    print("Yuan A =", round(A, 3))
    actual = {2: (143, 172), 3: (172, 194), 4: (194, 219)}
    day = start_day
    for lv in range(2, 12):
        if lv <= 10:
            d0 = person("x", **yuan(lv - 1))
            d1 = person("x", **yuan(lv))
            nd = (d1['PS'] - d0['PS']) + YUAN_WALL * WALL_LV[3] * d0['PS']
            label = f"Spirit {lv-1} → {lv}"
        else:
            d0 = person("x", **yuan(10))
            nd = d0['PS'] * (ps(*std(4, 1)) / ps(*std(3, 10)) - 1) + YUAN_WALL * WALL_GATE[4] * d0['PS']
            label = "Spirit 10 → Earth 1 (the fifth Sword Tribulation)"
        I = intake(d0['PS'], 54, 1.6, A)
        days = nd / I
        if lv in actual:
            a0, a1 = actual[lv]
            print(f"| {label} | {nd:,.0f} | {I:,.1f} | {days:.1f} | day {a0} → day {a1}: {a1-a0} days (page) |")
        else:
            day += days
            print(f"| {label} | {nd:,.0f} | {I:,.1f} | {days:.1f} | about day {day:.0f} (forward) |")


def yuan_true(levels, n, E, A, sheath_share=0.0):
    """days per True level for Yuan before the tribulation (Talent Tier 1)"""
    out = []
    for lv in levels:
        d0 = dict(YUAN_T10); d0['level'] = lv - 1; d0['n'] = n
        d1 = dict(YUAN_T10); d1['level'] = lv; d1['n'] = n
        p0 = person('x', **d0)['PS']; p1 = person('x', **d1)['PS']
        nd = (p1 - p0) + YUAN_WALL * WALL_LV[2] * p0
        out.append(nd / (intake(p0, n, E, A) * (1 - sheath_share)))
    return out


def before():
    A_home = 1.20 * 1.10 * 1.10 * 0.50      # art, Talent Tier 1 unperfected, blood, small stores
    d = yuan_true((2, 3), 40, 0.6, A_home, 0.4)
    print("Floating Cloud, True 1->2->3: days", [round(x) for x in d], "total years %.1f" % (sum(d) / 365))
    A_villa = 1.20 * 1.25 * 1.10           # no cores
    A_cores = A_villa * 1.55
    d1 = yuan_true((6, 7, 8), 54, 1.6, A_villa)
    d2 = yuan_true((9, 10), 54, 1.6, A_cores)
    print("Villa True 5->8 (no cores):", [round(x, 1) for x in d1], " True 8->10 (cores):", [round(x, 1) for x in d2], " total", round(sum(d1) + sum(d2)))
    s = lambda r, l: ps(*std(r, l))
    print("True 9 / True 2 = %.2f; Earth 3 / True 10 = %.1f" % (s(2, 9) / s(2, 2), s(4, 3) / s(2, 10)))
    y2 = person('x', **yuan(1)); ly = person('x', **dict(realm=4, level=1, n=20, m=1.20, vmul=1.10, rmul=1.15, pi=0.88))
    f = (ly['R'] / y2['R']) ** 0.5
    print("Spirit 1 Yuan (Chapter 20) stroke %.0f density %.2f; Ling Yun stroke %.0f density %.2f; ratio dens %.2f; clash %.0f vs %.0f = %.2f" % (
        y2['stroke'], y2['R'], ly['stroke'], ly['R'], ly['R'] / y2['R'], ly['stroke'] * f, y2['stroke'] / f, ly['stroke'] * f / (y2['stroke'] / f)))


if __name__ == "__main__":
    s = sys.argv[1] if len(sys.argv) > 1 else "all"
    for key, fn in (("ladder", ladder), ("cast", cast), ("bt", breakthrough), ("life", lifetimes), ("yuan", yuan_days), ("before", before)):
        if s in ("all", key):
            fn()
            print()
