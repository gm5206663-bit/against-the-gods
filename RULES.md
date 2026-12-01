# RULES — the gate, the pass, and what failure taught

**Owns: what "done" means.**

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
| 13 | **Cold read** | the chapter was not re-read once, whole, after the tools went green (LESSONS H8, J2) — a gate and a cold read are different instruments |
| 14 | **Presence** | the OC watches canon happen instead of acting in it (spectator test), or a named skill/companion/appearance line went silent past its window with no debt in `PROBLEMS.md` (LESSONS E8–E12) |
| 15 | **Butterflies** | the OC is on the page and nothing in the world moved because of him (LESSONS D1, D2) |
| 16 | **Authority** | an authored row has no USER / WORKING / INFERENCE / OPEN label; a WORKING design is graded verified or stated as the author's; a WORKING row is used on the page without being declared on the card's `STAGING:` line (LESSONS K1–K3) |
| 17 | **Knowledge** | a secret in `foundation/KNOWLEDGE.md` is spoken or acted on beside someone listed as not knowing it, with no discovery recorded in the footer `### Discoveries` (LESSONS K5, gate 4) |
| 18 | **Technique** | an ability appears with no `foundation/TECHNIQUES.md` row; a row lacks type, origin, grade (or "no canon grade stated"), mastery, execution, cost or growth; a feat is graded with an exact realm-equivalent rank (LESSONS K6, K7, E-series) |
| 19 | **Point of view** | a unit (scene or `* * *` break) has no focal line in `### Panels`; a panel's focal character is not on the page; a non-OC panel cites neither a canon chapter nor an AU row; a panel knows what its holder couldn't (cold read; `WRITING.md` §6) |
| 20 | **Coherence** | a living doc points at a file that doesn't exist, still treats a resolved OPEN question as open, or a folder index misses a file (`tools/coherence_check.py`; LESSONS B15) |
| 21 | **Public safety** | the public tree holds a credential, an e-mail address, or a private file; `.gitignore` stops excluding `Sara/` (`tools/publish_check.py`; LESSONS H16) |

**Hard fails, no repair in the same pass:** a chapter with no card · a fact from memory · an averaged detail · an OC name too early · a time-lapse over a pivotal beat · writing an OC as less capable than the cast around them, treating the canon lead as incapable of growth, or forcing an unchanged canon outcome despite the divergence.

---

## 2 · The pass

```
1. identify source boundaries   exclude unrelated later/novel passages; the index cutoff is only heuristic
2. read that span in full       novel text + any available primary map/chart; note visual/provenance gaps
3. inventory in source order    identify retained, altered, already shown and deferred beats
0. brief                         python3 tools/brief.py   (blockers, derived state, owed beats, pressure, board)
4. write                         chapters/ — one pass, the beat written once (LESSONS F1)
5. check                         python3 tools/run_all.py  (--selftest after any tool edit)
5b. cold read                    the whole chapter, once, as a reader (gate 13)
6. update everything that moved  §5 sync ritual
7. reseal                        tools/seal.py  ->  MANIFEST.sha256
8. ledger                        dated entry in foundation/SARA.md
```

**The unit of work is the pass, not the file.** Truth runs canon → STORY/RULES/WRITING → prose, never backwards: **a chapter may not teach canon.** If prose needs a fact no row holds, go back to the fetch.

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
| L-01 | **A summary is not a witness.** Go to the record of the work itself. | `check_facts` checks registered witnesses; source review is still necessary |
| L-02 | **Independence is by publisher.** Two copies are one witness. | CANON §2 groups |
| L-03 | **Evidence has a scope and a provenance limit.** | card and source rows declare provisional novel text versus unverified adaptation |
| L-04 | **A plan is not an arrival.** | CANON §7, O-03/O-04/O-09 |
| L-05 | **Not in the record → not in the prose**, unless declared authored. | `check_cards` verifies a staging field exists, not that its content is true |
| L-06 | **Never average.** Record the contest, rule it, keep the ruling. | CANON §5 |
| L-07 | **A change is not made until every dependent file is changed in the same pass.** | the matrix above |
| L-08 | **A citation to a row that does not exist is a broken promise.** | `check_citations` |
| L-09 | **One owner per fact, said on the file's first line.** | `check_owners` |
| L-10 | **Counts are printed, never written.** | `check.py` prints them; prose must not state them |

