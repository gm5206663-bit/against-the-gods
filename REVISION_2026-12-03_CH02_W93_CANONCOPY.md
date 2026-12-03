# Revision: Chapter 02, one narration line after the W-70 acceptance (W-93)

**Owns: the record of the one change made to the accepted `chapters/Chapter_02.md` in W-93.**

**Status:** **awaiting the author's re-acceptance.** The W-70 text is kept in git at commit `da74b3e`; the old line can be put back on his word.
**Body sha256 (first 12) after the change:** `616da9112096`.

**How it was found:** the W-93 audit of `tools/`. The CANON COPY check in `tools/lint_prose.py` (C14, the 12-word rule) read canon text only from `canon/text/`, a folder that never existed. So the check sat idle from Chapter 01 onward and printed PASS. Pointed at the novel text already on disk (`Sara/study/novel/en/`), it found one copied narration line, in Chapter 02 only.

| Was | Now | Why |
|---|---|---|
| Xiao Che put his hand on the door, but did not push it open. Without turning around, he said softly: | Xiao Che's palm was already against the door, and there it stayed. He did not turn around, and his voice was soft: | The old line repeats canon Ch.3's narration word for word over 14 words: "Xiao Che put his hand on the door but did not push it open". C14 forbids that in narration. Che's quoted speech is canon dialogue and stays as it is. |

No beat, scene, panel holder or canon fact changed. Chapters 01 and 03–07 have no 12-word runs in common with the canon text.
