---
name: "🤖 Connor: Reconcile grace-quick-refresh between the live scheduler and the Automation tracker"
status: completed
resolved: 2026-12-23
priority: P3
owner: "Connor"
added: 2026-09-25
deadline: none
needs_by: none
last_mentioned: "2026-12-23"
source: "[[Workflows/weekly-synthesis]] scheduler heartbeat, 2026-09-25"
projects: []
people:
  - "[[People/Connor Frey]]"
blocked_by: []
blocks: []
---
# 🤖 Connor: Reconcile grace-quick-refresh between the live scheduler and the Automation tracker

---

> 📓 **Earlier history: [[Trackers/Action-Logs/Connor - Reconcile grace-quick-refresh between the live scheduler and the Automation tracker-Log]]** — 4 dated entries moved there 2026-12-18 so this note stays cheap to read on every sync run. **Not read on a normal run.** The 2 newest entries are kept below; anything that changes *current* state still gets folded into the fields and bullets above, not left only in the log.

---

> 📓 **Earlier history: [[Trackers/Action-Logs/Connor - Reconcile grace-quick-refresh between the live scheduler and the Automation tracker-Log]]** — 2 dated entries moved there 2026-11-20 so this note stays cheap to read on every sync run. **Not read on a normal run.** The 2 newest entries are kept below; anything that changes *current* state still gets folded into the fields and bullets above, not left only in the log.

---

> 📓 **Earlier history: [[Trackers/Action-Logs/Connor - Reconcile grace-quick-refresh between the live scheduler and the Automation tracker-Log]]** — 4 dated entries moved there 2026-11-13 so this note stays cheap to read on every sync run. **Not read on a normal run.** The 2 newest entries are kept below; anything that changes *current* state still gets folded into the fields and bullets above, not left only in the log.

- [x] Pick one: (a) re-deploy `grace-quick-refresh` into `~/.claude/scheduled-tasks/` as a manual-only task (like `snl-extend-plans`), or (b) edit its [[Trackers/Automation]] row to say it's run by asking in chat and has no live scheduler entry.

- **Status**: **Completed 2026-12-23** — option (b): the Automation row now says it runs by asking in chat, with no scheduler entry.
- **Source**: [[Synthesis/Weekly 2026-09-25]] § System Health Check. `list_scheduled_tasks` on 2026-09-25 returned 5 Grace tasks (`weekly-synthesis`, `derek-sync-agenda`, `snl-week-ahead`, `snl-service-prep`, `snl-extend-plans`). `grace-quick-refresh` exists only in the legacy `~/Claude/Scheduled/` store. [[Trackers/Automation]] marks it ✅ with "click Run now," and its header says all Grace jobs were re-deployed to the visible store on 2026-09-16.
- **Priority rationale**: documentation mismatch only. On-demand refreshes are clearly running: [[Logs/m365-sync-run-log]] has entries through 2026-09-25 16:07 ET. Nothing is blocked.
- **Blocked by**: none · **Blocks**: nothing

### 2026-12-11 (weekly-synthesis heartbeat) — still unresolved, twelfth week
`list_scheduled_tasks` returns 9 Grace tasks (the 8 regulars, all within cycle, plus the fired one-time greeters reminder); `grace-quick-refresh` still absent while [[Trackers/Automation]] marks it ✅. Run Log shows on-demand quick refreshes through 2026-12-10 17:52 ET. Documentation mismatch only. No duplicate flag created.

### 2026-12-18 (weekly-synthesis heartbeat) — still unresolved, thirteenth week
`list_scheduled_tasks` returns the same 9 Grace tasks (8 regulars all within cycle, plus the disabled one-time greeters reminder); `grace-quick-refresh` still absent while [[Trackers/Automation]] marks it ✅. Run Log shows on-demand quick refreshes through 2026-12-17 13:03 ET. Documentation mismatch only. No duplicate created.

### 2026-12-23 (Connor, chat) — completed
- Connor asked to fix the tracker entry; row and header corrected
- → status: active → completed
