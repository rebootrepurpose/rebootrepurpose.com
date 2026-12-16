# On-Site SEO Enhancements Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Add structured data (LocalBusiness + Article JSON-LD), Twitter card tags, and a default branded share image to the Hugo site — invisible to visitors, better understood by Google.

**Architecture:** Extend the existing manual-OG approach in `layouts/baseof.html`: two new JSON-LD partials injected conditionally (homepage → LocalBusiness; blog posts → Article), social meta tags fixed/extended in the `<head>`, and a generated 1200×630 PNG as the default share-image fallback. All verification extends the existing plain-Python suite `tests/test_site.py`.

**Tech Stack:** Hugo 0.172.2 templates; Python 3 + Pillow 10.2.0 (one-time image generation); existing test suite (`python3 tests/test_site.py`, builds to a temp dir and checks the output).

**Spec:** `docs/superpowers/specs/2026-12-15-onsite-seo-design.md`

## Global Constraints

- `relativeURLs = true` is enabled site-wide — every URL inside JSON-LD and social meta tags must be **absolute** (`.Permalink`, `absURL`); never `relURL` there. Verified: `absURL` normalizes leading-slash paths (`/images/x.webp` → `https://rebootrepurpose.com/images/x.webp`, no double slash).
- JSON-LD lives in `<script type="application/ld+json">` — a data block, not subject to CSP `script-src 'self'`. Do not change the CSP.
- The existing suite checks (build, links, structure, leaks, dead-links, frontmatter, placeholders) must keep passing — the alt-text requirement is already enforced by the `structure` check; no extra alt work needed.
- Contact values come from site params (`phoneHref`, `email`, `instagram`, `author`, `description`) — do not hardcode them in partials. Exception: opening hours are hardcoded `09:00`–`17:00` Mon–Fri in the LocalBusiness partial (the `params.hours` display string is not machine-readable); add a comment in the partial noting it mirrors `params.hours`.
- No visual, design, or content changes. Commit after every task; push only in the final task.

## Review Focus

1. Pages **without** an `image` front-matter param (home, about, services, workshops, hardware, contact, our-work, listings) must still emit a valid absolute `og:image`/`twitter:image` — the default fallback. Pinned by Task 2's test over *every* built page.
2. JSON-LD blocks must be **valid JSON** — a template slip produces broken JSON that Google silently ignores. Pinned by Tasks 3–4 tests parsing every `ld+json` block with `json.loads`.
3. `relativeURLs = true` must not leak relative paths into schema/social URLs. Pinned by Tasks 2–4 asserting every such URL starts with `https://rebootrepurpose.com/`.
4. The blog **listing** page (`/blog/`) and non-blog pages must NOT carry Article schema; only the homepage carries LocalBusiness. Pinned by Tasks 3–4 absence assertions.
5. New tags must not break the existing suite (leaks/links/structure). Pinned by Task 5 running the full suite.

---

### Task 1: Default share image

**Files:**
- Create: `scripts/generate-og-image.py`
- Create: `static/images/og-default.png` (generated output, committed)
- Modify: `tests/test_site.py`

**Interfaces:**
- Consumes: nothing.
- Produces: `static/images/og-default.png` — 1200×630 PNG, referenced by Task 2 as the default `og:image`/`twitter:image` fallback.

- [ ] **Step 1: Write the failing test** — add a section to `tests/test_site.py` (after the existing checks, before the summary):

```python
# ---------------------------------------------------------------- 8. seo: default share image
og_default = os.path.join(ROOT, "static", "images", "og-default.png")
if not os.path.exists(og_default):
    fail("seo-image", "static/images/og-default.png is missing")
else:
    from PIL import Image
    with Image.open(og_default) as im:
        if im.size != (1200, 630):
            fail("seo-image", f"og-default.png is {im.size}, expected (1200, 630)")
        else:
            ok("seo-image", "default share image present, 1200x630")
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 tests/test_site.py`
Expected: FAIL — `[seo-image] static/images/og-default.png is missing`

- [ ] **Step 3: Write `scripts/generate-og-image.py` and run it**

