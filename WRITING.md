# WRITING — the style band

**Owns: the prose voice, the style band every chapter must sit inside, point of view, and scene craft.**

---

## 1 · Voice principles

- **Show; do not explain in blocks.** Cultivation, realms and bloodlines appear through action and consequence.
- **Consequences over spectacle.** A breakthrough, a fight, a loss each leaves a mark on body, relationship and world.
- **Show power through its effect.** Profound energy is felt as pressure by the people around it. The effect shows the scale (L-10: counts are printed by tools, never written in prose).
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

**Length (USER, W-34).** A chapter is **4,000–5,000 words** of prose, the length of the accepted Chapters 01 (3,756) and 02 (4,424). The length is filled with scenes, never with summary: more beats walked, more reaction in the room, more of the people in it. `tools/lint_prose.py` warns outside 3,500–5,500 (`config.json` `style.chapter_words`).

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

**Using the adaptations (OPEN-02).** The novel decides what happens; the manhua and donghua show how it looks. Take faces, clothes, rooms, light and blocking from them wherever they agree with the novel, and note each in the coverage file.

**Failures I watch for (learned from the author's reassessment of another project, W-35; my words).**
- A scene is not a receipt for an old correction. If a beat exists only to show a complaint was fixed, it is dead.
- People in a room read the same moment differently, and the next action comes from that difference.
- Emotion outlives the sensible decision. Relief, fear and wanting stay in the body after the problem is settled.
- Voices differ in how people think, not in how polished their replies are. Not every exchange ends on a neat line.
- Yuan's attention has a direction in every scene: what he wants to know, what he does before he is told, what delights or angers him.
- A repeated image must change meaning or raise the stakes; otherwise cut it.
- Grading prose ("a thoughtful answer") is not showing it. Give the answer.

**Revision.** Preserve accepted bodies; label unaccepted work; present revisions for acceptance (`REVISION_*.md`). Run `python3 tools/run_all.py` before declaring a pass done, then `tools/seal.py`.
