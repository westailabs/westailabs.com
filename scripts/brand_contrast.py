#!/usr/bin/env python3
"""WCAG 2.x contrast report for West AI Labs palettes.

The site has no shared CSS file. Tokens live in `_layouts/default.html`
(:root) and in page-level CSS (index.html, local/index.html, research
layouts). This script does not parse those files; it reads the tables
below, which were copied from the source at the commits named here.

Palettes
  live     The applied theme: approved charcoal / single-cyan palette
           (approved by Jason West, 29 Nov 2026), on branch
           feat/cyberpunk-theme cut from develop f113051. Source: :root in
           `_layouts/default.html`; every page uses those tokens, and
           `scripts/make_og_image.py` repeats them. test_brand_contrast.py
           fails if these drift from the CSS.
  e5d16b2  Pre-refresh dark / cyberpunk snapshot (the last main commit
           with the dark palette, immediately before the homepage-refresh
           merge). Source: `_layouts/default.html` :root and
           `local/index.html` `.lp` overrides at that commit.
  paper    Post-refresh warm paper look, introduced in develop ce5647d
           (first deployed by main at 3c7fe6c). Styles are unchanged at
           the branch base, develop f113051; origin/main ac4d80f has the
           same tree as f113051, so this is what main deploys until the
           theme branch is merged. Historical on this
           branch; kept for comparison.

Usage
    python3 scripts/brand_contrast.py
    python3 scripts/brand_contrast.py --markdown
    python3 scripts/brand_contrast.py --json

WCAG 2.2 contrast (same thresholds as 2.0 / 2.1 for text):
    Normal text  AA 4.5:1   AAA 7:1
    Large text   AA 3:1     AAA 4.5:1
        Large = 18pt (24px) or 14pt bold (18.67px).
    Non-text UI  3:1  (WCAG 2.1 / 2.2 success criterion 1.4.11), used
        here for hairlines, borders, and other graphical objects.

Relative luminance follows WCAG 2 definition (sRGB, 0.04045 breakpoint).
"""
from __future__ import annotations

import argparse
import json
import sys
from typing import Iterable

# ---------------------------------------------------------------------------
# Color tables (source of truth for this script)
# ---------------------------------------------------------------------------

def _rgb(hex_color: str) -> tuple[int, int, int]:
    h = hex_color.strip().removeprefix("#")
    if len(h) == 3:
        h = "".join(ch * 2 for ch in h)
    if len(h) != 6:
        raise ValueError(f"expected #rgb or #rrggbb, got {hex_color!r}")
    return int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)


def _hex(rgb: tuple[int, int, int]) -> str:
    return "#{:02x}{:02x}{:02x}".format(*rgb)


def composite(fg_hex: str, bg_hex: str, alpha: float) -> str:
    """Blend fg over bg at alpha (0–1) and return #rrggbb."""
    fg, bg = _rgb(fg_hex), _rgb(bg_hex)
    blended = tuple(round(fg[i] * alpha + bg[i] * (1 - alpha)) for i in range(3))
    return _hex(blended)  # type: ignore[arg-type]


