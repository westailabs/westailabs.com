#!/usr/bin/env python3
"""Generate assets/og-image.png, the 1200x630 social share card.

A plain branded card in the site palette (charcoal, light text, one cyan accent), not a page screenshot, so it
doesn't go stale when the homepage changes. Re-run after changing the
copy or palette below:

    python3 scripts/make_og_image.py            # writes assets/og-image.png
    python3 scripts/make_og_image.py out.png    # writes somewhere else

Needs Pillow. Uses the self-hosted Source Serif 4 variable font in
assets/fonts/ first (the site's heading face). If that can't be loaded,
fonts are looked up by name with fc-match, trying installed Source Serif
first and falling back to other serifs, then DejaVu Serif, then Pillow's
built-in font.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Palette and copy: keep in sync with :root in _layouts/default.html and the homepage hero.
# Flat colors only: no gradients, no glow, no stock imagery.
BG = "#1e2024"
TEXT = "#e2e8f0"
MUTED = "#94a3b8"
ACCENT = "#22d3ee"
RULE = "#6a7483"
LINE = "Bringing AI to Ozarks businesses, on your terms."
PLACE = "Springfield, Missouri"
DOMAIN = "westailabs.com"

W, H = 1200, 630
MARGIN = 90

REPO = Path(__file__).resolve().parent.parent
DEFAULT_OUT = REPO / "assets" / "og-image.png"
# The horizontal lockup (stencil W, hazard band, cyan cursor, "West AI Labs"), a 1024 px wide
# transparent PNG exported from assets/brand/logo-horizontal-dark.svg.
LOGO = REPO / "assets" / "brand" / "logo-horizontal-dark.png"
LOGO_H = 64

SEMIBOLD = ["Source Serif 4:semibold", "Source Serif Pro:semibold", "IBM Plex Serif:semibold",
            "Noto Serif:semibold", "DejaVu Serif:bold"]
REGULAR = ["Source Serif 4:regular", "Source Serif Pro:regular", "IBM Plex Serif:regular",
           "Noto Serif:regular", "DejaVu Serif:book"]


SITE_FONT = REPO / "assets" / "fonts" / "source-serif-4-latin-var.woff2"


def site_font(weight: int, size: int) -> ImageFont.FreeTypeFont | None:
    """The self-hosted Source Serif 4 variable font, at a weight and optical size."""
    try:
        font = ImageFont.truetype(str(SITE_FONT), size)
        font.set_variation_by_axes([weight, min(max(size, 8), 60)])
        return font
    except (OSError, ValueError, AttributeError):
        return None  # no file, or a FreeType build without woff2 / variation support


def find_font(patterns: list[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
    weight = 600 if "semibold" in patterns[0] else 400
    font = site_font(weight, size)
    if font is not None:
        return font
    for pat in patterns:
        family = pat.split(":")[0].lower()
        try:
            out = subprocess.run(["fc-match", "-f", "%{family}|%{file}", pat],
                                 capture_output=True, text=True, check=True).stdout
        except (OSError, subprocess.CalledProcessError):
            break  # no fontconfig; go straight to the fallbacks below
        families, _, path = out.partition("|")
        # fc-match always returns *something*; only accept a real match on the family.
        if path and family in families.lower():
            return ImageFont.truetype(path, size)
    for name in ("DejaVuSerif.ttf", "DejaVuSerif-Bold.ttf"):
        try:
            return ImageFont.truetype(name, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def wrap(draw: ImageDraw.ImageDraw, text: str, font, width: int) -> list[str]:
    lines, cur = [], ""
    for word in text.split():
        trial = f"{cur} {word}".strip()
        if draw.textlength(trial, font=font) <= width or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    lines.append(cur)
    return lines


def main(out: Path) -> None:
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)

    head = find_font(SEMIBOLD, 66)
    small = find_font(REGULAR, 28)

    # Logo lockup. Its cursor is the card's cyan accent, so there is no separate rule.
    y = MARGIN
    logo = Image.open(LOGO).convert("RGBA")
    logo = logo.resize((round(logo.width * LOGO_H / logo.height), LOGO_H), Image.LANCZOS)
    img.paste(logo, (MARGIN, y), logo)

    # Headline, wrapped to the content width. Prefer a break after a comma
    # when both sides fit, so "…businesses, / on your terms." matches the hero.
    y += LOGO_H + 64
    content_w = W - 2 * MARGIN
    if ", " in LINE:
        first, rest = LINE.split(", ", 1)
        first = first + ","
        if d.textlength(first, font=head) <= content_w and d.textlength(rest, font=head) <= content_w:
            lines = [first, rest]
        else:
            lines = wrap(d, LINE, head, content_w)
    else:
        lines = wrap(d, LINE, head, content_w)
    for line in lines:
        d.text((MARGIN, y), line, font=head, fill=TEXT)
        y += int(66 * 1.18)

    # Footer row: place on the left, domain on the right, above a hairline.
    base = H - MARGIN
    d.line([MARGIN, base - 50, W - MARGIN, base - 50], fill=RULE, width=1)
    d.text((MARGIN, base - 28), PLACE, font=small, fill=MUTED)
    dw = d.textlength(DOMAIN, font=small)
    d.text((W - MARGIN - dw, base - 28), DOMAIN, font=small, fill=ACCENT)

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT)
