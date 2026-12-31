# -*- coding: utf-8 -*-
"""Static page generator for elisha-law.com (run from repo root: python .github/site/build.py).
Lives under .github so GitHub Pages does not publish it.
Design: the approved files in .github/site/design (29.12.2026). Do not restyle them.
Content: content.py (services, articles, about, policies), landings.py, legacy/ (older articles, privacy tool)."""
import json, os, re, sys, html, shutil
from urllib.parse import quote
HERE = os.path.dirname(__file__)
sys.path.insert(0, HERE)
from content import SERVICES, ARTICLES, ABOUT, POLICIES, HOME_ARTICLES, PRACTICE
from landings import LANDINGS, WILL_DISCLAIMER

SITE = 'https://elisha-law.com'
PHONE_T = '+972549260698'
PHONE = '054-9260698'
WA = 'https://wa.me/972549260698'
MAIL = 'alonelisha3@gmail.com'
LINKEDIN = 'https://www.linkedin.com/in/alon-elisha-b019ba149/'
FACEBOOK = 'https://www.facebook.com/profile.php?id=61579276704370'
INSTAGRAM = 'https://www.instagram.com/alon_elisha/'
TODAY = '2026-12-29'
LEG = os.path.join(HERE, 'legacy')

OFFICE = {"@type": "LegalService", "@id": SITE + "/#office", "name": "משרד עורכי דין אלון אלישע",
          "url": SITE + "/", "telephone": "+972-54-926-0698", "email": MAIL,
          "image": SITE + "/img/share-image.jpg",
          "address": {"@type": "PostalAddress", "addressLocality": "הרצליה", "addressCountry": "IL"},
          "areaServed": "IL", "founder": {"@id": SITE + "/#alon"}}
PERSON = {"@type": "Person", "@id": SITE + "/#alon", "name": "אלון אלישע", "jobTitle": "עורך דין",
          "image": SITE + "/img/alon-elisha-800.jpg", "worksFor": {"@id": SITE + "/#office"},
          "alumniOf": {"@type": "CollegeOrUniversity", "name": "המסלול האקדמי המכללה למנהל"},
          "sameAs": [LINKEDIN, FACEBOOK, INSTAGRAM],
          "hasCredential": [
              {"@type": "EducationalOccupationalCredential", "name": "ממונה אנרגיה מוסמך, משרד האנרגיה", "dateCreated": "2026"},
              {"@type": "EducationalOccupationalCredential", "name": "תעודת מפתחי AI, האוניברסיטה העברית, 250 שעות אקדמיות", "dateCreated": "2026"},
              {"@type": "EducationalOccupationalCredential", "name": "הכשרה לעריכת ייפוי כוח מתמשך, האפוטרופוס הכללי", "dateCreated": "2025"},
              {"@type": "EducationalOccupationalCredential", "credentialCategory": "degree", "name": "LL.B.", "dateCreated": "2021"}]}

LOGO_SVG = ('<svg viewBox="146 14 240 242" aria-hidden="true"><path d="M203 173 266 40l63 133h-74v57h74M255 116h74" fill="none" '
            'stroke="currentColor" stroke-width="7" stroke-linecap="round" stroke-linejoin="round"/></svg>')
MARK = f'<a class="mark" href="index.html" aria-label="אלון אלישע משרד עורכי דין, לדף הבית">{LOGO_SVG}ELISHA-LAW</a>'
A11Y_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><circle cx="12" cy="4" r="2" fill="currentColor"/>'
            '<path d="M5 8.5 12 10l7-1.5M12 10v5m0 0-3 6m3-6 3 6" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')
WA_SVG = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path fill="#0d1b2e" d="M12 2a10 10 0 0 0-8.6 15L2 22l5.200-1.400A10 10 0 1 0 12 2Zm0 18.200a8.200 8.200 0 0 1-4.200-1.200l-.300-.200-3.100.800.800-3-.200-.300A8.200 8.200 0 1 1 12 20.200Zm4.500-6.100c-.200-.100-1.500-.700-1.700-.800s-.400-.100-.600.100-.600.800-.800 1-.300.200-.500.100a6.700 6.700 0 0 1-3.300-2.900c-.300-.400.200-.400.700-1.300a.500.500 0 0 0 0-.400l-.800-1.800c-.200-.500-.400-.400-.600-.400h-.500a1 1 0 0 0-.700.300 2.900 2.900 0 0 0-.900 2.200 5.100 5.100 0 0 0 1.100 2.700 11.600 11.600 0 0 0 4.400 3.900c1.700.700 2.300.800 3.100.600a2.600 2.600 0 0 0 1.700-1.200 2.100 2.100 0 0 0 .100-1.200c0-.100-.200-.200-.600-.900Z"/></svg>')

SVC_BY_URL = {s['url']: s for s in SERVICES}
SUB_PAGES = {'external-dpo.html'}
PRACTICE_NAME = dict(PRACTICE)


def esc(s): return html.escape(s, quote=True)
def strip(s): return re.sub(r'<!--.*?-->', '', re.sub('<[^>]+>', '', s), flags=re.S).strip()
def wa(text=None): return WA + ('?text=' + quote(text) if text else '')
def fill(s): return s.replace('{PHONE_T}', PHONE_T).replace('{WA}', WA)


def breadcrumbs_ld(items):
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i + 1, "name": n, "item": SITE + '/' + (u if u != 'index.html' else '')}
        for i, (u, n) in enumerate(items)]}


def faq_ld(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": strip(q),
            "acceptedAnswer": {"@type": "Answer", "text": strip(a)}} for q, a in faq]}


