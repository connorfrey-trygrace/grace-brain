---
name: "🤖 Connor: Reconcile grace-quick-refresh between the live scheduler and the Automation tracker"
status: active
priority: P3
owner: "Connor"
added: 2026-09-25
deadline: none
needs_by: none
last_mentioned: "2026-12-11"
flagged: "2026-09-25 — reason: scheduler heartbeat — live-scheduler/inventory mismatch (grace-quick-refresh listed ✅ in Automation.md, absent from list_scheduled_tasks)"
source: "[[Workflows/weekly-synthesis]] scheduler heartbeat, 2026-09-25"
projects: []
people:
  - "[[People/Connor Frey]]"
blocked_by: []
blocks: []
---
# 🤖 Connor: Reconcile grace-quick-refresh between the live scheduler and the Automation tracker

---

> 📓 **Earlier history: [[Trackers/Action-Logs/Connor - Reconcile grace-quick-refresh between the live scheduler and the Automation tracker-Log]]** — 2 dated entries moved there 2026-11-20 so this note stays cheap to read on every sync run. **Not read on a normal run.** The 2 newest entries are kept below; anything that changes *current* state still gets folded into the fields and bullets above, not left only in the log.

---

> 📓 **Earlier history: [[Trackers/Action-Logs/Connor - Reconcile grace-quick-refresh between the live scheduler and the Automation tracker-Log]]** — 4 dated entries moved there 2026-11-13 so this note stays cheap to read on every sync run. **Not read on a normal run.** The 2 newest entries are kept below; anything that changes *current* state still gets folded into the fields and bullets above, not left only in the log.

- [ ] Pick one: (a) re-deploy `grace-quick-refresh` into `~/.claude/scheduled-tasks/` as a manual-only task (like `snl-extend-plans`), or (b) edit its [[Trackers/Automation]] row to say it's run by asking in chat and has no live scheduler entry.

- **Source**: [[Synthesis/Weekly 2026-09-25]] § System Health Check. `list_scheduled_tasks` on 2026-09-25 returned 5 Grace tasks (`weekly-synthesis`, `derek-sync-agenda`, `snl-week-ahead`, `snl-service-prep`, `snl-extend-plans`). `grace-quick-refresh` exists only in the legacy `~/Claude/Scheduled/` store. [[Trackers/Automation]] marks it ✅ with "click Run now," and its header says all Grace jobs were re-deployed to the visible store on 2026-09-16.
- **Priority rationale**: documentation mismatch only. On-demand refreshes are clearly running: [[Logs/m365-sync-run-log]] has entries through 2026-09-25 16:07 ET. Nothing is blocked.
- **Blocked by**: none · **Blocks**: nothing

### 2026-11-13 (weekly-synthesis heartbeat) — still unresolved, eighth week
`list_scheduled_tasks` returns the same 8 Grace tasks, all within cycle; `grace-quick-refresh` still absent while [[Trackers/Automation]] marks it ✅. Run Log shows on-demand quick refreshes through 2026-11-13 15:48 ET. Documentation mismatch only. No duplicate flag created.

### 2026-11-20 (weekly-synthesis heartbeat) — still unresolved, ninth week
`list_scheduled_tasks` returns the same 8 Grace tasks, all within cycle; `grace-quick-refresh` still absent while [[Trackers/Automation]] marks it ✅. Run Log shows on-demand quick refreshes through 2026-11-19 14:14 ET. Documentation mismatch only. No duplicate flag created.

### 2026-11-27 (weekly-synthesis heartbeat) — still unresolved, tenth week
`list_scheduled_tasks` returns the same 8 Grace tasks, all within cycle; `grace-quick-refresh` still absent while [[Trackers/Automation]] marks it ✅. Run Log (Mac copy) shows on-demand quick refreshes through 2026-11-25 14:48 ET. Documentation mismatch only. No duplicate flag created.

### 2026-12-04 (weekly-synthesis heartbeat) — still unresolved, eleventh week
`list_scheduled_tasks` returns the same 8 Grace tasks, all within cycle; `grace-quick-refresh` still absent while [[Trackers/Automation]] marks it ✅. Run Log shows an on-demand quick refresh 2026-12-02 22:46 ET. Documentation mismatch only. No duplicate flag created.

### 2026-12-11 (weekly-synthesis heartbeat) — still unresolved, twelfth week
`list_scheduled_tasks` returns 9 Grace tasks (the 8 regulars, all within cycle, plus the fired one-time greeters reminder); `grace-quick-refresh` still absent while [[Trackers/Automation]] marks it ✅. Run Log shows on-demand quick refreshes through 2026-12-10 17:52 ET. Documentation mismatch only. No duplicate flag created.
