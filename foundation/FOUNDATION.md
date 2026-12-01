# FOUNDATION — module index

**Owns: the index of foundation/: which module holds what, how they feed each other, and the order to read them in.**

This folder holds the living state of the project. `STORY.md` states the laws; these files hold the people, the plan, the numbers, the positions, the secrets and the divergence ledger. Every file here is named below (`tools/coherence_check.py` fails if one is missing).

---

## The modules

| File | Owns | Feeds |
|---|---|---|
| `ARC_01.md` | the arc plan: canon span → our chapters, bends, panels | each chapter card |
| `CAST.md` | the canon people of arc 1: who, wants, voice, their panels | `WRITING.md` §6; voice checks |
| `OC.md` | Jiang Yuan: profile, appearance, voice law, state, authority labels | presence, voice, label checks |
| `TECHNIQUES.md` | every ability, classified | `tools/technique_ledger.py` |
| `TALENT.md` | Yuan's Adaptation Talent: how it acts on his natural talents, how it grows with him, tiers, ledger | OC, TECHNIQUES, KNOWLEDGE S-01; each chapter's talent log row |
| `NATURAL_TALENTS.md` | Yuan's natural talents: each one's source, state and growth; talents the Adaptation Talent creates | OC, TALENT; each chapter's talent footer |
| `KNOWLEDGE.md` | who knows what: every secret, its holders, its discovery path | `tools/knowledge_check.py` |
| `RELATIONSHIPS.md` | the web between people, canon and ours | gate 4 |
| `TIMELINE.md` | the lived chronology, the branch boundary, forward arcs | `ARC_01.md`, `WORLD_STATE.md` |
| `WORLD_STATE.md` | who and what is where now; the world registry | `tools/world_tick.py` |
| `ADAPTATION_MODULE.md` | the divergence rules: canon is the ore, the trajectory is ours | `ADAPTATION_LOG.md` |
| `ADAPTATION_LOG.md` | the dated ledger of every divergence (D##) | `tools/divergence_engine.py` |
| `SARA.md` | Sara's operating file and dated ledger | `tools/check_sara.py` |

## How they fit

```
canon/facts.json (C### canon · O### ours)
      │
      ├─ OC · TALENT · NATURAL_TALENTS · TECHNIQUES · KNOWLEDGE ── who Yuan is, how he grows, what he can do, what he knows
      ├─ CAST · RELATIONSHIPS ─────────── who everyone else is, and to each other
      ├─ TIMELINE · WORLD_STATE ───────── when and where
      ├─ ADAPTATION_MODULE · _LOG ─────── what changed because he exists
      │
      └─ ARC_01 ── arranges all of it ──► chapter card ──► chapter ──► footer ──► tools
```

## Rule

A change is not made until every dependent file changes in the same pass (RULES §2 and §5). When a fact row moves, these modules move with it, and `python3 tools/run_all.py` proves the joins still hold.

## Reading order (before writing a chapter)

1. `ARC_01.md`: the span and its panels → 2. `CAST.md`, `OC.md`, `TALENT.md` and `NATURAL_TALENTS.md`: the people → 3. `KNOWLEDGE.md`: who may know what → 4. `TECHNIQUES.md`: what may be used → 5. `TIMELINE.md` and `WORLD_STATE.md`: where things stand → 6. `ADAPTATION_LOG.md`: the bends in play. Then `python3 tools/brief.py`.
