# ADAPTATION_LOG — divergence ledger

**Owns: the dated record of every divergence paid or held.**

<!-- SYNC: Chapter 23 (drafted 2026-12-05, W-149: holds and payments for Chapter 23, O089); Chapter 22 (drafted 2026-12-04, W-148: holds and payments for Chapter 22, O088); Chapter 21 (drafted 2026-12-04, W-139: holds and payments for Chapter 21, O087); Chapter 20 (drafted 2026-12-04, W-130: canon Ch.57–58, New Moon City and the Black Moon Merchant Guild up to Pu He's "not a fifth"; Ch.59 moved to Chapter 21 for length (W-34); Yuan days 149–about 178, O086); Chapter 19 (split 2026-12-04, W-129: Chapter 18 cut at canon's chapter line for length (W-34); its day-148 sections and canon Ch.56 moved unchanged into Chapter 19; Chapter 18 is now canon Ch.55 and day 147); Chapter 18 (drafted 2026-12-04, W-123: the results of the fourth Sword Tribulation seen and tested and the Villa's answer, O085, with canon Ch.55–56); Chapter 17 (drafted 2026-12-04, W-119: the fourth Sword Tribulation, O082–O084, with canon Ch.53–54); Chapter 16 (drafted 2026-12-04, W-114; Chapter 15 drafted 2026-12-04, W-114; Chapter 14 drafted 2026-12-03, W-111; Chapter 13 drafted 2026-12-03, W-109; Chapter 12 drafted 2026-12-03, W-105, the opening of arc 2; Chapter 11 drafted W-102; Chapter 10 drafted W-97; Chapter 09 drafted W-95, rewritten W-96; Chapter 08 drafted W-94; Chapter 07 drafted W-74/W-77; Chapter 06 drafted W-71; Chapter 05 drafted W-51; Chapter 04 drafted W-37; Chapter 03 drafted W-36; Chapters 01–02 accepted W-33, rewritten W-46, re-accepted W-49) — sync_audit.py requires this marker to reach the newest drafted chapter; refresh the core, not just the tail -->

Format and rules: see `ADAPTATION_MODULE.md`.

---

## Ledger

Read by `tools/divergence_engine.py`. Type ∈ break · bend · current · storm · object · held. Status ∈ ACTIVE · HELD · PAID · DEAD. Every row needs a cause and a ruling (OPEN-NN / STORY / author). For a **break**, add `probe: <canon phrase>` in the Thread cell and the engine fails any later chapter that resurrects it.

| ID | Type | Status | Thread | Opened | Cause | Ruling | Last paid |
|---|---|---|---|---|---|---|---|
| D01 | bend | ACTIVE | Qingyue's newborn rescuer is Jiang Yancheng, not Xiao Ying | Chapter 00 (pre-story) | Yuan's family exists and Yancheng is at the attack on the Xia carriage (O006, O007) | author O007 · OPEN-04 | Chapter 04 |
| D02 | bend | ACTIVE | The marriage promise is to Yancheng's son, Yuan | Chapter 00 (pre-story) | Xia Hongyi's gratitude follows D01 | author O007 | Chapter 03 |
| D03 | current | ACTIVE | Yuan grows up in Xiao Lie's household as Xiao Che's brother and Lingxi's family | Chapter 00 (age 4) | Parents' deaths and Yancheng's prior arrangement with Xiao Lie (O006) | author O001, O006 | foundation |
| D04 | bend | ACTIVE | Yuan is the groom; Xiao Che is Qingyue's brother-in-law | Chapter 00 (wedding) | Follows from D02: the promise binds Qingyue to Yancheng's son, so Yuan stands as groom | author O011 | Chapter 03, Chapter 11 |
| D05 | bend | ACTIVE | The poison targets Xiao Che *because he is Yuan's brother* (chain: Xiao Yulong orders, Xiao Yang administers) | Chapter 00 (wedding morning) | D04 moves the old motive away; approved chain O018 | author O011 · OPEN-11 (chain, approved 2026-12-01); the chain itself is canon, Ch.3 (C029) | Chapter 01 |
| D06 | bend | ACTIVE | Restored opening: the present poisoning causes a collapse, not a second death; the fatal death belongs to the pre-intervention history | Chapter 00 (wedding morning) | The archive's reading of Ch.1 and Ch.1930 (C019, C024); the Pearl protects him | OPEN-11 (archive files 35-36) | Chapter 01 |
| D07 | break | DEAD | Ch.31 annulment argument built on Xiao Ying's rescue · probe: Xiao Ying rescued; Xiao Ying saved Qingyue; Xiao Ying's rescue of | Chapter 00 | D01 removes its premise. (The archive's re-aim at the Jiang–Xia promise is itself withdrawn by W-84: see D14) | author O007 · OPEN-11 (archive file 34) | Chapter 01 |
| D08 | bend | ACTIVE | Yuan, not Xiao Che, opens and purifies Qingyue's 54 entrances, by his own means (no Pearl; silver needles may guide the flow, archive 25 §9, corrected W-31; the method O061, Shen Ruyan's needles O062) | Chapter 00 (first mornings) | D04 puts Yuan beside her; O019 | author O019 · O061 | Chapter 07, Chapter 11 |
| D09 | bend | ACTIVE | Yuan True 3 → 4 on the wedding night and → 5 on night 4 through paired circulation and the treatment; Qingyue reaches Spirit Profound 1 soon after she leaves; Yuan's True 6 on day 33 under the Villa and True 10 at the first snow (O055 supersedes the archive's weeks; O081 sets the pace by canon's measure) | Chapter 00 (first four days) | D08 plus the paired cultivation method (O017, O022) | OPEN-11 (O017 schedule) | Chapter 04 |
| D10 | current | ACTIVE | A Heavenly Sword Villa disciple, the Villa Master's own (O053), is married to Frozen Cloud's new prodigy while the sects' rivalry stands (C014) | Chapter 00 (after the wedding) | O012 plus D04 | author O012 | Chapter 04 |
| D11 | bend | ACTIVE | Qingyue leaves the afternoon Kuangyun's party goes (canon trigger), on day 5, four days after the wedding (the author, W-72; O055), and Yuan leaves with her until their paths part (O056); the cause changes: on day 4 Qingyue pays for Lingxi's protection with the rest of her month (canon Ch.32's plea, O066), and on day 5 Chu Yueli finds all 54 open and will not leave her outside the sect another day | Chapter 00 (day 5) | D08: Yuan's treatment in the first mornings | OPEN-08 (Sara, delegated, 2026-12-01) · O025 | Chapter 11 |
| D12 | current | ACTIVE | The Shen Bloodline Steward faction believes Yuan died; their discovery is a forward arc | Chapter 00 (age 4) | Scarlet Dragon Veil concealment at Ashen Pine Ravine (O015) | author O006 · OPEN-11 (O015) | foundation |
| D13 | bend | ACTIVE | Ch.30-32 crisis rebuilt: Yuan stands with Xiao Lie and Xiao Che at the parentage reveal; Xiao Che asks him to guard Xiao Lie and Lingxi, but Yuan leaves on day 5 too (O056), so his guard is his name, the Villa Master's disciple, over the house (B-27); the frame on Lingxi ran through clan law, where the Villa has no say (W-84), and collapsed on day 4 (D16); Ling Wugou's word on day 5 adds the Villa's regard to the house (O071) | Chapter 08 (day 4) | D03 and D04 change who stands in the room (archive file 34) | OPEN-11 (archive file 34) | Chapter 11 |
| D14 | bend | ACTIVE | Backing decides: the Xiao Sect will not judge Yuan or touch his wife, because Heavenly Sword Villa stands behind its Master's disciple (POWER_MAP §3b). Moshan refuses Xiao Yunhai's plea and forbids Kuangyun Qingyue (Chapter 07); Yulong turns Kuangyun on Lingxi instead. Canon's Ch.31 marriage confrontation does not play as canon; Chu Yueli's descent on day 4 needs its own cause (given Chapter 09, O066: Moshan's word held to the letter, Xiao Ba sent round Yuan meets Qingyue, and her master comes down for her disciple) | Chapter 07 (day 3) | D04 and D10: the groom is the Villa's; the Sect ranks below the Villa | author W-84 · O063 · O066 | Chapter 07, Chapter 09 |
| D15 | bend | ACTIVE | Yulong crippled on day 3 by Yuan (hand and arm meridians, cultivation scattered); canon's Ch.33–34 Star Concealing stab at his dantian has lost its target, and making Yulong pay for the poisoned porridge, still Che's to do, needs a new shape (B-28); Kuangyun's choice, Yulong in canon, falls on Xiao Chengzhi (C017) or stays open (B-29) | Chapter 07 (day 3) | he reached for Qingyue's wrist (Ch.16) and Yuan learned it | author W-77 · O058 | Chapter 07 |
| D16 | bend | ACTIVE | The frame on Lingxi collapses on day 4: no Reflection Gorge sentence (canon Ch.32's fifteen years removed). Xiao Lie and Lingxi stay in the Fifth Elder's courtyard; Yunhai and Kuangyun lose face before the city; Yulong's one method fails. Canon Ch.33's 'imprisoned in the rear mountains' and Ch.35–37's gorge visit (Star Concealing Pill, Xiao Lie's account, Che's vow) must be re-placed | Chapter 09 (day 4) | the backing has changed: the Villa Master's disciple and a Villa elder tomorrow (O053, O065), the Fifth Elder's granddaughter-in-law revealed as Frozen Cloud and kneeling for Lingxi (O066), Che's unanswered questions before the city's heads (Chapter 08), the Xia house as witness; the gift argument returns the case to clan law, where it cannot stand | author W-96 · O067 | Chapter 09, Chapter 11 |

Every row is **designed, not yet dramatised**: "Last paid: foundation" means the cause is ruled but no chapter has shown it yet. The first chapter that shows a row updates its *Last paid* cell and cites it in the footer (`B1 cause (D##) -> effect`).

## Conventions

- `storm-clock: 0` (chapters since a storm thread came to a head) is a prompt to check, not a verdict.
- `canon-full streak: 0` is a prompt to check the causes. A canon event repeated without a cause fails RULES gate 3.
- Every row cites its author ruling (OPEN-NN) or STORY law.
- Preserve struck rows in place with the date; do not overwrite.

## Holds and payments — Chapters 01–02 (2026-12-01; one chapter until the W-31 split)

- **Paid:** D04 (the wedding red is Yuan's, and the groom rides as a matter of course), D05 (the poison read as a lever on the groom), D06 (collapse and waking, no second death), D07 dead (Xiao Ying's death told without the Xia rescue).
- **Adaptation material (2026-12-01, after the author's order):** manhua ch.1–4 viewed panel by panel; donghua ep.1 through iQIYI's official clips. Adopted staging: O029 (OPEN-15). Contests: `CANON.md` §3. The inventory: `canon/SCENE_COVERAGE_001.md` § Adaptation inventory. These are staging, not divergences, so no D-row moves.
- **HOLD E04, Frozen Cloud (Chu Yueli):** canon brings her on stage at Ch.31. Qingyue enters in Chapter 03 carrying the sect's secret (S-07).
- **HOLD E06, Xiao Sect (Kuangyun):** canon brings the sect at Ch.14 onward. Nothing in Ch.1–6 calls for it.

## Holds and payments — Chapter 03 (draft, 2026-12-01)

- **Paid:** D01 (the crowd tells Yancheng's rescue), D02 (Hongyi's speech to Yancheng's son; Yuan's answer for her choice), D04 (genius marries genius; Yuanba's "brother-in-law" was always Yuan's).
- **Adaptation material:** manhua ch.3–4 and donghua ep.1 (recap; P-005) per `canon/SCENE_COVERAGE_003.md`; the zhengtu and Yuanba's lift adopted under O029.
- **HOLD E04, Frozen Cloud (Chu Yueli):** named in Qingyue's panel (the month); on stage at Ch.31.
- **HOLD E06, Xiao Sect (Kuangyun):** still not due in Ch.4–6; first pressure in Chapter 04 onward (Ch.14).

## W-79 integration pass (2026-12-02)

- Chapter 07 re-checked against every card (L52, `tools/ensemble_brief.py`): Lingxi's theft scene made fierce rather than tearful (XIAO_LINGXI voice); Lingxi's scolding at breakfast added; Qingyue signals her master herself before Yuan asks (XIA_QINGYUE wants/fears); Che speaks once to Qingyue on the way to the gate (B-11); Xiao Gu named at the stump (Chapter 06 wire paid); Xia Hongyi placed (absent since the wedding; day 3, the bride's return to the Xia house, W-85); Yuan's Space affinity (O033) shown in the cut and in knowing where the palm behind him was.
- `canon/SCENE_COVERAGE_007.md` now carries a "Where everyone is" table for every cast member on day 3.
- XIAO_KUANGYUN voice filled from Ch.22–23 and donghua ep.4 before Chapter 08 uses him.

## Holds and payments — Chapter 23 (draft, 2026-12-05)

- **Paid:** canon Ch.63, deferred from Chapter 22 (Lan Xueruo to the Medicine Department, Murong Ye's warning, the two geniuses' standing, "Boss", the pellets, the room beside Yuanba's, the Main Palace), and Ch.64 whole (the door, the back row, Ye Hongling, Qin Wuyou, the seven powers, Xiao Luocheng, the seating). Yuan's ALIVE wires from Chapter 22: the third chamber night (about day 224, kept on day 224); Elegant Upheaval to hundreds (two hundred); each stroke home before the next (paid slow, with the next task); the witch's line in front of the elders (B-40, B-52); the matter of the valleys (withdrawn).
- **New:** O089 (WORKING, OPEN-18); B-51, B-52; Heavenly Star Frenzy begun (TECHNIQUES).
- **Kept as canon:** Murong Ye's warning and threat; the Governor's son, nineteen, Nascent 8; Sikong Han's distant relative, half a year, eighteen, Nascent 8; the comparison with Floating Cloud City (Xiao Yulong, Xia Qingyue, Xiao Lie); the conquest speech; the names offered and "Boss"; the lowest pellets at forty to fifty percent; the small room and the first bed in half a year; the Main Palace in the bamboo; not a fifth full; "Leave at once"; the very back; about thirty of three thousand; Yuanba at Elementary 6; Ye Hongling, seventeen; Qin Wuyou; every arrival in canon's order; the seating and Murong Hang.
- **Changed:** canon's "don't call me brother-in-law" becomes "don't introduce me as your brother-in-law's brother" (D04, O089); Yuanba's "you have my sister already" becomes his worry for Little Aunt; canon's line about never seeing the wife again not used (Che unmarried, W-29); Murong Ye has also heard Yuanba's boast (B-43); the comparison adds Jiang Yuan at True 5; Che remembers the branch's feast for Kuangyun (B-38); Yuanba's "Brother-in-law, can you believe it?" (zh) spoken as "Boss".
- **Deferred:** canon Ch.65 (the toasts, the sects choosing opponents, Xuan Ao's proposal, Xuan Yu and Li Hao) to Chapter 24.
- **Adaptation material:** manhua ch.54–55 viewed page by page (Sikong Han's saved seats agree with the novel; "Hong Mai", "Mayor" and the sect names refused; ch.55's Ch.65 pages held); donghua ep.8 could not be fetched again (sign-in), the earlier cue reading stands; Chinese 第63–64章 read and the figures checked (`Sara/study/novel/zh/RAW_CH63-64_CHECK.md`).

## Holds and payments — Chapter 22 (draft, 2026-12-04)

- **Paid:** canon Ch.61, deferred from Chapter 21 and re-derived (the name Yun; what reached Sikong Han through Kuangyun's passage; the son saved seven years ago; the sixteen entrances shown and thirty-eight forced shut; Class One without a test; the silver badge and the key; the banquet and the extra seat; "you've been pretending"; Jasmine's question) and Ch.62 whole (the walk, three thousand disciples, the banquet five years ago and two generations ago, the seven powers, Li Weihao, Xu Aoran, Murong Ye, Lan Xueruo and Che's line about the girl at home). Villa: the elders' two men at the month's end and the three burned wolves (Chapter 21 wire), Zhuang Kui's grudge given a cause, a hundred strokes on open ground, Elegant Upheaval past a hundred, Ling Jie at dawn with his sword.
- **New:** O088 (WORKING, OPEN-18); B-49, B-50; S-13 moves into Sikong Han.
- **Kept as canon:** Sikong Han's "Why Yun?"; half a year since the passage; fewer than ten Nascent at sixteen in the whole Palace; sixteen inborn entrances "a genius's talent"; every test waived, Class One; the silver badge and the key; the banquet for the sects, Che allowed in as a core disciple of Class One and an extra seat set for Yuanba; Yuanba's "pretending"; Jasmine's "How long…" and the answer (to learn Profound Skills); more than three thousand disciples taken at fifteen to eighteen and staying to about twenty; ten matches lost five years ago, two senior brothers crippled, the same two generations ago; the five old powers and the two branches (玄心宗, 云阳宗, 铁枪门, 七杀剑阁, 风云玄府, the Xiao Sect's and the Burning Heaven Clan's New Moon City branches, checked in the Chinese); Li Weihao seventeen at the third level and Xu Aoran eighteen at the fifth; Murong Ye's arrogant nod and glare; Lan Xueruo's "no wonder Elder Sikong snatched you", her not being from New Moon City, her joke and Che's reply.
- **Changed:** Sikong Han's news is this world's (no rear-mountain sentence; the clan did not touch Xiao Lie because Heavenly Sword Villa came for his other grandson the next day; D13, D16), told from the elder's side without repeating Yuanba's Chapter 21 gossip; Che names his brother, so Sikong Han believes Yuanba's boast (B-49); "brother-in-law" stays Yuan's (D04): Lan Xueruo asks whether Che is "the famous brother-in-law" and Yuanba answers "Brother-in-law is his brother!"; her "So the elder brother married Junior Brother Xia's sister at sixteen" is said of Yuan, and her joke turns on "some girl at home" (all Chapter 22); Che's reply speaks of "one at home" (Lingxi, who promised no such thing; canon's line is about his wife, which in this world is Yuan's).
- **Deferred:** canon Ch.63 (Lan Xueruo to the Medicine Department, Murong Ye's warning, the two geniuses' standing, "Boss", the pellets, the room beside Yuanba's, the Main Palace) to Chapter 23.
- **Adaptation material:** donghua ep.8 English subtitle cues 143–300 read (Sikong Han's regret, in his own words; the donghua has Lan Xueruo and Murong Ye come from sword practice, not used: the novel has them walking the path); manhua ch.52–53 viewed page by page (order confirmed; Sikong Han's "the Xiao family must be blind" used in his spirit; Li Weihao bare-chested and Xu Aoran with a book, not used: the novel gives only their names, ages, realms and Xu Aoran's white); Chinese 第61–62章 read and the figures and names checked (藍雪若, 慕容夜, 許傲然, 李圩昊; notes in canon/SCENE_COVERAGE_022.md). Refused: "Mystic", "Xinyue", "Heavenly Spirit vein", "Class A", "Si Kong Han", "Xiao Chen", "Flaming Sky Sect", "herbs hall", "Li Yu Hao", "Xiao Tribe", the donghua's "wedding banquet" and its Palace Master's name (Qin Wuyou, not in the novel's text so far; not used), the manhua's "married my sister six months ago" said of Che.

## Holds and payments — Chapter 21 (draft, 2026-12-04)

- **Paid:** canon Ch.59 (deferred from Chapter 20: the imperial city branch, Sikong Han, the Smoky Red Fairy Dress, the gift, the bravado explained, the New Moon Profound Palace and Xia Yuanba) and Ch.60 to Sikong Han's "seven years"; Yuanba's letter from the Palace (Chapter 20) met in person; the Master's hundred strokes (Chapter 20 wire) done on day 194; Elegant Upheaval (given on day 172) begun.
- **New:** O087 (WORKING, OPEN-18).
- **Kept as canon:** the dress (under fourteen, heavenly silk chiffon, eighty-one blood red crystal tassels, five hundred Purple Profound Coins, warms the blood and wards off evil); "Daughter" and Jasmine's fury; the gift to make a friend; the clerk's first level of the Nascent Profound Realm and Pu He's reading; the reasoning of the bravado; "we are… truly alike"; seventy-two Profound Palaces, thirteen departments, the three Palace Chiefs; Yuanba at fifteen and a half and two metres twenty or more, the stopped bear hug, Class One through his grandfather's friend, a Vice Palace Chief; the new Palace Chief's day and the banquet; Senior Brother Zhan and the Seven Profound Tablet; the Tyrannical Emperor's Divine Veins (more than twice as wide, a different structure, tenfold effort past the Nascent Profound Realm, never the True); Sikong Han about forty, the dark robe, "Where is he?", "seven years".
- **Changed:** Yuanba's 姐夫 is "Brother Che" (D04: "brother-in-law" is Yuan's since Chapter 03); his search starts the morning after the expulsion he saw (Chapter 08) and runs five months (canon six; Chapter 11 "next month", Chapter 20 "since the second month"); "apart from Grandfather, Little Aunt and his brother" (Chapter 21, D03); on the walk the Palace's talk of the Villa Master's personal disciple (B-43, B-47) and Kuangyun's passage half a year ago (B-38; canon Ch.61 has it); Pu He's "a place at the same level of the Sanctuary or the Ocean Palace" (Ch.59) said as "far above anything in this empire" (Chapter 21) (no later-canon places named early).
- **Deferred:** canon Ch.61 (the name Yun, the son saved seven years ago, the sixteen entrances, Class One without a test, the banquet) to Chapter 22, to be re-derived: Xiao Lie was never sentenced in this world (D13, D16).
- **Adaptation material:** manhua ch.51–52 viewed page by page (W-139); donghua ep.8 English subtitle cues 150–270 read again; Chinese 第59–60章 read and the figures checked (notes in canon/SCENE_COVERAGE_021.md). Refused: "mystic", "Si Tu Han", "Royal Lord Divine Meridians", "Great Emperor Vein", "Class A", "Basic Mystic first level", "Heavenly Spirit vein", "Xinyue"; the manhua's completed bear hug.

## Holds and payments — Chapter 20 (draft, 2026-12-04)

- **Paid:** Ling Jie's deferred match (Chapter 19 wire); the letter with the news (sent); the route of the second stage (through on day 165); the Villa Mistress's "witch" carried to Qingyue; Che's road to New Moon City (canon Ch.57) and the Black Moon Merchant Guild (Ch.58).
- **New:** O086 (WORKING, OPEN-18).
- **Kept as canon:** seven hundred kilometres in a little over a month; three hundred and thirty kilograms of pig iron, four hundred steps the first day, the breakthrough held down; the sixteen-metre leap and the flame at will; the first gate, not before the seventh level of the Nascent Profound Realm; the directions, the plaque, the Divine Phoenix Empire; the disguise and the chirp; three tenth-rank Fire Spirit Pills at one hundred Purple Profound Coins each; the ranks of pills; "Done!"; the Profound Currency Card; the core, Pu He, the killing intent, "It's useless to me", not a fifth.
- **Changed:** his savings are the eighteen hundred Yellow Profound Coins of Chapter 12 (canon Ch.58: "a little more than a thousand"), and he thinks of his brother (B-47); canon's Asura legend kept plainly ("the Asuras of hell in the old legends", Chapter 20; canon Ch.58: "a Hell Asura in legends").
- **Corrected from the English:** 七百公里 is seven hundred kilometres; the English "three hundred fifty kilometers" (Ch.57) halves it (its Ch.39 renders 不到兩百公里 as "nearly two hundred kilometers", so the halving is not a unit convention). The novel's original governs.
- **Deferred:** canon Ch.59 (the imperial city branch, Sikong Han, the Smoky Red Fairy Dress, the gift, the bravado explained, the New Moon Profound Palace gate and Xia Yuanba) to Chapter 21; a draft carried it and ran to about 7,800 words (W-34).
- **Adaptation material:** manhua ch.50–51 viewed page by page (W-130; images in /tmp only); donghua ep.8 English subtitle track read in full; Chinese 第57–59章 read and the numbers checked. Refused: "mystic", "Si Tu Han", "Xinyue", "Chamber of Commerce", "Fire Spirit Herbs", "green coins".

## Holds and payments — Chapters 18–19 (draft, 2026-12-04; split W-129 at canon's chapter line: Ch.55 and Hengliu's grade in Chapter 18; Ch.56, the six Sheath Swords, the Villa Mistress and the ruling in Chapter 19)

- **Paid:** what Hengliu is now (low-grade Earth Profound Artifact); the six Sheath Swords; the thunder in his Profound Energy; the Master's bottles; the Villa Mistress's pity, answered to her face; what the Villa says about the swords; canon Ch.55–56 (deferred from Chapter 17).
- **New:** O085 (WORKING, OPEN-18).
- **Kept as canon:** the flames tens of metres high and the melting stone; the crimson veins and entrances; the fourth level to the tenth in minutes and the tongue bitten three times; Xia Qingyue's three and a half years; "lightning should strike you from the heavens"; the first level of the Nascent Profound Realm; the fingertip flame; command and immunity; "a strength that opposes the heavens"; "even this princess would want to kill you"; the dragon's four pieces, the bent dagger, the core at the end of the neck, the corpse into the Pearl; the month's rule; Star God's Broken Shadow and its numbers; the grey wolf; "a waste of your comprehension".
- **Changed:** "Seeds of the Evil God" is "the Heretic God's Seeds"; canon's "Five Secret Grounds" is said plainly; 潘多拉魔盒 is "a forbidden box"; casing follows WRITING §8 (Profound Energy, Profound Strength, Profound Skill).
- **Added from the donghua (ep.7):** "Grandpa… Little Aunt… I've taken the first step"; the brag and "If you went a single day without bragging, you'd die".
- **Deferred:** Ch.57 onward (New Moon City, the Black Moon shop; manhua ch.49, donghua ep.8) to Chapter 19 (as written in W-123; after the W-129 split, to Chapter 20).
- **Adaptation material:** manhua ch.48–49 viewed this pass (W-123; page images kept in /tmp only and deleted); donghua ep.8 subtitle track read in full (it begins at Ch.57); Chinese 第55–56章 read and the numbers checked. Notes in canon/SCENE_COVERAGE_018.md.

## Holds and payments — Chapter 17 (draft, 2026-12-04)

- **Paid:** the fourth Sword Tribulation (Chapter 16 wire; O082–O084); "by her next letter he would be standing in the Spirit Profound Realm beside her"; the Master's winter task, done once; canon Ch.53–54: the blood, the faint, the girl's last words, the tears, the bead swallowed, the crimson flame.
- **New:** O082 (USER, W-117/W-118), O083, O084 (WORKING, OPEN-18, approved W-119); B-46; S-16.
- **Kept as canon:** the three warnings; "I… don't want… to die… Still haven't… avenged… mother… and brother" (Ch.53); "this princess" and "I"; hatred; "Didn't we make a deal?"; the drop of blood; the cuts and the mouthfuls; a fifth, a third, a half; the girl's last words; "Why did you save me?"; "I was saving myself"; "a very… very beautiful girl"; the 1.3 million and the name; her tears; "You can't… bully masters like that" (Ch.54); three months; "not allowed to just casually touch my face without my permission"; his seven million seven hundred thousand; the bead; the crimson flame.
- **Changed:** the bead is "one of the Heretic God's five Seeds" (Chapter 17; the translation's "Seed of the Evil God" (Ch.51–54) is refused; the page has used "Heretic God" since Chapter 13); the epithet is written "Blood-soaked Jasmine"; the paragraph from Jasmine's mind (her brother's face) is left out of Che's unit; the translator's note is not carried.
- **Deferred:** Ch.55–56 (the fire Profound Veins; the Star God's Broken Shadow) to Chapter 18, with Yuan's results.
- **Adaptation material:** manhua ch.46–47 viewed (Sara/study/manhua/VIEWED_CH46-47.md); refused: "Mo Li", "The Bloodied Mo Li", the "half an hour later" caption. Donghua: ~~unavailable~~ **paid 2026-12-04 UTC (W-120): ep.7 viewed as its official English subtitle track** (`Sara/study/donghua/EP07_CH52-56.md`). Adopted: "Have you forgotten that I'm a physician?" and "Drink as much as you need" (S1). Refused: "fairy" for angel; Che already knowing her name; the cut tears. Chinese original 第53–54章 read: S1 wording corrected ("driven to his death", the angel made a demon, "apart from the times he dragged himself back", her eyes and voice); the missed beat of her brother's face and her vow never to cry restored as Jasmine-focal units S3 and S5. Open: the name of Jasmine's strike (星神煌灭斩, print edition and donghua).

## Holds and payments — Chapter 16 (draft, 2026-12-04)

- **Paid:** the first stage of the Heaven's Might Sword Art on day 29 ("less than a month", Chapter 14); the Sheath Sword behind the back through the whole sequence of the Five Returning Forms (in three months, O076); the letter in the drawer, sent; Qingyue's first letter; True 6 to True 10, and the fourth Sword Tribulation waiting (O055, O081); canon Ch.51–52: the ember and the dive, the Fire Spirit Grass, the bead, the five flee, Jasmine's strike and collapse.
- **New:** O080 (WORKING, OPEN-18); B-44, B-45.
- **Kept as canon:** the scarlet soil; "it is keeping the fight away from its den"; the ember, the boulder, the flare and the dive; fifty Fire Spirit Grass, one refined; the clean den; the bead and the imprint; the bead feels like his own; the five flee burned; "You have no right to know this princess's name"; "your gaze is cold and ruthless"; Star God's Brilliant Annihilating Slash; four pieces; the poison erupts.
- **Changed:** nothing in Che's thread beyond the butterflies (B-44: the dragon dies as in canon).
- **Deferred:** Ch.53 onward (the blood, the tears, the bead swallowed) to Chapter 17.
- **Adaptation material:** manhua ch.43–45 viewed (Sara/study/manhua/VIEWED_CH43-45.md); refused: "steamed hams", "come to your dad babies", "Emperor Mystic Beast", "fire herbs", "summoning spell". Donghua: ~~unavailable~~ **paid 2026-12-04 UTC (W-120): ep.6–7 viewed as its official English subtitle track** (`Sara/study/donghua/EP05-06_CH30-51.md, EP07_CH52-56.md`); nothing in the prose changed; refused: nothing new; open: the name of Jasmine's strike (星神煌灭斩).

## Holds and payments — Chapter 15 (draft, 2026-12-04)

- **Paid:** Ling Jie's second match at dawn on day 18 (Chapter 14 wire), two exchanges to one; canon's four months, the five of the Burning Heaven Clan, the Flame Dragon and the battle (Ch.48 end to Ch.50).
- **New:** O079 (WORKING, OPEN-18).
- **Kept as canon:** twenty-three seconds; the Iron Sand Vine pellets; the levels at one month, two and a half months and ten days before; "Someone is coming"; the five warning signs; the Burning Heaven Clan's talk; the call in his heart and his Profound Veins; the last Star Concealing Grass; the cave, the blade and the crater; the dragon's speeches; the four forms of the Burning Heaven Blade; Jasmine: a true dragon, not a Flood Dragon; "A coward will never climb to the summit".
- **Changed:** his brother, with a master, a sect and its stores, is among Che's reasons for going toward the cave (D16, B-27); Jasmine says "petty" where the translation has "wuss"; the four elders are not called brothers on the page.
- **Deferred:** Ch.51 onward to Chapter 16. W-114 split the first draft (Ch.48–52 with Yuan's whole four months, about 10,000 words) into Chapters 15 and 16 (WRITING §2).
- **Adaptation material:** manhua ch.40–42 viewed in W-111 (Sara/study/manhua/VIEWED_CH39-42.md). Donghua: ~~unavailable~~ **paid 2026-12-04 UTC (W-120): ep.6 viewed as its official English subtitle track** (`Sara/study/donghua/EP05-06_CH30-51.md`); nothing in the prose changed; refused: the Thorn-Tooth Beasts, the movement art before the cave, three months for four levels.

## Holds and payments — Chapter 14 (draft, 2026-12-03)

- **Paid:** the ceremony on day 16 (O074) with the elders' gifts and the Ancestral Hall (O077 wire); the Heaven's Might Sword Art begun; "Are you the princess of some empire…" (Chapter 13 wire) answered in canon order.
- **New:** O078 (WORKING, OPEN-18); B-43.
- **Kept as canon:** Elementary 1 in seven days through all fifty-four entrances; Jasmine's seven days; the waterfall, the two blows, "Don't… help… me…", her skirt (once), the vine pool and the herbs; "More or less"; "I won't let myself die"; the boulder; the method; "until I've conquered this waterfall"; the clothes; "not an imperial princess"; the taboo poison; the five secret grounds and the Seeds; the shop in Cyan Forest Town, in canon's order and before the four months.
- **Changed:** his family's humiliation is the Fifth Elder's house at its gate, and his brother is among his reasons (D16, B-27); the town talk says why Kuangyun left (O075, B-38).
- **Deferred:** the four months into winter and everything after (Ch.48 end onward) to Chapter 15 (paid in Chapters 15 and 16, W-114, to the end of Ch.52).
- **Adaptation material:** manhua ch.39–42 viewed (Sara/study/manhua/VIEWED_CH39-42.md); refused: "Mo Li", "Mystic", "Heavenly Poison Bead", "Evil God", "Burning Heaven Sect", the "breeze" joke, the shop moved after the four months. Donghua: ~~unavailable~~ **paid 2026-12-04 UTC (W-120): ep.6 viewed as its official English subtitle track** (`Sara/study/donghua/EP05-06_CH30-51.md`); nothing in the prose changed; refused: the second level in half a month.

## Holds and payments — Chapter 13 (draft, 2026-12-03)

- **Paid:** Jasmine's offer (Chapter 12 wire); B-40 on the page (the Villa Mistress learns, from Yuan himself, day 9); the Sheath Sword correction begun ("in three months"); C027 verified (Ch.45–46).
- **New:** O076 (WORKING, OPEN-18); C043 (canon Ch.43–46).
- **Kept as canon:** the three conditions and what Che knows of each; "Thirteen"; the kowtow refused and the forced kneel; the shoulder; what he saw (said once); "Jasmine"; his promise; the Indestructible Blood of the Heretic God and its story; what it really does; the devouring borne in silence; her punishment and her shock; eleven entrances; "all fifty-four"; "Sky Poison… Purification!"; "Purifying Medicine"; the Seven Gates, Berserk and the five realms; three days in the Pearl; into the range.
- **Changed:** canon's memory of opening Qingyue's entrances with silver needles is dropped (D04, O061); the vow is the one made at home (D16, Chapter 10), with the message to his brother; the coarse joke is said once and plainly (O076).
- **Dropped:** the narration's aside on profound arts (Ch.46).
- **Adaptation material:** manhua ch.35 pp.12–14 and ch.36–38 viewed (Sara/study/manhua/VIEWED_CH35-38.md); refused: the coarse joke and the beating, her offer to ease the pain for a scream, "twenty years", the manhua's names. Donghua: ~~unavailable~~ **paid 2026-12-04 UTC (W-120): ep.5–6 viewed as its official English subtitle track** (`Sara/study/donghua/EP05-06_CH30-51.md`); nothing in the prose changed; refused: "three hundred conditions".
- **HOLD E06, Xiao Sect (Kuangyun):** still at the inn; Che cannot go back to the town (B-38).

## Holds and payments — Chapter 12 (draft, 2026-12-03)

- **Paid:** HOLD E06 (Kuangyun on the road; the plan for Che's road, O069, carried to Cyan Forest Town); O071's refusal answered by a second, open order (O075); Ling Yuefeng on the page (O053); the Chapter 11 wire (the Villa Master hears of True 5 from Yuan).
- **New:** O073 (USER, W-105); O074 and O075 (WORKING, OPEN-18); B-38 and B-39.
- **Kept as canon:** Cyan Forest Town and its distance; the Silver Dragon Mercenary Group and Yin Long; the machete, the clothes and "Strip!"; Xiao Ba breaks them; Che at the door; "ruin his face" and "cut out his tongue"; the pharmacy and the two herbs; the Scarlet Dragon Mountain Range and its legend; the powder; "My name is Yun Che"; the thrown blade; Jasmine's kill, her rebound, her name, the leaf, her questions about the Pearl, the throat, "if I die, you die", the Emperor Profound Realm, Xiao Jiu's death, the wolf, the bite, her verdict on his veins and the offer.
- **Changed:** Kuangyun's reasons (canon's jealousy over Che's marriage is gone, D04): the frame Che broke, Yulong, "Who is watching here?" (Chapter 12, O075); Moshan's objection is the second, after the gate (O071); canon's comparison of Jasmine with Qingyue is dropped (D04); Che's money is the eighteen hundred coins of Chapter 10.
- **Adaptation material:** manhua ch.30–35 viewed (Sara/study/manhua/VIEWED_CH30-35.md); refused: Yin Long grey-haired; Che calling for wine in the inn. Donghua: ~~unavailable~~ **paid 2026-12-04 UTC (W-120): ep.5 viewed as its official English subtitle track** (`Sara/study/donghua/EP05-06_CH30-51.md`); nothing in the prose changed; refused: "Dalarnite", "Mystic".
- **HOLD E06, Xiao Sect (Kuangyun):** waits at the inn for two dead guards; what Moshan reports (B-38, arc 2).

## Holds and payments — Chapter 11 (draft, 2026-12-03; section added W-147 from the chapter's own footer, which was the only record)

- **Paid:** Chu Yueli's examination of all fifty-four (Ch.37); the name, the Heavenly God's Spiritual Veins (TERMS Held released); Xiao Ying's grave and the tablet; Kuangyun's plan for Che's road ends at the western gate on Moshan's word (O069, O071); Ling Wugou's arrival (O056, O065); Chu Yueli's alibi aloud from the roof (B-34); Yuan's debt for night 4, repaid with six of her entrances (O072, B-37).
- **New:** O070, O071, O072. Butterflies shown: B-13, B-14, B-15, B-26, B-27, B-29, B-30 and B-34 to B-37 (the chapter footer).
- **Changed:** canon's "spirit doctor" and "widow" lines belong to Che's marriage (D04) and are not spoken; canon's three items are not on the page (B-36); no gorge, so the farewell and the tablet happen at Xiao Ying's grave and Lingxi is kept home (B-30, D16); Chengzhi rides with the Sect and Yulong stays on his bed (B-29).
- **Held (alive at the end):** Frozen Cloud's debt to Yuan; Chu Yueli's report to Milady (paid by letter, Chapter 16; the Palace Master's question, Chapter 21); Yuan's own fifty-four unknown to Frozen Cloud; Yuanba's veins and New Moon City (paid, Chapter 21); Sikong Han and the tablet (Chapter 22); the token on the stone table; the Clan Master's hatred of the Fifth Elder's house; Kuangyun's grudge and Lingxi "in a year" (P-014).

## Holds and payments — Chapter 10 (draft, 2026-12-03)

- **Paid:** D16's re-placement (the visit, the history and the vow in the Fifth Elder's courtyard, B-30); D15's re-cause of Ch.33–34 (O069: Yulong as Kuangyun's attendant, the porridge boast, the plot on Che's road; the first stab breaks nothing left); D09 (True 5 at first light, O055); D08 (all 54 and the purification, O068).
- **New:** O068 (WORKING, OPEN-18): Chu Yueli's choice on night 4 reconciles O061 and O055. O069 (WORKING, OPEN-18). B-34: the clan suspects the Fifth Elder's house.
- **Kept as canon:** the abandoned house; the pill; the Guest Hall; the dagger, the window, Xiao Yang; the stab under the navel; Xiao Gu; Xiao Li's insider; the fires; the debt; the blood on the wall; the old room, the clothes and the savings; the embrace; the surname Yun, the exchange, Xiao Ying's death, the Heavenly Profound Treasure, the pendant; the vow of three years (re-made).
- **Removed:** the gorge; Chu Yueli's promised protection and canon's "a good wife; to the very end, she did not tear up the marriage certificate" (Ch.35; D04, D14); canon's eyes, ears and groin (their cause is gone, O069); the narrator's warning (carried as Che's resolve).
- **Adaptation material:** manhua ch.24 pp.9–14, ch.25–26, ch.27 pp.4–7 viewed; donghua ep.4 19:09–20:24. Adopted: "that day will never come", "not deep", the door closing on its own, "I left them a big gift", "I'm not blind".
- **HOLD E06, Xiao Sect (Kuangyun):** loses his attendant; the plan for Che's road; leaves on day 5 with Chengzhi (Ch.37, Chapter 11).

## Holds and payments — Chapter 09 (draft, 2026-12-03; rewritten W-96)

- **Paid:** D14's open cause (O066: Xiao Ba sent round Yuan meets Qingyue; Chu Yueli comes down for her disciple); D13 (Yuan guards them today, and walks them home); O065 (the jade passes to Yuan; Xiao Lie names Ling Wugou before the clan).
- **New:** D16 (author W-96, O067): the frame collapses under the changed backing; no Reflection Gorge. Chu Yueli feels the thirty-six on the steps (O067).
- **Kept as canon:** the ice from a clear sky; the Profound Floating Technique; the Seven Fairies and "ten of me"; Kuangyun's courtesy; "Master"; the city struck dumb; Yulong's cold sweat; the marriage answer (re-asked, C020); the plea and its price (re-made as the month); the sigh and the wave; "Xiao Lingxi is a person of Xiao Clan, not your Xiao Sect"; the gift; the law's range (three months, fifteen years); "shut her in"; Xiao Lie's bow; "I will still be nearby"; the chair.
- **Removed:** the sentence; Xiao Lie sharing it; Xiao Cheng leading them to the rear mountain; Ch.33's "imprisoned"; the gorge visit of Ch.35–37 is re-placed to the Fifth Elder's courtyard (B-30, Chapter 10).
- **Adaptation material:** manhua ch.21–23 and ch.24 pp.1–8 viewed (`Sara/study/manhua/VIEWED_CH21-24.md`, private); donghua ep.4 14:08–19:09. Adopted: "ten of me", "because of me", the ice cracking on Xiao Ba, Moshan's hand on the sleeve. Refused: the certificate, "Mystic Void", the slap, Yulong with two hands.
- **HOLD E06, Xiao Sect (Kuangyun):** shamed; the chair; leaves on day 5 (Ch.37, Chapter 11).

## Holds and payments — Chapter 08 (draft, 2026-12-03)

- **Paid:** O063 at the assembly (Xiao Ba and Xiao Jiu stop at Yuan; Moshan hands the theft to clan law; Xiao Lie, not Yuan, strikes the law Elder); D13 in part (Che asks Yuan to guard them; "I leave tomorrow, Che…" / "Then guard them today"); B-29 (Chengzhi takes the sneer, the toad line remade for an unmarried Che, D04); the Villa route (O065: the jade token, Ling Wugou tomorrow; AUDIT_W85).
- **Kept as canon:** the assembly order, the late arrival and the joke, the founder's story, Yunhai's kneel, the countdown, the eagle seal and the pillow, the plea, the three questions and the smell trap on Kuangyun and Xiao Li, the 233 courtyards, Xiao Lie's strike and oath, Yulong's dare, the admission, "bastard", the expulsion and the kowtows (Ch.25–30).
- **Dead (D14, W-84):** canon Ch.31's certificate and the attempt on the marriage; Ch.31–32's remainder (Chu Yueli, the ruling) is Chapter 09's; the gorge is removed there (D16).
- **Adaptation material:** manhua ch.15–20 viewed page by page (92 pages, `Sara/study/manhua/VIEWED_CH15-20.md`, private); donghua ep.4's English subtitle track re-read in full (`canon/SCENE_COVERAGE_008.md`). Refused: the trap on Yunhai alone (manhua), Yunhai lunging (manhua), "18 years", the Third Elder and the "Discipline Room" as clan law (donghua).
- **HOLD E06, Xiao Sect (Kuangyun):** on stage; turned back to Lingxi at the chapter's end (Ch.32, Chapter 09).

## Holds and payments — Chapter 07 (draft, 2026-12-02)

- **Paid:** O058 (the author's W-77: the hand and the cultivation, in Chapter 07); D08 (fourteen more entrances by Yuan's own means; canon's needles and "three reasons" removed); D04 (canon's "come sleep on the bed" dead).
- **Kept as canon:** the grave and Yulong overhearing (Ch.20, Che's secret, D01 kept with Xiao Lie); the Sect's arrival at five, Moshan, the Powder, Kuangyun's sight of Qingyue, Moshan's warning, the whispered methods and the kowtow (Ch.22–23); "like his name" and the transmitter, Lingxi in black (Ch.24).
- **New butterfly:** B-28 (Yulong crippled from day 3; canon's Ch.34 dantian stab must be re-caused).
- **Adaptation material:** manhua ch.11–14 viewed; donghua ep.4's English subtitle track read in full and two frames viewed (it runs ahead, through Ch.25–36; held for Chapter 08) (`canon/SCENE_COVERAGE_007.md`).
- **HOLD E06, Xiao Sect (Kuangyun):** on stage; the assembly and the parentage reveal open Chapter 08.

## Holds and payments — Chapter 06 (draft, 2026-12-02)

- **Paid:** Chapter 05's "Xiao Bo will shout in the hall"; O019 day 2 (the 33 mapped, the first touched).
- **Kept as canon:** the letter, Xiao Bieli and Xiao Zheng's will (Ch.14–15); Yulong's pointers, the palm and the two teeth (Ch.16).
- **Dead (D04, W-50):** canon Ch.15's wine probe and Che's lie about the bridal night; the mark already told Yulong.
- **Adaptation material:** manhua ch.9–10 viewed panel by panel; donghua ep.3 watched in full (`canon/SCENE_COVERAGE_006.md`).
- **HOLD E06, Xiao Sect (Kuangyun):** the party is within days; Kuangyun arrives in Chapter 07 (Ch.16–17).

## Holds and payments — Chapter 05 (draft, 2026-12-01)

- **Paid:** Chapter 02's stable promise (horses inspected at dawn, Xiao Yang thanked in person); D04 (canon's bridal blanket becomes Yuan's robe; Qingyue's twinge on the hill is dead); W-29 (the confession without an engagement).
- **Kept as canon:** Jasmine's arrival in the Pearl and the Star Concealing Grass (Yun Che's own, S-06), in canon order.
- **Adaptation material:** manhua ch.7–9 viewed panel by panel (`canon/SCENE_COVERAGE_005.md`).
- **HOLD E06, Xiao Sect (Kuangyun):** the letter arrives at the end of Chapter 05; the hall and Ch.14–16 open Chapter 06.
- **Moved to Chapter 06:** the 54 entrances over the first mornings (O019, D08).

## Holds and payments — Chapter 04 (draft, 2026-12-01)

- **Paid:** D09 (the first paired circulation, True 3 → 4), D10 (why the sect was hidden: the Villa–Frozen Cloud rivalry), D01 (Seventh Uncle Liu is Yancheng's friend).
- **Adaptation material:** manhua ch.5–6 viewed panel by panel (`canon/SCENE_COVERAGE_004.md`).
- **HOLD E04, Frozen Cloud:** Chu Yueli on stage at the window (canon Ch.7); her public entrance stays at Ch.31.
- **HOLD E06, Xiao Sect (Kuangyun):** canon announces the visit at Ch.14 (Chapter 06 by the matrix).

## Audit W-86–W-89 (2026-12-02)

- Rows re-read against W-72 (O055), W-77 (O058) and W-84 (O063): D09's calendar and Spirit 1 timing corrected; D11 and D13 opened by day, not week; D07's cause note no longer points at the withdrawn Jiang–Xia argument; D08 paid in Chapters 06–07; D14 (backing) and D15 (Yulong crippled) entered, both already shown in Chapter 07.
