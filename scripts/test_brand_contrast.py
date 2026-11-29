#!/usr/bin/env python3
"""Tests for scripts/brand_contrast.py.

Covers WCAG luminance and contrast math, alpha compositing, AA/AAA/UI
thresholds, #rgb shorthand, a drift check (the live tokens in the script
must still match :root in `_layouts/default.html` and the colors in
`scripts/make_og_image.py`), and the brand rules from docs/BRAND.md on the
live pages: no hardcoded or retired colors, no violet, no gradients, glow,
blur, or hover-lift, 4 px radii, no emoji icons, self-hosted fonts, and a
<main> landmark.

Run from the repo root:

    python3 scripts/test_brand_contrast.py
    python3 -m unittest discover -s scripts -p 'test_*.py'
"""
from __future__ import annotations

import re
import sys
import unittest
from pathlib import Path

SCRIPTS = Path(__file__).resolve().parent
REPO = SCRIPTS.parent
if str(SCRIPTS) not in sys.path:
    sys.path.insert(0, str(SCRIPTS))

import brand_contrast as bc  # noqa: E402


class LinearizationTests(unittest.TestCase):
    """Channel 10 is at or below the 0.04045 breakpoint; 11 is above."""

    def test_channel_10_uses_the_low_branch(self) -> None:
        self.assertLessEqual(10 / 255, 0.04045)
        self.assertAlmostEqual(bc._linear(10), (10 / 255) / 12.92, places=12)

    def test_channel_11_uses_the_high_branch(self) -> None:
        self.assertGreater(11 / 255, 0.04045)
        expected = ((11 / 255 + 0.055) / 1.055) ** 2.4
        self.assertAlmostEqual(bc._linear(11), expected, places=12)

    def test_breakpoint_channel_is_the_low_branch(self) -> None:
        # 10/255 is the last 8-bit channel at or below 0.04045.
        self.assertTrue(10 / 255 <= 0.04045 < 11 / 255)


class ContrastRatioTests(unittest.TestCase):
    def test_black_on_white_is_21(self) -> None:
        self.assertAlmostEqual(bc.contrast_ratio("#000000", "#ffffff"), 21.0, places=10)
        self.assertAlmostEqual(bc.contrast_ratio("#ffffff", "#000000"), 21.0, places=10)

    def test_ink_on_paper_rounds_to_15_51(self) -> None:
        ratio = bc.contrast_ratio(bc.DEV_INK, bc.DEV_PAPER)
        self.assertEqual(round(ratio, 2), 15.51)

    def test_same_color_is_1(self) -> None:
        self.assertAlmostEqual(bc.contrast_ratio("#1e2024", "#1e2024"), 1.0, places=10)


class CompositeTests(unittest.TestCase):
    def test_footer_muted_half_on_charcoal(self) -> None:
        self.assertEqual(bc.composite("#94a3b8", "#1e2024", 0.5), "#59626e")
        self.assertEqual(bc.E5_FOOTER_MUTED, "#59626e")

    def test_opaque_returns_foreground(self) -> None:
        self.assertEqual(bc.composite("#22d3ee", "#1e2024", 1.0), "#22d3ee")

    def test_transparent_returns_background(self) -> None:
        self.assertEqual(bc.composite("#22d3ee", "#1e2024", 0.0), "#1e2024")

    def test_shorthand_foreground(self) -> None:
        self.assertEqual(bc.composite("#fff", "#1e2024", 0.06), bc.E5_LINE_06)


class RgbTests(unittest.TestCase):
    def test_six_digit_with_or_without_hash(self) -> None:
        self.assertEqual(bc._rgb("#1f5c55"), (0x1F, 0x5C, 0x55))
        self.assertEqual(bc._rgb("1f5c55"), (0x1F, 0x5C, 0x55))
        self.assertEqual(bc._rgb("#F7F4EE"), (0xF7, 0xF4, 0xEE))

    def test_three_digit_shorthand(self) -> None:
        self.assertEqual(bc._rgb("#fff"), (255, 255, 255))
        self.assertEqual(bc._rgb("#FFF"), (255, 255, 255))
        self.assertEqual(bc._rgb("fff"), (255, 255, 255))
        self.assertEqual(bc._hex(bc._rgb("#fff")), "#ffffff")

    def test_error_cases(self) -> None:
        for bad in ("", "#", "#ff", "#ffff", "#fffffff", "red", "#gggggg"):
            with self.subTest(bad=bad):
                with self.assertRaises(ValueError):
                    bc._rgb(bad)


