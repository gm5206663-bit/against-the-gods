# TECHNIQUES — every art, skill, manifestation and artifact Yuan carries

**Owns: the classification of every ability, art, skill, constitution manifestation, bloodline manifestation and weapon: its type, origin, grade status, mastery, current execution, requirements and growth path.**

<!-- SYNC: Chapter 04 (draft; W-38 power audit: Twin Circulation first used on the page in Chapter 04, True 3 → 4; dragon presence aimed in Chapter 03; dragon yang burns wine in Chapter 04; Space sense tracks a hidden aura in Chapter 04) — sync_audit.py requires this marker to reach the newest drafted chapter; refresh the core, not just the tail -->

## Rules (learned from the archive's update 38, re-stated as Sara's)

1. **Nothing goes on the page as just a name.** Every technique, skill or artifact named in prose has a row here first. `tools/technique_ledger.py` fails any `tools/config.json` skill without one.
2. **Grade only where a grade exists.** If canon gives none, the cell says `no canon grade stated`. A deliberate AU grade says `AU-defined:` plus its O-row. There is no universal Low/Mid/High/Overlord ladder.
3. **Mastery and grade are separate.** Mastery words (unpractised · comprehended · initial · minor · great · complete) describe how well Yuan has learned the art. Grade is the art's rank.
4. **Realm and combat strength are separate** (as the Blue Wind Profound Palace shows in canon). A strong feat leaves his realm where it is. A comparison such as "as strong as Spirit Profound N" describes one scene's effect.
5. **No exact attack ranks** such as "a Spirit Profound 1–2 attack". The ledger fails that wording here and in prose.
6. **Artifact grade belongs to the sword, not the swordsman.** What a bonded sword *does* in its owner's hands can exceed its grade: Hengliu in Yuan's hands (O049).
7. Assess a fight on separate lines: realm · raw body · reinforced body · defence · fire · Dragon Aura · sword mastery · artifact · the Talent's share in *this* encounter · the opponent's real state. No single invented "combat level"; no immunity, immortality or automatic victory; no artificial weakening.

## Ledger

Read by `tools/technique_ledger.py`. Every cell must be filled; `—` is allowed only in **Row**, for CANON items whose fact row has not been written yet.

