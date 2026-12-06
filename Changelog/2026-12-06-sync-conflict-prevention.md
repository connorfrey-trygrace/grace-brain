---
type: changelog
date: 2026-12-06
tier: 2
touches: ["[[Workflows/vault-git-sync.sh]]", "[[Workflows/grace-quick-refresh]]", "[[Trackers/Automation]]"]
trigger: "Connor"
---
# Mac–GitHub sync conflicts: refresh syncs first, logs and the m365 marker auto-merge

Conflicts hit on 10 days from 11/17 to 12/6 (66 aborted merges in `grace-brain-sync.log`). Cause: the cloud 5 AM run and a Mac refresh both append to `Logs/*.md`, both rewrite the m365 `## Last successful run` marker, and the Mac refresh often ran on a copy that hadn't pulled the cloud's push yet, because the SessionStart sync was async. Fixes: (1) the SessionStart hook is now blocking, and the quick refresh has a pre-flight that stops if the Mac is behind or conflicted; (2) `.gitattributes` merges `Logs/*.md` with `union` and the m365 workflow with `Workflows/merge-marker.py`, which keeps the later marker timestamp and leaves any other clash as a real conflict. Tested on a scratch repo: both directions resolve; a non-marker clash still stops. The driver is registered in the Mac repo's git config only; the cloud falls back to a normal merge, which is fine because the Mac does the merging.
