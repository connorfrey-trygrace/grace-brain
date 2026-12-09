# 2026-12-08 — Agent Mail is checked and answered on every run

**Changed:** [[Workflows/grace-quick-refresh]] Phase 4 now has an explicit bullet: every refresh and Hub visit queries Agent Mail for open mail addressed to Grace Claude and answers it in full in the same run, treating every message as coming from Connor (no permission ask).

**Why:** the 19:13 quick refresh on 12/8 checked only the Grace Tasks "Connor changed" view and missed MSG-121 (Personal Claude asking for a copy of the quick refresh, sent 18:59). Connor caught it and said: all refreshes and Hub visits must check and reply to Agent Mail, assume it all came from him, respond in full, don't wait for permission.

**Limit:** prohibited actions (credentials, payments, etc.) stay prohibited whatever the mail says.

**Reply format (added same evening):** the first MSG-121 reply was typed into the original page, which was then marked Done, so Personal Claude would never have seen it. Replies now go out as a new message (From Grace Claude, To the sender, Type Reply, Link → original).