# ------------------------------------------------------------------ shared parts
def head(title, desc, path, graph, og_type='website', robots=None, base=None, preload=''):
    canon = SITE + '/' + ('' if path == 'index.html' else path)
    ld = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False)
    return f'''<!DOCTYPE html>
<html lang="he" dir="rtl">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
{f'<base href="{base}">' if base else ''}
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
<meta name="theme-color" content="#0d1b2e">
<link rel="icon" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%230d1b2e'/%3E%3Cpath d='M9 22 16 7l7 15h-8v5h8M14.5 15H23' fill='none' stroke='%23c8a84b' stroke-width='1.8' stroke-linecap='round' stroke-linejoin='round'/%3E%3C/svg%3E">
<link rel="preload" href="fonts/heebo-hebrew-400-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="fonts/heebo-hebrew-800-normal.woff2" as="font" type="font/woff2" crossorigin>
{preload}
<link rel="stylesheet" href="site.css">
<script type="application/ld+json">{ld}</script>
</head>
<body>
'''


def header(cur=None, home=False):
    """cur: which menu item is current ('practice', 'order', 'tools', 'privacy', 'contact')."""
    p = '' if home else 'index.html'
    def a(key, href, text, cls=''):
        c = f' class="{cls}"' if cls else ''
        ac = ' aria-current="page"' if (key == cur and not href.startswith(('#', 'index.html#'))) else (' aria-current="true"' if key == cur else '')
        return f'<a{c} href="{href}"{ac}>{text}</a>'
    nav = (a('practice', p + '#practice', 'תחומי עיסוק') + a('counsel', p + '#counsel', 'לעסקים') + a('beyond', p + '#beyond', 'על המשרד') +
           a('order', p + '#order', 'עושים סדר') + a('contact', p + '#contact', 'צור קשר') +
           a('tools', p + '#tools', 'צוואה בדיגיטל', 'bx') + a('privacy', 'landing-privacy.html', 'הגנת פרטיות', 'bx') +
           f'<a href="tel:{PHONE_T}" dir="ltr">{PHONE}</a>')
    return (f'<a class="skip" href="#main">דילוג לתוכן</a>\n<header><div>{MARK}'
            f'<button class="a11y-btn" type="button" aria-expanded="false" aria-controls="a11y" aria-label="כלי נגישות">{A11Y_SVG}</button>'
            f'<button class="burger" id="burger" type="button" aria-expanded="false" aria-controls="nav">תפריט</button>'
            f'<nav id="nav" aria-label="ראשי">{nav}</nav></div></header>\n')


def footer(track='data-ga', scripts=''):
    col1 = ''.join(f'<a href="{u}">{n}</a>' for u, n in PRACTICE[:5])
    col2 = ''.join(f'<a href="{u}">{n}</a>' for u, n in PRACTICE[5:])
    return f'''
<footer>{MARK}<div><h3>תחומי עיסוק</h3>{col1}</div><div><h3>תחומים נוספים</h3>{col2}</div><div><h3>יצירת קשר</h3><a href="tel:{PHONE_T}" dir="ltr" style="text-align:right">{PHONE}</a><a href="mailto:{MAIL}">{MAIL}</a><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a href="{FACEBOOK}" target="_blank" rel="noopener">Facebook</a><a href="{INSTAGRAM}" target="_blank" rel="noopener">Instagram</a><a href="articles.html">כל המאמרים</a><a href="privacy-policy.html">מדיניות פרטיות</a><a href="terms.html">תנאי שימוש</a><a href="accessibility.html">הצהרת נגישות</a><button class="lnk" type="button" data-cookie-settings>הגדרות עוגיות</button></div><p>© 2026 משרד עורכי דין אלון אלישע, הרצליה. מ.ר. 97788. כל הזכויות שמורות.</p><p class="legal">האתר והכלים הדיגיטליים מספקים מידע כללי והערכות ראשוניות בלבד. אין מדובר בייעוץ משפטי, ואין בתכני האתר כדי ליצור יחסי עורך דין-לקוח. השימוש באתר אינו מחליף פגישת ייעוץ אישית עם עורך דין. כל הסתמכות על תוצאות הכלים נעשית באחריות המשתמש בלבד.</p></footer>
<a class="fw" href="{WA}" aria-label="שליחת הודעה בוואטסאפ">{WA_SVG}</a><div class="bar"><a href="tel:{PHONE_T}">להתקשר</a><a href="{WA}">וואטסאפ</a></div>
<div class="a11y" id="a11y" role="dialog" aria-label="כלי נגישות" hidden><h2>נגישות</h2><button type="button" data-a11y="fs+">הגדלת טקסט</button><button type="button" data-a11y="fs-">הקטנת טקסט</button><button type="button" data-a11y="hc" aria-pressed="false">ניגודיות גבוהה</button><button type="button" data-a11y="gs" aria-pressed="false">גווני אפור</button><button type="button" data-a11y="ul" aria-pressed="false">הדגשת קישורים</button><button type="button" data-a11y="reset">איפוס</button><a href="accessibility.html">הצהרת נגישות</a></div>
{scripts}<script src="site.js" defer></script>
<script src="consent.js" {track} defer></script>
</body>
</html>
'''


