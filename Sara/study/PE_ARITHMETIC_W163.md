# PE_ARITHMETIC_W163 (retired; was PROFOUND_ENERGY): what Profound Energy is, how it is measured, and how much each person has

> **RETIRED as a definition (W-164).** This was `foundation/PROFOUND_ENERGY.md` in W-163. The author rejected its manner: "it's not how things do" (`Sara/study/HOW_POWER_IS_TOLD.md`). Its units, constants and multipliers are my inventions, not the world's. It stays here only as a private check that two scenes do not contradict each other in weight. No foundation file quotes it, and nothing in it is a definition. The definition is the new `foundation/PROFOUND_ENERGY.md`.


**Owns: the definition of Profound Energy and of every part of a cultivator that holds, moves, takes in or spends it; the units it is measured in; the realm ladder in numbers; the rules for a clash, a protective layer, recovery and growth; and the measured Profound Energy of every person the story fights with or beside.** Written W-163 because the author asked for it to be defined "properly, extremely", with no "got stronger" anywhere. Yuan's True 10 → Spirit 1 step, quality by quality, is in `BREAKTHROUGHS.md`; what his Sword Intent is, in `SWORD_PATH.md`.

**Labels.** CANON = the novel says it, with the chapter (checked in `Sara/study/novel/en/atg_chNN.txt`, W-163). PAGE = our own chapters say it. USER = the author ruled it. SARA = Sara's design, made to fit every CANON and PAGE line around it; the reason is given beside it.

**Every number in this file comes out of `Sara/study/pe_model.py`.** Run `python3 Sara/study/pe_model.py all` to reproduce them. A constant changed there is changed here in the same pass, never by hand in one place only.

**The numbers never appear in a chapter** (WRITING: no game words, archive 12 §10). Canon measures with kilograms, breaths, steps, levels and "twice as fast" (Ch.37, 57, 162, 185), and so do our chapters. The numbers here are for Sara: they decide what a scene's result must be, so that two scenes never disagree.

---

## 1 · The parts (what each thing is)

| Thing | Definition | Label |
|---|---|---|
| **Profound Energy** | The substance a cultivator stores and spends. The first of it is made from the body's own vitality, pulled into the Profound Veins bit by bit, where it becomes "a sparse profound energy"; when the veins are "filled to the brim" with it, that is Elementary 1 (Ch.47). From then on the veins draw "the vitality of the heavens and earth" from outside and refine it into more (Ch.47: only after entering the Elementary Profound Realm can the veins absorb it) | CANON Ch.47 |
| **Profound Veins** | The vessel that holds Profound Energy. Shaped "like a robust and mature tree with many branches"; each branch has a Profound Entrance on it; the trunk is the core, "the base of all the profound veins", and has no entrances (Ch.46). Breakthroughs widen them: Che's veins visibly expand at each circulation and settle at a new size (Ch.140); a level fills "the newly widened veins" (PAGE, Chapter 18, on Che) | CANON Ch.46, 140 |
| **Profound Entrances** | The openings on the branches through which energy comes in and goes out. A person has at most fifty-four. An ordinary person is born with about ten open, a person of high talent about fifteen; twenty-one is "once in a million"; thirty is a state fewer than five people in the Blue Wind Empire reach (Ch.37). Only seven people at the New Moon Profound Palace were born with sixteen (Ch.61). All fifty-four open is the Heavenly God's Spiritual Veins (Ch.37, 45) | CANON Ch.37, 45, 61 |
| **What entrances do** | "If one has more profound entrances opened, their cultivation of the profound, and their activation speed will increase"; twenty open "cultivate and activate their profound strength twice as fast" as ten (Ch.37). So the count of open entrances sets two things: how fast energy comes in (intake, §2.6) and how fast it goes out (flow, §2.5). It does **not** set how much the veins hold (volume, §2.1): canon never says it does | CANON Ch.37; the last sentence SARA |
| **Meridians** | The channels that carry energy from the veins to the hands, the feet and the weapon. Blocked or damaged meridians slow it: when Che drew the cold out of Qingyue's, her energy ran "faster by twenty or thirty percent", and fully cleared it would be "at least half" faster (Ch.19) | CANON Ch.19 |
| **Profound Strength** | Canon's word for how strong a cultivator is ("profound strength at the first level of the Nascent Profound Realm", Ch.74). Here it is the **size of the usable reserve**: volume × density × purity (§2.4) | CANON word; the definition SARA |
| **Protective profound energy** | A layer of energy over the body that a blow must break before it reaches flesh (Ch.66, 69, 70, 74, 105, 128, 165). A weak one fails against a heavy strike (Ch.66); one can be "shattered in an instant… as frail and thin as glass" (Ch.70) | CANON |
| **Bottleneck** | The wall between one level and the next. From Elementary to Nascent there is "basically no bottleneck"; "after the Nascent Profound Realm, every time one stepped into another level, it was accompanied by a bottleneck that increasingly becomes difficult to breakthrough" (Ch.103). Some never pass the True Profound Realm's (Ch.73). A man can be held at the Spirit peak six years (Ch.80) | CANON Ch.73, 80, 103 |
| **Qualitative change** | At a realm gate the energy's nature changes, not only its amount: "the qualitative change that was about to take place" (Ch.140). Each level makes it "thicker" (Ch.155) | CANON Ch.140, 155 |
| **Medicine levels** | "Leveling up with medicine was not that stable" (Ch.155) | CANON Ch.155 |

