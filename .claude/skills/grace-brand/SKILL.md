---
name: grace-brand
description: Grace's brand rules for any graphic (slide, promo, schedule, sign, social image, flyer, handout, Partiful cover). Use before writing or changing anything visual for Grace or Sunday Night, and before shipping it.
---

The authority is the brand book: `Reference/Grace-Brand-Guideline.md` (PDF: `Reference/GraceCommunity_BrandGuideline_190627.pdf`). Read it before the first graphic of a session. Heather Noble owns it.

**Colors: only these four, plus white.**
| Active Blue `#2F97A0` | Stable Blue `#1C3B6B` | Cinder Gray `#ABABAB` | Cloud Gray `#E3E3E3` |
|---|---|---|---|

- No orange, red, ember, gold or green, including photo washes and "warm" accents. If you need more categories than four colors give you, use fill vs outline or light vs dark tiles, not a fifth hue.
- Darker shades of the two blues are allowed for backgrounds and gradients. Add each new one to `DERIVED` in `Workflows/brand-check.py` with its reason.
- The website teal `#2A95A0` and `#44979D` are drift. Never use them.

**Type:** Lato (in `Workflows/assets/fonts/`). Wide tracking (~0.16em) on small caps labels.

**Logo:** use Heather's file `Workflows/assets/brand/GC_Icon_White_RGB.png` as-is. Don't recolor, crop or redraw it. She rejected an altered "g" on 12/17.

**Photos:** only when the photo is the point (a promo for one event). Schedules, lists and info graphics get a plain Stable Blue background.

**Before shipping:** run `python3 Workflows/brand-check.py <source file>` and fix anything it marks OFF-BRAND. It reads hex, rgb() and numpy washes, not colors baked into a photo, so look at the PNG too.
