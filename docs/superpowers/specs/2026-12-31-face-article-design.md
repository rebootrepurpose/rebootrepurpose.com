# Face recognition article — design

Date: 2026-12-31
Slug: `how-ai-recognizes-faces-in-photos`
Status: merged via PR (branch `2026-12-31-how-ai-recognizes-faces-in-photos`)

## Intent

Thirteenth article in the student-voiced series and fourth in the AI
category. The owner's content spec asked for a plain introduction to face
recognition anchored on one consistent analogy: a "face fingerprint" — a
sketch artist's character description turned into numbers. The post must
cover detection vs. recognition, pixel grids, landmarks, embeddings,
matching with thresholds, everyday uses, limits and fairness, privacy and
consent, two myths, and smart-use tips, while staying in the series' house
style.

## Goals

- 750–900 words of clean prose (874 delivered) so the read-time label lands
  at 4–5 minutes (Hugo's `.WordCount` counts headings, table cells, and
  figcaptions).
- First-person student voice with 2–4 case-insensitive `I/my/me` hits.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. Faces stay abstract (circles,
  dots, lines) — no realistic people, no surveillance imagery.
- Path-only markdown links for any internal links (the relref regression on
  Hugo 0.172.2 keeps the `internal-links` test guard); this draft needed no
  internal links.

## Non-goals

- No statistics, company names, or future predictions (spec constraint).
- No math beyond "a list of numbers".
- No surveillance framing — friendly shapes only.

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags AI, computer vision, face recognition, privacy,
  beginners.

## Approaches considered

1. **Face-fingerprint spine (chosen).** Detection → landmarks → code →
   matching told as one three-step routine keeps all ten spec items coherent
   at 874 words and keeps the analogy from switching mid-post.
2. **Per-step sections with separate training chapter.** Rejected during
   drafting: four parallel H2s stretched the word budget; training folded
   into one "How the model learns" section reads tighter.
3. **History-of-surveillance framing.** Rejected: the spec forbids creepy
   surveillance imagery and tone, and dates add reading level.

## Decisions left to the builder

- The threshold as a "dial" and the two error directions (false match, miss)
  as the article's repeated motif, echoed in the table, myths, and recap.
- Privacy doodle as the sixth figure, placed directly after the privacy
  bullets (the preview's stray heading was removed before publish).
- Final SVG names: `face-hero`, `face-pixels`, `face-landmarks`, `face-code`,
  `face-match`, `face-privacy`.

## Illustration briefs

1. `face-hero.svg` — phone with a cartoon amber face inside a detection box,
   smiling; labels *your phone*, *face unlock*.
2. `face-pixels.svg` — 6×4 pixel grid with five amber cells suggesting eyes,
   nose, and mouth; labels *zoom in*, *pixels = numbers*.
3. `face-landmarks.svg` — simple face circle with five landmark dots; labels
   *key points*, *landmarks*.
4. `face-code.svg` — face turning through an arrow into six number chips;
   labels *face to code*, *a list of numbers*.
5. `face-match.svg` — two code chips with numbers beside a similarity-meter
   arc and needle; labels *compare the codes*, *similarity score*.
6. `face-privacy.svg` — clipboard checklist with three toggles (on / off /
   on); labels *your choices*, *permissions*, *consent*, *storage*.

Preview-pass fixes carried into the finals: privacy labels nudged from
x=240 to x=252 so they clear the clipboard edge.

## Verification

- Word count: 874 clean prose words; Hugo label "5 min read" (measured with a
  temporary `zz-` content file and a build).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN on
  the Formspree placeholder).
- Build: `hugo -d` renders the post with all six SVGs present in `public/`.