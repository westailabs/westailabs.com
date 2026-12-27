# CHANGELOG — westailabs.com

## [Unreleased] — 2026-11-29

### Added — research (`research/ai-output-accountability`)
- New research article: *Who Is Responsible for AI Output?* (`_research/who-is-responsible-for-ai-output.md`, `/research/who-is-responsible-for-ai-output/`), on how responsibility for AI output divides across the vendor, the organization that deploys it, and the person who approves or shares it, with the approval-fatigue counterpoint. Cites *Mata v. Avianca*, *Moffatt v. Air Canada*, and EU AI Act Articles 16 and 26. `status: published`, `published: true`, and `date`/`last_updated` set to 2026-12-27 (approved by Jason West, 27 Dec 2026).

### Changed — research published (`chore/publish-ozarks-article`)
- Published *Where private AI fits in the Ozarks economy: five local markets* (`/research/where-private-ai-fits-ozarks-economy/`): `status: published`, `published: true`, and `date`/`last_updated` set to 2026-12-23 (approved by Jason West, 20 Dec 2026).

### Added — research (`research/ozarks-five-markets`)
- Draft research article: *Where private AI fits in the Ozarks economy: five local markets* (`_research/where-private-ai-fits-ozarks-economy.md`, `/research/where-private-ai-fits-ozarks-economy/`), on what a firm can hand to a private assistant, and what stays with a person, in five Springfield-metro markets. Front matter is `status: draft` and `published: false` so the page stays off the live site, feed, and sitemap until Jason approves it. On approval, set `date` and `last_updated` to the actual publish day: the draft is dated 2026-12-15, and Jekyll hides future-dated items. Every figure is linked to its source.

### Changed — /local/ Drafts first wording (`fix/local-drafts-wording`)
- The "Drafts first, always" trust bullet now reads: "Helpers draft, and you decide what goes out. Anything beyond drafting is a task you approve in writing, and we don't do automated or bulk texting." It replaces the earlier wording (approved by Jason West, 30 Nov 2026).

### Changed — /local/ data-handling and scope copy (`fix/local-trust-copy`)
- The "You stay in charge" trust bullet no longer says financial records and client files never go to an online service. It now says bank and card numbers, tax documents, and full client files are not sent to an online AI service; the in-office computer for that work is marked not offered yet, so those steps stay manual (Lookout N3); and everyday helpers may use an online service in the client's name with only the fields agreed in writing. The FAQ answers on safety and cost match (Lookout review S1/S2, 30 Nov 2026).
- New "Clear limits" trust bullet: no medical or health-records work (including health insurance claims), and helpers don't send automated or bulk texts; every text is a draft the client approves (approved by Jason West, 30 Nov 2026). The "Who it's for" appointments entry is caveated, and the missed-call and reminder cards say each text goes out only after approval.
- "Drafts first, always" and the FAQ "Will it talk to my customers on its own?" no longer imply helpers later send on their own. Drafts first: more autonomy is only for tasks the client approves in writing, and never for automated or bulk texting until legally reviewed (Lookout wording); the FAQ says nothing goes out in the client's name without their OK (Plumb review B1).
- How it works: step 1 adds video, step 2 is "A paid assessment" priced in writing after the free look and agrees in writing what the helper may see and what stays manual, step 3 measures the starting point first, and step 5 fixes what breaks during business hours (response times agreed in writing). A capacity line under pricing says we take on two new businesses at a time.

### Added — AI Inference Lab card (`feat/learn-ai-inference-lab-card`)
- The homepage Learn AI group now shows the ai-inference-lab card (`enabled: true` in `_data/projects.yml`). The blurb matches the reframed lab: a hands-on lab that builds a working AI inference service on Google Cloud in six Terraform phases, each with a branch and design notes. `nebulus-conductor` stays hidden.

### Added — research (`feat/article-how-we-run-our-ai-crew`)
- New research article: *How We Run Our AI Crew* (`_research/how-we-run-our-ai-crew.md`, `/research/how-we-run-our-ai-crew/`). It describes how West AI Labs runs a supervised Grok Bot crew by following the official Grok Bot documentation, plus a few general additions of our own (approval gates, second-pair-of-eyes review, scripted and repeatable work, a rule that the crew does not touch client-sensitive data, and budget caps on metered model calls). No internal hostnames, tooling, or setup steps. Wording follows Galley's review and Jason's direction to credit the official Grok Bot documentation without naming the org.

