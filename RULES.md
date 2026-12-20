# RULES — the gate, the pass, and what failure taught

**Owns: the meaning of "done".**

---

## 1 · The gate — a chapter is done when all of these are true

| # | Gate | Fails when |
|---|---|---|
| 1 | **Card** | no `CANON BASE:` line; or the chapter stops short of the source span it claims |
| 2 | **Canon** | a detail has no `C-` or `O-` row; or contradicts its row |
| 3 | **Order** | the sourced baseline is misrepresented, or a divergence lacks a causal explanation |
| 4 | **Information** | someone knows something with no path to knowing it |
| 5 | **Name** | an OC name appears before the author has placed it in `foundation/OC.md` |
| 6 | **Staging** | authored material is used but not declared |
| 7 | **OC role** | a scene centred on an OC adds no meaningful role; scenes without them may show consequences |
| 8 | **Price** | unlimited power without context; a fight without a relevant aftermath |
| 9 | **Scale** | an unsourced/undeclared realm reading, or a collateral treated as a fixed conversion |
| 10 | **Style** | outside the band in `WRITING §2` — under-styled fails too |
| 11 | **Direction** | the action or scene structure is not followable |
| 12 | **Voice** | a character outside their voice law or into their never-list |
| 13 | **Cold read** | the chapter was not re-read once, whole, after the tools passed (LESSONS H8, J2); the tools and the read catch different faults |
| 14 | **Presence** | the OC watches canon happen instead of acting in it (spectator test), or a named skill/companion/appearance line went silent past its window with no debt in `PROBLEMS.md` (LESSONS E8–E12) |
| 15 | **Butterflies** | the OC is on the page and nothing in the world moved because of him (LESSONS D1, D2) |
| 16 | **Authority** | an authored row has no USER / WORKING / INFERENCE / OPEN label; a WORKING design is graded verified or stated as the author's; a WORKING row is used on the page without being declared on the card's `STAGING:` line (LESSONS K1–K3) |
| 17 | **Knowledge** | a secret in `foundation/KNOWLEDGE.md` is spoken or acted on beside someone listed as not knowing it, with no discovery recorded in the footer `### Discoveries` (LESSONS K5, gate 4) |
| 18 | **Technique** | an ability appears with no `foundation/TECHNIQUES.md` row; a row lacks type, origin, grade (or "no canon grade stated"), mastery, execution, cost or growth; a feat is graded with an exact realm-equivalent rank (LESSONS K6, K7, E-series) |
| 19 | **Point of view** | a unit (scene or `* * *` break) has no focal line in `### Panels`; a panel's focal character is not on the page; a non-OC panel cites neither a canon chapter nor an AU row; a panel knows what its holder couldn't (cold read; `WRITING.md` §6) |
| 20 | **Coherence** | a living doc points at a file that doesn't exist, still treats a resolved OPEN question as open, or a folder index misses a file, or a title, heading or Owns line is framed as a question (`tools/coherence_check.py`; LESSONS B15, L102) |
| 22 | **Ensemble** | someone who would naturally be there that day (household, family outside the clan, backers, servants, the maid) is missing without a cause; a custom of the day is skipped; a canon line is kept without being re-asked; a removed beat leaves a person with no day (LESSONS L51, L52, L54; SCENE_COVERAGE "The ensemble's places") |
| 23 | **Backing** | a power acts against someone without weighing who stands behind them, by canon's order (`foundation/POWER_MAP.md` §3b; LESSONS L53, W-84) |
| 21 | **Public safety** | the public tree holds a credential, an e-mail address, or a private file; `.gitignore` stops excluding a private path (`tools/config.json` `private_paths`) (`tools/publish_check.py`; LESSONS H16) |
| 24 | **Terms** | a name, term, title or reveal reaches the page before the story or canon has earned it, by a variant name, or from a point of view that cannot know it: Heavenly God's Spiritual Veins in Chapter 10 a chapter before Chu Yueli says it; "Clan Head" for canon's Clan Master; "Space affinity" where the page says his sense of where people stand (`foundation/TERMS.md`; `tools/term_check.py`; WRITING §8.3; LESSONS L59, W-99) |
| 25 | **Figures** | a personified thing ("the room waited", "his blood answered"), a feeling as matter or a vague "something" ("the smile went out", "something moved in her eyes"), or a clever image where canon states the plain fact, anywhere in narration, including inside long sentences; a footer quote that no longer matches the page (`tools/lint_prose.py` FIGURE; WRITING §8.2 rules 8–11; LESSONS L61, W-101) |

