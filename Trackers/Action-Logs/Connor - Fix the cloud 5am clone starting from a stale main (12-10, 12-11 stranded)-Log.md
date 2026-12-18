---
type: log
source_note: "[[Trackers/Actions/Connor - Fix the cloud 5am clone starting from a stale main (12-10, 12-11 stranded)]]"
tags: [log]
---

# Connor - Fix the cloud 5am clone starting from a stale main (12-10, 12-11 stranded) — History Log

Append-only history, split out of [[Trackers/Actions/Connor - Fix the cloud 5am clone starting from a stale main (12-10, 12-11 stranded)]] on **2026-12-18** so the live note stays cheap to read on every run (it was 4 KB, and every sync that appended one line read all of it). Same pattern as the 2026-08-11 event-note split.

**This file is not read during a normal run** — only when auditing or reconstructing how a decision was reached. Entries are **oldest-first**; append new history at the bottom. *(This is a deliberate divergence from the newest-first event `-Log` files: action notes have always been appended chronologically at the bottom, and flipping the order would guarantee mis-ordered appends by any writer following the habit.)*

---

### 2026-12-12 (cloud 5am)
- This run's clone started on `main` at origin/main tip (5306869), clean — no stale-main symptom today; routine prompt not yet changed

### 2026-12-13 (cloud 5am)
- Run began on detached HEAD at origin/main tip while local main sat at 5306869; fetch + checkout main + ff-merge was enough. No stranded commits

### 2026-12-14 (cloud 5am)
- Clone again detached HEAD with stale local main/origin refs; HEAD was current. `git fetch` + `checkout -B main origin/main` fixed it; no conflict
