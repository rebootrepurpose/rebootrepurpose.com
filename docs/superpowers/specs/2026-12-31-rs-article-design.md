# Recommendation-systems article — design

Date: 2026-12-31
Slug: `how-recommendation-systems-pick-videos-for-you`
Status: PR open (branch `2026-12-31-how-recommendation-systems-pick-videos-for-you`)

## Intent

Twentieth article in the student-voiced series and eleventh in the AI
category. The owner's content spec asked for "How Recommendation Systems
Pick Videos for You": the librarian analogy (giant library, clues, narrow
then rank, feedback loop, filter-bubble corner), signals in plain terms,
the machine-learning link to training data, engagement vs satisfaction,
bubbles and mistakes with hedged research claims, teen control tips,
privacy habits, the creator side, myth-busters, and the good side of
discovery.

## Goals

- 750–900 words of clean prose per the spec (868 delivered) with the Hugo
  label at 4–5 minutes; re-measured at the final count ("5 min read").
- Study-and-library analogy held end to end; one path-only internal link
  to the training-data post (the relref regression guard keeps links
  path-only).
- First-person student voice, 3 `I`/`my`/`me` hits; light humor early only.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. Generic made-up screens, no
  real logos, no scary robots.
- Accuracy rules: platform statements attributed ("YouTube's help pages
  say…"), no exact weights or signal counts, no medical claims, no
  invented statistics, named apps as examples only.

## Non-goals

- No secret ranking formulas or marketing-blog "hack the algorithm"
  claims.
- No mental-health or addiction claims about screen time.
- No future predictions; the filter-bubble strength stays hedged.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags AI, recommendation systems, algorithms, media
  literacy. Front matter carries categories only (site convention); tags
  recorded here.

## Approaches considered

1. **Librarian/library spine (chosen).** The spec's own analogy maps every
   content item: clues as shelf pulls, candidate generation as pulling a
   few hundred books, ranking as sorting the pile, the loop as teaching,
   the bubble as a library corner.
2. **DJ-reading-the-room framing.** Rejected mid-draft: the room's energy
   is harder to draw as static cards on a shelf line, and the library
   already carries scale (millions of shelves).
3. **Funnel-only structure (narrow-then-rank as the whole spine).**
   Rejected: leaves the feedback loop and control habits without a home.

## Decisions left to the builder

- One named platform (YouTube) appears only in the attributed help-page
  sentence; every other app reference stays generic.
- The good side of discovery closes the "Bubbles and mistakes" section so
  the piece balances narrowing with opening.
- Preview-pass fixes carried into the finals: funnel top bar widened
  60→68 units, loop node labels moved outside their circles, and
  control-panel labels set to 8px so the three read separately.
- Final SVG names: `rs-hero`, `rs-clues`, `rs-funnel`, `rs-loop`,
  `rs-bubble`, `rs-control`.

## Illustration briefs

1. `rs-hero.svg` — librarian (round head, hair arc, green body) with a
   tinted phone at left; four tinted video cards stacked at right on the
   floor line. Labels *the librarian*, *the shelf tower*.
2. `rs-clues.svg` — four tinted chips *watch*, *like*, *skip*, *search*
   linked by arrows on the ground line; label *every tap leaves a clue*.
3. `rs-funnel.svg` — three shrinking bars *millions*, *hundreds*, *your
   top 5* with down chevrons; label *narrow, then rank*.
4. `rs-loop.svg` — three plain nodes joined by curved arrows with
   chevrons; labels outside: *watch*, *learn*, *show more*.
5. `rs-bubble.svg` — library shelf with mixed cards at left and an
   ellipse enclosing three same-amber cards at right; labels *the
   library*, *only similar books*.
6. `rs-control.svg` — white panel with reset arrow, slashed circle, and
   steaming mug; 8px labels *clear history*, *not interested*, *take
   breaks*; bottom line *names differ by app — check settings*.

## Verification

- Word count: 868 clean prose words; Hugo label "5 min read" (measured with
  a temporary `zz-` content file at the final count).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths; three
  legibility fixes applied during the pass.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN
  on the Formspree placeholder).
- Build: `hugo -d` renders the post with five inline figures, the
  path-only internal link as a relative anchor, and all six SVGs present.