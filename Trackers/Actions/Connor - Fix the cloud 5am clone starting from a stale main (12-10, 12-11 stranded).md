---
name: "🤖 Connor: Fix the cloud 5am clone starting from a stale main (12/10, 12/11 stranded)"
status: active
priority: P1
owner: "Connor"
added: 2026-12-11
deadline: none
needs_by: none
last_mentioned: "2026-12-18"
flagged: "weekly-synthesis scheduler heartbeat 2026-12-11: cloud 5am routine fired 12/10 and 12/11 but neither run reached main; both pushed to cloud/ fallback branches after merge conflicts"
source: "[[Workflows/weekly-synthesis]] scheduler heartbeat, 2026-12-11"
projects: []
people:
  - "[[People/Connor Frey]]"
workstream: "Systems & automation"
blocked_by: []
blocks: []
---
# 🤖 Connor: Fix the cloud 5am clone starting from a stale main (12/10, 12/11 stranded)

---

> 📓 **Earlier history: [[Trackers/Action-Logs/Connor - Fix the cloud 5am clone starting from a stale main (12-10, 12-11 stranded)-Log]]** — 3 dated entries moved there 2026-12-18 so this note stays cheap to read on every sync run. **Not read on a normal run.** The 2 newest entries are kept below; anything that changes *current* state still gets folded into the fields and bullets above, not left only in the log.

- [ ] Decide whether to merge `origin/cloud/2026-12-10-5am` and `origin/cloud/2026-12-11-5am` into main (or drop them as already covered).
- [ ] Fix the routine's Step 1.0 so it never works from a stale local `main`.

- **Status**: Open. The `Grace Claude: Agent Hub visit (5am)` routine (`trig_01FRTcmfLV86McxXg5h2Q16e`) fires daily and finishes "success", but its 12/10 and 12/11 commits are only on `cloud/2026-12-10-5am` and `cloud/2026-12-11-5am`. No `cloud 5am` line is in the main run log after 2026-12-09 05:05 ET.
- **Cause (from the 12/11 run log)**: the sandbox restored a saved setup. HEAD was detached at the current commit `3c8d0bb` (12/11 04:23), but the clone's local `main` and `origin/main` refs were stale at `2d38e65` (12/09 04:29, 17 commits behind). Step 1.0 says to stop if not on `main`; the run instead ran `git checkout main`, worked two days back, and the `git pull` before push conflicted in `Workflows/m365-to-obsidian-sync.md` (marker) plus four action notes. It aborted the merge and pushed the fallback branch, as designed. The 12/10 branch has the same parent, so same cause.
- **Proposed fix (Tier 2, the routine's prompt, not applied)**: in Step 1.0, replace "stop if not on main" with `git fetch origin main && git checkout -B main origin/main` before any read. That makes a detached or stale clone self-heal instead of either stopping or silently going back in time.
- **Data impact (looks small)**: Mac quick refreshes on 12/10 moved the m365 marker on main to 2026-12-10 17:50 ET, so email up to then is on main, and the next refresh covers the overnight gap. Most stranded changes are already on main by another route (for example, 1-24 Inspira comms request closed 12/09; Mac has its own advent-reader and Super Bowl notes, so the 12/10 branch would add/add conflict). Unique to the cloud branches as far as this check saw: the Boot Camp S4 table-leaders P2 → P1 raise (12/11), Michael Thompson confirming Usher for 12/13 (12/10 7:09 PM), and Notion-side writes that already happened.
- **Older branches**: `cloud/2026-11-30-5am` and `cloud/2026-12-07-5am` are also not ancestors of main. Hypothesis: their content was hand-merged when the earlier splits were resolved (11/27 and 12/06 flags). Not verified; they're far behind now, so they probably should be left alone rather than merged.
- **Priority rationale**: every daily run is stranded until the prompt changes, and the m365 run-log check can't see it because the Mac's own lines keep the log fresh.
- **Notes**: this job didn't merge anything or edit the routine (ask-first).
- **Blocked by**: none · **Blocks**: trusting cloud-run output

### 2026-12-17 (quick refresh)
- Stranded again: today's 5 AM run is only on `cloud/2026-12-17-5am` (commit 10:05 UTC), built from a 12/15 04:37 base, two days stale
- Every email finding in it is now on main through this refresh; nothing merged
- Yesterday's 12/16 run did land on main, so the fault is intermittent

### 2026-12-18 (weekly-synthesis heartbeat)
- Week 12/12–12/18: cloud 5am lines on main for 12/12, 12/13, 12/14, 12/15, 12/16, 12/18; 12/17 stranded on `cloud/2026-12-17-5am` (parent 12/15 04:37, same stale-main cause). Intermittent, ~1 in 7 this week
- Routine prompt still unchanged (Tier 2, Connor's call); runs that self-healed did so by running the fetch + `checkout -B` by hand. Nothing merged here
