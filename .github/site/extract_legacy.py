# -*- coding: utf-8 -*-
"""One-off: pull the content out of the nine old-design pages into fragments under .github/site/legacy/,
so build.py can render them inside the shared template. Run once from repo root; afterwards edit the fragments."""
import json, os, re
from bs4 import BeautifulSoup, Comment

OUT = os.path.join(os.path.dirname(__file__), 'legacy')
os.makedirs(OUT, exist_ok=True)

ARTICLES = {
    'article-privacy-amendment13': ('פרטיות', 'landing-privacy.html', ['article-dpo-obligation.html', 'article-cookie-banner.html']),
    'article-dpo-obligation': ('פרטיות', 'landing-privacy.html', ['article-privacy-amendment13.html', 'article-cookie-banner.html']),
    'article-cookie-banner': ('פרטיות', 'landing-privacy.html', ['article-privacy-amendment13.html', 'article-dpo-obligation.html']),
    'article-tzavaah': ('צוואות', 'landing-tzavaah.html', ['article-tzavaah-digital.html', 'article-will-tool-flow.html']),
    'article-tzavaah-digital': ('צוואות', 'landing-tzavaah.html', ['article-tzavaah.html', 'article-will-tool-flow.html']),
    'article-will-tool-flow': ('צוואות', 'landing-tzavaah.html', ['article-tzavaah.html', 'article-tzavaah-digital.html']),
}
LANDINGS = ['landing-privacy', 'landing-tzavaah', 'landing-yipui-koach']


def relink(soup):
    for a in soup.find_all(href=True):
        h = a['href']
        h = h.replace('https://elisha-law.com/#making-order', 'articles.html').replace('https://elisha-law.com/#privModal', 'privacy-policy.html')
        h = re.sub(r'^https://(www\.)?elisha-law\.com/?', '', h) or 'index.html'
        if h.startswith('#making-order'): h = 'articles.html'
        a['href'] = h


def meta_of(soup):
    title = soup.title.get_text(strip=True) if soup.title else ''
    d = soup.find('meta', attrs={'name': 'description'})
    pub = mod = None
    for s in soup.find_all('script', type='application/ld+json'):
        try:
            j = json.loads(s.string or '{}')
        except Exception:
            continue
        for node in (j.get('@graph') or [j]) if isinstance(j, dict) else j:
            if isinstance(node, dict) and node.get('@type') in ('Article', 'BlogPosting'):
                pub = node.get('datePublished', pub); mod = node.get('dateModified', mod)
    return title, d['content'] if d else '', pub, mod


def extract_article(slug, cat, service, related):
    soup = BeautifulSoup(open(slug + '.html', encoding='utf-8').read(), 'html.parser')
    title, desc, pub, mod = meta_of(soup)
    wrap = soup.select_one('.article-wrap')
    for c in wrap.find_all(string=lambda t: isinstance(t, Comment)): c.extract()
    h1 = wrap.find('h1').get_text(' ', strip=True)
    for sel in ['h1', '.article-meta', '.back-link', '.author-box', '.cta-box', 'script', 'style']:
        for el in wrap.select(sel): el.decompose()
    # testimonials (hidden block in tzavaah-digital): remove completely
    for el in wrap.find_all(attrs={'hidden': True}): el.decompose()
    # FAQ items -> <details>
    for fi in wrap.select('.faq-item'):
        q = fi.select_one('.faq-q'); qt = q.get_text(' ', strip=True); q.decompose()
        det = soup.new_tag('details'); summ = soup.new_tag('summary'); summ.string = qt; det.append(summ)
        for child in list(fi.children): det.append(child.extract())
        fi.replace_with(det)
    # TOC heading
    for t in wrap.select('.toc h3'):
        t.name = 'b'
    for el in wrap.find_all(True):
        if el.has_attr('style'): del el['style']
    for el in wrap.select('.highlight-box'): el['class'] = ['callout']
    for el in wrap.select('.warning-box'): el['class'] = ['callout', 'warn']
    relink(wrap)
    intro = wrap.select_one('.article-intro')
    answer = ''
    if intro:
        answer = intro.decode_contents().strip(); intro.decompose()
    body = wrap.decode_contents().strip()
    open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf-8', newline='\n').write(body + '\n')
    return {'kind': 'article', 'url': slug + '.html', 'title': title, 'description': desc, 'h1': h1, 'answer': answer,
            'category': cat, 'service_url': service, 'related': related,
            'published': (pub or '2026-06-06')[:10], 'modified': '2026-12-28'}


