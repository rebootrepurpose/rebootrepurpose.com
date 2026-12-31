# CPU Kitchen-Analogy Blog Post — Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add a ~5-minute blog post explaining how a CPU works via a kitchen analogy, with two custom brand SVG illustrations, for middle-to-high-school readers.

**Architecture:** Pure content work — one Markdown post in `content/blog/` and two hand-drawn SVGs in `static/images/`. No template, CSS, or config changes. The existing site test suite (`tests/test_site.py`, which builds the site with Hugo and validates links, structure, and front matter) is the verification gate; the post is written first so the suite goes red on the two missing images, then each SVG task turns the suite green.

**Tech Stack:** Hugo (static site), Markdown + raw HTML blocks, hand-authored SVG, Python test suite.

**Spec:** `docs/superpowers/specs/2026-12-31-cpu-kitchen-article-design.md`

## Global Constraints

- Branch: `2026-12-31-cpu-kitchen-article` (already created off `main`). One commit per task, message style: lowercase imperative, e.g. `add CPU kitchen analogy blog post`. End commit messages with:
  `Co-Authored-By: Claude Code <noreply@anthropic.com>`
- Brand palette, matching `static/images/hero-illustration.svg` and `refurbished-vs-new.svg`: navy `#0f1f3a`, mid navy `#193357`, blue `#2b6cb0`, green `#358d68`. Both SVGs are self-contained (own gradient background) so they render correctly under any site theme.
- Every SVG carries `role="img"` and a descriptive `aria-label` (the test suite only checks `alt` on `<img>` tags, not SVG files).
- Hero is 16:9 (`viewBox="0 0 1280 720"`) to match the template's article-hero figure (`width="1280" height="720"` in `layouts/blog/single.html`).
- Diagram is vertical (5 rows) at `viewBox="0 0 900 1200"` with label text ≥ 52px, so it stays legible (~20px rendered) on a phone-width screen.
- Post body: 650–800 words (target ~725). The template computes read time as `ceil(wordCount / 200)` minutes; this range displays "4 min read", inside the owner's 5-minute cap.
- Front matter keys exactly: `title`, `date`, `categories`, `image`, `description`. Description must not end with an ellipsis (suite check).
- Inline links between posts use the repo's established pattern: `[text]({{< relref "/blog/slug/" >}})`. Images embedded in the body use `{{ "<path>" | relURL }}` for the `src` (relative URLs matter for the github.io subfolder preview; `relativeURLs = true` in `hugo.toml`).
- Test command, from the repo root or anywhere: `python3 tests/test_site.py` (exit 0 = pass).
- Only new files: no edits to templates, CSS, config, or existing content.

## Review Focus

- **Phone-width legibility of the inline diagram** — a kid opening the post on a phone must still read the mapping labels; pinned by Task 3's fixed viewBox/font-size floor and Task 4's preview step.
- **SVG accessibility labels** — the suite checks `alt` on `<img>` but nothing else about the SVG files; a missing `role="img"`/`aria-label` would ship silently; pinned by the grep steps in Tasks 2 and 3.
- **Length creep past 5 minutes** — the outline invites extra sections; pinned by Task 1's word-count assertion (650–800) and re-checked in Task 4 via the built page's "4 min read" label.
- **New "Learning" taxonomy term** — no existing post uses it; the term page must build and the post's badge link must resolve; pinned by Task 1's suite run (links + build checks cover it automatically).
- **Subfolder preview (github.io)** — root-absolute image paths break the temporary preview URL; pinned by Task 1's mandated `relURL` embed pattern for the body figure.

---

### Task 1: Blog post draft (suite goes red on missing images)

**Files:**
- Create: `content/blog/how-a-cpu-works-kitchen-analogy.md`
- Test: `tests/test_site.py` (existing)

**Interfaces:**
- Consumes: nothing.
- Produces: the post file. Its front matter references `/images/cpu-kitchen-hero.svg` (hero) and its body embeds `/images/cpu-kitchen-diagram.svg` (inline figure) — Tasks 2 and 3 create those exact paths.

