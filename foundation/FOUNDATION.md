# FOUNDATION — module index

**Owns: the index of foundation/: each module's holdings, the feeds between them, and their reading order.**

This folder holds the living state of the project. `STORY.md` states the laws; these files hold the people, the plan, the numbers, the positions, the secrets and the divergence ledger. Every file here is named below (`tools/coherence_check.py` fails if one is missing).

---

## The modules

| File | Owns | Feeds |
|---|---|---|
| `ARC_01.md` | the arc plan: canon span → our chapters, bends, panels | each chapter card |
| `ARC_02.md` | the arc plan for arc 2 (the road and the Villa): canon span → our chapters, bends, panels; both threads alternate (W-105) | each chapter card from Chapter 12 |
| `CAST.md` | the canon people of arc 1: who, wants, voice, their panels | `WRITING.md` §6; voice checks |
| `OC.md` | Jiang Yuan: profile, appearance, voice law, state, authority labels | presence, voice, label checks |
| `TECHNIQUES.md` | every ability, classified | `tools/technique_ledger.py` |
| `TALENT.md` | Yuan's Adaptation Talent: how it acts on his natural talents, how it grows with him, tiers, ledger | OC, TECHNIQUES, KNOWLEDGE S-01; each chapter's talent log row |
| `NATURAL_TALENTS.md` | Yuan's natural talents: each one's source, state and growth; talents the Adaptation Talent creates | OC, TALENT; each chapter's talent footer |
| `KNOWLEDGE.md` | who knows what: every secret, its holders, its discovery path | `tools/knowledge_check.py` |
| `TERMS.md` | every named term on the page: variants never to use, terms held back until a chapter, and the ledger of each term's source and introduction (W-99) | `tools/term_check.py` |
| `RELATIONSHIPS.md` | the web between people, canon and ours | gate 4 |
| `TIMELINE.md` | the lived chronology, the branch boundary, forward arcs | `ARC_01.md`, `WORLD_STATE.md` |
| `WORLD_STATE.md` | who and what is where now; the world registry | `tools/world_tick.py` |
| `ADAPTATION_MODULE.md` | the divergence rules: canon is the ore, the trajectory is ours | `ADAPTATION_LOG.md` |
| `ADAPTATION_LOG.md` | the dated ledger of every divergence (D##) | `tools/divergence_engine.py` |
| `MARRIAGE.md` | Yuan and Qingyue: love before the wedding, the wedding night, the four distinctions, the 54 treatment, the four days before she leaves, the long-distance marriage | XIA_QINGYUE, OC, TALENT; chapters 03–08, 11 |
| `ROMANCE.md` | love, desire and possessiveness; the intimacy line by age (on the page / off it); the harem's fixed points (O043 Qingyue first; O044 Shui Yingyue) with the rest left to the story; dual cultivation on the page | MARRIAGE, OC; every private scene |
| `FAMILY_HISTORY.md` | the Jiang and Shen families, the dragon line, the rescue of Qingyue, Ashen Pine Ravine, who knows it | OC, KNOWLEDGE, `characters/` |
| `SWORD_PATH.md` | Sword Intent, sword aura, sword force and the Sword Mind as the novel uses them; the growth of Sword Intent and the place of every swordsman on it; Yuan's Sword Intent, its look and feel, its workings and its limits; the Returning Current and Five Returning Forms, the Heaven's Might stages and formations, the Sheath Swords and Hengliu; the road of his sword (connected prose, W-165) | TECHNIQUES, NATURAL_TALENTS, PROFOUND_ENERGY, BREAKTHROUGHS |
| `PROFOUND_ENERGY.md` | Profound Energy and its parts; the world's six measures of it (realm and level, age and place, the aura, weight, lasting, the record of fights); the realms the story reaches; the deciding of a contest of energies; each person's energy, its nature, weight and uses (connected prose, W-165; the W-163 arithmetic retired to `Sara/study/PE_ARITHMETIC_W163.md`) | CHARACTER_STATS, POWER_MAP, BREAKTHROUGHS, SWORD_PATH |
| `BREAKTHROUGHS.md` | each of Yuan's breakthroughs as one connected account, in the novel's order (veins, energy, body, senses, aura, the next fight, the new abilities), with the scenes that prove each change; the fourth Sword Tribulation in full and the Spirit levels; every future breakthrough written here before its chapter (connected prose, W-165) | TRIBULATIONS, TALENT, OC, PROFOUND_ENERGY |
| `TRIBULATIONS.md` | the Sword Tribulations: what one is, how Yuan endures, absorbs and refines it, and everything each one upgrades (the author's law, O082); the fourth in full (O083) | TALENT, NATURAL_TALENTS, SWORD_PATH, TECHNIQUES |
| `VILLA_THREAD_PLAN.md` | the W-136 rebuild plan for Yuan's Villa thread: his powers in use, reputation ladder, resources and gifts, Ling Jie's and Ling Yun's growth re-based to canon, and the checks (WORKING, awaiting the author) | NATURAL_TALENTS, TECHNIQUES, VILLA, CHARACTER_STATS, RELATIONSHIPS |
| `FACT_AUDIT.md` | the research pass over Chapters 01–23 by topic (names, creatures, units, techniques, places, titles, pills and cores, realms): canon anchor, verdict and fix for each; made W-142 |
| `RESOURCES.md` | the ledger of every material thing in the chapters (coins, pellets and pills, Profound Cores, herbs, artifacts, gifts, places and access), checked against canon's prices (Ch.40: 1 Purple = 10,000 Yellow; a household earns 3 Purple a year); made W-141 |
| `WORLD_DESIGN.md` | the complete design of what the story needs and canon never names (W-162): the seven summits, the disciple tiers and elders, the offices and halls, the issue and the core table, the beast areas and their zones, the beast register of species, sword grades, gardens, daily life, the rename table for the rewrite, and the Ironback decision (§7); every line marked CANON, PAGE or SARA | TERMS, RESOURCES, VILLA, WRITING §14, `tools/lint_prose.py` GENERIC |
| `STORY_AUDIT.md` | Sara's W-137 self-audit of Chapters 01–20 and the records (rows checked against Chapter 21 in W-147, Chapter 22 in W-148 and Chapter 23 in W-149: A1, A3–A16 fixed, A2 in part): chapter problems, record contradictions fixed, offscreen actors, canon and archive material collected, the forward realm curve to the tournament, and what it adds to the Villa plan (WORKING, awaiting the author) | VILLA_THREAD_PLAN, TECHNIQUES, CHARACTER_STATS, NATURAL_TALENTS, WORLD_STATE, TRIBULATIONS |
| `FATE.md` | the Ancestral Will, the Artifact, the Chain, how Yuan changes Yun Che's fate, what the Will knows | KNOWLEDGE, XIAO_LINGXI, XIA_QINGYUE |
| `BUTTERFLY_EFFECTS.md` | every ripple (B-##) downstream of the divergences, and whether the page carried it | each chapter footer; PROBLEMS |
| `OPENING_MATRIX.md` | canon Ch.1–38 one row each; the wedding-morning order; knowledge across that morning | ARC_01, chapter cards |
| `POWER_MAP.md` | one page of every power, realm, limit and secret as of the newest drafted chapter; read before drafting; points to the owning files (W-38) | TALENT, NATURAL_TALENTS, TECHNIQUES, SWORD_PATH, CHARACTER_STATS, KNOWLEDGE |
| `CHARACTER_STATS.md` | the checkable numbers per person (realm, entrances, arts, weapon) at the wedding, at her departure, and now (end of Chapter 23), with the battle-power axes (§5) | OC, CAST, `characters/` |
| `SARA.md` | Sara's operating file and dated ledger | `tools/check_sara.py` |

The people themselves (canon and AU) each have a full file in `characters/` (index: `characters/README.md`). `CAST.md` stays the one-page summary of them.

## The modules together

```
canon/facts.json (C### canon · O### ours)
      │
      ├─ OC · TALENT · NATURAL_TALENTS · TECHNIQUES · KNOWLEDGE ── who Yuan is, how he grows, what he can do, what he knows
      ├─ CAST · RELATIONSHIPS · characters/ ── who everyone else is, and to each other
      ├─ MARRIAGE · FAMILY_HISTORY · SWORD_PATH · FATE ── the four deep histories
      ├─ CHARACTER_STATS ──────────────── the numbers
      ├─ TIMELINE · WORLD_STATE ───────── when and where
      ├─ ADAPTATION_MODULE · _LOG · BUTTERFLY_EFFECTS ── what changed because he exists, and what it touched
      ├─ OPENING_MATRIX ───────────────── canon chapter by chapter
      │
      └─ ARC_01 ── arranges all of it ──► chapter card ──► chapter ──► footer ──► tools
```

## Rule

Change every dependent file in the same pass (RULES §2 and §5). When a fact row moves, these modules move with it, and `python3 tools/run_all.py` proves the joins still hold.

## Reading order (before writing a chapter)

1. The current arc plan (`ARC_02.md` from Chapter 12; `ARC_01.md` and `OPENING_MATRIX.md` are arc 1's, now historical): the span, its canon rows and panels → 2. `CAST.md`, the `characters/` files of everyone on the page, `OC.md`, `TALENT.md`, `NATURAL_TALENTS.md` and `CHARACTER_STATS.md`: the people → 3. `KNOWLEDGE.md`, `FATE.md` and `TERMS.md`: who may know what, and which names the page may use → 4. `TECHNIQUES.md` and `SWORD_PATH.md`: what may be used → 5. `TIMELINE.md` and `WORLD_STATE.md`: where things stand → 6. `ADAPTATION_LOG.md` and `BUTTERFLY_EFFECTS.md`: the bends in play and the ripples owed → 7. `POWER_MAP.md`, including §3b (who stands behind whom) before any power acts against anyone (L53). `MARRIAGE.md` and `FAMILY_HISTORY.md` whenever Qingyue or Yuan's past is on the page. Then `python3 tools/brief.py` and `python3 tools/ensemble_brief.py`, and answer its "Who would naturally be there" list (L54). The novel, the manhua and the donghua for the span are all opened, every chapter and every correction (W-64, W-79, W-85).
