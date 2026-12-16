# On-Site SEO Enhancements — Design

**Date:** 2026-12-15
**Status:** awaiting approval
**Scope decision:** user chose "on-site only" — off-site steps (Search Console, sitemap submission, Google Business Profile) are deferred and may be guided later.

## Intent and why

The site already has solid SEO fundamentals: per-page titles and descriptions, Open Graph tags, canonical URLs, sitemap.xml, robots.txt. What's missing is structured data that tells search engines exactly what the business is, plus small social-tag gaps. Goal: better machine understanding and richer search results. No visible changes to visitors.

## Goals

1. **LocalBusiness JSON-LD on the homepage** — name, description, url, telephone `(469) 430-8495`, email, opening hours (Mon–Fri 09:00–17:00), areaServed (DFW area), logo, sameAs (Instagram). No street address: service-area business, user has not provided a public address (add later if provided).
2. **Article JSON-LD on blog posts** — headline, description, image (absolute URL), datePublished (front matter has `date`), author/publisher as the organization.
3. **Twitter/X card tags on all pages** — `twitter:card` = `summary_large_image` when an image exists, `summary` otherwise; plus title, description, image.
4. **Default share image** — generate a 1200×630 branded PNG (site name + tagline + logo) with Pillow (installed, v10.2.0); used as og:image/twitter:image fallback for pages without a page-specific image. Generated file is committed; Pillow is a one-time local tool, not a site dependency.

## Non-goals

- No visual/design changes; no content changes.
- No off-site SEO work in this change.
- No migration of existing Open Graph tags.

## Constraints

- Hugo templates; extend the existing manual-OG approach in `layouts/baseof.html` rather than Hugo `_internal` templates.
- `relativeURLs = true` is enabled — JSON-LD requires **absolute** URLs, so schema must use `.Permalink` / `site.BaseURL`, not `relURL`.
- CSP: `<script type="application/ld+json">` is a data block, not an executable script — `script-src 'self'` does not block it. Verified; no CSP change needed.
- Existing `?v=N` cache-bust convention applies if CSS changes (none expected here).

## Approaches

1. **Extend existing templates (chosen):** JSON-LD partials + Twitter tags added to `baseof.html` with conditional logic (home → LocalBusiness; blog single → Article). Consistent with the existing manual OG approach; minimal diff; no rework of working tags.
2. **Hugo `_internal` templates** (`_internal/schema.json`, `_internal/twitter_cards.html`): idiomatic auto-injection, but would require reworking the existing working manual OG tags for no user-visible benefit. Rejected.
3. **External SEO service/plugin:** overkill for a static Hugo site with full template control. Rejected.

## What's left to the builder

- Exact schema property set and fallbacks (e.g., omit empty properties rather than emit nulls).
- Default-image generation details (layout, colors from existing brand).
- Spot-check image alt text while editing templates; fix obvious gaps only.

## Verification

- Build locally; every JSON-LD block parses as valid JSON and contains required properties.
- Tags present on: homepage (LocalBusiness + default og:image), a blog post (Article + its image), an inner page (Twitter tags + default og:image).
- Push, then confirm on the live site.