# West AI Labs brand guide

This file is repo documentation. It is excluded from the Jekyll build (`docs` and `scripts` are in the `_config.yml` `exclude` list) and is not a public site page. On the `feat/cyberpunk-theme` branch the approved palette is applied to the site CSS; see [Applied on this branch](#applied-on-this-branch).

## Status / decisions

| Date (America/Chicago) | Decision |
| --- | --- |
| 29 Nov 2026 | **Palette approved** for the restyle. Quoted approval: "Approve … charcoal and single-cyan palette for the restyle." Approved tokens: charcoal `#1e2024` / `#262930`, text `#e2e8f0`, muted `#94a3b8`, single cyan accent `#22d3ee`. Violet `#a78bfa` is **not** part of the approved palette (optional, unapproved). Approved by Jason West, 29 Nov 2026 (America/Chicago); relayed via the chief of staff and confirmed directly to the code reviewer. |
| 29 Nov 2026 | **Palette applied site-wide** on the local branch `feat/cyberpunk-theme`, cut from `develop` `f113051`, after Jason asked for the website theme to be put in place. Applied with Source Serif 4 headings (now self-hosted), cyan section labels, 4 px radii, one content width, and a derived hairline token `#6a7483`. Not pushed, merged, or deployed; pending Jason's review. Voice and the other recommendations below remain **not yet decided**; the logo was decided separately (next row). |
| 29 Nov 2026 | **Logo approved:** the stencil W_ lockup (Jason West: "Let's get that hero and logo in place on the website."). Applied on the local branch `feat/brand-logo`, cut from `develop` `88afbfd`: nav lockup, favicon and app-icon set, web manifest, and share card. Not pushed, merged, or deployed. See [Logo usage](#logo-usage). |

Where each look lives:

- **`e5d16b2`**: the pre-refresh dark / cyberpunk snapshot (charcoal, cyan, and violet, with gradient text and a glass nav). Historical reference only.
- **`develop` `ce5647d`**: the paper refresh. `main` first deployed it at `3c7fe6c` ("Merge develop into main: homepage refresh").
- **`develop` `f113051`**: the paper look plus the `/local/` "Who it's for" copy change.
- **`origin/main` `ac4d80f`**: same tree as `develop` `f113051`, the warm paper look. This is what the live site deploys until the theme branch is merged.
- **`feat/cyberpunk-theme`** (this branch, cut from `develop` `f113051`): the approved charcoal / single-cyan palette applied site-wide. Local only.

The intended look is restrained cyberpunk: dark charcoal fields, one neon cyan accent, and typographic craft that reads as something a person designed, not as a generic "AI startup" template.

Copy voice is owned by the writing lead. This guide covers visual identity and only short voice notes. Do not put a personal address, phone number, or family details in any public asset.

Re-run contrast numbers after any palette change:

```bash
python3 scripts/brand_contrast.py
python3 scripts/brand_contrast.py --markdown
python3 scripts/test_brand_contrast.py
```

Sources: `_layouts/default.html`, `index.html` (homepage CSS under `.home`), `local/index.html`, `_layouts/research.html`, `research/index.html`, `scripts/make_og_image.py`, and assets under `assets/`. The comparison is the pre-refresh dark snapshot at `e5d16b2` (the last `main` commit with the dark palette, immediately before the homepage-refresh merge) versus the paper look (live on `origin/main` `ac4d80f`, same tree as `develop` `f113051`), and the applied theme on `feat/cyberpunk-theme` (base: `develop` `f113051`). The paper look first shipped in `develop` `ce5647d` (deployed by `main` at `3c7fe6c`); `f113051` changed only `/local/` copy and the CHANGELOG, not styles, so the paper CSS is the same at both. Below, a bare `develop` means that paper look at the base `f113051`. There is no `assets/css` directory; all CSS is inline in those files.

---

## Applied on this branch

`feat/cyberpunk-theme`, cut from `develop` `f113051`. Local only; nothing pushed, merged, or deployed.

- **Tokens** (`:root` in `_layouts/default.html`, the only place colors are defined): `--bg` `#1e2024`, `--bg2` `#262930`, `--text` `#e2e8f0`, `--muted` `#94a3b8`, `--accent` `#22d3ee`, derived `--line` `#6a7483`, `--on-accent` (= `--bg`). Plus `--radius` 4 px and `--wrap` 1040 px. No aliases (`--cyan`, `--violet`, `--paper*`, `--ink` are gone). Violet is not used.
- **Pages:** homepage, `/local/`, research listing, and article layout all use the tokens. `/local/`'s page-level colors and `/research/`'s hardcoded `#fffdf9` are gone.
- **Section labels:** cyan, uppercase, tracked (`.kicker`), on the homepage, the `/local/` eyebrow, and research listing groups.
- **Left out:** gradient text, glass/blur nav, fade-in and hover-lift JS, emoji icons. `/local/` job cards are numbered 01–06; steps use serif numerals.
- **Buttons:** `#1e2024` on cyan (9.03:1); hover fills with `--text` (13.23:1). Ghost buttons are a cyan outline.
- **Accessibility:** every text pair is AA or better and every hairline is 3:1 or better (see [Contrast reports](#contrast-reports)). Footer is full-opacity muted. A visible cyan focus ring, a `<main>` landmark, and reduced-motion handling for smooth scroll.
- **Fonts:** Source Serif 4 self-hosted with its OFL license.
- **OG card:** regenerated in the palette.
- **Copy:** unchanged; only the six decorative emoji on `/local/` were removed.

`python3 scripts/test_brand_contrast.py` checks the contrast math, that `:root` and the OG script match the approved tokens, and the look rules above on the live pages.

---

## Risks / open questions

These are the problems and gaps that should be settled before any visual work is committed. Contrast figures come from `scripts/brand_contrast.py` (WCAG 2.x, sRGB relative luminance).

1. **The palette is applied on this branch, not live.** `origin/main` `ac4d80f` (same tree as `develop` `f113051`) still deploys the warm paper look (`#f7f4ee` / `#1d1c1a` / `#1f5c55`). `feat/cyberpunk-theme` applies the approved tokens site-wide and updates `AGENTS.md` to point here. Going live needs Jason's yes to push and merge.

2. **Footer text on the dark look fails contrast.** At `e5d16b2`, footer links and the legal line use `rgba(148,163,184,.5)`. Composited on `#1e2024` that is `#59626e`, **2.64:1**, which fails normal and large AA. When the approved palette is applied, footer text must be full-opacity muted (`#94a3b8`, 6.36:1, AA) or text (`#e2e8f0`, 13.23:1, AAA) — never 50% muted. **Resolved on this branch:** the footer is full-opacity `--muted`, 6.36:1.

3. **Every hairline in both looks fails non-text contrast (WCAG 2.1 SC 1.4.11, 3:1).** Dark look: `rgba(255,255,255,.06/.04/.15)` composite to 1.12–1.60:1; local `#353941` is 1.26–1.41:1. Paper look: `#dcd3c3` on `#f7f4ee` / `#eee8dc` / `#fffdf9` is 1.22–1.46:1. No existing line token passes. A passing rule would be a **new** token, not one already in the CSS. Do not invent a hex here and call it official. **Resolved on this branch:** `--line` `#6a7483` is a derived neutral (approved muted `#94a3b8` at 64% over `#1e2024`, so no new hue). It is 3.45:1 on `#1e2024` and 3.08:1 on `#262930`, so every hairline and card border clears 3:1. Cyan stays reserved for rules that carry meaning (focus ring, local-note bar).

4. **Muted body copy is AA, not AAA, in both looks.** Dark `#94a3b8` on `#1e2024` is 6.36:1 (5.08:1 on `#2e3138`). Paper `#5c574f` on `#f7f4ee` is 6.53:1 (5.87:1 on `#eee8dc`). Fine for AA body text; too low if the goal is AAA for supporting copy. Dark local `--muted2` `#a3b0c2` does reach AAA on the page background (7.42:1) but not on local cards (6.63:1). Open question: one muted token, and whether AAA for captions is a requirement.

5. **Violet `#a78bfa` is not part of the approved palette.** It is AA only (5.99:1 on `#1e2024`, 5.35:1 on `#262930`; fails AAA) and is the color most likely to read as generic "AI purple." The cyan→violet gradient on the old hero ("Ships") and the Research Library title is the most template-like device in the pre-refresh snapshot. Leave it in the historical record only. Do not use it in a restyle unless it is separately approved. If it ever appears, never in a gradient with cyan, never as a glow, never as small body text on the raised bands.

6. **There is no usable web logo file.** `assets/logo-dark.png` is a 1536×1024 lockup (W mark plus "WEST AI LABS") on a baked-in `#161b23` field, 321 KB. The lockup itself is only 564×338 px inside that canvas, with ~485 px of unused padding on each side. At `e5d16b2` the nav used it at `height:32px`, which scales the actual lockup to about 10.5 px tall — illegible — and then set "West AI Labs" as text next to it. `assets/logo-light.png` is a 2.0 MB brushed-metal render, never referenced in HTML on either revision. There is no SVG, no transparent PNG, no W-only mark for the nav, and no light-background version that is actually a logo (the "light" file is a product shot of steel). Favicons exist (`favicon-32.png`, `favicon-192.png`) but the W is not vertically centered (in the 192, the mark sits at y=101–169 of 192). `logo-dark.png` is also unreferenced on `develop` (text wordmark only). This is the largest asset gap. **Resolved on `feat/brand-logo`:** vector lockups, marks, transparent PNGs, and a centred favicon set in `assets/brand/` (see [Logo usage](#logo-usage)).

7. **Logo field vs. page background do not match.** The baked field in `logo-dark.png` and the favicons is about `#161b23` / `#151921`. The dark page token is `#1e2024`. Placing the padded PNG on the page shows a darker rectangle. **Resolved on `feat/brand-logo`:** the new logo files are transparent or use `#1e2024`.

8. **Google Fonts on the live paper site is a privacy and performance cost.** Every page preconnects to `fonts.googleapis.com` and `fonts.gstatic.com` and loads Source Serif 4 (opsz 8..60, weights 400 and 600, italic 400 only) from Google. Visitor IPs go to Google. The CSS is render-blocking (mitigated by `display=swap`, which can still flash unstyled type). `e5d16b2` used system UI fonts only — faster and private, but generic. **Resolved on this branch:** Source Serif 4 is self-hosted (see [How fonts are loaded](#how-fonts-are-loaded)); no requests go to Google Fonts.

9. **Loaded font weights do not match the CSS.** Source Serif 4 is requested at 400 and 600 only. `_layouts/research.html` sets `h1` at `font-weight:700`. `e5d16b2` used 700 and 800 on a system stack (those weights will invent themselves from Helvetica/Segoe/Roboto). Browsers will synthesize bold for the serif, which looks worse than a real 600. **Resolved on this branch:** the article title is 600.

10. **The site is visually inconsistent with itself today.** On `develop`, `:root` is paper/ink/teal, but `--cyan` and `--violet` are aliases for `--accent` and `--accent-dark`. `/local/` and the research layouts still speak those old names, so a future typo can silently restyle the wrong pages. `/local/` still uses emoji "icon" cards, 14–18 px radii, and 999 px pills, which the homepage refresh dropped. `/research/` hardcodes `#fffdf9` instead of `var(--paper2)` or `var(--panel)`. Homepage wrap is 1040 px; the shared `.container` and nav are 1100 px; `/local/` is 980 px. **Resolved on this branch:** one token set in `:root`, no aliases, no page-level colors, numbered cards instead of emoji, 4 px radii, and one `--wrap` of 1040 px.

11. **Several assets are unused or missing.** On `develop`, `logo-dark.png`, `logo-light.png`, `moto-avatar.png`, `cael-avatar.png`, and `nebulus-stack.png` (2.8 MB) are unreferenced. The `/local/` bio still waits on `assets/images/jason-local.jpg`, which is not in the repo; the page shows "JW" initials. No `apple-touch-icon`, no `favicon.ico`, no mask-icon. **Icons resolved on `feat/brand-logo`.**

12. **`_layouts/default.html` declares two Twitter card types** (`summary_large_image` and then `summary`). Not a visual-token issue, but it is an inconsistency in the same head as the OG image.

13. **`AGENTS.md` told agents to preserve the paper palette.** **Resolved on this branch:** the rule now points to this guide and the contrast checks.

---

## Identity

The approved palette is a dark field with one neon accent. How type, logo, and layout should use that palette is still a recommendation, not a decision.

The aim is a small engineering practice that works in the dark: charcoal surfaces, sharp type, and cyan used the way a machinist uses a scribe line — rarely, and on purpose. That is the useful part of the pre-refresh "Night Ride" / cyberpunk look. The parts that made it feel generated — cyan-to-violet gradient words, frosted-glass nav, emoji brains and robots, cards that lift on hover, scroll fade-ins — are what this guide recommends dropping.

The typographic discipline of the `develop` refresh is the recommended way to keep the dark look human: Source Serif 4 for headlines, a system sans for body, monospace for repo names, numbered lists instead of icon cards, and hairline structure instead of glow. That typography is not part of the 29 Nov 2026 approval.

---

## e5d16b2 vs the paper look (develop f113051)

`e5d16b2` is the pre-refresh dark snapshot: the last `main` commit that still had the charcoal / cyan / violet look, immediately before the homepage-refresh merge. It is not current `main`. The paper refresh landed in `develop` `ce5647d` (the refresh, the generated paper OG card, and the Discord/team removals); `main` first deployed it at `3c7fe6c`. The base for this branch is `develop` `f113051`, which has the same styles as `ce5647d` plus a `/local/` copy change; current `origin/main` `ac4d80f` has the same tree as `f113051` and deploys the paper palette. No CSS left the HTML files; there was never an `assets/css` sheet to diff. `scripts/make_og_image.py` exists on the current paper tree, not at `e5d16b2`.

### Palette, type, and effects

| | `e5d16b2` (pre-refresh dark snapshot) | `develop` `f113051` (warm paper; same styles as `ce5647d`; live on `origin/main` `ac4d80f`) |
| --- | --- | --- |
| Page background | `#1e2024` (`--bg`) | `#f7f4ee` (`--paper`, aliased as `--bg`) |
| Raised band | `#262930` (`--bg2`), `#2e3138` (`--bg3`) | `#eee8dc` (`--paper2`, aliased as `--bg2` / `--bg3`) |
| Local / card panel | `#26292e` (`.lp --panel`, not equal to `--bg2`) | `#fffdf9` (`.lp --panel`; also hardcoded on `/research/`) |
| Body text | `#e2e8f0` (`--text`) | `#1d1c1a` (`--ink` / `--text`) |
| Muted text | `#94a3b8` (`--muted`); local also `#a3b0c2` | `#5c574f` (`--muted`); local `--muted2` is the same hex |
| Primary accent | `#22d3ee` (`--cyan`) — links, labels, buttons | `#1f5c55` (`--accent`, aliased as `--cyan`) |
| Hover / secondary | `#a78bfa` (`--violet`) | `#163f3b` (`--accent-dark`, aliased as `--violet`) |
| Button label | Homepage: `--bg` on cyan. Local: `#10232a` on cyan | `#ffffff` on accent |
| Hairline | `rgba(255,255,255,.06/.04/.15)` globally; local `#353941` | `#dcd3c3` (`--line`) |
| Heading face | System sans, weights 700–800 | `'Source Serif 4', Charter, 'Iowan Old Style', Georgia, serif` at 600 |
| Body face | `-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif` | Same, plus `'Helvetica Neue', Arial` |
| Mono | None declared | `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace` (repo names) |
| Font loading | None (system only) | Google Fonts: Source Serif 4, 400 / italic 400 / 600, opsz 8..60, `display=swap` |
| Body size / leading | Unspecified (browser 16 px), line-height 1.6 | 17 px (16.5 px below 640 px), line-height 1.65 |
| Hero type | `clamp(2.5rem, 6vw, 4rem)`, weight 800, tracking `-0.03em`; the word "Ships" is a 135° cyan→violet gradient fill | `clamp(2.3rem, 5.4vw, 3.9rem)`, serif 600, tracking `-0.02em`; no gradient |
| Section labels | `.75rem`, weight 600, tracking `.12em`, uppercase, cyan | `.8rem`, tracking `.08em`, uppercase, muted |
| Logo in nav | `logo-dark.png` at 32 px plus the words "West AI Labs" ("AI" in cyan) | Text wordmark in Source Serif 4; logo files unused |
| Radii | Buttons 6 px; cards 10–12 px; local cards 14 px, contact 18 px, pills 999 px | Homepage buttons and menu 4 px; local still 12–18 px and 999 px pills |
| Max widths | Nav / `.container` 1100 px; hero copy 680 px | Nav / `.container` 1100 px; `.home .wrap` 1040 px; intros 640–700 px; local 980 px; research article 760 px |
| Motion / chrome | Frosted nav (`background: rgba(30,32,36,.85); backdrop-filter: blur(12px)`), card hover `translateY(-2px/-3px)`, `.fade-in` scroll observer, emoji icon tiles | No blur, no lift, no fade-in JS, no emoji on the homepage |
| OG / Twitter card | `assets/og-image.png` 1200×630, a screenshot of the dark homepage (stale nav includes "The Team") | Same slot and dimensions; generated paper card from `scripts/make_og_image.py` |

### Contrast, side by side (key pairings)

Full tables, including every realistic pairing the script knows about, are in [Contrast reports](#contrast-reports). Headline results:

| Pairing | `e5d16b2` (pre-refresh snapshot) | `develop` `f113051` (paper; live on `origin/main` `ac4d80f`) |
| --- | --- | --- |
| Body on page | `#e2e8f0` on `#1e2024` — **13.23:1 AAA** | `#1d1c1a` on `#f7f4ee` — **15.51:1 AAA** |
| Muted on page | `#94a3b8` on `#1e2024` — **6.36:1 AA**, not AAA | `#5c574f` on `#f7f4ee` — **6.53:1 AA**, not AAA |
| Accent as link on page | `#22d3ee` on `#1e2024` — **9.03:1 AAA** | `#1f5c55` on `#f7f4ee` — **7.03:1 AAA** (just) |
| Accent as link on raised band | cyan on `#262930` — **8.06:1 AAA** | teal on `#eee8dc` — **6.33:1 AA**, not AAA |
| Secondary / hover as text | `#a78bfa` on `#1e2024` — **5.99:1 AA**, not AAA | `#163f3b` on `#f7f4ee` — **10.58:1 AAA** |
| Primary button | `#1e2024` on `#22d3ee` — **9.03:1 AAA**; local `#10232a` on cyan — **8.97:1 AAA** | `#ffffff` on `#1f5c55` — **7.72:1 AAA** |
| Footer | 50% muted → **2.64:1 FAIL** (even large AA) | full-opacity muted — **6.53:1 AA** |
| Hairlines | 1.12–1.60:1 **FAIL** 3:1 | 1.22–1.46:1 **FAIL** 3:1 |

---

## Recommendations

Each item leads with the accessibility or performance risk, then the reason. Items marked applied are on `feat/cyberpunk-theme` (see [Applied on this branch](#applied-on-this-branch)); none of it is live until that branch is merged. The charcoal field and single cyan accent are already approved (see [Approved palette](#approved-palette-29-nov-2026)). Everything else in this section is a recommendation and is **not yet decided**.

### Bring back from `e5d16b2`

- **The charcoal field: `#1e2024` and `#262930`. Approved 29 Nov 2026.** Accessibility: body text on these is AAA (13.23 / 11.81). Performance: none. Prefer `#262930` over the historical local-only `#26292e` so there is one raised-band token, not two nearly identical grays. `#2e3138` was a third band in the pre-refresh snapshot; it is **not** in the approved palette. Use it only if a second raise is later approved.

- **Cyan `#22d3ee` as the single neon accent. Approved 29 Nov 2026.** Use it for links, and, if the still-undecided recommendations are adopted, for section labels, one primary button, an occasional 1 px or 3 px rule, and repo names. Accessibility: AAA as text on `#1e2024` / `#262930` (9.03 / 8.06) and AAA as a button fill with `#1e2024` on it (9.03). The pre-refresh local page used `#10232a` on cyan (8.97:1, also AAA); that hex is **not** an approved token. Prefer the approved `#1e2024` on cyan so button text is not a third dark. Performance: none. Risk is overuse: if cyan covers more than a small fraction of the page it becomes generic neon. Do not use cyan as a large fill behind light text; the working combination is dark text on cyan, or cyan text on charcoal.

- **The geometric W mark, in white, on a dark field.** Recommendation, not yet decided. Accessibility: the mark itself is near-white on `#161b23` and is fine; the *file* is not (see risks). Performance: the current PNGs are too heavy (321 KB and 2.0 MB) and the padded lockup is unusable at nav size. Bring the *mark* back only after a cropped, transparent SVG (or a tight PNG) exists. Until then, keep the text wordmark.

- **Cyan, uppercase section labels** (the old `.section-label`: small, tracked, cyan). Recommendation, not yet decided. Accessibility: 9.03:1 AAA on the page background, better than the live muted kickers at `0.8rem` (about 13.6 px at the 17 px body; 13.2 px at 16.5 px below 640 px). Those kickers are not large text. The local-page eyebrow is the 15 px style; do not confuse the two. Use cyan labels for section names, not as decoration under every heading. **Applied on this branch** (shared `.kicker`, 0.8 rem, weight 600, tracking 0.12em).

### Keep from `develop`

- **Source Serif 4 for headings, the wordmark, and a few typographic moments** (service numerals, research titles, the contact email). Accessibility: no issue at 600 on charcoal or on paper, provided the text color is `--text` / `#e2e8f0` (not cyan for long headlines). Performance / privacy: **do not keep the Google Fonts request.** Self-host roman 400–600 only (applied on this branch; serif italic is intentionally not loaded). This is the main craft difference from a generic dark-theme template, which almost always uses a system or Inter-like sans for everything.

- **The homepage structure: numbered list for services, two-column text list for repos, no icon cards, no hover-lift, no scroll fade-in.** Accessibility: opacity-0-until-JS fade-ins on `e5d16b2` are a real risk (content can stay invisible if JS fails; there is no `prefers-reduced-motion` guard). Performance: dropping `backdrop-filter` and hover transforms is cheaper on mobile. Visually, this is what stops the dark look from turning back into a card grid.

- **4 px radii and underlined links** on the shared chrome and the homepage. Accessibility: underlined links are clearer than the old color-only, no-underline links. The tight radius is more "tooled" than the 10–18 px app-card radii.

- **Body sizing: 17 px, line-height 1.65, the develop type scale** (`clamp` heroes and section titles, kickers at `.8rem`). Accessibility: slightly easier than the unspecified 16 / 1.6 of `e5d16b2`. Do not bring back weight 800 headlines.

- **The generated OG card pipeline** (`scripts/make_og_image.py`, 1200×630, copy and colors in one place). Recommendation, not yet decided. Performance: the current paper card is 40 KB; the old screenshot was 67 KB and went stale (it still showed "The Team"). Keep the pipeline. **Applied on this branch:** the card is regenerated in the approved palette. Do not go back to a screenshot.

- **Homepage CSS scoped under `.home`.** Prevents a restyle from leaking into `/local/` and research, which is how the two looks already drifted. If `/local/` and research are restyled to the approved palette, they should do it on purpose, with their own scoped selectors, not by changing `:root` and hoping.

- **The text "Menu" button, first-person page copy, and the decision to leave Discord and the team/bot cards off the marketing site.** Those were product decisions on `develop`, not style accidents. This guide does not recommend putting them back.

- **The develop sans and mono stacks** as fallbacks: `-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif` and `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`.

### Drop

- **Cyan→violet gradient text** (`.hero h1 .accent` and the Research Library `h1` at `e5d16b2`). Accessibility: the midpoint `#64aff4` is 6.98:1 on `#1e2024` — AA, a hair under AAA — but gradient fills are not a single ratio, and `-webkit-text-fill-color: transparent` can fail in forced-colors / some high-contrast modes. It is also the most generic "AI purple/blue gradient" device on the old site. Use a solid heading color (text or, for a single word if needed, solid cyan).

- **Glass nav** (`backdrop-filter: blur(12px)` and translucent charcoal). Performance: `backdrop-filter` is expensive on modest phones. It is also a stock "glassmorphism" cue. Use a solid `#1e2024` (or `#262930`) bar and a real 3:1 border once a line token exists.

- **Hover-lift cards and the `.fade-in` IntersectionObserver.** Accessibility: fade-in starts at `opacity: 0` with no reduced-motion path. Performance: extra paint and a script for little gain. The lift-and-glow card is template language.

- **Emoji as icons**, especially 🧠 and 🤖, and the local-page 📞💵📅⭐☀️📂 row. Accessibility: emoji render differently per platform and have no reliable alt in a `::before` or a bare character. They also slide into stock-AI imagery. If a section needs a marker, use a numeral (as the develop homepage already does) or a small, original SVG.

- **Footer at 50% muted, and any text that inherits `rgba(...,.5)`.** Accessibility: 2.64:1, hard fail. Use full-opacity muted or text.

- **The padded `logo-dark.png` at 32 px, and `logo-light.png` as a UI logo.** Accessibility / usability: the lockup is illegible at that size. Performance: two-megabyte metal render. The metal shot can live in a press or print kit later; it is not a website logo.

- **Cyan+violet gradient fills on the local avatar and contact band** (`linear-gradient(135deg, rgba(34,211,238,.22), rgba(167,139,250,.22))` and the 12% contact version). Same generic gradient, just quieter. Use a flat `#262930` panel.

- **font-weight 700 / 800 on faces that do not ship those weights.** Use 600 for Source Serif 4. If a heavier cut is wanted later, add the real file; do not fake it.

### Open, not recommended as tokens yet

- **A hairline color that meets 3:1.** Needed, not present. Full-opacity cyan passes (9.03:1) but is too loud for every section rule. Muted `#94a3b8` would also pass, but as a rule it may feel heavy. This wants a Jason decision, not a made-up hex in this guide.

- **Scanlines or a grid.** Neither revision has them in CSS. A very faint, decorative grid can support a cyberpunk reading if it stays ornamental (not the only way to find a section) and does not compete with type. Do not ship a full-screen scanline overlay or a glowing perspective grid.

- **Violet as a regular accent.** Not approved. Keep the hex in the historical record only. Do not build hover, badges, and headlines around it.

---

## Approved palette (29 Nov 2026)

These are the approved tokens. Every hex already existed in the `e5d16b2` snapshot. Nothing new is invented here. On `feat/cyberpunk-theme` these tokens are the site CSS; `main` still deploys the paper palette until that branch is merged.

| Token | Hex | Role |
| --- | --- | --- |
| `bg` | `#1e2024` | Page background, nav, default field |
| `bg2` | `#262930` | Raised bands, cards, footer well |
| `text` | `#e2e8f0` | Body and headings |
| `muted` | `#94a3b8` | Captions, nav links, supporting copy (AA, not AAA) |
| `cyan` | `#22d3ee` | Sole neon accent: links, and other uses only as later recommendations allow |

None of the historical hairlines pass 3:1 (the old `rgba(255,255,255,.06)` rules, local `#353941`, paper `#dcd3c3`). The theme branch adds one derived neutral, `--line` `#6a7483`: the approved muted at 64% over `#1e2024`, not a new hue, 3.45:1 on `bg` and 3.08:1 on `bg2`. It is listed as derived, not as part of the approved five. `--on-accent` is an alias of `bg` for text on cyan.

Not in the approved palette:

- **Violet `#a78bfa`** — optional, **unapproved**. Historical secondary from the pre-refresh snapshot. Do not treat it as a brand color.
- **`#2e3138`** — historical third band (`--bg3` at `e5d16b2`). Not approved.
- **`#10232a`** — historical local-page button text on cyan. Not approved. If a cyan button is used, put the approved `#1e2024` on it (9.03:1, AAA).
- **Paper tokens** (`#f7f4ee`, `#eee8dc`, `#1d1c1a`, `#1f5c55`, `#163f3b`, `#fffdf9`) — what `main` deploys today; removed from this branch. The tests fail if any reappears in the live pages.

Realistic text pairings for the approved colors (same numbers as the `e5d16b2` report in `scripts/brand_contrast.py`):

| Foreground | Background | Ratio | Normal AA | Normal AAA | Large AA | Large AAA | Use |
| --- | --- | ---: | :---: | :---: | :---: | :---: | --- |
| `#e2e8f0` on `#1e2024` | page body | 13.23:1 | pass | pass | pass | pass | body and headings on the page |
| `#e2e8f0` on `#262930` | body on a raised band | 11.81:1 | pass | pass | pass | pass | body and headings on raised bands |
| `#94a3b8` on `#1e2024` | muted on the page | 6.36:1 | pass | FAIL | pass | pass | captions, nav links, supporting copy |
| `#94a3b8` on `#262930` | muted on a raised band | 5.68:1 | pass | FAIL | pass | pass | supporting copy on raised bands |
| `#22d3ee` on `#1e2024` | links / labels | 9.03:1 | pass | pass | pass | pass | cyan text on the page |
| `#22d3ee` on `#262930` | links on a raised band | 8.06:1 | pass | pass | pass | pass | cyan text on raised bands |
| `#1e2024` on `#22d3ee` | button label | 9.03:1 | pass | pass | pass | pass | approved dark on cyan |
| `#59626e` on `#1e2024` | **do not use** (old 50% footer) | 2.64:1 | FAIL | FAIL | FAIL | FAIL | historical footer at 50% muted |

Unapproved historical pairings, recorded only so they are not mistaken for brand tokens:

| Foreground | Background | Ratio | Normal AA | Normal AAA | Large AA | Large AAA | Note |
| --- | --- | ---: | :---: | :---: | :---: | :---: | --- |
| `#a78bfa` on `#1e2024` | unapproved violet | 5.99:1 | pass | FAIL | pass | pass | not in the approved palette |
| `#a78bfa` on `#262930` | unapproved violet on a band | 5.35:1 | pass | FAIL | pass | pass | not in the approved palette |
| `#10232a` on `#22d3ee` | historical local button text | 8.97:1 | pass | pass | pass | pass | not an approved token; prefer `#1e2024` |

---

## Typography

*Partly applied on `feat/cyberpunk-theme` (see [Applied on this branch](#applied-on-this-branch)); the rest is a recommendation. The 29 Nov 2026 approval covers the palette; the branch is pending Jason's review.*

### Families, as actually used

**`develop` `f113051` (paper look):**

- Headings and selected moments: `'Source Serif 4', Charter, 'Iowan Old Style', Georgia, serif` (`--serif`). Weights in CSS: 600 on `h1,h2,h3` and the nav wordmark; research articles also ask for 700, which is **not** loaded. Italic is loaded only at 400; research excerpts use `font-style: italic`. On this branch serif italic is not loaded, and excerpts and blockquotes are set in roman.
- Body, nav links, footer, buttons: `-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, 'Helvetica Neue', Arial, sans-serif` (`--font`).
- Repo names: `ui-monospace, SFMono-Regular, Menlo, Consolas, monospace`.

**`e5d16b2`:**

- Everything: `-apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif`. No serif, no mono, no webfont. Weights used: 500 (nav links), 600 (labels, cards, buttons), 700 (logo, titles, some CTAs), 800 (hero, stat numbers, local step badges).

**Recommendation, not yet decided:** the `develop` stacks, on the approved dark field. Headlines and the wordmark in Source Serif 4 at 600. Body in the system sans. Repo names and inline code in the mono stack. Do not introduce another display face.

### How fonts are loaded

On `develop`, `_layouts/default.html` has:

```html
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Source+Serif+4:ital,opsz,wght@0,8..60,400;0,8..60,600;1,8..60,400&display=swap" rel="stylesheet">
```

That is a third-party request on every page: privacy (Google sees the visitor) and performance (two extra connections plus a render-blocking stylesheet). `display=swap` avoids invisible text but allows a flash of the fallback serif (Charter / Georgia). `e5d16b2` loaded no webfonts.

**Applied on this branch:** Source Serif 4 is self-hosted as `assets/fonts/source-serif-4-latin-var.woff2` (122 KB), the unmodified latin variable file (wght and opsz axes) as distributed under the SIL Open Font License; the license is `assets/fonts/OFL.txt`. One `@font-face` in `_layouts/default.html` declares `font-weight: 400 600`, `font-display: swap`, and the latin `unicode-range`, and the file is preloaded. The file is not subset or instanced, so the Reserved Font Name clause does not come into play. Serif italic is intentionally not loaded. Research excerpts and article blockquotes are set in roman (`font-style: normal`) and stay distinct through muted color, size, and, for blockquotes, the cyan bar on `--bg2`. No serif element is set in italic. The brand tests fail on any `font-style: italic` in the live CSS, so no faux italic can come back. Inline `<em>` in body copy is the system sans and uses its real italic. The Google Fonts links and preconnects are gone.

### Scale, as used on `develop` (keep)

| Role | Size | Line-height | Notes |
| --- | --- | --- | --- |
| Body | 17 px (16.5 px below 640 px) | 1.65 | Set on `body` |
| Nav wordmark | 1.2 rem, weight 600, tracking `-0.01em` | inherit | Serif |
| Nav links | 0.9 rem | inherit | Sans, muted, underline on hover |
| Kicker / section label | 0.8 rem (about 13.6 px at the 17 px body), tracking `0.08em`, uppercase | inherit | Cyan on this branch (weight 600, tracking 0.12em) |
| Hero `h1` | `clamp(2.3rem, 5.4vw, 3.9rem)` | 1.1, tracking `-0.02em` | Serif |
| Hero lede | `clamp(1.1rem, 1.8vw, 1.3rem)` | inherit | Muted, max-width 640 px |
| Section `h2` | `clamp(1.75rem, 3.2vw, 2.4rem)` | 1.2, tracking `-0.01em` | Serif |
| Intro | 1.1 rem | inherit | Muted, max-width 640 px |
| Service / principle `h3` | 1.3–1.35 rem | 1.3 | Serif |
| Service numeral | 1.1 rem | — | Serif, cyan |
| Repo name | 0.95 rem, weight 600 | inherit | Mono, cyan |
| Repo / card body | 0.95 rem | inherit | Muted |
| Research teaser link | 1.2 rem | inherit | Serif |
| Contact email | `clamp(1.4rem, 3vw, 2rem)` | inherit | Serif |
| Footer | 0.85 rem | inherit | Muted |
| Button | 0.95 rem, weight 600 | inherit | Sans |
| Local (`.lp`) body | 18 px (17 px below 720 px), line-height 1.6 | | Separate from the homepage scale |
| Local `h1` | `clamp(32px, 5.4vw, 52px)` | 1.12 | |
| Research article body | 1 rem, line-height 1.8 | | In `_layouts/research.html` |
| Research article `h1` | 2 rem, weight 700 (not loaded) | | Use 600 if the serif stays |

`e5d16b2` hero was slightly larger and heavier (`clamp(2.5rem, 6vw, 4rem)`, weight 800, tracking `-0.03em`, line-height 1.08). Do not bring the 800 / tight-tracking combination back; it is the "template landing page" headline.

---

## Logo usage

**Approved by Jason West, 29 Nov 2026 (America/Chicago):** the stencil W_ lockup. Applied to the site on the local branch `feat/brand-logo` (cut from `develop` `88afbfd`); not pushed, merged, or deployed. It replaces the earlier pointed-W files (`assets/logo-dark.png`, `assets/logo-light.png`, the off-centre favicons), which are now unreferenced.

### The mark

- A stencil-cut **W** with one vertical bridge at the apex, so it splits into two V's.
- Under it, a short grey hazard-stripe band.
- At the end of the band, a chamfered **cyan cursor block** (top-right and bottom-left corners cut at 45°).
- The name, **"West AI Labs"**, is set in IBM Plex Mono Medium (SIL OFL) and converted to outlines, so no font file ships with the logo and no webfont is loaded.

It draws on stencilled industrial marking and the terminal cursor: restrained, institutional cyberpunk rather than neon.

**No tagline.** No tagline appears on any lockup, favicon, card, or merch file (Jason West, 29 Nov 2026). Any future tagline is a copy decision and needs a new approval.

**Why the bridge sits at the apex.** Four placements were compared. Cuts at both bottom vertices read as "\N"; cuts across the shoulders turn the tips into dots ("iWi"); a low horizontal bar splits the letter in half. The apex split keeps the W's outline intact and puts the gap where a stencil cutter would. At 16 px the gap closes and the letter is simply a W.

### Colour

| Element | On dark | On light |
| --- | --- | --- |
| W and name | `#e2e8f0` (`--text`) | `#1e2024` (`--bg`) |
| Hazard stripes | `#94a3b8` (`--muted`) | `#6a7483` (`--line`) |
| Cursor | `#22d3ee` (`--accent`) | `#22d3ee` |

- **Cyan is the cursor only.** Never on the W, the stripes, or the name.
- **Mono versions:** everything in one colour, charcoal `#1e2024` or white.
- No gradients, glows, violet, italics, outlines, or effects.

| Pair | Ratio | Result |
| --- | ---: | --- |
| Cyan on `#1e2024` | 9.03:1 | pass |
| Cyan on `#262930` | 8.06:1 | pass |
| Text on `#1e2024` | 13.23:1 | pass |
| Stripes `#94a3b8` on `#1e2024` | 6.36:1 | pass |
| Charcoal on white | 16.31:1 | pass |
| Stripes `#6a7483` on white | 4.73:1 | pass |
| Cyan on white | 1.81:1 | fails |

Because cyan fails on white, on light backgrounds the cursor is decoration only; the W and name carry the logo.

### Clear space and minimum sizes

**Clear space:** at least the height of the hazard band (the cursor's height) on every side. No text or frame edges inside it.

| Item | Screen | Print |
| --- | --- | --- |
| Horizontal lockup | 160 px wide | 1.5 in (38 mm) wide |
| Stacked lockup | 96 px wide | 1.0 in wide |
| Mark | 24 px | 0.5 in (13 mm) |

- Below 24 px on screen, use the favicon cut. Below 0.5 in in print, or for small embroidery, use the "small cut": a solid W with no bridge and three heavier stripes.
- The apex bridge is about 4% of the mark's width and disappears in the horizontal lockup below about 110 px wide. That is acceptable; the W still reads.

### On the website

- **Nav:** the horizontal-dark lockup, inlined from `_includes/brand-logo.svg`, 30 px tall (about 170 px wide) at every width, including the mobile layout beside the Menu button. Its fills are classes (`.logo-ink`, `.logo-band`, `.logo-cursor`) mapped to `--text`, `--muted`, and `--accent` in `_layouts/default.html`, so the logo follows the tokens. The link's accessible name is "West AI Labs home"; the SVG itself is `aria-hidden`. No hover recolour.
- **Static in the nav.** The cursor does not blink in the nav: the homepage hero has its own blinking terminal cursor, and the rule is one blinking cursor per page. Any blinking use must stop or respect `prefers-reduced-motion: reduce`, and must not run longer than 5 seconds without a way to pause it (WCAG 2.2.2).
- **Footer:** text only (the legal line names West AI Labs LLC). No second logo.
- **Icons:** `favicon.ico` (16/32/48) and `favicon.svg` at the root, `assets/favicon-16.png` (hand-drawn on the 16 px grid), `assets/favicon-32.png` (pixel-snapped), `apple-touch-icon.png` (180 px, full-bleed charcoal) at the root, `assets/icon-192.png` and `assets/icon-512.png` (mark inside the central 62%, safe as maskable), `assets/mask-icon.svg` (one colour, small cut), and `site.webmanifest`. Favicons stay static.
- **Structured data:** `_config.yml` `logo:` points at `assets/icon-512.png` (square, for jekyll-seo-tag's Organization logo).
- **Share card:** `scripts/make_og_image.py` places `assets/brand/logo-horizontal-dark.png` at 64 px tall in place of the old serif wordmark; the cursor replaces the old cyan rule.

### Files in `assets/brand/`

- Horizontal: `logo-horizontal-dark.svg`, `logo-horizontal-light.svg`, `logo-horizontal-mono-charcoal.svg`, `logo-horizontal-mono-white.svg`, plus `logo-horizontal-dark.png` and `logo-horizontal-light.png` (1024 px wide, transparent).
- Stacked: `logo-stacked-dark.svg`, `logo-stacked-light.svg`, `logo-stacked-mono-charcoal.svg`, `logo-stacked-mono-white.svg`.
- Mark: `mark-dark.svg`, `mark-light.svg`, `mark-mono-charcoal.svg`, `mark-mono-white.svg`. The stencil gap is a real transparent hole, not painted background.
- `icon-tile.svg`: the mark on a charcoal rounded square for avatars.

Logos and the West AI Labs name are trademarks (see `LICENSE-CONTENT`); they are not covered by the CC BY 4.0 content license.

### Print and merch (approximate colour)

| Screen colour | Print approximation |
| --- | --- |
| Cyan `#22d3ee` | approx. Pantone 311 C (CMYK about C86 M11 Y0 K7). Screen cyan prints duller; ask for a proof. |
| Charcoal `#1e2024` | approx. Pantone 433 C. On garments, use the garment colour. |
| Light `#e2e8f0` | White ink, or approx. Pantone Cool Gray 1 C |
| Stripes `#94a3b8` | approx. Pantone 536 C, or the main ink for a two-colour job |

None of these were checked against a swatch book. Print minimums: mark 0.5 in with the bridge (0.375 in with the small cut); horizontal lockup 1.5 in wide. On hats, mark only; below 1.75 in of ink, embroider the small cut.

### Don'ts

- Don't make anything other than the cursor cyan, and don't recolour the cursor.
- Don't move the bridge, add bridges, or reverse or rotate the stripes.
- Don't use yellow-and-black hazard stripes.
- Don't add a tagline, a second cursor, glows, gradients, outlines, drop shadows, or italics.
- Don't stretch or condense the mark, or re-set the name in another font.
- Don't animate anything except the cursor, and never in print, email, or favicons.
- Don't use the retired `assets/logo-dark.png` or the metal render `assets/logo-light.png` anywhere.
- Don't put other marks (bot avatars, the Nebulus stack render) in the position of the company logo.

---

## Spacing and layout

*Partly applied on `feat/cyberpunk-theme` (see [Applied on this branch](#applied-on-this-branch)); the rest is a recommendation. The 29 Nov 2026 approval covers the palette; the branch is pending Jason's review.*

There is no named spacing scale in the CSS. Values are rem- and px-based and close to an 8 px rhythm, with exceptions. These are the ones actually used.

**`develop` (keep the homepage numbers):**

- Section padding: `5.5rem 1.5rem` (below 640 px: `3.75rem 1.25rem`). Hero: `6.5rem 1.5rem 5rem` (below 640 px: `3.5rem 1.25rem`).
- Nav: fixed, `scroll-padding-top: 80px`; inner `1rem 1.5rem`; homepage content starts after `64px`.
- Gaps: `0.75rem` / `1rem` / `1.5rem` / `1.75rem` / `2rem` / `2.5rem` / `3rem` are the common steps. Footer padding `2.5rem 1.5rem 3rem`.
- Max widths: nav and `.container` 1100 px; `.home .wrap` 1040 px; `.home .narrow` and intros 640–700 px; hero `h1` 820 px; `/local/` 980 px; research article 760 px. Recommendation, not yet decided: pick one content width for the marketing pages (1040 or 1100) and stop shipping three.
- Radii: 4 px on homepage buttons and the menu control; research tags and code 4 px; research blockquote `0 6px 6px 0`. Local still uses 12 / 14 / 18 px and `999px` pills — bring those down to 4 px if `/local/` is restyled to match.
- Borders: `1px solid var(--line)` almost everywhere; local-note bar is `3px solid var(--accent)`.
- Breakpoints: 860 px (nav collapse, homepage grids), 640 px (section padding, post list), 720 px (local only).

**`e5d16b2` differences:** section padding `6rem` (4 rem on small screens); full-viewport hero (`min-height: 100vh`); nav inner `.9rem 1.5rem`; radii 6 / 10 / 12 / 14 / 18 px; hamburger had no border (icon only); mobile breakpoint 640 px only (860 px was added on `develop`).

Recommendation, not yet decided: develop spacing and 4 px radii, on the approved dark field, with a solid nav instead of a full-viewport hero. The full-screen hero wastes the first screen on a short headline; the develop hero sits closer to the work.

---

## Image and icon style

*Partly applied on `feat/cyberpunk-theme` (see [Applied on this branch](#applied-on-this-branch)); the rest is a recommendation. The 29 Nov 2026 approval covers the palette; the branch is pending Jason's review.*

### Principles

- Prefer type, numerals, and a few original marks over illustration.
- If a photograph is used (for example the planned `/local/` portrait once `assets/images/jason-local.jpg` exists), use a real photo, cropped simply, no overlay gradient. The initials "JW" in a plain circle are the current, acceptable interim.
- Bot avatars (`moto-avatar.png`, `cael-avatar.png`, both 128×128) and `nebulus-stack.png` (1024×1536, 2.8 MB) are in the repo and unused on `develop`. They are not the company logo. Do not put them in the nav or on the OG card. If they return, it should be a product decision, not a decoration decision.
- Icons, if any, are small monochrome SVGs in cyan or text color, not emoji, not rounded-square "app" tiles, and not stock drawings of brains, robots, or circuit faces.

### Social / OG card

- Slot: `assets/og-image.png`. Referenced from `_layouts/default.html` as `og:image` and `twitter:image`.
- Dimensions: **1200×630** (`og:image:width` / `og:image:height` are already set).
- On `develop` before the palette: a generated paper card — serif wordmark "West AI Labs", a 120×3 px teal rule, the hero line "Bringing AI to Ozarks businesses, on your terms.", "Springfield, Missouri" on the left, `westailabs.com` on the right, a `#dcd3c3` hairline above the footer row. Colors are hardcoded at the top of `scripts/make_og_image.py` and must stay in sync with `:root`. Margin 90 px. Type is Source Serif (semibold 44 / 66, regular 28) via `fc-match`, falling back to other serifs, then DejaVu Serif, then Pillow's default.
- On `e5d16b2`: a screenshot of the dark homepage, including a stale "The Team" nav item. Do not go back to screenshots.

Regenerate the current (paper) card:

```bash
python3 scripts/make_og_image.py            # writes assets/og-image.png
python3 scripts/make_og_image.py out.png    # writes somewhere else
```

Needs Pillow, and fontconfig (`fc-match`) plus a Source Serif 4 install for the card to match the site. `scripts/` is excluded from the Jekyll build in `_config.yml`.

**Applied on this branch:** `make_og_image.py` uses `BG` `#1e2024`, `TEXT` `#e2e8f0`, `MUTED` `#94a3b8`, `ACCENT` `#22d3ee`, and `RULE` `#6a7483`, renders with the self-hosted Source Serif 4, and writes a flat 1200×630 card (no gradients, no imagery). The tests fail if those drift from `:root`.

**On `feat/brand-logo`:** the serif wordmark and cyan rule are replaced by the horizontal logo PNG (`assets/brand/logo-horizontal-dark.png`, 64 px tall); the logo's cursor is the cyan accent.

---

## Voice notes

*Partly applied on `feat/cyberpunk-theme` (see [Applied on this branch](#applied-on-this-branch)); the rest is a recommendation. The 29 Nov 2026 approval covers the palette; the branch is pending Jason's review.*

Copy voice is owned by the writing lead. Visual work should not freelance a new tone.

What the current homepage already does, and should keep: company voice ("we" / "West AI Labs" when speaking for the company), short sentences, concrete claims, no slogan stacking. "I" stays on Jason's LinkedIn and X. "Bringing AI to Ozarks businesses, on your terms." is the line to hold, not "AI Infrastructure That Ships" as a gradient punchline.

A few voice don'ts that also show up as visual don'ts: no "mission-critical," "next-gen," "powered by AI," "revolutionize," "cutting-edge," "leverage," "seamless," or "disrupt." No exclamation-heavy CTAs. No filler that could be anyone's AI consultancy.

Public contact on the site is the business email already printed there. Do not add a personal address, a phone number, or family details to the brand system, the OG card, or any asset.

---

## Do / don't (avoiding an AI-generated look)

*Partly applied on `feat/cyberpunk-theme` (see [Applied on this branch](#applied-on-this-branch)); the rest is a recommendation. The 29 Nov 2026 approval covers the palette; the branch is pending Jason's review.*

The goal is human and specific. A dark page with cyan is not automatically generic; a dark page with a purple-blue gradient, frosted glass, and a glowing brain is.

### Do

- Use charcoal `#1e2024`, not pure black and not a stock Tailwind slate screenshot.
- Use **one** neon: cyan `#22d3ee`, in small doses — labels, links, one button, a thin rule.
- Set headlines in Source Serif 4 at 600, body in the system sans, repo names in mono. Let the serif do the work a glow would have done.
- Use the pointed W mark (once it is a real, cropped vector) with a typeset wordmark and real clear space.
- Structure pages typographically: numbered lists, hairlines, grids that come from type, not from cards that float.
- Write in company voice ("we" for West AI Labs), plainly, with the writing lead. First person stays on Jason's LinkedIn and X.
- Generate social cards from the live palette and a few lines of type.
- If a texture is ever added, keep it barely there and decorative.

### Don't

- Don't use a cyan-to-violet, purple-to-blue, or any other gradient on text or as a page wash. That includes the old `linear-gradient(135deg, var(--cyan), var(--violet))` headline and the local-page avatar / contact washes.
- Don't use glassmorphism: no `backdrop-filter` frosted nav, no translucent panels over a blur, no specular "glass" cards.
- Don't use stock-AI imagery: glowing brains, robots, circuit faces, neon skulls, nebula backgrounds, hovering 3D tokens, infinite-grid floors.
- Don't use emoji icon grids, hover-lift card yards, or scroll fade-ins.
- Don't set long headlines in weight 800 with tight negative tracking and a gradient word.
- Don't decorate the logo with glow, chrome, or a fake steel texture on the web.
- Don't sprinkle cyan and violet everywhere "for energy." If the accent is loud, use less of it.
- Don't write buzzword copy to match a neon look. The look has to survive plain sentences.
- Don't ship a screenshot as the OG image.
- Don't invent additional brand colors or display fonts to "cyberpunk it up." If a needed token is missing (a 3:1 hairline, a vector logo), call it a gap and wait for a decision.

---

## Contrast reports

Generated by `python3 scripts/brand_contrast.py --markdown`. The `live` tables are what this branch ships; `e5d16b2` and `paper` are historical.

### live (approved charcoal / single cyan, applied on feat/cyberpunk-theme)

| Token | Hex | Role |
| --- | --- | --- |
| `bg` | `#1e2024` | background. Page, nav, footer, default bands. :root --bg. OG card background. |
| `bg2` | `#262930` | background. Raised surfaces: How-I-work band, local note, /local/ cards, steps, FAQ, contact box, research cards, tags, code, blockquotes. :root --bg2. |
| `text` | `#e2e8f0` | text. Body and headings; button hover fill. :root --text. OG wordmark and headline. |
| `muted` | `#94a3b8` | text. Ledes, supporting copy, nav links, footer (full opacity). :root --muted. OG place line. |
| `accent` | `#22d3ee` | accent / link / button fill. The single accent: links, section labels, numerals, buttons, focus ring, tags, rules. :root --accent. OG rule and domain. |
| `on-accent` | `#1e2024` | text. Label text on cyan and on the light hover fill; selection text. :root --on-accent (= --bg). |
| `line` | `#6a7483` | border. Hairlines: nav, section rules, lists, card and FAQ borders, menu button. :root --line. Derived neutral, muted at 64% over --bg. OG hairline. |

| Foreground | Background | Ratio | Normal AA | Normal AAA | Large AA | Large AAA | Use |
| --- | --- | ---: | :---: | :---: | :---: | :---: | --- |
| `#e2e8f0` `text` | `#1e2024` `bg` | 13.23:1 | pass | pass | pass | pass | body and headings on the page |
| `#e2e8f0` `text` | `#262930` `bg2` | 11.81:1 | pass | pass | pass | pass | body and headings on raised surfaces; table row hover |
| `#94a3b8` `muted` | `#1e2024` `bg` | 6.36:1 | pass | FAIL | pass | pass | ledes, nav links, footer links and legal line, meta |
| `#94a3b8` `muted` | `#262930` `bg2` | 5.68:1 | pass | FAIL | pass | pass | card body, step and FAQ copy, research card excerpts |
| `#22d3ee` `accent` | `#1e2024` `bg` | 9.03:1 | pass | pass | pass | pass | links, section labels, eyebrow, service numerals, repo names, h1 accent, table heads |
| `#22d3ee` `accent` | `#262930` `bg2` | 8.06:1 | pass | pass | pass | pass | links, card numerals, step numerals, tags on raised surfaces |
| `#1e2024` `on-accent` | `#22d3ee` `accent` | 9.03:1 | pass | pass | pass | pass | primary button label; text selection |
| `#1e2024` `on-accent` | `#e2e8f0` `text` | 13.23:1 | pass | pass | pass | pass | primary button label on hover |

| Foreground | Background | Ratio | UI 3:1 | Use |
| --- | --- | ---: | :---: | --- |
| `#6a7483` `line` | `#1e2024` `bg` | 3.45:1 | pass | nav, section, and list hairlines on the page |
| `#6a7483` `line` | `#262930` `bg2` | 3.08:1 | pass | card, step, FAQ, and code borders on raised surfaces |
| `#22d3ee` `accent` | `#1e2024` `bg` | 9.03:1 | pass | focus ring, ghost-button border, tag outline |
| `#22d3ee` `accent` | `#262930` `bg2` | 8.06:1 | pass | local-note and blockquote bar, contact-box top rule, card hover border |
| `#e2e8f0` `text` | `#1e2024` `bg` | 13.23:1 | pass | ghost-button border on hover |

### e5d16b2 (dark / cyberpunk, pre-refresh snapshot)

| Token | Hex | Role |
| --- | --- | --- |
| `bg` | `#1e2024` | background. Page background, nav field, repo cards. :root --bg. |
| `bg2` | `#262930` | background. Raised bands (open source, contact, cards). :root --bg2. |
| `bg3` | `#2e3138` | background. Community band. :root --bg3. |
| `panel` | `#26292e` | background. Local-page cards and steps. .lp --panel. Close to, but not, --bg2. |
| `text` | `#e2e8f0` | text. Body and heading text. :root --text. |
| `muted` | `#94a3b8` | text. Subtitles, nav links, card body, footer links. :root --muted. |
| `muted2` | `#a3b0c2` | text. Local-page lede and supporting copy. .lp --muted2. Not the same as --muted. |
| `cyan` | `#22d3ee` | accent / link / button fill. Primary accent, links, section labels, primary buttons. :root --cyan. |
| `violet` | `#a78bfa` | accent / hover / button hover. Hover color, hero gradient end, step badges, some links. :root --violet. |
| `btn-text` | `#10232a` | text. Local primary-button text on cyan. Hardcoded #10232a (homepage buttons use --bg instead). |
| `line-local` | `#353941` | border. Local-page hairlines. .lp --line. |
| `footer-muted` | `#59626e` | text. Footer legal and footer links: rgba(148,163,184,.5) composited on --bg → #59626e. |
| `line-06` | `#2c2d31` | border. Nav and card border rgba(255,255,255,.06) on --bg → #2c2d31. |
| `line-04` | `#27292d` | border. Footer border rgba(255,255,255,.04) on --bg → #27292d. |
| `line-15` | `#404145` | border. Ghost-button border rgba(255,255,255,.15) on --bg → #404145. |
| `cyan-20` | `#254b56` | border. Community CTA border rgba(34,211,238,.2) on --bg2 → #254b56. |
| `grad-mid` | `#64aff4` | text. Midpoint of the cyan→violet heading gradient (#22d3ee → #a78bfa) → #64aff4. Not a token; diagnostic only. |

| Foreground | Background | Ratio | Normal AA | Normal AAA | Large AA | Large AAA | Use |
| --- | --- | ---: | :---: | :---: | :---: | :---: | --- |
| `#e2e8f0` `text` | `#1e2024` `bg` | 13.23:1 | pass | pass | pass | pass | body and headings on the page background |
| `#e2e8f0` `text` | `#262930` `bg2` | 11.81:1 | pass | pass | pass | pass | body and headings on raised bands and cards |
| `#e2e8f0` `text` | `#2e3138` `bg3` | 10.56:1 | pass | pass | pass | pass | body on the community band |
| `#e2e8f0` `text` | `#26292e` `panel` | 11.84:1 | pass | pass | pass | pass | local-page card headings |
| `#94a3b8` `muted` | `#1e2024` `bg` | 6.36:1 | pass | FAIL | pass | pass | subtitles, nav links, about copy, footer (if full-opacity) |
| `#94a3b8` `muted` | `#262930` `bg2` | 5.68:1 | pass | FAIL | pass | pass | card body copy, contact links, repo descriptions |
| `#94a3b8` `muted` | `#2e3138` `bg3` | 5.08:1 | pass | FAIL | pass | pass | community supporting copy |
| `#a3b0c2` `muted2` | `#1e2024` `bg` | 7.42:1 | pass | pass | pass | pass | local lede if it sat on the page background |
| `#a3b0c2` `muted2` | `#26292e` `panel` | 6.63:1 | pass | FAIL | pass | pass | local card body, step descriptions, FAQ |
| `#22d3ee` `cyan` | `#1e2024` `bg` | 9.03:1 | pass | pass | pass | pass | links, section labels, repo names, logo 'AI' span |
| `#22d3ee` `cyan` | `#262930` `bg2` | 8.06:1 | pass | pass | pass | pass | cyan text on raised bands |
| `#22d3ee` `cyan` | `#2e3138` `bg3` | 7.21:1 | pass | pass | pass | pass | cyan text on the community band |
| `#22d3ee` `cyan` | `#26292e` `panel` | 8.08:1 | pass | pass | pass | pass | local links and tags on cards |
| `#a78bfa` `violet` | `#1e2024` `bg` | 5.99:1 | pass | FAIL | pass | pass | hovered links, local eyebrow (uppercase, 15px) |
| `#a78bfa` `violet` | `#262930` `bg2` | 5.35:1 | pass | FAIL | pass | pass | violet text / hover on raised bands |
| `#a78bfa` `violet` | `#26292e` `panel` | 5.36:1 | pass | FAIL | pass | pass | local ghost-button hover on cards |
| `#64aff4` `grad-mid` | `#1e2024` `bg` | 6.98:1 | pass | FAIL | pass | pass | approximate midpoint of gradient heading text |
| `#1e2024` `bg` | `#22d3ee` `cyan` | 9.03:1 | pass | pass | pass | pass | homepage primary button text (--bg on --cyan) |
| `#10232a` `btn-text` | `#22d3ee` `cyan` | 8.97:1 | pass | pass | pass | pass | local primary button text (#10232a on --cyan) |
| `#10232a` `btn-text` | `#a78bfa` `violet` | 5.95:1 | pass | FAIL | pass | pass | local primary button hover (#10232a on --violet) |
| `#1e2024` `bg` | `#a78bfa` `violet` | 5.99:1 | pass | FAIL | pass | pass | homepage primary button hover (--bg on --violet) |
| `#59626e` `footer-muted` | `#1e2024` `bg` | 2.64:1 | FAIL | FAIL | FAIL | FAIL | footer legal line and footer links at 50% muted |

| Foreground | Background | Ratio | UI 3:1 | Use |
| --- | --- | ---: | :---: | --- |
| `#2c2d31` `line-06` | `#1e2024` `bg` | 1.19:1 | FAIL | nav and card hairlines (rgba white 6%) |
| `#27292d` `line-04` | `#1e2024` `bg` | 1.12:1 | FAIL | footer hairline (rgba white 4%) |
| `#404145` `line-15` | `#1e2024` `bg` | 1.60:1 | FAIL | ghost-button outline (rgba white 15%) |
| `#353941` `line-local` | `#1e2024` `bg` | 1.41:1 | FAIL | local --line on the page background |
| `#353941` `line-local` | `#26292e` `panel` | 1.26:1 | FAIL | local --line on local cards |
| `#254b56` `cyan-20` | `#262930` `bg2` | 1.54:1 | FAIL | community CTA box border |
| `#22d3ee` `cyan` | `#1e2024` `bg` | 9.03:1 | pass | cyan used as a 1px focus/border against the page |

### paper (develop f113051 = origin/main ac4d80f; same styles as ce5647d; superseded on this branch)

| Token | Hex | Role |
| --- | --- | --- |
| `paper` | `#f7f4ee` | background. Page, nav, and default bands. :root --paper / --bg. OG card background. |
| `paper2` | `#eee8dc` | background. How-I-work band, local contact band, research tags. :root --paper2 / --bg2 / --bg3. |
| `panel` | `#fffdf9` | background. Local cards and research listing cards. .lp --panel; hardcoded #fffdf9 on /research/. |
| `ink` | `#1d1c1a` | text. Body and headings. :root --ink / --text. OG wordmark and headline. |
| `muted` | `#5c574f` | text. Kickers, ledes, nav links, footer, supporting copy. :root --muted. OG place line. |
| `accent` | `#1f5c55` | accent / link / button fill. Links, buttons, rules, repo names, service numerals. :root --accent / --cyan. OG rule and domain. |
| `accent-dark` | `#163f3b` | accent / hover / button hover. Link and button hover. :root --accent-dark / --violet. Local step badges. |
| `line` | `#dcd3c3` | border. Section rules, lists, nav border, OG hairline. :root --line. Also hardcoded in the OG script. |
| `white` | `#ffffff` | text. Primary button label; local step-number text. Hardcoded #fff. |

| Foreground | Background | Ratio | Normal AA | Normal AAA | Large AA | Large AAA | Use |
| --- | --- | ---: | :---: | :---: | :---: | :---: | --- |
| `#1d1c1a` `ink` | `#f7f4ee` `paper` | 15.51:1 | pass | pass | pass | pass | body and headings on the page |
| `#1d1c1a` `ink` | `#eee8dc` `paper2` | 13.96:1 | pass | pass | pass | pass | headings on the How-I-work and local contact bands |
| `#1d1c1a` `ink` | `#fffdf9` `panel` | 16.76:1 | pass | pass | pass | pass | headings on local and research cards |
| `#5c574f` `muted` | `#f7f4ee` `paper` | 6.53:1 | pass | FAIL | pass | pass | kickers, ledes, nav links, footer on the page |
| `#5c574f` `muted` | `#eee8dc` `paper2` | 5.87:1 | pass | FAIL | pass | pass | supporting copy on raised paper bands |
| `#5c574f` `muted` | `#fffdf9` `panel` | 7.05:1 | pass | pass | pass | pass | local card body and FAQ copy |
| `#1f5c55` `accent` | `#f7f4ee` `paper` | 7.03:1 | pass | pass | pass | pass | links, repo names, service numerals on the page |
| `#1f5c55` `accent` | `#eee8dc` `paper2` | 6.33:1 | pass | FAIL | pass | pass | links on the How-I-work band |
| `#1f5c55` `accent` | `#fffdf9` `panel` | 7.60:1 | pass | pass | pass | pass | links on local and research cards |
| `#163f3b` `accent-dark` | `#f7f4ee` `paper` | 10.58:1 | pass | pass | pass | pass | hovered links on the page |
| `#163f3b` `accent-dark` | `#eee8dc` `paper2` | 9.52:1 | pass | pass | pass | pass | hovered links on raised bands |
| `#163f3b` `accent-dark` | `#fffdf9` `panel` | 11.43:1 | pass | pass | pass | pass | hovered links on cards |
| `#ffffff` `white` | `#1f5c55` `accent` | 7.72:1 | pass | pass | pass | pass | primary button label |
| `#ffffff` `white` | `#163f3b` `accent-dark` | 11.61:1 | pass | pass | pass | pass | primary button hover, and local step numerals on --violet |

| Foreground | Background | Ratio | UI 3:1 | Use |
| --- | --- | ---: | :---: | --- |
| `#dcd3c3` `line` | `#f7f4ee` `paper` | 1.35:1 | FAIL | section, nav, and list hairlines on the page |
| `#dcd3c3` `line` | `#eee8dc` `paper2` | 1.22:1 | FAIL | hairlines against raised paper bands |
| `#dcd3c3` `line` | `#fffdf9` `panel` | 1.46:1 | FAIL | local and research card borders |
| `#1f5c55` `accent` | `#f7f4ee` `paper` | 7.03:1 | pass | accent used as a 3px local-note rule or OG rule |