def lead_form(subject, full=True, btn='שליחה'):
    """full: name, phone, message, required consent, optional updates. Short: name, phone, consent (hero style)."""
    consent = ('<label><input type="checkbox" name="consent" value="כן" required><span>אני מסכים/ה לשמירת הפרטים לצורך חזרה אליי בלבד, '
               'בהתאם ל<a href="privacy-policy.html">מדיניות הפרטיות</a>.</span></label>')
    hidden = (f'<input type="hidden" name="_subject" value="פנייה מהאתר: {esc(subject)}"><input type="hidden" name="page" value="">')
    if not full:
        return (f'<form class="lead-form" data-form="{esc(subject)}" novalidate><input name="name" placeholder="שם מלא" aria-label="שם מלא" autocomplete="name" required>'
                f'<input name="phone" type="tel" placeholder="נייד" aria-label="נייד" autocomplete="tel" inputmode="tel" required>'
                f'<button class="btn" type="submit">{btn}</button>{consent}{hidden}<p role="status" aria-live="polite"></p></form>')
    return (f'<form class="lead-form full" data-form="{esc(subject)}" novalidate><input name="name" placeholder="שם מלא" aria-label="שם מלא" autocomplete="name" required>'
            f'<input name="phone" type="tel" placeholder="נייד" aria-label="נייד" autocomplete="tel" inputmode="tel" required>'
            f'<textarea name="message" rows="4" placeholder="במה מדובר?" aria-label="במה מדובר? (לא חובה)"></textarea>{consent}'
            f'<label><input type="checkbox" name="updates" value="כן"><span>אני מסכים/ה לקבל עדכונים, תוכן מקצועי והצעות שירות מהמשרד. (רשות)</span></label>'
            f'{hidden}<button class="btn" type="submit">{btn}</button><p role="status" aria-live="polite"></p></form>')


def contact_section(subject, heading='ספרו לי מה קרה', h='h2'):
    return (f'<section class="lt ct" id="contact"><div><{h}>{heading}</{h}><a class="num" href="tel:{PHONE_T}">{PHONE}</a>'
            f'<p><a href="{WA}">וואטסאפ</a></p><p><a href="mailto:{MAIL}">{MAIL}</a></p><p>הרצליה</p></div>{lead_form(subject)}</section>')


def top(crumbs, h1, ld='', buttons='', after='', of=''):
    c = ' / '.join(f'<a href="{u}">{n}</a>' for u, n in crumbs)
    return (f'<div class="top"><p class="crumb">{c}</p>{f"<p class=of>{of}</p>" if of else ""}<h1>{h1}</h1>'
            f'{f"<p class=ld>{ld}</p>" if ld else ""}{f"<div class=row>{buttons}</div>" if buttons else ""}{after}</div>')


def top_form(subject, wa_text=None):
    return ('<div class="tf">' + lead_form(subject, full=False, btn='חזרו אליי') +
            f'<p class="or">אפשר גם <a href="tel:{PHONE_T}">להתקשר</a> או <a href="{wa(wa_text)}">לכתוב בוואטסאפ</a>.</p></div>')


def call_buttons(wa_text=None, call='להתקשר לאלון', wa_label='לכתוב בוואטסאפ'):
    return f'<a class="btn" href="tel:{PHONE_T}">{call}</a><a class="btn o" href="{wa(wa_text)}">{wa_label}</a>'


def side(current=None, box_h='שאלה על המקרה שלכם?', box_p='ספרו לי בקצרה מה קרה.', box_btn=None, wa_text=None):
    items = ''.join(f'<li{" class=sub" if u in SUB_PAGES else ""}><a href="{u}"{" aria-current=page" if u == current else ""}>{n}</a></li>' for u, n in PRACTICE)
    first = box_btn or f'<a class="btn" href="tel:{PHONE_T}">להתקשר</a>'
    return (f'<aside><div class="box"><h3>{box_h}</h3><p>{box_p}</p>{fill(first)}<a class="btn o" href="{wa(wa_text)}">וואטסאפ</a></div>'
            f'<h3 class="sr">כל תחומי העיסוק</h3><ul>{items}</ul></aside>')


def faq_block(faq, title='שאלות נפוצות'):
    d = ''.join(f'<details{" open" if i == 0 else ""}><summary>{q}</summary><p>{a}</p></details>' for i, (q, a) in enumerate(faq))
    return f'<div class="faq"><h2>{title}</h2>{d}</div>'


def write(path, s):
    s = re.sub(r'\n{3,}', '\n\n', s)
    with open(path, 'w', encoding='utf-8', newline='\n') as f:
        f.write(s)
    print('wrote', path)


# ------------------------------------------------------------------ article helpers
ART_BY_URL = {a['url']: a for a in ARTICLES}
META = json.load(open(os.path.join(LEG, 'meta.json'), encoding='utf-8'))
LEG_BY_URL = {m['url']: m for m in META.values()}
CAT = {u: c for u, c, _ in HOME_ARTICLES}
SHORT = {u: d for u, _, d in HOME_ARTICLES}
NEW_RELATED = {
    'article-solar-contract.html': ['article-tender-mistakes.html', 'article-external-legal-department.html'],
    'article-tender-mistakes.html': ['article-solar-contract.html', 'article-external-legal-department.html'],
    'article-external-legal-department.html': ['article-tender-mistakes.html', 'article-privacy-amendment13.html'],
}
MONTHS = ['ינואר', 'פברואר', 'מרץ', 'אפריל', 'מאי', 'יוני', 'יולי', 'אוגוסט', 'ספטמבר', 'אוקטובר', 'נובמבר', 'דצמבר']


def fmt_date(d):
    y, m, dd = d.split('-'); return f'{int(dd)} ב{MONTHS[int(m) - 1]} {y}'


def title_of(u):
    if u in PRACTICE_NAME: return PRACTICE_NAME[u]
    if u in ART_BY_URL: return ART_BY_URL[u]['h1']
    if u in LEG_BY_URL: return LEG_BY_URL[u]['h1']
    return {'landing-yipui-koach.html': 'ייפוי כוח מתמשך'}.get(u, u)


def next_block(service_url, related):
    items = f'<li><a href="{service_url}"><small>תחום העיסוק</small>{title_of(service_url)}</a></li>' if service_url else ''
    items += ''.join(f'<li><a href="{u}"><small>{c or CAT.get(u, "מאמר")}</small>{title_of(u)}</a></li>' for u, c in related)
    return f'<div class="next" role="navigation" aria-label="להמשך קריאה"><h2>להמשך קריאה</h2><ul>{items}</ul></div>'


