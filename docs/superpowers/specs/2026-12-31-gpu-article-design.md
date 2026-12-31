# Blog Post: "What a GPU Does, and Why Gamers and AI Researchers Need One" (Design)

Date: 2026-12-31 · Status: approved by owner (preview reviewed) · Branch: `2026-12-31-gpu-article` (off `main`)

## Intent and why

A Hardware-category explainer completing the site's explainer quartet (CPU, RAM vs.
Storage, PC build, GPU): what a GPU is, how it differs from a CPU, and why both
games and AI depend on parallel math. Written for students in grades 6-12 with no
prior knowledge, in the series' student voice.

## Goals

- 750-900 words of prose (final: 808); the template's label computes 5 min read,
  inside the owner's 4-5 minute band — accepted without trimming.
- One consistent analogy (head chef vs. line-cook team; parallel processing;
  VRAM as the team's prep counter), with a short "where the analogy breaks down"
  note (lockstep groups, no improvisation).
- Accurate facts: dedicated vs. integrated graphics, pixels/frames/FPS, ray
  tracing, weights and inference, cloud GPU rentals; no exact prices, models, or
  benchmark numbers.
- Five illustrations in the series palette on a cream ground.

## Non-goals

- No benchmark numbers or product models.
- No template or CSS changes; captions use inline styles like earlier posts.
- No tags taxonomy (deferred — see My calls).

## Constraints

- Brand palette: navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, cream
  `#fdf8f0` ground, amber `#e0a458` accent.
- Hugo: body images use root-absolute `src="/images/....svg"`; internal links use
  `{{< relref >}}`; category "Hardware" reuses the term created by the PC build post.
- Test suite must stay green: front matter, image existence, internal links, one h1,
  alt on every img, no leaked template syntax.

## Approaches considered

- **Option 1 — cream-ground hand-drawn SVGs (chosen):** matches the owner's brief and
  the RAM vs. Storage / PC build series.
- **Option 2 — navy-gradient SVGs matching the CPU post:** more cohesion with that
  post but contradicts the brief's cream ground.
- **Option 3 — raster images:** closest to watercolor but heavier and less controllable.

## Illustration briefs (shipped art)

Shared: cream `#fdf8f0` ground; navy linework with slightly imperfect strokes;
marker fills; haloed callout labels; 16:9; recurring character Sam in the
integrated-vs-dedicated sketch.

1. `gpu-hero.svg` — head chef vs. a crowd of line cooks, chip badges on aprons.
2. `gpu-sandwich-test.svg` — one chef with one sandwich vs. a team line with many.
3. `gpu-frame-layers.svg` — shapes, textures, and light layers merging into one frame.
4. `gpu-ai-cat.svg` — number grid feeding a neural-network doodle; cat at the output.
5. `gpu-integrated-vs-dedicated.svg` — GPU inside the CPU vs. a separate card with VRAM.

## My calls (owner may veto)

- Category "Hardware" (existing term); date 2026-12-31; filename
  `content/blog/what-a-gpu-does-and-why-gamers-and-ai-researchers-need-one.md`.
- Tags (GPU, gaming, AI, hardware, beginners) kept in this doc only: the site has
  no tags taxonomy, and adding one is a config + template change the owner can request.
- Cross-links: the CPU kitchen post inside "Where the analogy breaks down" and the
  PC build post inside "Do you actually need one?".
- Caption styling inline on each `<figcaption>` rather than a shared CSS rule.

## Verification

- `python3 tests/test_site.py` → exit 0, all checks PASS.
- Built-page read-time label expected "5 min read" (within the owner's band).
- Rendered article screenshotted at desktop and phone widths, light and dark.