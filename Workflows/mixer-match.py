#!/usr/bin/env python3
"""Mixer matcher: give each person N people to meet, always man <-> woman.

  mixer-match.py --demo 22 18 --out DIR            made-up people (22 men, 18 women)
  mixer-match.py signups.csv --out DIR             real run
  options: --meet 5  --seed 1  --past pairs.csv    (past = pairs to avoid, from an earlier run)
           --absent absent.txt                     (one id per line: no-shows, for a re-run)

CSV columns: id, name, sex (Man/Woman), age (band), q1..q10 (1-5), and optionally
avoid (ids separated by ;). Keep real sign-up files OUT of this vault: it syncs to git.

Method (John + Connor, 2026-12-07 call): rule out bad fits, then let chance do the rest.
"""
import argparse, bisect, collections, csv, html, os, random, sys

AGES = ["18-24", "25-29", "30-34", "35-39", "40-49", "50+"]
# (text, type, starter). hard = far-apart answers rule a pair out; soft = small nudge.
QUESTIONS = [
    ("My faith shapes my everyday decisions", "hard", "Where has your faith shown up this week?"),
    ("I'm still figuring out what I believe", "soft", "What's a question about God you'd love answered?"),
    ("I'd like to have kids someday, or already do", "hard", "What did your family do really well growing up?"),
    ("I recharge by being around people", "soft", "What does your perfect Saturday look like?"),
    ("I'd rather be outside than inside", "soft", "What's the best place you've been outdoors?"),
    ("I like a plan more than a surprise", "soft", "What's the best thing that ever happened to you unplanned?"),
    ("I can talk about hard things without shutting down", "soft", "Who in your life gives the best advice?"),
    ("Serving others is a regular part of my life", "soft", "If you had a free day to help someone, what would you do?"),
    ("I laugh at myself easily", "soft", "What's your best embarrassing story?"),
    ("I see myself staying in the DC area", "soft", "What brought you to the DC area?"),
]
# Used when a pair has no unused topic they both rated 4-5.
GENERAL = ["What's been the best part of your week?", "What's something you're looking forward to?",
           "What's a meal you could eat every week?", "What did you want to be when you were ten?",
           "What's the best trip you've ever taken?", "What song have you had on repeat lately?",
           "What's something you're good at that surprises people?", "Who's had the biggest influence on you?"]
FIT_WEIGHT = 0.5   # share of the score from similar answers; the rest is luck
# Rules loosen one step at a time, only for people still short of names.
# Never loosened: man <-> woman, and "please avoid". (label, age bands apart, hard gap that
# rules a pair out, may repeat an earlier match, extra names a partner may take on)
STEPS = [("strict", 1, 3, False, 0), ("partner takes extra", 1, 3, False, 2), ("wider age", 2, 3, False, 2),
         ("wider age + faith/kids", 3, 4, False, 2), ("repeat match", 3, 4, True, 2)]


def load(path):
    people, seen = [], set()
    with open(path, newline="", encoding="utf-8-sig") as f:
        for n, r in enumerate(csv.DictReader(f), 2):
            try:
                p = dict(id=r["id"].strip(), name=r["name"].strip(), sex=r["sex"].strip().title(),
                         age=AGES.index(r["age"].strip()), q=[int(r[f"q{i+1}"]) for i in range(len(QUESTIONS))],
                         avoid={x.strip() for x in (r.get("avoid") or "").split(";") if x.strip()})
            except (KeyError, ValueError, AttributeError) as e:
                sys.exit(f"Row {n}: bad or missing value ({e})")
            if p["sex"] not in ("Man", "Woman") or not all(1 <= a <= 5 for a in p["q"]):
                sys.exit(f"Row {n}: sex must be Man/Woman and answers 1-5")
            if not p["id"] or p["id"] in seen:
                sys.exit(f"Row {n}: blank or duplicate id")
            seen.add(p["id"]); people.append(p)
    return people


