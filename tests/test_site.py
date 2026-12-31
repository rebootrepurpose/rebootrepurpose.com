#!/usr/bin/env python3
"""
Reboot Repurpose — site test suite.

Runs a fresh Hugo build into a temporary directory, then checks the built
site (the exact HTML that gets deployed) plus the content files behind it:

  1. build         hugo exits cleanly, no ERROR lines
  2. links         every internal href/src resolves to a built file
  3. structure     exactly one <h1> per page; every <img> has an alt attribute
  4. leaks         no unrendered Hugo template syntax ({{ ... }}) in output
  5. dead-links    no href="#" placeholder links
  6. frontmatter   title/description present; descriptions not truncated;
                   blog posts have image/categories/date and the image exists
  7. placeholders  known-deferred items (e.g. Formspree ID) reported as warnings

Usage:   python3 tests/test_site.py        (from anywhere; paths are resolved)
Exit:    0 = all checks passed, 1 = at least one failure.
"""

import os
import re
import subprocess
import sys
import tempfile

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

failures = []
warnings = []


def fail(check, detail):
    failures.append(f"[{check}] {detail}")


def warn(check, detail):
    warnings.append(f"[{check}] {detail}")


def ok(check, summary):
    print(f"  PASS  {check:<16} {summary}")


# ---------------------------------------------------------------- 1. build
print("Reboot Repurpose — site test suite\n")
print("Building site into a temp directory...")
tmp = tempfile.mkdtemp(prefix="rr-site-test-")
proc = subprocess.run(
    ["hugo", "-d", tmp], cwd=ROOT, capture_output=True, text=True
)
build_log = (proc.stdout or "") + (proc.stderr or "")
if proc.returncode != 0:
    fail("build", f"hugo exited {proc.returncode}:\n{build_log}")
    print("\n".join(failures))
    sys.exit(1)
if re.search(r"\bERROR\b", build_log):
    fail("build", "hugo reported ERROR lines:\n" + build_log)
else:
    for line in build_log.splitlines():
        if re.search(r"\bWARN\b", line):
            warn("build", line.strip())
    pages = sorted(
        os.path.join(dp, f)
        for dp, _, fns in os.walk(tmp)
        for f in fns
        if f.endswith(".html")
    )
    ok("build", f"hugo clean, {len(pages)} HTML pages")

# ------------------------------------------------- 2-5. per-page HTML checks
link_count = 0
broken = []
h1_bad = []
img_bad = []
leaks = []
dead = []

for page in pages:
    rel_page = os.path.relpath(page, tmp)
    with open(page, encoding="utf-8") as fh:
        html = fh.read()

    # Hugo emits redirect stubs for pagination aliases (e.g. /blog/page/1/);
    # they carry no content, so skip the content checks for them.
    if 'http-equiv="refresh"' in html:
        continue

    # internal links + images
    for attr in ("href", "src"):
        for value in re.findall(rf'{attr}="([^"]+)"', html):
            if value.startswith(("mailto:", "tel:", "javascript:", "#")):
                continue
            if value.startswith(("http://", "https://", "//")):
                continue  # external: not our job to check
            link_count += 1
            path = value.split("#")[0].split("?")[0]
            if not path:
                continue
            if path.startswith("/"):
                target = os.path.join(tmp, path.lstrip("/"))
            else:
                target = os.path.normpath(
                    os.path.join(os.path.dirname(page), path)
                )
            if not (
                os.path.isfile(target)
                or os.path.isdir(target)
                or os.path.isfile(os.path.join(target, "index.html"))
            ):
                broken.append(f"{rel_page} -> {value}")

    # structure
    if len(re.findall(r"<h1[\s>]", html)) != 1:
        h1_bad.append(rel_page)
    for tag in re.findall(r"<img\b[^>]*>", html):
        if "alt=" not in tag:
            img_bad.append(rel_page)

    # leaks + dead links. Unrendered Hugo actions always appear as paired
    # {{ ... }}, so the opening {{ is the reliable signal; a bare }} is not
    # (nested JSON-LD legitimately ends in }}}).
    if "{{" in html:
        leaks.append(rel_page)
    if re.search(r'href="#"', html):
        dead.append(rel_page)

if broken:
    fail("links", f"{len(broken)} broken internal link(s):\n    " + "\n    ".join(broken[:20]))
else:
    ok("links", f"{link_count} internal links, 0 broken")
if h1_bad:
    fail("structure", f"pages without exactly one <h1>: {', '.join(h1_bad)}")
else:
    ok("structure", "one <h1> per page")
if img_bad:
    fail("structure", f"<img> missing alt attribute on: {', '.join(img_bad)}")
else:
    ok("structure", "every <img> has an alt attribute")
if leaks:
    fail("leaks", f"unrendered template syntax on: {', '.join(leaks)}")
else:
    ok("leaks", "no template syntax leaked into output")
if dead:
    fail("dead-links", f'href="#" placeholder on: {", ".join(dead)}')
else:
    ok("dead-links", "no href=\"#\" placeholders")

# ------------------------------------------------------ 6. content frontmatter
md_files = sorted(
    os.path.join(dp, f)
    for dp, _, fns in os.walk(os.path.join(ROOT, "content"))
    for f in fns
    if f.endswith(".md")
)
fm_problems = []
missing_images = []
blog_count = 0