### Changed — homepage hero CTA (`feat/cta-more-info`)
- The homepage hero primary button is now "More Info →" and points at `/local/`. The secondary "Larger organization? Book a systems review →" link is unchanged. The "Book a free 30-minute look" button and copy on `/local/` are unchanged.


### Added — About Jason social links (`feat/about-jason-social-links`)
- The homepage About section and the /local/ "About Jason" bio now include a small social-links list with Jason West's personal LinkedIn (`https://linkedin.com/in/jlwestsr`) and personal GitHub (`https://github.com/jlwestsr`). Links open in a new tab with `rel="noopener"` and accessible names ("Jason West on LinkedIn", "Jason West on GitHub").
- Public contact details come from one source, `_data/social.yml`, via `_includes/social-links.html` (personal vs company lists). The public email is `info@westailabs.com` and the legal name is West AI Labs LLC. Homepage Contact, the /local/ "Contact us" section, and the site footer all use the company LinkedIn (`https://www.linkedin.com/company/west-ai-labs`) and organization GitHub (`https://github.com/westailabs`), with accessible names ("West AI Labs on LinkedIn", "West AI Labs on GitHub"). Personal links stay only in Jason's bio; company links stay in Contact and the footer. The footer previously had GitHub only; it now also has the company LinkedIn. The /local/ contact section previously had email only. Contact (homepage and /local/) and the footer render those company links with the same icon-and-label social-links include as the About bio (labels “LinkedIn” and “GitHub”, accessible names “West AI Labs on …”). Footer social links stay muted, like the other footer links.


