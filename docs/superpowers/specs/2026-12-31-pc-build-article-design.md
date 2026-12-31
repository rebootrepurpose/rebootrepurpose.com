# Blog Post: "How to Build Your First PC on a Budget" (Design)

Date: 2026-12-31 · Status: approved by owner (preview reviewed, two rounds of figure feedback) · Branch: `2026-12-31-pc-build-article` (off `main`)

## Intent and why

A Hardware-category explainer for students in grades 6-12 who buy with saved or
parent-funded money: what goes inside a PC, how to plan and split a budget, where
used parts pay off, compatibility checks, and the build itself. Completes the
site's explainer trio alongside the CPU kitchen post and the RAM vs. Storage post,
and cross-links all three.

## Goals

- 750-900 words of prose (final: 886); the template's label computes 5 min read,
  inside the owner's 4-5 minute band — accepted without trimming.
- One light, consistent analogy (body: brain, artist, short/long-term memory,
  nervous system, heart, skeleton, lungs), never switched midway.
- Accurate compatibility facts (socket, DDR4/DDR5, PSU watts), an example budget
  split clearly labeled as an example, and no exact prices or invented statistics.
- Six illustrations in the series palette on a cream ground.

## Non-goals

- No exact prices, product models, or benchmark numbers.
- No template or CSS changes; figure captions use inline styles like earlier posts.
- No tags taxonomy (deferred — see My calls).

## Constraints

- Brand palette: navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, cream
  `#fdf8f0` ground, amber `#e0a458` for mismatches and the pie's emphasis slices.
- Hugo: body images use root-absolute `src="/images/....svg"`; internal links use
  `{{< relref >}}`; category "Hardware" is a new term (term page auto-created,
  coexisting with the standalone `/hardware/` services page).
- Test suite must stay green: front matter, image existence, internal links, one h1,
  alt on every img, no leaked template syntax.

## Approaches considered

- **Option 1 — cream-ground hand-drawn SVGs (chosen):** matches the owner's brief and
  the RAM vs. Storage series; vector, crisp, tiny.
- **Option 2 — navy-gradient SVGs matching the CPU post:** more cohesion with that
  post but contradicts the brief's cream ground.
- **Option 3 — raster images:** closest to watercolor but heavier and less controllable.

## Owner feedback applied during review

1. "board" → "motherboard" in the exploded-view and puzzle figures; labels centered
   under their element so the longer word doesn't collide.
2. Budget doodle redrawn for legibility: one percentage label per line, a clearer
   calculator doodle with screen and buttons, a "check prices" note, and pie wedges
   corrected to true 45% / 15% slices so the picture matches the table.
3. Build-strip panel verbs shortened to single centered words (prep, seat, mount,
   power, boot) after an earlier collision pass.

## Illustration briefs (shipped art)

Shared: cream `#fdf8f0` ground; navy linework with slightly imperfect strokes;
marker fills; tilted/haloed callout labels; 16:9; recurring character Sam in the
hero, strip, and first boot.

1. `pc-build-hero.svg` — flat lay of every part on a table before screwing.
2. `pc-build-exploded.svg` — the machine pulled apart along a line, labeled.
3. `pc-build-budget.svg` — pie doodle of the example split plus calculator note.
4. `pc-build-compatibility.svg` — socket/motherboard puzzle pair, DDR notches, crossed mismatch.
5. `pc-build-steps.svg` — five-panel build strip.
6. `pc-build-first-boot.svg` — powered case, glowing fans, happy screen.

## My calls (owner may veto)

- Category "Hardware" (new term); date 2026-12-31; filename
  `content/blog/how-to-build-your-first-pc-on-a-budget.md`.
- Tags (`pc building, budget, beginners, hardware`) kept in this doc only: the site
  has no tags taxonomy, and adding one is a config + template change the owner can
  request later.
- Cross-links added at build time: RAM vs. Storage in the memory paragraph,
  "Why We Hand Kids a Screwdriver" in the closing line.
- Caption styling inline on each `<figcaption>` rather than a shared CSS rule.

## Verification

- `python3 tests/test_site.py` → exit 0, all checks PASS.
- Built-page read-time label expected "5 min read" (within the owner's band).
- Rendered article screenshotted at desktop and phone widths, light and dark.