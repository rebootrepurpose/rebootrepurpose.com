#!/usr/bin/env python3
"""Generate the default 1200x630 social share image (og-default.png).

One-time branding tool — the generated PNG is committed, this script is
only needed when the brand changes. Requires Pillow; the brew `python3`
lacks it (PEP 668), so run with the system interpreter:

    /usr/bin/python3.12 scripts/generate-og-image.py
"""

import os

from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "static", "images", "og-default.png")
LOGO = os.path.join(ROOT, "static", "images", "logo.png")

W, H = 1200, 630
BG = "#f7fafc"      # --bg-soft from the site palette
GREEN = "#22694b"   # --badge-text accent
DARK = "#111827"    # --text-strong
MUTED = "#374151"   # --text

DEJAVU_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"
DEJAVU = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"


def load_font(path, size):
    if os.path.exists(path):
        return ImageFont.truetype(path, size)
    return ImageFont.load_default(size)


def main():
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    # left accent band
    d.rectangle([0, 0, 23, H], fill=GREEN)

    # logo, vertically centered
    logo = Image.open(LOGO).convert("RGBA").resize((200, 200), Image.LANCZOS)
    img.paste(logo, (90, (H - 200) // 2), logo)

    # site name + accent bar + two-line tagline
    d.text((340, 205), "Reboot Repurpose", font=load_font(DEJAVU_BOLD, 72), fill=DARK)
    d.rectangle([344, 305, 584, 313], fill=GREEN)
    tag = load_font(DEJAVU, 32)
    d.text((340, 340), "Rebooting Technology.", font=tag, fill=MUTED)
    d.text((340, 382), "Repurposing the Future.", font=tag, fill=MUTED)

    img.save(OUT)
    print(f"wrote {OUT} ({W}x{H})")


if __name__ == "__main__":
    main()