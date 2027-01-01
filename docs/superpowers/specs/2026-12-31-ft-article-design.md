# Safe free AI tools article — design

Date: 2026-12-31
Slug: `free-ai-tools-students-can-try-safely`
Status: PR open (branch `2026-12-31-free-ai-tools-students-can-try-safely`)

## Intent

Twenty-third article in the student-voiced series and fourteenth in the AI
category. The owner's content spec asked for "Free AI Tools You Can Try
Safely" (750–900 words, ~4–5 min): a six-point Gate Check (age/permission,
privacy, account needs, purpose, accuracy, honesty), a vetted table of six
learning tools with check-first notes, a balanced generic note on chatbots
and AI companions, red flags, an apples-vs-bananas mini project, myths,
analogy limits, recap, and a closing question.

## Goals

- 750–900 clean prose words per the spec (850 delivered); Hugo label
  "5 min read" confirmed with the temporary `zz-` recipe.
- Playground/lab/city-street analogy held end to end, with the one-line
  "where the analogy breaks down" note (rules and risks change over time;
  nobody can guarantee safety).
- Accuracy rules honored: no tool is "100% safe" ("lower risk", "designed
  for learning", "check first"); no exact age limits, prices, or caps —
  readers check each official site and ask a parent or guardian; school
  rules come first; no COPPA/FERPA/"approved" claims; no statistics.
- The vetted list names only the six approved tools (Google Teachable
  Machine, Code.org AI lessons like AI for Oceans, Machine Learning for
  Kids, MIT App Inventor AI tutorials, Scratch, Quick, Draw!) with a
  one-line reason and a check-first note; the chatbot paragraph stays
  fully generic — no company or product named beyond the vetted list.
- Three first-person hits; two path-only internal links (training-data and
  bias posts) in the mini-project section.
- Six illustrations in the established sketch system.

## Non-goals

- No ranking or recommending of chatbots or AI companions.
- No exact ages, prices, message caps, or compliance labels.
- No guarantees of safety.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- The four-column tools table is wrapped in
  `<div style="overflow-x:auto;margin:1.5rem 0;">` (blank lines around the
  markdown table) — the same phone-width convention as the prompt article;
  the preview used the same wrapper.
- Category AI; tags AI, online safety, student tools, digital literacy
  recorded here (front matter carries categories only).

## Approaches considered

1. **Gate-check spine with place analogy (chosen).** The spec's own
   analogy; figures hang off the gate, sign rack, benches, and bins.
2. **Tool-first structure (one section per vetted tool).** Rejected: the
   spec fixes the structure around the checklist and table, and six mini
   sections would exceed the word band.
3. **Myth-led hook (start with the three myths).** Rejected: the spec's
   hook is the pool-depth contrast and the myths close the piece.

## Decisions left to the builder

- The "safe means lower risk, never 100%" definition lands early (section
  2) so the accuracy rule frames everything after it.
- Common red flags double as the privacy reinforcement, with the
  do-not-type sign figure placed there rather than duplicating the
  prompt-article sign: four icons (name, address, school, password) and a
  distinct *keep these out* board.
- Preview-pass fixes carried into the finals: hero gate posts made
  symmetric around a narrowed lab box, gate-check boards spaced (w 88→80),
  bench label shortened to *ml for kids*, apples-figure dashed arrows
  re-aimed onto the bins.
- Final SVG names: `ft-hero`, `ft-places`, `ft-gate`, `ft-benches`,
  `ft-sign`, `ft-apples`.

## Illustration briefs

1. `ft-hero.svg` — teen with clipboard at an open gate; lab building with
   flask between the gate posts. Labels *teen*, *gate check*, *new lab*.
2. `ft-places.svg` — three dashed-separated panels: swing, flask on a
   bench, city buildings. Labels *playground*, *lab*, *city street*.
3. `ft-gate.svg` — sign rack, two rows of three boards on posts. Labels
   *age + permission*, *privacy*, *account*, *purpose*, *accuracy*,
   *honesty*; footer *read the signs at the gate*.
4. `ft-benches.svg` — six bench squares with simple icons. Labels *train
   models*, *ocean lessons*, *ml for kids*, *app blocks*, *coding basics*,
   *doodle guess*; header *the learning benches*.
5. `ft-sign.svg` — floating *keep these out / of prompts* sign above a
   shelf with name tag, house, school card, key. Labels *name*, *address*,
   *school*, *password*.
6. `ft-apples.svg` — model box with "?" sending dashed arrows to two bins;
   one missed example (amber crescent with ×) in the apple bin. Labels
   *apples*, *bananas*, *one example it misses*; header *test on new
   examples*.

## Verification

- Word count: 850 clean prose words (spec band 750–900); Hugo label
  "5 min read" measured with a temporary `zz-` content file.
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0/0; four figure fixes applied
  during the pass.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN
  on the Formspree placeholder).
- Build: `hugo -d` renders the post with five inline figures, the wrapped
  table, both internal links as relative anchors, and all six SVGs present.