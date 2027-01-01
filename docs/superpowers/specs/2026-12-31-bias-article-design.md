# Bias-in-AI article — design

Date: 2026-12-31
Slug: `bias-in-ai-why-the-data-matters`
Status: PR open (branch `2026-12-31-bias-in-ai-why-the-data-matters`)

## Intent

Seventeenth article in the student-voiced series and eighth in the AI
category. The owner's content spec asked for bias in AI explained through a
cookbook analogy: where unfair patterns sneak into training data (four
sources), why biased results hurt people, what teams do about it, what a
student can do, myth-busters, where the analogy breaks down, and a recap.

## Goals

- 750–900 words of clean prose (782 delivered) so the read-time label lands
  at 4–5 minutes (Hugo's `.WordCount` counts headings, table cells, and
  figcaptions).
- First-person student voice with 2 `I`/`my`/`me` hits, per house
  convention; respectful of readers who will meet biased tools themselves.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. Friendly shapes only.
- Path-only markdown links for any internal links (the relref regression on
  Hugo 0.172.2 keeps the `internal-links` test guard); this draft needed no
  internal links.

## Non-goals

- No named products, datasets, statistics, or fairness metrics.
- No math beyond counting cards on a shelf.
- No alarmist tone — fixes are habits and iterations, not verdicts.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags AI, bias, fairness, data, beginners. Front matter
  carries categories only (site convention); tags recorded here.

## Approaches considered

1. **Cookbook/recipe-collection spine (chosen).** Training data as a
   cookbook collection keeps every spec item — sources, fixes, myths —
   expressible as shelf cards, labels, and tasters, and gives the figures
   countable content ("whose cooking is missing").
2. **Photo-album analogy.** Rejected mid-draft: albums are less countable
   than shelves of cards, and the "one place's lunch" hook already covers
   the perception angle.
3. **Courtroom/fairness framing.** Rejected: heavier vocabulary for a
   student audience and no natural floor-line geometry.

## Decisions left to the builder

- The four-source table stays kid-level ("uneven piles", "old patterns");
  no sampling or measurement jargon in the prose.
- The "honest limits" paragraph sits between the five-action list and the
  toolkit figure: fixes are habits, not checkboxes.
- Final SVG names: `bias-hero`, `bias-shelves`, `bias-sources`,
  `bias-tasting`, `bias-toolkit`, `bias-report`.
- Preview-pass fix carried into the finals: toolkit figure icons and labels
  re-spaced to even thirds (x 60 / 160 / 260) so the three 9px labels read
  separately.

## Illustration briefs

1. `bias-hero.svg` — open cookbook on the floor line with three identical
   amber recipe cards fanned out of its top; confused boxy bot with "?"
   above its head. Labels *the cookbook*, *the bot*.
2. `bias-shelves.svg` — two shelf frames; left all-amber cards with a
   deliberately short bottom row, right mixed amber/blue/green cards.
   Labels *one place only*, *many places*.
3. `bias-sources.svg` — 2×2 doodles: uneven piles of circles, clock face,
   speech bubble with eye dot, ruler with ticks. Labels *uneven piles*,
   *old patterns*, *opinion notes*, *what we measure*.
4. `bias-tasting.svg` — three colored bowls on the floor line with the bot
   reaching one arm to the green bowl. Label *taste from many kitchens*.
5. `bias-toolkit.svg` — cascading colored cards, checked checklist, and
   eye at even thirds. Labels *varied data*, *test across groups*,
   *human review*, plus *and say what it can't do*.
6. `bias-report.svg` — Sam raising one hand on the floor line beside a
   *report it* speech bubble. Label *speak up*.

## Verification

- Word count: 782 clean prose words; Hugo label "5 min read" (measured with
  a temporary `zz-` content file and a build).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN
  on the Formspree placeholder).
- Build: `hugo -d` renders the post with all six SVGs present in the output.