Pillow script: 1200×630 canvas, light background (`#f7fafc`), green accent (`#22694b`, e.g. a side band or rounded bar), site name "Reboot Repurpose" and tagline "Rebooting Technology. Repurposing the Future." in dark text (`#111827`), `static/images/logo.png` composited (resize to ~200px). Use a system DejaVu font or Pillow's default. Output: `static/images/og-default.png`. Run: `python3 scripts/generate-og-image.py`

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 tests/test_site.py`
Expected: PASS for `seo-image`; all pre-existing checks still pass.

- [ ] **Step 5: Commit**

```bash
git add scripts/generate-og-image.py static/images/og-default.png tests/test_site.py
git commit -m "add default 1200x630 branded share image + test"
```

---

### Task 2: Social meta tags — og:image fix, default fallback, Twitter cards

**Files:**
- Modify: `layouts/baseof.html` (the `{{/* Open Graph / social */}}` block in `<head>`)
- Modify: `tests/test_site.py`

**Interfaces:**
- Consumes: `static/images/og-default.png` (Task 1).
- Produces: every built page emits absolute `og:image` (page image or default), `twitter:card` = `summary_large_image`, `twitter:title`, `twitter:description`, `twitter:image`.

- [ ] **Step 1: Write the failing test** — new section reading built pages from the suite's `tmp` build dir:

```python
# ---------------------------------------------------------------- 9. seo: social meta tags
import glob
for page in sorted(glob.glob(os.path.join(tmp, "**", "*.html"), recursive=True)):
    rel = os.path.relpath(page, tmp)
    html = open(page, encoding="utf-8").read()
    m = re.search(r'<meta property="og:image" content="([^"]*)"', html)
    if not m:
        fail("seo-meta", f"{rel}: missing og:image")
        continue
    url = m.group(1)
    if not url.startswith("https://rebootrepurpose.com/") or "//images" in url:
        fail("seo-meta", f"{rel}: og:image not absolute/clean: {url}")
    for tag in ('name="twitter:card"', 'name="twitter:title"',
                'name="twitter:description"', 'name="twitter:image"'):
        if tag not in html:
            fail("seo-meta", f"{rel}: missing {tag}")
# spot checks: blog post uses its own image; homepage uses the default
post = open(os.path.join(tmp, "blog", "wiping-your-old-computer-before-recycling", "index.html"), encoding="utf-8").read()
if "cybersecurity.webp" not in post:
    fail("seo-meta", "blog post og:image is not its own image")
home_html = open(os.path.join(tmp, "index.html"), encoding="utf-8").read()
if "og-default.png" not in home_html:
    fail("seo-meta", "homepage og:image is not the default image")
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 tests/test_site.py`
Expected: FAIL — homepage missing og:image; blog posts double-slash URLs; twitter tags missing.

- [ ] **Step 3: Fix the head block in `layouts/baseof.html`**

Replace the single `{{ with .Params.image }}...og:image...{{ end }}` line with a fallback variable + Twitter tags (skeleton):

```html
{{- $ogImage := "images/og-default.png" | absURL }}
{{- with .Params.image }}{{ $ogImage = . | absURL }}{{ end }}
<meta property="og:image" content="{{ $ogImage }}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{{ if .IsHome }}{{ site.Title }} — {{ site.Params.tagline }}{{ else }}{{ .Title }} | {{ site.Title }}{{ end }}">
<meta name="twitter:description" content="{{ with .Description }}{{ . }}{{ else }}{{ site.Params.description }}{{ end }}">
<meta name="twitter:image" content="{{ $ogImage }}">
```

(`twitter:card` is unconditionally `summary_large_image` because the default fallback guarantees every page has an image — the spec's conditional collapses.)

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 tests/test_site.py`
Expected: PASS for `seo-meta`; all pre-existing checks still pass.

- [ ] **Step 5: Commit**

```bash
git add layouts/baseof.html tests/test_site.py
git commit -m "fix og:image to absolute URL with default fallback; add Twitter card tags"
```

---

### Task 3: LocalBusiness JSON-LD on the homepage