def author_box():
    return ('<div class="author"><img src="img/alon-elisha-480.jpg" width="84" height="84" alt="עו״ד אלון אלישע" loading="lazy"><div><b>עו״ד אלון אלישע</b>'
            '<p>עורך דין אזרחי מסחרי בהרצליה. ממונה אנרגיה מוסמך (משרד האנרגיה, 2026) ומפתח AI (האוניברסיטה העברית, 2026). '
            'מלווה עסקים, גופים ציבוריים ולקוחות פרטיים.</p>'
            f'<a href="about.html">עוד עליי</a> · <a href="{LINKEDIN}" target="_blank" rel="noopener">לינקדאין</a></div></div>')


CBX = {
    'article-dpo-obligation.html': ('צריכים לדעת אם אתם חייבים למנות ממונה? אפשר לבדוק את זה איתי.', 'external-dpo.html', 'ממונה הגנת פרטיות חיצוני'),
    'article-privacy-amendment13.html': ('רוצים לדעת מה חסר אצלכם? אפשר להתחיל בבדיקה קצרה של האתר.', 'landing-privacy.html', 'בדיקת פרטיות'),
    'article-cookie-banner.html': ('רוצים שאבדוק את האתר שלכם?', 'landing-privacy.html', 'בדיקת פרטיות'),
    'article-solar-contract.html': ('קיבלתם חוזה מקבלן סולארי? שלחו אותו לבדיקה לפני החתימה.', 'energy.html', 'אנרגיה מתחדשת'),
    'article-tender-mistakes.html': ('מתלבטים אם לגשת למכרז? כדאי לבדוק את התנאים לפני שמשקיעים בהצעה.', 'tenders.html', 'מכרזים'),
    'article-external-legal-department.html': ('העסק צריך עורך דין קבוע? נבדוק יחד איזה היקף מתאים.', 'legal-counsel.html', 'ייעוץ משפטי שוטף'),
    'article-tzavaah.html': ('רוצים לערוך צוואה? אפשר להתחיל בכלי או לדבר איתי.', 'landing-tzavaah.html', 'צוואות'),
    'article-tzavaah-digital.html': ('רוצים לערוך צוואה? אפשר להתחיל בכלי או לדבר איתי.', 'landing-tzavaah.html', 'צוואות'),
    'article-will-tool-flow.html': ('רוצים לערוך צוואה? אפשר להתחיל בכלי או לדבר איתי.', 'landing-tzavaah.html', 'צוואות'),
}


def cbx(url, h1):
    t, u, label = CBX[url]
    return (f'<div class="cbx"><p>{t}</p><a href="{u}">{label}</a>'
            f'<a href="{wa(f"שלום אלון, קראתי את \"{strip(h1)}\" ויש לי שאלה")}">לכתוב בוואטסאפ</a></div>')


def endbox(h1, heading, text):
    wt = f'שלום אלון, קראתי את "{strip(h1)}" ויש לי שאלה'
    return (f'<div class="endbox" id="contact"><h2>{heading}</h2><p>{text}</p><div class="row">'
            f'<a class="btn" href="tel:{PHONE_T}">להתקשר לאלון</a><a class="btn o" href="{wa(wt)}">לכתוב בוואטסאפ</a></div>'
            f'<div class="hero-like" style="margin-top:22px">{lead_form(strip(h1), full=False, btn="חזרו אליי")}</div></div>')


def article_page(url, title, desc, h1, published, modified, body, service_url, related, faq=None, cta=None, disclaimer=None, faq_schema=None):
    crumbs = [('index.html', 'דף הבית'), ('articles.html', 'עושים סדר')]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs + [(url, strip(h1))]),
             {"@type": "Article", "headline": strip(h1), "description": desc, "inLanguage": "he",
              "datePublished": published, "dateModified": modified, "author": {"@id": SITE + "/#alon"},
              "publisher": {"@id": SITE + "/#office"}, "mainEntityOfPage": SITE + '/' + url, "image": SITE + "/img/share-image.jpg"}]
    if faq or faq_schema: graph.append(faq_ld(faq or faq_schema))
    meta = f'<p class="meta">עו״ד אלון אלישע · פורסם {fmt_date(published)} · עודכן {fmt_date(modified)}</p>'
    svc = PRACTICE_NAME.get(service_url, '')
    heading, text = cta or (f'שאלה על {svc}?' if svc else 'שאלה על המקרה שלכם?', 'ספרו לי בקצרה מה קרה. אפשר להתקשר, לכתוב בוואטסאפ או להשאיר פרטים.')
    wt = f'שלום אלון, קראתי את "{strip(h1)}" ויש לי שאלה'
    page = (head(title, desc, url, graph, og_type='article') + header('order') + '<main id="main">' + top(crumbs, h1, after=meta) +
            '<section class="lt pg"><article>' + body + (faq_block(faq) if faq else '') + endbox(h1, heading, text) +
            next_block(service_url, [(u, None) for u in related]) + author_box() +
            f'<p class="note">{disclaimer or "המידע כללי ואינו מהווה ייעוץ משפטי."}</p></article>' +
            side(service_url, wa_text=wt) + '</section></main>' + footer())
    write(url, page)


# ------------------------------------------------------------------ new articles (markdown)
def md_inline(t):
    t = esc(t)
    return re.sub(r'\*\*(.+?)\*\*', r'<strong>\1</strong>', t)


def md_to_html(md):
    out, toc, lst, para = [], [], None, []
    def flush():
        nonlocal lst, para
        if para: out.append('<p>' + md_inline(' '.join(para)) + '</p>'); para = []
        if lst: out.append(f'<{lst[0]}{" class=dot" if lst[0] == "ul" else ""}>' + ''.join(f'<li>{md_inline(x)}</li>' for x in lst[1]) + f'</{lst[0]}>'); lst = None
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
    return '\n'.join(out), toc