def scope_css(css, scope):
    css = re.sub(r'/\*[\s\S]*?\*/', '', css)
    css = re.sub(r'@import[^;]+;', '', css)
    out, i = [], 0
    def rules(text):
        res, i = [], 0
        while i < len(text):
            j = text.find('{', i)
            if j < 0: break
            sel = text[i:j].strip()
            depth, k = 1, j + 1
            while depth and k < len(text):
                if text[k] == '{': depth += 1
                elif text[k] == '}': depth -= 1
                k += 1
            block = text[j + 1:k - 1]
            if sel.startswith('@media') or sel.startswith('@supports'):
                res.append(sel + '{' + rules(block) + '}')
            elif sel.startswith('@keyframes') or sel.startswith('@-webkit-keyframes'):
                res.append(sel + '{' + block + '}')
            elif sel.startswith('@font-face') or sel.startswith('@charset'):
                pass
            else:
                parts = []
                for s in sel.split(','):
                    s = s.strip()
                    if not s: continue
                    s2 = re.sub(r'^(html|body|:root|\*)\b', '', s).strip()
                    if s in ('html', 'body', ':root', 'html,body'): parts.append(scope)
                    elif s == '*' or s.startswith('*,') or s in ('*::before', '*::after'): parts.append(scope + ' ' + s)
                    elif s.startswith(('html ', 'body ')): parts.append(scope + ' ' + s.split(' ', 1)[1])
                    else: parts.append(scope + ' ' + s)
                res.append(','.join(parts) + '{' + block + '}')
            i = k
        return '\n'.join(res)
    scoped = rules(css)
    scoped = re.sub(r'font-family\s*:\s*[^;}]+', 'font-family:var(--sans)', scoped)
    return scoped


def extract_landing(slug):
    raw = open(slug + '.html', encoding='utf-8').read()
    soup = BeautifulSoup(raw, 'html.parser')
    title, desc, pub, mod = meta_of(soup)
    css = '\n'.join(s.get_text() for s in soup.find_all('style'))
    if slug == 'landing-yipui-koach':
        css = open('shared.css', encoding='utf-8').read() + '\n' + css
    body = soup.body
    for c in body.find_all(string=lambda t: isinstance(t, Comment)): c.extract()
    # drop old chrome: header, footer, cookie banners, sticky bars, floating WhatsApp, modals
    for sel in ['header', 'footer', '#ckB', '#cb', '.sticky', 'a.wa', '.wa', '#scrollCta', '#exitPopup', '.navbar', 'nav.navbar', '.landing-nav', '.whatsapp-float', '.mob-follow']:
        for el in body.select(sel): el.decompose()
    scripts = []
    for s in body.find_all('script'):
        if s.get('src'):
            if any(x in s['src'] for x in ('script.js', 'conversion.js', 'consent.js')): s.decompose(); continue
            scripts.append(str(s)); s.decompose(); continue
        scripts.append(s.get_text()); s.decompose()
    for el in body.find_all(True):
        if el.has_attr('onclick') and 'fbq(' in el['onclick'] and 'window.fbq' not in el['onclick']:
            el['onclick'] = el['onclick'].replace('fbq(', 'window.fbq&&fbq(')
    relink(body)
    h1 = body.find('h1').get_text(' ', strip=True) if body.find('h1') else ''
    html = body.decode_contents().strip()
    js = '\n'.join(x if x.startswith('<script') else '<script>\n' + x + '\n</script>' for x in scripts if x.strip())
    open(os.path.join(OUT, slug + '.html'), 'w', encoding='utf-8', newline='\n').write(html + '\n')
    open(os.path.join(OUT, slug + '.css'), 'w', encoding='utf-8', newline='\n').write(scope_css(css, '.lg') + '\n')
    open(os.path.join(OUT, slug + '.js.html'), 'w', encoding='utf-8', newline='\n').write(js + '\n')
    return {'kind': 'landing', 'url': slug + '.html', 'title': title, 'description': desc, 'h1': h1}


if __name__ == '__main__':
    meta = {}
    for slug, (cat, svc, rel) in ARTICLES.items(): meta[slug] = extract_article(slug, cat, svc, rel)
    for slug in LANDINGS: meta[slug] = extract_landing(slug)
    json.dump(meta, open(os.path.join(OUT, 'meta.json'), 'w', encoding='utf-8'), ensure_ascii=False, indent=1)
    for k, v in meta.items(): print(k, v['kind'], len(open(os.path.join(OUT, k + '.html'), encoding='utf-8').read()))
