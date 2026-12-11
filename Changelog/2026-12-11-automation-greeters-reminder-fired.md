---
type: changelog
date: 2026-12-11
tier: 1
touches: ["[[Trackers/Automation]]"]
trigger: "weekly-synthesis light audit"
---
# Automation.md: marked the one-time 12/13 greeters/ushers reminder as fired

The `send-greeters-ushers-dec-13-reminder` row still showed ✅ after its one-time fire. `list_scheduled_tasks` shows lastRunAt 2026-12-10 9:00 AM and enabled false, so the row now says it fired and is disabled. Whether the send itself succeeded wasn't checked here.