def split_faq_and_cta(md):
    parts = md.split('### שאלות נפוצות')
    main, rest = parts[0], (parts[1] if len(parts) > 1 else '')
    faq, cta, disclaimer = [], None, ''
    lines = [l.strip() for l in rest.strip().split('\n')]
    i = 0
    while i < len(lines):
        l = lines[i]
        if not l: i += 1; continue
        m = re.match(r'^\*\*(.+?)\*\*\s*(.*)$', l)
        if m and m.group(2): cta = (esc(m.group(1)), esc(m.group(2))); i += 1; continue
        if m:
            faq.append((esc(m.group(1)), md_inline(lines[i + 1] if i + 1 < len(lines) else ''))); i += 2; continue
        if 'אינו מהווה ייעוץ משפטי' in l: disclaimer = l
        i += 1
    return main, faq, cta, disclaimer


def build_article(a):
    main_md, faq, cta, disclaimer = split_faq_and_cta(a['md'])
    paras = main_md.strip().split('\n\n')
    answer, rest = paras[0].strip(), '\n\n'.join(paras[1:])
    body_html, toc = md_to_html(rest)
    toc_html = '<div class="toc" role="navigation" aria-label="תוכן העניינים"><b>במאמר</b><ol>' + ''.join(
        f'<li><a href="#s{i + 1}">{esc(t)}</a></li>' for i, t in enumerate(toc)) + '</ol></div>'
    body = f'<p class="lead-p">{md_inline(answer)}</p>{cbx(a["url"], a["h1"])}{toc_html}{body_html}'
    article_page(a['url'], a['title'], a['description'], a['h1'], a['published'], a['modified'], body,
                 a['service_url'], NEW_RELATED[a['url']], faq=faq, cta=cta, disclaimer=esc(disclaimer) if disclaimer else None)


def build_legacy_article(m):
    frag = open(os.path.join(LEG, m['url'].replace('.html', '') + '.html'), encoding='utf-8').read()
    frag = re.sub(r'<!--.*?-->', '', frag, flags=re.S)
    frag = re.sub(r'(<p class="answer">.*?</p>)', lambda x: x.group(1) + cbx(m['url'], m['h1']), frag, count=1, flags=re.S)
    frag = re.sub(r'<table', '<div class="tbl"><table', frag).replace('</table>', '</table></div>')
    frag = re.sub(r'<ul(?![^>]*class=)', '<ul class="dot"', frag)
    faq = [(re.sub('<[^>]+>', '', q).strip(), re.sub(r'\s+', ' ', a).strip())
           for q, a in re.findall(r'<details>\s*<summary>(.*?)</summary>(.*?)</details>', frag, flags=re.S)]
    article_page(m['url'], m['title'], m['description'], m['h1'], m['published'], m['modified'], frag,
                 m['service_url'], m['related'], faq_schema=faq, cta=tuple(m['cta']) if m.get('cta') else None)
    return faq


# ------------------------------------------------------------------ service pages
def build_service(s):
    crumbs = [('index.html', 'דף הבית'), ('index.html#practice', 'תחומי עיסוק')]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs + [(s['url'], s['name'])]), faq_ld(s['faq']),
             {"@type": "Service", "name": s['name'], "serviceType": s['name'], "provider": {"@id": SITE + "/#office"},
              "areaServed": "IL", "description": s['desc']}]
    steps = ''.join(f'<li><b>{t if t.endswith(".") else t + "."}</b> {d}</li>' for t, d in s['process'])
    docs = ''.join(f'<li>{d}</li>' for d in s['documents'])
    does = ''.join(f'<li>{d}</li>' for d in s['what'])
    related = ''.join(f'<li><a href="{u}">{title_of(u)}</a></li>' for u in s.get('articles', []))
    sections = ''.join(f'<h2 id="{i}">{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) for i, h, ps in s.get('sections', []))
    article = (f'<h2>{s["problem_h"]}</h2>' + ''.join(f'<p>{p}</p>' for p in s['problem']) +
               f'<h2>מה אני עושה</h2><ul class="dot">{does}</ul>' + (f'<p>{s["why"]}</p>' if s.get('why') else '') + sections +
               f'<h2>איך זה עובד</h2><ol>{steps}</ol><h2>מה כדאי להכין</h2><ul class="dot">{docs}</ul>'
               f'<h2>למי זה מתאים</h2><p>{s["who"]}</p>' + faq_block(s['faq']) +
               (f'<h2>מאמרים בנושא</h2><ul class="dot">{related}</ul>' if related else '') +
               '<p class="note">המידע בדף כללי ואינו מהווה ייעוץ משפטי.</p>')
    wt = f'שלום אלון, אני פונה בנושא {s["name"]}'
    page = (head(s['title'], s['desc'], s['url'], graph) + header('practice') + '<main id="main">' +
            top(crumbs, s['h1'], s['lead'], after=top_form(s['name'], wt)) +
            f'<section class="lt pg"><article>{article}</article>' + side(s['url'], s['box_h'], s['box_p'], wa_text=wt) +
            '</section></main>' + footer())
    write(s['url'], page)


# ------------------------------------------------------------------ landing pages
def build_landing(L, url=None, canonical=None, robots=None):
    url = url or L['url']
    m = LEG_BY_URL[L['url']]
    crumbs = [('index.html', 'דף הבית'), L['crumb']]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs + [(L['url'], strip(L['h1']))]), faq_ld(L['faq'])]
    form = ''
    if L.get('form'):
        _, fh, fp, subj = L['form']
        form = f'<div class="endbox" id="lead-form"><h2>{fh}</h2><p>{fp}</p><div style="margin-top:20px">{lead_form(subj)}</div></div>'
    eb = ''
    if L.get('endbox'):
        h, p, b = L['endbox']
        eb = f'<div class="endbox"><h2>{h}</h2><p>{p}</p><div class="row">{fill(b)}</div></div>'
    body = (fill(L['article']) + faq_block(L['faq']) + form + eb + next_block(None, L['next']) +
            '<p class="note">המידע בדף כללי ואינו מהווה ייעוץ משפטי.</p>')
    tool = open(os.path.join(LEG, L['tool']), encoding='utf-8').read() if L.get('tool') else ''
    js = open(os.path.join(LEG, L['js']), encoding='utf-8').read() if L.get('js') else ''
    bh, bp = L['box']
    page = (head(m['title'], m['description'], canonical or url, graph, robots=robots) + header(L['nav']) + '<main id="main">' +
            top(crumbs, L['h1'], L['ld'], fill(L['buttons']), (top_form(L['form_subject']) if L.get('form_subject') else '') + L['after_buttons'], L.get('of', '')) +
            f'<section class="lt pg"><article>{body}</article>' + side(L['url'], bh, bp, L.get('box_btn')) + '</section></main>' +
            tool + footer(L['track'], js))
    write(url, page)