**Files:**
- Create: `layouts/partials/schema-local-business.html`
- Modify: `layouts/baseof.html` (inject in `<head>`)
- Modify: `tests/test_site.py`

**Interfaces:**
- Consumes: site params `title`, `description`, `phoneHref`, `email`, `serviceArea`, `instagram`; `absURL` for logo/default image.
- Produces: homepage `<head>` contains exactly one `<script type="application/ld+json">` block with `@type: "LocalBusiness"`; no other page contains a LocalBusiness block.

- [ ] **Step 1: Write the failing test**

```python
# ---------------------------------------------------------------- 10. seo: LocalBusiness schema
import json
home_html = open(os.path.join(tmp, "index.html"), encoding="utf-8").read()
blocks = re.findall(r'<script type="application/ld\+json">(.*?)</script>', home_html, re.S)
lb = None
for b in blocks:
    try:
        d = json.loads(b)
    except json.JSONDecodeError as e:
        fail("seo-schema", f"homepage ld+json is not valid JSON: {e}")
        continue
    if d.get("@type") == "LocalBusiness":
        lb = d
if lb is None:
    fail("seo-schema", "homepage has no LocalBusiness JSON-LD")
else:
    for prop, expect in [("name", "Reboot Repurpose"), ("telephone", "+14694308495"),
                         ("email", "contact@rebootrepurpose.com")]:
        if lb.get(prop) != expect:
            fail("seo-schema", f"LocalBusiness.{prop} = {lb.get(prop)!r}, expected {expect!r}")
    hours = (lb.get("openingHoursSpecification") or [{}])[0]
    if hours.get("opens") != "09:00" or hours.get("closes") != "17:00" \
       or "Monday" not in hours.get("dayOfWeek", []) or "Saturday" in hours.get("dayOfWeek", []):
        fail("seo-schema", f"openingHoursSpecification wrong: {hours}")
    if not any("instagram.com/rebootrepurpose" in s for s in lb.get("sameAs", [])):
        fail("seo-schema", "LocalBusiness.sameAs missing Instagram")
# absence: a non-home page must not carry LocalBusiness
about_html = open(os.path.join(tmp, "about", "index.html"), encoding="utf-8").read()
if "LocalBusiness" in about_html:
    fail("seo-schema", "LocalBusiness schema leaked onto /about/")
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 tests/test_site.py`
Expected: FAIL — `homepage has no LocalBusiness JSON-LD`

- [ ] **Step 3: Create the partial and inject it**

`layouts/partials/schema-local-business.html`: build a dict (`@context`, `@type: LocalBusiness`, `name`, `description`, `url` = `.Permalink`, `telephone` = `site.Params.phoneHref`, `email`, `logo` = logo `absURL`, `areaServed` = `site.Params.serviceArea`, `openingHoursSpecification` (hardcoded Mon–Fri 09:00–17:00 + sync comment), `sameAs` = list with `site.Params.instagram` when set), then render `{{ $schema | jsonify | safeHTML }}` inside `<script type="application/ld+json">`. Omit empty properties rather than emitting nulls.

In `layouts/baseof.html` `<head>`, after the social block: `{{ if .IsHome }}{{ partial "schema-local-business" . }}{{ end }}`

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 tests/test_site.py`
Expected: PASS for `seo-schema`; all pre-existing checks still pass.

- [ ] **Step 5: Commit**

```bash
git add layouts/partials/schema-local-business.html layouts/baseof.html tests/test_site.py
git commit -m "add LocalBusiness JSON-LD schema on homepage"
```

---

### Task 4: Article JSON-LD on blog posts

**Files:**
- Create: `layouts/partials/schema-article.html`
- Modify: `layouts/baseof.html` (inject in `<head>`)
- Modify: `tests/test_site.py`

**Interfaces:**
- Consumes: page `.Title`, `.Description`, `.Params.image`, `.Date`, `.Lastmod`, `.Permalink`; `site.Params.author`, `site.Title`.
- Produces: each blog post `<head>` contains one `<script type="application/ld+json">` with `@type: "Article"`; the `/blog/` listing and all non-blog pages contain none.

- [ ] **Step 1: Write the failing test**

```python
# ---------------------------------------------------------------- 11. seo: Article schema
post_html = open(os.path.join(tmp, "blog", "wiping-your-old-computer-before-recycling", "index.html"), encoding="utf-8").read()
art = None
for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', post_html, re.S):
    d = json.loads(b)
    if d.get("@type") == "Article":
        art = d