def demo(men, women, rng):
    out = []
    for i in range(men + women):
        sex = "Man" if i < men else "Woman"
        out.append(dict(id=f"D{i+1:03}", name=f"Demo {sex} {i+1 if i < men else i-men+1}", sex=sex,
                        age=rng.choices(range(6), [2, 5, 5, 3, 2, 1])[0],
                        q=[rng.choices(range(1, 6), [1, 2, 3, 4, 3])[0] for _ in QUESTIONS], avoid=set()))
    return out


def ruled_out(a, b, past, step=STEPS[0]):
    _, age_gap, hard_gap, repeat, _x = step
    if not repeat and frozenset((a["id"], b["id"])) in past: return "met before"
    if b["id"] in a["avoid"] or a["id"] in b["avoid"]: return "asked to avoid"
    if abs(a["age"] - b["age"]) > age_gap: return "age"
    for i, (_, kind, _s) in enumerate(QUESTIONS):
        if kind == "hard" and abs(a["q"][i] - b["q"][i]) >= hard_gap: return f"q{i+1}"
    return None


def match(people, meet, past, rng):
    men = [p for p in people if p["sex"] == "Man"]
    women = [p for p in people if p["sex"] == "Woman"]
    why, score, fits = collections.Counter(), {}, {}
    for m in men:
        for w in women:
            why[ruled_out(m, w, past)] += 1
            fits[m["id"], w["id"]] = sum(4 - abs(x - y) for x, y in zip(m["q"], w["q"]))
    # Raw similarity bunches in a narrow band, so rank it 0-1 across all pairs to put it on luck's scale.
    vals = sorted(fits.values())
    for (i, j), v in fits.items():
        rank = (bisect.bisect_left(vals, v) + bisect.bisect_right(vals, v)) / (2 * len(vals))
        score[i, j] = score[j, i] = FIT_WEIGHT * rank + (1 - FIT_WEIGHT) * rng.random()
    why.pop(None, None)
    # The smaller side has to meet more people when numbers are uneven; spread that load.
    small, large = sorted((men, women), key=len)
    cap = {p["id"]: meet for p in large}
    extra = -(-meet * len(large) // len(small)) if small else 0
    cap.update({p["id"]: max(meet, extra) for p in small})
    got = {p["id"]: set() for p in people}
    how = {}
    for step in STEPS:
        ok = {p["id"]: set() for p in people}
        for m in men:
            for w in women:
                if not ruled_out(m, w, past, step): ok[m["id"]].add(w["id"]); ok[w["id"]].add(m["id"])
        # Whoever has fewest names (then fewest options) picks next.
        while True:
            best = None
            for p in people:
                i = p["id"]
                if len(got[i]) >= meet: continue
                opts = sorted(j for j in ok[i] - got[i] if len(got[j]) < cap[j] + step[4])
                if opts:
                    key = (len(got[i]), len(opts), rng.random())
                    if best is None or key < best[0]: best = (key, i, opts)
            if best is None: break
            _, i, opts = best
            j = min(opts, key=lambda j: (len(got[j]) >= meet, len(got[j]) - 2 * score[i, j]))
            got[i].add(j); got[j].add(i); how[frozenset((i, j))] = step[0]
    # Filling evenly drowns out the scores, so trade partners between pairs whenever the two new
    # pairs score better together. Everyone keeps the same number of names; new pairs pass the strict rules.
    strict = {(m["id"], w["id"]) for m in men for w in women if not ruled_out(m, w, past)}
    pairs, better = [(m["id"], w) for m in men for w in sorted(got[m["id"]])], True
    while better:
        better = False
        for x in range(len(pairs)):
            for y in range(x + 1, len(pairs)):
                (m1, w1), (m2, w2) = pairs[x], pairs[y]
                if (m1, w2) not in strict or (m2, w1) not in strict or w2 in got[m1] or w1 in got[m2]: continue
                if score[m1, w2] + score[m2, w1] <= score[m1, w1] + score[m2, w2] + 1e-9: continue
                for i, j in ((m1, w1), (m2, w2)):
                    got[i].discard(j); got[j].discard(i); del how[frozenset((i, j))]
                for i, j in ((m1, w2), (m2, w1)):
                    got[i].add(j); got[j].add(i); how[frozenset((i, j))] = "strict"
                pairs[x], pairs[y], better = (m1, w2), (m2, w1), True
    return got, how, why


def starter(a, b, used, rng):
    """A topic both rated 4-5 and neither card has yet; otherwise a general question."""
    ua, ub = used[a["id"]], used[b["id"]]
    shared = [s for i, (_, _k, s) in enumerate(QUESTIONS) if a["q"][i] >= 4 and b["q"][i] >= 4 and not ua[s] and not ub[s]]
    if shared: s = rng.choice(shared)
    else:
        low = min(ua[g] + ub[g] for g in GENERAL)
        s = rng.choice([g for g in GENERAL if ua[g] + ub[g] == low])
    ua[s] += 1; ub[s] += 1
    return s


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("csv", nargs="?"); ap.add_argument("--demo", nargs=2, type=int)
    ap.add_argument("--out", required=True); ap.add_argument("--meet", type=int, default=5)
    ap.add_argument("--seed", type=int, default=1); ap.add_argument("--past"); ap.add_argument("--absent")
    a = ap.parse_args()
    if bool(a.csv) == bool(a.demo): ap.error("give a CSV or --demo, not both")
    rng = random.Random(a.seed)
    people = demo(*a.demo, rng) if a.demo else load(a.csv)
    if a.absent:
        gone = {l.strip() for l in open(a.absent) if l.strip()}
        people = [p for p in people if p["id"] not in gone]
    past = set()
    if a.past:
        with open(a.past, newline="") as f:
            past = {frozenset((r["a"], r["b"])) for r in csv.DictReader(f)}
    got, how, why = match(people, a.meet, past, rng)
    by = {p["id"]: p for p in people}
    for i, js in got.items():                       # hard checks on every run
        for j in js:
            assert i in got[j] and by[i]["sex"] != by[j]["sex"] and not ruled_out(by[i], by[j], past, STEPS[-1])
    os.makedirs(a.out, exist_ok=True)
    used, line = collections.defaultdict(collections.Counter), {}
    pairs = sorted({tuple(sorted((i, j))) for i in got for j in got[i]})
    for i, j in pairs: line[i, j] = line[j, i] = starter(by[i], by[j], used, rng)
    with open(os.path.join(a.out, "pairs.csv"), "w", newline="") as f:
        w = csv.writer(f); w.writerow(["a", "b"]); w.writerows(pairs)
    cards = ""
    for p in sorted(people, key=lambda p: p["name"].lower()):
        rows = "".join(f"<li><b>{html.escape(by[j]['name'])}</b><span>{html.escape(line[p['id'], j])}</span></li>"
                       for j in sorted(got[p["id"]], key=lambda j: by[j]["name"]))
        cards += f"<section><h2>{html.escape(p['name'])}</h2><p>People to meet tonight</p><ol>{rows}</ol></section>"
    with open(os.path.join(a.out, "cards.html"), "w") as f:
        f.write("<!doctype html><meta charset=utf-8><title>Mixer cards</title><style>body{font:15px Lato,Arial,sans-serif;"
                "margin:0;display:grid;grid-template-columns:1fr 1fr;gap:.2in;padding:.3in}section{border:1px solid #999;"
                "padding:.2in;break-inside:avoid}h2{margin:0}p{margin:.05in 0 .1in}li{margin:.07in 0}span{display:block}"
                "@page{size:letter;margin:.2in}</style>" + cards)
    n = collections.Counter(len(v) for v in got.values())
    print(f"{len(people)} people: {sum(p['sex']=='Man' for p in people)} men, {sum(p['sex']=='Woman' for p in people)} women; {len(pairs)} pairs")
    print("names per person:", dict(sorted(n.items())))
    print("ruled out by the strict rules:", dict(why.most_common()))
    print("pairs made at each step:", dict(collections.Counter(how.values())))
    short = [p for p in people if len(got[p["id"]]) < a.meet]
    print(f"under {a.meet} names: {len(short)}")
    for p in short: print(f"  {p['id']} {p['name']} ({AGES[p['age']]}): {len(got[p['id']])} names")


if __name__ == "__main__":
    main()