| Technique | Type | Origin | Label | Grade | Mastery | Current execution | Requirements & cost | Growth path | Row |
|---|---|---|---|---|---|---|---|---|---|
| Adaptation Talent | innate talent of adaptation | from birth; part of his whole existence | USER | no canon grade stated; its own seven tiers (TALENT.md §4) | Tier 1, late Mature | strengthens his body, veins, entrances, natural talents and skills; he is mostly unaware of it at sixteen | follows his genuine desire and will | Tier 2 at Spirit Profound and the fourth Sword Tribulation; later laws, fate, luck, causality, time, space; beyond the Ancestral God | O003; TALENT.md; NATURAL_TALENTS.md |
| Nine-Tribulation Sword Heart Body | supreme innate constitution (Sword · Metal · Space) | from birth | USER | no canon grade stated (AU constitution) | third Sword Tribulation passed | shapes all sword cultivation; 54 entrances act as stable miniature sheaths | a tribulation on first establishing each mortal realm | 4th tribulation on first establishing Spirit Profound; 9th at Sovereign | O004 |
| Myriad Swords Return to Origin | personal sword technique arising from the constitution | constitution-derived, self-developed | USER | no canon grade stated | initial: first incomplete manifestation | three Sword Souls released from the sheath-mouths | temporary release of the sheath-mouths; Sword Intent; heavy Profound Energy | toward 54 Sword Souls locking separate targets or merging into one strike; finally cutting spatial barriers | O010, O024 |
| Returning Current Profound Art | cultivation method (Profound Art) | inherited from Jiang Yancheng | USER (approved) | no canon grade stated | minor: long-practised, not exhausted | his base circulation method at True Profound 6 | daily circulation; compatible with Sword Heart Body | Yuan's own art grows beyond it (forward arc) | O016 |
| Five Returning Forms | sword art (five forms: Five Returns, One Severing) | inherited from Jiang Yancheng | USER (approved) | no canon grade stated | minor to great depending on the form; set in the scene that first uses it | forms executed with Hengliu; Returning Current Sword Intent | Sword Intent; Profound Energy; a bladed weapon (O013) | merges into his personal sword path | O016 |
| Scarlet Flame True Dragon Profound Art | cultivation method for the bloodline (Fire) | AU method for the Shen line | USER (approved) | no canon grade stated | unpractised: stage to be set from its first practice on the page | none recorded yet; the bloodline existing does not complete the art | Fire-attribute circulation in harmony with human veins | controlled bloodline expression; later growth open, including fusion with acquired bloodlines | O023, O032 |
| Dragon Claw | bloodline / physical manifestation | bloodline-derived (Flame Dragon feats) | USER (approved) | no canon grade stated | initial | dragon strength through hand and claws at close range | bloodline expression; Profound Energy | measured by feats | O023 |
| Dragon Flame Breath | bloodline fire manifestation | bloodline-derived (Flame Dragon's pillar of flame) | USER (approved) | no canon grade stated | initial | a breath of dragon flame | Fire energy; bodily strain | measured by feats | O023 |
| Five Dragon-Shaped Flames | bloodline multi-target fire manifestation | bloodline-derived (Flame Dragon releasing five flames) | USER (approved) | no canon grade stated | initial | up to five dragon-shaped flames; each recorded separately | high Fire energy; control | measured by feats | O023 |
| Dragon Flame Eruption | bloodline defensive / counter release | bloodline-derived | USER (approved) | no canon grade stated | initial | heat and flame burst from the body | Fire energy | measured by feats | O023 |
| Dragon Roar | True Dragon Aura and roar | bloodline-derived | USER (approved) | no canon grade stated | initial | pressure on weaker profound beasts and wills; never mind control | Dragon Aura | measured by feats | O023 |
| Dragon-Scale Defence | bloodline-strengthened bodily defence | bloodline-derived | USER (approved) | no canon grade stated | initial | hardened body against blows and heat | bloodline expression | measured by feats | O023 |
| Scarlet Flame Sword | dragon flame joined with sword and Sword Intent | bloodline + sword integration | USER (approved) | no canon grade stated | initial | Hengliu carrying dragon flame | Fire energy; Sword Intent; Hengliu | rises with both sword mastery and the bloodline | O023 |
| Space affinity | natural talent (constitution-born) | Nine-Tribulation Sword Heart Body | USER | no canon grade stated | minor (inborn, active; grows with use) | knows where everyone around him stands and how far, to the pace; cuts land at the distance meant | none at sixteen; grows with use | Space Intent, then its law; far end is Myriad Swords' spatial cut | O004, O010; NATURAL_TALENTS.md §2.3 |
| Comprehension | natural talent (inborn) | born with him | USER (approved) | no canon grade stated | great (inborn, high) | watches a form once and finds its weak step; explaining is harder than doing | attention | grasping Intent, then laws, then the Great Dao | NATURAL_TALENTS.md §2.7 |
| Hengliu Sword (衡流剑) | Profound Artifact (personal sword) | Jiang Yancheng's, by a renowned Villa smith | USER (sword; name approved) | high-grade Spirit Profound Artifact (restored) | weapon: his skill is recorded in the sword arts | muted silver-grey blade; full original performance; part of him, joined to his body and sword path; carries tribulation thunder; breaking it costs him heavily (O052); no spiritual consciousness yet | a bladed-weapon cultivator; repair and refinement | gradual inner awakening toward immature consciousness; the thunder deepens with each Sword Tribulation; no sealed dragon soul or divine legacy | O014, O016, O052 |
| Entrance-Opening by Asking (his treatment of Qingyue's 33 sealed entrances) | personal treatment method (non-sexual; not medicine) | AU; born of his own 54 opening under the Sword Heart Body | USER (approved W-82; O019, O061) | no canon grade stated | initial (first use, days 2–4) | silver needle over the nearest channel as a road; one hair-fine thread of Scarlet Flame adapted to her cold runs beside her current; it touches the seal and waits; her own current makes the opening; one settling cycle per entrance | her consent and cooperation; deep concentration; the dragon blood held down (it scalds if it rises); his spirit tires; about fourteen entrances a night before her channels must settle | only with a body he has learned (Adaptation needs time with it; her cold through the wedding night); with practice it may later serve others | O019, O033, O061 |
| Adapted Yin-Yang Harmonizing Circulation | paired cultivation method (non-sexual) | AU method for Yuan and Qingyue; not canon's Yin Yang Combination Art | USER (approved) | no canon grade stated | initial to minor (first month) | deliberate paired circulation gave the True 3→4 step on the wedding night | both partners present; Fire–Ice resonance | long-distance limits; deepens with both their realms and never stands still: the Talent keeps it growing, with no fixed ceiling (O051) | O022, O017, O051 |

## Ahead: the Villa's arts (canon; not yet learned)

He is Ling Yuefeng's personal disciple (O053) and will learn these after the formal ceremony. Canon detail and anchors: `canon/study/HEAVENLY_SWORD_VILLA.md` §3 (C039). Each gets a full ledger row above, with mastery `unpractised`, before it is named in his hands on the page (rule 1).

| Art | Canon | For Yuan |
|---|---|---|
| Heaven's Might Sword Art (天威剑诀) | the Villa's core art, from the Mighty Heavenly Sword Region (Ch.602) | his master's art; with absolute comprehension he sees its principle on sight and still pays in practice for execution |
| Heaven's Might Absolute Sword (seven forms) | Sun Pierce strongest, Moon Break fastest, Universe, Final Form Radiant Sky (Ch.230, 232, 237) | learned as the Master's disciple |
| Heaven's Might Sword Formation: Heavenly Star Frenzy | hundreds of sword auras at once (Ch.229, 238) | Myriad Swords already releases Sword Souls from his sheaths; how the two meet is open |
| Extreme Lightning | the instantaneous thunder finisher (Ch.229, 237) | Hengliu carries tribulation thunder (O052): a natural fit, no fixed outcome |
| Sword Spirit Doppelganger | perfect comprehension of sword intent at a realm's pinnacle (Ch.238) | Ling Yun's mark; open |
| Yuan Yang Combination | the Celestial Yuan and Yang swords together (Ch.229–230) | not his: those swords stay with their owners |

## Not Yuan's (do not hand them to him)

| Item | Whose | Why it stays out |
|---|---|---|
| Sky Poison Pearl / Yun Che's medical 54-opening method | Yun Che | Canon treatment (C013) and his own later opening (C027). Yuan's treatment of Qingyue is his own (O019, O061): he uses silver needles only as roads for his thread, not Yun Che's medicine or the Pearl |
| Limitless, Celestial Yuan and Celestial Yang swords; Dragon Fault | Heavenly Sword Villa / canon owners | Hengliu is his father's sword |
| Dragon God blood, marrow, soul, or Virgin Seed | canon | His inborn bloodline is the Scarlet Flame True Dragon (O005, C025); what he gains at the Dragon God trials is decided by the trial's rules and causes (W-47, O041, O042) |
| Phoenix inheritance or trial mechanics | canon | AU ruling (W-47, O041): Yuan takes part in the Phoenix God trials; what he gains follows the trial's rules (C035, O042, OPEN-19) |
