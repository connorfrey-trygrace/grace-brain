# 2026-12-23: actions-index --brief now lists undated active items
Active items with no deadline, needs_by or chase_by had no bucket in `--brief`, so they never printed. The Tory + Kendra follow-up was left out of the refresh report that way until Connor asked for it. New "[ ] No date set" section in `Workflows/actions-index.py`; waiting-on and blocked items are still suppressed.