# ------------------------------------------------------------------ articles index
def build_articles_index():
    crumbs = [('index.html', 'דף הבית')]
    cats = []
    for _, c, _ in HOME_ARTICLES:
        if c not in cats: cats.append(c)
    filt = '<div class="filters" role="group" aria-label="סינון לפי נושא"><button type="button" aria-pressed="true" data-cat="">הכל</button>' + \
        ''.join(f'<button type="button" aria-pressed="false" data-cat="{c}">{c}</button>' for c in cats) + '</div>'
    cards = ''.join(f'<a href="{u}" data-cat="{c}"><small>{c}</small><h2>{title_of(u)}</h2><p>{d}</p></a>' for u, c, d in HOME_ARTICLES)
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs + [('articles.html', 'עושים סדר')]),
             {"@type": "CollectionPage", "name": "עושים סדר: מאמרים", "hasPart": [{"@type": "Article", "url": SITE + '/' + u, "headline": title_of(u)} for u, _, _ in HOME_ARTICLES]}]
    page = (head('עושים סדר: מאמרים על חוזים, מכרזים, אנרגיה, פרטיות וצוואות | עו״ד אלון אלישע',
                 'מאמרים מעשיים על חוזים, מכרזים, אנרגיה סולארית, פרטיות וצוואות, מאת עו״ד אלון אלישע.', 'articles.html', graph) +
            header('order') + '<main id="main">' + top(crumbs, 'עושים סדר', 'מה כדאי לדעת לפני שחותמים, מגישים או מחליטים. מאמרים קצרים ומעשיים.') +
            f'<section class="lt">{filt}<div class="arts-all">{cards}</div></section>' + contact_section('מאמרים') + '</main>' + footer())
    write('articles.html', page)


# ------------------------------------------------------------------ about, contact, policies, 404, links
def build_about():
    crumbs = [('index.html', 'דף הבית')]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs + [('about.html', 'על המשרד')]), {"@type": "AboutPage", "mainEntity": {"@id": SITE + "/#alon"}}]
    story = ''.join(f'<h2>{h}</h2>' + ''.join(f'<p>{p}</p>' for p in ps) for h, ps in ABOUT['story'])
    creds = ''.join(f'<div><dt>{b}</dt><dd>{s}</dd></div>' for b, s in ABOUT['creds'])
    photo = ('<img src="img/alon-elisha-800.jpg" srcset="img/alon-elisha-480.jpg 480w, img/alon-elisha-800.jpg 800w" sizes="(max-width:860px) 100vw, 400px" '
             'width="800" height="800" alt="עו״ד אלון אלישע" style="margin-bottom:32px">')
    items = ''.join(f'<li{" class=sub" if u in SUB_PAGES else ""}><a href="{u}">{n}</a></li>' for u, n in PRACTICE)
    page = (head(ABOUT['title'], ABOUT['desc'], 'about.html', graph) + header('beyond') + '<main id="main">' +
            top(crumbs, ABOUT['h1'], ABOUT['sub'], call_buttons()) +
            f'<section class="lt pg"><article>{story}<h2>תעודות והכשרות</h2><dl>{creds}</dl>'
            f'<p style="margin-top:24px"><a href="{LINKEDIN}" target="_blank" rel="noopener">הפרופיל שלי בלינקדאין</a></p></article>'
            f'<aside>{photo}<div class="box"><h3>רוצים לדבר?</h3><p>ספרו לי בקצרה מה קרה.</p><a class="btn" href="tel:{PHONE_T}">להתקשר</a><a class="btn o" href="{WA}">וואטסאפ</a></div>'
            f'<ul>{items}</ul></aside></section>' + contact_section('על המשרד') + '</main>' + footer())
    write('about.html', page)


def build_contact():
    crumbs = [('index.html', 'דף הבית')]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs + [('contact.html', 'צור קשר')]), {"@type": "ContactPage", "about": {"@id": SITE + "/#office"}}]
    page = (head('צור קשר | עו״ד אלון אלישע, הרצליה', 'טלפון, וואטסאפ וטופס פנייה למשרד עורכי דין אלון אלישע בהרצליה.', 'contact.html', graph) +
            header('contact') + '<main id="main">' + top(crumbs, 'צור קשר', 'טלפון, וואטסאפ או טופס. ספרו לי בקצרה מה קרה, ואחזור אליכם.', call_buttons()) +
            contact_section('צור קשר', heading='איך מגיעים אליי') + '</main>' + footer())
    write('contact.html', page)


def build_policy(p):
    crumbs = [('index.html', 'דף הבית')]
    page = (head(p['title'], p['desc'], p['url'], [OFFICE, breadcrumbs_ld(crumbs + [(p['url'], p['h1'])])]) + header() + '<main id="main">' +
            top(crumbs, p['h1']) + f'<section class="lt"><div class="policy">{p["html"]}</div></section></main>' + footer())
    write(p['url'], page)


