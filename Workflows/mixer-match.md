# Workflow: Mixer Matching (our own, instead of Matchbox)

Gives each guest five people to meet, always man with woman, each with a conversation starter. Rules out bad fits, then leaves the rest mostly to chance (John + Connor, 12/7 call).

**Status:** first version, tested on made-up people only. Not used with real sign-ups yet.

## Rules
- Rock holds the sign-ups and answers. **Never save a real sign-up file, pairs file or cards in this vault** (it syncs to git). Use the session scratchpad, then delete it.
- Nobody real signs up until John okays storing the answers.
- Cards show names and starters only. No phone numbers, answers or scores.
- Never edit a shared Rock template to add these questions.

## Rock form (draft)
1. Name, email (Rock standard fields)
2. I'm single and want to be matched: Yes / No (proposed; No skips the rest and leaves them out of the file)
   - I am a: Man / Woman
3. Age range: 18-24, 25-29, 30-34, 35-39, 40-49, 50+
4. Ten statements, 1 (not me) to 5 (very me). Wording lives in `QUESTIONS` in the script, in this order:
   1. My faith shapes my everyday decisions *(can rule a pair out)*
   2. I'm still figuring out what I believe
   3. I'd like to have kids someday, or already do *(can rule a pair out)*
   4. I recharge by being around people
   5. I'd rather be outside than inside
   6. I like a plan more than a surprise
   7. I can talk about hard things without shutting down
   8. Serving others is a regular part of my life
   9. I laugh at myself easily
   10. I see myself staying in the DC area
5. Is there anyone you'd rather not be matched with? (optional, staff only)
6. Okay to keep my answers for future mixers? Yes / No

## Run it
1. Export from Rock to the scratchpad; make columns `id,name,sex,age,q1..q10,avoid` (avoid = ids separated by `;`).
2. `python3 "Workflows/mixer-match.py" signups.csv --out DIR` → `cards.html` (print) and `pairs.csv`.
3. Read the summary: anyone under five names, and how many pairs needed looser rules.
4. No-shows: list their ids in a file, add `--absent FILE`, reprint. Walk-ins: add a row and rerun. **A rerun reshuffles everyone**, so do it before cards go out.
5. Next mixer: `--past pairs.csv` avoids repeats. Where pairs.csv is kept between events is not decided.

Test with fake people: `python3 "Workflows/mixer-match.py" --demo 22 18 --out DIR`

## How it picks
- **People:** score is half similar answers (ranked against all pairs), half luck (`FIT_WEIGHT`). Names are spread evenly first, then partners are traded where that raises the combined score. In a crowd of about 40 the rules leave few options, so answers only shift matches a little; bigger crowds give them more room.
- **Questions:** a topic both people rated 4-5 that neither card has yet, picked at random; otherwise one from the `GENERAL` list.

## How rules loosen
Only for people short of names: partner takes up to 2 extra → wider age range → wider age plus further apart on faith/kids → repeat match. Never loosened: man with woman, and "rather not be matched with".