for md in md_files:
    rel = os.path.relpath(md, ROOT)
    with open(md, encoding="utf-8") as fh:
        text = fh.read()
    m = re.match(r"^---\n(.*?)\n---(?:\n|$)", text, re.S)
    if not m:
        fm_problems.append(f"{rel}: missing frontmatter block")
        continue
    fm = m.group(1)

    def field(key):
        mm = re.search(rf"^{key}:\s*(.+)$", fm, re.M)
        return mm.group(1).strip().strip('"') if mm else None

    title = field("title")
    desc = field("description")
    if not title:
        fm_problems.append(f"{rel}: no title")
    if not desc:
        fm_problems.append(f"{rel}: no description")
    elif desc.endswith(("…", "...")):
        fm_problems.append(f"{rel}: description truncated with ellipsis")

    is_blog = rel.startswith(os.path.join("content", "blog")) and rel != os.path.join("content", "blog", "_index.md")
    if is_blog:
        blog_count += 1
        image = field("image")
        cats = field("categories")
        date = field("date")
        if not image:
            fm_problems.append(f"{rel}: blog post without image")
        else:
            img_path = os.path.join(ROOT, "static", image.lstrip("/"))
            if not os.path.isfile(img_path):
                missing_images.append(f"{rel}: {image}")
        if not cats or cats in ("[]", ""):
            fm_problems.append(f"{rel}: blog post without categories")
        if not date:
            fm_problems.append(f"{rel}: blog post without date")

if fm_problems:
    fail("frontmatter", "\n    ".join(fm_problems))
else:
    ok("frontmatter", f"{len(md_files)} content files clean ({blog_count} blog posts)")
if missing_images:
    fail("images", f"referenced image files missing:\n    " + "\n    ".join(missing_images))
else:
    ok("images", "all referenced image files exist")

# ---------------------------------------------------- 7. known-deferred items
contact_html = os.path.join(tmp, "contact", "index.html")
if os.path.isfile(contact_html):
    with open(contact_html, encoding="utf-8") as fh:
        if "YOUR_FORM_ID" in fh.read():
            warn(
                "placeholders",
                "contact form still points at Formspree placeholder YOUR_FORM_ID (deferred by owner)",
            )
if not warnings:
    print("  PASS  placeholders     none")

# ---------------------------------------------------------------- 8. seo: default share image
og_default = os.path.join(ROOT, "static", "images", "og-default.png")
if not os.path.exists(og_default):
    fail("seo-image", "static/images/og-default.png is missing")
else:
    import struct
    with open(og_default, "rb") as fh:
        header = fh.read(24)
    # PNG layout: 8-byte signature, 4-byte chunk length, "IHDR", width, height
    if header[12:16] != b"IHDR":
        fail("seo-image", "og-default.png is not a valid PNG")
    else:
        w, h = struct.unpack(">II", header[16:24])
        if (w, h) != (1200, 630):
            fail("seo-image", f"og-default.png is {w}x{h}, expected 1200x630")
        else:
            ok("seo-image", "default share image present, 1200x630")

# ---------------------------------------------------------------- 9. seo: social meta tags
import glob
_before = len(failures)
pages_checked = 0
for page in sorted(glob.glob(os.path.join(tmp, "**", "*.html"), recursive=True)):
    rel = os.path.relpath(page, tmp)
    html = open(page, encoding="utf-8").read()
    if 'http-equiv="refresh"' in html:
        continue  # Hugo pagination redirect stub, not a rendered page
    pages_checked += 1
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
if len(failures) == _before:
    ok("seo-meta", f"og:image + twitter cards on {pages_checked} pages")

# ---------------------------------------------------------------- 10. seo: LocalBusiness schema
import json
_before = len(failures)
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
if len(failures) == _before:
    ok("seo-schema", "LocalBusiness JSON-LD on homepage, absent elsewhere")

# ---------------------------------------------------------------- 11. seo: Article schema
_before = len(failures)
post_html = open(os.path.join(tmp, "blog", "wiping-your-old-computer-before-recycling", "index.html"), encoding="utf-8").read()
art = None
for b in re.findall(r'<script type="application/ld\+json">(.*?)</script>', post_html, re.S):
    try:
        d = json.loads(b)
    except json.JSONDecodeError as e:
        fail("seo-article", f"blog post ld+json is not valid JSON: {e}")
        continue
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
if len(failures) == _before:
    ok("seo-article", "Article JSON-LD on blog posts, absent on listing and /about/")

# ------------------------------------------------- 12. internal link syntax
import glob
_before = len(failures)
# Hugo 0.172.2 renders the relref shortcode as plain text instead of an
# anchor, and relativeURLs only rewrites path-only links, so internal links
# must be written as [text](/path/).
for path in sorted(glob.glob(os.path.join(ROOT, "content", "**", "*.md"), recursive=True)):
    rel = os.path.relpath(path, ROOT)
    src = open(path, encoding="utf-8").read()
    for m in re.finditer(r'\{\{<\s*relref\b[^>]*>\}\}', src):
        fail("internal-links",
             f"{rel}: relref shortcode renders as plain text on Hugo 0.172.2 "
             "- use a path-only markdown link")
    for m in re.finditer(r'\]\(https?://rebootrepurpose\.com/[^)]*\)', src):
        fail("internal-links",
             f"{rel}: internal link is domain-prefixed "
             "- use a path-only link so relativeURLs rewrites it")
if len(failures) == _before:
    ok("internal-links", "no relref shortcodes; all internal links path-only")

# ------------------------------------------------------------------- summary
print()
if warnings:
    print(f"WARNINGS ({len(warnings)}) — known/deferred, not failures:")
    for w in warnings:
        print(f"  WARN  {w}")
    print()
if failures:
    print(f"FAILURES ({len(failures)}):")
    for f in failures:
        print(f"  FAIL  {f}")
    print("\nResult: FAIL")
    sys.exit(1)
print("Result: PASS — all checks green.")
sys.exit(0)