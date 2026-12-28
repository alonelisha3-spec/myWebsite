# -*- coding: utf-8 -*-
"""Static page generator for elisha-law.com (run from repo root: python .github/site/build.py).
Lives under .github so GitHub Pages does not publish it. Content is in content.py."""
import json, os, re, sys, html
sys.path.insert(0, os.path.dirname(__file__))
from content import SERVICES, ARTICLES, ABOUT, POLICIES, HOME_ARTICLES

SITE = 'https://elisha-law.com'
PHONE_T = '+972549260698'
PHONE = '054-9260698'
WA = 'https://wa.me/972549260698'
LINKEDIN = 'https://www.linkedin.com/in/alon-elisha-b019ba149/'
TODAY = '2026-12-28'

ICON_PHONE = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M22 16.9v3a2 2 0 0 1-2.2 2 19.8 19.8 0 0 1-8.6-3.1 19.5 19.5 0 0 1-6-6A19.8 19.8 0 0 1 2.1 4.2 2 2 0 0 1 4.1 2h3a2 2 0 0 1 2 1.7c.1.9.4 1.8.7 2.7a2 2 0 0 1-.5 2.1L8 9.8a16 16 0 0 0 6 6l1.3-1.3a2 2 0 0 1 2.1-.5c.9.3 1.8.6 2.7.7a2 2 0 0 1 1.7 2z"/></svg>'

OFFICE = {"@type": "LegalService", "@id": SITE + "/#office", "name": "משרד עורכי דין אלון אלישע",
          "url": SITE + "/", "telephone": "+972-54-926-0698", "email": "alonelisha3@gmail.com",
          "image": SITE + "/img/share-image.jpg",
          "address": {"@type": "PostalAddress", "addressLocality": "הרצליה", "addressCountry": "IL"},
          "areaServed": "IL", "founder": {"@id": SITE + "/#alon"}}
PERSON = {"@type": "Person", "@id": SITE + "/#alon", "name": "אלון אלישע", "jobTitle": "עורך דין",
          "image": SITE + "/img/alon-elisha-800.jpg", "worksFor": {"@id": SITE + "/#office"},
          "alumniOf": {"@type": "CollegeOrUniversity", "name": "המסלול האקדמי המכללה למנהל"},
          "sameAs": [LINKEDIN],
          "hasCredential": [
              {"@type": "EducationalOccupationalCredential", "name": "ממונה אנרגיה מוסמך, משרד האנרגיה", "dateCreated": "2026"},
              {"@type": "EducationalOccupationalCredential", "name": "תעודת מפתחי AI, האוניברסיטה העברית, 250 שעות אקדמיות", "dateCreated": "2026"},
              {"@type": "EducationalOccupationalCredential", "name": "הכשרה לעריכת ייפוי כוח מתמשך, האפוטרופוס הכללי", "dateCreated": "2025"},
              {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "LL.B.", "dateCreated": "2021"}]}

NAV = [('index.html#services', 'תחומי עיסוק'), ('legal-counsel.html', 'מחלקה משפטית חיצונית'),
       ('index.html#tools', 'כלים'), ('about.html', 'אודות'), ('articles.html', 'מאמרים'), ('contact.html', 'צור קשר')]


def esc(s): return html.escape(s, quote=True)


def breadcrumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + '/' + (u if u != 'index.html' else '')}
        for i, (u, n) in enumerate(items)]}


