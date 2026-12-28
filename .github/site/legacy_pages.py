# -*- coding: utf-8 -*-
"""Render the nine old-design pages inside the shared template. Imported by build.py."""
import json, os, re

LEG = os.path.join(os.path.dirname(__file__), 'legacy')
PHOTO_SMALL = ('<picture><source type="image/webp" srcset="img/alon-elisha-480.webp">'
               '<img src="img/alon-elisha-480.jpg" width="84" height="84" alt="עו״ד אלון אלישע" loading="lazy"></picture>')
NEW_RELATED = {
    'article-solar-contract.html': ['article-tender-mistakes.html', 'article-external-legal-department.html'],
    'article-tender-mistakes.html': ['article-solar-contract.html', 'article-external-legal-department.html'],
    'article-external-legal-department.html': ['article-tender-mistakes.html', 'article-privacy-amendment13.html'],
}
PALETTE = (".lg{--navy:#070D1F;--navy2:#0f1a36;--nd:#070D1F;--gold:#E2A43B;--gold-light:#f0c56a;--gl:#f0c56a;"
           "--off-white:#FFFDF6;--bg:#FFFDF6;--footer-dark:#070D1F;--white:#fff}")


def load_meta():
    return json.load(open(os.path.join(LEG, 'meta.json'), encoding='utf-8'))


def make(b):
    """b = build module; returns helper functions bound to its template pieces."""
    names = {s['url']: s['name'] for s in b.SERVICES}
    names.update({'landing-privacy.html': 'פרטיות ותיקון 13', 'landing-tzavaah.html': 'צוואות וירושה',
                  'landing-yipui-koach.html': 'ייפוי כוח מתמשך'})

    def related_block(service_url, related):
        items = f'<li><a href="{service_url}">תחום העיסוק: {names.get(service_url, "")}</a></li>' + ''.join(
            f'<li><a href="{u}">{b.art_title(u)}</a></li>' for u in related)
        return f'<nav class="related" aria-label="להמשך קריאה"><h2>להמשך קריאה</h2><ul>{items}</ul></nav>'

    def author_box():
        return ('<div class="author">' + PHOTO_SMALL + '<div><b>עו״ד אלון אלישע</b>'
                '<p>עורך דין אזרחי מסחרי בהרצליה. ממונה אנרגיה מוסמך (משרד האנרגיה, 2026) ומפתח AI (האוניברסיטה העברית, 2026). '
                'מלווה עסקים, גופים ציבוריים ולקוחות פרטיים.</p>'
                f'<a href="about.html">עוד עליי</a> · <a href="{b.LINKEDIN}" target="_blank" rel="noopener">לינקדאין</a></div></div>')

    def cta_band(text='צריכים עזרה עם המקרה שלכם? ספרו לי בקצרה מה קרה.'):
        return (f'<div class="cta-band"><p>{text}</p><div class="ctas">'
                f'<a class="btn btn-d" href="tel:{b.PHONE_T}">{b.ICON_PHONE}דברו איתי</a>'
                f'<a class="btn btn-s on-light" href="{b.WA}" target="_blank" rel="noopener">וואטסאפ</a></div></div>')

    def side_box(service_url):
        return ('<aside class="side" aria-label="מידע נוסף">'
                f'<div class="box"><h2>התחום</h2><ul><li><a href="{service_url}">{names.get(service_url, "")}</a></li></ul></div>'
                '<div class="box cta"><h2>שאלה על המקרה שלכם?</h2>'
                f'<a class="btn btn-p" href="tel:{b.PHONE_T}">{b.ICON_PHONE}{b.PHONE}</a>'
                f'<a class="btn btn-s" href="{b.WA}" target="_blank" rel="noopener">וואטסאפ</a></div></aside>')

    def build_legacy_article(slug, m):
        frag = open(os.path.join(LEG, slug + '.html'), encoding='utf-8').read()
        frag = re.sub(r'<!--.*?-->', '', frag, flags=re.S)
        faq = [(re.sub('<[^>]+>', '', q).strip(), re.sub(r'\s+', ' ', a).strip())
               for q, a in re.findall(r'<details>\s*<summary>(.*?)</summary>(.*?)</details>', frag, flags=re.S)]
        crumbs = [('index.html', 'דף הבית'), ('articles.html', 'מאמרים'), (m['url'], m['h1'])]
        graph = [b.OFFICE, b.PERSON, b.breadcrumbs_ld(crumbs),
                 {"@type": "Article", "headline": m['h1'], "description": m['description'], "inLanguage": "he",
                  "datePublished": m['published'], "dateModified": m['modified'], "author": {"@id": b.SITE + "/#alon"},
                  "publisher": {"@id": b.SITE + "/#office"}, "mainEntityOfPage": b.SITE + '/' + m['url'],
                  "image": b.SITE + "/img/share-image.jpg"}]
        if faq: graph.append(b.faq_ld(faq))
        meta = f'<p class="meta">עו״ד אלון אלישע · פורסם {b.fmt_date(m["published"])} · עודכן {b.fmt_date(m["modified"])}</p>'
        body = (b.head(m['title'], m['description'], m['url'], graph, og_type='article') + '<main id="main">' +
                b.page_hero(crumbs, m['h1'], '', ctas=False, meta=meta) +
                '<section><div class="wrap layout"><article class="prose legacy">' + frag + cta_band() +
                related_block(m['service_url'], m['related']) + author_box() +
                '<p class="note-box">המידע כללי ואינו מהווה ייעוץ משפטי.</p></article>' + side_box(m['service_url']) +
                '</div></section>' + b.contact_section(m['h1']) + '</main>' + b.FOOT)
        b.write(m['url'], body)

    def build_legacy_landing(slug, m):
        frag = open(os.path.join(LEG, slug + '.html'), encoding='utf-8').read()
        css = open(os.path.join(LEG, slug + '.css'), encoding='utf-8').read() + '\n' + PALETTE
        fix = os.path.join(LEG, slug + '.fix.css')
        if os.path.exists(fix): css += '\n' + open(fix, encoding='utf-8').read()
        js = open(os.path.join(LEG, slug + '.js.html'), encoding='utf-8').read()
        frag = re.sub(r'src="(?:\.\./myWebsite/)?externalContent/[^"]+\.(?:png|jpg|webp)"', 'src="img/alon-elisha-800.jpg"', frag)
        frag = frag.replace('<form class="landing-form"', '<form class="landing-form lead-form" data-form="' + b.esc(m['h1']) + '"')
        crumbs = [('index.html', 'דף הבית'), (m['url'], m['h1'] or m['title'])]
        graph = [b.OFFICE, b.PERSON, b.breadcrumbs_ld(crumbs)]
        body = (b.head(m['title'], m['description'], m['url'], graph, extra_head='<style>' + css + '</style>') +
                f'<main id="main" class="lg">\n{frag}\n</main>\n{js}\n' + b.FOOT)
        b.write(m['url'], body)

    return related_block, build_legacy_article, build_legacy_landing
