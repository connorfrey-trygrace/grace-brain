# Workflow: Mixer Matching (our own, instead of Matchbox)

Gives each guest five people to meet, always man with woman, each with a conversation starter. Filters out dealbreakers, then leaves the rest to chance (John + Connor, 12/7 call).

**Status:** first version, tested on made-up people only. Not used with real sign-ups yet.

## Rules
- Rock holds the sign-ups and answers. **Never save a real sign-up file, pairs file or cards in this vault** (it syncs to git). Use the session scratchpad, then delete it.
- Nobody real signs up until John okays storing the answers.
- **Who sees raw answers:** Grace staff and Claude only (Connor, 12/23). The form tells guests this.
- Cards show names and starters only. No phone numbers, answers or scores.
- Never edit a shared Rock template to add these questions.

## Sign-up form (draft)
[[Events/2027-02-14-Super-Bowl-Party/Mixer-Sign-Up-Form-DRAFT.docx]]: 17 questions plus a reviewer page with the matching rules. Out for feedback; not in Rock yet.

**The script still runs on the old ten 1-5 statements.** Update it to this form once the questions are settled, before any real run.

## Run it
1. Export from Rock to the scratchpad; make columns `id,name,sex,age,q1..q10,avoid` (avoid = ids separated by `;`).
2. `python3 "Workflows/mixer-match.py" signups.csv --out DIR` → `cards.html` (print) and `pairs.csv`.
3. Read the summary: anyone under five names, and how many pairs needed looser rules.
4. No-shows: list their ids in a file, add `--absent FILE`, reprint. Walk-ins: add a row and rerun. **A rerun reshuffles everyone**, so do it before cards go out.
5. Next mixer: `--past pairs.csv` avoids repeats. Where pairs.csv is kept between events is not decided.

Test with fake people: `python3 "Workflows/mixer-match.py" --demo 22 18 --out DIR`

## How it picks
- **People:** dealbreakers rule pairs out; everything left is chance, spread so names come out as even as possible. Similarity is not used (Connor, 12/23).
- **Questions:** a topic both people rated 4-5 that neither card has yet, picked at random; otherwise one from the `GENERAL` list.

## What can loosen
Only for people short of names: partner takes up to 2 extra → one age band wider → repeat match. **Never:** man with woman, "rather not be matched with", or a dealbreaker question. Someone may end up with fewer than five; the summary lists them.