if art is None:
    fail("seo-article", "blog post has no Article JSON-LD")
else:
    if not art.get("headline"):
        fail("seo-article", "Article.headline missing")
    if not re.match(r"^\d{4}-\d{2}-\d{2}$", str(art.get("datePublished", ""))):
        fail("seo-article", f"datePublished not ISO: {art.get('datePublished')}")
    img = art.get("image")
    img0 = img[0] if isinstance(img, list) else img
    if not str(img0).startswith("https://rebootrepurpose.com/images/"):
        fail("seo-article", f"Article.image not absolute: {img0}")
# absence: blog listing and a normal page must not carry Article
listing = open(os.path.join(tmp, "blog", "index.html"), encoding="utf-8").read()
if '"@type": "Article"' in listing or '"@type":"Article"' in listing:
    fail("seo-article", "Article schema leaked onto /blog/ listing")
about_html_4 = open(os.path.join(tmp, "about", "index.html"), encoding="utf-8").read()
if '"Article"' in about_html_4:
    fail("seo-article", "Article schema leaked onto /about/")
```

- [ ] **Step 2: Run test to verify it fails**

Run: `python3 tests/test_site.py`
Expected: FAIL — `blog post has no Article JSON-LD`

- [ ] **Step 3: Create the partial and inject it**

`layouts/partials/schema-article.html`: dict with `@context`, `@type: "Article"`, `headline` = `.Title`, `description` = `.Description` (fallback `.Summary | plainify`), `image` = list with `.Params.image | absURL` when set, `datePublished` = `.Date.Format "2006-01-02"`, `dateModified` = `.Lastmod.Format "2006-01-02"` when `.Lastmod` is non-zero, `author` = `{"@type": "Organization", "name": site.Params.author}`, `publisher` = `{"@type": "Organization", "name": site.Title, "logo": {"url": logo absURL}}`, `mainEntityOfPage` = `.Permalink`; render via `jsonify | safeHTML`.

In `layouts/baseof.html` `<head>`: `{{ if and .IsPage (eq .Section "blog") }}{{ partial "schema-article" . }}{{ end }}`

- [ ] **Step 4: Run test to verify it passes**

Run: `python3 tests/test_site.py`
Expected: PASS for `seo-article`; all pre-existing checks still pass.

- [ ] **Step 5: Commit**

```bash
git add layouts/partials/schema-article.html layouts/baseof.html tests/test_site.py
git commit -m "add Article JSON-LD schema on blog posts"
```

---

### Task 5: Full verification and publish

**Files:**
- Modify: none expected (fixes only if verification surfaces an issue)

**Interfaces:**
- Consumes: Tasks 1–4 outputs.
- Produces: published site with all SEO tags live.

- [ ] **Step 1: Run the full suite**

Run: `python3 tests/test_site.py`
Expected: exit 0 — every section passes, including all pre-existing checks.

- [ ] **Step 2: Push**

```bash
git push
```

Expected: GitHub Actions workflow deploys (watch with `gh run list --repo rebootrepurpose/rebootrepurpose.com`).

- [ ] **Step 3: Verify on the live site**

Once the deploy completes: fetch `https://rebootrepurpose.com/` (or `http://` with `--resolve rebootrepurpose.com:80:185.199.108.153` while the certificate is still issuing) and confirm the LocalBusiness JSON-LD block and twitter tags are present; spot-check one blog post for Article schema. Also confirm the github.io preview still renders (relativeURLs unaffected).

- [ ] **Step 4: Report to the user**

Summarize what went live and where; remind that off-site steps (Search Console, Business Profile) remain deferred by choice.