# e5d16b2 — dark / cyberpunk. :root in _layouts/default.html.
# Extra local-page tokens and composited rgba values are listed too.
E5_BG = "#1e2024"
E5_BG2 = "#262930"
E5_BG3 = "#2e3138"
E5_TEXT = "#e2e8f0"
E5_MUTED = "#94a3b8"
E5_CYAN = "#22d3ee"
E5_VIOLET = "#a78bfa"
E5_PANEL = "#26292e"       # local/index.html --panel (not the same as --bg2)
E5_LINE_LOCAL = "#353941"  # local/index.html --line
E5_MUTED2 = "#a3b0c2"      # local/index.html --muted2
E5_BTN_TEXT = "#10232a"    # local/index.html primary button text
E5_FOOTER_MUTED = composite(E5_MUTED, E5_BG, 0.5)  # footer color rgba(148,163,184,.5)
E5_LINE_06 = composite("#ffffff", E5_BG, 0.06)     # nav/card border rgba(255,255,255,.06)
E5_LINE_04 = composite("#ffffff", E5_BG, 0.04)     # footer border rgba(255,255,255,.04)
E5_LINE_15 = composite("#ffffff", E5_BG, 0.15)     # ghost button border
E5_CYAN_20 = composite(E5_CYAN, E5_BG2, 0.20)      # community box border
# Gradient midpoint of cyan→violet, used only to talk about hero/research titles.
E5_GRAD_MID = _hex(tuple((a + b) // 2 for a, b in zip(_rgb(E5_CYAN), _rgb(E5_VIOLET))))  # type: ignore[arg-type]

# live — approved charcoal / single cyan, applied on feat/cyberpunk-theme.
# :root in _layouts/default.html. --line is a derived neutral (muted at 64%
# over --bg) chosen to clear 3:1 against both backgrounds; --on-accent is --bg.
LIVE_BG = "#1e2024"
LIVE_BG2 = "#262930"
LIVE_TEXT = "#e2e8f0"
LIVE_MUTED = "#94a3b8"
LIVE_ACCENT = "#22d3ee"
LIVE_LINE = "#6a7483"
LIVE_ON_ACCENT = LIVE_BG
LIVE_TOKENS = {
    "bg": LIVE_BG,
    "bg2": LIVE_BG2,
    "text": LIVE_TEXT,
    "muted": LIVE_MUTED,
    "accent": LIVE_ACCENT,
    "line": LIVE_LINE,
    "on-accent": LIVE_ON_ACCENT,
}
# Not approved; documented only. Must not appear in the live CSS.
UNAPPROVED_VIOLET = "#a78bfa"

# paper — warm paper at develop ce5647d (historical). :root in _layouts/default.html; OG script; local panel.
DEV_PAPER = "#f7f4ee"
DEV_PAPER2 = "#eee8dc"
DEV_INK = "#1d1c1a"
DEV_MUTED = "#5c574f"
DEV_LINE = "#dcd3c3"
DEV_ACCENT = "#1f5c55"
DEV_ACCENT_DARK = "#163f3b"
DEV_PANEL = "#fffdf9"  # local --panel and research listing card background
DEV_WHITE = "#ffffff"  # button and step-number text

PALETTES: dict[str, dict] = {
    "live": {
        "label": "live (approved charcoal / single cyan, applied on feat/cyberpunk-theme)",
        "colors": [
            ("bg", LIVE_BG, "background", "Page, nav, footer, default bands. :root --bg. OG card background."),
            ("bg2", LIVE_BG2, "background", "Raised surfaces: How-I-work band, local note, /local/ cards, steps, FAQ, contact box, research cards, tags, code, blockquotes. :root --bg2."),
            ("text", LIVE_TEXT, "text", "Body and headings; button hover fill. :root --text. OG wordmark and headline."),
            ("muted", LIVE_MUTED, "text", "Ledes, supporting copy, nav links, footer (full opacity). :root --muted. OG place line."),
            ("accent", LIVE_ACCENT, "accent / link / button fill", "The single accent: links, section labels, numerals, buttons, focus ring, tags, rules. :root --accent. OG rule and domain."),
            ("on-accent", LIVE_ON_ACCENT, "text", "Label text on cyan and on the light hover fill; selection text. :root --on-accent (= --bg)."),
            ("line", LIVE_LINE, "border", "Hairlines: nav, section rules, lists, card and FAQ borders, menu button. :root --line. Derived neutral, muted at 64% over --bg. OG hairline."),
        ],
        "pairs": [
            ("text", "bg", "body and headings on the page"),
            ("text", "bg2", "body and headings on raised surfaces; table row hover"),
            ("muted", "bg", "ledes, nav links, footer links and legal line, meta"),
            ("muted", "bg2", "card body, step and FAQ copy, research card excerpts"),
            ("accent", "bg", "links, section labels, eyebrow, service numerals, repo names, h1 accent, table heads"),
            ("accent", "bg2", "links, card numerals, step numerals, tags on raised surfaces"),
            ("on-accent", "accent", "primary button label; text selection"),
            ("on-accent", "text", "primary button label on hover"),
        ],
        "ui_pairs": [
            ("line", "bg", "nav, section, and list hairlines on the page"),
            ("line", "bg2", "card, step, FAQ, and code borders on raised surfaces"),
            ("accent", "bg", "focus ring, ghost-button border, tag outline"),
            ("accent", "bg2", "local-note and blockquote bar, contact-box top rule, card hover border"),
            ("text", "bg", "ghost-button border on hover"),
        ],
    },
    "e5d16b2": {
        "label": "e5d16b2 (dark / cyberpunk, pre-refresh snapshot)",
        "colors": [
            ("bg", E5_BG, "background", "Page background, nav field, repo cards. :root --bg."),
            ("bg2", E5_BG2, "background", "Raised bands (open source, contact, cards). :root --bg2."),
            ("bg3", E5_BG3, "background", "Community band. :root --bg3."),
            ("panel", E5_PANEL, "background", "Local-page cards and steps. .lp --panel. Close to, but not, --bg2."),
            ("text", E5_TEXT, "text", "Body and heading text. :root --text."),
            ("muted", E5_MUTED, "text", "Subtitles, nav links, card body, footer links. :root --muted."),
            ("muted2", E5_MUTED2, "text", "Local-page lede and supporting copy. .lp --muted2. Not the same as --muted."),
            ("cyan", E5_CYAN, "accent / link / button fill", "Primary accent, links, section labels, primary buttons. :root --cyan."),
            ("violet", E5_VIOLET, "accent / hover / button hover", "Hover color, hero gradient end, step badges, some links. :root --violet."),
            ("btn-text", E5_BTN_TEXT, "text", "Local primary-button text on cyan. Hardcoded #10232a (homepage buttons use --bg instead)."),
            ("line-local", E5_LINE_LOCAL, "border", "Local-page hairlines. .lp --line."),
            ("footer-muted", E5_FOOTER_MUTED, "text", f"Footer legal and footer links: rgba(148,163,184,.5) composited on --bg → {E5_FOOTER_MUTED}."),
            ("line-06", E5_LINE_06, "border", f"Nav and card border rgba(255,255,255,.06) on --bg → {E5_LINE_06}."),
            ("line-04", E5_LINE_04, "border", f"Footer border rgba(255,255,255,.04) on --bg → {E5_LINE_04}."),
            ("line-15", E5_LINE_15, "border", f"Ghost-button border rgba(255,255,255,.15) on --bg → {E5_LINE_15}."),
            ("cyan-20", E5_CYAN_20, "border", f"Community CTA border rgba(34,211,238,.2) on --bg2 → {E5_CYAN_20}."),
            ("grad-mid", E5_GRAD_MID, "text", f"Midpoint of the cyan→violet heading gradient ({E5_CYAN} → {E5_VIOLET}) → {E5_GRAD_MID}. Not a token; diagnostic only."),
        ],
        "pairs": [
            # body / headings
            ("text", "bg", "body and headings on the page background"),
            ("text", "bg2", "body and headings on raised bands and cards"),
            ("text", "bg3", "body on the community band"),
            ("text", "panel", "local-page card headings"),
            # muted
            ("muted", "bg", "subtitles, nav links, about copy, footer (if full-opacity)"),
            ("muted", "bg2", "card body copy, contact links, repo descriptions"),
            ("muted", "bg3", "community supporting copy"),
            ("muted2", "bg", "local lede if it sat on the page background"),
            ("muted2", "panel", "local card body, step descriptions, FAQ"),
            # accent as text / links
            ("cyan", "bg", "links, section labels, repo names, logo 'AI' span"),
            ("cyan", "bg2", "cyan text on raised bands"),
            ("cyan", "bg3", "cyan text on the community band"),
            ("cyan", "panel", "local links and tags on cards"),
            ("violet", "bg", "hovered links, local eyebrow (uppercase, 15px)"),
            ("violet", "bg2", "violet text / hover on raised bands"),
            ("violet", "panel", "local ghost-button hover on cards"),
            ("grad-mid", "bg", "approximate midpoint of gradient heading text"),
            # buttons
            ("bg", "cyan", "homepage primary button text (--bg on --cyan)"),
            ("btn-text", "cyan", "local primary button text (#10232a on --cyan)"),
            ("btn-text", "violet", "local primary button hover (#10232a on --violet)"),
            ("bg", "violet", "homepage primary button hover (--bg on --violet)"),
            # footer / faded
            ("footer-muted", "bg", "footer legal line and footer links at 50% muted"),
        ],
        "ui_pairs": [
            ("line-06", "bg", "nav and card hairlines (rgba white 6%)"),
            ("line-04", "bg", "footer hairline (rgba white 4%)"),
            ("line-15", "bg", "ghost-button outline (rgba white 15%)"),
            ("line-local", "bg", "local --line on the page background"),
            ("line-local", "panel", "local --line on local cards"),
            ("cyan-20", "bg2", "community CTA box border"),
            ("cyan", "bg", "cyan used as a 1px focus/border against the page"),
        ],
    },
    "paper": {
        "label": "paper (develop f113051 = origin/main ac4d80f; same styles as ce5647d; superseded on this branch)",
        "colors": [
            ("paper", DEV_PAPER, "background", "Page, nav, and default bands. :root --paper / --bg. OG card background."),
            ("paper2", DEV_PAPER2, "background", "How-I-work band, local contact band, research tags. :root --paper2 / --bg2 / --bg3."),
            ("panel", DEV_PANEL, "background", "Local cards and research listing cards. .lp --panel; hardcoded #fffdf9 on /research/."),
            ("ink", DEV_INK, "text", "Body and headings. :root --ink / --text. OG wordmark and headline."),
            ("muted", DEV_MUTED, "text", "Kickers, ledes, nav links, footer, supporting copy. :root --muted. OG place line."),
            ("accent", DEV_ACCENT, "accent / link / button fill", "Links, buttons, rules, repo names, service numerals. :root --accent / --cyan. OG rule and domain."),
            ("accent-dark", DEV_ACCENT_DARK, "accent / hover / button hover", "Link and button hover. :root --accent-dark / --violet. Local step badges."),
            ("line", DEV_LINE, "border", "Section rules, lists, nav border, OG hairline. :root --line. Also hardcoded in the OG script."),
            ("white", DEV_WHITE, "text", "Primary button label; local step-number text. Hardcoded #fff."),
        ],
        "pairs": [
            ("ink", "paper", "body and headings on the page"),
            ("ink", "paper2", "headings on the How-I-work and local contact bands"),
            ("ink", "panel", "headings on local and research cards"),
            ("muted", "paper", "kickers, ledes, nav links, footer on the page"),
            ("muted", "paper2", "supporting copy on raised paper bands"),
            ("muted", "panel", "local card body and FAQ copy"),
            ("accent", "paper", "links, repo names, service numerals on the page"),
            ("accent", "paper2", "links on the How-I-work band"),
            ("accent", "panel", "links on local and research cards"),
            ("accent-dark", "paper", "hovered links on the page"),
            ("accent-dark", "paper2", "hovered links on raised bands"),
            ("accent-dark", "panel", "hovered links on cards"),
            ("white", "accent", "primary button label"),
            ("white", "accent-dark", "primary button hover, and local step numerals on --violet"),
        ],
        "ui_pairs": [
            ("line", "paper", "section, nav, and list hairlines on the page"),
            ("line", "paper2", "hairlines against raised paper bands"),
            ("line", "panel", "local and research card borders"),
            ("accent", "paper", "accent used as a 3px local-note rule or OG rule"),
        ],
    },
}


# ---------------------------------------------------------------------------
# WCAG math
# ---------------------------------------------------------------------------

def _linear(channel: int) -> float:
    c = channel / 255.0
    return c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4


def relative_luminance(hex_color: str) -> float:
    r, g, b = _rgb(hex_color)
    return 0.2126 * _linear(r) + 0.7152 * _linear(g) + 0.0722 * _linear(b)


def contrast_ratio(fg: str, bg: str) -> float:
    l1, l2 = relative_luminance(fg), relative_luminance(bg)
    lighter, darker = max(l1, l2), min(l1, l2)
    return (lighter + 0.05) / (darker + 0.05)


def _verdict(ratio: float, threshold: float) -> str:
    return "pass" if ratio >= threshold else "FAIL"


def evaluate(ratio: float) -> dict[str, str]:
    return {
        "normal_aa": _verdict(ratio, 4.5),
        "normal_aaa": _verdict(ratio, 7.0),
        "large_aa": _verdict(ratio, 3.0),
        "large_aaa": _verdict(ratio, 4.5),
        "ui_3": _verdict(ratio, 3.0),
    }


# ---------------------------------------------------------------------------
# Rendering
# ---------------------------------------------------------------------------

def _fmt(ratio: float) -> str:
    return f"{ratio:.2f}:1"


def iter_text_rows(palette: dict) -> Iterable[dict]:
    colors = {t: h for t, h, _r, _n in palette["colors"]}
    for fg_name, bg_name, use in palette["pairs"]:
        fg, bg = colors[fg_name], colors[bg_name]
        ratio = contrast_ratio(fg, bg)
        yield {
            "fg_name": fg_name,
            "fg": fg,
            "bg_name": bg_name,
            "bg": bg,
            "use": use,
            "ratio": ratio,
            **evaluate(ratio),
        }


def iter_ui_rows(palette: dict) -> Iterable[dict]:
    colors = {t: h for t, h, _r, _n in palette["colors"]}
    for fg_name, bg_name, use in palette["ui_pairs"]:
        fg, bg = colors[fg_name], colors[bg_name]
        ratio = contrast_ratio(fg, bg)
        yield {
            "fg_name": fg_name,
            "fg": fg,
            "bg_name": bg_name,
            "bg": bg,
            "use": use,
            "ratio": ratio,
            "ui_3": _verdict(ratio, 3.0),
        }


def render_text(palettes: dict[str, dict] | None = None) -> str:
    palettes = palettes or PALETTES
    lines: list[str] = []
    lines.append("West AI Labs — WCAG 2.x contrast report")
    lines.append("Generated by scripts/brand_contrast.py. Ratios use sRGB relative luminance.")
    lines.append("Text: normal AA 4.5 / AAA 7.0; large AA 3.0 / AAA 4.5. Non-text UI: 3.0 (SC 1.4.11).")
    lines.append("")
    for _key, pal in palettes.items():
        lines.append("=" * 78)
        lines.append(pal["label"])
        lines.append("=" * 78)
        lines.append("")
        lines.append("Tokens")
        lines.append(f"{'token':<14} {'hex':<10} {'role'}")
        for token, hex_color, role, note in pal["colors"]:
            lines.append(f"{token:<14} {hex_color:<10} {role}")
            lines.append(f"{'':<14} {note}")
        lines.append("")
        lines.append("Text pairings")
        for row in iter_text_rows(pal):
            flags = (
                f"normal AA {row['normal_aa']}, normal AAA {row['normal_aaa']}, "
                f"large AA {row['large_aa']}, large AAA {row['large_aaa']}"
            )
            lines.append(
                f"  {row['fg']} ({row['fg_name']}) on {row['bg']} ({row['bg_name']})  "
                f"{_fmt(row['ratio'])}  {flags}"
            )
            lines.append(f"      {row['use']}")
        lines.append("")
        lines.append("Non-text UI pairings (SC 1.4.11, 3:1)")
        for row in iter_ui_rows(pal):
            lines.append(
                f"  {row['fg']} ({row['fg_name']}) on {row['bg']} ({row['bg_name']})  "
                f"{_fmt(row['ratio'])}  {row['ui_3']}"
            )
            lines.append(f"      {row['use']}")
        lines.append("")
    return "\n".join(lines)


def render_markdown(palettes: dict[str, dict] | None = None) -> str:
    palettes = palettes or PALETTES
    out: list[str] = []
    for _key, pal in palettes.items():
        out.append(f"### {pal['label']}")
        out.append("")
        out.append("| Token | Hex | Role |")
        out.append("| --- | --- | --- |")
        for token, hex_color, role, note in pal["colors"]:
            out.append(f"| `{token}` | `{hex_color}` | {role}. {note} |")
        out.append("")
        out.append("| Foreground | Background | Ratio | Normal AA | Normal AAA | Large AA | Large AAA | Use |")
        out.append("| --- | --- | ---: | :---: | :---: | :---: | :---: | --- |")
        for row in iter_text_rows(pal):
            out.append(
                f"| `{row['fg']}` `{row['fg_name']}` | `{row['bg']}` `{row['bg_name']}` | "
                f"{row['ratio']:.2f}:1 | {row['normal_aa']} | {row['normal_aaa']} | "
                f"{row['large_aa']} | {row['large_aaa']} | {row['use']} |"
            )
        out.append("")
        out.append("| Foreground | Background | Ratio | UI 3:1 | Use |")
        out.append("| --- | --- | ---: | :---: | --- |")
        for row in iter_ui_rows(pal):
            out.append(
                f"| `{row['fg']}` `{row['fg_name']}` | `{row['bg']}` `{row['bg_name']}` | "
                f"{row['ratio']:.2f}:1 | {row['ui_3']} | {row['use']} |"
            )
        out.append("")
    return "\n".join(out)


def render_json(palettes: dict[str, dict] | None = None) -> str:
    palettes = palettes or PALETTES
    payload = {}
    for key, pal in palettes.items():
        payload[key] = {
            "label": pal["label"],
            "colors": [
                {"token": t, "hex": h, "role": r, "note": n}
                for t, h, r, n in pal["colors"]
            ],
            "text_pairs": list(iter_text_rows(pal)),
            "ui_pairs": list(iter_ui_rows(pal)),
        }
    return json.dumps(payload, indent=2)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("Usage", 1)[0].strip())
    group = parser.add_mutually_exclusive_group()
    group.add_argument("--markdown", action="store_true", help="print Markdown tables only")
    group.add_argument("--json", action="store_true", help="print JSON")
    args = parser.parse_args(argv)
    if args.markdown:
        sys.stdout.write(render_markdown())
    elif args.json:
        sys.stdout.write(render_json() + "\n")
    else:
        text = render_text()
        sys.stdout.write(text if text.endswith("\n") else text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
