# 2026-12-20 — Cloud 5 AM routine: self-heal a stale clone

**What changed:** Step 1.0 of the `Grace Claude: Agent Hub visit (5am)` routine (`trig_01FRTcmfLV86McxXg5h2Q16e`) now begins with `git fetch origin main && git checkout -B main origin/main` before reading any vault file, then checks that the last commit is recent and `main` is up to date with `origin/main`. The old step said only "stop if not on main".

**Why:** the sandbox sometimes restored a saved setup where HEAD was detached and the local `main` and `origin/main` refs were days old. Runs then worked on old notes, hit merge conflicts on push, and pushed to `cloud/YYYY-MM-DD-5am` fallback branches instead of main (12/10, 12/11, 12/17).

**Stranded branches:** `cloud/2026-11-30-5am`, `12-07`, `12-10`, `12-11` and `12-17` were left unmerged and not deleted. A check of 12/17 found that everything it carried is already on main. Earlier checks found the same for 12/10 and 12/11.

**Approved by:** Connor, in chat, 2026-12-20 ("Go ahead and fix that please").

**Verify:** the 12/21 5 AM run should write a `cloud 5am` line in `Logs/m365-sync-run-log.md` on main, with no new `cloud/2026-12-21-5am` branch.
