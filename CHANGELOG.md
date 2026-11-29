# CHANGELOG — westailabs.com

## [Unreleased] — 2026-11-29

### Added
- Homepage "How I Work" section (`#how-i-work`): three plain, first-person points drawn from what the site and `/local/` already promise (you talk to me, not a chatbot; nothing goes out in your name without your OK; your data stays yours).
- Homepage "Recent writing" list: the four newest research articles, generated from the `research` collection.
- "Local Businesses" and "How I Work" links in the site footer.
- `/local/` page (`local/index.html`) for Springfield and Branson area business owners: what the local AI practice does, how it works (free 30-minute look, assessment, two-week pilot, setup, monthly care), the approval and ownership rules, who it's for, and a short bio. No prices listed. Contact is an email link to jason@westailabs.com (subject "Free 30-minute look"). The bio photo slot shows "JW" initials and requests no image; a commented-out CSS rule in `local/index.html` shows where to re-add the photo once `assets/images/jason-local.jpg` is committed. The contact section uses `id="lp-contact"` so it does not inherit the homepage `#contact` band.
- "Local Businesses" link in the site nav (`_layouts/default.html`).

### Changed
- Homepage redesign (`index.html`): dropped the dark neon look (gradient headline text, cyan/violet glow, emoji icon cards, hover-lift card grids, scroll fade-ins, full-screen hero) for a warm paper background, dark ink, one deep-teal accent, Source Serif 4 headings over a system sans body, and plain first-person copy. Services are a numbered list, open-source repos a two-column list, and community and contact are plain text. Homepage CSS now lives in `index.html`, scoped under `.home`.
- Shared layout (`_layouts/default.html`): new palette with the old variable names (`--bg`, `--cyan`, `--violet`, `--text`, `--muted`) kept as aliases; text wordmark in place of the metallic logo image; quieter nav and footer; homepage-only CSS removed; mobile menu kept (button now reads "Menu", breakpoint 860px).
- `/local/` (`local/index.html`): `.lp` panel, line, button and badge colors updated to match the new palette. Copy and structure unchanged.
- Research listing and article layout: removed gradient title and white-on-dark borders so they read on the light background.
- `AGENTS.md`: color scheme rule updated to the new palette.

### Removed
- "The Team" homepage section (Moto and Cael cards), its nav and footer links (`/#team`), and its CSS. Avatar images remain in `assets/` unused.
- The co-founder paragraph from the About section, and the "A family company" heading.

## [Unreleased] — 2026-02-27

### Added
- Jekyll site structure: `_config.yml`, `_layouts/default.html`
- Nav bar with links: Services, Open Source, About, Research, Blog, Community, Contact
- "Join the Community" section with Discord CTA (https://discord.gg/vtJykN3t)
- Footer with full link bar
- `ARCHITECT-REVIEW-2026-02-27.md` — architecture decisions documented
- `READY-TO-REVIEW.md` — pre-publish checklist

### Changed
- `index.html` converted to Jekyll page with YAML front matter
- Layout extracted to `_layouts/default.html`
- About section moved after Community section in page order
- Contact section now includes Discord Community link

### Preserved (unchanged)
- Charcoal/cyan/violet color scheme (#1e2024 / #22d3ee / #a78bfa)
- All hero, services, open source, about, contact copy verbatim
- GA tag G-FY6CCE6E37
- CNAME file (westailabs.com)
- All assets in /assets/
- Fade-in scroll animation JS
- Mobile hamburger menu
- All Nebulus Stack repo cards