**Rule about rules:** automate structural failures when possible; factual accuracy, scene clarity and source provenance still require a human/source review. A green script is not a canon proof.

---

## 4 · OC continuity — manual check before and after writing

The author has emphasized that OC integration, not merely the OC's powers, must be handled carefully. For any scene in which an OC's ability, training, growth, recovery or elapsed time matters, compare the actual manuscripts with `STATUS §9`, `foundation/OC.md`, `foundation/ADAPTATION_MODULE.md` and the latest author directions. A summary or a green script is not a substitute for this comparison.

1. **Start from what the OC has already become.** Identify earlier established abilities and their real conditions; do not reset the OC to an old state.
2. **Count the time and causes.** What training, combat, ordinary life, rest, recovery and environmental exposure have actually occurred.
3. **Carry and show consequences.** Strength, speed, profound energy, recovery, senses, technique, and relationships as the author and circumstances support.
4. **Check everyone fairly.** Canon leads retain their agency and growth; the OC is never written as less capable than the cast around them without an authored, ruled reason.
5. **Record what the story actually supports.** Distinguish demonstrated performance, a current-but-unmeasured capacity, and possibilities not yet acquired. Do not retroactively invent an event, multiplier or transformation.

**Output, technique and development are distinct.** A character may release more profound energy already possessed, or concentrate a technique, without permanently acquiring new capacity. Apply character, story and context rather than automatically awarding a permanent gain for every ordinary action.


---

## 5 · The sync ritual — part of the chapter, not an afterwards (LESSONS G2, G3, G12)

When a chapter is drafted, in the same pass:

1. Footer `### State` — every line in `tools/config.json` `state_lines`; `HELD` rather than dropped.
2. `STATUS.md` — chapter ledger row; `## Current state` mirrors `python3 tools/state.py --current` exactly.
3. `STORY.md`, `foundation/WORLD_STATE.md`, `TIMELINE.md`, `RELATIONSHIPS.md`, `ADAPTATION_LOG.md` — refresh the **core** rows (not only append), then move the `<!-- SYNC: Chapter NN -->` marker.
4. `canon/SCENE_COVERAGE_NNN.md` — every source beat: retained / altered (with O###/D##) / deferred / shown-earlier, status `read`.
5. `HISTORY.md` — dated entry naming the chapter. `PROBLEMS.md` — new problems and debts in, fixed ones closed with receipts.
6. Reseal; Sara ledger entry.

`tools/sync_audit.py` fails a doc whose marker lags the newest drafted chapter.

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
## Footer
### State
- <Line>: <value>
### Butterflies shown
- B1 <cause (D##)> -> <effect>
### Wires
SPENT: … · ALIVE: … · RESTED: …
SPECTATOR TEST: PASS | FAIL
```

`STATUS: accepted` is set only on the author's word and recorded with `tools/accept.py`; after that, any change to the body needs a `REVISION_*.md` record (LESSONS G8).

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
| 15 | `coherence_check.py` | gate 20 · B15, G1, G3 |
| 16 | `publish_check.py` | gate 21 · H16, the no-credentials rule |
| — | `selftest.py` | H2: every checker proven able to fail |

**Never weaken a checker to pass it. After any tool edit: `python3 tools/run_all.py --selftest`.** Gates 3, 7–12 and 13 remain human/source review; gate 4 is half mechanical (layer 12 catches spoken leaks, not every inference a character draws).
