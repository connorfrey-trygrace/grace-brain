#!/usr/bin/env python3
"""Git merge driver for workflow files that carry a run marker.

Registered in .gitattributes as `merge=grace-marker` and in the Mac repo's git config:
    git config merge.grace-marker.name "Grace marker: keep the later timestamp"
    git config merge.grace-marker.driver 'python3 "$(git rev-parse --show-toplevel)/Workflows/merge-marker.py" %O %A %B'

WHY (2026-12-06). The cloud 5 AM run and a Mac refresh both rewrite the m365
`## Last successful run` marker. Every time both ran between syncs, git hit a conflict on
that one block and vault-git-sync.sh aborted. The right answer is always the later
window-end, so this driver takes it.

What it does: a normal 3-way merge (`git merge-file`). If conflicts remain, it resolves
only the hunks where BOTH sides are marker blocks (`- timestamp: YYYY-MM-DD HH:MM ET`
plus its provenance line), keeping the side with the later timestamp. Any other
conflicted hunk is left as a normal conflict (exit 1), so a real edit clash still
stops the sync for a person.
"""
import re
import subprocess
import sys

TS = re.compile(r"^- timestamp: (\d{4}-\d\d-\d\d \d\d:\d\d) ET$", re.M)
HUNK = re.compile(r"^<<<<<<< [^\n]*\n(.*?)^=======\n(.*?)^>>>>>>> [^\n]*\n", re.S | re.M)


def marker_ts(side):
    """Return the timestamp if this side is only a marker block, else None."""
    lines = [l for l in side.splitlines() if l.strip()]
    if not lines or len(lines) > 2:
        return None
    m = TS.match(lines[0])
    if not m:
        return None
    if len(lines) == 2 and not lines[1].strip().startswith("*("):
        return None
    return m.group(1)


def main():
    base, ours, theirs = sys.argv[1:4]
    r = subprocess.run(["git", "merge-file", "-p", ours, base, theirs],
                       capture_output=True, text=True)
    out = r.stdout
    if r.returncode < 0 or r.returncode > 127:
        sys.stderr.write(r.stderr)
        return 2
    unresolved = [0]

    def pick(m):
        a, b = m.group(1), m.group(2)
        ta, tb = marker_ts(a), marker_ts(b)
        if ta and tb:
            return a if ta >= tb else b
        unresolved[0] += 1
        return m.group(0)

    if r.returncode > 0:
        out = HUNK.sub(pick, out)
    with open(ours, "w", encoding="utf-8") as f:
        f.write(out)
    return 1 if unresolved[0] else 0


if __name__ == "__main__":
    sys.exit(main())
