# -*- coding: utf-8 -*-
"""Site checks: JSON-LD parses, one H1, internal links + anchors resolve, forbidden claims absent."""
import glob, json, re, os, sys
FORBID = ['מאות צוואות', 'מאות לקוחות', 'מאות משפחות', 'ניסיון רב', 'רב-שנים', 'לראשונה בישראל', 'הטוב ביותר', 'המוביל', 'מספר 1',
          'מומחה', 'תחומי התמחות', 'priceRange', 'משפחה ומשפחה', 'דיני משפחה ו', 'חינם', 'חינמי', 'ללא עלות', '₪', '—',
          'DA-185', 'portrait', 'fonts.googleapis', 'article-pro-bono', 'alon-hero', '#25D366', 'externalContent']
pages = [p for p in glob.glob('*.html') if not p.startswith(('design-', '_t'))]
ids = {p: set(re.findall(r'\sid="([^"]+)"', open(p, encoding='utf-8').read())) for p in pages}
bad = 0
for p in sorted(pages):
    s = open(p, encoding='utf-8').read()
    probs = []
    for b in re.findall(r'<script type="application/ld\+json">([\s\S]*?)</script>', s):
        try: json.loads(b)
        except Exception as e: probs.append(f'JSON-LD: {e}')
    h1 = len(re.findall(r'<h1[\s>]', s))
    if h1 != 1: probs.append(f'h1={h1}')
    for href in re.findall(r'href="([^"]+)"', s):
        if href == '#': probs.append('link to #'); continue
        if href.startswith(('http', 'mailto:', 'tel:', 'data:', '//')): continue
        f, _, a = href.partition('#'); f = f.split('?')[0] or p
        if not os.path.exists(f): probs.append(f'missing {href}')
        elif a and f in ids and a not in ids[f]: probs.append(f'anchor {href}')
    for w in FORBID:
        if w in s.replace('לחינם', ''): probs.append(f'forbidden "{w}"')
    if not re.search(r'<title>[^<]{10,}</title>', s): probs.append('title')
    for f in re.findall(r'<form[\s\S]*?</form>', s):
        if 'name="consent"' not in f or not re.search(r'name="consent"[^>]*required', f): probs.append('form without required consent')
    for t in ('consent.js', 'googletagmanager.com/gtag', 'connect.facebook.net', "fbq('init", "fbq('track", 'data-cookie-settings'):
        if t in s: probs.append('tracking left: ' + t)
    for need in ('privacy-policy.html', 'terms.html', 'accessibility.html', 'class="a11y-btn"', 'class="bar"', 'class="fw"'):
        if need not in s: probs.append('missing ' + need)
    if not re.search(r'href="tel:', s): probs.append('no tel link')
    if probs: bad += 1; print(p, '->', sorted(set(probs)))
print(f'checked {len(pages)} pages, {bad} with issues')
