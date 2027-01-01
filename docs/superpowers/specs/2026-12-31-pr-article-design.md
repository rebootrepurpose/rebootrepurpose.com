# Prompt-writing article — design

Date: 2026-12-31
Slug: `how-to-write-a-good-prompt-for-an-ai-tool`
Status: PR open (branch `2026-12-31-how-to-write-a-good-prompt-for-an-ai-tool`)

## Intent

Twenty-second article in the student-voiced series and thirteenth in the AI
category. The owner's content spec asked for "How to Write a Good Prompt for
an AI Tool": a 1,100–1,250-word default band (~6-minute read) covering the
R-T-C-F recipe, weak-vs-better upgrades, power-ups (few-shot examples,
format, instruction/material separation, step decomposition), iteration,
learning prompts, a 5-step validation routine, privacy/bias/school-rules
safety, myths, common mistakes, a makeover challenge, analogy limits, and a
recap.

## Goals

- 1,100–1,250 clean prose words per the spec (1,246 delivered); the tighter
  850–950-word option was not requested, so the default band stands and no
  section was cut.
- Food-counter analogy held end to end, with the one-line "where the analogy
  breaks down" note (the helper can sound sure while being wrong; it does not
  truly understand you).
- Two path-only internal links (homework post, bias post) per the
  relref-regression guard.
- Six first-person hits: five inside quoted example prompts the spec lists
  verbatim ("like I'm 12", "What should I search"), one narrator hit — the
  quoted prompts make the 2–4 narrator-hit convention unreachably low here.
- Seven illustrations in the established sketch system; the privacy sign is
  the spec's optional seventh image and was included.
- Accuracy rules honored: no product or company names, no magic words, no
  guarantees, no statistics, results vary by tool and time, personal topics
  point to a trusted adult, UNESCO not needed here.

## Non-goals

- No named tools, no "best tool" claims, no medical/legal/mental-health
  advice.
- No invented citations or statistics.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- The weak-vs-better table is wide enough to overflow a 390px phone, so the
  content file wraps it in `<div style="overflow-x:auto;margin:1.5rem 0;">`
  (blank lines around it so goldmark parses the table inside the HTML
  block); the preview used the same wrapper via `.table-scroll`.
- Category AI; tags AI, prompting, study skills, research, digital
  citizenship-adjacent list recorded here (front matter carries categories
  only, site convention).

## Approaches considered

1. **R-T-C-F spine with food-counter analogy (chosen).** The spec's own
   recipe and analogy; every figure hangs off the counter, cards, bubbles,
   or a checklist.
2. **Chat-transcript framing (a conversation shown start to finish).**
   Rejected: the spec asks for recipes, tables, and lists; a single dialogue
   would crowd out the validation routine and safety sections.
3. **Myth-first structure (myths up front as the hook).** Rejected: the
   spec fixes the structure order and the hook is the space-blob contrast.

## Decisions left to the builder

- The copy-paste template renders as the site's styled `blockquote` (green
  left border) — the "highlighted box" the spec asks for, with no new CSS.
- Common mistakes (spec item 14) live inside the Myth-Busters section as a
  one-line "five fumbles" list, keeping the spec's 14-section structure.
- Preview-pass fixes carried into the finals: recipe cards got four color
  bands (one stray amber band replaced), loop labels moved clear of the
  circles and the dashed return arc, privacy-figure post removed and the
  three icons relabeled with even spacing.
- Final SVG names: `pr-hero`, `pr-order`, `pr-recipe`, `pr-bubbles`,
  `pr-loop`, `pr-checklist`, `pr-privacy`.

## Illustration briefs

1. `pr-hero.svg` — teen handing a glowing amber note to a boxy bot on the
   floor line. Labels *teen*, *glowing note*, *helper bot*.
2. `pr-order.svg` — dashed-split food counter: vague bubble with "?" and a
   scribbled plate vs. order ticket and exact plate with a green item.
   Labels *vague order*, *clear order*, *specificity does the heavy
   lifting*.
3. `pr-recipe.svg` — four ingredient cards R/T/C/F with blue/green/amber/
   tint bands, shelf line, constraints/examples tags. Header *the recipe*.
4. `pr-bubbles.svg` — generic chat: small tint bubble (weak) beside a larger
   blue bubble with white lines (better). Labels *weak*, *better*, footer
   *audience · format · length*.
5. `pr-loop.svg` — four circles chained by arrows, dashed return arc
   beneath; labels outside circles and arc.
6. `pr-checklist.svg` — clipboard poster, five green-checked boxes.
   Header *check it!* plus the five step labels.
7. `pr-privacy.svg` — floating *do not type this / in a prompt* sign above
   a shelf with key, name-tag, and school-card icons. Labels *passwords*,
   *private info*, *school records*.

## Verification

- Word count: 1,246 clean prose words (spec band 1,100–1,250); Hugo label
  "7 min read" measured with a temporary `zz-` content file (the template's
  count includes headings, table cells, figcaptions; ~6 min at 200 wpm).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  seven figure composites, horizontal overflow 0/0 after the table wrapper
  and the three figure fixes.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN
  on the Formspree placeholder).
- Build: `hugo -d` renders the post with six inline figures, the wrapped
  table, both internal links as relative anchors, and all seven SVGs present.