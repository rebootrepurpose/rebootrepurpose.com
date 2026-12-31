# 3D printer article — design

Date: 2026-12-31
Branch: `2026-12-31-how-a-3d-printer-builds-objects-layer-by-layer`
Post: `content/blog/how-a-3d-printer-builds-objects-layer-by-layer.md` (Hardware)

## Intent and why

Ninth student-voiced post and the series' first maker-machine piece: after the hardware tours (CPU, RAM/Storage, PC build, GPU, laptop, Pi, motherboard) and the slowdown troubleshooting piece, this one explains additive manufacturing — how a 3D printer turns a digital design into a physical object. The reader finishes able to name the main parts and steps (extruder, hot end, nozzle, build plate, stepper motors, frame; design → STL → slice → print) and the settings that shape a print.

## Goals / non-goals

- Goals: one consistent hot-glue-gun-robot / lasagna analogy end to end (filament = glue stick or lasagna ingredients, hot end/nozzle = glue-gun tip, build plate = baking tray, slicer = recipe cutting the design into layers, motors and belts = robot arms); plain one-sentence definitions (additive manufacturing, filament, PLA, extruder, hot end, nozzle, build plate, stepper motors, STL, G-code, slicer, FDM, layer height, infill, supports, brim, retraction); the four-step workflow; X/Y/Z axes; settings table; three beginner problems with one-line fixes; resin mention; uses (prototypes, replacement parts, prosthetics, school projects, art) with no invented statistics; the "prints anything instantly" myth; safety note (hot nozzle and plate, ventilation, unattended, adult help, resin gloves); one-line analogy-breakdown note; recap; cross-links to the PC build and Raspberry Pi posts.
- Non-goals: exact prices, product models, or invented statistics; a tags taxonomy (site has none); published dates on cards (hidden by PR #5).

## Constraints

- 750–900 words of prose; Hugo's read-time label counts headings, table cells, and figcaptions → this draft measured 779 clean prose words, label "5 min read" (owner's accepted 4–5 band), first-person touches kept at three to match the series precedent.
- Illustration system: cream `#fdf8f0` ground, navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, amber `#e0a458`; 16:9; hand-drawn linework; 11px monospace labels with cream halo, all inside the 14..306 frame rect (convention set in the laptop cycle).
- Front-matter hero + inline figures with root-absolute `src="/images/*.svg"`, `width="900" height="506"`, `loading="lazy"`, inline-styled figcaption.

## Approaches considered

- Hot-glue-gun robot / lasagna analogy (chosen): fixed by the owner's spec mapping; melt-squeeze-stack stays inside one frame and doubles as the article's section order.
- Rejected: a "cake decorating" frame (icing metaphors collide with the infill/supports content) and a "factory conveyor" frame (loses the hand-made, school-lab feel of the series).

## Owner feedback during the cycle

- Draft preview on :8017 reviewed in desktop-light and phone-dark; owner approved with "go ahead", authorizing branch, illustrations, content + design doc, tests, and PR. Merge waits for an explicit instruction, per the series convention.
- Screenshot pass fixes applied before approval: the melt bead circle enlarged to r5.5 so its amber fill reads at phone width, and the dense-infill square cross-hatched so the low-vs-dense contrast is legible.

## Illustration briefs (six, drawn at publish time)

1. `printer-hero.svg` — printer mid-print: frame, gantry, nozzle laying a stack of green layers. Front-matter hero.
2. `printer-workflow-strip.svg` — four panels: design, slice, print, object.
3. `printer-nozzle-cutaway.svg` — hot end cutaway: filament, heater coil, nozzle, melt bead, fresh layers.
4. `printer-axes.svg` — printer sketch with X, Y, Z arrows and the build plate marked.
5. `printer-settings-sections.svg` — fine vs. coarse layer cross-sections and sparse vs. cross-hatched infill squares.
6. `printer-troubleshoot.svg` — crumpled first layer and wispy stringing doodles.

## Verification

- `python3 tests/test_site.py` green (build clean, internal links, one h1/page, img alt, front matter + image existence, og/twitter, JSON-LD).
- Hugo label recomputed from a temp content file: "5 min read".
- Preview screenshot pass: six figures, zero horizontal overflow at 1280 and 390 widths, both themes legible.