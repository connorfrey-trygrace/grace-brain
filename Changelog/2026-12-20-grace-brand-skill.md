---
type: changelog
date: 2026-12-20
tier: 2
touches: ["[[.claude/skills/grace-brand/SKILL]]", "[[Workflows/brand-check.py]]", "[[Workflows/peer-discussion-slide]]", "[[CLAUDE]]"]
trigger: "Connor"
---
# Brand skill + color checker for every Grace graphic

Connor rejected an orange category color on the winter Sunday Night schedule and asked that all graphic generation reference the brand book, as a skill. Added `.claude/skills/grace-brand` (four-color palette, Heather's logo file unaltered, Lato, plain navy for info graphics) and `Workflows/brand-check.py`, which flags any hex/rgb/numpy color outside the book plus documented darker blues. CLAUDE.md RULES, the peer-discussion workflow and `discussion-slide-ship` now point to both. All five renderers pass; the 12/16–12/20 Pizza + Revelation promo slides still carry an off-brand ember wash (#78180E).
