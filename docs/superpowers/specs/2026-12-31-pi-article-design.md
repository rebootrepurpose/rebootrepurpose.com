# Raspberry Pi projects article — design

Date: 2026-12-31
Branch: `2026-12-31-pi-article`
Post: `content/blog/raspberry-pi-projects-for-beginners.md` (Hardware)

## Intent and why

Sixth student-voiced hardware post, extending the CPU-kitchen → RAM/Storage → PC-build → GPU → laptop arc into single-board computing. The reader finishes knowing what a Raspberry Pi is, what they need to start, and which beginner projects to try first. Continues the series habit of one consistent analogy plus cross-links between siblings.

## Goals / non-goals

- Goals: one consistent baseplate/bricks/booklet analogy; plain one-sentence definitions (single-board computer, Raspberry Pi OS, microSD, Linux, GPIO, emulation); accurate starter-kit, setup, projects, mistakes, and safety coverage; a recap; a cross-link to the PC build post.
- Non-goals: exact prices, product models, or invented statistics (the spec forbids them; ranges and "check the official site" instead); a tags taxonomy (site has none); published dates on cards (hidden by PR #5).

## Constraints

- 750–900 words of prose; Hugo's read-time label counts headings, table cells, and figcaptions, so the label lands at 5 min read (within the owner's accepted 4–5 band). Draft measured 745 wc words / ~700 clean prose on pass one and was padded ~75 words of substance (standalone capability, skills paragraph, breadboard note) to 781 clean prose words.
- Illustration system: cream `#fdf8f0` ground, navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, amber `#e0a458`; 16:9; hand-drawn linework; 11px monospace labels with cream halo (`paint-order: stroke fill`), all kept inside the 14..306 frame rect (lesson from the laptop cycle's exploded view).
- Front-matter hero + inline figures with root-absolute `src="/images/*.svg"`, `width="900" height="506"`, `loading="lazy"`, inline-styled figcaption, matching the series.

## Approaches considered

- Baseplate / bricks / booklet analogy (chosen): the owner's spec fixed the mapping (Pi = baseplate, add-ons = bricks, code = booklet, GPIO studs = connection points); the sketch keeps one frame throughout.
- Rejected: a "toolbox" analogy (the spec offered it as an alternative; LEGO studs map more cleanly to GPIO pins) and a "video-game console" frame (overlaps the retro-project content itself).

## Owner feedback during the cycle

- Draft preview on :8017 reviewed twice; owner asked to review before any next step, then approved with "Looks good, go ahead and merge the PR followed by deleting the branch".
- Screenshot pass caught nothing structural; label-framing convention from the laptop cycle was applied up front.

## Illustration briefs (six, drawn at publish time)

1. `pi-hero.svg` — Sam at a desk with the board; five project doodles floating above. Front-matter hero.
2. `pi-baseplate.svg` — baseplate (Pi), two-stud brick (add-on), instructions booklet (code), joined by an arrow.
3. `pi-starter-kit.svg` — six dashed checklist boxes: board, power supply, microSD, monitor + HDMI, keyboard, mouse.
4. `pi-board-labels.svg` — top-view board: USB, HDMI, GPIO pins, microSD slot, power port.
5. `pi-project-strip.svg` — five-panel comic strip, easiest → most involved: blink, games, weather, pet cam, music.
6. `pi-led-circuit.svg` — Pi corner, blue wire through resistor zigzag to a blinking LED, amber return wire.

## Verification

- `python3 tests/test_site.py` green (build, internal links incl. the PC build relref, alt text, frontmatter, JSON-LD).
- Temporary-content build measured the Hugo label ("5 min read") and clean prose word count (781) before commit; temp file removed.
- Preview screenshot pass (desktop light, phone dark): zero horizontal overflow; every sketch label legible inside its frame.
- Post-merge: live article, hero SVG, and Hardware category verified 200 through a GitHub edge IP with cache-busting.