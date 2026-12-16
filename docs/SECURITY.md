# Security & Operations Guide

How rebootrepurpose.com stays safe, and what to do when something looks wrong.

## Why this site is hard to attack

The old WordPress site had a PHP runtime, a database, plugin code, and a public
admin login — four things attackers probe constantly. This site has **none of
them**. GitHub Pages serves pre-built static files: there is no server-side
code to exploit, no database to dump, no login page to brute-force, and no
plugins to keep patched. The only "software" that runs is Hugo at build time,
on GitHub's infrastructure, with the version pinned in
`.github/workflows/hugo.yml`.

What that still leaves to protect:

1. **The GitHub repository** — anyone with write access can change the site.
2. **The domain/DNS** — whoever controls DNS controls where the site points.
3. **The contact form** — spam bots will find it.
4. **Visitor privacy** — the audience includes minors.

## 1. Repository hygiene (do once, in GitHub settings)

- [ ] **Require 2FA** for all contributors: Settings → Password and authentication
      → "Require two-factor authentication".
- [ ] **Branch protection on `main`**: Settings → Branches → Add rule →
      require a pull request + at least 1 review before merging; enable
      "Require branches to be up to date before merging".
      (For a solo owner you can relax the review requirement, but keep the
      up-to-date check.)
- [ ] **Secret scanning + push protection**: Settings → Code security and
      analysis → enable both. Free on public repos.
- [ ] **Dependabot alerts**: not applicable (no package dependencies), but keep
      security advisories enabled.
- [ ] Review **Settings → Collaborators** quarterly — remove anyone who no
      longer needs write access.

## 2. Edge security with Cloudflare (recommended, free tier)

GitHub Pages cannot send custom HTTP response headers, so the edge layer adds
them. Steps:

1. Create a free Cloudflare account and **add the zone** `rebootrepurpose.com`.
2. Cloudflare scans and lists your existing DNS records. Recreate the GitHub
   Pages records (see README "Going live") inside Cloudflare and set them to
   **Proxied** (orange cloud).
3. At your registrar, replace the nameservers with the two Cloudflare
   nameservers it gives you.
4. In Cloudflare:
   - **SSL/TLS → Edge Certificates**: set *Always Use HTTPS* on; enable *HTTP
     Strict Transport Security* (max-age 31536000, include subdomains, preload
     optional).
   - **SSL/TLS → Overview**: encryption mode **Full**.
   - **Security → Settings**: Bot Fight Mode on; Security Level at least Medium.
   - **Rules → Transform Rules (or Page Rules)**: add response headers:

     | Header | Value |
     |---|---|
     | `Strict-Transport-Security` | `max-age=31536000; includeSubDomains` |
     | `X-Content-Type-Options` | `nosniff` |
     | `X-Frame-Options` | `DENY` |
     | `Referrer-Policy` | `strict-origin-when-cross-origin` |
     | `Permissions-Policy` | `camera=(), microphone=(), geolocation=()` |

5. The site already ships a **Content-Security-Policy** meta tag (see
   `layouts/baseof.html`) allowing only: self-hosted scripts/styles/images,
   Google Fonts, YouTube-nocookie and Vimeo embeds, and Formspree form posts.
   If you ever add a new third-party embed, update that policy or the browser
   will block it.

## 3. Contact form spam

- The form includes a **honeypot** field (`_gotcha`) that is invisible to
  humans but filled by bots; Formspree discards submissions where it's set.
- In the Formspree dashboard, also enable their built-in spam filtering and,
  if volume grows, add a CAPTCHA challenge.
- Never put student personal data in form messages — the audience is minors.
  The form is parent/guardian-facing; the site stores nothing.

## 4. Privacy posture

- **No analytics, no cookies, no trackers** of any kind.
- Videos use `youtube-nocookie.com` embeds, so YouTube sets no cookies until
  a visitor actually presses play.
- The Referrer-Policy meta limits what other sites learn about visitors.
- If analytics are ever wanted, use a privacy-preserving, cookieless option
  (e.g. Plausible or GoatCounter) and update the CSP `script-src`/`connect-src`
  accordingly.

## 5. Backup & disaster recovery

- **The git repository is the backup.** All content is Markdown in `content/`,
  all images in `static/images/`. Clone it anywhere and the site is rebuildable.
- Push to GitHub at least after every content session (a second copy lives in
  GitHub's infrastructure).
- Quarterly: `git clone` the repo to another machine or drive and run
  `hugo` to confirm it builds.
- If the repo is ever lost: the WordPress export JSONs from the migration
  (posts, pages, media) remain in the migration workspace as a last-resort
  source.

## 6. If something goes wrong

- **Site defaced or wrong content live**: revert with
  `git revert <commit> && git push` — GitHub Pages redeploys in ~1 minute.
  History makes every change reversible.
- **Suspicious commit in history**: rotate GitHub password + 2FA, audit
  collaborators, then rewrite history if needed (`git filter-repo`).
- **DNS hijack suspicion**: check registrar and Cloudflare login activity;
  enable registrar lock and 2FA on both accounts.
- **Form spam flooding**: tighten Formspree filters or add CAPTCHA.