**Hard fails, no repair in the same pass:** a chapter with no card · a fact from memory · an averaged detail · an OC name too early · a time-lapse over a pivotal beat · writing an OC as less capable than the cast around them, treating the canon lead as incapable of growth, or forcing an unchanged canon outcome despite the divergence.

---

## 2 · The pass

```
0. brief + read first            python3 tools/brief.py — its §0 lists what to re-read before any writing:
                                 the newest author words, OC.md, WRITING §8–10, POWER_SYSTEM §6, ROMANCE §2,
                                 POWER_MAP, the newest lessons (config read_first; W-65)
0b. ensemble                     python3 tools/ensemble_brief.py — answer "Who would naturally be there"
                                 (household, outside family, backers, the day's customs; L54) and fill
                                 SCENE_COVERAGE "The ensemble's places" (L52); POWER_MAP §3b before any power acts (L53)
1. identify source boundaries   exclude unrelated later/novel passages; the index cutoff is only heuristic
2. read that span in full       novel text + the manhua pages + the donghua, all three together, every chapter
                                 and every correction (W-79, W-85); test the tools before calling one unreachable (L46)
3. inventory in source order    identify retained, altered, already shown and deferred beats
4. write                         chapters/ — one pass, the beat written once (LESSONS F1)
5. check                         python3 tools/run_all.py  (--selftest after any tool edit)
5b. cold read                    the whole chapter, once, as a reader (gate 13)
6. update everything that moved  §5 sync ritual
7. reseal                        tools/seal.py  ->  MANIFEST.sha256
8. ledger                        dated entry in foundation/SARA.md
```

**Work in passes: one pass updates every file a change touches.** Facts flow from canon → STORY/RULES/WRITING → prose. A chapter never becomes the source of a canon fact. If prose needs a fact no row holds, go back to the source and add the row.

**Post-draft synchronization, including review drafts:** update the actual selected-branch foundation, timeline, relationships, status panel, world/knowledge/inventory, relevant source coverage and facts, open threads, history and workshop pointers in the same pass. Label unaccepted work clearly; do not replace old manuscripts or claim approval. No process auto-syncs. If a check fails, preserve the failure and its scope rather than manufacturing a green result.

**What must move together:**

| If this changes | These move with it |
|---|---|
| a fact row | CANON §4/§6 · the chapter that spends it · STORY §4 if it is where they are |
| a grade | the row · the chapter's card |
| a correction | CANON §7 · every file that stated it — **struck in place, with the date** |
| a ruling | OPEN.md (dated) · STORY or RULES if it is a law |
| a chapter accepted | HISTORY · STORY §4 · RULES green · reseal |

---

## 3 · The ten things failure taught (the founding ten — the full book is `LESSONS.md`)

| # | Rule | Held by |
|---|---|---|
| L-01 | **Check facts in the source, never in a summary.** | `check_facts` checks registered witnesses; source review is still necessary |
| L-02 | **Two copies of one text are one source.** Sources count as independent only if published separately. | CANON §2 groups |
| L-03 | **Record what each source covers and where it came from.** | card and source rows declare provisional novel text versus unverified adaptation |
| L-04 | **A planned event is not yet written.** Mark it written only when a chapter shows it. | CANON §7, O-03/O-04/O-09 |
| L-05 | **A fact goes into prose only from a fact row**, or declared as authored. | `check_cards` verifies a staging field exists, not that its content is true |
| L-06 | **Never blend two conflicting sources.** Record the conflict, choose one, keep the choice. | CANON §5 |
| L-07 | **Change every dependent file in the same pass.** | the matrix above |
| L-08 | **Every cited row must exist.** | `check_citations` |
| L-09 | **One owner per fact, said on the file's first line.** | `check_owners` |
| L-10 | **The tools print counts; prose never states them.** | `check.py` prints them; prose must not state them |

**Rule about rules:** automate structural failures when possible; factual accuracy, scene clarity and source provenance still require a human/source review. Passing tools do not prove canon accuracy.

---

