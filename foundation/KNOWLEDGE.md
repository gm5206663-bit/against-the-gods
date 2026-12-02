# KNOWLEDGE — who knows, suspects and does not know each secret

**Owns: the information state of every secret at the current checkpoint, and the discovery paths that may change it.**

<!-- SYNC: Chapter 02 (accepted by the author 2026-12-01, W-33; split from the old Chapter 01, W-31) — sync_audit.py requires this marker to reach the newest drafted chapter; refresh the core, not just the tail -->

## Rules

1. **No one learns a secret without a discovery on the page.** A believable event, witness, trace, recognition or confession. High rank or intelligence alone reveals nothing.
2. When a chapter makes someone learn something, its footer records it under `### Discoveries` as `- S-NN <who> -> <how>`. From that chapter on, `tools/knowledge_check.py` treats that person as knowing.
3. The tool flags a paragraph where someone listed under *Does not know* is named next to a secret's probe words inside dialogue, unless a discovery has been recorded. It is a heuristic: a flag means "check this by reading", and a quiet run does not prove the information state is right (H1).
4. Record suspicion under *Suspects*; it drives scenes. A suspicion becomes knowledge only through a discovery.
5. The Ancestral Will does not watch Yuan's life; canon never shows it doing so (O021).

## Ledger

Names are comma-separated; probes are separated by ` / ` (case-insensitive phrases that mark the secret being *spoken of*).

