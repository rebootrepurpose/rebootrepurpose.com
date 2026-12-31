# Chatbot article — design

Date: 2026-12-31
Branch: `2026-12-31-how-chatbots-predict-the-next-word`
Post: `content/blog/how-chatbots-predict-the-next-word.md` (AI, second in category)

## Intent and why

Eleventh student-voiced post and the second AI-category piece: after "What AI Actually Is" set the pattern-software frame, this one zooms into the chatbot mechanism — next-token prediction, tokens, the generation loop, temperature, context limits, and hallucinations. The reader finishes able to explain how a chatbot picks its words, why it sometimes gets things wrong, and how to use it wisely.

## Goals / non-goals

- Goals: one consistent autocomplete / finish-the-sentence analogy end to end (training text = giant library read, tokens = puzzle tiles, probabilities = ranked guesses with made-up percentages, picking = top guesses with randomness, loop = add and guess again); plain one-sentence definitions (LLM, token, training, probability, temperature, context window, hallucination, human-feedback tuning); worked "The cat sat on the ..." example with a made-up probability table; numbered generation loop; temperature dial; why-it-is-smart / why-it-slips; three myth-busters; five smart-use bullets; one-line analogy-breakdown note; recap; cross-links to the AI explainer and GPU posts.
- Non-goals: invented statistics beyond the labeled made-up percentages; named company models or products; future predictions; a tags taxonomy (site has none); published dates on cards (hidden by PR #5).

## Constraints

- 750–900 words of prose; Hugo's read-time label counts headings, table cells, and figcaptions → this draft measured 777 clean prose words, label "5 min read" (owner's accepted 4–5 band), first-person touches kept at four to match the series precedent.
- Illustration system: cream `#fdf8f0` ground, navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, amber `#e0a458`; 16:9; hand-drawn linework; 11px monospace labels with cream halo, all inside the 14..306 frame rect (convention set in the laptop cycle). No realistic humanoid robots or glowing brains (owner spec).
- Front-matter hero + inline figures with root-absolute `src="/images/*.svg"`, `width="900" height="506"`, `loading="lazy"`, inline-styled figcaption.

## Approaches considered

- Autocomplete / finish-the-sentence analogy (chosen): fixed by the owner's spec mapping; tiles, ranked guesses, the loop, and the randomness dial all stay inside one frame and double as the section order.
- Rejected: a "radio station tuning" frame (covers probability but not the tile/loop mechanics) and a "recipe following" frame (implies lookup and instructions, which the myth section partly busts).

## Owner feedback during the cycle

- Draft preview on :8017 reviewed in desktop-light and phone-dark; owner approved with "please go ahead and merge the PR and after successful merge delete the branch" — pre-authorizing merge and branch deletion once the PR was open, matching the series convention's explicit-instruction requirement.
- Screenshot pass fixes applied before approval: hero "the player" label moved clear of the bubble edge, and the guess-chart word labels respaced (mat/floor/pillow/pizza) so no pair touches.

## Illustration briefs (six, drawn at publish time)

1. `chat-hero.svg` — friendly chat-bubble character holding four puzzle tiles. Front-matter hero.
2. `chat-tokens.svg` — "The cat sat on the" split into tiles with a dashed empty slot.
3. `chat-guess-chart.svg` — bar-chart doodle of the made-up next-word guesses.
4. `chat-loop.svg` — circular guess → add → guess-again arrows around a growing sentence.
5. `chat-temperature-dial.svg` — half-circle dial from safe to wild with needle and ticks.
6. `chat-confident-wrong.svg` — check-marked bubble beside an amber cross, "check the facts".

## Verification

- `python3 tests/test_site.py` green (build clean, internal links, one h1/page, img alt, front matter + image existence, og/twitter, JSON-LD).
- Hugo label recomputed from a temp content file: "5 min read".
- Preview screenshot pass: six figures, zero horizontal overflow at 1280 and 390 widths, both themes legible.
- Post-merge live check via edge IP: article, category, six illustration URLs, and listing card position.