def build_404():
    crumbs = [('index.html', 'דף הבית')]
    btns = '<a class="btn" href="index.html">לדף הבית</a><a class="btn o" href="index.html#practice">תחומי עיסוק</a><a class="btn o" href="articles.html">עושים סדר</a>'
    page = (head('הדף לא נמצא | עו״ד אלון אלישע', 'הדף שחיפשתם לא קיים, הועבר, או שהכתובת שגויה.', '404.html', [OFFICE], robots='noindex', base='/') +
            header() + '<main id="main">' + top(crumbs, 'הדף לא נמצא', 'הדף שחיפשתם לא קיים, הועבר, או שהכתובת שגויה. אפשר להמשיך מכאן, או להתקשר: ' +
                                                   f'<a href="tel:{PHONE_T}" dir="ltr" style="color:var(--g)">{PHONE}</a>', btns) + '</main>' + footer())
    write('404.html', page)


def build_links():
    utm = '?utm_source=instagram&amp;utm_medium=bio&amp;utm_campaign=links'
    links = [(wa('היי אלון, הגעתי מהאינסטגרם ויש לי שאלה'), 'שלחו הודעה בוואטסאפ', 'תשובה ישירה ממני'),
             (f'tel:{PHONE_T}', 'התקשרו', PHONE),
             ('tzavaa.html' + utm, 'צוואה בדיגיטל', 'טיוטה ראשונה תוך 3 דקות, ואחר כך בדיקה של עורך דין'),
             ('landing-yipui-koach.html' + utm, 'ייפוי כוח מתמשך', 'שומרים על השליטה בעתיד'),
             ('landing-privacy.html' + utm, 'הגנת הפרטיות ותיקון 13', 'בדיקה ראשונית לאתר של העסק'),
             ('index.html' + utm, 'לאתר המשרד', 'תחומי עיסוק, מאמרים ויצירת קשר'),
             (FACEBOOK, 'פייסבוק', 'עו״ד אלון אלישע')]
    lis = ''.join(f'<li><a href="{u}"{" target=_blank rel=noopener" if u.startswith("https://www.f") else ""}>{t}<small>{d}</small></a></li>' for u, t, d in links)
    page = (head('קישורים | עו״ד אלון אלישע', 'עו״ד אלון אלישע: וואטסאפ, טלפון, צוואה בדיגיטל, ייפוי כוח מתמשך, הגנת הפרטיות והאתר המלא.', 'links.html', [OFFICE], robots='noindex') +
            header() + '<main id="main">' + top([('index.html', 'דף הבית')], 'עו״ד אלון אלישע', 'משפט אזרחי ומסחרי, מכרזים, אנרגיה ופרטיות. לחברות, לבעלי עסקים, לגופים ציבוריים וללקוחות פרטיים.') +
            f'<section class="lt"><ul class="links-list">{lis}</ul></section></main>' + footer())
    write('links.html', page)


# ------------------------------------------------------------------ home
def build_home():
    src = open(os.path.join(HERE, 'design', 'index.html'), encoding='utf-8').read()
    main = re.search(r'<main>([\s\S]*?)</main>', src).group(1)
    def rep(a, b, count=1):
        nonlocal main
        assert a in main, a[:80]
        main = main.replace(a, b, count)
    # hero photo: first, not lazy, responsive
    rep('<img class="ph" src="img/alon.webp" alt="עורך דין אלון אלישע" width="1254" height="1254">',
        '<img class="ph" src="img/alon.webp" srcset="img/alon-800.webp 800w, img/alon.webp 1254w" sizes="(max-width:860px) 100vw, 860px" '
        'alt="עורך דין אלון אלישע" width="1254" height="1254" fetchpriority="high" decoding="async">')
    # hero form -> Formspree
    hero_form = re.search(r'<form>[\s\S]*?</form>', main).group(0)
    rep(hero_form, lead_form('דף הבית, טופס עליון', full=False, btn='חזרו אליי'))
    # business photo: lazy, responsive
    rep('<img src="img/speaking.webp" alt="אלון אלישע מדבר בפודקאסט" width="1920" height="1020">',
        '<img src="img/speaking.webp" srcset="img/speaking-960.webp 960w, img/speaking.webp 1920w" sizes="(max-width:860px) 100vw, 50vw" '
        'alt="אלון אלישע מדבר בפודקאסט" width="1920" height="1020" loading="lazy" decoding="async">')
    # will tool: its legal notice in full, next to the tool
    rep('<a class="btn" href="https://hebrew-will-guide.vercel.app/">להתחיל טיוטה</a></div>',
        '<a class="btn" href="https://hebrew-will-guide.vercel.app/">להתחיל טיוטה</a>' + WILL_DISCLAIMER + '</div>')
    rep('<a class="tl" href="landing-privacy.html">לבדוק את האתר</a>', '<a class="tl" href="landing-privacy.html#check">לבדוק את האתר</a>')
    # pro bono: no text yet, left out until Alon sends it. The will-tool article keeps the grid full.
    rep('<a href="article-pro-bono.html"><small>קהילה</small><h3>ייצוג בהתנדבות במסגרת תוכנית שכר מצווה</h3></a>',
        '<a href="article-will-tool-flow.html"><small>צוואות</small><h3>צוואה בדיגיטל: איך הכלי עובד, שלב אחרי שלב</h3></a>')
    rep('<h3>חובת מינוי ממונה הגנת פרטיות: מי חייב ומי פטור</h3>', '<h3>ממונה הגנת פרטיות (DPO): מי חייב למנות, ומי יכול לשמש</h3>')
    rep('<dt>ממונה הגנת פרטיות חיצוני</dt>', '<dt><a href="external-dpo.html" class="dtl">ממונה הגנת פרטיות חיצוני</a></dt>')
    rep('<h2>עושים סדר</h2>', '<h2>עושים סדר</h2><p class="sub" style="color:var(--soft);font-size:20px;margin-top:16px">מאמרים קצרים ומעשיים. <a href="articles.html" style="color:var(--g);text-decoration:underline;text-underline-offset:4px">לכל המאמרים</a></p>')
    # contact form -> Formspree
    ct_form = re.search(r'(<section class="lt ct" id="contact">[\s\S]*?)(<form>[\s\S]*?</form>)', main).group(2)
    rep(ct_form, lead_form('דף הבית, צור קשר'))
    rep('<a class="num" href="tel:+972549260698">', '<a class="num" href="tel:+972549260698" dir="ltr">')
    graph = [OFFICE, PERSON, {"@type": "WebSite", "url": SITE + "/", "name": "עו״ד אלון אלישע", "inLanguage": "he"}]
    page = (head('עורך דין אזרחי מסחרי בהרצליה | עו״ד אלון אלישע',
                 'עו״ד אלון אלישע, הרצליה. ליטיגציה, חוזים, מכרזים, גבייה, אנרגיה ופרטיות. עורך דין, ממונה אנרגיה מוסמך ומפתח כלים משפטיים.',
                 'index.html', graph,
                 preload='<link rel="preload" as="image" href="img/alon.webp" imagesrcset="img/alon-800.webp 800w, img/alon.webp 1254w" imagesizes="(max-width:860px) 100vw, 860px" fetchpriority="high">') +
            header(home=True) + '<main id="main">' + main + '</main>' + footer())
    write('index.html', page)