## 4 · OC continuity — manual check before and after writing

The author has stressed that how the OC fits into the story needs as much care as his powers. For any scene in which an OC's ability, training, growth, recovery or elapsed time matters, compare the actual manuscripts with `STATUS.md` (Current state), `foundation/CHARACTER_STATS.md` §5, `foundation/OC.md`, `foundation/ADAPTATION_MODULE.md` and the latest author directions. Summaries and passing tools cannot replace this comparison.

1. **Start from what the OC has already become.** Identify earlier established abilities and their real conditions; do not reset the OC to an old state.
2. **Count the time and causes.** What training, combat, ordinary life, rest, recovery and environmental exposure have actually occurred.
3. **Carry and show consequences.** Strength, speed, profound energy, recovery, senses, technique, and relationships as the author and circumstances support.
4. **Check everyone fairly.** Canon leads retain their agency and growth; the OC is never written as less capable than the cast around them without an authored, ruled reason.
5. **Record what the story actually supports.** Distinguish demonstrated performance, a current-but-unmeasured capacity, and possibilities not yet acquired. Do not retroactively invent an event, multiplier or transformation.

**Output, technique and development are distinct.** A character may release more profound energy already possessed, or concentrate a technique, without permanently acquiring new capacity. Apply character, story and context rather than automatically awarding a permanent gain for every ordinary action.


---

## 5 · Updating the files — part of every chapter pass (LESSONS G2, G3, G12)

When a chapter is drafted, in the same pass:

