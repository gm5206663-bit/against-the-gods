# AUDIT W-96 — butterfly effects in Chapter 09 (and the ledger behind it)

> **Historical (W-147):** a working paper from its own pass, kept as the record of that pass. It is not current and is not updated with later chapters. The current state lives in `STATUS.md`, `foundation/STORY_AUDIT.md` and the files under `foundation/` and `characters/`.

The author (W-96): "This is very serious problem, butterfly effects not carried."
The author is right. Findings below. The author ruled (W-96): the frame collapses; Chu Yueli notices on the steps; rewrite Chapter 09. **Done W-96** — see §D.

## A · Process failures (mine)

1. `foundation/BUTTERFLY_EFFECTS.md` says "Read before every chapter; update after every chapter." I did not read it before Chapter 08 (W-94) or Chapter 09 (W-95). It was last edited in W-90.
2. B-16, B-17 and B-19 are still marked "owed (Ch.30)" / "owed (Ch.32)", past their chapters. By the file's own §4 rule each is a defect that should be in PROBLEMS.md.
3. The Chapter 09 "Butterflies shown" list cites D-rows and O-rows, not the B-ledger. Only B-27 appears. (Ch06 cites none, Ch07 only B-28, Ch08 only B-27 and B-29.)
4. No gate reads BUTTERFLY_EFFECTS.md (only `ensemble_brief.py` prints it), so run_all passed with the ledger stale.

## B · Ripples Chapter 09 did not carry

| # | Ripple that exists by Chapter 09 | What Chapter 09 did | Verdict |
|---|---|---|---|
| 1 | **The Fifth Elder's house now has backing.** The Villa Master's own disciple (O053, B-26), a Villa elder arriving *tomorrow* (O065; Xiao Lie and Yuan both know), and, after "Master", a Frozen Cloud disciple as its granddaughter-in-law who has just knelt for Lingxi | The Clan Master chooses the *heaviest* sentence in front of Chu Yueli, Qingyue and the Villa's disciple, and nobody weighs it. That is canon's outcome kept with canon's motive (a defenceless house), whose cause is gone | **not carried** |
| 2 | **The frame was already broken in public (Chapter 08).** Two noses agreed with a wrong word; Xiao Jiu could not name the pillow; the city's heads heard it; Chu Yueli was on the roof and heard it | Chu Yueli argues only canon's "gift" point; the clan still treats Lingxi as a proven thief. Yuan mentions the exposure only afterwards, as a "road out" | **not carried** |
| 3 | **Ling Wugou tomorrow** (O065) | No one asks the clan to wait a day; neither Yuan nor Xiao Lie uses it; the Clan Master does not fear it | **not carried** |
| 4 | **B-14: Chu Yueli measures.** She stands beside Qingyue (36 entrances open, hands warm since dawn, Chapter 08) | Deferred to "tomorrow" for the plot's convenience; she only says "something is different" | **half carried** |
| 5 | **The Xia house** sent the Sect no gift (W-79, the city saw); now its daughter is Frozen Cloud and her husband's family is being sentenced | Hongyi stands silent, holding Yuanba | **not carried** |
| 6 | **B-17:** Lingxi drops "aunt" and says it once, to Che alone, at the gate (XIAO_LINGXI §3) | Not at the gate in Chapter 08; in Chapter 09 she says "He's not my nephew" to Yuan instead | **not carried as designed** |
| 7 | **B-29:** Chengzhi is the Sect's choice; the Third Elder's branch rises over the Clan Master's | Absent from Chapter 09 | **owed** (selection, Ch.37 → Chapter 11) |
| 8 | **B-27:** both grandsons leave on day 5, and Yuan's guard over the house is his name | Partly carried: the threat to the law Elder, the road out | partly |
| 9 | **B-28:** Yulong crippled; his venom aimed at Lingxi | Carried (the whisper, the cold sweat, the empty sleeve) | carried |
| 10 | **B-16:** the parentage reveal can wound only Che; the anger cannot reach Yuan | Carried in Chapter 08; the ledger was never updated | carried, ledger stale |

## C · What follows

- The Chapter 09 outcome (fifteen years, heaviest, in front of all that backing) needs a decision from the author: keep it with a cause shown on the page, shorten it, or let the frame collapse.
- Then: rewrite Chapter 09 to match; update BUTTERFLY_EFFECTS (B-14, B-16, B-17, B-19, new rows for the city's knowledge of Qingyue, for Hongyi, and for Ling Wugou's arrival meeting the gorge); register the stale rows in PROBLEMS.md; add a gate so a B-row "owed" past its chapter FAILs, and so every footer must cite B-rows; and add a lesson.

## D · Done (W-96)

- Author's rulings recorded: `Sara/AUTHOR_WORDS.md` W-96; O067 (USER) and D16; O066 revised (the gorge half withdrawn).
- Chapter 09 rewritten. Rows 1–5 above are carried on the page: Chu Yueli's "I will be listening" (her disciple knelt; the boy's hands); Xiao Lie names Ling Wugou at the gate tomorrow; Hongyi stands witness to the unanswered questions; Moshan withdraws the Sect's weight; Yunhai closes the case. Chu Yueli feels the thirty-six on the steps and tells Qingyue on the east wall. Row 6 (B-17) is re-placed to Chapter 10; row 7 (B-29) is owed to Chapter 11.
- BUTTERFLY_EFFECTS.md: SYNC → Chapter 09; B-01, B-13, B-14, B-16, B-17, B-19, B-20, B-28, B-29 restated with `owed (Chapter NN)` deadlines; B-30 (no gorge), B-31 (the city knows), B-32 (Chu Yueli knows before night 4), B-33 (Hongyi's witness) added.
- Gate: `divergence_engine.py` B-LEDGER (five checks), four selftest mutations, `thresholds.bledger_from = 9`; the file added to config read_first.
- PROBLEMS P-007 (opened and paid); LESSONS L57.
- Knock-on recorded for Chapter 10: Ch.33's "imprisoned" is gone; Ch.35–37's gorge visit is re-placed to the Fifth Elder's courtyard (ARC_01, B-30).