def head(title, desc, path, graph, og_type='website', robots=None, extra_head=''):
    cur = lambda u: ' aria-current="page"' if u == path else ''
    nav_items = ''.join(f'<li><a href="{u}"{cur(u)}>{t}</a></li>' for u, t in NAV)
    menu_items = ''.join(f'<li><a href="{u}"{cur(u)}>{t}</a></li>' for u, t in [('index.html', 'דף הבית')] + NAV + [('landing-privacy.html', 'בדיקת פרטיות'), ('landing-tzavaah.html', 'צוואה דיגיטלית'), ('landing-yipui-koach.html', 'ייפוי כוח מתמשך')])
    canon = SITE + '/' + ('' if path == 'index.html' else path)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
  <meta charset="UTF-8">
  <meta name="viewport" content="width=device-width, initial-scale=1">
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}">
  {'<meta name="robots" content="' + robots + '">' if robots else ''}
  <link rel="canonical" href="{canon}">
  <meta property="og:type" content="{og_type}">
  <meta property="og:locale" content="he_IL">
  <meta property="og:site_name" content="עו״ד אלון אלישע">
  <meta property="og:title" content="{esc(title)}">
  <meta property="og:description" content="{esc(desc)}">
  <meta property="og:url" content="{canon}">
  <meta property="og:image" content="{SITE}/img/share-image.jpg">
  <meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
  <meta name="twitter:card" content="summary_large_image">
  <link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='6' fill='%23070D1F'/%3E%3Ctext x='16' y='23' font-size='18' text-anchor='middle' fill='%23E2A43B' font-family='Arial' font-weight='900'%3E%D7%90%3C/text%3E%3C/svg%3E">
  <link rel="preconnect" href="https://fonts.googleapis.com">
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
  <link href="https://fonts.googleapis.com/css2?family=Heebo:wght@400;500;700;800;900&family=David+Libre:wght@400;500&display=swap" rel="stylesheet">
  <link rel="stylesheet" href="site.css">
  {extra_head}
  <script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">דילוג לתוכן</a>
<header class="top">
  <div class="wrap">
    <a class="brand" href="index.html">עו״ד אלון אלישע<span class="long"><span>.</span> משרד עורכי דין</span></a>
    <nav class="main-nav" aria-label="ראשי"><ul>
      {nav_items}
    </ul></nav>
    <a class="tel" href="tel:{PHONE_T}">{PHONE}</a>
    <button class="menu-btn" type="button" aria-expanded="false" aria-controls="site-menu" aria-label="תפריט"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>תפריט</button>
  </div>
</header>
<div class="menu" id="site-menu" hidden>
  <div class="menu-scrim" data-close></div>
  <div class="menu-panel" role="dialog" aria-modal="true" aria-label="תפריט">
    <div class="menu-head"><span class="brand">עו״ד אלון אלישע</span><button class="menu-close" type="button" data-close aria-label="סגירת התפריט">✕</button></div>
    <ul>
      {menu_items}
    </ul>
    <div class="menu-ctas">
      <a class="btn btn-p" href="tel:{PHONE_T}">{ICON_PHONE}{PHONE}</a>
      <a class="btn btn-s" href="{WA}" target="_blank" rel="noopener">וואטסאפ</a>
    </div>
  </div>
</div>
'''


FOOT = f'''
<footer>
  <div class="wrap">
    <span>© 2026 משרד עורכי דין אלון אלישע · מ.ר. 97788 · הרצליה · <a href="tel:{PHONE_T}">{PHONE}</a></span>
    <nav aria-label="משני">
      <a href="{LINKEDIN}" target="_blank" rel="noopener">לינקדאין</a>
      <a href="https://www.facebook.com/profile.php?id=61579276704370" target="_blank" rel="noopener">פייסבוק</a>
      <a href="https://www.instagram.com/alon_elisha/" target="_blank" rel="noopener">אינסטגרם</a>
      <a href="privacy-policy.html">מדיניות פרטיות</a>
      <a href="terms.html">תנאי שימוש</a>
      <a href="accessibility.html">הצהרת נגישות</a>
      <a href="#" data-cookie-settings>הגדרות עוגיות</a>
    </nav>
  </div>
</footer>
<div class="bar" aria-label="יצירת קשר מהירה">
  <a class="c" href="tel:{PHONE_T}">{ICON_PHONE}התקשרו</a>
  <a class="w" href="{WA}" target="_blank" rel="noopener">וואטסאפ</a>
