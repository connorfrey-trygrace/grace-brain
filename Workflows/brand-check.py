"""Flag any color in a graphic's source that isn't in the Grace brand book.
Usage: python3 Workflows/brand-check.py <file> [<file> ...]
Palette: Reference/Grace-Brand-Guideline.md (four colors) + white/black + the documented derivations below.
Exit 1 if anything is off-book, so a build can stop on it."""
import re, sys, pathlib

BOOK = {"#2F97A0": "Active Blue", "#1C3B6B": "Stable Blue", "#ABABAB": "Cinder Gray", "#E3E3E3": "Cloud Gray"}
NEUTRAL = {"#FFFFFF": "white", "#000000": "black"}
# Darkened Stable Blue / near-black ink, already in use in the vault's renderers. Add here only with a reason.
DERIVED = {"#111113": "ink (text on light)", "#0E1F3A": "Stable Blue, darkened (page bg)", "#132A4D": "Stable Blue, darkened (page bg)",
           "#0A1526": "Stable Blue, darkened (promo wash)", "#0B1A2E": "Stable Blue, darkened (promo wash)", "#12294A": "Stable Blue, darkened (promo wash)",
           "#0C2038": "Stable Blue, darkened (promo-slide-build gradient)", "#1E6874": "Active Blue, darkened (promo-slide-build badge)",
           "#154856": "Active Blue, darkened (promo-slide-build badge)"}
OK = {**BOOK, **NEUTRAL, **DERIVED}

def check(path):
    text = pathlib.Path(path).read_text(encoding="utf-8", errors="ignore")
    bad = {}
    for m in re.finditer(r"#[0-9A-Fa-f]{6}\b", text):
        h = m.group().upper()
        if h not in OK:
            bad.setdefault(h, text.count(m.group()))
    # rgb()/rgba() in CSS, skipping shadows (a dark rgba shadow is depth, not a color choice)
    for line in text.splitlines():
        if "shadow" in line:
            line = re.sub(r"[a-z-]*shadow[^;}]*", "", line)
        for m in re.finditer(r"rgba?\(\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)", line):
            h = "#%02X%02X%02X" % tuple(int(x) for x in m.groups())
            if h not in OK:
                bad.setdefault(f"{h} (rgb)", 1)
        # numpy washes: np.array([r,g,b]) -- the usual way photo tints are written in these scripts
        for m in re.finditer(r"array\(\[\s*(\d+)\s*,\s*(\d+)\s*,\s*(\d+)\s*\]\)", line):
            h = "#%02X%02X%02X" % tuple(int(x) for x in m.groups())
            if h not in OK:
                bad.setdefault(f"{h} (numpy wash)", 1)
    return bad

if __name__ == "__main__":
    fail = False
    for f in sys.argv[1:]:
        bad = check(f)
        if bad:
            fail = True
            print(f"OFF-BRAND  {f}")
            for h in sorted(bad):
                print(f"   {h}")
        else:
            print(f"on-brand   {f}")
    sys.exit(1 if fail else 0)
