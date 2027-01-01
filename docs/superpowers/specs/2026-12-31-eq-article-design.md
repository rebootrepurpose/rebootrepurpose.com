# Ethics-questions article — design

Date: 2026-12-31
Slug: `ethical-questions-every-teen-should-think-about-with-ai`
Status: PR open (branch `2026-12-31-ethical-questions-every-teen-should-think-about-with-ai`)

## Intent

Twenty-first article in the student-voiced series and twelfth in the AI
category. The owner's content spec asked for "Ethical Questions Every Teen
Should Think About with AI": six practical questions (honesty, fairness,
privacy, truth, credit, wellbeing) framed as a mirror-check habit, each
with a teen scenario, a why-it-matters line, and a try-this tip; plus a
quick table, a responsibility note, benefits balance, an open environment
question, friend-discussion prompts, myth-free myth-busting via open
debates, analogy limits, and a recap.

## Goals

- 800–950 words of clean prose per the spec (857 delivered) with the Hugo
  label at 4–5 minutes; trims landed in the intro and example lines first,
  keeping all six questions intact per the spec's pacing note.
- Mirror-check analogy held end to end; one path-only internal link to the
  deepfakes post (the relref regression guard keeps links path-only).
- First-person student voice carried by the question headings, 3
  `I`/`my`/`me` hits; no humor and no emoji in the wellbeing section.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. Warm, hopeful imagery in the
  wellbeing figure; no real people, no realistic faces, no scary robots.
- Grounding rules: UNESCO Recommendation mentioned once (193 countries,
  2021); contested issues (ownership, environment) stay open debates; the
  companion-chatbot concerns read as expert advice, not proven outcomes;
  no company names, no lawsuits, no statistics, no legal conclusions; 988
  given gently with a local-resources pointer.

## Non-goals

- No political sides and no claims about what the law is.
- No diagnostic or medical language about screen time or chatbots.
- No fear-based language; risks honest, benefits balanced.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags AI, ethics, privacy, digital citizenship, students.
  Front matter carries categories only (site convention); tags recorded
  here.

## Approaches considered

1. **Mirror-check spine (chosen).** The spec's own analogy: six mirrors,
   one per question, pre-drive check habit; every figure hangs off a
   mirror, sign, or warm human moment.
2. **Rule-list framing (six dos and don'ts).** Rejected: reads preachy and
   implies fixed rules, which the spec explicitly avoids.
3. **Case-study chain (one teen's week).** Rejected: invented personal
   experiences risk overclaiming, and the spec forbids supporting them.

## Decisions left to the builder

- The wellbeing section carries the 988 line and the local-resources
  pointer with no humor and no emoji, per the voice rules.
- The environment sentence stays number-free ("no fixed numbers here").
- Preview-pass fixes carried into the finals: the fair mirror's zigzag
  re-centered from x=50 to x=94, and the *phone aside* label nudged from
  x=241 to x=246 to clear the amber figure's edge.
- Final SVG names: `eq-hero`, `eq-mirrors`, `eq-homework`, `eq-fake`,
  `eq-credit`, `eq-wellbeing`.

## Illustration briefs

1. `eq-hero.svg` — teen at the floor line beside a pause-sign board; six
   small tinted mirrors at right, each with a distinct mini icon. Labels
   *teen*, *pause sign*, *six mirrors*.
2. `eq-mirrors.svg` — six mirror frames with icons (dot, zigzag, amber
   square, ring, blue tag, double dot). Labels *honest*, *fair*,
   *private*, *true*, *credit*, *wellbeing* (8px), plus *one mirror per
   question*.
3. `eq-homework.svg` — ruled notebook, helper bot, and an amber note
   reading *say how you used it*; label *disclose the help*.
4. `eq-fake.svg` — two photo frames flanking a rotated amber tag reading
   *maybe fake?*; label *pause before sharing*.
5. `eq-credit.svg` — shelf of six mixed-color cards with a post-mounted
   *credit and ask* sign; labels *creators' shelves*, *ask + credit*.
6. `eq-wellbeing.svg` — three seated figures with a dotted speech bubble
   and a phone lying aside; labels *phone aside*, *talk it through*.

## Verification

- Word count: 857 clean prose words; Hugo label "5 min read" (measured with
  a temporary `zz-` content file at the final count).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths; two
  legibility fixes applied during the pass.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN
  on the Formspree placeholder).
- Build: `hugo -d` renders the post with five inline figures, the
  path-only internal link as a relative anchor, and all six SVGs present.