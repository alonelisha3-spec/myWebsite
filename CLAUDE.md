# elisha-law.com

Static Hebrew RTL site for Alon Elisha Law Office, Herzliya. Plain HTML/CSS/JS, no framework.

## Deploy
- Hosted on **GitHub Pages**. A push to `main` deploys immediately (`.github/workflows/deploy.yml`).
- Never push to `main` without Alon's explicit approval. Work on a branch.
- `netlify.toml`, `netlify/`, `.vercel/` are leftovers from earlier hosting; the live site does not use them.

## Structure
- Design approved by Alon on 29.12.2026: `.github/site/design/` (index.html, debt-collection.html, site.css). Do not restyle it. Additions for things the design does not show live in `.github/site/site-additions.css`; `site.css` is generated from both.
- Every page is generated: `python .github/site/build.py`, then `python .github/site/check.py`. Do not hand-edit generated pages.
  - Services and practice-area list: `content.py` (`SERVICES`, `PRACTICE`). Policies (privacy, terms, accessibility) keep Alon's full live text: `content.py`.
  - Landing pages (privacy, will, enduring power of attorney): `landings.py`. `tzavaa.html` is the will landing again, canonical to `landing-tzavaah.html`.
  - New articles: `articles-source.md`. Older articles: `legacy/article-*.html` fragments, titles in `legacy/meta.json`.
  - Website privacy check tool: `legacy/landing-privacy.tool.html` + `legacy/landing-privacy.js.html`.
  - `<!-- לאימות בנבו -->` marks legal text waiting for Alon's check in Nevo.
- Shared: `site.js` (menu, accessibility tool, forms, article filter). Fonts are local in `fonts/`.
- Hero photo: `img/alon.webp` + `img/alon-800.webp`. Author box and share image: `img/alon-elisha-*`, `img/share-image.jpg`. Never generate or alter Alon's face.

## Tracking
- Since 29.12.2026 (Alon's choice) the site loads no analytics, ads or pixels and sets no cookies, so it has no cookie banner. The privacy policy says so.
- Do not add GA, Google Ads, Meta or any third-party script without Alon's decision; if tracking comes back, the cookie banner must come back with it (see git history: consent.js).
- Forms: Formspree `https://formspree.io/f/mgopabze`.

## Content rules (Israeli Bar advertising rules; hard limits)
- No years of experience (office opened March 2024), no case counts, client counts, success rates or results.
- Never "מומחה", "מוביל", "הטוב ביותר", "מספר 1", "לראשונה בישראל" (unless Alon gives proof). Use "תחומי עיסוק".
- No prices or fees. Ask before using "חינם" / "ללא עלות".
- No client names or testimonials without written consent. No family law anywhere.
- Do not write legal statements from memory; list them for Alon to verify in Nevo before publishing.
- Tools give a first draft or initial indication only, not legal advice.
- Brand: navy #070D1F, cream #F6EFD2, white, amber accent #E2A43B. Font Heebo. No gavels, scales, columns, handshakes.
