# Training-data article — design

Date: 2026-12-31
Slug: `what-is-training-data`
Status: PR open (branch `2026-12-31-what-is-training-data`)

## Intent

Nineteenth article in the student-voiced series and tenth in the AI
category. The owner's content spec asked for "What Is Training Data?":
the definition, data types, labeled vs unlabeled data, where data comes
from, quality (garbage in, garbage out), quantity vs quality, the
three-way train/validation/test split, overfitting, the bias link,
privacy/consent/ownership debates without legal conclusions, chatbot
scale, student tips, myth-busters, and a hands-on tiny-dataset idea.

## Goals

- 750–900 words of clean prose per the spec (885 delivered) with the Hugo
  label at 4–5 minutes; the label re-measured at the final count with a
  temporary `zz-` file ("5 min read").
- Study-materials analogy held end to end: textbook, answer key, practice
  quizzes, final exam, typos-as-errors, memorizing-practice overfitting.
- First-person student voice, 2 `I`/`my`/`me` hits; light humor early only.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. No humanoid robots, no
  glowing brains, no realistic faces.
- Path-only markdown links for any internal links (relref regression guard);
  this draft needed no internal links.

## Non-goals

- No named companies, products, or kid-friendly tools (tools change).
- No legal conclusions about copyright or consent; debates stay open.
- No math, percentages as rules, or invented statistics.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags AI, machine learning, data, beginners. Front matter
  carries categories only (site convention); tags recorded here.

## Approaches considered

1. **Study-materials spine (chosen).** The spec's own analogy: the example
   stack as textbook, labels as answer key, validation as practice
   quizzes, test set as the sealed final exam; every figure hangs off it.
2. **Library/archive framing.** Rejected: books-on-shelves loses the
   exam-half of the analogy (validation vs test) and the student's own
   study habit.
3. **Factory/assembly-line framing.** Rejected: reads as industrial scale,
   too distant for grades 6–12 and harder to draw friendly.

## Decisions left to the builder

- The types list carries five bullets (images, text, audio, video,
  numbers) per the content item, while the figure shows four icons — the
  spec's planned image count for icons.
- Overfitting sits immediately after the three-piles table: the failure
  mode reads best next to the sealed-exam explanation.
- Preview-pass fixes carried into the finals: the quiz-card check switched
  from green to white (green-on-green invisible) and the *ask first* sign
  board widened from 52 to 60 units so the 9px text clears both edges.
- Final SVG names: `td-hero`, `td-types`, `td-labels`, `td-garbage`,
  `td-piles`, `td-privacy`.
- Generation-script guard added this cycle: the content generator asserts
  five inline figures before writing, after a dropped-placeholder scare on
  the deepfakes cycle.

## Illustration briefs

1. `td-hero.svg` — tall stack of tinted picture cards on the floor line
   with the boxy bot reaching one arm toward it. Labels *the pile*,
   *the learner*; header *study stack*.
2. `td-types.svg` — four seated icons: photo frame, ruled text card,
   speaker with arc, number card *123*. Labels *images*, *text*,
   *audio*, *numbers*.
3. `td-labels.svg` — three white example cards with tiny doodles and tinted
   tags *cat*, *dog*, *bird*; label *labels name each example*.
4. `td-garbage.svg` — messy leaning stack beside a clean aligned stack on
   the floor line. Labels *messy pile*, *clean pile*.
5. `td-piles.svg` — blue textbook, green quiz card with white check, amber
   exam sheet with ruled lines. Labels *textbook*, *quizzes*, *final exam*.
6. `td-privacy.svg` — two toggle pills (white knob, green knob) with label
   *your settings*; post-mounted sign reading *ask first*.

## Verification

- Word count: 885 clean prose words; Hugo label "5 min read" (measured with
  a temporary `zz-` content file at the final count).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths; two
  legibility fixes applied during the pass.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN
  on the Formspree placeholder).
- Build: `hugo -d` renders the post with five inline figures and all six
  SVGs present in the output.