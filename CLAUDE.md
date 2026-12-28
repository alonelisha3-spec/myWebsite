# elisha-law.com

Static Hebrew RTL site for Alon Elisha Law Office, Herzliya. Plain HTML/CSS/JS, no framework.

## Deploy
- Hosted on **GitHub Pages**. A push to `main` deploys immediately (`.github/workflows/deploy.yml`).
- Never push to `main` without Alon's explicit approval. Work on a branch.
- `netlify.toml`, `netlify/`, `.vercel/` are leftovers from earlier hosting; the live site does not use them.

## Structure
- New pages are generated: `python .github/site/build.py` (content in `.github/site/content.py`, home page source in `.github/site/home-source.html`, articles source `.github/site/articles-source.md`). Edit content there, then rebuild. Do not hand-edit generated pages.
- Generated: `index.html`, service pages (`legal-counsel`, `litigation`, `debt-collection`, `contracts`, `tenders`, `energy`, `property-management`), `about`, `contact`, `articles`, the three new articles, `privacy-policy`, `terms`, `accessibility`.
- The nine former old-design pages (`landing-privacy`, `landing-tzavaah`, `landing-yipui-koach` and the six older `article-*`) are also generated: their content lives in `.github/site/legacy/` (`<page>.html` fragment, `.css`, `.js.html`, `.fix.css`, titles in `meta.json`), rendered by `legacy_pages.py`. `<!-- לאימות בנבו -->` comments mark legal text waiting for Alon's check.
- Still hand-made: `tzavaa.html`, `links.html`, `404.html`.
- Shared: `site.css`, `site.js` (forms, map), `consent.js` (cookie consent + all tracking).
- Checks: `python .github/site/check.py` (JSON-LD, one H1, internal links/anchors, forbidden claims).
- Portrait: replace `img/portrait.jpg`, `img/portrait-520.webp`, `img/portrait-900.webp` (same names). Never generate or alter Alon's face.

## Tracking
- GA4 `G-ET42K00LTJ`, Google Ads `AW-17250944282`, Meta Pixel `1944403559584252`. They load only through `consent.js`, after consent. Never add a tracking snippet directly to a page.
- Events: `phone_click`, `whatsapp_click`, `tool_start`, `form_submit`.
- Forms: Formspree `https://formspree.io/f/mgopabze`.

## Content rules (Israeli Bar advertising rules; hard limits)
- No years of experience (office opened March 2024), no case counts, client counts, success rates or results.
- Never "מומחה", "מוביל", "הטוב ביותר", "מספר 1", "לראשונה בישראל" (unless Alon gives proof). Use "תחומי עיסוק".
- No prices or fees. Ask before using "חינם" / "ללא עלות".
- No client names or testimonials without written consent. No family law anywhere.
- Do not write legal statements from memory; list them for Alon to verify in Nevo before publishing.
- Tools give a first draft or initial indication only, not legal advice.
- Brand: navy #070D1F, cream #F6EFD2, white, amber accent #E2A43B. Font Heebo. No gavels, scales, columns, handshakes.
