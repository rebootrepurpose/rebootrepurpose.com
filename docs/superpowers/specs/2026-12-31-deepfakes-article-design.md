# Deepfakes article — design

Date: 2026-12-31
Slug: `deepfakes-how-to-spot-fake-videos`
Status: PR open (branch `2026-12-31-deepfakes-how-to-spot-fake-videos`)

## Intent

Eighteenth article in the student-voiced series and ninth in the AI
category. The owner's content spec asked for a sensitive-topic piece on
deepfakes: what they are (forgery analogy), why they matter, visual and
audio clues with a reliability warning, the SIFT verification routine, a
situation table, a calm support section with U.S. removal resources,
protection habits, myth-busters, analogy limits, and a recap. Sensitive
rules: no named creating apps, no real people or incidents, no explicit
content, victim-blame placed on creators and sharers, no invented
statistics.

## Goals

- 850–1,000 words of clean prose per the spec (901 delivered) with the
  Hugo label at 5 minutes; the spec's own 200 wpm math on the prose is
  ~4.5 min, and the label counts headings, table cells, and captions.
- Support section protected from trimming: the spec says to shorten the
  spot-the-signs section first if trimming is needed; all trims landed in
  the clues phrasing, myths, and recap instead.
- First-person student voice, 3 `I`/`my`/`me` hits; light humor early only,
  none in the support section.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. No real or realistic faces.
- Path-only markdown links for any internal links (relref regression guard);
  this draft needed no internal links.

## Non-goals

- No named creating apps, platforms' internal tools, companies, or real
  incidents.
- No legal advice beyond the stated harm-and-illegality fact.
- No fear-based language; detection tools stay "one clue, not proof."

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags deepfakes, AI, online safety, media literacy. Front
  matter carries categories only (site convention); tags recorded here.
- Sensitive-content rules from the owner's spec: plain terms only ("fake
  intimate images"), no explicit depiction, responsibility on creators.

## Approaches considered

1. **Forgery/bill spine (chosen).** The spec's own analogy: genuine video
   carries history, a deepfake copies the look without it; every figure
   hangs off that pair (original vs forgery face, clue poster, SIFT path).
2. **Spot-the-difference game framing.** Rejected: implies eyes can win,
   contradicting the core "you can't rely on your eyes alone" message.
3. **Myth-first structure.** Rejected: readers need the definition and
   analogy anchor before myth-busting lands.

## Decisions left to the builder

- Four myth-busters follow the spec's content list ("I can always tell",
  "only celebrities are targeted", "if it's fake it's harmless", "AI
  detectors prove everything") rather than the structure note's count of
  three; the owner was offered the fold-in via the editor's checklist.
- The amber stamp on the clue poster needs its fill in an inline style:
  the shared `.sk-label` class paints ink over presentation attributes.
- Final SVG names: `df-hero`, `df-real-forged`, `df-clues`, `df-sift`,
  `df-pause`, `df-support`.
- Support-section resources (TAKE IT DOWN Act, NCMEC Take It Down,
  CyberTipline, StopNCII) stay verbatim-accurate; the editor's checklist
  carries the verify-at-publish items.

## Illustration briefs

1. `df-hero.svg` — tinted video screen with play triangle on a stand;
   magnifying glass; green-hoodie character on the floor line. Labels
   *the clip*, *look closer*.
2. `df-real-forged.svg` — two round faces: steady smile versus doubled
   ghost outline with glitch ticks. Labels *the original*, *the forgery*.
3. `df-clues.svg` — white doodle poster with three checklist rows and a
   rotated amber stamp reading *not always reliable*; label *look, but
   verify*.
4. `df-sift.svg` — ground line with four numbered signposts. Labels *stop*,
   *source*, *coverage*, *original*.
5. `df-pause.svg` — phone with an amber stop circle reading *stop* and a
   raised hand. Label *pause before you share*.
6. `df-support.svg` — save / tell / report icons above three seated
   figures at a table; bottom label *together*.

Preview-pass note: no geometry fixes were needed; the stamp fill styling
was the only catch, handled before the finals.

## Verification

- Word count: 901 clean prose words; Hugo label "5 min read" (measured with
  a temporary `zz-` content file and a build).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN
  on the Formspree placeholder).
- Build: `hugo -d` renders the post with all six SVGs present in the output.