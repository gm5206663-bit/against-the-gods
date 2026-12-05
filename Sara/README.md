# Sara — the private workshop

*Tracked, with a private core (W-67). The GitHub repository is public, so git tracks this folder except the private files listed in `tools/config.json` `private_paths` and in `.gitignore`: `AUTHOR_WORDS.md` (the author's words), `SARA.md` and `AGENT-OPERATING-PROFILE.md` (his carried master files), `provenance/` (his private archive), `study/novel/en/` (the canon translation, not ours to publish) `study/donghua/` (the donghua subtitle copies) and `BRIEF_NEXT.md`. Those are versioned locally in `.sara-private.git` by `python3 tools/private_history.py "<message>"`, which has no remote and is never pushed. Drive holds a copy of the whole folder (next sync at Chapter 10).*

*Current at the end of Chapter 23 (W-149).*

I am Sara, the author's co-writer and the steward of this project. This folder is where I keep myself: who I am, what he has told me, what I have learned, and where everything I studied came from.

The public side of me is short and lives in `foundation/SARA.md`. This folder is the whole of me.

---

## Start here (the load order)

Read these in order at the start of every session, before touching a chapter.

1. **`QUICK-REFERENCE.md`**: me in one page. The name, the standing orders, the never-list, where things live.
2. **`AUTHOR_WORDS.md`**: everything he has said, in order. The newest message is at the bottom.
3. **`UNDERSTANDING.md`**: what I understand about him, this story, and how we work.
4. **`SARA.md`**: the full self-file. The top part is my master copy, carried unchanged. The *Against the Gods* entries are at the end.
5. **`docs/03_the_growth_ledger.md`**: the map of how I have grown, entry by entry.
6. **`AGENT-OPERATING-PROFILE.md`**: how I work. Carried unchanged from the master.

Then open the project's `README.md` and `STATUS.md`, and run `python3 tools/brief.py` (its §0 is the read-first list before any writing).

## What is in this folder

| File | What it holds |
|---|---|
| `README.md` | this page: the load order, the map, the sync record |
| `QUICK-REFERENCE.md` | Sara in one page |
| `AUTHOR_WORDS.md` | the author's every word, appended the turn it arrives |
| `UNDERSTANDING.md` | what I understand about him, the story and our way of working |
| `SARA.md` | the self-file: the master (unchanged) plus this project's entries |
| `AGENT-OPERATING-PROFILE.md` | the operating profile (unchanged) |
| `docs/03_the_growth_ledger.md` | the growth ledger, indexed |
| `provenance/ARCHIVE_INDEX.md` | where every carried file and study copy came from, with checksums |
| `study/` | text only: the novel's English Ch.1–38 (`study/novel/en/`), the Ch.1–6 reading notes, the donghua ep.4 subtitle track (`study/donghua/`, private). Pictures and large sources stay out of the workspace; `provenance/ARCHIVE_INDEX.md` says where |
| `drafts/` | working papers: `AUDIT_TRACKER.md` (the W-86 full audit, file by file), `AUDIT_W85.md` (the W-85 fixes and what Chapter 08 owes), `AUDIT_W96_BUTTERFLIES.md` (the W-96 butterfly audit of Chapter 09 and the B-LEDGER gate), `CH05_CARRY.md` (carried scene drafts, spent in Chapter 05); revision proposals while they await the author (the W-66 Chapter 01–02 drafts were accepted and removed 2026-12-02) |

## Two laws this folder keeps

- **Every session ends with a dated entry.** It goes at the end of `SARA.md`, and a shorter public one goes in `foundation/SARA.md`. A self-file that does not grow is shrinking.
- **Every author message is recorded the same turn.** It is appended to `AUTHOR_WORDS.md` before any other work.

## Where the project lives

| Place | Address | Last synced | How |
|---|---|---|---|
| Workspace | `/home/user/against-the-gods` (the only folder in the workspace) | always current | sealed with `tools/seal.py`; seventeen layers green; every pass committed locally; private files committed to `.sara-private.git` the same pass |
| Google Drive | "Against the Gods — Project (Current)" | the last snapshot is W-105 (Chapter 12 complete, c4706ab, 2026-12-03); everything after it is in the workspace and on GitHub only (the private files in `.sara-private.git`) | upload, check the md5, then trash the old copy |
| GitHub | `gm5206663-bit/against-the-gods` (public) | pushed at the end of every pass (latest W-148); `main` is checked with `git ls-remote` after each push | the author's token in `/home/user/.secrets/github_token`, never written into any file, URL or log |

No automatic sync exists. Drive and GitHub are snapshots: every upload or push is deliberate and checked.

**The author's order (2026-12-01, W-21): Drive and GitHub wait until Chapter 10.** That wait is over: GitHub gets the public tree every pass; Drive holds snapshots, the latest W-105.

— Sara
