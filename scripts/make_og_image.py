#!/usr/bin/env python3
"""Generate assets/og-image.png, the 1200x630 social share card.

A plain branded card in the site palette, not a page screenshot, so it
doesn't go stale when the homepage changes. Re-run after changing the
copy or palette below:

    python3 scripts/make_og_image.py            # writes assets/og-image.png
    python3 scripts/make_og_image.py out.png    # writes somewhere else

Needs Pillow. Fonts are looked up by name with fc-match, trying Source
Serif (the site's heading face) first and falling back to other serifs,
then DejaVu Serif, then Pillow's built-in font.
"""
from __future__ import annotations

import subprocess
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

# Palette and copy: keep in sync with :root in _layouts/default.html and the homepage hero.
PAPER = "#f7f4ee"
INK = "#1d1c1a"
MUTED = "#5c574f"
ACCENT = "#1f5c55"
WORDMARK = "West AI Labs"
LINE = "I build AI systems that run where your data lives."
PLACE = "Springfield, Missouri"
DOMAIN = "westailabs.com"

W, H = 1200, 630
MARGIN = 90

REPO = Path(__file__).resolve().parent.parent
DEFAULT_OUT = REPO / "assets" / "og-image.png"

SEMIBOLD = ["Source Serif 4:semibold", "Source Serif Pro:semibold", "IBM Plex Serif:semibold",
            "Noto Serif:semibold", "DejaVu Serif:bold"]
REGULAR = ["Source Serif 4:regular", "Source Serif Pro:regular", "IBM Plex Serif:regular",
           "Noto Serif:regular", "DejaVu Serif:book"]


def find_font(patterns: list[str], size: int) -> ImageFont.FreeTypeFont | ImageFont.ImageFont:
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
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    mark = find_font(SEMIBOLD, 44)
    head = find_font(SEMIBOLD, 66)
    small = find_font(REGULAR, 28)

    # Wordmark, then the thin teal rule.
    y = MARGIN
    d.text((MARGIN, y), WORDMARK, font=mark, fill=INK)
    y += 44 + 34
    d.rectangle([MARGIN, y, MARGIN + 120, y + 3], fill=ACCENT)

    # Headline, wrapped to the content width.
    y += 3 + 52
    for line in wrap(d, LINE, head, W - 2 * MARGIN):
        d.text((MARGIN, y), line, font=head, fill=INK)
        y += int(66 * 1.18)

    # Footer row: place on the left, domain on the right, above a hairline.
    base = H - MARGIN
    d.line([MARGIN, base - 50, W - MARGIN, base - 50], fill="#dcd3c3", width=1)
    d.text((MARGIN, base - 28), PLACE, font=small, fill=MUTED)
    dw = d.textlength(DOMAIN, font=small)
    d.text((W - MARGIN - dw, base - 28), DOMAIN, font=small, fill=ACCENT)

    out.parent.mkdir(parents=True, exist_ok=True)
    img.save(out, "PNG", optimize=True)
    print(f"wrote {out} ({out.stat().st_size // 1024} KB)")


if __name__ == "__main__":
    main(Path(sys.argv[1]) if len(sys.argv) > 1 else DEFAULT_OUT)