- [ ] **Step 1: Write the article with exact front matter**

```yaml
---
title: "How a Computer's CPU Works, Explained With a Kitchen Analogy"
date: 2026-12-31
categories: ["Learning"]
image: "/images/cpu-kitchen-hero.svg"
description: "Your computer's brain runs like a busy kitchen. Follow one instruction from order ticket to plate and see how the CPU, RAM, cache, and storage team up."
---
```

Body structure (headings are the implementer's wording; ~725 words total, budget per section in parentheses):

1. **Hook** (~90 words): open with a short-order chef who completes billions of tiny tasks per second; the computer's brain works the same way. Teens should feel "wait, my CPU is… a kitchen?"
2. **The kitchen map** (~200 words): introduce the cast, one sentence per pair, in this exact mapping: chef = CPU; countertop = RAM (workspace, cleared between cooks); cutting board within arm's reach = registers; mini-fridge beside the stove = cache (fast, small); basement warehouse = storage (hard drive/SSD — huge, slow to fetch from). Embed the diagram here as an HTML figure (safe-HTML is enabled):

```html
<figure class="inline-figure">
  <img src="{{ "/images/cpu-kitchen-diagram.svg" | relURL }}"
       alt="Mapping diagram: chef to CPU, countertop to RAM, cutting board to registers, mini-fridge to cache, basement warehouse to storage."
       width="900" height="1200" loading="lazy">
</figure>
```

3. **The work loop** (~180 words): fetch–decode–execute as the chef's cycle — grab the ticket (fetch), read the recipe step (decode), prep and cook (execute), plate and reach for the next ticket. The recipe book = the program stored in memory; the chef doesn't memorize the whole book, just reads the next step.
4. **Speed and scale** (~150 words): clock speed — a modern CPU runs at roughly 3–5 GHz, meaning billions of cycles per second; multi-core = several chefs sharing one kitchen; one speed-ladder fact: reaching into the basement warehouse (storage) takes far longer than grabbing from the countertop (RAM), which is why cache exists.
5. **Close** (~105 words): tie the analogy back to Reboot Repurpose — real hardware on the workshop table, and link to the existing post with `[...]({{< relref "/blog/why-we-hand-kids-a-screwdriver/" >}})` and optionally the [workshops page]({{< relref "/workshops/" >}}).

Voice reference: `content/blog/why-we-hand-kids-a-screwdriver.md` (warm, concrete, second person, no jargon without an analogy behind it).

- [ ] **Step 2: Run the suite — expect FAIL (red state)**

Run: `python3 tests/test_site.py`
Expected: exit 1, with exactly these failures:
- `[images]`: 1 missing — `cpu-kitchen-hero.svg` (the front-matter image check only covers `image`; the diagram is body-embedded, so it surfaces under `[links]`).
- `[links]`: 5 broken internal links — the hero `src` appears on 4 built pages (the article itself, the homepage's "first 3 posts" cards, the `/blog/` listing card, and the new `/categories/learning/` term card — `layouts/partials/post-card.html` renders `.Params.image` on all of them), plus the diagram `src` once on the article page.

All other checks pass (the "Learning" term page builds automatically). If anything *else* fails, fix the article before proceeding.

- [ ] **Step 3: Verify word count in range**

Run:
```bash
python3 -c "
import re
text = open('content/blog/how-a-cpu-works-kitchen-analogy.md').read()
body = re.sub(r'^---\n.*?\n---', '', text, flags=re.S)
words = len(re.findall(r'\S+', body))
print(words)
assert 650 <= words <= 800, f'body is {words} words, outside 650-800'
"
```
Expected: prints the count, no assertion error. (Strip HTML-tag noise mentally if the figure block inflates the count — the assert tolerance covers it.)

- [ ] **Step 4: Commit**

```bash
git add content/blog/how-a-cpu-works-kitchen-analogy.md
git commit -m "add CPU kitchen analogy blog post draft

Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

---

### Task 2: Hero illustration — "a kitchen inside a computer chip"

**Files:**
- Create: `static/images/cpu-kitchen-hero.svg`
- Test: `tests/test_site.py` (existing)

**Interfaces:**
- Consumes: the path `/images/cpu-kitchen-hero.svg` promised by Task 1's front matter; palette and style of `static/images/refurbished-vs-new.svg` (navy gradient background, brand accents).
- Produces: `static/images/cpu-kitchen-hero.svg`, `viewBox="0 0 1280 720"`, `role="img"`, `aria-label` describing the scene. The template renders it as the article hero `<img>` with `alt` = post title.

- [ ] **Step 1: Draw the hero SVG**

Composition (implementer's artwork within these constraints): a computer chip seen face-on — rounded square package with pin legs around the edges and circuit traces running outward — and *inside* the die area, a miniature warm-lit kitchen: a chef silhouette at a counter, a steaming pot, a shelf. Cool navy chip exterior (`#0f1f3a` → `#193357` gradient background like `refurbished-vs-new.svg`), warm kitchen glow in the brand blue `#2b6cb0` and green `#358d68` accents; the contrast (cold chip / warm kitchen) is the visual story. Self-contained: the SVG paints its own background so it works under any theme.

- [ ] **Step 2: Verify well-formedness and accessibility attributes**

Run:
```bash
python3 -c "import xml.dom.minidom; xml.dom.minidom.parse('static/images/cpu-kitchen-hero.svg'); print('valid XML')"
grep -c 'role="img"' static/images/cpu-kitchen-hero.svg
grep -c 'aria-label=' static/images/cpu-kitchen-hero.svg
```
Expected: `valid XML`, and both greps return `1` (or more). Also confirm `viewBox="0 0 1280 720"` is present.

- [ ] **Step 3: Run the suite — expect FAIL narrowed to one missing image**

Run: `python3 tests/test_site.py`
Expected: exit 1; `[links]` reports exactly 1 broken link (the diagram `src` on the article page). Everything else passes.

- [ ] **Step 4: Commit**

```bash
git add static/images/cpu-kitchen-hero.svg
git commit -m "add hero illustration: kitchen inside a computer chip

Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

---

### Task 3: Inline diagram — kitchen ↔ CPU mapping (suite goes green)

**Files:**
- Create: `static/images/cpu-kitchen-diagram.svg`
- Test: `tests/test_site.py` (existing)

**Interfaces:**
- Consumes: the path `/images/cpu-kitchen-diagram.svg` promised by Task 1's body figure (`width="900" height="1200"`, alt text listing the five pairs).
- Produces: `static/images/cpu-kitchen-diagram.svg`, `viewBox="0 0 900 1200"`, `role="img"`, `aria-label="Diagram mapping kitchen stations to computer parts"`. Five rows, top to bottom, in this exact order: Chef → CPU · Countertop → RAM · Cutting board → Registers · Mini-fridge → Cache · Basement warehouse → Storage.

- [ ] **Step 1: Draw the diagram SVG**

Layout: vertical stack of five rows on the navy gradient background. Each row: left cell = kitchen station (simple icon + label, e.g. chef hat, counter, cutting board, fridge, warehouse shelf), right cell = computer part (chip, memory stick, register cell, cache, hard drive — simple icons), joined by a horizontal connector line/arrow. Left column header "In the kitchen", right column header "In the computer", small caption under the title if room allows. All text ≥ 52px (viewBox units) and high-contrast (white/near-white on navy, brand blue/green accents for the connector and headers) — at phone width (~340px rendered) 52px scales to ~20px, the legibility floor. Row order and pairings must match the Interfaces block exactly; the post's alt text names them in the same order.

- [ ] **Step 2: Verify well-formedness and accessibility attributes**

Run:
```bash
python3 -c "import xml.dom.minidom; xml.dom.minidom.parse('static/images/cpu-kitchen-diagram.svg'); print('valid XML')"
grep -c 'role="img"' static/images/cpu-kitchen-diagram.svg
grep -c 'aria-label=' static/images/cpu-kitchen-diagram.svg
```
Expected: `valid XML`, both greps ≥ 1, `viewBox="0 0 900 1200"` present.

- [ ] **Step 3: Run the suite — expect PASS (green state)**

Run: `python3 tests/test_site.py`
Expected: exit 0; every check PASS, with `[frontmatter] 15 content files clean (7 blog posts)` and `[images]`/`[links]` silent.

- [ ] **Step 4: Commit**

```bash
git add static/images/cpu-kitchen-diagram.svg
git commit -m "add kitchen-to-CPU mapping diagram

Co-Authored-By: Claude Code <noreply@anthropic.com>"
```

---

### Task 4: Final verification and owner preview

**Files:**
- Modify: none expected (adjustments from preview feedback go back to Tasks 1–3's files).

**Interfaces:**
- Consumes: all three artifacts from Tasks 1–3.
- Produces: a verified, preview-ready branch.

- [ ] **Step 1: Full suite green**

Run: `python3 tests/test_site.py`
Expected: exit 0, zero FAIL lines.

- [ ] **Step 2: Read-time label check**

Run:
```bash
tmp=$(mktemp -d) && hugo -d "$tmp" --quiet && grep -o '[0-9]* min read' "$tmp/blog/how-a-cpu-works-kitchen-analogy/index.html"; rm -rf "$tmp"
```
Expected output: `4 min read`. If it prints `5 min read`, the body drifted over ~800 effective words — trim.

- [ ] **Step 3: Preview for the owner**

Start `hugo server` (it runs on port 1313 per project convention) and have the owner view:
- `http://localhost:1313/blog/how-a-cpu-works-kitchen-analogy/` — the full article with hero and diagram
- the hero and diagram SVGs at phone width (browser dev tools or a narrow window) to confirm the diagram labels are readable

Collect feedback; route any requested changes to the owning file (copy → Task 1's file, hero → Task 2's file, diagram → Task 3's file) and re-run Step 1 after each change round. Commit follow-ups with the same trailer convention.

---

## Self-review notes

- Spec coverage: outline (Task 1), both illustrations (Tasks 2–3), word cap (Task 1 Step 3 + Task 4 Step 2), category "Learning" (Task 1 front matter, suite validates the term page builds), internal link (Task 1 Step 1 §5), preview handoff (Task 4 Step 3).
- Type/path consistency: `/images/cpu-kitchen-hero.svg` and `/images/cpu-kitchen-diagram.svg` match across Tasks 1–3; viewBoxes fixed in Global Constraints and each task.
- Red/green flow: Task 1 intentionally leaves the suite red on the missing hero image (1 `[images]` failure) and 5 broken links; Task 2 narrows to the single broken diagram link; Task 3 goes green. Each run step names the expected state, so a wrong expectation is caught immediately.
---

## Execution postscript (added at final review, 2026-12-31)

Two corrections surfaced during execution and verified by the final reviewer; future content posts should follow these instead of re-deriving them:

1. **Body-embedded images:** `{{ "<path>" | relURL }}` template actions do NOT evaluate inside Markdown content — they leak into output verbatim (the suite's `[leaks]` check catches this). Use a root-absolute path in `src` instead (e.g. `src="/images/x.svg"`); Hugo rewrites it to a page-relative URL at render time under `relativeURLs = true`, so the github.io subfolder preview still works. Verified via scratch builds and the built page (`../../images/...`).
2. **Red-state link count:** a new post's hero renders on 5 pages, not 4 — the article itself, the homepage card, `/blog/`, `/blog/page/2/` (pagination also renders the new card), and the category term page. With both new images missing, the expected broken-link count is 6, not 5.