| ID | Secret | Label | Knows | Suspects | Does not know | Probes | Discovery path |
|---|---|---|---|---|---|---|---|
| S-01 | Yuan's Adaptation Talent and what it is | USER | no one; Yuan does not know it by name | Xiao Lie (that the boy is unusual) | Xiao Lie, Xia Qingyue, Yun Che, Chu Yueli, Gu Yunting, Xiao Lingxi | Adaptation Talent / adapting talent | Through results that build up over many chapters; never explained all at once (TALENT.md §8) |
| S-02 | His bloodline is the *complete, pure* Scarlet Flame True Dragon line | USER | Jiang Yuan (the basic truth of the inheritance) | Xia Qingyue (from close contact and dual cultivation) | Xiao Lie, Yun Che, Chu Yueli, Gu Yunting, Xiao Lingxi, Shen Taicang | pure True Dragon / complete bloodline / Scarlet Flame True Dragon | Dragon Aura shown under pressure; a Shen elder's recognition; Yuan telling someone he trusts |
| S-03 | Yuan survived Ashen Pine Ravine and grew up in Floating Cloud City | USER | Jiang Yuan, Xiao Lie | — | Shen Taicang, Shen Yushen, Bloodline Steward faction | survived the ravine / the Jiang boy lived / Ruyan's son is alive | A trace, a witness, bloodline recognition or a political inquiry, built over several chapters (forward arc) |
| S-04 | Yuan opened Qingyue's 54 entrances | USER | Jiang Yuan, Xia Qingyue | Chu Yueli (that an extraordinary person did it, and who Qingyue protects) | Chu Yueli, Xia Hongyi, Yun Che, Xiao Lie, Frozen Cloud Mistress | opened her entrances / opened all fifty-four / who opened | Qingyue chooses to tell; or someone sees a later treatment; Yun Che's medical eye (separate) |
| S-05 | Qingyue is the Artifact of Fate; the Chain of Fate | CANON + USER (approved) | (no one in the opening arc) | — | Jiang Yuan, Xia Qingyue, Yun Che, Xia Hongyi, Xiao Lie, Chu Yueli, Xia Yuanba | Artifact of Fate / Chain of Fate / Ancestral Will | Late-novel reveal structure only (C023, C024); never in the opening arc |
| S-06 | Yun Che's Azure Cloud life and the Sky Poison Pearl | CANON | Yun Che | Jiang Yuan (that his brother changed after the collapse) | Jiang Yuan, Xiao Lie, Xiao Lingxi, Xia Qingyue | Azure Cloud / Sky Poison Pearl / previous life | Yun Che's own choice to confide; never deduced from nothing |
| S-07 | Qingyue's true cultivation (True Profound 10 at the wedding) | CANON | Xia Qingyue, Chu Yueli, Jiang Yuan (told on the wedding night, Chapter 04) | Xia Hongyi knows the Frozen Cloud discipleship, not the realm (Chapter 04) | Xiao Lie, Xiao Lingxi, Xia Hongyi, Yun Che | tenth level of True Profound / her true cultivation | She reveals it (canon reveals it at Ch.214 to Yun Che); in this AU she may tell Yuan earlier, with a scene; Yuan's suspicion began at his Third Sword Tribulation (~13), when she pressed Frozen Cloud ice into his meridians (O040) |
| S-08 | Xiao Yulong ordered the poison and Xiao Yang put it in the porridge | CANON (chain, C029) + USER (approved: the AU aim) | Xiao Yulong, Xiao Yang | Yun Che (it was poison, from the taste on his lips; a death would stop his brother's wedding; Chapter 06, day 2: in the infirmary Xiao Yang's eyes went to the door as Yulong came through it, so he knows Yulong paid, and keeps it to collect himself); Jiang Yuan (Chapter 05: the croton was an alibi; under his aura Yang named Yulong for the window and said "kitchens" unasked; Yuan is sure Yang did something to the porridge on Yulong's account, and has left that debt to Che) | Jiang Yuan, Xiao Lingxi, Xiao Lie, Xiao Yunhai | Xiao Yang poisoned / Yulong ordered the poison | Settled by power, not evidence (canon/study/POWER_SYSTEM.md §2); the archive's private investigation (file 36 §7) is superseded. A real plot thread, not a footnote |
| S-09 | The Will took most of Yuanba's primordial energy | CANON | (no one) | — | Xia Yuanba, Xia Hongyi, Xia Qingyue, Jiang Yuan | primordial energy / Yuanba's energy | Late-novel reveal only |
| S-10 | Yun Che is not Xiao Ying's son (the infant exchange) | CANON | Xiao Lie, Yun Che, Jiang Yuan, Xiao Lingxi, Xiao Yulong | — | Xiao Kuangyun | not Xiao Ying's son / infant exchange | Public at Ch.30 in canon; the fuller Yun-family story comes from Xiao Lie (C018, C022) |
| S-11 | Yuan's future surpasses the Ancestral God (beyond time) | USER | (no one as a stated fact, Yuan included) | — | Jiang Yuan, Xia Qingyue, Yun Che | beyond time / surpass the Ancestral God | Never stated in-world in the opening arc; shown later through what he does |
| S-12 | Qingyue's profound energy turns in nine (the Nine Profound Exquisite Body's early sign, Ch.2061) | WORKING | Jiang Yuan (the fact, not the name), Xia Qingyue (the body, by name), Chu Yueli (the body, by name) | — | Xiao Lie, Yun Che, Xia Hongyi, Xiao Lingxi, Xiao Kuangyun | turns in nine / nine-revolution / Exquisite Body | Yuan felt it during the treatment (O038). In canon the body is spied on before the Frozen Cloud disaster (Ch.665) |
| S-13 | Yuan is Ling Yuefeng's personal disciple, accepted by the Villa Master himself (O053) | USER | Jiang Yuan, Xiao Lie, Xia Qingyue, Gu Yunting, Ling Yuefeng | Chu Yueli (that the Villa wants him badly) | Xiao Lingxi, Xiao Che, Xiao Yulong, Xiao Yang, Xia Hongyi, Xiao Kuangyun | personal disciple / Villa Master's disciple / Ling Yuefeng's disciple | the Master announces it at the formal ceremony after the marriage; until then the clan knows only that the Villa will take him in a month (Ch.03, Xiao Bo; Ch.04, Chu Yueli). If a scene needs it sooner, Yuan or Xiao Lie says it on the page, and the room reacts (W-23) |

## Checkpoint note

These rows show the designed state at the end of the first month. A row becomes true on the page only when a chapter shows the scene in which the person learns it. Chapter 01 is drafted and records no discoveries.
