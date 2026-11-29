# CHANGELOG — westailabs.com

## [Unreleased] — 2026-11-29

### Added
- `/local/` page (`local/index.html`) for Springfield and Branson area business owners: what the local AI practice does, how it works (free 30-minute look, assessment, two-week pilot, setup, monthly care), the approval and ownership rules, who it's for, and a short bio. No prices listed. Contact is an email link to jason@westailabs.com (subject "Free 30-minute look"). The bio photo slot shows "JW" initials and requests no image; a commented-out CSS rule in `local/index.html` shows where to re-add the photo once `assets/images/jason-local.jpg` is committed. The contact section uses `id="lp-contact"` so it does not inherit the homepage `#contact` band.
- "Local Businesses" link in the site nav (`_layouts/default.html`).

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
