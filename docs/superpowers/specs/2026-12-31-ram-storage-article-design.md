# Blog Post: "RAM vs. Storage: What's the Difference?" (Design)

Date: 2026-12-31 · Status: approved by owner (preview reviewed 2026-12-31) · Branch: `2026-12-31-ram-storage-article` (off `main`)

## Intent and why

A second explainer for students in grades 6-12, complementing the CPU kitchen post.
Where that post maps the chip itself, this one separates the two kinds of memory
people conflate: RAM (the working surface) and storage (the long-term shelf). The
desk/bookshelf analogy lets a reader explain the difference to a friend and make a
smarter buying decision. The owner supplied a full content spec (voice, structure,
key facts, five planned illustrations) which this design implements.

## Goals

- 700-850 words (final: ~766), a 4-minute read by the template's `ceil(words/200)` label.
- One consistent analogy throughout: desk = RAM, bookshelf = storage, student = CPU.
- Accurate jargon: volatile vs non-volatile, cost and speed per GB, SSD vs HDD, size
  ranges (4-32 GB RAM, 128 GB-2 TB+ storage), crash/power-cut data loss, two myths.
- Five illustrations in the site's brand palette, hand-drawn treatment, 16:9.
- Standard front matter so the post inherits SEO plumbing (Article JSON-LD, og:image).

## Non-goals

- No transistor-, architecture-, or filesystem-level depth.
- No template or CSS changes; figures use inline styles like the CPU post.
- No overlap with the CPU post's kitchen map; the two posts cross-link instead.

## Constraints

- Brand palette: navy `#0f1f3a` linework, blue `#2b6cb0`, green `#358d68`, cream
  `#fdf8f0` ground, amber `#e0a458` reserved for the "full / trouble" state.
- Hugo: `relativeURLs = true`, raw HTML enabled; body images use root-absolute
  `src="/images/....svg"` (template actions leak in content — see the CPU plan's
  execution postscript); internal links use `{{< relref >}}`.
- Images live in `static/images/`; post in `content/blog/`.
- Test suite (`tests/test_site.py`) must stay green: front matter, image existence,
  internal links, one h1, alt on every img, no leaked template syntax.

## Approaches considered

- **Option 1 — cream-ground hand-drawn SVGs (chosen):** honors the owner's brief
  (white/cream background, pencil/ink linework, marker fills) while staying in the
  brand palette. Vector, so crisp at any width and tiny in size.
- **Option 2 — navy-gradient SVGs matching the CPU post:** maximum cohesion with the
  existing illustrations, but contradicts the brief's cream ground and hand-drawn look.
- **Option 3 — generated raster images:** closest to a true watercolor look, but
  heavier files, less control over label legibility, and no in-repo source of truth.

## Deviation from the preview placeholders

The preview page showed rough cream sketches with mono labels as stand-ins. The
shipped art keeps the cream ground, palette, and label placement but renders them as
cleaner vector illustrations with tilted callout labels; final wording of captions is
unchanged from the approved preview.

## Article outline

1. Hook — space looks free, yet the device stutters; the other memory is full.
2. Meet the desk and the bookshelf — the analogy cast (desk/RAM, shelf/storage, student/CPU).
3. What RAM does — volatile, fast, costlier per GB, 4-32 GB, cluttered desk.
4. What storage does — non-volatile, cheaper per GB, 128 GB-2 TB+, SSD vs HDD.
5. Side-by-side table — speed, size, cost per GB, power off.
6. A day in the life — launching a game, shelf to desk, why unsaved work dies.
7. Myth-busters — storage capacity ≠ speed; RAM helps only up to a point.
8. Where the analogy breaks down — desk isn't auto-wiped; files are copied in pieces.
9. Recap in three bullets, then a closing line and a question to the reader.
10. Cross-link to the CPU kitchen post inside §8.

## Illustration briefs (shipped art)

Shared: cream `#fdf8f0` ground; navy `#0f1f3a` linework with slightly imperfect,
hand-drawn strokes; marker fills in blue `#2b6cb0`, green `#358d68`; amber `#e0a458`
only on the full/cluttered state; tilted callout labels naming each part; 16:9,
readable at phone width; recurring character "Sam" (curly hair, green hoodie, one
untied sneaker) in images 1, 3, 4 — a hand only in 2 and 5.

1. `ram-storage-hero.svg` — Sam at a modest desk (laptop, notebook) with a tall
   overstuffed bookshelf behind: the small work surface versus the vast collection.
   Labels: "RAM = my desk", "Storage = my bookshelf", "CPU = me".
2. `ram-storage-cluttered-desk.svg` — split panels: tidy desk ("Free RAM, room to
   work") beside the same desk buried under books and a toppled mug ("Full RAM,
   no room to work"), amber wash on the crowded half.
3. `ram-storage-ssd-vs-hdd.svg` — an SSD chip beside an open HDD with spinning
   platters and read arm, same scale, labeled by technology and speed.
4. `ram-storage-power-off.svg` — bare desk with a wiped sweep mark, bookshelf fully
   stocked and unchanged, a dimmed power button: "desk wiped" vs "shelf saved".
5. `ram-storage-open-app.svg` — a book travelling a dotted arc from shelf to desk,
   ghost outlines trailing it: opening an app fetches it from storage onto RAM.

## My calls (owner may veto)

- Category "Learning" (reused from the CPU post); date 2026-12-31; filename
  `content/blog/ram-storage-whats-the-difference.md`.
- Caption styling inline on each `<figcaption>` rather than a new shared CSS rule.
- Amber accent limited to the cluttered/full state; removable without touching layout.
- Placeholder numbering follows the owner's planned list, so on-page order is
  hero → cluttered → SSD/HDD → power-off → open-app.

## Verification

- `python3 tests/test_site.py` → exit 0, all checks PASS.
- Built-page read-time label must read "4 min read".
- Rendered article screenshotted at desktop and phone widths (figures, table,
  captions, dark mode) before the PR is opened.