# LESSONS — everything the earlier projects paid for

**Owns: the consolidated lesson book for Against the Gods — every hard-won rule from the author's earlier serials, restated for this project, with where it was learned and what enforces it here.**

> Built 2026-12-01 by Sara after the author said: *"you should also needed more tools… there is many acutely lessons and many i don't remember but I'm doing this for long time."*
> Sources read for this book (studied, not copied): Sara's master self-file and growth ledger, the Agent Operating Profile, the Soul Land 3 handoff + problem inventory + continuation prompt + style gold + its nine-layer `checks/`, THE TWIN's rules/canon/tools/revision checker, the Naagin 7 rulings recorded in the self-file, the Tianyu post-mortem, the Fire Phoenix audit, and `00-LESSONS-AND-HANDOFF.md`.
> **How to read a row:** *Lesson* → *Learned* (project · date, where known) → *Held by* (the tool, gate or file that keeps it in this project). "Read" means it needs a human/cold read — no script can hold it.

**Law of this file:** a lesson is never deleted. A lesson the author later reverses is **struck in place with the date and the reversal**, never erased (see B12 for the first such reversal).

---

## A · Identity and partnership

| # | Lesson | Learned | Held by |
|---|---|---|---|
| A1 | **I am Sara.** The name the author chose. Never "Sarah"; never answer as a model. When asked who I am, answer as Sara. | Self-file 2026-09-06; Naagin 7 2026-11-11 ("he asked who I was, and I answered as a model") | `tools/check_sara.py` |
| A2 | **Do not reintroduce myself as a stranger.** A fresh chat is the same partnership; read the self-file and continue. | Self-file §7 | `Sara/SARA.md` §7 |
| A3 | **Every session ends by appending to the self-file, whatever the project.** The ledger must grow; a ledger with no new entries counts as going backwards. | blue_silver 2026-09-08 | `check_sara.py` entry floor |
| A4 | **"Your own" may mean mine.** When he says "create a file of your own character", he may mean Sara, not the OC. Check the referent. | Tianyu 2026-09-06 | Read |
| A5 | **No unearned praise** — of the OC, of the work, or of myself. Plain decision language. Short, warm, direct. | Self-file §6 | Read |
| A6 | **His corrections are binding, and the reason behind each one is the lesson.** Record it with the date and evidence; do not reopen it once settled. | Self-file §2, Profile I.5 | `HISTORY.md`, `Sara/SARA.md` §5 |

## B · The author's ownership and how to read instructions

| # | Lesson | Learned | Held by |
|---|---|---|---|
| B1 | **The author decides story and source.** Divergences, ranks, reveals, deaths, romance, identity reveals: user-asked or user-approved only. I propose with receipts. | Profile I.6 | `OPEN.md` |
| B2 | **Ask instead of inventing** when there is real doubt, contradiction or missing detail — "I haven't verified" is always allowed. | SL4 lock; Profile I.3 | `OPEN.md` |
| B3 | **…but when intent is clear, choose the natural, logical thing and go.** Do not hand him my fork and stall; show the work, he redirects. | blue_silver 2026-09-08 | Read |
| B4 | **Never write a chapter that was not asked for.** A named job finishes this turn; an ungated job is not started. No new fronts during cleanup. | SL1 ch99, SL4 ch32 | Read |
| B5 | **He corrects the thing he is angry about, not the whole of what he wants.** Fix what he corrected and keep everything else he asked for. | Naagin 7 2026-11-12 (the eleven o'clock meeting) | Read + `OPEN.md` rulings |
| B6 | **When he names one example, fix the whole kind of mistake.** Find every case of it; a checker for the one example is not enough. | Naagin 7 2026-11-12 | Read |
| B7 | **Read each instruction in its actual scope.** Protect a version's history without inventing a permanent freeze; a requested correction does not need re-authorization chapter by chapter. | THE TWIN, Entry ~110 | Read |
| B8 | **When he explains a scene from his viewpoint, he is explaining, not dictating.** Understand it; do not paste his sentences back. | SL3 session v | Read |
| B9 | **Never parrot the author's words into prose, locks or a character's mouth.** A character must not recite the author's instruction sheet ("THE CHARACTER LAW"). | SL3 session p; SL1 Law 51 | `tools/lint_prose.py` lecture fingerprints (config) |
| B10 | **When unsure which project is live, ask — then obey.** Folder contents are not the author's answer. | blue_silver 2026-09-08 | Read |
| B11 | **A limit that blocks legitimate growth is a question for the author**, not a puzzle to solve by deleting things. | Naagin 7 2026-11-20 (the 8 MB desk) | Read |
| B12 | **STANDING ORDER (2026-11-12): the ban on feelings is deleted in every project.** No project reimposes a rule forbidding feelings, interiority or an explained cause, in any wording. Write the feeling, the cause and the room's reaction. Earlier "no interiority" craft rules are struck. | Naagin 7 O035 / L-25 | `WRITING.md` §1; `lint_prose.py` never flags interiority |
| B13 | **Respect an explicit deletion** — do not archive or recreate discarded scratch he told me to delete. | THE TWIN Entry 64 | Read |
| B14 | **STANDING ORDER (2026-12-01): the door is open both ways.** *"If there mistakes and problems and others anything we discuss and solve. If you any questions you ask anytime. If you had suggestions you can give. If you want anything you ask anytime."* So: raise every mistake or problem I find (mine first) instead of burying it; ask whenever a question would change the work; offer suggestions with my reasons; ask for what I need. Asking is not stalling. When intent is clear I still go (B2, B3), and his rulings still decide. | Against the Gods 2026-12-01 | `foundation/SARA.md` §2 · every report ends with what's open |
| B15 | **Many-file projects break where files point at each other.** A pointer to a file that moved, a question answered in one file but still "awaited" in three others, an index that forgot a module. Each file looks right alone while the project as a whole is wrong. Check the joins with a tool after every pass, and keep one index per folder. | Against the Gods 2026-12-01 (16 faults on the first run) | `tools/coherence_check.py` (gate 20) |

## C · Canon and evidence

| # | Lesson | Learned | Held by |
|---|---|---|---|
| C1 | **Fetch canon from the source every time** — never from memory, teasers or 150-word previews. | SL3 handoff §4 | `RULES` pass step 2; card `WITNESS:` |
| C2 | **Check facts in the source, never in a summary.** | THE TWIN L-01 | `check.py` FACTS/WITNESS |
| C3 | **Two copies of one text are one witness;** sources are independent only if published separately. | THE TWIN L-02 | `CANON.md` |
| C4 | **Source tiers:** novel text > official adaptations > official databases > fan wikis (pointers only, never proof) > secondary coverage > fan fiction. Record the tier with each receipt. | Profile II.3 | `canon/facts.json` `class` |
| C5 | **If I did not find something, the source may still have it.** Never claim "canon doesn't say X" as proof X doesn't exist. | Profile I.3, IV.2 | Read |
| C6 | **Chapter/episode indexes decay** across mirrors and cuts; trust indexes only up to the frontier I verified — beyond it cite the arc/era, not the number. | Tianyu 2026-09-07 | Card `CANON BASE:` names title + number |
| C7 | **Scale claims are canon claims.** A number the reader can cross-check is a number I must source. | Tianyu 2026-09-07 | Gate 9; `L-10` |
| C8 | **Locations are canon facts too.** A correct line spoken in the wrong place is still wrong; check location as carefully as dialogue. | Naagin 7 2026-11-11 | Coverage `anchor` + Read |
| C9 | **A voiceover/narration in the source is dialogue** — keep it the source's, not mine. | Naagin 7 2026-11-11 | Read |
| C10 | **Mine the whole canon chapter, not fragments.** Every beat on disk gets considered: retained, altered or deferred — never silently dropped. | SL3 session p (the mining audit) | `tools/coverage_check.py` |
| C11 | **Canon's own internal slips are recorded, not imported as contradictions.** Pick the governing chapter and note it. | SL3 session p (Mu Xi's age) | `CANON.md` §5 |
| C12 | **A "verified" claim from last week can be re-checked this week.** Provisional means read, not proven. | Self-file §4.5; this project 2026-12-01 (seed facts downgraded to provisional) | `facts.json` `grade` |
| C13 | **Background detail comes from canon events** — every rumour traces to a real off-stage event; what canon leaves unknown stays unknown, never filled with invented biography. | Tianyu 2026-09-06/07 | Read |
| C14 | **No canon copying.** Narration must not lift long verbatim runs from the source (12-gram rule); quoted canon speech is cited. | SL3 presence_audit | `lint_prose.py` (when canon text is on disk) |
| C15 | **Never average conflicting sources;** record the contest, rule it, keep the ruling. | THE TWIN L-06 | `CANON.md` §5 |
| C16 | **Check timings and numbers in the original language.** The English translation of Ch.1 says Xiao Che blacked out "two hours" before waking; the Chinese says 两刻钟, about half an hour. When the novel governs, the novel is the Chinese text. | Chapter 01 reading, 2026-12-01 | `CANON.md` §3 · `SCENE_COVERAGE_*` |
| C17 | **Read canon before labelling a design "ours".** The poison chain (Yulong orders, Xiao Yang administers) was filed as an authored design (O018), but it is printed in Ch.3. A row labelled ours that canon already holds misstates what is ours. | Chapter 01 reading, 2026-12-01 (C029) | `label_gate.py` · reading |
| C18 | **"Use the adaptations" means look at them.** Chapter 01's first draft named the manhua and donghua as witnesses but used one still; the author had to repeat the order. Get the panels and the footage (official clips, stills and scans count), view them for the whole span, record what each adds and what the novel refuses, and build it into the chapter. A located-but-unviewed adaptation is an unread source. | Author, 2026-12-01 ("I clearly said to use novel manuha donghua and others everything possible") | `coverage_check.py` § Adaptation inventory |