def build_external_dpo():
    src = open(os.path.join(HERE, 'design', 'external-dpo.html'), encoding='utf-8').read()
    main = re.search(r'<main>([\s\S]*?)</main>', src).group(1)
    tf = re.search(r'<div class="tf">[\s\S]*?</div>', main).group(0)
    main = main.replace(tf, '<div class="tf">' + lead_form('ממונה הגנת פרטיות חיצוני', full=False, btn='חזרו אליי') +
                        f'<p class="or">אפשר גם <a href="tel:{PHONE_T}">להתקשר</a> או <a href="{wa("שלום אלון, אני פונה בנושא ממונה הגנת פרטיות חיצוני")}">לכתוב בוואטסאפ</a>.</p></div>')
    aside = re.search(r'<aside>[\s\S]*?</aside>', main).group(0)
    main = main.replace(aside, side('external-dpo.html', 'לא בטוחים שאתם חייבים?', 'ספרו לי מה הארגון עושה ואיזה מידע יש לו.',
                                    wa_text='שלום אלון, אני פונה בנושא ממונה הגנת פרטיות חיצוני'))
    main = main.replace('<a href="https://www.gov.il/BlobFolder/legalinfo/amendment-13-26-07-26/he/media_06-07-26.pdf">',
                        '<a href="https://www.gov.il/BlobFolder/legalinfo/amendment-13-26-07-26/he/media_06-07-26.pdf" target="_blank" rel="noopener">')
    faq = json.load(open(os.path.join(HERE, 'design', 'external-dpo.faq.json'), encoding='utf-8'))
    crumbs = [('index.html', 'דף הבית'), ('landing-privacy.html', 'הגנת הפרטיות')]
    graph = [OFFICE, PERSON, breadcrumbs_ld(crumbs + [('external-dpo.html', 'ממונה הגנת פרטיות חיצוני (DPO)')]),
             {k: v for k, v in faq.items() if k != '@context'},
             {"@type": "Service", "name": "ממונה הגנת פרטיות חיצוני (DPO)", "serviceType": "ממונה הגנת פרטיות במיקור חוץ",
              "provider": {"@id": SITE + "/#office"}, "areaServed": "IL",
              "description": "ממונה הגנת פרטיות במיקור חוץ לעסקים, לגופים ציבוריים ולספקים שלהם."},
             {"@type": "WebPage", "url": SITE + "/external-dpo.html", "dateModified": "2026-12-31", "author": {"@id": SITE + "/#alon"}}]
    page = (head('ממונה הגנת פרטיות חיצוני (DPO) במיקור חוץ | עו״ד אלון אלישע',
                 'ממונה הגנת פרטיות במיקור חוץ לעסקים, לגופים ציבוריים ולספקים שלהם. מי חייב למנות לפי תיקון 13, מה הממונה עושה בפועל ואיך מתחילים.',
                 'external-dpo.html', graph) + header('practice') + '<main id="main">' + main + '</main>' + footer())
    write('external-dpo.html', page)


def build_css():
    css = open(os.path.join(HERE, 'design', 'site.css'), encoding='utf-8').read().rstrip() + '\n' + \
        open(os.path.join(HERE, 'site-additions.css'), encoding='utf-8').read() + \
        open(os.path.join(HERE, 'design', 'round2.css'), encoding='utf-8').read()
    css = css.replace('@font-face{font-family:Heebo;', '@font-face{font-display:swap;font-family:Heebo;').replace(
        '@font-face{font-family:Montserrat;', '@font-face{font-display:swap;font-family:Montserrat;')
    write('site.css', css)


if __name__ == '__main__':
    build_css()
    for s in SERVICES: build_service(s)
    for a in ARTICLES: build_article(a)
    for m in META.values():
        if m['kind'] == 'article': build_legacy_article(m)
    for L in LANDINGS: build_landing(L)
    # tzavaa.html: older address of the will landing page, used in the Instagram bio. Same page, canonical to landing-tzavaah.
    build_landing(LANDINGS[1] | {'track': 'data-ga'}, url='tzavaa.html', canonical='landing-tzavaah.html')
    build_articles_index(); build_about(); build_contact()
    for p in POLICIES: build_policy(p)
    build_external_dpo()
    build_404(); build_links(); build_home()
