# AI-and-jobs article — design

Date: 2026-12-31
Slug: `is-ai-going-to-take-my-job`
Status: merged via PR (branch `2026-12-31-is-ai-going-to-take-my-job`)

## Intent

Fifteenth article in the student-voiced series and sixth in the AI category.
The owner's content spec asked for a calm, realistic take on job anxiety:
AI changes how many jobs work, the exact shape is hard to predict, and
students can build skills that stay useful. The anchor analogy is a power
tool in a workshop: a job is a bundle of tasks, AI speeds up some tasks, and
the worker stays the craftsperson who chooses, checks, and owns the result.

## Goals

- 750–900 words of clean prose (785 delivered) so the read-time label lands
  at 4–5 minutes (Hugo's `.WordCount` counts headings, table cells, and
  figcaptions).
- First-person student voice with 2–4 case-insensitive `I/my/me` hits,
  reassuring without false promises.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. No scary robots; friendly,
  hopeful shapes only.
- Path-only markdown links for any internal links (the relref regression on
  Hugo 0.172.2 keeps the `internal-links` test guard); this draft needed no
  internal links.

## Non-goals

- No invented statistics, named studies, companies, job numbers, or dates.
- No predictions — uncertainty is stated honestly instead.
- No doom framing; no false reassurance.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags AI, careers, future of work, students.

## Approaches considered

1. **Power-tool spine (chosen).** Job-as-bundle + tool-as-helper keeps the
   metaphor unbroken across all nine spec items at 785 words and lets the
   comparison table and starter plan reuse the same vocabulary.
2. **Interview/panel framing (multiple voices).** Rejected: the spec wants
   one student voice, and quoting experts risks invented quotes.
3. **Myth-first structure.** Rejected: anxious readers need the calm frame
   (bundle + tool) before the myth-busters land.

## Decisions left to the builder

- The strengths table pairs "AI moves fast at" with "AI still needs a
  person" so neither column reads as a verdict for life.
- "Paths to peek at" describes healthcare, trades, teaching, engineering,
  and art as how AI *might* help — never guarantees.
- An emotional-note section ("It's okay to feel uncertain") carries the
  spec's reassuring register explicitly.
- Final SVG names: `job-hero`, `job-bundle`, `job-tools-timeline`,
  `job-strengths`, `job-skills-backpack`, `job-signpost`.

## Illustration briefs

1. `job-hero.svg` — teen at the workbench line beside a friendly power tool
   resting on the bench; labels *you*, *a helper tool*.
2. `job-bundle.svg` — seven task cards, three wearing small amber AI
   badges; labels *a job = a bundle*, *some tasks wear the AI badge*.
3. `job-tools-timeline.svg` — calculator, camera, spreadsheet as three
   stops on one timeline line; labels *tools changed jobs* and each tool.
4. `job-strengths.svg` — person and small boxy AI helper seated on one floor
   line; labels *different strengths*, *a person*, *an AI helper*.
5. `job-skills-backpack.svg` — amber backpack with pocket and three chips
   above (bulb, three dots, question mark); labels *thinking*, *teamwork*,
   *curiosity*, *pack it daily*.
6. `job-signpost.svg` — post with two boards on a ground line; labels
   *starter plan*, *basics*, *try + check*.

Preview-pass fixes carried into the finals: hero power tool seated on the
bench line; backpack label row spread (x 90 / 160 / 230) so *thinking*,
*teamwork*, and *curiosity* read clear of each other.

## Verification

- Word count: 785 clean prose words; Hugo label "5 min read" (measured with a
  temporary `zz-` content file and a build).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN on
  the Formspree placeholder).
- Build: `hugo -d` renders the post with all six SVGs present in `public/`.