---

## 2 · The seven measures (SARA, built on §1)

Canon gives the parts and how they compare. It gives no single number for *how much Profound Energy*. These seven measures are the smallest set that holds every canon comparison in §1 and every scene in our chapters.

### 2.1 Volume (V): how much the veins hold

- **Unit: one fill.** One fill is the amount that fills an ordinary person's Profound Veins at Elementary 1. Canon defines that moment exactly: the veins "filled to the brim" is Elementary 1 (Ch.47). So the unit is a canon event, not a made-up number.
- **Raised by:** every level (veins widen ×1.15), every realm gate (×1.10), a bloodline that widens veins (canon: dragon blood expands and toughens the veins, C037), tempering (Yuan's Sword Tribulations, ×1.08 each).
- **Lowered by:** damaged veins (canon Ch.10: Che's damaged Profound Vein; Ch.114: veins distorted by forcing a path); a crippled cultivation (Xiao Yulong, Chapter 07: volume to nothing).
- **In a scene:** how long someone can keep fighting at full output before they are empty.

### 2.2 Density (ρ): how heavy each fill is

- **Unit:** an ordinary Elementary-level fill = 1.00.
- **Raised by:** every level (×1.04, canon "thicker and heavier"), every realm gate (the qualitative change: ×2.0 into Nascent, True, Spirit and Earth; ×2.5 into Sky; ×3.0 into Emperor; ×3.5 into Tyrant; ×4.0 into Sovereign), a high art (the Villa's arts ×1.10; the Frozen Cloud Arts ×1.35), the Adaptation Talent (Tier 1 Perfected ×1.20, Tier 2 Nascent ×1.35), a realm founded under tribulation thunder (×1.10).
- **In a scene:** density decides a clash (§4.2). Two strokes with the same amount of energy behind them do not weigh the same if one is a realm denser.

### 2.3 Purity (π): how much of the energy is truly one's own

- **Definition:** the share of the reserve that is fully refined. The rest is raw world energy, medicine residue and the body's impurities that have not yet been refined out.
- **Scale:** ordinary 0.80; a good sect art and a clean body 0.83–0.88; Che's veins purified by the Sky Poison Pearl 0.98 (canon Ch.46: "the odor was incomparably clean"); Yuan 0.92 at True 10, 0.97 since the fourth Sword Tribulation.
- **Raised by:** refining (time, a good art), purification (the Pearl; Che's treatment of Qingyue: 0.95), tribulation thunder refining every loose place.
- **Lowered by:** levels taken by medicine (Ch.155: "not that stable"); each pellet-forced level leaves its share unrefined (−0.02 a level until refined).
- **What it does:** (a) it is a factor of Profound Strength; (b) a reserve under 0.80 is unstable: a level gained at 0.78 or lower can fall back under a heavy blow; (c) purity above 0.95 settles a new level in days instead of weeks.

### 2.4 Profound Strength (PS): the usable reserve

**PS = V × ρ × (π ÷ 0.80).** Unit: **one measure**: the Profound Strength of an ordinary person at Elementary 1.

### 2.5 Flow (q): how fast it can go out

- **Definition:** the share of one's own reserve that can pass out through the entrances and meridians in one breath, at full effort.
- **q = open entrances × 1 % × meridian factor.** Ten entrances with ordinary meridians (factor 1.00): 10 % of the reserve a breath. Twenty: 20 %. This is canon's "twice as fast" (Ch.37) made a number.
- **Meridian factor:** ordinary 1.00; Qingyue after Che's treatment 1.50 (Ch.19: "at least half"); Yuan 0.85 before the fourth Sword Tribulation (the scars his own sword aura cut in childhood narrowed them: PAGE, Chapter 17), 1.25 after (the scars gone, the meridians "wider and tougher than they had ever been", PAGE, Chapter 17).
- **A breath** is about four seconds (canon counts in breaths: Ch.238 "sixty breaths of time"; so do our chapters).
- **The full stroke:** one serious technique puts out full flow for **half a breath**. So a full stroke spends q ÷ 2 of the reserve. For Yuan since Spirit 1: 33.75 %. That is why the Master's limit was three second-stage strokes without his father's art (PAGE, Chapter 20): three strokes spend 101 %.

### 2.6 Intake (I): how fast cultivation adds to the reserve

**I = (1 ÷ 330) × (entrances ÷ 10) × place × help × PS^0.76 measures a day**, while sitting to cultivate. (During the Elementary realm × 0.30: the veins are still drawing thin energy, Ch.47.)

- **Place** (how thick the world's energy is): open land 1.0; a thin city 0.6–0.7 (Floating Cloud City: *Profound Energy is thin*, `NATURAL_TALENTS.md` §2.1); the Villa's range 1.6 (WORLD_DESIGN: the range gathers it); a Profound Gathering cultivation room 2.4 (canon Ch.134's tower); the Sky Vein Chamber 4.0 (WORLD_DESIGN §2).
- **Help** (multiplied together): the art (common 1.0; a sect art 1.1; the Villa's or the Returning Current 1.2); the Adaptation Talent (Tier 1 1.25, Tier 2 1.50); dragon blood 1.10; beast cores and fights above one's level (canon Ch.190: True 4 to True 8 in five months by fights alone) 1.55.
- **Why these constants:** they reproduce canon's own life-lines (table below): a talented cultivator reaches True at about nineteen and Spirit at about twenty-eight and Earth at forty-four (canon Ch.80's speaker: "True Profound Realm at the age of nineteen, the Spirit Profound realm at twenty-eight… Earth Profound Realm at the age of forty-four", held six years at the Spirit peak); sixteen at Nascent 1 is a "fine talent" (Ch.73). The ordinary line never reaching True before thirty fits Ch.73: many "get stuck at the True Profound Realm bottleneck for life".

Age on entering each realm (first fill at ten):

| Cultivator | Nascent | True | Spirit | Earth | Sky |
|---|---|---|---|---|---|
| ordinary: 10 entrances, open land, a common art | 21.7 | 29.4 | 45.2 | 77.6 | 155.0 |
| talented: 15 entrances, good land, a sect art (fits Ch.80's speaker) | 15.9 | 19.8 | 27.8 | 44.1 | 83.2 |
| ordinary in thin land (0.7, as Floating Cloud City) | 26.7 | 37.7 | 60.3 | 106.6 | 217.1 |

(These are the lines with no wall that stops them. A real person also has a ceiling: canon Ch.73. Where a person's ceiling is matters only when the story needs it.)

### 2.7 Recovery: how fast a spent reserve fills again

- Refilling what was spent is far faster than growing: the veins already have the room. **Time from empty to full = 24 hours × (10 ÷ (entrances × meridian factor)) ÷ place.** An ordinary ten-entrance cultivator on open land: a day and a night. On the Villa's range: 15 hours.
- **Pellets** (refill only; they never add to the reserve): a small Profound Recovering Pellet gives back 60 measures over a quarter of an hour; a medium one 400; a large one 2,500. So a medium pellet is a quarter of an ordinary Spirit 1 inner disciple's reserve, and about an eighteenth of Yuan's at Spirit 4. That is why the weekly issue matters to an outer disciple and hardly to him.

---

## 3 · The ladder in numbers (SARA; canon anchors beside it)

Standard = an ordinary cultivator (purity 0.80, no help). Each level: volume ×1.15 and density ×1.04, so ×1.196 in all. Each realm gate: volume ×1.10 and density ×2.0 (more above Earth), so ×2.20 into Nascent, True, Spirit and Earth. The wall is the extra Profound Energy that must be gathered beyond the next level's own fill before the wall breaks (canon Ch.103: none in Elementary; growing after Nascent).

| Realm · level | Volume (fills) | Density | Profound Strength (measures) | × the row above | wall to enter (extra %) |
|---|---|---|---|---|---|
| Elementary 1 | 1.00 | 1.00 | 1.0 |  | 0 |
| Elementary 5 | 1.75 | 1.17 | 2.0 | 2.05 | 0 |
| Elementary 10 | 3.52 | 1.42 | 5.0 | 2.45 | 0 |
| Nascent 1 | 3.87 | 2.85 | 11.0 | 2.20 | 0 |
| Nascent 5 | 6.77 | 3.33 | 22.5 | 2.05 | 5 |
| Nascent 10 | 13.61 | 4.05 | 55.2 | 2.45 | 5 |
| True 1 | 14.97 | 8.10 | 121.3 | 2.20 | 25 |
| True 5 | 26.19 | 9.48 | 248.3 | 2.05 | 10 |
| True 10 | 52.68 | 11.53 | 607.6 | 2.45 | 10 |
| Spirit 1 | 57.95 | 23.07 | 1,336.6 | 2.20 | 40 |
| Spirit 5 | 101.35 | 26.99 | 2,734.9 | 2.05 | 15 |
| Spirit 10 | 203.85 | 32.83 | 6,692.5 | 2.45 | 15 |
| Earth 1 | 224.23 | 65.66 | 14,723.6 | 2.20 | 60 |
| Earth 5 | 392.18 | 76.82 | 30,125.8 | 2.05 | 25 |
| Earth 10 | 788.81 | 93.46 | 73,721.4 | 2.45 | 25 |
| Sky 1 | 867.69 | 233.65 | 202,734.0 | 2.75 | 80 |
| Sky 5 | 1,517.60 | 273.33 | 414,811.9 | 2.05 | 35 |
| Sky 10 | 3,052.44 | 332.55 | 1,015,096.0 | 2.45 | 35 |
| Emperor 1 | 3,357.68 | 997.66 | 3,349,816.8 | 3.30 | 120 |
| Emperor 5 | 5,872.61 | 1,167.12 | 6,854,026.5 | 2.05 | 50 |
| Emperor 10 | 11,811.91 | 1,419.98 | 16,772,649.6 | 2.45 | 50 |
| Tyrant 1 | 12,993.10 | 4,969.92 | 64,574,701.1 | 3.85 | 160 |
| Tyrant 5 | 22,725.01 | 5,814.11 | 132,125,645.8 | 2.05 | 70 |
| Tyrant 10 | 45,708.11 | 7,073.75 | 323,327,780.8 | 2.45 | 70 |
| Sovereign 1 | 50,278.93 | 28,295.00 | 1,422,642,235.7 | 4.40 | 200 |
| Sovereign 5 | 87,938.15 | 33,101.15 | 2,910,853,956.7 | 2.05 | 100 |
| Sovereign 10 | 176,875.04 | 40,272.61 | 7,123,219,297.0 | 2.45 | 100 |

**Why these steps.** (1) Inside one realm, seven levels is a large gap that a genius can cross with help: Che at True 2 against True 9 needed Evil Soul and a two-tonne sword (Ch.150); here True 9 is 3.5 × True 2. (2) One realm up is a gap that holds against most help: with the Buddha's 1,950 kilograms of strength Che "should be able to withstand three strikes at the very least" from someone "an entire realm above him" (Ch.162), which means withstand, not win. (3) Two realms is a wall: True 10 against Earth 3 is "a gap with the bottlenecks of two large realms" (Ch.242). Here that is 34.7 times the reserve, with twice the density on top (§4.2). (4) Above Earth the gates widen (2.5, 3.0, 3.5, 4.0): canon says one great realm between an Earth and a Sky weapon is "like the difference between the heavens and earth" (Ch.186).

**What each realm adds besides more** (only what canon or our chapters have stated; nothing invented for realms the story has not reached):

| Realm | Adds | Label |
|---|---|---|
| Elementary | the veins can draw energy from the world (Ch.47); no bottleneck to Nascent (Ch.103) | CANON |
| Nascent | the walls begin (Ch.103) | CANON |
| True | the wall some never pass (Ch.73) | CANON |
| Spirit | the gate disciples of the Villa stand here (Ch.202) | CANON |
| Earth | Earth Profound beasts and Artifacts are the treasures of a branch sect (Ch.109, 117) | CANON |
| Sky | the Profound Floating Technique: flight (Ch.49) | CANON |
| Emperor | Domain (Ch.316: "a powerful strength that could only be used after one reached the Emperor Profound Realm"); Qingyue's Domain at Earth breaks this law and shocks the continent (Ch.238–239) | CANON |

---

## 4 · Rules for a fight (SARA)

### 4.1 A stroke

- **Energy in a stroke** = flow for the time it takes. A full stroke: half a breath (§2.5).
- **Art:** an art multiplies what the energy does, not how much is spent. The Heaven's Might Sword Art's first stage puts full flow out for a quarter of a breath and multiplies it ×1.25; the second puts it out for half a breath and multiplies it ×1.40. The Master: "The second stage gathers about twice the Profound Energy of the first" (PAGE, Chapter 20). Twice the energy at 1.40 ÷ 1.25 makes a stroke 2.24 times the first's, and the page's groove is "more than twice as deep as any stroke of the first stage had ever made" (PAGE, Chapter 20). Formations split one stroke's energy among many lines (`SWORD_PATH.md` §5).
- **What a stroke spends.** A stroke that cuts something spends what it destroys: the target's protective layer and hide (§4.3) and no more. The rest of its energy flies on and disperses, **unless an art brings it home**. His father's Returning Current Profound Art does: whatever was not spent comes back along the arm, all of it, once it is home (PAGE, Chapter 23: six hundred strokes in a night, and "his veins had stayed full the whole night on his own energy, because he had taken nothing from the room"). Energy still on the road is not lost, but it is not in the veins either: a stroke begun before the last one is home draws on veins that are short (PAGE, Chapter 21: "halfway along his arm the energy ran out, so the fifth never left the blade. For one breath his meridians were empty"). Details in `SWORD_PATH.md` §4.

### 4.2 A clash (two energies meet)

Each side's weight = the energy it put in × √(its density ÷ the other's density).

- So inside one realm, where densities are close, the amount decides. Across a realm gate the denser side's weight is multiplied by about 1.4 and the other's divided by 1.4: a factor of two between them before any amount is counted.
- Canon's line for it: a first-level Nascent breaking a seventh-level Nascent's protective energy is a wonder (Ch.74). Inside a realm a wonder is possible. Across a realm it takes far more.

### 4.3 Protective profound energy

- The layer holds a blow whose clash weight (§4.2) is less than **4 %** of its owner's reserve. It breaks at 4 % or more, and what passes is the excess.
- **Upkeep:** holding the layer raised costs 1 % of the reserve each ten breaths.
- A stroke that **pierces** (a point, a Sheath Sword) counts its weight on an area a tenth the size: it breaks the layer at a tenth of the energy, but it pushes nothing behind it (`SWORD_PATH.md` §6).
- A sword's cut counts its weight × the swordsman's edge (`SWORD_PATH.md` §1.3) against a layer or a hide. Pushing (driving a man back, holding a blade) counts the weight alone.
- **Nobody keeps it raised at rest.** A man pressing someone with his aura in a hall has his layer down unless he has raised it on purpose (PAGE, Chapter 06: Xiao Bo cut at the throat by Sheath Swords).
- **A beast's hide** counts as a layer of 6 % of the beast's own reserve that is always raised (a beast's skin is its armour; an Ironback's iron back counts double there, which is why the page cuts it under the jaw: PAGE, Chapter 16).

### 4.4 Bodies are separate

Kilograms belong to bodies and to objects, as in canon: a body's strength (the Great Way of the Buddha's first stage gives "one thousand nine hundred fifty kilograms of strength", Ch.162; the second, "four thousand kilograms", Ch.185), a sword's weight (Overlord's Colossal Sword, 1,950 kg, Ch.134), a load (330 kg of pig iron, Ch.57). Canon's kilograms for a blow are similes ("a heavy hammer that weighed five hundred kilograms", Ch.74; an "enormous boulder of over fifteen tonnes", Ch.70). They are not converted into measures here, and measures are never written as kilograms.

---

## 5 · Each person's Profound Energy (end of Chapter 23 unless the row says otherwise)

| Person | Realm | Entrances | Meridians | Volume (fills) | Density | Purity | Profound Strength (measures) | ÷ standard Spirit 1 | Flow (share of reserve per breath) | Full stroke (measures) | Empty to full at the Villa |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Jiang Yuan, True 10 (day 138) | True 10 | 54 | 0.85 | 86.3 | 13.84 | 0.92 | 1,373 | 1.03 | 45.9% | 315 | 3 h 16 min |
| Jiang Yuan, Spirit 1 (day 143) | Spirit 1 | 54 | 1.25 | 102.5 | 34.25 | 0.97 | 4,257 | 3.18 | 67.5% | 1,437 | 2 h 13 min |
| Jiang Yuan, Spirit 4 (now, day 235) | Spirit 4 | 54 | 1.25 | 155.9 | 38.53 | 0.97 | 7,282 | 5.45 | 67.5% | 2,458 | 2 h 13 min |
| Xia Qingyue, Spirit 3 | Spirit 3 | 54 | 1.50 | 76.6 | 33.68 | 0.95 | 3,065 | 2.29 | 81.0% | 1,241 | 1 h 51 min |
| Yun Che, Nascent 1 (canon's path) | Nascent 1 | 54 | 1.00 | 3.9 | 3.70 | 0.98 | 18 | 0.01 | 54.0% | 5 | 2 h 47 min |
| Xiao Lie, Spirit 10 | Spirit 10 | 13 | 1.00 | 203.8 | 32.83 | 0.80 | 6,693 | 5.01 | 13.0% | 435 | 11 h 32 min |
| Ling Jie, Spirit 1 | Spirit 1 | 18 | 1.15 | 60.8 | 26.53 | 0.86 | 1,735 | 1.30 | 20.7% | 180 | 7 h 15 min |
| an ordinary inner disciple, Spirit 1 | Spirit 1 | 14 | 1.05 | 57.9 | 25.37 | 0.83 | 1,525 | 1.14 | 14.7% | 112 | 10 h 12 min |
| Fang Lie, Spirit 3 | Spirit 3 | 14 | 1.05 | 76.6 | 27.44 | 0.83 | 2,182 | 1.63 | 14.7% | 160 | 10 h 12 min |
| Shao Kuan, Spirit 4 | Spirit 4 | 15 | 1.05 | 88.1 | 28.54 | 0.83 | 2,610 | 1.95 | 15.8% | 206 | 9 h 31 min |
| Zhuang Yifan, Spirit 7 | Spirit 7 | 16 | 1.10 | 134.0 | 32.11 | 0.85 | 4,572 | 3.42 | 17.6% | 402 | 8 h 31 min |
| Ling Yun, Earth 1 | Earth 1 | 20 | 1.20 | 246.7 | 75.51 | 0.88 | 20,488 | 15.33 | 24.0% | 2,459 | 6 h 15 min |
| Zhuang Kui, Earth 5 | Earth 5 | 16 | 1.05 | 392.2 | 84.50 | 0.85 | 35,209 | 26.34 | 16.8% | 2,958 | 8 h 56 min |
| Han Song, Earth 8 | Earth 8 | 15 | 1.05 | 596.5 | 95.05 | 0.85 | 60,236 | 45.07 | 15.8% | 4,744 | 9 h 31 min |

**Why each row** (entrances not stated in canon are SARA, inside canon's ranges in §1):

| Person | Entrances | Meridians | Volume × | Density × | Purity | Reason | Label |
|---|---|---|---|---|---|---|---|
| Jiang Yuan | 54 | 0.85 → 1.25 | True Dragon blood 1.30; each Sword Tribulation 1.08 (3 → 4) | Talent 1.20 → 1.35; realm founded on thunder 1.10 | 0.92 → 0.97 | all in `BREAKTHROUGHS.md` §1 | USER (54, O009; blood O005; Talent O003) + SARA (numbers) |
| Xia Qingyue | 21 natural, 54 since night 4 | 1.50 | 1.00 | Frozen Cloud Arts 1.35 | 0.95 | Che's line for cleared meridians (Ch.19, "at least half"); his purification | USER (O017) + SARA |
| Yun Che | 54 | 1.00 | 1.00 | Evil God's Fire Seed 1.30 | 0.98 | Ch.46 "incomparably clean"; his body is the Great Way of the Buddha, counted in kilograms (§4.4), not here | CANON + SARA |
| Xiao Lie | 13 | 1.00 | 1.00 | 1.00 | 0.80 | Spirit 10 peak at fifty-five (Ch.2), the strongest in a thin city; an ordinary man's art | CANON realm + SARA |
| Ling Jie | 18 | 1.15 | 1.05 | the Villa's art 1.10 × the Villa's resources 1.05 | 0.86 | the Villa's genius, its Master's son | SARA |
| Ling Yun | 20 | 1.20 | 1.10 | 1.15 | 0.88 | the strongest youth of the empire; Earth 1 at nineteen | SARA |
| Zhuang Yifan, Shao Kuan, Fang Lie, the ordinary inner disciple | 16, 15, 14, 14 | 1.10, 1.05, 1.05, 1.05 | 1.00 | the Villa's art 1.10 | 0.85, 0.83 | good talent (canon's "about fifteen") in a great sect | SARA |
| Zhuang Kui, Han Song | 16, 15 | 1.05 | 1.00 | 1.10 | 0.85 | elders of ordinary great-sect talent who reached Earth by long years | SARA |

**Reading the table.**
- At Spirit 1, Yuan held 3.2 times the reserve of a standard Spirit 1 and almost exactly Zhuang Yifan's at Spirit 7 (4,257 against 4,572). His flow was 3.8 times Zhuang Yifan's, so his full stroke carried 3.6 times the energy (1,437 against 402). That is the measured reason the first level beat the seventh (PAGE, Chapter 19). His first stroke still lost three steps because he met it with his arm before he had read it (PAGE), not with a full stroke.
- At Spirit 1 against Ling Yun at full strength (Earth 1, PAGE, Chapter 20): his first stroke was the Heaven's Might first stage, a quarter of a breath of his flow, 1,229 measures × 1.25. His density is 2.2 times Yuan's (75.5 against 34.3), so in the clash it counts ×1.49: about 2,280. Yuan met it with Backwash, 3.4 % of his reserve (145 measures), which counts ÷1.49 (98) and turns a blow up to six times that (586): a quarter of the stroke. On the page "Backwash turned it a finger's width, no more. The rest of it threw him across the yard" (PAGE, Chapter 20). The sixth Sheath Sword then pierced as 1,014, which counts ÷1.49 as 683 against a layer that holds under 820: it reached "the cloth over his heart and vanished", and left "the small cut in his robe" and no wound (PAGE, Chapter 20).
- At Spirit 4 Yuan holds more than his grandfather at Spirit 10 (7,282 against 6,693), and puts out 5.6 times as much in a breath (4,915 against 870). Inside one realm he is "almost invincible" (USER, W-68): this is what that means in numbers.

---

## 6 · Yuan's growth against the page (SARA model, PAGE days)

Help for Yuan at the Villa since Spirit 1: the Returning Current and the Villa's arts 1.20 × Talent Tier 2 1.50 × dragon blood 1.10 × beast cores and fights 1.55 = 3.07. His walls cost half (the Talent keeps the work spent on a wall: TALENT, "walls break wide"). Place: his courtyard on the range, 1.6.

| Step | Profound Energy needed (measures) | Intake a day | Days by the model | Page |
|---|---|---|---|---|
| Spirit 1 → 2 | 1,154 | 46.0 | 25.1 | day 143 → day 172: 29 days (page) |
| Spirit 2 → 3 | 1,380 | 52.7 | 26.2 | day 172 → day 194: 22 days (page) |
| Spirit 3 → 4 | 1,650 | 60.4 | 27.3 | day 194 → day 219: 25 days (page) |
| Spirit 4 → 5 | 1,973 | 69.2 | 28.5 | about day 248 (forward) |
| Spirit 5 → 6 | 2,360 | 79.3 | 29.8 | about day 277 (forward) |
| Spirit 6 → 7 | 2,823 | 90.9 | 31.1 | about day 308 (forward) |
| Spirit 7 → 8 | 3,376 | 104.1 | 32.4 | about day 341 (forward) |
| Spirit 8 → 9 | 4,038 | 119.3 | 33.8 | about day 375 (forward) |
| Spirit 9 → 10 | 4,829 | 136.7 | 35.3 | about day 410 (forward) |
| Spirit 10 → Earth 1 (the fifth Sword Tribulation) | 31,969 | 156.6 | 204.2 | about day 614 (forward) |

- **Fit with the page:** 25, 26 and 27 days by the model against 29, 22 and 25 on the page. The first level after the tribulation was four days slower: SARA reads it as the tribulation's gains still being refined into the new realm in its first days. The second was three to four days faster: Spirit 3 came in the chamber under the main peak, at the hundredth stroke of the Master's task (PAGE, Chapter 21; place 4.0 for that day and night).
- **Before the tribulation** (True 5 → True 10, day 6 → about day 138): help was 1.65, because there were no beast cores until he entered the beast areas, and Talent Tier 1 gave 1.25. The model gives 26, 27 and 28 days for True 6, 7 and 8 and, with the beast areas' cores (help 2.56), 19 and 20 days for True 9 and 10: 121 days in all, against about 132 on the page (day 6 → about day 138).
- **Before the Villa** (True 1 at thirteen → True 3 at sixteen): Floating Cloud City's place 0.6; about forty entrances open on average (all fifty-four only by sixteen, `SWORD_PATH.md` §8); help 0.73 (his father's art 1.20 × Talent Tier 1 not yet perfected 1.10 × blood 1.10 × the clan's small stores 0.50); and until the sheaths were full, four tenths of all intake went into the sheaths as sword aura instead of the veins. The model gives 299 and 312 days: True 1 → 3 in 1.7 years of cultivation. The rest of the three years is the Third Tribulation, "the worst of his childhood" (`SWORD_PATH.md` §8), and the months its pain took. The page's past (O017, O081) holds.
- **Forward (replaces the hand-drawn curve in `OC.md`):** Spirit 5 about day 248; Spirit 7 about day 308; Spirit 8 about day 341; Spirit 10 about day 410; the Earth gate, with the fifth Sword Tribulation, about day 614. That is after the Blue Wind Ranking Tournament (about day 550–580, STORY_AUDIT G3). He goes to the tournament at Spirit 10, under twenty, if nothing in the story changes his pace. The author may change any of this; then the model is changed with it.
