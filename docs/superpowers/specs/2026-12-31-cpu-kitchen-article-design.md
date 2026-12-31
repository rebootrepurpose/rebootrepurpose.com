# Blog Post: "How a CPU Works — The Kitchen Analogy" (Design)

Date: 2026-12-31 · Status: approved pending owner sign-off · Branch: `2026-12-31-cpu-kitchen-article` (off `main`)

## Intent and why

A new explainer blog post teaching middle-to-high-school readers how a computer's
CPU works, using a kitchen as the analogy. It extends the site's educational
mission beyond workshop announcements: the workshops put kids in front of real
hardware, and this post gives them (and their parents/teachers) a mental model
they can carry into it.

## Goals

- ~700–750 words: straight to the point, under the owner's 5-minute cap
  (the blog template computes "4 min read" from this length).
- Interesting for teens: strong hook, concrete imagery, light personality —
  matching the voice of existing posts like "Why We Hand Kids a Screwdriver".
- Two custom brand illustrations (owner's choice, option 1):
  1. **Hero** — "a kitchen inside a computer chip", 16:9 to match the
     template's `1280x720` article-hero figure.
  2. **Inline diagram** — a simple kitchen ↔ CPU mapping visual mid-article.
- Standard front matter (title, date, categories, image, description) so the
  post inherits existing SEO plumbing (Article JSON-LD, og:image) automatically.

## Non-goals

- No transistor-, pipeline-, or architecture-level depth; one analogy layer only.
- No photo-style or stock images; no new CSS/JS or template changes.
- No page redesign — the post uses the existing article layout as-is.

## Constraints

- Brand palette, matching existing SVGs (hero-illustration.svg,
  refurbished-vs-new.svg): navy `#0f1f3a`, blue `#2b6cb0`, green `#358d68`;
  `role="img"` + `aria-label` on each SVG; 16:9 viewBox for the hero.
- Hugo specifics: `relativeURLs = true`, raw HTML enabled (`unsafe = true`),
  taxonomy for categories auto-creates the term page.
- Images live in `static/images/`; post file in `content/blog/`.

## Approaches considered

- **Option 1 — custom brand illustrations (chosen by owner):** hand-drawn SVG
  vector art in the site's palette. On-brand, pixel-crisp on any screen, tiny
  file sizes, and precise enough to depict the exact analogy mappings.
- **Option 2 — photo-style webp (rejected):** richer look consistent with the
  existing photo webp images, but would need stock sourcing and maps loosely
  to the analogy (e.g., "registers are the cutting board").

## Article outline

1. **Hook** — a chef who completes billions of tiny tasks per second; your
   computer's brain works the same way.
2. **The kitchen map** — the analogy cast: chef = CPU, countertop = RAM,
   cutting board within arm's reach = registers (cache tier), mini-fridge =
   cache, basement warehouse = storage (hard drive).
3. **The work loop** — grab ticket → read recipe → prep → cook → plate, as the
   fetch–decode–execute cycle, repeated billions of times a second.
4. **Speed and scale** — clock speed = how fast the chef's hands move;
   multi-core = several chefs; one memorable "billions per second" fact.
5. **Close** — tie back to Reboot Repurpose (real hardware, workshops) with an
   internal link to an existing post.

## Decisions from the conversation (owner's)

- Image style: custom brand illustrations (option 1).
- Audience: middle school to high school kids.
- Length: ≤ 5 minutes, straight to the point, interesting content.
- Topic and title direction: "How a computer's CPU works" via kitchen analogy.

## My calls (owner may veto)

- **New category "Learning"** — existing terms (Buying Guide, Recycling,
  Repairs, Security, Workshops) don't fit an explainer; Hugo auto-creates the
  term page, no template work needed.
- Word target ~700–750; date 2026-12-31; filename
  `content/blog/how-a-cpu-works-kitchen-analogy.md`.
- Internal link to "Why We Hand Kids a Screwdriver" (workshops) at the close.
- Inline diagram: two-column "kitchen station ↔ computer part" layout, simple
  enough to read on a phone.

## Left to the builder

- Exact SVG artwork, section headings, and final copy wording.
- Whether the hero doubles as any og:image need (front matter `image` already
  feeds the template's og handling).