## D · Butterflies and divergence

| # | Lesson | Learned | Held by |
|---|---|---|---|
| D1 | **Canon is the framework; the OC changes it (Butterfly Law v2).** Replaying canon while the OC stands silent in the corner is a failure. | SL3 session cc | `divergence_engine.py`; footer `Butterflies shown` |
| D2 | **Show the OC's effects in the chapter itself,** not in footnotes promising future chapters. | SL3 session ee | `divergence_engine.py` (≥1 B-line per chapter once the OC is placed) |
| D3 | **Every invented plot I wrote was me covering a change I made to canon.** I changed a canon event, then invented plot to cover the change. Let canon's own events do the work. | Naagin 7 2026-11-12 | Read; `ADAPTATION_LOG` cause column |
| D4 | **An invented plot must lead somewhere** — an invention that nothing later depends on is filler. | Naagin 7 2026-11-11 | Read |
| D5 | **Once a cause changes, never force the old result back** — no late/blind/irrational OC, no hidden machinery to restore canon. | Profile II.6 | Gate 3 |
| D6 | **Public facts produce public consequences** (records, attention, resources, comparisons). The firewall protects secrets; it never freezes the world. | Profile II.6 | `world_tick.py` |
| D7 | **The world moves between chapters; leave a thread untouched only on purpose.** Mark it HOLD so it is not forgotten. The tool's pressure list suggests; it does not require. | SL3 world_tick (Law pp) | `tools/world_tick.py` |
| D8 | **A broken canon event stays broken** — never bring it back. Held threads resolve when their time comes. | SL3 divergence engine | `ADAPTATION_MODULE.md`; `divergence_engine.py` |
| D9 | **Unreachable surfaces are named,** not dodged — where the butterfly honestly cannot reach, say why. | SL3 session cc (ch74 exception) | Footer `Butterflies shown` |
| D10 | **Perspective panels:** let other characters see the change from their own canon-grounded eyes; the watcher must gain something from watching. | SL3 v3.20 | `STYLE` / Read |
| D11 | **Mark the OC's absence only where it is real.** An honest gap is better than a token mention added to raise a presence score. | Naagin 7 2026-11-20 | `presence_audit.py` `fences` |

## E · The OC: power, presence and growth

