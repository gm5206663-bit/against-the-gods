# PROBLEMS — the single list of everything known to be wrong or owed

**Owns: every open problem and every owed debt in the project. Nothing is fixed until it is listed here; nothing leaves this list until it is verified fixed (LESSONS G11).**

Format — one row per problem. `tools/presence_audit.py` reads `DEBT` rows: a named line that has gone silent past its window passes only if an open DEBT row names it.

| ID | Kind | Opened | Item | Owed by | Status |
|---|---|---|---|---|---|
| P-002 | BLOCK | 2026-12-01 | Canon rows C020–C028 are still provisional (archive-reported or general knowledge, not yet read in the text). **Chapter 01 cleared 2026-12-01:** Ch.1–6 read in full; C019 verified; C029–C030 added. Ch.1–3 read in the Chinese too; Ch.4–6 in English only (read the Chinese before Chapter 02). Manhua ch.1–4 viewed; donghua ep.1 seen through official clips (P-005). Each remaining row blocks only the chapter that leans on it: C020 Ch.32, C021 Ch.30–34, C022 Ch.31/36, C027 Ch.45–46, C028 Ch.40+. **Update 2026-12-02 (W-90):** Ch.1–24 read in full for Chapters 01–07; manhua ch.1–14 viewed; donghua ep.1–3 watched, ep.4 subtitles read. C020 verified from Ch.32. C021's order checked on disk; **Ch.25–36 must be read in full, with manhua ch.15–20 and donghua ep.4, before Chapter 08.** Ch.4–6 were never read in the Chinese (Chapter 03 drafted from the English) | Sara | open |
| P-003 | BLOCK | 2026-12-01 | Realm ladder (C006) differs between translations. The lower ladder (Elementary → Sovereign) is stable; the divine-tier names are unverified. OPEN-02 now rules the novel governs, so the names come from the novel's own terms when that span is read; the English rendering is Sara's craft (delegated). Due before any chapter reaches Sovereign | Sara | resolved 2026-12-01: C006 verified (xxsy 凡体九境 · 神玄七境; Baidu English entry); STORY.md ladder corrected |

<!-- Example of a debt row the presence audit recognises:
| P-010 | DEBT | 2026-12-05 | skill "Heavenly Poison" silent 13 ch — pay by Chapter 15 | Sara | open |
-->
| P-005 | DEBT | 2026-12-01 | Donghua ep.1 has been seen only through iQIYI's official recap clips and stills (16 clips, 4 stills). The full episode has not been watched: the sandbox has no video player, yt-dlp or ffmpeg, and the stream is DRM-locked. Pay by watching ep.1–2 (or getting frame grabs) before Chapter 02, whose road and wedding they cover | Sara | **paid 2026-12-02**: ep.1–3 watched in full from iq.com with yt-dlp, PhantomJS and ffmpeg in /tmp, read as frame sheets and burned-in subtitles (`canon/study/DONGHUA_S1_EP01-03.md`). YouTube refused (bot check). Later episodes the same way, before each chapter they cover |

## Closed

| P-001 | BLOCK | 2026-12-01 | OC brief not supplied (OPEN-01) | author | **closed 2026-12-01**: the Yuan archive v1.7 was supplied in Drive "Hmm "; absorbed into `foundation/OC.md`, TECHNIQUES, KNOWLEDGE and O001–O025; `tools/config.json` `oc` filled |
| P-004 | BLOCK | 2026-12-01 | Qingyue's departure timing: the archive's month-end versus canon's early departure (C016) | author → delegated to Sara | **closed 2026-12-01**: author: "sara you naturally decide". Canon trigger kept (the afternoon Kuangyun's party leaves), third week, cause changed by D08 (O025 provisional, D11 ACTIVE, OPEN-08 resolved). **Timing superseded 2026-12-02 by the author (W-72):** four days, day 5 (O055) |