1. Footer `### State` — every line in `tools/config.json` `state_lines`; `HELD` rather than dropped.
2. `STATUS.md` — chapter ledger row; `## Current state` mirrors `python3 tools/state.py --current` exactly.
3. `STORY.md`, `foundation/WORLD_STATE.md`, `TIMELINE.md`, `RELATIONSHIPS.md`, `ADAPTATION_LOG.md` — refresh the **core** rows (not only append), then move the `<!-- SYNC: Chapter NN -->` marker.
4. `canon/SCENE_COVERAGE_NNN.md` — every source beat: retained / altered (with O###/D##) / deferred / shown-earlier, status `read`.
5. **The people (W-145, W-146; P-019).** Every person on the page has a record: an own file in `characters/` once they carry scenes (the README's 8 sections), a `MINOR_CAST.md` row while they pass through. Each person's file changes in the same pass as the chapter that changes them: §3 wants and fears, §5 knows, §6 bonds and §7 a line for the chapter, by its number. `foundation/OC.md` (Yuan's checkpoint table), `foundation/CAST.md` (the roster), `foundation/MARRIAGE.md` (§6a), `foundation/SWORD_PATH.md` (§3), `foundation/CHARACTER_STATS.md` and `foundation/NATURAL_TALENTS.md` (§3.3) change in the same pass when the chapter moves what they hold. `characters/README.md` lists every file.
6. `HISTORY.md` — dated entry naming the chapter. `PROBLEMS.md` — new problems and debts in, fixed ones closed with receipts.
7. **Every other record (W-147).** Each file in config `records.files` (the root files, `foundation/`, `characters/`, `canon/RESEARCH.md`, Sara's public files) is brought to the new chapter in the same pass, or says plainly at its head that it is historical, frozen or standing rules, and where the current state lives. A fact written into any record is first found in our chapter prose or the canon text, never written from memory.
8. Reseal; Sara ledger entry (both ledgers: `foundation/SARA.md` and the private `Sara/SARA.md`).

**Two checks by hand that the tools cannot make (W-148, first applied to Chapter 22, applied again to Chapter 23 in W-149; LESSONS L87, L88):** (a) before a footer, a record or a coverage note names a ledger ID (S-, B-, O-, D-), open the owning ledger and read that row; an ID is a fact, not a label. (b) When a fix is recorded in `FACT_AUDIT.md` or a REVISION record, grep the wrong form across every chapter, heading and record before calling it paid; a fixed form with a gate goes into `TERMS.md` Variants so the gate holds it. (c) (W-149, L88) A correction is checked as hard as a claim: count realms out on the ladder, read a quote in the English and the Chinese, and grep every quoted string in a record against the chapter before the commit.

`tools/sync_audit.py` fails a doc whose marker lags the newest drafted chapter, and (RECORDS, config `records`) a record that names no newest chapter and carries no historical marker. Its CAST check (config `cast`) fails a person on the page with no record; a person past the threshold (20 mentions across two chapters with two or more each) with no own file; a person's file whose title line does not name them; and a person's file that does not name, as "Chapter NN" or inside "Chapters NN–MM", the newest chapter in which they have two or more mentions.

## 6 · Chapter file format (read by every tool through `tools/_common.py`)

```
# Chapter NN — Title
```card
STATUS: skeleton | draft | unaccepted | accepted
CANON BASE: <novel chapter numbers + titles>
EVIDENCE: I | II | III
WITNESS: W-01, ...
STAGING: <authored material with O### rows, or none>
OC PRESENT: yes | no — <the cause, shown as a scene>
```
<prose; scenes separated by a line '---' or a '## ' heading>
<a chapter over 5,000 words is in two parts (W-134): a line '# Part One' before its first titled scene and '# Part Two' before the titled scene nearest the middle; the markers are not prose. The parts are two files (W-140): Chapter_NN_Part_1.md (title '(Part One)', card, notes, Part One) and Chapter_NN_Part_2.md (title '(Part Two)', Part Two, then the Footer for the whole chapter)>
## Footer
### State
- <Line>: <value>
### Butterflies shown
- B1 <cause (D##)> -> <effect>
### Wires
SPENT: … · ALIVE: … · RESTED: …
### Discoveries
- S-NN <who> -> <how>   (or: none)
### Growth   (required from Chapter 21, and in every rebuilt Villa chapter; presence_audit GROWTH, thresholds.growth_from)
- Realm: <Yuan's realm and what moved it>
- Powers used: <each power by name, and what it did; or held back: <power> — <the reason on the page>>
- Received: <what he was given or earned, from whom, by what rule; or none>
- Reputation: <whose view of him changed, and why>
- Others: <Qingyue, Ling Jie, Ling Yun, Che and anyone else whose growth or position moved>
### Panels
- S1 · focal: <name> · source: Ch.N … / AU O###
SPECTATOR TEST: PASS — …
PERSONALITY TEST: PASS — …
COST TEST: PASS — …
```

`STATUS: accepted` is set only on the author's word and recorded with `tools/accept.py`; after that, any change to the body needs a `REVISION_*.md` record that names the chapter and carries the first 12 characters of the new body hash, which `tools/check.py` prints (LESSONS G8, L55; enforced since W-93).

## 7 · The layers (sixteen)

| Layer | Tool | Holds gates / lessons |
|---|---|---|
| 1 | `check.py` | gates 1, 2, 5, 6 · L-08, L-09, L-10 · G7, G8, G10 |
| 2 | `state.py` | E3, E13, G5 |
| 3 | `sync_audit.py` | G1, G2, G3, G12 |
| 4 | `lint_prose.py` | B9, C14, E5, E9, E16, F1, F2, F5–F9, F11 |
| 5 | `voice_check.py` | E8 (reported), F3, WRITING §3 |
| 6 | `presence_audit.py` | gate 14 · E8–E14, F19, D11 |
| 7 | `divergence_engine.py` | gate 15 · D1–D3, D5, D8, B1 |
| 8 | `world_tick.py` | D6, D7 |
| 9 | `coverage_check.py` | C1, C10, G13, D3 |
| 10 | `check_sara.py` | A1, A3, the never-shrink law |
| 11 | `label_gate.py` | gate 16 · K1–K3, C-series provenance |
| 12 | `knowledge_check.py` | gate 17 · gate 4 (mechanical half) · K5 |
| 13 | `technique_ledger.py` | gate 18 · K6, K7, L9 |
| 14 | `pov_check.py` | gate 19 · L7, L11, L12 |
| 15 | `coherence_check.py` | gate 20 · B15, G1, G3, L102 |
| 16 | `publish_check.py` | gate 21 · H16, the no-credentials rule |
| — | `selftest.py` | H2: every checker proven able to fail |

**Never weaken a checker to pass it. After any tool edit: `python3 tools/run_all.py --selftest`.** Gates 3, 7–12, 13, 22 and 23 remain human/source review (22 is helped by `tools/ensemble_brief.py`); gate 4 is half mechanical (layer 12 catches spoken leaks, not every inference a character draws).
