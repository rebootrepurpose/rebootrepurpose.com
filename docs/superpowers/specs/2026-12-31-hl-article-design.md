# AI-hallucination article — design

Date: 2026-12-31
Slug: `what-is-an-ai-hallucination-and-how-to-avoid-it`
Status: PR open (branch `2026-12-31-what-is-an-ai-hallucination-and-how-to-avoid-it`)

## Intent

Twenty-fourth article in the student-voiced series and fifteenth in the AI
category. The owner's content spec asked for "What Is an AI Hallucination,
and How Do You Spot and Avoid One?" (800–950 words, ~4–5 min): the
confident-bluffer analogy, the definition with expert synonyms, three
teen-friendly examples plus image/video wrongness, the six kid-friendly
causes, red flags, the five-step Catch It routine, Prevent It prompt habits
with a sample-prompt table, where hallucinations matter most, a bluff-test
experiment, myths, analogy limits, recap, and a closing question.

## Goals

- 800–950 clean prose words per the spec (856 delivered); Hugo label
  "5 min read" confirmed with the temporary `zz-` recipe.
- Confident-bluffer analogy held end to end (pop quiz, bluff, filling in
  what sounds right; fix = textbook sources + permission to say "I'm not
  sure" + a teacher who checks), with the one-line analogy-breaks note: a
  student knows when they're bluffing, an AI doesn't know what's true.
- Five first-person hits: two narrator hits plus three inside spec-quoted
  phrases ("I don't know" twice, "I'm not sure").
- Accuracy rules honored: definition as confident-sounding false/made-up/
  unsupported output with the fabrication/confabulation synonyms; the word
  explained as a metaphor; hallucinations reduced but never eliminated; no
  frequency, no rankings, no company names, no statistics; the courts-and-
  schools harm line kept general and unnamed; health/law/safety point to a
  trusted adult or professional.
- Six illustrations in the established sketch system; the catch-path step
  labels at 7.5px to keep the five gaps open.

## Non-goals

- No named cases, people, organizations, models, or products.
- No hallucination-rate statistics.
- No health, legal, or safety advice from the AI itself.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- The sample-prompt table is wrapped in
  `<div style="overflow-x:auto;margin:1.5rem 0;">` (blank lines around the
  markdown table) — the phone-width convention now used by three articles.
- Category AI; tags AI, hallucinations, fact-checking, digital literacy
  recorded here (front matter carries categories only).

## Approaches considered

1. **Bluffer-analogy spine (chosen).** The spec's own analogy; figures hang
   off the quiz desk, example cards, word tiles, step path, and magnifier.
2. **Myth-first framing.** Rejected: the spec fixes the hook (imagine
   asking for sources) and the myth section closes the piece.
3. **Case-study walkthrough (one fake citation chased end to end).**
   Rejected: naming or inventing a case would brush the no-named-cases
   rule, and the six-cause list needs its own section anyway.

## Decisions left to the builder

- The courts-and-schools harm sentence lands in "When It Matters Most,"
  unnamed and checkable, so the accuracy rule shows its effect without
  naming anything.
- The weak prompts in the sample table avoid first-person pronouns
  ("Explain the 1848 treaty.", "Find a quote about oceans.") to keep the
  hit count at five.
- Preview-pass fixes carried into the finals: hero labels spaced
  (pop quiz / confident bot / bluff bubble), *broken link* shortened to
  *dead link* to clear the card edge, the why-figure bot lowered so its
  antenna stops at the dashed gap tile, catch-path labels at 7.5px.
- Final SVG names: `hl-hero`, `hl-cards`, `hl-why`, `hl-path`,
  `hl-bubbles`, `hl-magnifier`.

## Illustration briefs

1. `hl-hero.svg` — confident boxy bot at a pop-quiz paper, speech bubble of
   three "?" beside its head. Labels *pop quiz*, *confident bot*, *bluff
   bubble*.
2. `hl-cards.svg` — three shelf cards: book with spine, calendar with a
   scribbled date, two chain links with a break mark. Labels *fake book*,
   *wrong date*, *dead link*; header *too good to be true*.
3. `hl-why.svg` — four filled word tiles, a dashed empty tile labeled
   *rare fact*, small bot beneath the gap. Labels *likely tiles*, *the
   gap*; header *predicting the next word*.
4. `hl-path.svg` — five numbered circles chained by arrows with 7.5px
   labels. Labels *sources*, *check facts*, *lateral tabs*, *uncertainty*,
   *fresh chat*; footer *five steps, one clue each*.
5. `hl-bubbles.svg` — small tint bubble with one line and "?" (weak) beside
   a larger blue bubble with three white lines (better). Labels *weak*,
   *better*; footer *material · permission · one question*.
6. `hl-magnifier.svg` — citation card with a lens circle over the lines,
   handle down to a small hand. Labels *citation*; footer *check the
   source*.

## Verification

- Word count: 856 clean prose words (spec band 800–950); Hugo label
  "5 min read" measured with a temporary `zz-` content file.
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0/0; four figure fixes applied
  during the pass.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN
  on the Formspree placeholder).
- Build: `hugo -d` renders the post with five inline figures, the wrapped
  table, both internal links as relative anchors, and all six SVGs present.