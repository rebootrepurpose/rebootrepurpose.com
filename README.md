# Reboot Repurpose — website

The rebootrepurpose.com website, rebuilt as a fast, secure static site with
[Hugo](https://gohugo.io) and hosted free on GitHub Pages.

No WordPress, no database, no admin login to hack — just Markdown files and
a build step that runs automatically on GitHub.

---

## Quick start (preview locally)

You need [Hugo extended](https://gohugo.io/getting-started/installing/) installed
(version 0.172 or newer), then:

```bash
hugo server -D
```

Open http://localhost:1313 — changes to files reload instantly.

## How to publish a new blog post

You never need to touch code for this. From any browser:

1. Go to this repository on github.com → `content/blog/` folder.
2. Click **Add file → Create new file**.
3. Name it like `my-new-post.md` (lowercase, dashes instead of spaces).
4. Write the post using this template:

   ```markdown
   ---
   title: "My Post Title"
   date: 2026-12-14
   categories: ["Recycling"]
   image: "/images/pc-building.webp"
   description: "One-sentence summary shown in listings and search results."
   ---

   Your post text here. Use ## for section headings and - for bullet lists.
   ```

5. Commit. GitHub rebuilds the site in about a minute and it's live.

**Categories** used so far: `Recycling`, `Security`, `Repairs`, `Workshops`,
`Buying Guide`. New ones work automatically — just use them in the front matter.

## How to add an animated video to a post

1. Upload the video to YouTube (set it to **Unlisted** or Public) or Vimeo.
2. In your post's Markdown, add this line where the video should appear:

   ```markdown
   {{< video src="https://www.youtube.com/watch?v=YOUR_VIDEO_ID" title="What the video explains" >}}
   ```

   Vimeo works too: `{{< video src="https://vimeo.com/123456789" title="..." >}}`

The video appears as a responsive player with a caption. Don't put video files
in this repository — GitHub Pages isn't a video host and files over ~100 MB
will be rejected.

## Updating contact info, phone, hours, stats

Open `hugo.toml` and edit the `[params]` section — phone, email, service area,
hours, social links, and the homepage statistics all live there and update
every page at once.

## The contact form

The form on `/contact/` needs a free endpoint from [Formspree](https://formspree.io):

1. Create an account and a form; copy your form ID.
2. In `content/contact.md`, replace `YOUR_FORM_ID` in the form's `action` URL.

Until then, the page also shows the direct email address.

## Tests

Before publishing (or after any big change), run the test suite:

```bash
python3 tests/test_site.py
```

It builds the site into a temporary directory — your preview server and the
`public/` folder are untouched — then checks the built HTML:

- **build** — Hugo compiles with no errors
- **links** — every internal link and image path resolves to a real file
- **structure** — exactly one `<h1>` per page; every `<img>` has an `alt`
- **leaks** — no unrendered template syntax (`{{ ... }}`) in the output
- **dead links** — no `href="#"` placeholders
- **frontmatter** — titles and descriptions present, descriptions not
  truncated, blog posts have image/categories/date and the image file exists

Known-deferred items (like the Formspree form ID) are reported as warnings,
not failures. Exit code 0 means all green.

## Design notes

- **Light and dark themes** with a toggle in the header. The default follows
  the visitor's OS setting; their choice is remembered in their browser.
- Accessible by design: WCAG-AA contrast, visible focus rings, skip-to-content
  link, semantic landmarks, and `prefers-reduced-motion` support.
- Images: put them in `static/images/` and prefer **WebP** (e.g.
  `cwebp -q 80 -resize 1600 0 photo.jpg -o photo.webp`) — the migrated blog
  images were converted this way, cutting them 4–6×.

## Security

The site is built to be hard to attack: static files only (no PHP, no
database, no admin login), a Content-Security-Policy meta tag, a honeypot
field on the contact form, privacy-preserving video embeds, and zero
trackers. Hardening steps — Cloudflare edge headers, repository hygiene,
backup routine, and incident response — are in [docs/SECURITY.md](docs/SECURITY.md).

## Deployment

Every push to `main` triggers the GitHub Actions workflow in
`.github/workflows/hugo.yml`, which builds the site and publishes it to GitHub
Pages. Watch progress in the **Actions** tab.

## Going live: DNS checklist

The site is already configured for the custom domain (`static/CNAME`).
To point rebootrepurpose.com at GitHub Pages:

1. In your GitHub repo: **Settings → Pages →** set Source to *GitHub Actions*
   (the workflow handles the rest).
2. In **Settings → Pages → Custom domain**, enter `rebootrepurpose.com` and
   enable *Enforce HTTPS* (after DNS propagates).
3. At your domain registrar, replace the current WordPress hosting DNS with:
   - `@` (apex) A records: `185.199.108.153`, `185.199.109.153`,
     `185.199.110.153`, `185.199.111.153`
   - `www` CNAME: `<your-github-username>.github.io`
4. Keep the old WordPress site running until DNS propagates (up to 48h), then
   export any last content and retire it.
5. Add 301 redirects from old WordPress URLs if you had shared links — the
   post slugs are unchanged, so most URLs already match.

## Roadmap

- **Phase 1 (this repo):** redesigned static site, migrated content, blog with
  categories/tags, video embeds, fixed contact links.
- **Phase 2:** AI academic planning tool for students — a small serverless
  function (Cloudflare Workers free tier) proxying the Claude API, embedded in
  this site. Stateless by design: no student accounts, no stored personal data.