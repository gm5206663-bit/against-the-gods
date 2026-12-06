# WRITING — the style band

**Owns: the prose voice, the style band every chapter must sit inside, point of view, and scene craft.**

*Kind: standing rules, not a state record. They do not age with chapters; examples cite the chapter they came from. Checked against the end of Chapter 21 in W-147: every rule still applies. The current state of the story is `STATUS.md`.*

---

## 1 · Voice principles

- **Canon style first (USER, W-43).** Clear, clean, readable. Say what happens in the cultivation world plainly: name the energy, the meridian, the realm and the result, and show what can be seen. §8 sets the rules.
- **Consequences and spectacle both.** A breakthrough, a fight or a loss is shown as it happens (light, cold, heat, sound, the onlookers' shock), and it leaves a mark on body, relationship and world.
- **Show power through what it does and what people see.** Canon names the phenomenon and, when needed, says plainly what it means (Ch.31: "the only people that can float in the sky… must at least reach the Sky Profound Realm"). Counts in prose are printed by tools (L-10).
- **Each viewpoint character thinks in their own way.** Each POV character thinks in their own register (§6 sets who holds the view, and when). Canon leads keep their canon temperament unless a ruled divergence changes it.

---

## 2 · The band

| Axis | Under-styled (fails) | In-band | Over-styled (fails) |
|---|---|---|---|
| Pacing | listless summary | scene-driven, one beat at a time | rushed, no pauses |
| Imagery | none | 1–2 concrete recurring images per chapter | ornate, every sentence decorated |
| Dialogue | on-the-nose | what people mean under what they say | ornate to the point of parody |
| Emotion | flat | earned, specific | melodramatic |
| Lore | info-dump | folded into action | absent when it matters |

A chapter outside the band fails RULES gate 10. Choose the levels by chapter type and state them on the card.

**Length (USER, W-34).** A chapter is **4,000–5,000 words** of prose, the length of the accepted Chapters 01 and 02 (about 3.8k and 4.4k when first accepted; about 4.1k and 4.8k after the W-46 rewrite). The length is filled with scenes, never with summary: more beats walked, more reaction in the room, more of the people in it. `tools/lint_prose.py` warns outside 3,500–5,500 (`config.json` `style.chapter_words`).

**Two parts (USER, W-134: "Split into two parts").** When the source beats a chapter must walk (L54) need more than 5,000 words, the chapter is not cut and not renumbered. It is split into **Part One** and **Part Two** at the titled scene nearest its middle (`# Part One` / `# Part Two` lines, RULES §6). Each part is measured by itself (1,800–5,000, `style.part_words`); a split chapter has exactly two parts (lint PARTS fails otherwise). Fifteen chapters were split on 2026-12-04: 03, 04, 05, 06, 07, 09, 10, 11, 12, 13, 14, 15, 16, 17, 20.

**Two files (USER, W-140: "Chapters who crose 5 thousands split them into two parts"; asked, the author chose "Two files, same chapter number").** The two parts are two files: `Chapter_NN_Part_1.md` holds the title line "# Chapter NN — Title (Part One)", the card, the chapter notes and `# Part One` with its scenes; `Chapter_NN_Part_2.md` holds "# Chapter NN — Title (Part Two)", `# Part Two`, its scenes and the Footer for the whole chapter. The chapter number stays the same and nothing is renumbered. The tools read the two files as one chapter (`tools/_common.py`), and `tools/check.py` fails a chapter over 5,000 words kept in one file. Seventeen chapters were moved into two files on 2026-12-04: 03, 04, 05, 06, 07, 09, 10, 11, 12, 13, 14, 15, 16, 17, 19, 20, 21; the prose, card and footer were checked unchanged by hash. Chapters 01, 02, 08 and 18 are under 5,000 and stay whole.

---

## 3 · Dialogue share

- **Standard scenes:** ~13–30% dialogue, rest action/interior.
- **Argument / confrontation:** up to ~44–66% dialogue.
- **Hush scenes (grief, awe, recognition):** ~8–15% dialogue, rest silence and description.

Vary chapter endings: a short sharp line, a longer closing passage, or an action still under way. Do not use the same kind twice in a row.

---

## 4 · Recurring images

1–2 recurring images per chapter, used where they fit. Track them in `tools/` output and in `CANON` coverage, so that an image left out for a long time is left out on purpose.

---

## 5 · OC voice

The author's OC(s) get a voice law in `foundation/OC.md`: a one-line "how they sound", a never-list (what they would never say/do), and a register. Sara checks OC voice against this in every pass (RULES gate 12).

---

## 6 · Point of view — canon style, naturally where needed

**The author's ruling (OPEN-12, 2026-12-01):** "canon style, naturally where needed." He asked Sara to learn it from his other projects first. This section is what she learned, applied here.

**What his projects do.**
- *Senior Brother Steady* rotates the focal mind by scene (Changshou, then Xuan Yuan, Qi Yuan, Ling'e), marks a mid-scene change with `* * *`, and labels source versus original in the footer. Its reassessment asks for "a clear focal experience for each meaningful unit of action", or a deliberately established omniscient voice, and never unmarked drift.
- *Soul Land 3* runs the Perspective Panel Doctrine. A canon scene that belongs to a canon character is staged from that character's panel, checked against canon and adapted with the butterflies applied. A panel with no canon behind it is an invention and is labelled as one.
- The master self-file's POV-leak lessons: a panel carries only what its holder can see or know. The narrator may know more; the character does not. Yuan's reputation is shown through what other people say.
- None of them use quotas. Direct feeling is allowed in every panel (the 2026-11-12 order).

**The doctrine for this story.**
1. **Close third, past tense, one mind per unit.** A unit is a scene, or the stretch after a `* * *` break. Change minds only at a break.
2. **Yuan is the home viewpoint.** Most units are his, because the story is his. He notices, chooses and moves (L3).
3. **Canon's own panels stay with their owners.** Where the novel stages a beat inside Yun Che, Qingyue, Xiao Lie, Lingxi or Chu Yueli, that beat may be written from their panel. Read it out of the chapter first, then show what changed because Yuan exists (the Butterfly Law). Yun Che waking with the Pearl on the wedding morning is the first such panel.
4. **Invented panels are labelled.** A panel with no canon source cites the AU row it rests on (O### or D##), and the footer says so.
5. **Change viewpoint only when needed.** Leave Yuan only when his eyes can't carry what the reader must have: a secret he can't know, a canon beat that lives in another mind, or how others see him. Return when that job is done.
6. **No leaks.** Inside Qingyue, write her Heart of Snow Glazed Glass and her Frozen Cloud secrets; inside Yun Che, his Azure Cloud memories. None of it reaches Yuan's panel without a discovery (gate 17).
7. **Yuan's own looks and legend** belong to other people's eyes, never to his narration (OC.md, Appearance).

**The footer line, one per unit:**
```
### Panels
- S1 · focal: Jiang Yuan · source: Ch.1
- S2 · focal: Yun Che · source: Ch.1-2
- S3 · focal: Xia Qingyue · source: AU O019
```
`tools/pov_check.py` enforces the structure (gate 19). The cold read judges the leaks.

---

## 7 · Scene craft (merged from CRAFT.md, 2026-12-01)

**Scenes.**
- Open with what is happening. Realm, rank and bloodline come out through the action.
- One pivot per scene. If two pivots fight, the scene is two scenes.
- End with something moving forward: a decision, a consequence, or a question left open (`foundation/ADAPTATION_MODULE.md`).
- Dramatize the source beats in canon order. Never time-lapse over a pivotal beat (RULES hard fails).

**Fights.**
- Stakes first, choreography second. Every fight has consequences.
- Power is felt as pressure on the *other* person: show the onlookers' strain, not a number.
- Aftermath is mandatory (gate 8): an injury, a debt, a changed relationship, or a revealed limit. A limit shown is a present limit (O003).

**Cultivation and breakthroughs.**
- A breakthrough changes the character's standing in the world. Show that; keep the visual effects brief.
- A higher realm changes how others treat the character. The realm ladder is in `STORY.md` §3 and `foundation/TIMELINE.md`.

**Point of view.** §6 governs: Yuan is the main viewpoint; canon beats stay with their owners; one mind per unit.

**Using the adaptations (OPEN-02, W-79, W-85).** The novel decides what happens; the manhua and donghua show how it looks. All three are opened together for every chapter and every correction, never one alone. Take faces, clothes, rooms, light, blocking and lines from the adaptations wherever they agree with the novel, and note each in the coverage file.

**The world keeps its own day (L54).** The people who would naturally be there (the household, family outside the clan, backers, servants, the maid) and the customs of the day (the bride's tea, the third-day return) are on the page whether or not the plot needs them. A removed canon beat leaves its person a day of their own (L51).

**Failures I watch for (learned from the author's reassessment of another project, W-35; my words).**
- A scene is not a receipt for an old correction. If a beat exists only to show a complaint was fixed, it is dead.
- People in a room read the same moment differently, and the next action comes from that difference.
- Emotion outlives the sensible decision. Relief, fear and wanting stay in the body after the problem is settled.
- Voices differ in how people think, not in how polished their replies are. Not every exchange ends on a neat line.
- Yuan's attention has a direction in every scene: what he wants to know, what he does before he is told, what delights or angers him.
- A repeated image must change meaning or raise the stakes; otherwise cut it.
- Grading prose ("a thoughtful answer") is not showing it. Give the answer.

**Revision.** Preserve accepted bodies; label unaccepted work; present revisions for acceptance (`REVISION_*.md`). Run `python3 tools/run_all.py` before declaring a pass done, then `tools/seal.py`.

---

## 8 · Canon style (USER, W-43)

The author: "Use canon style… write clear and clean and readable… the supernatural is missing… learn from the canon novel and manhua." Studied: novel Ch.16–19 (Qingyue cultivating; the needle treatment), Ch.31 (Chu Yueli's arrival), and manhua ch.11–12 (Qingyue against Yulong; the needles), viewed page by page.

**What canon does** (measured per 1000 words on Ch.1–19 and Ch.31):

| Feature | Canon | My Ch.01–04 before W-43 |
|---|---|---|
| Similes ("as if", "like a", "the way a…") | 0–2.2 | 3.0–4.6 |
| Profound/meridian/dantian/aura terms | 1.6–9.5 (5–9 in cultivation scenes) | 1.3–2.7 |
| Exclamation marks | 3–15 | 2.5–8.6 |
| Ellipses (…) | 6–14 | 0.6–4.3 |

**Rules:**
1. **Name it.** Profound Energy, Profound Strength, meridians, dantian, Profound Entrances, the bottleneck of the Nth level, Ice-attribute, Frozen Cloud Arts, Scarlet Flame bloodline, dragon might, sword aura. Never write "the door", "the knives" or "two currents in one bed" for something that has a name.
2. **Mechanics in order.** Where the energy enters (the palm, the Laogong point), where it goes (wrist, arm, meridians, dantian), what it does (frosts the meridian, burns the wine, presses the bottleneck), and the result in plain words. Canon gives numbers when it can: "faster by twenty or thirty percent" (Ch.19).
3. **Show what can be seen and heard.** Glow and its colour (her ice is pale blue, his fire crimson, his eyes a red-gold glint), mist, frost, heat-haze, candle flames bending, and sound words in italics (*Ka-cha!*, *Boom!*, *Weng…*, *Hiss!*). These are the manhua's panels put into words.
4. **Inner reaction stated.** "His heart jumped", "Yuan's eyes went wide", inner thoughts in italics (*The tenth level!*). The onlookers react aloud.
5. **Plain sentences.** One fact per sentence, around 13–16 words, no decorative image chains. One conventional simile is fine; three in a paragraph is not.
6. **Canon punctuation.** Ellipses for a trailing thought or pause, and exclamation marks where a character is truly struck.
7. **No abstract metaphor for an emotion or a bond** ("their auras stopped being strangers, the way two people who have shared a road…"). Say what they did and what each felt.

`tools/lint_prose.py` measures rules 1 and 5: SIMILE (FAIL on a draft over 2.5 per 1000, WARN on an accepted chapter) and SUPERNATURAL (WARN under 3.0 per 1000).

### 8.1 · Canon register, not modern style (USER, W-55)

The author: "don't put morden style put canon style." My W-52 lines ("first the change, then the bill"), the quips ("They undersold you", "That's the point", "Watch me", "He'll keep") and the clipped one-line beats are modern English fiction, not the translated xianxia voice of the novel.

**What canon does instead** (novel Ch.4–13, the English translation):
1. **Full sentences that carry the action through**, joined with "and", "yet", "as", "until": "Suddenly, Xia Qingyue waved her hands and a cold windy breeze extinguished the two red candles simultaneously… making Xiao Che sit in the dark shadows of the room." Not three fragments.
2. **The narrator states the feeling**: "his heart jumped violently", "his face turned grey", "in his heart there was not a trace of regret", "Xiao Che had almost vomited out his blood". No ironic understatement in its place.
3. **Ellipses for pauses and trailing thought**, in speech and narration; the silent reply "……".
4. **Exclamation where someone is struck**, inner thoughts in italics with "!" (*The fourth level!*), sound words (*Gulu…*, *Ka!*, *Hum!*).
5. **Translation idiom, not modern idiom**: "this old man", "Big Brother", "Heh…", "Hmph!", "courting death", "what a coincidence". Never "okay", "stuff", "the bill", "bad at it", "that's the point".
6. **Banter keeps the canon shape**: Yuan stays playful and bold, but the joke is said in canon diction ("I'll make sure it bites again… I mean, I'll deal with it"), not as a dry modern one-liner.

`tools/lint_prose.py` now measures it: **CADENCE** (words per sentence, WARN under 11.5; canon Ch.4–13 runs 11.5–17.9 by the same count, median ~15), **ELLIPSIS** (WARN under 3 per 1000; canon median ~7) and **MODERN** (a modern-idiom list; FAIL on a draft).

### 8.2 · Clear statement, not poetic or elliptical lines (USER, W-98, second offence)

The author quoted my Chapter 10 line `"Yuan." Her eyes had opened. "Tomorrow she looks at all fifty-four."` and wrote: "things should be like clear and clean and canon style but you do poetic… I completely don't want you to do a mistake second time." That was the third time I had been told about this (W-43, W-55, W-98). The line made the reader work out three things the page never said: *who* "she" was (Chu Yueli, last named pages earlier), *what* "fifty-four" counted (Profound Entrances), and *why* it mattered (her master would examine them before leaving). It sat in a run of the same habit: "Four left." "Twelve. Thirteen." "Still yours." "She went." "Sixteen." "All fifty-four."

**Rules:**
1. **Name the actor.** A pronoun points only to a person named in the same or the previous sentence. A third person in dialogue gets the name or title the speaker would use ("Master", "Senior Chu", "your master"), not a bare "she".
2. **Name the thing and the number.** Write "the last four sealed entrances", "all fifty-four Profound Entrances", "making Yulong pay for the poisoned porridge", never a bare "four" or "fifty-four" or "it".
3. **State the meaning.** If a line matters because of what follows ("so tonight he had to open the last eighteen"), the page says so. Nothing important is carried by implication alone.
4. **No fragment beats.** No one- or two-word narration sentences ("Four left." "He stopped." "One. Then the next."). Join them into the full sentence canon would write: "Four entrances were still sealed." "The fifty-first entrance opened, and then the fifty-second."
5. **No cryptic or aphoristic dialogue.** Characters speak in full canon sentences that answer what was asked ("Making them pay for the porridge is still yours to do", not "Still yours"). Banter keeps its playfulness but stays plain.
6. **Bare-address lines are rare.** `"Yuan." Her eyes had opened. "…"` once in a scene at most; prefer: Qingyue opened her eyes. "Yuan, before we leave tomorrow, Master will examine all fifty-four entrances."
7. **No image endings.** A section ends on what happened and what someone feels or decides, said plainly, not on an image left for the reader to decode.

**Before and after (Chapter 10, W-98):**

| Before | After |
|---|---|
| Four left. He sat with the sweat running off his jaw… and looked at the four dark places in her he could feel and not touch. | Four entrances were still sealed. Sweat was running down his jaw… He could feel those four sealed points clearly, and he could not touch them. |
| "Yuan." Her eyes had opened. "Tomorrow she looks at all fifty-four." | Qingyue opened her eyes. "Yuan, before we leave tomorrow, Master will examine all fifty-four entrances." |
| "I'm not tearing you to please your master's arithmetic, Qing Lian." | "I won't injure you just so that your master finds all fifty-four open, Qing Lian." |
| He kept the porridge for himself after all. | So he made Yulong pay for the porridge himself after all. |

`tools/lint_prose.py` **CLARITY** now counts narration fragments of one or two words (speech tags excepted) and bare-address lines per 1000 words: FAIL on a draft over 2.0 (canon Ch.4–36 runs 0–2.9, median ~0.9 by the same count), WARN on an accepted chapter, with every hit listed. The metric cannot see an unnamed "she" inside a long line, so rule 1 and rule 3 are also part of every cold read: for each line of dialogue, ask *who*, *what* and *why* and check that the page answers.

**W-101 additions ("Do seriously").** The W-100 pass fixed fragments but left figures *inside long sentences*, where CLARITY cannot see them. Canon Ch.4–36 has none of these by `Sara/drafts/figure_scan.py`:

8. **No personification.** Things do not know, answer, wait, decide or want: not "the room waited", "his blood answered", "the token answered", "the cold had nowhere left to go". Write who did it: "everyone in the room waited", "his Scarlet Flame bloodline reacted", "the Villa's reply came through the token".
9. **No feeling as matter, no vague "something".** Not "the smile went out of his face", "the warmth curdled", "something moved in her eyes", "something like respect went across his face". Write "the smile vanished from his face", "a look of respect appeared on his face".
10. **No clever image where a plain fact will do.** Not "the colour of cold porridge", "faces like dropped dumplings", "the boredom of someone looking into a ditch", "swallowing glass", "found the flagstones very interesting". Write "his face had gone pale", "dull, sullen faces", "with complete indifference", "forcing out every word", "kept his eyes on the ground".
11. **Footer quotes are quotes.** A footer that quotes the page quotes the page as it now reads; every prose edit greps its own footer.

`tools/lint_prose.py` **FIGURE** catches the commonest shapes of 8–10 (FAIL on a draft, WARN on an accepted chapter; canon 0). It is a net, not the read.

**W-104 additions (third repeat).** The author quoted Xiao Lie's line "a fairy's word on the Clan Master's ear" and wrote: "Again this instead of clear clean, readable and understandable and canon style. Correct this type of mistakes from everywhere possible." The W-101 rules caught things that act like people; they did not catch *shorthand*, where one small thing stands for a whole event, person or fact and the reader has to unpack it. The full read of Chapters 01–11 found the habit in speech as well as narration:

12. **Say the event, not a token of it.** Not "a fairy's word on the Clan Master's ear" but "the Clan Master has heard Fairy Chu speak for this house with his own ears". Not "the silence itself was the answer" but "he stayed silent for so long that everyone understood it was true". Not "it wasn't my bowl" but "it was my brother who ate it".
13. **Call people by their names.** Not "the eagles" or "the second eagle" for Xiao Ba and Xiao Jiu (canon never does): their names, "the two men in black" or "the Xiao Sect's men". Not "the Sect's hands", "the city's heads", "the balcony shrieked", "whose silver": "the Sect's men", "the heads of the city's great families", "the girls on the balcony shrieked", "who had paid".
14. **No borrowed idiom standing for a plan or a feeling.** Not "raising a hawk", "on that man's coat-tails", "a dog with three good legs", "the porridge debt is yours to collect", "the trap closed", "swallow it": write what is planned or felt ("making them pay for the porridge is still yours to do", "Yuan understood that it was a trap", "do not say it").
15. **A smile is not a thing that holds or moves.** Not "his smile did not move" or "the smile stayed exactly where it was": "he kept smiling".

`tools/lint_prose.py` **SHORTHAND** catches the shapes the W-104 read corrected, in speech and narration (FAIL on a draft, WARN on an accepted chapter; canon Ch.1–38 on disk: 0). `Sara/drafts/compress_scan.py` and `Sara/drafts/list_scan.py` are wider nets that over-match; every hit is judged by hand. Neither replaces the line-by-line read.

### 8.3 · Every term is earned on the page (USER, W-99, "extremely serious")

The author: "you never use term Heavenly God's Spiritual Veins and now i knowing this type of mistakes you do many places, this is serious one, extremely serious, i want you correct every type." In my Chapter 10 rewrite I had Yuan think "These were the Heavenly God's Spiritual Veins." No earlier chapter had used the term. In canon it is a legend that Chu Yueli speaks for the first time at Ch.37, when she examines her disciple, which is our Chapter 11. I had taken it from my own planning notes (MARRIAGE, STATUS), where it sat as a label, and put it in a character's head a chapter early. The audit found the same family of mistakes across Chapters 01–10.

**The four tests for any name, term, title or fact on the page:**
1. **Given to the reader.** At its first use the page shows what it is (Herb Refinement is shown, then named; "Sheath Swords" are three points of light the Elders see). A term that exists only in my notes never reaches the page: no "Space affinity" (the page says he knows where the people around him stand), no "paired cycle" when Chapter 04 called it "paired circulation", no "the thirty-six" or "all fifty-four" without "Profound Entrances" near it.
2. **Revealed in order.** If canon reveals a term or fact at a later chapter than the one I am writing, it waits for that chapter, unless an O/D/S row moves it earlier for a reason shown on the page (Qingyue names her master on the wedding night because she tells her husband her sect, S-07). Canon's big reveals belong to the person who reveals them in canon.
3. **Known by the point of view.** Narration in a character's scene uses only what that character knows (KNOWLEDGE S-rows). Yuan cannot narrate the Adaptation Talent by name, or the Sky Poison Pearl.
4. **One canon name.** The same thing has the same name in every chapter, and that name is canon's: Clan Master (not "Clan Head"), Frozen Cloud Immortal Palace (not "Asgard", which is only a translator's chapter title), Palace Master (not "Palace Mistress"), Nascent Profound Realm (not "Nascent Realm"), Profound Energy (not "Profound Breath"). **Casing (W-112):** the cultivation nouns are always written capitalised, in canon's capitalised form, in prose and footers alike: Profound Energy, Profound Strength, Profound Vein(s), Profound Entrance(s), Profound Heart, Profound Beast(s), Beast Core, Profound Art, Profound Skill, Profound Imprint, Black Profound Ebony, Yellow/Purple Profound Coins. Common things stay lowercase (spatial ring, profound silk, little aunt and young master when they are not a form of address). There is no "profound sense": a cultivator probes another's Profound Strength, or senses an aura.

**Fixed in W-99:** Chapter 10 (the Spiritual Veins line, "Space affinity" twice, "paired cycle", "the last four", "all fifty-four", the section title "Fifty-Four"); Chapter 09 ("the thirty-six", "look at all fifty-four", "Palace Mistress"); Chapter 07 ("Nascent Realm"); Chapter 06 ("Four Great Sects", the section title "The Thirty-Three"); Chapters 04–05 ("Frozen Cloud Asgard", "Palace Mistress", "Profound Breath"); Chapters 01–06 ("Clan Head", six chapters). The planning notes that fed the drift were brought in line, and the held term is marked in MARRIAGE and XIA_QINGYUE.

**Enforced:** `foundation/TERMS.md` (Variants · Held · Ledger of 173 terms, each with its source and first-use sentence) and `tools/term_check.py` (Layer 17: VARIANT, HELD, UNREGISTERED, FIRST, CANON ORDER, POV), red-tested by six selftest mutations. Before drafting, read TERMS Variants and Held; after drafting, every new term gets a Ledger row or leaves the prose.

## 9 · No forced peace (USER, W-44)

The author: "One thing serious mistake you trying or forceing actually things to peaceful or healthy or balance… one of biggest serious problem." He is right. My default was to smooth every conflict: ice and fire agreeing at once with no cost, Yuan's anger brought down by someone else, insults answered with only a quip, Che's darkness erased, everyone tidily content by the end of a scene.

**Rules:**
1. **Clashes clash.** Opposed forces (ice and fire, bloodline and foreign energy, two wills) fight first. They can work together only after a cost is paid on the page: pain, wounds, blood, exhaustion, damage.
2. **Anger lands when it is earned.** Yuan is "kind, cruel, selfish… when the moment earns it" (OC.md). Nobody calms him down for the sake of a scene. If he holds back, he chooses to, for his own reason, and the reader sees what it costs him.
3. **Insults have consequences.** A joke can be his first answer, never automatically his only one. Grudges are made and they stay: the Second Elder's branch, Xiao Yang, the burned cousin.
4. **Dark characters stay dark.** Che's hatred and vow, Yulong's possessiveness, Xiao Yang's malice: these are not softened, explained away or forgiven by default.
5. **Nothing heals off the page.** Wounds, scars and debts carry over in the State until a scene removes them.
6. **No tidy endings.** A scene can end with something unresolved, someone hurt, or someone angry. A chapter ends with at least one live cost.
7. **Balance is a result, not a default.** Harmony, peace, health and balance are allowed only when the causes earn them, and they are never free.
8. **Power answers, not proof (W-64, second offence).** In this world strength and backing decide truth (canon Ch.29). A much weaker character never wins an exchange with "you have no proof"; a stronger character's aura acts on the body (pale, sweat, no breath, knees), and Yuan's pressure is a tool he uses. Holding back needs a real constraint shown on the page, never "there's no evidence yet". Read `canon/study/POWER_SYSTEM.md` §6 before any confrontation. `tools/lint_prose.py` PROOF FAILs court logic in a draft.

**Footer:** every draft carries `COST TEST:` after the SPECTATOR TEST: what this chapter's conflicts cost, and what stays open. `tools/lint_prose.py` FAILs a draft without it (WARN on an accepted chapter) and WARNs when peace/calm/balance words go over 3.0 per 1000.

**Not changed by this rule:** the archive's separation of the four marriage matters (file 39) and MARRIAGE's "Harmonise breath" step. Those describe a method; this rule is about what that method costs on the page.

## 10 · His personality survives every pass (USER, W-45)

The author: "Yuan personality completely almost eraced, go check his personality and philosophis." Two fixes in a row did it. The canon-style pass (W-43) cut his inner voice along with the similes. The no-forced-peace pass (W-44) gave him a generic avenger's threats. Through both, Qingyue ran every scene while he listened and obeyed.

**Rules:**
1. **Read `foundation/OC.md` (Philosophy, Voice law, the personality table) before every draft and every revision.** A rule from another pass never overrides who he is.
2. **He drives his scenes.** In a scene with him in it, he makes at least one choice that changes what happens, and the choice is his, not an order he follows.
3. **His inner voice is on the page,** in italics, in his own words: cheeky, wanting, calculating. Not only observations of other people.
4. **At least one philosophy line works in every chapter** through action or speech (stronger than yesterday; "impossible" is an opinion; desire, not labels; he never drops a desire).
5. **Anger and cruelty use his voice:** a grin, a joke with an edge, a clever trap. A plain threat is a last resort.
6. **Other characters do not explain him to himself.** Cut any speech where someone lists what he did and felt.

**Footer:** every draft carries `PERSONALITY TEST:` after the COST TEST, naming where his traits and his philosophy show. `tools/lint_prose.py` FAILs a draft without it (WARN on an accepted chapter).

## 11 · Original scenes in canon's method (USER, W-131)

The author, W-131: "saying use thunder, use the sixs, it's completely not canon style of writing… this is problem in only things you created original… they are not perfectly degine canon style, clean, clear systematic and organized and systematic and synergic… Even in fight, dialogue, relationship, event's and others All things." Research: `Sara/provenance/RESEARCH_W131.md` (canon Ch.162, Ch.62).

Every scene canon does not supply is built the way canon builds its own invented scenes:

1. **Cause and stakes first.** Why this happens now, what each side wants, what is risked. A challenge states its terms aloud (form, number of exchanges, rule, judge, any bet and its stakes).
2. **People as system entries.** A new person on the page gets name, age, realm, position and want, said by the narrator or by someone who would know. No "two young men", no "an elder" past the first line.
3. **Institutions with rules and history.** The Villa's sparring rules, the pellet store, the issue, the Terrace, the caravans: what the rule is, who keeps it, what happened before. Setup now pays off later (synergy); payoff now names its setup.
4. **Fights measured and reasoned.** The realm gap and what it means; each side's plan; the technique by its full name and what it does (mechanism, numbers); the strength used; the result in steps, metres, wounds; the reasoning that changes mid-fight; what the watchers understand and say.
5. **Dialogue in each person's canon voice.** Full sentences a person of that world would say, with the forms of address of that world (Senior Brother, Elder, this young master). Never notes-shorthand in a mouth ("use the six", "the thunder"); never modern melodrama. Canon voices: Ling Jie naive, proud, loud, quick to bet and keep his word; Ling Yuefeng gentle, scholarly, exact; the provokers shameless; Yun Che cheeky behind a mask; Yuan says it to your face.
6. **Relationships move by events with causes**, shown in what people do and say, and recorded in RELATIONSHIPS.
7. **Read against canon.** After drafting, each original scene is read beside canon Ch.162 (a spar) or Ch.62 (a sect walk) and fails if a reader could tell which one Sara made up.
8. **Which of his powers does this scene call for?** (the author, W-136; Sara's audit, W-137) Every Yuan scene with danger, a test or a teacher asks it before a word is written. That covers the dragon manifestations and dragon presence, Space, Sword Intent, Absolute Sword Comprehension, Body as the Blade, the Adaptation Talent's tier, the thunder, Hengliu and the gifts he holds. What the scene calls for is on the page by name and effect. A power held back is held back for a reason the page gives (a match rule, the Master's seal, a witness he must not show it to). A power that was upgraded (`TRIBULATIONS.md`) is shown upgraded the first time a scene calls for it.
9. **Every promise is paid or kept alive on purpose.** A gift, a rule, an offered place, a grudge or a letter that the page sets up is either used, refused on the page, or listed ALIVE in the footer's Wires with the chapter it is meant for. After a gift, the page shows its effect. After an event, it shows the world's reaction: the Villa, Floating Cloud City, the Xia house, Frozen Cloud, each as its own actor with its own reasons and timescale (`STORY_AUDIT.md` §3).


## 12 · Every original scene as alive as canon's (USER, W-150)

The author, W-150: "your original you create is too bad seriously… your dialogue, event scene and relationship and others All things you degine is super bad completely… Kill everyone's personality and others All things." The evidence and the measure: `Sara/study/STYLE_GAP_W150.md`. §11 already asked for this (W-131); it had no gate, and my fixes for other faults had been made by subtraction, so the life went out with the faults.

**Rules for every scene canon does not supply:**
1. **Each canon person in canon's own voice, from canon's own pages, read before the draft:** Ling Jie loud, naive, proud, stammering when shocked, quoting his mother, betting at once, adorable (Ch.161–162, 230); Ling Yuefeng warm, elegant, smiling, chuckling, explaining at length, proud of a good disciple and saying so (Ch.202, 230, 241); Xuanyuan Yufeng graceful, smiling meaningfully, quick to anger, doting on her sons, sharp about Frozen Cloud (Ch.202). A voice note in `characters/` is checked against those pages, never against my own earlier draft.
2. **Yuan drives and enjoys his scenes** (§10, `foundation/OC.md`): he teases, grins, boasts, wants things aloud ("Master, I want it"), and Qing Lian is in his thoughts.
3. **Feelings are stated, with their cause and the room's reaction.** Others watch: disciples stop on the paths, whisper and argue; elders cough, stare and look away.
4. **Events have stakes and faces,** not only counts: a boast answered, a jealousy, a laugh at someone's expense and the reply, a thing wanted and shown.
5. **No ledger in the narration.** Time by "five days later", "the next morning", "half a month ago"; day numbers live in the footer and the records.
6. **Canon's punctuation of life:** exclamations, trailing ellipses, laughter, stammers. Plain words, no similes; canon's own idioms are allowed.
7. **The side-by-side reading (§11.7) is done, and written in the footer's PERSONALITY TEST:** which canon scene the original was read beside.

**Gate:** LIFE in `tools/lint_prose.py` measures each original scene (footer focal = the OC) on its own: '!' and '…' under the floors, or a "day N" in the narration, FAIL a draft from `style.life_fail_from_chapter` (23) and WARN earlier chapters until they are rewritten (PROBLEMS P-023). The numbers are a tripwire, not the test; the test is rule 7.

## 13 · Description: the reader sees what canon's reader sees (USER, W-151)

The author (W-151): "Very bad, no style, no good description… You don't even useing Manuha donghua and others All things possible". W-150 gave the people their voices back and left the page bare: rooms with no walls, people with no faces, sword arts with no light. Canon is not bare. Ch.200–202 give the range's size, the main peak and the six summits, the sword energy over the mountains, a Villa Master's jade complexion and white-jade hands, a Villa Mistress's age, brows and flowered dress, and the gate disciple's heartbeat when the Frozen Cloud women pass.

1. **First sight.** The first time a place or a person is on the page in a chapter, say what it looks like: size, material, colour, light, the clothes and hair, how the person stands and walks. Then let it act.
2. **Look first, then write.** Before drafting a span, view the manhua pages for it, and the donghua when it can be fetched, *for the look of things* as well as for the beats: buildings, rooms, clothes, faces, how each art's light and aura are drawn. Where no adaptation covers an original scene, use the nearest pages that show the same place or people (the Villa's gate and courts, its disciples' dress, its formation's light) and the novel's own descriptions.
3. **The novel governs.** Where the manhua and the novel disagree (a name, a colour the novel states), the novel wins and the difference is written in the VIEWED note.
4. **Auras and arts are seen and felt.** Profound energy shows as light of a colour, pressure on the skin, heat or cold, candle flames bending, grass flattened, people leaning back. A great art gets its spectacle and its crowd: who stops, who stands up, who drops a basket.
5. **Literal words.** Plain description, no invented similes; canon's own stock idioms (a complexion like jade, eyes as round as copper bells) are allowed.
6. **The footer says so.** A `VISUAL TEST: PASS — …` line names the pages seen and the scenes where their details are used, and says honestly when an adaptation could not be fetched.

**Gate:** VISUAL in `tools/lint_prose.py` FAILs a draft from `style.visual_fail_from_chapter` (23) whose footer has no VISUAL TEST line or names no manhua or donghua source; selftest carries the mutation. The gate only proves the line is there; the description itself is judged by reading (L90).
