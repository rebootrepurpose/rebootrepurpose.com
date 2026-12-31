# Slowdown article — design

Date: 2026-12-31
Branch: `2026-12-31-why-your-computer-slows-down-over-time`
Post: `content/blog/why-your-computer-slows-down-over-time.md` (Hardware)

## Intent and why

Eighth student-voiced post and the series' first troubleshooting piece: after the hardware-tour articles (CPU kitchen, RAM/Storage, PC build, GPU, laptop, Pi, motherboard), this one turns the camera on the reader's own machine — why it slows, which causes are software vs. hardware, and what safe fixes exist. The reader finishes able to name the common culprits, run a five-minute ordered speed-up pass, and spot two common myths.

## Goals / non-goals

- Goals: one consistent backpack-and-locker analogy end to end (RAM = desk, storage = locker, startup apps = tagging-along classmates, heat/dust = stuffy classroom, updates/cleanup = clean-out day); plain one-sentence definitions (RAM, storage, startup programs, driver, SSD, HDD, thermal throttling, malware, bloat); software/hardware split made explicit; eight-row cause/feels-like/fix/difficulty table; ordered eight-step checklist plus last resorts; two myth-busters; safety note (backup, speed-up tools, unplug + adult); one-line analogy-breakdown note; recap; cross-links to the RAM vs. Storage and laptop teardown posts.
- Non-goals: exact prices, product models, or invented statistics; a tags taxonomy (site has none); published dates on cards (hidden by PR #5).

## Constraints

- 750–900 words of prose; Hugo's read-time label counts headings, table cells, and figcaptions → this draft measured 803 clean prose words, label "5 min read" (owner's accepted 4–5 band), first-person touches kept at four to match the series precedent (two to four per post).
- Illustration system: cream `#fdf8f0` ground, navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, amber `#e0a458`; 16:9; hand-drawn linework; 11px monospace labels with cream halo, all inside the 14..306 frame rect (convention set in the laptop cycle).
- Front-matter hero + inline figures with root-absolute `src="/images/*.svg"`, `width="900" height="506"`, `loading="lazy"`, inline-styled figcaption.

## Approaches considered

- Backpack / locker / school-day analogy (chosen): fixed by the owner's spec mapping; desk, locker, tagging-along classmates, stuffy room, and clean-out day all stay inside one frame, and the mapping doubles as the article's section order.
- Rejected: a "computer as a house" frame (too broad, collides with the motherboard city map) and a "gym season" frame (training metaphors imply parts wear out — the very myth the article busts).

## Owner feedback during the cycle

- Draft preview on :8017 reviewed in desktop-light and phone-dark; owner approved with "yes", authorizing branch, illustrations, content + design doc, tests, and PR. Merge waits for an explicit instruction, per the series convention.
- Screenshot pass fixes applied before approval: hero snail and mug shifted right so the "clutter" label clears the shell; the SSD bolt moved down onto lane two so it reads as running in its lane.

## Illustration briefs (six, drawn at publish time)

1. `slow-hero.svg` — sleepy laptop with a yawn, snail, cluttered desk of papers and mug. Front-matter hero.
2. `slow-startup-crowd.svg` — doorway with the computer inside, six classmates pushing in, rush arrows.
3. `slow-locker.svg` — overstuffed locker vs. tidy locker with shelves.
4. `slow-hdd-ssd-race.svg` — two-lane race: spinning-platter cart vs. amber bolt, finish line.
5. `slow-dusty-fan.svg` — dust-ringed fan, amber heat waves toward clogged vents, CPU block.
6. `slow-checklist-poster.svg` — doodle poster, eight checked boxes, "restart first!".

## Verification

- `python3 tests/test_site.py` green (build clean, internal links, one h1/page, img alt, front matter + image existence, og/twitter, JSON-LD).
- Hugo label recomputed from a temp content file: "5 min read".
- Preview screenshot pass: six figures, zero horizontal overflow at 1280 and 390 widths, both themes legible.