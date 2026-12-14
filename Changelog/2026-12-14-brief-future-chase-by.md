# 2026-12-14: `--brief` no longer files future timed chase_by as "due today"

**What:** in `Workflows/actions-index.py` (`--brief`), the "live fuse" branch fired for any `chase_by` carrying a time later than now. It didn't check that the date was today. So the brief listed Brandon Geddes and Simba Kanjanda (chase_by 2026-12-21 12:00) under **Overdue or due today**, and the 12/14 evening refresh reported them that way.

**Fix:** added `and cb_dt.date() <= today` to the condition. A timed chase_by on a future date now falls through to the normal horizon and waiting-on logic.

**Why it matters:** Start Here told Connor to chase two people a week early, after he had already set their chase date himself.
