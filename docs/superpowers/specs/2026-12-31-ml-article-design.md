# Machine learning pet-training article — design

Date: 2026-12-31
Slug: `what-machine-learning-means-pet-training-example`
Status: merged via PR (branch `2026-12-31-what-machine-learning-means-pet-training-example`)

## Intent

Twelfth article in the student-voiced explainer series and second in the AI
category after the chatbot post. The owner's content spec asked for a plain
introduction to machine learning anchored on one extended analogy: training a
puppy (named Biscuit) with treats instead of writing rules. The post must
cover the three learning types (supervised, unsupervised, reinforcement),
overfitting, biased data, common myths, and a hands-on next step
(Teachable Machine), while staying inside the series' house style.

## Goals

- 750–900 words of clean prose so Hugo's read-time label lands at 4–5 minutes
  (Hugo's `.WordCount` counts headings, table cells, and figcaptions).
- First-person student voice with 2–4 case-insensitive `I/my/me` hits.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke, no humanoid robots or glowing
  brains. Recurring characters: Sam (teen, green hoodie) and puppy Biscuit.
- Internal links to the two existing AI posts as path-only markdown links,
  so the AI cluster cross-references itself with real anchors.
- Category AI; tags machine learning, AI, beginners, tech literacy.

## Non-goals

- No math, no code, no neural-net internals beyond the name.
- No exact percentages or invented measurements (unlike the chatbot post).
- No tool tutorial for Teachable Machine — one paragraph, permission noted.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on push
  to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Listing tie-break: same-date posts sort alphabetically, so this post leads
  listing page 3.

## Approaches considered

1. **Pet-training analogy as the single spine (chosen).** Every abstract ML
   term gets a Biscuit counterpart (examples = practice sits, model = habit,
   testing = the park, overfitting = living-room-only sitting). One analogy
   kept the ten required content items coherent at 775 words.
2. **Parallel examples (spam + photos + games).** Rejected: three analogies
   split the word budget and read as a list rather than a story.
3. **History-first framing (perceptron anecdote).** Rejected: dates and
   names push the reading level above the series' beginner band.

## Decisions left to the builder

- Puppy named Biscuit (spec allowed any name); she is amber with one folded
  ear so she reads distinctly from Sam in every figure.
- The "new-place test" phrasing for generalization, used in the loop,
  overfitting, and recap sections as the article's guardrail motif.
- Final SVG names: `ml-hero`, `ml-rules-treats`, `ml-loop`, `ml-three-ways`,
  `ml-overfitting`, `ml-try-it`.

## Illustration briefs

1. `ml-hero.svg` — teen trainer, boxy robot model, and puppy on one floor
   line with a treat between robot and puppy; labels *the trainer*,
   *the model*, *the puppy*.
2. `ml-rules-treats.svg` — rulebook crossed out with an amber X (*exact
   rules*) beside a treat jar (*feedback*); header *which works?*
3. `ml-loop.svg` — dashed circle, five white nodes (data, train, model,
   test, improve), arrowheads, *the loop* at center.
4. `ml-three-ways.svg` — three panels under *three ways*: tagged photos
   (*labels*), sorted toy-dot piles (*piles*), treat with arrow (*rewards*).
5. `ml-overfitting.svg` — puppy seated on the floor of a solid room
   (*only here*) while a dashed empty room waits elsewhere (*?*); header
   *sits in the living room only*.
6. `ml-try-it.svg` — kid at a desk, laptop with example photos and a
   sparkle; labels *with an adult*, *show examples*, *watch it learn*.

Preview-pass fixes carried into the finals: hero treat moved out from under
the robot so it reads as a treat on the floor; hero puppy's head connected to
its body and tail attached; hero characters seated on the floor line; the
overfitting puppy seated on its room floor; the kid and laptop seated on the
desk line.

## Verification

- Word count: 775 clean prose words; Hugo label "5 min read" (measured with a
  temporary `zz-` content file and a build).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths.
- Tests: `python3 tests/test_site.py` (13 checks; one known deferred WARN on
  the Formspree placeholder).
- Build: `hugo -d` renders the post with both internal links as `<a>`
  anchors (relative hrefs) and all six SVGs present in `public/`.
- Internal-link regression found during this cycle: Hugo 0.172.2's `relref`
  shortcode emits the target's permalink as plain text instead of an anchor
  (verified on the live merged posts and with a minimal repro). Path-only
  markdown links render correctly under `relativeURLs = true`, so this post
  uses them. A site-wide sweep of the remaining `{{< relref >}}` usages in
  `content/blog/` is queued as a follow-up PR.