class EvaluateThresholdTests(unittest.TestCase):
    def test_normal_aa_at_4_5(self) -> None:
        self.assertEqual(bc.evaluate(4.5)["normal_aa"], "pass")
        self.assertEqual(bc.evaluate(4.49)["normal_aa"], "FAIL")

    def test_normal_aaa_at_7(self) -> None:
        self.assertEqual(bc.evaluate(7.0)["normal_aaa"], "pass")
        self.assertEqual(bc.evaluate(6.99)["normal_aaa"], "FAIL")

    def test_large_aa_and_ui_at_3(self) -> None:
        at = bc.evaluate(3.0)
        below = bc.evaluate(2.99)
        self.assertEqual(at["large_aa"], "pass")
        self.assertEqual(at["ui_3"], "pass")
        self.assertEqual(below["large_aa"], "FAIL")
        self.assertEqual(below["ui_3"], "FAIL")

    def test_large_aaa_at_4_5(self) -> None:
        self.assertEqual(bc.evaluate(4.5)["large_aaa"], "pass")
        self.assertEqual(bc.evaluate(4.49)["large_aaa"], "FAIL")


def _css_custom_props(text: str, block_pattern: str) -> dict[str, str]:
    match = re.search(block_pattern, text, flags=re.DOTALL)
    if not match:
        raise AssertionError(f"no CSS block matched {block_pattern!r}")
    props = {}
    for name, value in re.findall(r"--([a-z0-9-]+)\s*:\s*([^;]+)", match.group(1)):
        props[name] = value.strip()
    return props


def _resolve(props: dict[str, str], name: str, depth: int = 0) -> str:
    if name not in props:
        raise AssertionError(f"missing CSS variable --{name}")
    value = props[name]
    ref = re.fullmatch(r"var\(--([a-z0-9-]+)\)", value)
    if not ref:
        return value
    if depth > 8:
        raise AssertionError(f"variable cycle resolving --{name}")
    return _resolve(props, ref.group(1), depth + 1)


def _first_assignment(text: str, name: str) -> str:
    match = re.search(rf"^{name}\s*=\s*\"([^\"]+)\"", text, flags=re.MULTILINE)
    if not match:
        raise AssertionError(f"no assignment for {name}")
    return match.group(1)


LIVE_FILES = [
    REPO / "_layouts" / "default.html",
    REPO / "_layouts" / "research.html",
    REPO / "_layouts" / "page.html",
    REPO / "index.html",
    REPO / "local" / "index.html",
    REPO / "research" / "index.html",
]

# Hexes from the superseded paper look and the unapproved violet. None may
# appear in the live pages, layouts, or OG script.
RETIRED_HEXES = [
    bc.DEV_PAPER, bc.DEV_PAPER2, bc.DEV_INK, bc.DEV_MUTED, bc.DEV_LINE,
    bc.DEV_ACCENT, bc.DEV_ACCENT_DARK, bc.DEV_PANEL, bc.UNAPPROVED_VIOLET,
]


def _styles(text: str) -> str:
    """All CSS in a file: <style> blocks plus inline style="" attributes."""
    blocks = re.findall(r"<style[^>]*>(.*?)</style>", text, flags=re.DOTALL | re.IGNORECASE)
    inline = re.findall(r'style="([^"]*)"', text)
    return "\n".join(blocks + inline)


