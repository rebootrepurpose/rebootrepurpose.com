# AI explainer article — design

Date: 2026-12-31
Branch: `2026-12-31-what-ai-actually-is-and-what-it-isnt`
Post: `content/blog/what-ai-actually-is-and-what-it-isnt.md` (AI — first use of the term)

## Intent and why

Tenth student-voiced post and the series' first AI-category piece: after nine hardware and troubleshooting articles, this one explains what AI actually is — pattern-finding software — with honest limits (no hype, no doom). The reader finishes able to explain how AI learns from data (data in, patterns found, predictions out), name what it is good and bad at, and spot common myths.

## Goals / non-goals

- Goals: one consistent student-and-practice-pile analogy end to end (training data = stack of practice problems and books, model = what the student has learned stored as patterns, training = studying, prediction = answering from patterns not understanding, hallucination = confidently guessing an unlearned topic); plain one-sentence definitions (AI, machine learning, model, generative AI, training data, prediction, hallucination, bias); the three-step learning loop; everyday examples; a great-at / not comparison table; three myth-busters; five smart-use bullets; the people-responsible note; one-line analogy-breakdown note; recap; cross-link to the GPU post (training runs on parallel chips).
- Non-goals: invented statistics, named company models or products, or future predictions; a tags taxonomy (site has none); published dates on cards (hidden by PR #5).

## Constraints

- 750–900 words of prose; Hugo's read-time label counts headings, table cells, and figcaptions → this draft measured 772 clean prose words, label "5 min read" (owner's accepted 4–5 band), first-person touches kept at three to match the series precedent.
- Illustration system: cream `#fdf8f0` ground, navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, amber `#e0a458`; 16:9; hand-drawn linework; 11px monospace labels with cream halo, all inside the 14..306 frame rect (convention set in the laptop cycle). No realistic humanoid robots or glowing brains (owner spec).
- Front-matter hero + inline figures with root-absolute `src="/images/*.svg"`, `width="900" height="506"`, `loading="lazy"`, inline-styled figcaption.

## Approaches considered

- Student-and-practice-pile analogy (chosen): fixed by the owner's spec mapping; studying, patterns, guessing, and school rules all stay inside one frame and double as the article's section order.
- Rejected: a "robot friend" frame (invites the anthropomorphism the myth section busts) and a "library search" frame (covers retrieval but not generation or hallucination).

## Owner feedback during the cycle

- Draft preview on :8017 reviewed in desktop-light and phone-dark; owner approved with "go ahead", authorizing branch, illustrations, content + design doc, tests, and PR. Merge waits for an explicit instruction, per the series convention.
- Screenshot pass fixes applied before approval: the open-book diamond seated on the desk line, and the split-poster divider stopped above its bottom label so the halo does not cut it.

## Illustration briefs (six, drawn at publish time)

1. `ai-hero.svg` — student at a desk studying a giant stack of examples. Front-matter hero.
2. `ai-training-loop.svg` — cycle arrows joining data stack, pattern magnifier, prediction bubble.
3. `ai-cat-pixels.svg` — pixel grid with an amber cat face drawn cell by cell.
4. `ai-everyday.svg` — phone, speaker, and video player with sparkles.
5. `ai-is-isnt-poster.svg` — split poster: green checks vs. amber crosses, "a tool, not a person".
6. `ai-confident-guess.svg` — Sam with a "sure!" bubble beside an amber cross.

## Verification

- `python3 tests/test_site.py` green (build clean, internal links, one h1/page, img alt, front matter + image existence, og/twitter, JSON-LD).
- Hugo label recomputed from a temp content file: "5 min read".
- Preview screenshot pass: six figures, zero horizontal overflow at 1280 and 390 widths, both themes legible.