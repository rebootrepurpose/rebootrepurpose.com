# Laptop teardown article — design

Date: 2026-12-31
Branch: `2026-12-31-laptop-article`
Post: `content/blog/whats-inside-a-laptop-piece-by-piece.md` (Hardware)

## Intent and why

Fifth content post in the student-voiced series. The reader finishes able to name the main parts of a laptop, explain what each one does, and understand how they work together. Continues the CPU-kitchen → RAM/Storage → PC-build → GPU arc, so a laptop owner or a curious student has the "what's inside my machine" companion post.

## Goals / non-goals

- Goals: one consistent school/city analogy across all parts; every technical term defined in one plain sentence on first use; accurate GPU/RAM/storage/battery/cooling coverage; a safety note; a recap; cross-links to the three sibling posts.
- Non-goals: exact prices, product models, or invented statistics; a tags taxonomy (the site has none — tags stay in this doc); published dates on blog items (hidden by PR #5).

## Constraints

- 750–900 words of prose; Hugo's read-time label counts headings, table cells, and figcaptions, so the label lands at 5 min read (within the owner's accepted 4–5 band).
- Illustration system: cream `#fdf8f0` ground, navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, amber `#e0a458`; 16:9; hand-drawn linework; 11px monospace labels with a cream halo (`paint-order: stroke fill`) so they stay legible over linework.
- Front-matter hero + inline figures with root-absolute `src="/images/*.svg"`, `width="900" height="506"`, `loading="lazy"`, and the inline-styled figcaption, matching the series.

## Approaches considered

- School/city analogy (chosen): the owner's spec fixed the mapping (CPU = principal's office, RAM = desks, SSD = library, motherboard = hallways, battery = power plant, fan/heat pipe = air conditioning, display/keyboard/trackpad = windows and doors). The GPU/RAM additions (art room, loading docks) stay inside the same frame so the metaphor never switches.
- Rejected: a "body/interior organs" analogy (already used by the CPU kitchen post) and a "factory line" analogy (overlaps the GPU post's chef/line-cook frame).

## Owner feedback during the cycle

- Preview review (draft page on :8017): owner approved the text and asked to see the final rendered post before merge.
- Two preview fixes applied after the first screenshot pass: added `<meta charset="utf-8">` (em dashes were rendering as mojibake because the standalone preview lacked a charset) and split the city-map's "classroom desks" label onto two lines so its cream halo no longer touches the "principal's office" label.
- Word count trimmed from 1055 to 881 prose words across two passes so Hugo's label reads 5 min rather than 6.

## Illustration briefs (six, drawn at publish time)

1. `laptop-hero.svg` — laptop with the bottom panel lifted, parts peeking out; Sam lifts the panel. Labels: "the city inside", "panel off". Front-matter hero.
2. `laptop-city-map.svg` — top-down school-city map: principal's office, classroom desks, library, power plant, windows + doors, joined by road hallways.
3. `laptop-exploded-view.svg` — side-view stack: display, keyboard, motherboard, battery, SSD, bottom panel, each labeled.
4. `laptop-motherboard.svg` — top-down board: CPU, RAM sticks, M.2 SSD, fan, trace line, ports, wi-fi card.
5. `laptop-battery-care.svg` — four do/don't doodles: keep it cool, no direct sun, charge gently, never puncture.
6. `laptop-heat-flow.svg` — heat waves from the CPU, copper heat pipe to the fan, warm air out through vents.

## Verification

- `python3 tests/test_site.py` green (build, internal links incl. the three relrefs, alt text, frontmatter, JSON-LD).
- Temporary-content build confirmed the Hugo label ("5 min read") before commit; the temp file was removed so the working tree stayed clean.
- Screenshot pass on the built site (desktop light, phone dark): no horizontal overflow; figure labels legible in both themes.