class LiveTokenDriftTests(unittest.TestCase):
    """Fail if the script's live table no longer matches :root and the OG script."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.default_html = (REPO / "_layouts" / "default.html").read_text()
        cls.og_script = (REPO / "scripts" / "make_og_image.py").read_text()
        cls.root = _css_custom_props(cls.default_html, r":root\s*\{([^}]+)\}")

    def test_root_hexes_match_script(self) -> None:
        for name, hex_color in bc.LIVE_TOKENS.items():
            with self.subTest(token=name):
                self.assertEqual(_resolve(self.root, name).lower(), hex_color.lower())

    def test_root_has_no_legacy_aliases(self) -> None:
        for alias in ("cyan", "violet", "paper", "paper2", "ink", "accent-dark", "bg3"):
            with self.subTest(alias=alias):
                self.assertNotIn(alias, self.root)

    def test_root_color_tokens_are_only_the_approved_set(self) -> None:
        colors = {k for k, v in self.root.items() if re.fullmatch(r"#[0-9a-fA-F]{3,6}|var\(--[a-z0-9-]+\)", v)}
        self.assertEqual(colors, set(bc.LIVE_TOKENS))

    def test_line_clears_non_text_contrast_on_both_backgrounds(self) -> None:
        self.assertGreaterEqual(bc.contrast_ratio(bc.LIVE_LINE, bc.LIVE_BG), 3.0)
        self.assertGreaterEqual(bc.contrast_ratio(bc.LIVE_LINE, bc.LIVE_BG2), 3.0)

    def test_every_live_text_pair_is_at_least_aa(self) -> None:
        for row in bc.iter_text_rows(bc.PALETTES["live"]):
            with self.subTest(pair=f"{row['fg_name']} on {row['bg_name']}"):
                self.assertEqual(row["normal_aa"], "pass")
        for row in bc.iter_ui_rows(bc.PALETTES["live"]):
            with self.subTest(ui=f"{row['fg_name']} on {row['bg_name']}"):
                self.assertEqual(row["ui_3"], "pass")

    def test_og_script_hexes_match_script(self) -> None:
        self.assertEqual(_first_assignment(self.og_script, "BG").lower(), bc.LIVE_BG.lower())
        self.assertEqual(_first_assignment(self.og_script, "TEXT").lower(), bc.LIVE_TEXT.lower())
        self.assertEqual(_first_assignment(self.og_script, "MUTED").lower(), bc.LIVE_MUTED.lower())
        self.assertEqual(_first_assignment(self.og_script, "ACCENT").lower(), bc.LIVE_ACCENT.lower())
        self.assertEqual(_first_assignment(self.og_script, "RULE").lower(), bc.LIVE_LINE.lower())


class BrandRuleTests(unittest.TestCase):
    """The look rules from docs/BRAND.md, enforced on the live CSS."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.sources = {f.relative_to(REPO).as_posix(): f.read_text() for f in LIVE_FILES}
        cls.css = {name: _styles(text) for name, text in cls.sources.items()}

    def test_no_hardcoded_colors_outside_root(self) -> None:
        for name, css in self.css.items():
            if name == "_layouts/default.html":
                css = re.sub(r":root\s*\{[^}]+\}", "", css)
            with self.subTest(file=name):
                self.assertEqual(re.findall(r"#[0-9a-fA-F]{3,8}\b|rgba?\(", css), [])

    def test_no_retired_or_unapproved_hexes(self) -> None:
        og = (REPO / "scripts" / "make_og_image.py").read_text().lower()
        for name, text in {**self.sources, "scripts/make_og_image.py": og}.items():
            for hex_color in RETIRED_HEXES:
                with self.subTest(file=name, hex=hex_color):
                    self.assertNotIn(hex_color.lower(), text.lower())

    def test_no_legacy_variable_names(self) -> None:
        for name, css in self.css.items():
            with self.subTest(file=name):
                self.assertIsNone(re.search(r"var\(--(cyan|violet|paper2?|ink|accent-dark|panel|muted2|bg3)\)", css))

    def test_no_gradients_glow_blur_or_hover_lift(self) -> None:
        banned = r"gradient\(|text-shadow|box-shadow|backdrop-filter|filter\s*:|background-clip\s*:\s*text|translateY|@keyframes"
        for name, css in self.css.items():
            with self.subTest(file=name):
                self.assertIsNone(re.search(banned, css, flags=re.IGNORECASE))

    def test_no_fade_in_or_hover_js(self) -> None:
        for name, text in self.sources.items():
            with self.subTest(file=name):
                self.assertNotIn("IntersectionObserver", text)
                self.assertNotIn("onmouseover", text)

    def test_radii_are_the_shared_token_or_a_circle(self) -> None:
        for name, css in self.css.items():
            for value in re.findall(r"border-radius\s*:\s*([^;}]+)", css):
                with self.subTest(file=name, value=value):
                    self.assertRegex(value.strip(), r"^(var\(--radius\)|0 var\(--radius\) var\(--radius\) 0|50%)$")

    def test_no_emoji_icons(self) -> None:
        emoji = re.compile("[\U0001F300-\U0001FAFF\u2600-\u26FF\u2B50]")
        for name, text in self.sources.items():
            with self.subTest(file=name):
                self.assertEqual(emoji.findall(text), [])

    def test_no_faux_italic(self) -> None:
        # Only the roman Source Serif 4 is loaded, so no live CSS may ask for italic.
        for name, css in self.css.items():
            with self.subTest(file=name):
                self.assertIsNone(re.search(r"font-style\s*:\s*(italic|oblique)", css, flags=re.IGNORECASE))

    def test_fonts_are_self_hosted(self) -> None:
        head = self.sources["_layouts/default.html"]
        self.assertNotIn("fonts.googleapis.com", head)
        self.assertNotIn("fonts.gstatic.com", head)
        self.assertIn("font-display:swap", head.replace(" ", ""))
        self.assertTrue((REPO / "assets" / "fonts" / "source-serif-4-latin-var.woff2").is_file())
        self.assertTrue((REPO / "assets" / "fonts" / "OFL.txt").is_file())

    def test_layout_has_a_main_landmark(self) -> None:
        self.assertRegex(self.sources["_layouts/default.html"], r"<main[^>]*>\s*\{\{ content \}\}\s*</main>")


if __name__ == "__main__":
    unittest.main()