### Added — brand logo (`feat/brand-logo`) and homepage hero background (`feat/hero-background`)
- The approved stencil W_ logo (Jason West, 29 Nov 2026): the nav shows the horizontal lockup as an inline SVG (`_includes/brand-logo.svg`, 30 px tall, fills mapped to `--text` / `--muted` / `--accent`, link named "West AI Labs home") instead of the serif text wordmark. Static; the cursor does not blink in the nav. The footer stays text.
- Favicon and app-icon set from the new mark: `favicon.ico` (16/32/48), `favicon.svg`, `apple-touch-icon.png` (180 px), `assets/favicon-16.png`, `assets/favicon-32.png`, `assets/icon-192.png`, `assets/icon-512.png`, `assets/mask-icon.svg`, and `site.webmanifest`, all linked from the default layout head with a `theme-color`. `assets/favicon-192.png` (off-centre old W) is removed; `icon-192.png` replaces it.
- Logo source files in `assets/brand/` (horizontal, stacked, and mark in dark, light, and one-colour versions, plus the icon tile and two 1024 px PNGs).
- `assets/og-image.png` regenerated: `scripts/make_og_image.py` now places the horizontal logo PNG where the serif wordmark and cyan rule were. `_config.yml` `logo:` points at `assets/icon-512.png`.
- `docs/BRAND.md` "Logo usage" rewritten for the approved mark (colour, contrast, clear space, minimum sizes, web use, files, print, don'ts). `LICENSE-CONTENT` lists the new logo files as trademarks.
- The homepage hero now has a server-room photo behind the type, under a solid charcoal scrim (`color-mix` of `--bg` at 50% on desktop, 70% on mobile; no gradient), a faint grid and scanline texture, and a small decorative terminal readout (`$ west-ai-labs --hero` / `ready.`, `aria-hidden`) with a static cyan cursor. Images ship as AVIF/WebP/JPG at 1600w and 800w (`assets/hero/`, 26 KB AVIF on desktop), with brand charcoal as the fallback. All hero text keeps WCAG AA contrast on desktop and mobile. The photo is illustrative and AI-generated, not a picture of our equipment.

### Added — /local/ hero background (`feat/local-hero-background`)
- The `/local/` hero now has a dusk brick-downtown photo behind the type, under a solid charcoal scrim (`color-mix` of `--bg` at 50% on desktop, 72% on mobile; no gradient), faint cyan traces on the right, a light scanline texture, and a small decorative terminal readout (`$ west-ai-labs --local` / `ready.`, `aria-hidden`) with a static cyan cursor. Images ship as AVIF/WebP/JPG at 1600w and 800w (`assets/local-hero/`, 27 KB AVIF on desktop), with brand charcoal as the fallback. Visible hero text (the eyebrow, headline, lede, and buttons) keeps WCAG AA contrast on desktop and mobile. The readout is decorative and is not part of that contrast claim. The photo is illustrative and AI-generated, not a picture of a real Springfield or Branson street.

### Changed — open source section (`feat/open-source-section`)
- Homepage `#opensource` is now two groups, "What we run" and "Learn AI", instead of "The Nebulus Stack". Cards come from `_data/projects.yml` (an `enabled` flag; `nebulus-conductor` and `ai-inference-lab` stay off). Idle Nebulus repos (prime, edge, core, atom, forge) are dropped from the page in favor of a "More of our projects on GitHub →" link to https://github.com/westailabs. Section id `#opensource` and the nav/footer "Open Source" labels are unchanged.

### Changed — company voice sweep (`feat/company-voice-hero`)
- Public pages now use "we" / "West AI Labs" when speaking for the company (Jason West, 29 Nov 2026: "I" stays on LinkedIn and X). Nav and footer read "How We Work" and point at `#how-we-work`. Homepage About is third person; Contact says "email us". /local/ service copy uses "we"; the About Jason section is third person, with Galley's wording edits. Customer FAQ questions that use "I"/"my" for the reader are unchanged. Research articles had no company-voice first person to change. The share card (`assets/og-image.png`, 1200×630) now uses the approved hero line "Bringing AI to Ozarks businesses, on your terms." `docs/BRAND.md` voice guidance matches the company "we" for the website. The public contact address is `info@westailabs.com` (replacing `jason@westailabs.com` on the homepage, `/local/`, and in the footer). The homepage `#contact` and `/local/` `#lp-contact` sections now share the heading “Contact us” (kicker “Contact”).

### Changed — company voice hero (`feat/company-voice-hero`)
- Homepage hero and first-person fixes (approved by Jason West, 29 Nov 2026): H1 is now "Bringing AI to Ozarks businesses, on your terms." The subhead describes West AI Labs setting up private, working AI for Springfield, Branson and the Ozarks. The primary button is "Book a free 30-minute look" (to `/local/#lp-contact`); the secondary link is "Larger organization? Book a systems review →" (to `#contact`). Services, How we work, and Open source kickers and copy shift from first person to company voice. The How we work section id was later renamed to `#how-we-work`, and About and Contact were updated, in the company voice sweep above.

### Added — SEO and share cards (`fix/seo-and-research-cards-v2`)
- Per-page SEO and share cards via `jekyll-seo-tag` (`{% seo %}` in the default layout): canonical and `og:url` are the page's own absolute URL, `og:type` is article on research pages, and each page has a single Twitter card. A research article's `excerpt` is its page description.
- `jekyll-sitemap` (`/sitemap.xml`), `robots.txt` (points at the sitemap), and `jekyll-feed` (`/feed.xml` for the research collection; the default posts feed moves to `/feed/posts.xml`).
- Root `favicon.ico` (16×32, from the existing PNG).
- Description front matter on the research library (`/research/`).
- `_config.yml`: `_drafts/` and `vendor/` added to `exclude` (alongside `scripts` and `docs`).

### Changed — SEO
- Removed the hardcoded Open Graph and Twitter tags that pointed every page's `og:url` at the homepage, reused the site-wide description, and emitted `twitter:card` twice.
- `/local/` title front matter is now "Your Community's AI Engineer" (jekyll-seo-tag appends "| West AI Labs"), so the browser title stays the same and `og:title` no longer reads "Engineer West AI Labs". Removed the unused `og_*` / `twitter_*` front matter from the homepage and `/local/`.

### Changed — cyberpunk theme (`feat/cyberpunk-theme`)
- Site-wide restyle to the approved charcoal and single-cyan palette (approved by Jason West, 29 Nov 2026): background `#1e2024`, raised surfaces `#262930`, text `#e2e8f0`, muted `#94a3b8`, one accent `#22d3ee`. Tokens are defined once in `:root` in `_layouts/default.html` and used by the homepage, `/local/`, the research listing, and the article layout. The paper tokens and the `--cyan` / `--violet` / `--paper*` / `--ink` aliases are gone; `/local/`'s page-level colors and `/research/`'s hardcoded `#fffdf9` now use the shared tokens. Violet is not used.
- Hairlines use a new derived neutral `--line` `#6a7483` (muted at 64% over the background), which clears 3:1 non-text contrast on both backgrounds. Footer links and the legal line are full-opacity muted (6.36:1), not faded.
- Cyan uppercase section labels (`.kicker`, shared in the layout) on the homepage, the `/local/` eyebrow, and the research listing group headings.
- `/local/`: the emoji icons on the six job cards are replaced with numbered labels (01–06); the step badges are serif numerals instead of violet circles; card, step, FAQ, tag, and contact radii are 4 px; buttons use charcoal text on cyan.
- One content width (`--wrap`, 1040 px) for the nav, footer, homepage, `/local/`, and research listing; articles stay at 760 px.
- Research layout and listing: inline styles moved to classes; article `h1` weight 700 → 600 (the loaded weight); the listing's `onmouseover` border swap is now CSS `:hover`.
- Research excerpts and article blockquotes are set in roman instead of italic, since only the roman Source Serif 4 is loaded; they stay distinct by muted color, size, and the blockquote bar. The brand tests now fail on any `font-style: italic` in the live CSS.
- Page content is wrapped in a `<main id="main">` landmark. No copy changed; only the six decorative emoji were removed from `/local/`.
- `assets/og-image.png` regenerated by `scripts/make_og_image.py` in the new palette (flat charcoal, cyan rule, no gradients), still 1200×630. The script now renders with the self-hosted Source Serif 4 file.
- `AGENTS.md`: the "preserve the paper palette" rule is replaced with a pointer to `docs/BRAND.md` and the contrast checks.

### Added — cyberpunk theme
- Self-hosted Source Serif 4 (`assets/fonts/source-serif-4-latin-var.woff2`, the unmodified latin variable file, weights 400–600 used, `font-display: swap`, preloaded) with its SIL Open Font License (`assets/fonts/OFL.txt`). The Google Fonts links and preconnects are removed, so no font requests go to Google.
- Brand guide (`docs/BRAND.md`) and a re-runnable WCAG 2.x contrast script (`scripts/brand_contrast.py`) with tests (`scripts/test_brand_contrast.py`). The tests check the contrast math, fail if `:root` or the OG script drift from the approved tokens, and enforce the brand rules on the live pages (no hardcoded or retired colors, no violet, no gradients, glow, blur, or hover-lift, 4 px radii, no emoji icons, self-hosted fonts, a `<main>` landmark).
- `_config.yml`: `docs` added to the Jekyll `exclude` list (with `scripts`), so neither is published. `.gitignore`: Python `__pycache__/` and `*.pyc`.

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
- `/local/` "Who it's for": opened up to any business that wants AI inside the way it already runs, instead of leading with accounting and bookkeeping firms. Accounting, insurance, and property offices are now one example among several, and the list adds "Any business with a process worth automating". The "Missing documents" card now speaks to any office waiting on client paperwork, and the sensitive-files line says "Financial records" instead of "Tax returns".
- Research listing and article layout: removed gradient title and white-on-dark borders so they read on the light background.
- `AGENTS.md`: color scheme rule updated to the new palette.
- `assets/og-image.png` (og:image and twitter:image): replaced the screenshot of the old dark homepage, which still showed "The Team" in the nav, with a plain 1200x630 card in the new palette: serif "West AI Labs" wordmark, a thin teal rule, the hero line, and "Springfield, Missouri". It is generated by `scripts/make_og_image.py` (Pillow), so it can be rebuilt instead of going stale; `scripts/` is excluded from the Jekyll build.

### Removed
- Discord community from the site: the homepage Community section, the "Community" nav and footer links, the Discord link in Contact, and the related comment label. No Discord URLs remain in pages, layouts, or research articles. The homepage Contact section is now left-aligned with the other sections (`.home .narrow` limits line length instead of centering the block).
- "The Team" homepage section (Moto and Cael cards), its nav and footer links (`/#team`), and its CSS. `assets/moto-avatar.png`, `assets/cael-avatar.png`, and `assets/logo-dark.png` (the old nav logo) are now unreferenced but left in place.
- The co-founder paragraph from the About section, and the "A family company" heading.

### Added — research (`feat/where-ai-landed-2026`)
- New research article: *Where AI Actually Landed: Grading Our March Forecast* (`_research/where-ai-landed-2026.md`, `/research/where-ai-landed-2026/`), a prediction-by-prediction scorecard of the March 11 forecast, misses included, with every figure linked to its source. The original article is unchanged.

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
