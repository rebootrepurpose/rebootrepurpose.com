# AI-homework article — design

Date: 2026-12-31
Slug: `how-to-use-ai-for-homework-without-cheating`
Status: merged via PR (branch `2026-12-31-how-to-use-ai-for-homework-without-cheating`)

## Intent

Sixteenth article in the student-voiced series and seventh in the AI
category. The owner's content spec asked for a practical line-drawing
between using AI as a learning helper and passing off AI work: the
tutor-versus-stand-in analogy grounded in a workout metaphor, a
green/yellow/red traffic-light guide, a four-step routine, learning
prompts, accuracy and privacy cautions, three myths, and a self-test.

## Goals

- 750–900 words of clean prose (775 delivered) so the read-time label lands
  at 4–5 minutes (Hugo's `.WordCount` counts headings, table cells, and
  figcaptions).
- First-person student voice, respectful of readers who want to do the
  right thing; no invented rules for specific schools.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. Friendly shapes only; one
  terracotta lamp (`#cf6a4e`) extends the palette for the red light.
- Path-only markdown links for any internal links (the relref regression on
  Hugo 0.172.2 keeps the `internal-links` test guard); this draft needed no
  internal links.

## Non-goals

- No named products, statistics, or claims about any school's rules.
- No detector forensics; myths stay short.
- No preachy tone — the self-test is a question, not a verdict.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags AI, homework, study tips, academic integrity.

## Approaches considered

1. **Workout/tutor spine (chosen).** Homework-as-workout with tutor vs.
   stand-in keeps all ten spec items coherent at 775 words and lets the
   traffic-light table and four-step routine reuse the same vocabulary.
2. **Policy-first framing.** Rejected: anxious readers need the analogy
   anchor before rules; rule zero follows the hook instead.
3. **Case-study comparisons (good vs. bad submissions).** Rejected: invented
   student examples risk feeling like named real people.

## Decisions left to the builder

- The traffic-light table doubles the green zone across two rows so both
  practice and post-attempt feedback are shown.
- "Rule zero" precedes the guide: policy first, analogy second, with the
  analogy-limits line closing the loop.
- Final SVG names: `hw-hero`, `hw-gym`, `hw-light`, `hw-routine`,
  `hw-prompts`, `hw-selftest`.

## Illustration briefs

1. `hw-hero.svg` — student at the desk line with an open notebook while a
   helper bot points at the work; labels *you*, *helper bot*.
2. `hw-gym.svg` — two panels: tutor figure with an *explain* speech bubble
   beside a watching face and a barbell; labels *gym time*, *tutor*,
   *stand-in*.
3. `hw-light.svg` — three-lamp traffic light (green / amber / terracotta)
   with zone labels; labels *which zone?*, *usually fine*, *ask first*,
   *cheating*.
4. `hw-routine.svg` — four signposts on a ground line; labels *the routine*,
   *1 try*, *2 hint*, *3 redo*, *4 check*.
5. `hw-prompts.svg` — three staggered speech-bubble cards; labels *ask it
   this way* plus the three prompts.
6. `hw-selftest.svg` — clipboard with three green-checked rows; labels *one
   question*, *explain it alone*, *no AI open*, *credit where due*.

Preview-pass fixes carried into the finals: self-test labels nudged from
x=232 to x=242 so they clear the clipboard edge.

## Verification

- Word count: 775 clean prose words; Hugo label "5 min read" (measured with a
  temporary `zz-` content file and a build).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN on
  the Formspree placeholder).
- Build: `hugo -d` renders the post with all six SVGs present in `public/`.