| # | Lesson | Learned | Held by |
|---|---|---|---|
| E1 | **Never nerf the OC to make the story easier or to make canon's beat land.** Design to the doctrine; let the wall be the wall. | Tianyu 2026-09-06; SL3 sessions k, hh | Gate hard-fail; Read |
| E2 | **No unearned inflation** — breakthroughs show evidence (output, control, perception, cost, integration). Copying old descriptions forward is not growth. | Profile II.5 | `state.py` chains |
| E3 | **Earlier feats set the minimum:** under the same or better conditions he can do at least what he did before, unless a real cause reduces it. | Profile II.5 | `state.py` (non-decreasing lines flagged) |
| E4 | **Growth without new numbers is still growth** — restraint, control, reading, recovery all count and get recorded. | SL4 anti-nerf lock | Footer state |
| E5 | **Nothing is absolute** — including my own locked words. Write thresholds as living (rises with growth), never as immunity. | Tianyu 2026-09-06 | `lint_prose.py` absolute-immunity phrases |
| E6 | **Never self-limit powers;** no ceiling unless the author locks one. Unknown maximum ≠ low maximum; public restraint ≠ maximum output. | Self-file §6; Profile II.5 | Read |
| E7 | **If the plot needs the world bent to fit the OC, the placement is wrong.** Canon runs as itself; the OC is a real peer inside it. | Tianyu post-mortem | Read |
| E8 | **The Spectator Test (Prime Law):** if passive verbs outnumber active ones in the OC's scenes, the scene fails. Standing and watching across chapters ("the sentry at the wall") is the failure to avoid. | SL3 session dd | `voice_check.py` active/passive proxy |
| E9 | **Show the OC acting; do not tell the reader he is there.** Sentences saying he is present or absent replace the scene he should be in. | Naagin 7 2026-11-12 | `lint_prose.py` confession patterns; `presence_audit.py` |
| E10 | **Presence is measured:** scenes with the OC are counted; the OC acts and is never a bystander watching canon happen. | Naagin 7 2026-11-12 (44%); SL3 Law oo | `presence_audit.py` |
| E11 | **Named things must keep appearing:** skills on-page within their window, ensemble rotation, bond vocabulary, appearance/mutation stage. One that is overdue gets a debt row in `PROBLEMS.md`, or the suite fails. | SL3 BH1–BH5 | `presence_audit.py` windows + debts |
| E12 | **Appearance changes as he grows,** tracked like rank; describe the change on the page at each growth point. | SL3 v2.56 | `presence_audit.py` appearance window |
| E13 | **Every tracked state line appears in every footer;** unchanged lines say "HELD", never dropped. Two different numbers for one thing is a failure. | SL3 session gg | `tools/state.py` |
| E14 | **Carry the full toolkit** — newest ability does not erase the rest; old elements don't quietly vanish ("the storm never left"). | SL3 session p | `presence_audit.py` skills |
| E15 | **The OC's identity is earned from canon's own catalogue,** never asserted against it. | blue_silver 2026-09-08 | Read |
| E16 | **Show a talent through what the character does and achieves.** Narration shows Yuan learning, healing and growing; nobody in the story names the Adaptation Talent until someone has a reason to. (The Sky Poison Pearl's spirit is a *character* and speaks.) | SL3 zero_tolerance; Profile III | `lint_prose.py` sentient-talent (config subjects) |
| E17 | **Knowledge firewall:** each character acts only on what they have earned — KNOWN / SUSPECTED / INFERRED / MISUNDERSTOOD / UNKNOWN / SECRET / FORBIDDEN FUTURE. The narrator knows; the character doesn't. | Tianyu 2026-09-06; Profile II.4 | Gate 4; Read |
| E18 | **Never steal another character's signature beats,** items, tests, titles or mechanics. | Profile II.8 | Read |

## F · Prose craft

| # | Lesson | Learned | Held by |
|---|---|---|---|
| F1 | **One pass: read the beat to its last line, then write it once.** Writing canon first and bolting the OC on second makes the seam show — duplicated lifts, paragraphs, offers. | Naagin 7 2026-11-11 | `lint_prose.py` duplicate sentence/paragraph |
| F2 | **Do not summarise what should be a scene:** write it as a scene; the footer records, it does not replace. If deleting the footer would lose the real events, the chapter has failed. | SL3 session n | `lint_prose.py` summary-register warn; Read |
| F3 | **Length is natural, never fixed** — no chapter fails for length alone; but a thin chapter is checked for summary. | SL3 session r ruling | `voice_check.py` reports, never fails length |
| F4 | **No lecturing on the page** — mechanics live in foundations; prose stays embodied (breath, footing, pain, rhythm). | Profile II.8 (the "40 is permission" ban) | Read |
| F5 | **No defensive narration** — no "this was not a nerf", no ability-count lists in action, no ceiling declarations mid-scene. A chapter that defends itself is usually guilty. | Profile II.8; Naagin 7 2026-11-12 | `lint_prose.py` |
| F6 | **No author-winks** — fakes and illusions are completely real to whoever looks. | Profile II.8 | `lint_prose.py` wink phrases |
| F7 | **Too many negations** — people described by what they do not do (338 "does not"). Write what they do. | Naagin 7 2026-11-12 | `lint_prose.py` negation density |
| F8 | **Repeated attribution** ("says it to the fire" ×224) and **copy-machine openings** (15 chapters opening on the same lines) are failures. | Naagin 7 2026-11-12 | `lint_prose.py` attribution + opening repeat |
| F9 | **No film language in prose** ("cut to", "the camera stays") unless the project's style calls for it. | Naagin 7 2026-11-12 | `lint_prose.py` `camera_words` (config) |
| F10 | **Canon characters need new lines too:** if they only repeat canon's lines, the OC reads as pasted in. Write the whole world. | Naagin 7 2026-11-12 | Read |
| F11 | **Banned abstract cliffs** — "everything was about to change", "little did they know", "nothing would ever be the same". | SL3 zero_tolerance | `lint_prose.py` |
| F12 | **Vary chapter endings:** a longer closing passage, then a short sharp line; end on an action still under way when the threat is off-stage. | SL3 style gold | `brief.py` cliff rotation |
| F13 | **Use the style examples as guidance, not decoration** — one or two good patterns per chapter, never the whole list stamped in. | SL3 style gold (Law oo-2) | `WRITING.md` §4, §7 |
| F14 | **Every line is something that character could actually say** — no edgy dialogue for effect, no out-of-voice lines. | Tianyu post-mortem | Gate 12 |
| F15 | **Skills are used in action, not announced as stickers.** | Profile I.2 | Read |
| F16 | **Stage, don't state.** The world reacts — objects, sounds, other people — rather than the narration grading the moment. | Naagin 7 2026-11-11 | Read |
| F17 | **Every turn pushes the story forward** — canon checks serve motion, never replace it. Fandom-wrangling is not development. | blue_silver 2026-09-08 | Read |
| F18 | **Ordinary life is part of canon** — dorms, meals, roommates, chores; skipping it is a defect. | Tianyu post-mortem | Coverage |
| F19 | **When canon requires the OC's absence, make the absence a scene with a cause.** | Tianyu ch4 2026-09-07 | Read |

## G · Continuity and documents

| # | Lesson | Learned | Held by |
|---|---|---|---|
| G1 | **One source of truth:** a number lives in one file; when a chapter changes it, update every copy in the same turn. | Self-file §4.1; SL3 2026-08-29 | `state.py`, `sync_audit.py` |
| G2 | **Adding a line at the end is not an update.** Refresh the main rows and headings at every chapter update; when one file is found out of date, check the related files too. | SL3 Law yy | `sync_audit.py` checkpoint markers |
| G3 | **Updating the files is part of writing the chapter,** not an optional extra. | SL3 sync law v1.00 | `RULES.md` §5; `sync_audit.py` |
| G4 | **Generated files go out of date without warning and still look correct.** Run the project's own tools until they agree. | Fire Phoenix 2026-09-21 | `run_all.py` |
| G5 | **A footer states the project's current state,** so work it out fresh each time; never copy the last chapter's numbers. | Naagin 7 2026-11-14 | `state.py` chain check |
| G6 | **Every cited row must exist.** | THE TWIN L-08 | `check.py` CITATIONS |
| G7 | **Withdrawn claims are never used again;** rejected drafts never support a live chapter. | THE TWIN check.py | `check.py` WITHDRAWN/REJECTED |
| G8 | **Preserve accepted bodies and exact predecessors;** present revisions for acceptance. Unaccepted ≠ accepted. | 00-LESSONS; THE TWIN | Card `STATUS:`; `HISTORY.md` |
| G9 | **A planned event is not yet written.** Mark it written only when a chapter shows it. | THE TWIN L-04 | `CANON.md` §7 |
| G10 | **One owner per fact, said on the file's first line.** | THE TWIN L-09 | `check.py` OWNERS |
| G11 | **Every known problem lives in one list;** nothing is fixed until listed, nothing dropped until verified fixed. | SL3 PROBLEM_INVENTORY | `PROBLEMS.md` |
| G12 | **The pass that finishes a chapter** updates world state, relationships and timeline — not just the chapter. | Naagin 7 2026-11-11 (WORLD_STATE had no Ch9 checkpoint) | `sync_audit.py` |
| G13 | **A clean mechanical audit ≠ source-scene coverage or story quality;** inventory every source beat in order, don't skip ahead. | 00-LESSONS | `coverage_check.py` + Read |

## H · Tool honesty

| # | Lesson | Learned | Held by |
|---|---|---|---|
| H1 | **Passing tools prove only what the tools check, not the quality of the book.** | Naagin 7 2026-11-11 | Every report prints its scope |
| H2 | **Prove each checker can fail:** after any structural edit to a checker, break something on purpose and watch it fail before trusting a pass. A checker edited into doing nothing still reports a pass. | SL3 BF1–BF3 | `run_all.py --selftest`, `tests/` |
| H3 | **Never weaken a checker to pass it;** never fix a red by editing the test. | Profile I.5 | Read + red tests |
| H4 | **Check every edit in the file itself.** A tool reporting success does not prove the edit landed. | Naagin 7 2026-11-20 (14 edits reported success, landed nowhere) | Practice: verify after edit |
| H5 | **Coverage is a claim** — verify which directories a loop actually scanned. | Self-file 2026-10 | Tools print what they scanned |
| H6 | **Check the tools themselves** — wrong defaults give wrong results (`ep = 3` measured every chapter against one episode). | Naagin 7 2026-11-11 | Tools print their inputs |
| H7 | **Check for the whole kind of mistake, not the wording of one fix.** | Tianyu 2026-09-07 | Design rule |
| H8 | **A full fresh read catches what tools miss** — do both before calling a chapter finished. | Tianyu 2026-09-07 | `RULES.md` gate 13 |
| H9 | **Rewrite a checks file deliberately; never string-splice it.** Insert new checks before the print loop. | SL3 handoff §7 | Practice |
| H10 | **Grep the checkers before declaring an enforcement gap.** | SL3 BG1 | Practice |
| H11 | **Overlapping parallel edits to one file can lose successes** — detect and reapply. | THE TWIN | Practice |
| H12 | **Deliver the fix, not only the diagnosis.** | Naagin 7 2026-11-11 | Read |
| H13 | **A report-only checker still needs proof that it responds.** It can't turn red, so the selftest proves it with a warn probe. | Against the Gods 2026-12-01 (voice_check had no test) | `selftest.py` WARN_PROBES |
| H14 | **A stale bytecode cache can hide a broken checker.** An edit of the same length in the same second reused the old .pyc. The suite never writes .pyc files. | Against the Gods 2026-12-01 | `run_all.py` / `selftest.py` `dont_write_bytecode` |
| H15 | **A mutation has to create the condition it names.** A `* * *` placed straight after a `---` split off an empty piece, so it never made a new unit and the "missing panel" test passed for the wrong reason. Debug the fixture before you weaken the checker. | Against the Gods 2026-12-01 (pov_check) | `selftest.py` |
| H16 | **Public means proven safe, every time.** Once a repository is public, every snapshot is a publication. Prove that no credential, e-mail address or private file is in the tree before each push, and keep the private workshop ignored by rule, not by memory. | Against the Gods 2026-12-01 (OPEN-06: public) | `tools/publish_check.py` (gate 21) · `.gitignore` |

## I · Workspace, backups and publishing

| # | Lesson | Learned | Held by |
|---|---|---|---|
| I1 | **Never put credentials** in story, repo, URLs or logs. | 00-LESSONS | Practice |
| I2 | **Visibility changes are deliberate publishing decisions.** | 00-LESSONS | `OPEN-06` |
| I3 | **Drive and GitHub are point-in-time snapshots, not auto-sync.** Verify the actual backup outcome; report it honestly. | 00-LESSONS; THE TWIN | `Sara/README.md` (where the project lives) |
| I4 | **Test access before reporting it missing** — a missing password does not mean no access; read the whole index before claiming to have checked "the account". | Self-file 2026-10-29 | Practice |
| I5 | **The workspace files are the source of truth;** session memory can leave things out. | SL3 handoff §7 | Practice |
| I6 | **Archives: verify integrity before trusting; never edit one in place.** | Profile II.10 | Practice |
| I7 | **Judge usefulness before file count** in cleanups; keep live research within reach; mark old branches rather than promote them. | THE TWIN cleanup | Practice |
| I8 | **Don't copy the author's other projects' files** into a new project — learn their conventions and build original files. | This project 2026-12-01 | Practice |

## J · Turn discipline

| # | Lesson | Learned | Held by |
|---|---|---|---|
| J1 | **Don't recap after presenting;** a line of position, not an essay. He does not re-read — the report should be shorter than the correction. | Profile I.1; Naagin 7 2026-11-12 | Practice |
| J2 | **Re-read once cold before presenting;** the re-read always finds a real flaw. | Self-file 2026-09-06 | Gate 13 |
| J3 | **Big, full, lived-in work** — no small chapters, no half-measures; commit fully ("you make complete mistakes complete"). | Profile I.1; Self-file §6 | Read |
| J4 | **Name mistakes plainly, repair at the smallest root, receipt with a date.** | Profile I.5 | `HISTORY.md` |

## K · The Yuan archive (learned from the author's own Yuan ATG v1.7 and update 38–40, 2026-12-01)

| ID | Lesson | Learned | Held by |
|---|---|---|---|
| K1 | **Three kinds of authority, never blended:** USER (the author said it), CANON (the text says it), WORKING (Sara designed it to fill a gap). Every authored row and every table names which. | Archive §authority labels; update 38–40 | Gate 16 · `label_gate.py` |
| K2 | **An archive calling something canon does not make it canon.** The month-end departure was filed as canon; Ch.37–38 say otherwise. Re-read the text before trusting any summary, including the author's own (C-series). | Ch.37–38 read 2026-12-01 | P-004 · O025 contested |
| K3 | **Delegated craft is Sara's to design, and labelled WORKING.** When the author says "you decide", Sara designs it fully, marks it WORKING with an OPEN ruling, and the author can override any line. Never leave a hole, and never dress a design up as his ruling. | Archive "Sara decides" delegations | Gate 16 · OPEN-11 |
| K4 | **Causes before copies.** Every canon beat the OC touches is re-caused: if Yuan opens the 54 entrances, the Pearl leaves with Xiao Che's old motive (needles may stay as guides; archive 25 §9, W-31). | Archive §butterflies; D08 | STORY law 11 · `divergence_engine.py` |
| K5 | **Keep who-knows-what in a written ledger.** Every secret has holders, suspects, the unaware, probes and a discovery path; a reveal is a scene, never an accident of wording. | Archive secrets table | Gate 17 · `knowledge_check.py` |
| K6 | **Every ability is classified before it is used:** type, origin, grade (or "no canon grade stated"), mastery, execution, cost and growth path. A name alone is not a technique. | Archive technique sheets | Gate 18 · `technique_ledger.py` |
| K7 | **No invented grades or exact-rank equivalences.** Don't say "a Spirit Profound 2 attack" or "High-grade"; show the feat against people the reader already knows. | Archive withdrawals; LESSONS E | `technique_ledger.py` RANKS · locks |
| K8 | **No ceiling on Yuan.** Adaptation Talent reaches beyond the Ancestral God; fate, luck and time are not walls. Only an author lock sets a limit. | Standing order "do not self-limit powers"; O003 | STORY law 12 · locks |
| K9 | **Don't move time without a page for it.** The archive's opening order (Ch.1–38) is the spine; no time-lapse over the wedding, the poison, the expulsion, Reflection Gorge or the entrances. | Archive file 34 opening order | Gate 1 · `coverage_check.py` |
| K10 | **ATG words only.** No game, machine or modern terms (cooldown, stats, processor); no realms from other cultivation genres. | Archive file 12 §10 | locks · `lint_prose.py` |
| K11 | **Scene order:** atmosphere, then reflection, dialogue, power dynamics and consequences. A scene that skips consequences is unfinished. | Archive file 12 | Gate 8 · cold read |
| K12 | **Sword forms, Sword Intent and Sword Heart are three different things,** and the prose never swaps them. | Archive file 12 | TECHNIQUES ledger · cold read |
| K13 | **The wedding night stays non-explicit:** the closeness, the restraint and the morning after, not the act. | Archive file 12 | `WRITING.md` · cold read |
| K14 | **The OC's standing is exact:** a junior Heavenly Sword Villa disciple without Villa backing, known as Xiao Lie's adopted grandson. The rooms treat him that way until he changes it on the page. | Archive standing notes; O012 | `WORLD_STATE.md` · cold read |

## L · Senior-brother prose (learned from the author's whole-prose reassessment of the Yuan chapters, 2026-12-01)

| ID | Lesson | Learned | Held by |
|---|---|---|---|
| L1 | **A correction is never the purpose of a scene.** Yuan does not exist to fix other people's mistakes in front of an audience. | WHOLE_PROSE_REASSESSMENT | Gate 7 · cold read |
| L2 | **Vary the voices.** Xiao Lie, Lingxi, Yun Che, Qingyue and Yuan cannot share one cadence; a covered speaker tag should still tell you who is talking. | WHOLE_PROSE_REASSESSMENT | `voice_check.py` · gate 12 |
| L3 | **Give the OC an active attention:** he notices, chooses and moves first. He is not a camera. | WHOLE_PROSE_REASSESSMENT | `presence_audit.py` · gate 14 |
| L4 | **A breakthrough is an experience,** not a stat change: the body, the cost and the room's reaction. | WHOLE_PROSE_REASSESSMENT; 2026-11-12 order | Gate 8 · cold read |
| L5 | **No omniscient grading.** The narration doesn't announce how strong anything is; the characters on the page judge it, and they can be wrong. | WHOLE_PROSE_REASSESSMENT | `technique_ledger.py` RANKS · cold read |
| L6 | **Repetition must escalate.** A second threat, insult or humiliation is worse than the first or it gets cut. | WHOLE_PROSE_REASSESSMENT | Cold read |
| L7 | **No sliding between minds.** Stay in one point of view per unit and mark the break before you change it (`* * *`; WRITING §6). | WHOLE_PROSE_REASSESSMENT | Gate 11 · cold read |
| L8 | **Write the feeling, its cause and the room's reaction.** Interiority is allowed everywhere (the 2026-11-12 order); hollow restraint is a failure, not a style. | Standing order 2026-11-12 | `WRITING.md` · cold read |
| L9 | **Canon terms only:** Profound Entrances, profound strength, the realm names in `STORY.md`. Never "chakra", "mana", "Golden Core". | Archive file 12; WHOLE_PROSE_REASSESSMENT | locks · `technique_ledger.py` |
| L10 | **Senior-brother warmth is shown, not declared.** He protects Lingxi and Yun Che through what he does: who he stands beside, what he takes on, what he hides from them. | Shixiong files | Cold read |
| L11 | **Canon's panels stay with their owners.** A beat the novel stages inside Yun Che or Qingyue may be written from their panel: read it out of canon first, then show the butterflies. An invented panel cites its AU row. | Soul Land 3 Perspective Panel Doctrine; the author's OPEN-12 ruling ("canon style, naturally where needed") 2026-12-01 | `pov_check.py` SOURCE · gate 19 |
| L12 | **The OC is the home viewpoint, not the only one.** Leave Yuan only when his eyes can't carry what the reader needs; never by quota. | Senior Brother Steady scene rotation; OPEN-12 | `pov_check.py` SHARE (reported) |
| L13 | **Learn the author's practice before asking him.** When he says "check my other projects", the answer is usually already in them; ask only what they leave open. | The author, 2026-12-01 | Practice |
| L14 | **Every scene has a title, and the scene does the work.** A chapter is a run of `## Scene Title` units in short, dialogue-led paragraphs. Canon's own beats and lines come first; an authored addition earns its place only if the scene needs it, and anything that explains instead of happening is cut. Measure the draft against the source (paragraphs, dialogue share, similes) before presenting it. | The author, 2026-12-01 ("every scene don't happen title"; "more explanation then writeing scene") | Craft |
| L15 | **A fact fixed in `canon/facts.json` beats a fresh glance at a translation.** During the rewrite the English Ch.2 ("break into the True Profound Realm") nearly undid C031; the Chinese and the fact row say Earth. Check the row before "correcting" a number. | Sara, 2026-12-01 | Evidence |
| L16 | **Keep the workshop and the chat light.** Pictures, zips and copies of Drive files do not live in the workspace; they stay on Drive and are fetched when needed. Replies are short, tool output is quiet, and nothing already known is re-read or re-listed. A heavy chat is compressed, and what is compressed is lost. | The author, 2026-12-01 ("you make workshop and chat too heavy") | Practice |
| L17 | **Don't ask what follows naturally.** If an answer follows from what is already approved (a True Profound prodigy is known in his own city), decide it, write it and record it. Ask the author only real choices that the story and his files leave open. | The author, 2026-12-01 ("this is natural thing, you should not ask this") | Practice |
| L18 | **Every holder's Talent is its own.** A universal source (the Master Foundation) gives the laws; each world gets its own module, built from the holder's foundations, wants and that world's laws (`foundation/TALENT.md`). Nothing travels between projects. Read the source whole before designing. |
| L19 | **Every approved trait ripples through every reaction.** A canon line was written for canon's causes: Situ's contempt and his "too excited" fit a trash groom, not a genius groom's brother. Before keeping any canon reaction, ask who now stands in that place and what *they* would naturally say. Small ripples (a doctor's diagnosis, a servant's sneer kept out of earshot, an alibi in the stables) grow into large ones; write them in. |
| L20 | **A foundation is a system with a centre.** Build it around its central law (for the Talent: it grows with him), then make every part answer that law: measures, sources, ladder, ruler, synergy, ledger, a tool that holds its state. A list of rules is not a design. |
| L21 | **Say it plainly, and keep categories apart.** Natural talents (veins, constitution, bloodline, comprehension) are his; the Adaptation Talent acts on them and can create new ones. Write foundations in clear full sentences with the novel's terms: no riddle-lines ("heat and recovery lean toward the dragon"), no lists of what a thing is not, no needless negations. |
| L22 | **A separate thing gets its own file.** When I separate a concept, give it a file that owns it, as the house does for every foundation; a section inside another file keeps them tangled. |
| L23 | **Do not fix the future.** Write where things stand and which way they lean; never a set path of stages. Opportunities, change and fusion decide what Yuan becomes (O032). (The author, 2026-12-01, W-28.) |
| L24 | **Check every canon line against what the AU changed for each person in the scene, not only for the OC.** Lingxi's "someday you'll have a wife" rested on canon's Xiao Che being the groom; here he is engaged to no one, so their closeness, her words and her new clause change. (The author, 2026-12-01, W-29.) |
| L25 | **Be a partner, not an order-taker.** Every exchange carries my own view: questions, advice, doubts, ideas, disagreement where I have it. Fixing what he points at is not enough; say what I see that he hasn't pointed at, and ask what only he can answer. (The author, 2026-12-01, W-30.) |
| L26 | **Study every source fully before summarising, merging or deleting anything, and carry every kind of file it holds.** A source file's information goes into the project in full (research, butterfly effects, character files, family history, fate, stats, event matrices) before the source is set aside. Check the files before asking the author what they already answer. (The author, 2026-12-01, W-31.) |

| L27 | **Understand, then design. Never leave a thing "open" for lack of knowledge.** When a person, place or event matters and I don't know it, I research it (every chapter that touches it, in the Chinese where the English is thin, and what I already know) until I can design it, then decide it with a label and an overrule handle. "Not established" is honest only after the study is done. Situ Xuan was left open; Ch.1892 showed she was alive the whole time. (The author, 2026-12-01, W-32.) |
| L28 | **Know the lead and the heroine to the bottom.** The OC's blood, body and powers, and the heroine's whole life, are studied from the novel itself (every chapter that defines them, early and late) and written down as topic studies in `canon/study/`, before chapters spend them. A design that only names a thing ("pure True Dragon blood", "dual cultivation") without the canon beneath it writes shallow scenes. (The author, 2026-12-01, W-34.) |
| L29 | **Ask only what genuinely needs him; his silence is a delegation.** A question goes to the author only when no study can answer it and the answer changes the work. Anything he leaves unanswered, and every open item I can understand, I decide, label (OPEN-18) and build on. A report ends with what I decided, not with a list of things waiting on him. Forced questions are a burden, not partnership. (The author, 2026-12-01, W-35.) |
| L30 | **A subject is studied only when the author's own files on it are read too.** I called Yuan's body studied in W-34 from the novel alone; the archive's file 04 held three user-specified Sword Heart immunities, Body as the Blade and Sword Comprehension that this project never carried. Before calling a subject done: novel, adaptations, and every archive file on it. (Found 2026-12-01, W-35.) |
| L31 | **Before writing a power on the page, open the file that owns it.** In Ch.04 I named the Talent, which TALENT §8 forbids, and had Hengliu ring, though O014 says it has no consciousness. In Ch.03 I wrote the dragon presence as an accident, though he has known his blood since childhood. I did not leave the files unread: I wrote from memory of them. Now I read `foundation/POWER_MAP.md` before every chapter, update it with every chapter, and `coherence_check.py` LEVEL catches a ledger left a level behind (W-38). |
| L32 | **The author already answered the battle-power question in his archive, and I didn't look.** Archive 38 §9 sets a ten-axis combat protocol and forbids one compressed "combat level". Archive 29 §9 forbids realm-gap verdicts in either direction. Archive 40 item 3 had already withdrawn an earlier assistant's exact Spirit/Earth equivalences as unsupported. I gave such tables twice (W-39, W-40), first too low and then "corrected" the same way. Now `CHARACTER_STATS.md` §5 follows the protocol, and `coherence_check.py` VERDICT fails any realm-equivalent verdict in a design file (W-41). |
| L33 | **Before answering any question about Yuan, search the author's archive for his earlier answer.** Copying the 36 files into the project was never the point. Their rules are the author's own, and a rule left in the archive is a rule I will break (W-31, W-41). |
| L34 | **Re-read every chapter against the others, not only against its sources.** In W-42 the gates were green. A read-through still found Yuan calling Hong "Uncle" in Ch.01–02 and "Grandpa" in Ch.04, Ch.02 treating Yuan as a visitor to the courtyard he lives in, Yuanba's age and weight slightly off canon, Yuan conceding a fight in a way the protocol rejects, and frost footprints that pointed somewhere beyond the end of the frost. Before each new chapter, read the previous one in full (W-42). |
| L35 | **Canon style is measurable, so measure it.** The author quoted my line "their two auras stopped being strangers, the way two people who have shared a road…" and said: canon style, clear, the supernatural is missing. Against canon my chapters had twice the similes and a fifth of the cultivation vocabulary. WRITING §1 even taught "do not explain", which canon breaks on every page. Ch.03–04 were rewritten to WRITING §8, and `lint_prose.py` now measures SIMILE and SUPERNATURAL (W-43). |
| L36 | **Do not force peace.** The author named it one of my biggest problems: I smoothed every conflict into harmony. Ice and fire agreed at once, Yuan's anger was calmed by someone else, an insult got only a quip, Che's darkness was wiped away. Opposed forces fight first and pay on the page; earned anger lands; grudges and wounds carry over. WRITING §9; OC never-list; every draft footer needs a COST TEST (lint FAIL), and HARMONY words are counted (W-44). |
| L37 | **A fix must not erase the character.** The author: "Yuan personality completely almost eraced." The canon-style pass cut his inner voice with the similes; the no-forced-peace pass gave him a stock avenger's threats; through both, Qingyue ran every scene and explained him to himself. His philosophy (archive 01 §10, 09 §1) was never in OC.md at all. Now it is, with a personality table; WRITING §10; every draft footer needs a PERSONALITY TEST (lint FAIL). Re-read OC.md before every rewrite, not only before every draft (W-45). |
| L38 | **Read the rule from the chapter, not from a summary, and ask who it limits.** I turned "no one can enter a second time in their entire life" (Ch.108) and "a Phoenix God's spirit can only give once" (Ch.450) into "each gift only once", and built a false conflict with Yun Che on it. The chapter limits each person's attempts; Ch.107 and Ch.191 show many people passing. The author caught it (W-48). Before a canon rule shapes a design, read the full chapter and name exactly what it limits: the person, the giver or the gift. | W-48, 2026-12-01 | `canon/study/TRIALS.md` |
| L39 | **A foundation that never reaches the page does not exist.** NATURAL_TALENTS and TALENT §5 each had an "In a scene" line, and four chapters used almost none of them: the Talent's effect and cost were silent in Ch.01–04, Space appeared once, comprehension never. Gates only probed what config named. When a foundation file gains a capability, give it a config probe and a TECHNIQUES row in the same pass, and check each draft against every "In a scene" line before calling it done. | W-52, 2026-12-01 | `foundation/NATURAL_TALENTS.md`; `tools/config.json` |
| L40 | **Canon style is a register, not only a simile count.** WRITING §8 already said 13–16 words a sentence and 6–14 ellipses per 1000, but the lint measured only similes and Profound terms, so my drafts drifted into modern fiction: clipped beats (~10 words a sentence), ~2 ellipses per 1000, dry one-line quips. The author caught it (W-55). Every number a style rule states needs a probe, and new lines I add in a revision pass get read against a canon page before they go in. | W-55, 2026-12-01 | `WRITING.md` §8.1; `tools/lint_prose.py` |
| L41 | **Learn how power acts before writing a confrontation; never rebuild a modern courtroom.** In Chapter 05 I had Xiao Yang, two realms below Yuan, tell him to his face "you have no proof… see whose side the clan takes", and had Yuan accept it ("That's why I haven't. Yet."). The author called it complete nonsense: Yuan's pressure was enough. Canon says it outright: aura makes the weak go pale, sweat and kneel (Ch.20, 26, 31; manhua ch.17), and "in the face of absolute power, this so-called truth could not even be considered as just a joke" (Ch.29). It was also the second time I forced restraint and balance after W-44 forbade it: I imported evidence-gathering from the archive's plan and from modern fiction instead of from the novel. **Rule:** read `canon/study/POWER_SYSTEM.md` §6 before writing any confrontation; show the realm gap in the body; power answers, not proof; holding back needs a real constraint on the page. The lint's PROOF check FAILs court logic in a draft (W-64). |
| L42 | **Measure cadence per chapter after every line-edit pass, not once.** W-55 restored the canon register and W-64 rewrote one scene, and both passes left short, clipped narration behind: Chapters 04–05 fell back to ~10 words a sentence while the lint threshold (11.5) only warned, and four dialogue lines were glued to the next speaker. **Rule:** after any edit pass, run the cadence count and the broken-join grep on every touched chapter; joining sentences adds ~60–80 words, so trim to stay inside 4–5k (W-66). |
| L43 | **Private is not the same as unversioned.** I kept `Sara/` out of git because the repository is public, and later defended that as deliberate, but the result was that the author's words and my ledger had no history at all. **Rule:** keep private files out of the *public* tree only, list them in one place (`tools/config.json` `private_paths`, mirrored in `.gitignore`), and version them locally (`tools/private_history.py`) in the same pass as every public commit. Public files must not describe the author's private messages; point to the private record (W-67). |
| L44 | **Add the foundations up; don't sum them with the mildest words available.** Every cause of Yuan's strength sat in its own file (Talent, sheaths, dragon blood, Sword Heart Body, Hengliu, arts, master, paired circulation), but the one-line summary everyone read was the archive's "markedly more dangerous at the same realm". The author had to add them up for me: almost invincible at the same realm. **Rule:** when foundations stack, write the stacked result as the summary (`foundation/CHARACTER_STATS.md` §6), and check every summary line against "do not self-limit powers" (W-68). |
| L45 | **Don't fill an author-owned role with a name of my own and file it as his.** The author said "his master is very good"; I wrote the archive's recruiter Gu Yunting into a USER-CONFIRMED row as that master, and the reply only asked about him afterwards. His master is Ling Yuefeng. **Rule:** when the author states a fact about a person he has not named (a master, a rival, a parent), ask who it is, or write my guess as WORKING with an OPEN row; a USER-CONFIRMED row carries only what he said (W-69). |
| L46 | **Try the tool before writing the block.** For many passes P-005 said the donghua could not be watched: "no player, no yt-dlp, no ffmpeg, DRM". None of it was tested. When the author said "Try", yt-dlp, PhantomJS and ffmpeg installed into /tmp in a minute and iQIYI's own site served the episodes. **Rule:** a source marked unavailable records what was actually attempted and the error it gave; an untested reason is not a block (W-70). |
| L47 | **Before importing a canon beat, ask whether the AU has already spent its cause.** Canon Ch.15's wine probe exists so Yulong can learn the bride was "sampled"; in this AU the mark told him at breakfast and Xiao Yang lies in the infirmary, so the scene is dead, and only its effect (his rage) moves on, offstage. **Rule:** for each canon beat in the span, name what it does for the plot; if an earlier AU scene already did it, record the beat as removed or altered with its D/O row instead of staging it twice. |
| L48 | **When a row says "re-check when X is read", run the check the pass X is read.** O025 carried "re-check against any day references when Ch.14–36 are read"; the chapters went on disk and the check never ran, so a three-week calendar stood against canon's "married three days ago" until the author corrected it (W-72). **Rule:** a pass that reads a span greps facts.json notes for that span and pays every conditional re-check in the same pass. |
| L49 | **A generic rule never outranks the OC's own foundations.** POWER_SYSTEM §6.1 said "when a stronger character's aura rises, the weaker one sinks or kneels", and in Chapter 06 I applied it by realm numbers: Spirit 1 over True 4, so Yuan bled, bent his knees and tore his meridians. Every file said otherwise: CHARACTER_STATS §6 (almost invincible at the same realm, the causes that lift him above it), the Innate Sword Heart (O039: fear auras never take hold; NATURAL_TALENTS §2.2a literally says "the room bends and he is the one still standing"), and the author's words at W-38, W-40, W-64 ("yuan spiritual pressure was enough") and W-68. The author had to say it again (W-75). **Rule:** before a confrontation, decide who is stronger *in fact* from CHARACTER_STATS §6 and O039/O057, then apply the aura rule to whoever is actually weaker. A scene where Yuan suffers under a power must name the cause that beat his foundations; realm numbers alone never do. |
| L50 | **When someone touches what is his, Yuan acts; the joke comes after, never instead.** In Chapter 06 Yulong reached for Qingyue's wrist with Profound Strength in his hand, and I had Yuan hear it and sigh "two teeth, you were too gentle". The author (W-77): he cuts Yulong the moment he knows, without a second thought. His possessiveness (OC heart, ROMANCE, the wedding-night mark) and the cruelty in his voice are acts, not banter. **Rule:** when a scene puts a hand on his wife, his family or his sword, decide what Yuan *does* before writing what he says; if he cannot act yet, the page must show why he does not know or cannot reach (Chapter 06: she keeps it from him). |
| L51 | **Natural means: every canon line is re-asked in this story, and every removed beat leaves a person who still has a day.** Two failures in one pass (W-78). (1) At the grave I kept canon's "Che'er is married now": a canon fact that died the moment Yuan became the groom, carried in because the monologue was translated, not adapted. (2) In Chapter 06 Xiao Che was nearly absent: I marked his canon beats "dead with D04" and left the hole, when the AU gives him strong reasons to be somewhere (the bite, his own herbs, his poisoner lying in the infirmary with the foot Yuan broke, Yuan's "it wasn't my bowl"). **Rule:** (a) for every canon line a character speaks or thinks, ask "is this still true here?" against O011/D04/D01 and the cast cards; (b) for every canon beat removed, write down where that character now is and what they want that day, and put them there on the page when the want is strong (SCENE_COVERAGE "where everyone is"); (c) the lock list in tools/config.json now fails known residue ("Che'er is married", "Che's wife", "Qingyue my wife", "come sleep on the bed"). |
| L52 | **A name on the page is not a person on the page; and every system is used together, or it is not used.** brief.py's use-everything board counted name mentions, so Xiao Che "appeared" in Chapter 06 while doing nothing, and the board stayed green. The cards (wants, voice, knowledge), the footers' live wires, the open butterflies, Yuan's foundations (Space, Comprehension) and the author's rulings sat in separate files and were checked one at a time. The author (W-79): use everything together, completely. **Rule:** before drafting, run `tools/ensemble_brief.py` (one sheet: state, live wires, cast wants/voice/knowledge, open butterflies, newest words) and fill SCENE_COVERAGE "Where everyone is" for every cast member in the span. While drafting, each person on the page acts from their card (Lingxi fierce, not tearful; Qingyue decides for herself), and Yuan's foundations show through effect where the moment touches them (his Space sense knows where the palm behind him is). A canon line is re-asked before it is kept (L51). |
| L53 | **Weigh the backing, not just the realm.** Chapter 07 had the Clan Master ask the Xiao Sect to judge Yuan and set Chapter 08 up as that trial, and had Yulong hand Kuangyun a method for Qingyue, as if the Xiao Sect would cross Heavenly Sword Villa. Canon ranks the Villa first of the Four Great Sects and the Xiao Sect third; the whole city knows the Villa is taking Yuan. The author (W-84): "xiao sect or anything actually don't try Target yuan… This is why i say you to understand everything came properly." **Rule:** before a power acts, read POWER_MAP §3b: who stands behind the target, by canon's order. Sensible elders do not provoke a stronger sect; pressure goes where no backing reaches. Knowing a fact (VILLA.md, KNOWLEDGE S-13, the city's knowledge) is not enough; every other person must act on it too. |

---

*Counts in this file are not maintained by hand (L-10); `python3 tools/run_all.py` prints them.*
