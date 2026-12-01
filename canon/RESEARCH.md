# RESEARCH — what has been read, what is owed, and the reading plan

**Owns: the research findings, source limits, the reading plan, and corrected deductions with their consequences for the serial.**

---

## 1 · What has actually been examined

| Material | Witness | Extent (as of 2026-12-01) | What it established |
|---|---|---|---|
| *Ni Tian Xie Shen*, Ch.37 | W-01 | read, verified | the 54 entrances and natural counts (C010, C011); the tablet and Yun Che's vow (C017, C018) |
| *Ni Tian Xie Shen*, Ch.38 | W-01 | read, verified | Chu Yueli at Sky 7 (C012); the needles (C013); the Villa's suppression (C014); Yuanba (C015); the departure (C016) |
| *Ni Tian Xie Shen*, Ch.214 | W-01 | read, verified | Qingyue's true cultivation at the marriage (C009) |
| *Ni Tian Xie Shen*, Ch.1–36 | W-01 | **owed** | the wedding morning, Frozen Cloud, the Xiao Sect, the expulsion: read span by span before the chapters that use them (P-002) |
| Realm charts | W-02 | consulted | the ladder (C006, provisional); divine-tier names are P-003 |
| Synopsis / wiki | W-03 | consulted | beat order (C019–C024, provisional until read on the page) |
| Manhua | W-04 | **ch.1–4 viewed** | read with each novel span (OPEN-02) |
| Donghua | W-05 | **ep.1 clips viewed** | full episode owed (P-005); read with each novel span (OPEN-02) |
| The author's Yuan archive v1.7 | W-07 | read in full | the OC and the AU (O001–O026); `canon/SOURCE_ARCHIVE.md` |

## 2 · Source limits (declare, don't hide)

- The later arcs (God Realm, Abyss) are referenced only as Yuan's eventual scope. Arc 1 is canon Ch.1–38 (OPEN-07); see `foundation/ARC_01.md`.
- A provisional row (C019–C028) may be planned around but is re-read on the page before a chapter spends it.
- Adaptation staging is used freely where it agrees with the novel; contradictions go to `CANON.md` §3 (OPEN-02).
- No named calendar: relative time (OPEN-03).
- Some novel chapters are reachable only through translations (class T). Wording from a translation is never quoted as the original; Sara writes her own sentences (12-gram copy guard, `tools/lint_prose.py`).

## 3 · The reading plan (one span ahead of the writing)

Each chapter's source span is read before the chapter is drafted, never after. For each span:

1. **Read the novel chapters in order** (W-01). Note every beat, who is present, who knows what, and each line that matters.
2. **Read the manhua and donghua for the same span** (W-04, W-05). Note faces, costume, rooms, light, blocking and gestures the chapter can use, and every point where they contradict the novel.
3. **Rows:** promote provisional rows that the text confirms to verified, add new C### rows, and add contests to `CANON.md` §3.
4. **Coverage:** write `canon/SCENE_COVERAGE_NNN.md`, beat by beat: retained, altered (with the D## that bends it), or deferred.
5. **Butterflies:** apply the AU (`foundation/ADAPTATION_LOG.md`) and record each beat's panel (`WRITING.md` §6).
6. Run `python3 tools/run_all.py`.

| Next | Span | For |
|---|---|---|
| 1 | Ch.1–6 (the poison and the wedding) | Chapter 01, the wedding morning |
| 2 | Ch.7–13 (Frozen Cloud) | the chapters after the wedding |
| 3 | Ch.14–36 | the rest of arc 1; re-check the day count behind O025 |

## 4 · Provenance correction discipline

Earlier claims from summaries need checking against the source (LESSONS A-series). Two copies of one text count as one source. Provisional means read through a secondary witness, not verified on the page. Keep the source and continuity attached to every claim. When a reading overturns a row, strike it in place with the date (`CANON.md` §7).
