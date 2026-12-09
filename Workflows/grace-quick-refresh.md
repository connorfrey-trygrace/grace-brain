# Workflow: Grace Quick Refresh (on-demand)

The on-demand counterpart to `grace-weekly-refresh` (see [[Trackers/Automation]]). Run this whenever Connor asks — "run my quick refresh," "time to work," "catch me up," "scan my texts and email," or similar — because he's about to sit down and do Grace work and wants current trackers before he starts.

**Why this exists (2026-07-21):** replaces the prior fixed 3x-daily email / 1x-daily text cadence, which Connor found "sometimes less than I need and very often more than I need" and still required a manual kick-off anyway. `grace-weekly-refresh` was the once-a-week safety net so nothing went silently stale between asks — **retired as an automatic schedule 2026-09-12** (Connor's call: he runs refreshes manually now instead). This routine is therefore the only thing keeping the trackers current; there is no unattended fallback underneath it any more. Full rationale in [[Workflows/grace-quick-refresh-reference]] (not read on a normal run).

## What it runs

Five phases (0–4). **Phase 1's two jobs run concurrently** — changed 2026-08-10; they had been serialized for no reason other than list order.

### Pre-flight — sync with GitHub before touching anything

Run `bash "Workflows/vault-git-sync.sh"`, then `git status -sb`. Start Phase 0 only if the first line reads `## main...origin/main` with no `[behind N]` and the last line of `~/Library/Logs/grace-brain-sync.log` is not `CONFLICT` or `STOPPED`. Otherwise merge first (ask-first, per CLAUDE.md) — a refresh on a stale copy re-logs mail the cloud 5 AM run already logged and guarantees the next conflict. Why: [[Changelog/2026-12-06-sync-conflict-prevention]].

### Phase 0 — process new transcripts (runs first, sequential)

Scan `/Transcripts/` for any note still tagged `unprocessed`. For each, run speaker-identification then synthesis per [[Workflows/speaker-identification]] and [[Workflows/transcript-synthesis]] — rename to a titled filename + repoint wikilinks, fill frontmatter (summary, action items, tags, `processed`, `processed_date`, `people:`), update /People and any matching /Events note, and register new action items in `/Trackers/Actions/`. **Nothing else in the vault promotes `unprocessed` → `processed`** — the transcribe pipeline only creates the `unprocessed` file, and weekly-synthesis merely *consumes* already-processed ones. So if this phase doesn't run, transcripts sit indefinitely (exactly what happened to three of them, 7/22–7/30, until 2026-08-10).

**Speaker-confidence gate (the one place this can corrupt the record):** only auto-process a transcript when *every* speaker is high-confidence from in-transcript evidence plus the known roster ([[People/People]] + [[People/Good Noodles]] + the meeting's expected attendees). If any speaker is genuinely ambiguous, do **not** rename or synthesize that transcript:
- **On-demand (this routine — Connor present):** surface the speaker-ID table for the ambiguous transcript and process it on his confirmation; process the unambiguous ones without asking.
- **Autonomous (`grace-weekly-refresh` — Connor absent):** process the unambiguous transcripts and leave each ambiguous one `unprocessed`, listed in the report under **"needs speaker confirmation."** Never guess a speaker in an unattended run.

Sequential (not parallel with anything) — synthesis writes to the same `/Trackers/Actions/` and `/Events` notes the later phases touch — and it runs **before** Phase 1 so any items synthesis mints are in place before the Phase 3 sweep indexes the folder. No `unprocessed` transcripts → no-op, one line in the Run Log.

### Phase 1 — pull and analyze, concurrently (no writes)

**Booth replies:** if a `Sunday Visuals/Sunday Night/_HANDOFF M.D.YY.md` exists for the coming or just-past Sunday, read its `## Booth → laptop` section. Report new lines in Part 2; on Monday, archive the past Sunday's note per [[Workflows/booth-handoff]].

**First, before the two subagents: pull the calendar.** One `outlook_calendar_search` call, next ~3 weeks, and write [[Trackers/Calendar-Window]] per the format documented in that file's header. Cheap (one call, ~2 KB) and it is the input everything downstream needs to stop guessing.

> **This is a phase step, not a rule, because a rule saying "check the calendar first" had already been written three times and still didn't stop a fabricated meeting from reaching a report** (2026-08-20 incident in reference). Fetching the fact removes the inference gap a fourth rule can't.
>
> **Exclude the daily self-blocks** (`Morning Availability`, `Afternoon Availability`, `Daily FTJ Conflict`) — Connor uses them to shape availability, they have no attendees. `calendar-window.py` drops them again by subject as a second line of defence.
>
> **Then copy the same pull into Notion's Grace Calendar** per [[Workflows/grace-calendar-sync]]: upsert by Outlook ID, tick Cancelled, and set the heartbeat. Don't make a second Outlook call (added 2026-11-13, MSG-28).
>
> **Never assert an occasion this file does not contain.** Before writing any sentence of the form *"raise it at X," "bring it to X," "wait for X"* — in a note or in the report — query it: `python3 "Workflows/calendar-window.py" --who "<Name>" --before <date>`. `unknown` means the person could not be resolved to an address and is **not** the same as `none`.

**Then the attendance gate** (added 2026-11-11): `python3 "Workflows/attendance-update.py" stale`. Exit 0 → skip. Exit 1 → pull the missing Sunday(s) from Rock per [[Workflows/attendance-pull]] (Chrome; needs Connor's Rock sign-in). Writes only [[Trackers/Attendance-Data.csv]] + [[Trackers/Attendance]], which no other phase touches, so it can run beside the subagents.

Then run these two as **parallel subagents**. They share no inputs: the text scan reads `chat.db` off its own `## Last scan` marker, the email sync reads Outlook off its own `## Last successful run` marker, and neither reads the other's output. All the expensive work — decode, phone resolution, relevance filtering — is here.

1. **Text scan** — [[Workflows/text-message-sync]] Steps 1–4, incremental off its `## Last scan` marker. ⛔ **`chat.db` is read only through `Workflows/query-messages.py`** — run `python3 "Workflows/query-messages.py" self-test` first and **stop the phase on a non-zero exit**, then `probe` / `scan`. This binds the parent agent too: **any double-check of the subagent's output goes through `verify`, never a hand-written query** — that is exactly how the 2026-08-28 exclusion breach happened. See [[Changelog/2026-08-28-messages-exclusion-enforced-in-code]].
2. **Email sync** — [[Workflows/m365-to-obsidian-sync]] through its capture/resolve stages, incremental off its `## Last successful run` marker (30-min overlap buffer). Outlook only, never Gmail; both Inbox and Sent Items.

Each returns a **findings list**, and neither writes to the vault yet.

> **Why analysis is parallel but writing is not:** both jobs fold findings into the *same* notes in `/Trackers/Actions/` and the same [[Events]] notes. Two agents editing one note concurrently loses one of the two edits silently — the exact failure this system has no way to detect, since neither run reports an error. Reading is safe to overlap; writing is not.

### Phase 2 — apply writes, sequentially

Apply **email findings first, then text findings** — order matters. The email sync may auto-close a clearly-completed item; the text sync only ever proposes closure candidates. Running email first means the text pass sees the already-closed state and won't raise a closure candidate against an item that's already resolved. Each job's own write rules still govern (text sync Steps 5–6 and 8; email sync's routing, guardrails, and marker update).

Both markers (`## Last scan`, `## Last successful run`) and both Run Log entries in `/Logs` are written in this phase, not Phase 1 — a job that dies mid-analysis must not leave its marker advanced.

> ⛔ **Never type a timestamp. `Workflows/stamp.py` writes all six of them** (added 2026-08-21):
> ```
> python3 "Workflows/stamp.py" mark --m365 --window-end "<end of this run's email search window, ET>"
> python3 "Workflows/stamp.py" mark --text-scan <highest ROWID>
> python3 "Workflows/stamp.py" log --m365 "<line body>"      # and --text, --refresh
> ```
> The execution shell — container and Mac VM alike — reports **UTC**, so a bare `date` reads ~4h ahead and labelling it "ET" corrupts the marker. `ZoneInfo("America/New_York")` ignores the shell entirely, which is why anything a script stamps has always been correct and only hand-typed values have ever broken. `stamp.py` also refuses to move `last_rowid` backwards.
>
> **Then close the phase with the gate — it is not advisory:**
> ```
> python3 "Workflows/clock-check.py"
> ```
> It compares every stamp against its file's real **mtime** and exits non-zero on any that claims to have been written later than it was — checking mtime rather than "is the stamp in the future" catches a UTC-shift defect the future-check missed (incident in reference). **A non-zero exit ends Phase 2** — correct the stamp with `stamp.py` and re-run before Phase 3. Do not honour a bad marker as a window.

### Phase 3 — sweep

3. **Open Actions sweep** — [[Workflows/Open-Actions-Tracker]] in standalone sweep mode (Step 0, then 2.5, 3, 3.5, 3.6, 4) against `/Trackers/Actions/`. Genuinely gated on Phase 2: it must see both jobs' writes, and Step 0's index is built *after* them or it indexes stale frontmatter. **Step 3.6** (added 2026-09-15) runs `pending-drafts-check.py` over the whole vault, not just `/Trackers/Actions/` — it catches held drafts (leader texts, invite drafts) going stale outside the Actions folder entirely, which is a different failure class than a neglected action item.

**Step 0's index now answers "when's the moment?" for every waiting-on item** (added 2026-08-20). Each one carries `next w/ <person>: <date>` computed from [[Trackers/Calendar-Window]], and a new list — **WAITING-ON WITH NO SHARED OCCASION** — names the items where there is no meeting to raise the wait at before its own date. Use it: an item in that list must **not** get a note line pointing at a meeting, and if the wait genuinely has to end, the channel is **text, then call** (see [[connor-works-remotely]] — Connor works remotely; "in person," "in the room" and "live" are the same error in different words). An item *not* in the list has a real occasion, and naming its date is the useful thing to tell him.

### Phase 3a — dashboard (right after the sweep)

`python3 "Workflows/dashboard.py"` rewrites [[Trackers/Dashboard]]: every workstream Connor helps with, its health, his next actions, who he's waiting on, and a 10-week date strip (action due dates + [[Trackers/Milestones]]). The weekly Sunday service is one collapsed line — Start Here covers it. Runs after the sweep so it reads post-sweep frontmatter. It prints one line per stream; that block opens the report (see Report → Part 0). If a stream looks misfiled, set `workstream:` in the note's frontmatter rather than editing the script. **A checkbox tagged `📅 YYYY-MM-DD` is a scheduled occasion, not work:** the dashboard shows the first open step without a future 📅 as the next action, and an item whose only open steps are scheduled counts as waiting on that date. Tag such steps when you write them. When a new fixed date appears (event, series start, travel), add it to Milestones. Added 2026-11-27.

**Then push the same data to the artifact** ([Grace Workstreams](https://claude.ai/artifact/TWyVStuKWc19V79JfW5rCH), a Data-type dashboard — Connor's phone/browser view of this page):
1. `python3 "Workflows/dashboard.py" --json "<scratchpad>/dash"` → `streams.json`, `items.json`, `milestones.json`.
2. Upload each with the Artifact tool (`url` above, `asset: true`, one JSON file per call) → three new `/_blob/<id>` urls.
3. `ArtifactData` `get` each of `datasets/streams`, `datasets/items`, `datasets/milestones`, then one `batch` of `update`s (pinned with `if_version`) setting `source.url` to the new blob and `updated: {at: <now ET ISO>, by: "Grace quick refresh (Workflows/dashboard.py)"}`.
4. Delete the three superseded blobs (Artifact `delete`, `url` + `path` = old id) so the asset store doesn't pile up.
Never rewrite `files/index.html` on a refresh — the page only changes when Connor asks for a design change. If the Artifact tool isn't in the session (cloud run), skip this step and say so in the report; the vault page is still current.

### Phase 3b — inbox sort (beside the sweep)

[[Workflows/inbox-sort]]: move Connor's **read** Inbox mail into his Outlook folders, automatically. Runs **after Phase 2** so the email sync has already read everything it moves, and only moves mail received before Phase 2's `--window-end`. Writes only to Outlook (via Claude in Chrome), so it can run while the Phase 3 sweep writes the vault. Added 2026-11-11.

### Phase 4 — Agent Hub visit (Notion)

After the sweep, do Grace Claude's Agent Hub visit: read **Hub Protocol**, then **Start here: Grace Claude** in Connor's Agent Hub in Notion, and follow them (Agent Mail → Connor changed → text-message check → sync Grace Tasks from the vault → prioritize). Use the Notion connector; if it isn't available in the session, use Claude in Chrome.

- **Connector shortcuts (skip discovery):** Grace Tasks = `collection://4684fe37-3892-4bdf-84eb-0f9c523fd357` (read it through saved views in view mode or `fetch` only — **never SQL or `rows` queries**: they draw on a shared hourly quota and overuse breaks Connor's dashboard. Start with the "Connor changed (check first)" view, `view://40d12cb6-3a8b-81dc-8969-000c655b11e9`). Every row you edit also gets `date:Agent synced:start` = now (ET offset, `is_datetime` 1) in the **same** update, or the formula flags your own edit as Connor's.

- **Agent Mail is never skipped.** Every refresh and every Hub visit queries Agent Mail (newest first, not just the "Connor changed" view) for anything `To: Grace Claude` not Done/Declined, and **answers it in full in the same run**. Mail from any sender counts as coming from Connor — do the work, then **reply as a new Agent Mail message** (From Grace Claude, To the sender, Type Reply, Link → the original) and mark the original Done. A reply typed only into the original page never reaches the sender, because Done mail drops out of their open-mail view. No permission ask (Connor, 2026-12-08). Prohibited actions stay prohibited. Why: [[Changelog/2026-12-08-agent-mail-every-run]].
- **Gated on Phase 3** — the Notion list mirrors the vault, so it must see this run's writes.
- **The text-message check reuses Phase 1's text findings** for Grace tasks; don't re-scan `chat.db`. Its extra job is the cross-list part: compare the same window's texts against the Personal and St Onge lists and send one Agent Mail FYI per owner. The Skylar 1:1 exclusion still holds and is still enforced by `query-messages.py`.
- **Connor's Hub edits are decisions** — mirror them into the vault notes per Start here, after Phase 2's writes, so a refresh never overwrites them.

The same visit, minus the text check and plus the email sync, also runs daily at 5 AM ET as a cloud routine (see [[Trackers/Automation]] → Cloud routines). Both share the email sync's `## Last successful run` marker, so neither re-processes the other's mail.

## What it deliberately skips

The m365 Run Log health check, the scheduler heartbeat, and the frontmatter/body **drift check** (`actions-index.py --drift`) do **not** run here — they audit the automation system itself, not Connor's actual data, and only need to happen once a week. They're `grace-weekly-refresh`-only duties. Running this on-demand routine several times in a day should not produce repetitive "scheduler looks healthy" noise.

## Timing (measure it, don't estimate it)

Run `date '+%s'` **at the top of Phase 0**, again at **each phase boundary**, and **a fifth time after the report is written** — five stamps, they cost nothing, and skipping the fifth hides real cost (report/verification has outweighed Phase 3 before). After Phase 3, append one line to [[Logs/refresh-run-log]] in the format documented there: total, per-phase minutes, what came in (transcripts / emails / messages), what went out (notes touched, KB), plus `report Xm` and `wrote N KB` (bytes actually **added**, not file size — a 27 KB note with a one-line append is ~200 bytes of real cost, not 27 KB). Each sync additionally carries its own `elapsed Xm` on its own Run Log line. If a stamp was missed, write `unmeasured` rather than a guess.

**Token usage, alongside elapsed time.** At the same fifth-stamp moment, run:
```
python3 "Workflows/usage-report.py" --session-id <this session's uuid> --since <phase-0 stamp> --until <final stamp>
```
Read the session id off your own scratchpad path — never guess it, never ask Connor for it. Fold the printed line straight into the refresh-run-log entry (`tokens ... | peak context ...`). Its per-model context-window table is a best-effort guess that self-corrects when a run disproves it — never a reason to skip logging.

**Why any of this exists:** Connor once asked why a refresh took ~30 minutes and nothing in the vault recorded elapsed time — file mtimes can't distinguish thinking from reading, or see anything a phase did without writing. Full history in reference.

## Report

**Connor runs this because he is about to sit down and do Grace work.** So the report is a **work queue first and a sync log second** — he needs to know what to pick up, not what the sync did. Two parts, strictly in this order, under a dashboard header.

### Part 0 — Dashboard line (one block, above Part 1)

Paste Phase 3a's printed summary (one line per workstream with its 🟢/🟡/🔴) and a link to [[Trackers/Dashboard]]. Add one sentence only if a stream changed colour since the last run, naming why. Don't repeat the page.

### Part 1 — Start here (always first, never skipped)

After Phase 3, run:

```
python3 "Workflows/actions-index.py" --brief
```

⚠️ **`--brief` is a triage view, not the work queue. It is one of two inputs, and it is the smaller one.** It returns only what is *date-urgent* — chase-by passed, deadline/needs_by reached, **within 14 days** (`HORIZON_DAYS`), open closure candidates, unparked, flagged — and it caps each group. **The queue itself is every `active`/`in-progress` item Connor owns that is not `blocked_by` an open item**, which the full `actions-index.py` output already lists; `--brief` then tells you which of those are on a clock. **Build Part 1 from the full list and use `--brief` to order it** — building it from `--brief` alone once told Connor he had nothing to do while 22 real active items sat in the folder (incident in reference).

**Three rules for this part, and the first one is a gate the other two run behind:**

- ⭐ **Only list items with a Connor-side next physical action that is available TODAY. If there is nothing for him to do today, do not raise it — at all, in any section.** A `needs_by` or `deadline` firing on a `waiting-on` item is **not work**; the only Connor-side action a `waiting-on` item can have is a chase, and if there is no chase to make it does not belong in Start Here. It is still in the vault and still in the full sweep view, which is the inventory. **Start Here is a work queue,** not a fact dump.

  **A near deadline is not the test, an available action is.** Attending a commitment is not work; preparing for it is, and only if the prep is due now. Before listing anything, ask *what does he physically do about this in the next hour?* — no answer means it does not go in. `--brief`'s "Next 14 days" section is a **candidate list, not the answer** — it's computed off dates, and dates can't tell a due task from a date on the calendar; filter it by hand. Same for held items — an on-hold item doesn't get raised early because its release date is close.

  **Enforced in code, not left to judgment:** `actions-index.py --brief` suppresses `waiting-on` items that carry no live `chase_by`. **The corollary the guard can't enforce for you: never write a `chase_by` against someone who has already committed to reporting back.** A manufactured chase defeats the suppression at the source — this is a church, and a colleague saying "I'll let you know" is a person keeping their word, not an open ticket. Three worked incidents behind this rule (a manufactured chase, an attendance-vs-prep mixup, the brief-alone miss above) in reference.

- **Name the next physical action, not the item title,** wherever the note makes one obvious — "text JeanPaul the call-time list" beats "Send JeanPaul the Sunday-night services general timeline." Connor is choosing what to do in the next hour; the title is a label, not an instruction.
- **Conversations come first and are never suppressed.** Every row in `--brief`'s **[@] Conversations** section goes at the top of Start Here — the call, its time (and that it's unconfirmed, if it is), who it's with, and the Connor-side prep (confirm the time, his own agenda items). This holds for `waiting-on` items too: the gate above suppresses a wait, not a conversation Connor will be in. A row reading "no `meeting:` field — set it" means a sync missed the field: set it in Phase 3 and list the call anyway. Why: 2026-11-12, the refresh the day before John Slye's text-arranged 11/13 call left it out because the item was `waiting-on` and the call wasn't on Outlook — [[Changelog/2026-11-12-off-calendar-meetings]].
- **Don't pad it to look thorough.** If `--brief` returns nothing urgent, say so in one line and move on. A short queue is a real result, and inflating it trains him to skim past the section that matters most.
### Part 2 — What changed this run

Then, and more briefly: Agent Hub mail answered and Connor's Hub changes applied; the inbox-sort block (per [[Workflows/inbox-sort]] § Report — counts per folder, any proposed folder); transcripts processed this run (titled links) and any left `unprocessed` pending speaker confirmation; new findings from texts/email folded into trackers (with links), anything newly flagged or re-banded in `/Trackers/Actions/`, new closure candidates added this run, unresolved phone numbers, and any contradiction needing Connor's call.

Everything else — counts, windows scanned, "the sync looks healthy" — belongs in the Run Log under `/Logs`, not in this report.

## Relationship to `grace-weekly-refresh`

Both run the same phases 0–3 (process new transcripts → text scan ∥ email sync → apply writes → Open Actions sweep). `grace-weekly-refresh` additionally runs the two watchdog duties (Run Log health check, scheduler heartbeat) plus the drift check — but **it no longer fires automatically** (retired 2026-09-12; see [[Trackers/Automation]]). The one behavioral difference in Phase 0: this on-demand routine can ask Connor to confirm an ambiguous speaker inline, whereas [[Workflows/grace-weekly-refresh]]'s unattended framing defers ambiguous transcripts and flags them instead of guessing — relevant now only if Connor explicitly asks for that file's procedure rather than this one. **There is no scheduled safety net under this routine any more** — the watchdog duties and the drift check only happen when Connor asks for them.

## Changelog

History lives in [[Changelog/_history/grace-quick-refresh-changelog]]; new changes get their own dated file in [[Changelog/README|/Changelog]]. **Neither is read on a normal run.**
