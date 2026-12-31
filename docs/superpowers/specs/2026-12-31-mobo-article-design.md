# Motherboard article — design

Date: 2026-12-31
Branch: `2026-12-31-mobo-article`
Post: `content/blog/how-a-motherboard-connects-everything.md` (Hardware)

## Intent and why

Seventh student-voiced hardware post, completing the series' "how it connects" thread: CPU kitchen (decisions), RAM/Storage (memory vs. files), PC build (assembly), GPU (parallel math), laptop (inside a closed machine), Raspberry Pi (single-board computing), and now the motherboard — the city map that ties the whole series together. The reader finishes able to explain what a motherboard does, name its main parts, and describe how data and power reach each component.

## Goals / non-goals

- Goals: one consistent city/transit analogy end to end (CPU socket = city hall, chipset = traffic control, traces/buses = roads and highways with width as bandwidth, RAM slots = downtown parking, PCIe = express lanes, M.2/SATA = warehouse-district roads, power connectors + VRMs = power plant and substations, rear I/O = city gates, BIOS/UEFI = rulebook); plain one-sentence definitions (socket, DDR4 vs DDR5 notch, PCIe, M.2, SATA, VRM, chipset, BIOS/UEFI, front-panel headers); accurate startup relay in five steps; form-factor sizes with a pizza comparison; the "fancier board is faster" myth; static-safety note; recap; cross-links to the GPU and PC build posts.
- Non-goals: exact prices, models, or invented statistics; a tags taxonomy (site has none); published dates on cards (hidden by PR #5).

## Constraints

- 750–900 words of prose; Hugo's read-time label counts headings, table cells, and figcaptions → 781-word Pi draft precedent: label lands at 5 min read (owner's accepted 4–5 band). This draft measured 870 clean prose words, label "5 min read".
- Illustration system: cream `#fdf8f0` ground, navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, amber `#e0a458`; 16:9; hand-drawn linework; 11px monospace labels with cream halo, all inside the 14..306 frame rect (convention set in the laptop cycle).
- Front-matter hero + inline figures with root-absolute `src="/images/*.svg"`, `width="900" height="506"`, `loading="lazy"`, inline-styled figcaption.

## Approaches considered

- City / transit analogy (chosen): fixed by the owner's spec mapping; width-as-bandwidth and voltage-as-substation mappings stay inside one frame.
- Rejected: a "highway interchange only" analogy (too narrow for BIOS/size content) and a "school building" frame (already owned by the laptop post — would collide).

## Owner feedback during the cycle

- Draft preview on :8017 reviewed; owner approved with "Please go ahead and merge the PR and delete the branch once done" (explicit merge + branch-deletion instruction, matching the Pi cycle).
- Screenshot pass found no structural issues; label-framing and halo conventions applied from the start.

## Illustration briefs (six, drawn at publish time)

1. `mobo-hero.svg` — motherboard as a top-down city map: city hall, RAM downtown, express lane, warehouse, power plant, rulebook. Front-matter hero.
2. `mobo-board-labels.svg` — labeled top-down board: CPU socket, RAM slots, PCIe, M.2, SATA, power, rear I/O, front-panel pins.
3. `mobo-traces.svg` — roads and traces: city hall → chipset → RAM / express lane, express-lane road wider.
4. `mobo-rear-io-gates.svg` — rear I/O as city gates with USB, audio, display, network icons.
5. `mobo-startup-comic.svg` — five-panel startup comic: press, check, rulebook, load OS, desktop.
6. `mobo-board-sizes.svg` — ATX / micro-ATX / mini-ITX side by side (large, medium, personal pan).

## Verification

- `python3 tests/test_site.py` green (build, internal links incl. the GPU and PC build relrefs, alt text, frontmatter, JSON-LD).
- Temporary-content build measured the Hugo label ("5 min read") and clean prose count (870) before commit; temp file removed.
- Preview screenshot pass (desktop light, phone dark): zero horizontal overflow; every sketch label legible inside its frame.
- Post-merge: live article, hero SVG, and Hardware category verified 200 through a GitHub edge IP with cache-busting.