</div>
<script src="site.js" defer></script>
<script src="consent.js" data-ga defer></script>
</body>
</html>
'''


def contact_section(subject, heading='ספרו לי מה קרה.', lead='אפשר להתקשר, לשלוח הודעה או להשאיר פרטים. אחזור אליכם.', h='h2'):
    return f'''
  <section class="contact" id="contact" aria-labelledby="ct-h">
    <div class="wrap">
      <div>
        <span class="eyebrow">צור קשר</span>
        <{h} id="ct-h" class="h2">{heading}</{h}>
        <p class="lead">{lead}</p>
        <div class="ways">
          <a href="tel:{PHONE_T}">{ICON_PHONE}{PHONE}</a>
          <a href="{WA}" target="_blank" rel="noopener">וואטסאפ</a>
          <a href="mailto:alonelisha3@gmail.com">alonelisha3@gmail.com</a>
        </div>
        <p style="margin-top:18px;color:var(--muted)">משרד עורכי דין אלון אלישע · הרצליה</p>
        <button class="map-btn" type="button" data-map>הצגת מפה (Google Maps)</button>
        <div class="map"></div>
      </div>
      <form class="lead-form" novalidate data-form="{esc(subject)}">
        <label for="f-name">שם</label>
        <input id="f-name" name="name" autocomplete="name" required>
        <label for="f-phone">טלפון</label>
        <input id="f-phone" name="phone" type="tel" autocomplete="tel" inputmode="tel" required>
        <label for="f-msg">מה קרה? (לא חובה)</label>
        <textarea id="f-msg" name="message"></textarea>
        <label class="agree"><input type="checkbox" name="consent" required> <span>אני מסכים/ה שהפרטים ישמשו רק כדי לחזור אליי, לפי <a href="privacy-policy.html">מדיניות הפרטיות</a>.</span></label>
        <input type="hidden" name="_subject" value="פנייה מהאתר: {esc(subject)}">
        <input type="hidden" name="page" value="">
        <button class="btn btn-d" type="submit" style="width:100%;margin-top:8px">שליחה</button>
        <p class="form-msg" role="status" aria-live="polite"></p>
      </form>
    </div>
  </section>'''


def faq_html(faq):
    return ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in faq)


def faq_ld(faq):
    strip = lambda s: re.sub('<[^>]+>', '', s)
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q),
            "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]}


def page_hero(crumbs, h1, sub, ctas=True, meta=''):
    c = ' / '.join(f'<a href="{u}">{n}</a>' for u, n in crumbs[:-1]) + f' / <span aria-current="page">{crumbs[-1][1]}</span>'
    buttons = f'''<div class="ctas"><a class="btn btn-p" href="tel:{PHONE_T}">{ICON_PHONE}דברו איתי</a>
        <a class="btn btn-s" href="{WA}" target="_blank" rel="noopener">שלחו הודעה בוואטסאפ</a></div>''' if ctas else ''
    return f'''
  <section class="page-hero">
    <div class="wrap">
      <nav class="crumbs" aria-label="פירורי לחם">{c}</nav>
      <h1>{h1}</h1>
      {f'<p class="sub">{sub}</p>' if sub else ''}
      {meta}
      {buttons}
    </div>
  </section>'''


def write(path, s):
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)
    print('wrote', path)


ART_BY_URL = {a['url']: a for a in ARTICLES}
EXISTING_ARTICLES = {
    'article-privacy-amendment13.html': ('תיקון 13 לחוק הגנת הפרטיות: מדריך לבעלי עסקים', 'פרטיות'),
    'article-dpo-obligation.html': ('חובת מינוי ממונה הגנת פרטיות: מי חייב', 'פרטיות'),
    'article-cookie-banner.html': ('באנר עוגיות לאתר', 'פרטיות'),
    'article-tzavaah.html': ('כתיבת צוואה בישראל: לפני שמתחילים', 'צוואות'),
    'article-tzavaah-digital.html': ('צוואה דיגיטלית: הכלי', 'צוואות'),
    'article-will-tool-flow.html': ('איך עובד הכלי לצוואה דיגיטלית', 'צוואות'),
}


def art_title(u):
    if u in ART_BY_URL: return ART_BY_URL[u]['h1']
    return EXISTING_ARTICLES[u][0]


# ---------------- service pages ----------------
def build_service(s):
    crumbs = [('index.html', 'דף הבית'), ('index.html#services', 'תחומי עיסוק'), (s['url'], s['name'])]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs), faq_ld(s['faq']),
             {"@type": "Service", "name": s['name'], "serviceType": s['name'], "provider": {"@id": SITE + "/#office"},
              "areaServed": "IL", "description": s['desc']}]
    steps = ''.join(f'<li><b>{t}</b><br>{d}</li>' for t, d in s['process'])
    docs = ''.join(f'<li>{d}</li>' for d in s['documents'])
    does = ''.join(f'<li>{d}</li>' for d in s['what'])
    related = ''.join(f'<li><a href="{u}">{art_title(u)}</a></li>' for u in s.get('articles', []))
    others = ''.join(f'<li><a href="{o["url"]}">{o["name"]}</a></li>' for o in SERVICES if o['url'] != s['url'])[:2000]
    body = head(s['title'], s['desc'], s['url'], graph) + '<main id="main">' + page_hero(crumbs, s['h1'], s['tagline']) + f'''
  <section>
    <div class="wrap layout">
      <article class="prose">
        <p class="answer">{s['answer']}</p>
        <h2>{s['problem_h']}</h2>
        {''.join(f'<p>{p}</p>' for p in s['problem'])}
        <h2>מה אני עושה</h2>
        <ul>{does}</ul>
        {('<p>' + s['why'] + '</p>') if s.get('why') else ''}
        {''.join(f'<h2 id="{i}">{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) for i, h, ps in s.get('sections', []))}
        <h2>איך התהליך עובד</h2>
        <ol class="steps">{steps}</ol>
        <h2>מה להכין לפגישה הראשונה</h2>
        <ul class="docs-list">{docs}</ul>
        <h2>שאלות שאני שומע</h2>
        <div class="faq">{faq_html(s['faq'])}</div>
        <p class="note-box">המידע בדף כללי ואינו מהווה ייעוץ משפטי.</p>
      </article>
      <aside class="side" aria-label="מידע נוסף">
        <div class="box cta"><h2>רוצים לבדוק את המקרה שלכם?</h2><p style="font-size:15px;color:#d6d0b4">שיחה קצרה, ואומר לכם מה הצעד הבא.</p>
          <a class="btn btn-p" href="tel:{PHONE_T}">{ICON_PHONE}{PHONE}</a>
          <a class="btn btn-s" href="{WA}" target="_blank" rel="noopener">וואטסאפ</a></div>
        {f'<div class="box"><h2>מאמרים קשורים</h2><ul>{related}</ul></div>' if related else ''}
        <div class="box"><h2>תחומים נוספים</h2><ul>{others}</ul></div>
      </aside>
    </div>
  </section>''' + contact_section(s['name']) + '</main>' + FOOT
    write(s['url'], body)


# ---------------- articles ----------------
def md_inline(t):
    t = esc(t)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)


def md_to_html(md):
    out, toc, lst, para = [], [], None, []
    def flush():
        nonlocal lst, para
        if para: out.append('<p>' + md_inline(' '.join(para)) + '</p>'); para = []
        if lst: out.append(f'<{lst[0]}>' + ''.join(f'<li>{md_inline(x)}</li>' for x in lst[1]) + f'</{lst[0]}>'); lst = None
    for line in md.split('\n'):
        l = line.rstrip()
        if not l.strip(): flush(); continue
        if l.startswith('### '):
            flush(); txt = l[4:].strip(); i = len(toc) + 1; toc.append(txt)
            out.append(f'<h2 id="s{i}">{md_inline(txt)}</h2>'); continue
        m = re.match(r'^(\d+)\. (.*)', l)
        if l.startswith('- ') or m:
            if para: flush()
            kind = 'ol' if m else 'ul'
            if not lst or lst[0] != kind: flush(); lst = (kind, [])
            lst[1].append(m.group(2) if m else l[2:]); continue
        if lst: flush()
        para.append(l.strip())
    flush()
    return '\n        '.join(out), toc


def split_faq_and_cta(md):
    """Articles end with '### שאלות נפוצות', Q/A pairs, a bold CTA line, and the disclaimer."""
    parts = md.split('### שאלות נפוצות')
    main = parts[0]
    rest = parts[1] if len(parts) > 1 else ''
    faq, cta, disclaimer = [], '', ''
    lines = [l.strip() for l in rest.strip().split('\n')]
    i = 0
    while i < len(lines):
        l = lines[i]
        if not l: i += 1; continue
        m = re.match(r'^\*\*(.+?)\*\*\s*(.*)$', l)
        if m and m.group(2):            # bold question + text on same line = CTA
            cta = (m.group(1), m.group(2)); i += 1; continue
        if m:
            q = m.group(1); a = lines[i + 1] if i + 1 < len(lines) else ''
            faq.append((esc(q), md_inline(a))); i += 2; continue
        if 'אינו מהווה ייעוץ משפטי' in l: disclaimer = l
        i += 1
    return main, faq, cta, disclaimer


def build_article(a):
    import legacy_pages
    REL = legacy_pages.make(sys.modules[__name__])[0]; NEW_REL = legacy_pages.NEW_RELATED
    main_md, faq, cta, disclaimer = split_faq_and_cta(a['md'])
    # first paragraph = direct answer
    paras = main_md.strip().split('\n\n')
    answer, rest = paras[0].strip(), '\n\n'.join(paras[1:])
    body_html, toc = md_to_html(rest)
    if faq: toc.append('שאלות נפוצות')
    svc = next((s for s in SERVICES if s['url'] == a['service_url']), None)
    crumbs = [('index.html', 'דף הבית'), ('articles.html', 'מאמרים'), (a['url'], a['h1'])]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs),
             {"@type": "Article", "headline": a['h1'], "description": a['description'], "inLanguage": "he",
              "datePublished": a['published'], "dateModified": a['modified'],
              "author": {"@id": SITE + "/#alon"}, "publisher": {"@id": SITE + "/#office"},
              "mainEntityOfPage": SITE + '/' + a['url'], "image": SITE + "/img/share-image.jpg"}]
    if faq: graph.append(faq_ld(faq))
    meta = f'<p class="meta">עו״ד אלון אلישע · פורסם {fmt_date(a["published"])} · עודכן {fmt_date(a["modified"])}</p>'.replace('אلישע', 'אלישע')
    toc_html = '<nav class="toc" aria-label="תוכן העניינים"><b>בכתבה</b><ol>' + ''.join(
        f'<li><a href="#s{i + 1}">{esc(t)}</a></li>' for i, t in enumerate(toc)) + '</ol></nav>'
    faq_block = f'<h2 id="s{len(toc)}">שאלות נפוצות</h2><div class="faq">{faq_html(faq)}</div>' if faq else ''
    cta_block = f'''<div class="cta-band"><p>{esc(cta[0])} {esc(cta[1])}</p><div class="ctas">
          <a class="btn btn-d" href="tel:{PHONE_T}">{ICON_PHONE}דברו איתי</a>
          <a class="btn btn-s on-light" href="{WA}" target="_blank" rel="noopener">וואטסאפ</a></div></div>''' if cta else ''
    body = head(a['title'], a['description'], a['url'], graph, og_type='article') + '<main id="main">' + \
        page_hero(crumbs, a['h1'], '', ctas=False, meta=meta) + f'''
  <section>
    <div class="wrap layout">
      <article class="prose">
        <p class="answer">{md_inline(answer)}</p>
        {toc_html}
        {body_html}
        {faq_block}
        {cta_block}
        {REL(a['service_url'], NEW_REL[a['url']])}
        <div class="author">
          <picture><source type="image/webp" srcset="img/alon-elisha-480.webp"><img src="img/alon-elisha-480.jpg" width="84" height="84" alt="עו״ד אלון אלישע" loading="lazy"></picture>
          <div><b>עו״ד אלון אלישע</b>
            <p>עורך דין אזרחי מסחרי בהרצליה. ממונה אנרגיה מוסמך (משרד האנרגיה, 2026) ומפתח AI (האוניברסיטה העברית, 2026). מלווה עסקים, גופים ציבוריים ולקוחות פרטיים.</p>
            <a href="about.html">עוד עליי</a> · <a href="{LINKEDIN}" target="_blank" rel="noopener">לינקדאין</a></div>
        </div>
        <p class="note-box">{esc(disclaimer or 'המידע כללי ואינו מהווה ייעוץ משפטי.')}</p>
      </article>
      <aside class="side" aria-label="מידע נוסף">
        {f'<div class="box"><h2>התחום</h2><ul><li><a href="{svc["url"]}">{svc["name"]}</a></li></ul></div>' if svc else ''}
        <div class="box cta"><h2>שאלה על המקרה שלכם?</h2>
          <a class="btn btn-p" href="tel:{PHONE_T}">{ICON_PHONE}{PHONE}</a>
          <a class="btn btn-s" href="{WA}" target="_blank" rel="noopener">וואטסאפ</a></div>
      </aside>
    </div>
  </section>''' + contact_section(a['h1']) + '</main>' + FOOT
    write(a['url'], body)


MONTHS = ['ינואר', 'פברואר', 'מרץ', 'אפריל', 'מאי', 'יוני', 'יולי', 'אוגוסט', 'ספטמבר', 'אוקטובר', 'נובמבר', 'דצמבר']
def fmt_date(d):
    y, m, dd = d.split('-'); return f'{int(dd)} ב{MONTHS[int(m) - 1]} {y}'


# ---------------- articles index ----------------
def build_articles_index():
    crumbs = [('index.html', 'דף הבית'), ('articles.html', 'מאמרים')]
    cards = ''
    for u, cat, desc in HOME_ARTICLES:
        cards += f'<a class="art" href="{u}"><small>{cat}</small><h3>{art_title(u)}</h3><p>{desc}</p></a>'
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs)]
    body = head('מאמרים | עו״ד אלון אלישע', 'מאמרים מעשיים על חוזים, מכרזים, אנרגיה סולארית, פרטיות וצוואות, מאת עו״ד אלון אלישע.', 'articles.html', graph) + \
        '<main id="main">' + page_hero(crumbs, 'מאמרים', 'מה כדאי לדעת לפני שחותמים, מגישים או מחליטים.', ctas=False) + \
        f'<section><div class="wrap"><div class="arts">{cards}</div></div></section>' + contact_section('מאמרים') + '</main>' + FOOT
    write('articles.html', body)


# ---------------- about ----------------
def build_about():
    crumbs = [('index.html', 'דף הבית'), ('about.html', 'אודות')]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs), {"@type": "AboutPage", "mainEntity": {"@id": SITE + "/#alon"}}]
    facts = ''.join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in ABOUT['creds'])
    body = head(ABOUT['title'], ABOUT['desc'], 'about.html', graph) + '<main id="main">' + \
        page_hero(crumbs, ABOUT['h1'], ABOUT['sub']) + f'''
  <section class="about">
    <div class="wrap">
      <div class="photo"><picture><source type="image/webp" srcset="img/alon-elisha-480.webp 480w, img/alon-elisha-800.webp 800w" sizes="(max-width:960px) 360px, 40vw"><img src="img/alon-elisha-800.jpg" width="800" height="800" alt="עו״ד אלון אלישע"></picture></div>
      <div class="prose">
        {''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) for h, ps in ABOUT['story'])}
        <h2>תעודות והכשרות</h2>
        <div class="facts">{facts}</div>
        <p style="margin-top:20px"><a href="{LINKEDIN}" target="_blank" rel="noopener">הפרופיל שלי בלינקדאין</a></p>
      </div>
    </div>
  </section>''' + contact_section('אודות') + '</main>' + FOOT
    write('about.html', body)


# ---------------- contact ----------------
def build_contact():
    crumbs = [('index.html', 'דף הבית'), ('contact.html', 'צור קשר')]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs), {"@type": "ContactPage", "about": {"@id": SITE + "/#office"}}]
    body = head('צור קשר | עו״ד אלון אלישע, הרצליה', 'טלפון, וואטסאפ וטופס פנייה למשרד עורכי דין אלון אלישע בהרצליה.', 'contact.html', graph) + \
        '<main id="main">' + page_hero(crumbs, 'צור קשר', 'טלפון, וואטסאפ או טופס. ספרו לי בקצרה מה קרה, ואחזור אליכם.') + \
        contact_section('צור קשר', heading='איך מגיעים אליי', h='h2') + '</main>' + FOOT
    write('contact.html', body)


# ---------------- policies ----------------
def build_policy(p):
    crumbs = [('index.html', 'דף הבית'), (p['url'], p['h1'])]
    body = head(p['title'], p['desc'], p['url'], [OFFICE, breadcrumbs_ld(crumbs)]) + '<main id="main">' + \
        page_hero(crumbs, p['h1'], p.get('sub', ''), ctas=False) + \
        f'<section><div class="wrap"><article class="prose">{p["html"]}</article></div></section></main>' + FOOT
    write(p['url'], body)


# ---------------- home ----------------
def build_home():
    src = open(os.path.join(os.path.dirname(__file__), 'home-source.html'), encoding='utf-8').read()
    main = re.search(r'<main id="main">([\s\S]*?)</main>', src).group(1)
    script = re.search(r'<script>\s*// the four readings([\s\S]*?)\}\)\(\);', src).group(0) + '\n</script>'
    # services + footer links -> real pages
    repl = {
        '<a class="row" href="#eld"><b>ייעוץ משפטי שוטף': '<a class="row" href="legal-counsel.html"><b>ייעוץ משפטי שוטף',
        '<a class="row" href="#contact"><b>ליטיגציה': '<a class="row" href="litigation.html"><b>ליטיגציה',
        '<a class="row" href="#contact"><b>גבייה': '<a class="row" href="debt-collection.html"><b>גבייה',
        '<a class="row" href="#contact"><b>חוזים': '<a class="row" href="contracts.html"><b>חוזים',
        '<a class="row" href="#contact"><b>אנרגיה מתחדשת': '<a class="row" href="energy.html"><b>אנרגיה מתחדשת',
        '<a class="row" href="#contact"><b>מכרזים': '<a class="row" href="tenders.html"><b>מכרזים',
        '<a class="row" href="#contact"><b>פרויקטי אנרגיה ברשויות': '<a class="row" href="energy.html#public"><b>פרויקטי אנרגיה ברשויות',
        '<a class="row" href="#contact"><b>ממונה הגנת פרטיות חיצוני': '<a class="row" href="landing-privacy.html"><b>ממונה הגנת פרטיות חיצוני',
        '<a class="row" href="#contact"><b>ניהול נכסים': '<a class="row" href="property-management.html"><b>ניהול נכסים',
        '<a class="row" href="#contact"><b>סכסוך עם קבלן סולארי': '<a class="row" href="energy.html#disputes"><b>סכסוך עם קבלן סולארי',
        '<div class="ctas" style="margin-top:26px"><a class="btn btn-p" href="#contact">בואו נבדוק אם זה מתאים</a></div>':
            '<div class="ctas" style="margin-top:26px"><a class="btn btn-p" href="legal-counsel.html">איך זה עובד</a><a class="btn btn-s" href="#contact">בואו נבדוק אם זה מתאים</a></div>',
    }
    for a, b in repl.items():
        assert a in main, a
        main = main.replace(a, b)
    # articles block -> latest 3 incl. the new ones
    cards = ''.join(f'<a class="art" href="{u}"><small>{c}</small><h3>{art_title(u)}</h3><p>{d}</p></a>' for u, c, d in HOME_ARTICLES[:3])
    main = re.sub(r'<div class="arts">[\s\S]*?</div>\s*</div>\s*</section>',
                  f'<div class="arts">{cards}</div>\n      <p style="margin-top:22px"><a class="btn btn-d" href="articles.html">כל המאמרים</a></p>\n    </div>\n  </section>', main, count=1)
    # contact section -> shared component
    main = re.sub(r'<section class="contact" id="contact"[\s\S]*?</section>', contact_section('דף הבית'), main, count=1)
    faq = re.findall(r'<details><summary>(.*?)</summary><p>(.*?)</p></details>', main)
    graph = [OFFICE, PERSON, {"@type": "WebSite", "url": SITE + "/", "name": "עו״ד אלון אלישע", "inLanguage": "he"}, faq_ld(faq)]
    body = head('עורך דין אזרחי מסחרי בהרצליה | עו״ד אלון אלישע',
                'עו״ד אלון אלישע, הרצליה. ליטיגציה, חוזים, מכרזים, גבייה, אנרגיה ופרטיות. עורך דין, ממונה אנרגיה מוסמך ומפתח כלים משפטיים.',
                'index.html', graph) + '<main id="main">' + main + '</main>' + FOOT.replace('<script src="site.js" defer></script>', script + '\n<script src="site.js" defer></script>')
    write('index.html', body)


if __name__ == '__main__':
    for s in SERVICES: build_service(s)
    for a in ARTICLES: build_article(a)
    build_articles_index(); build_about(); build_contact()
    for p in POLICIES: build_policy(p)
    build_home()
    import legacy_pages
    _, bla, bll = legacy_pages.make(sys.modules[__name__])
    for slug, m in legacy_pages.load_meta().items():
        (bla if m['kind'] == 'article' else bll)(slug, m)
