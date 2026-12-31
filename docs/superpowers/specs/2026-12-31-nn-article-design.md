# Neural network article — design

Date: 2026-12-31
Slug: `what-a-neural-network-is-explained-with-neurons`
Status: merged via PR (branch `2026-12-31-what-a-neural-network-is-explained-with-neurons`)

## Intent

Fourteenth article in the student-voiced series and fifth in the AI
category. The owner's content spec asked for a plain introduction to
artificial neural networks anchored on one consistent analogy: biological
neurons borrowed loosely, then an artificial neuron as a "tiny calculator"
with weights as volume knobs, layers as chains of voting committees, and
training as knob-turning after mistakes. The post must cover the biological
neuron, a made-up worked example, layers, learning (naming backpropagation
once), depth, everyday uses, limits, three myths, and a hands-on idea.

## Goals

- 750–900 words of clean prose (773 delivered) so the read-time label lands
  at 4–5 minutes (Hugo's `.WordCount` counts headings, table cells, and
  figcaptions).
- First-person student voice with 2–4 case-insensitive `I/my/me` hits.
- Six illustrations in the established sketch system: standalone SVGs,
  320×180 viewBox, cream `#fdf8f0` ground, sketch frame, ink `#0f1f3a`,
  monospace labels with paint-order stroke. No humanoid robots or glowing
  brains; faces and neurons stay friendly circles, dots, and lines.
- Path-only markdown links for any internal links (the relref regression on
  Hugo 0.172.2 keeps the `internal-links` test guard); this draft needed no
  internal links.

## Non-goals

- No invented statistics, named company models, or future predictions.
- No math beyond multiplication and addition.
- No chemistry or neuro-science depth beyond "receive, sum, pass on".

## Constraints

- Hugo v0.172.2 extended, `relativeURLs = true`; deploy workflow runs on
  push to main only.
- Inline figures use `<figure class="inline-figure">` with
  `width="900" height="506"` and muted inline-styled figcaptions; the hero
  lives only in front matter `image:`.
- Category AI; tags neural networks, AI, deep learning, beginners.

## Approaches considered

1. **Neuron-to-committee spine (chosen).** Biological neuron → artificial
   calculator → layers as committee chains → learning as knob-turning keeps
   the metaphor unbroken across all ten spec items at 773 words.
2. **Depth-first math walkthrough.** Rejected: the spec forbids math beyond
   simple multiply/add, and weights-as-knobs already carries the idea.
3. **History-of-AI framing (perceptron anecdote).** Rejected: dates and
   names push reading level above the beginner band.

## Decisions left to the builder

- The umbrella worked example with explicitly made-up numbers (0.8 × 0.6,
  0.9 × 0.3, sum 0.75, activation line 0.5) labelled "my numbers, not
  measurements".
- The brain-vs-machine table's fourth row ("Material") carries the
  analogy-limits note into the comparison itself.
- Backpropagation named exactly once, inside learning step 3.
- Final SVG names: `nn-hero`, `nn-brain-neuron`, `nn-artificial-neuron`,
  `nn-layers`, `nn-training`, `nn-compare`.

## Illustration briefs

1. `nn-hero.svg` — friendly amber neuron with eyes holding hands (one line)
   with a three-column dot network; labels *a neuron*, *a whole network*.
2. `nn-brain-neuron.svg` — white cell body with dendrite squiggles and a
   long axon with end branches; labels *dendrites*, *cell body*, *axon*.
3. `nn-artificial-neuron.svg` — three input dots, lines with amber weight
   knobs and pointer ticks, sum circle, output arrow; labels *inputs*,
   *weights*, *add it up*, *fire?*, header *one tiny calculator*.
4. `nn-layers.svg` — photo square entering a 3 / 4 / 3 dot network ending in
   an amber "7" tag; labels *input*, *hidden*, *output*, header *chains of
   committees*.
5. `nn-training.svg` — knob with pointer and curved arrow toward three
   descending amber bars; labels *turn the knobs*, *mistake meter*, header
   *learning = correction*.
6. `nn-compare.svg` — branchy brain neuron beside a tinted artificial
   neuron; labels *brain*, *machine*, header *same shape, different
   material*.

## Verification

- Word count: 773 clean prose words; Hugo label "5 min read" (measured with a
  temporary `zz-` content file and a build).
- Preview: localhost server + Playwright pass — desktop light, phone dark,
  six figure composites, horizontal overflow 0 at both widths; no figure
  fixes needed.
- Tests: `python3 tests/test_site.py` (14 checks; one known deferred WARN on
  the Formspree placeholder).
- Build: `hugo -d` renders the post with all six SVGs present in `public/`.