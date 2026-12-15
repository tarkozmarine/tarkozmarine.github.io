#!/usr/bin/env python3
"""Generates the static pages of tarkozmarine.github.io (EN/RU in one file, toggled by CSS).

    python3 build.py

Edit the texts below, run the script, commit the generated *.html files.
Store links live in assets/apps.js (not here).
The legal page /privacy/ is hand-maintained and is NOT touched by this script.
"""
import os, html

ROOT = os.path.dirname(os.path.abspath(__file__))
SITE = "https://tarkozmarine.github.io"
EMAIL = "tarkozmarine@gmail.com"
YEAR = "2026"
OWNER = "Kozachenko Dmitry"


def t(en, ru):
    return f'<span data-l="en">{en}</span><span data-l="ru">{ru}</span>'


def img(base_en, base_ru, alt_en, alt_ru, eager=False):
    ld = "eager" if eager else "lazy"
    a = lambda s: html.escape(s, quote=True)
    if base_en == base_ru:
        return (f'<img data-l="en" src="/assets/img/{base_en}" alt="{a(alt_en)}" width="560" height="1217" loading="{ld}" decoding="async">'
                f'<img data-l="ru" src="/assets/img/{base_ru}" alt="{a(alt_ru)}" width="560" height="1217" loading="{ld}" decoding="async">')
    return (f'<img data-l="en" src="/assets/img/{base_en}" alt="{a(alt_en)}" width="560" height="1217" loading="{ld}" decoding="async">'
            f'<img data-l="ru" src="/assets/img/{base_ru}" alt="{a(alt_ru)}" width="560" height="1217" loading="{ld}" decoding="async">')


def phone(inner, cls=""):
    return f'<div class="phone {cls}">{inner}</div>'


# ---------------------------------------------------------------- icons
def ic(name):
    p = {
        "lock": '<rect x="4" y="10" width="16" height="11" rx="3"/><path d="M8 10V7a4 4 0 0 1 8 0v3"/>',
        "wifi-off": '<path d="M3 3l18 18"/><path d="M8.5 16.4a5 5 0 0 1 7 0"/><path d="M5 12.9a10 10 0 0 1 3-2"/><path d="M16 10.9a10 10 0 0 1 3 2"/><path d="M2 8.8a15 15 0 0 1 5-3"/><path d="M12 20h.01"/>',
        "globe": '<circle cx="12" cy="12" r="9"/><path d="M3 12h18"/><path d="M12 3c3 3 3 15 0 18-3-3-3-15 0-18z"/>',
        "scale": '<path d="M12 3v18"/><path d="M5 7h14"/><path d="M5 7l-3 7a3.5 3.5 0 0 0 6 0L5 7z"/><path d="M19 7l-3 7a3.5 3.5 0 0 0 6 0l-3-7z"/><path d="M8 21h8"/>',
        "map": '<path d="M9 4L3 6v14l6-2 6 2 6-2V4l-6 2-6-2z"/><path d="M9 4v14"/><path d="M15 6v14"/>',
        "book": '<path d="M5 4h11a3 3 0 0 1 3 3v13H8a3 3 0 0 1-3-3V4z"/><path d="M5 17a3 3 0 0 1 3-3h11"/>',
        "drop": '<path d="M12 3s6 6.4 6 11a6 6 0 0 1-12 0c0-4.6 6-11 6-11z"/>',
        "route": '<circle cx="6" cy="18" r="2.5"/><circle cx="18" cy="6" r="2.5"/><path d="M8.5 18H14a3.5 3.5 0 0 0 0-7h-4a3.5 3.5 0 0 1 0-7h5.5"/>',
        "print": '<path d="M7 9V3h10v6"/><rect x="4" y="9" width="16" height="8" rx="2"/><path d="M7 14h10v7H7z"/>',
        "scan": '<path d="M4 8V6a2 2 0 0 1 2-2h2"/><path d="M16 4h2a2 2 0 0 1 2 2v2"/><path d="M20 16v2a2 2 0 0 1-2 2h-2"/><path d="M8 20H6a2 2 0 0 1-2-2v-2"/><path d="M4 12h16"/>',
        "bell": '<path d="M6 16V11a6 6 0 0 1 12 0v5l2 2H4l2-2z"/><path d="M10 21a2 2 0 0 0 4 0"/>',
        "anchor": '<circle cx="12" cy="5" r="2"/><path d="M12 7v14"/><path d="M8 11h8"/><path d="M4 14a8 8 0 0 0 16 0"/>',
        "mail": '<rect x="3" y="5" width="18" height="14" rx="3"/><path d="M3 8l9 6 9-6"/>',
        "check": '<path d="M5 12.5l4.5 4.5L19 7.5"/>',
        "alert": '<path d="M12 3l10 18H2L12 3z"/><path d="M12 10v5"/><path d="M12 18h.01"/>',
        "arrow": '<path d="M5 12h14"/><path d="M13 6l6 6-6 6"/>',
        "menu": '<path d="M4 7h16"/><path d="M4 12h16"/><path d="M4 17h16"/>',
        "ship": '<path d="M3 17l2 3h14l2-3-9-3-9 3z"/><path d="M6 14V9h12v5"/><path d="M9 9V5h6v4"/>',
        "file": '<path d="M7 3h7l5 5v13H7z"/><path d="M14 3v5h5"/>',
    }[name]
    return (f'<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" '
            f'stroke-linejoin="round" aria-hidden="true">{p}</svg>')


LOGO = ('<svg viewBox="0 0 40 40" aria-hidden="true"><defs><linearGradient id="lg" x1="0" y1="0" x2="1" y2="1">'
        '<stop offset="0" stop-color="#7fd6ff"/><stop offset="1" stop-color="#16B4FF"/></linearGradient></defs>'
        '<circle cx="20" cy="20" r="18" fill="rgba(22,180,255,.08)" stroke="url(#lg)" stroke-width="1.7"/>'
        '<rect x="11" y="10.5" width="18" height="4.4" rx="1.6" fill="#F2E6C9"/>'
        '<rect x="17.8" y="14.5" width="4.4" height="11" rx="1.4" fill="#F2E6C9"/>'
        '<path d="M8.5 29.5q2.9-3.2 5.8 0t5.7 0t5.8 0t5.7 0" fill="none" stroke="url(#lg)" stroke-width="2.2" stroke-linecap="round"/></svg>')

ROSE = ('<svg class="rose" viewBox="0 0 400 400" aria-hidden="true" fill="none" stroke="#16B4FF" stroke-width=".7">'
        '<circle cx="200" cy="200" r="190" opacity=".5"/><circle cx="200" cy="200" r="150" opacity=".35"/>'
        '<circle cx="200" cy="200" r="100" opacity=".3" stroke-dasharray="2 5"/>'
        '<g opacity=".45"><path d="M200 8v384M8 200h384M64 64l272 272M336 64L64 336"/></g>'
        '<path d="M200 20l16 164 164 16-164 16-16 164-16-164-164-16 164-16z" stroke-width="1.1" opacity=".7"/>'
        '<g stroke-width="1.4" opacity=".7">' +
        "".join(f'<path d="M200 4v12" transform="rotate({a} 200 200)"/>' for a in range(0, 360, 15)) + '</g></svg>')

WAVES = ('<svg class="waves" viewBox="0 0 1440 90" preserveAspectRatio="none" aria-hidden="true">'
         '<path d="M-80 50 Q 100 10 280 50 T 640 50 T 1000 50 T 1360 50 T 1720 50 V90 H-80z" fill="rgba(22,180,255,.10)"/>'
         '<path d="M-80 66 Q 120 36 300 66 T 660 66 T 1020 66 T 1380 66 T 1740 66 V90 H-80z" fill="rgba(22,180,255,.14)"/></svg>')

APPLE_GLYPH = ('<svg viewBox="0 0 28 28" aria-hidden="true"><rect x="1.5" y="1.5" width="25" height="25" rx="6.5" fill="none" stroke="#fff" stroke-width="1.6"/>'
               '<path d="M14 7l-4.2 10.5M14 7l4.2 10.5M11 15h6M7.5 19.5h13" stroke="#fff" stroke-width="1.8" stroke-linecap="round" fill="none"/></svg>')
PLAY_GLYPH = ('<svg viewBox="0 0 28 28" aria-hidden="true"><defs><linearGradient id="pg" x1="0" y1="0" x2="1" y2="1">'
              '<stop offset="0" stop-color="#2bd4ff"/><stop offset=".35" stop-color="#3ddc97"/><stop offset=".7" stop-color="#ffd23f"/><stop offset="1" stop-color="#ff5c6c"/></linearGradient></defs>'
              '<path d="M5 3.2v21.6c0 .8.9 1.3 1.6.9L24.6 15c.7-.4.7-1.4 0-1.8L6.6 2.3C5.9 1.9 5 2.4 5 3.2z" fill="url(#pg)"/></svg>')


# Neutral download icon: no Apple / Google artwork. Official store badges can replace these buttons later.
_GLYPH = ('<svg viewBox="0 0 28 28" fill="none" stroke="#fff" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">'
          '<path d="M14 4v14"/><path d="M8.5 12.5L14 18l5.5-5.5"/><path d="M5 22.5h18"/></svg>')
APPLE_GLYPH = PLAY_GLYPH = _GLYPH

def stores(app, ios=True, android=True):
    out = []
    if ios:
        out.append(
            f'<a class="store soon" data-app="{app}" data-store="ios" aria-disabled="true">{APPLE_GLYPH}'
            f'<span><span class="s1"><span class="on-soon">{t("Coming soon to the", "Скоро в")}</span><span class="on-live">{t("Available on", "Доступно в")}</span></span>'
            f'<span class="s2">App Store</span></span><span class="tag">{t("Soon", "Скоро")}</span></a>')
    if android:
        out.append(
            f'<a class="store soon" data-app="{app}" data-store="android" aria-disabled="true">{PLAY_GLYPH}'
            f'<span><span class="s1"><span class="on-soon">{t("Coming soon to", "Скоро в")}</span><span class="on-live">{t("Available on", "Доступно в")}</span></span>'
            f'<span class="s2">Google Play</span></span><span class="tag">{t("Soon", "Скоро")}</span></a>')
    return '<div class="stores">' + "".join(out) + '</div>'


# ---------------------------------------------------------------- layout
def head(title_en, title_ru, desc_en, desc_ru, path, og="/assets/og.png"):
    e = lambda s: html.escape(s, quote=True)
    return f'''<!doctype html>
<html lang="en" data-title-en="{e(title_en)}" data-title-ru="{e(title_ru)}" data-desc-en="{e(desc_en)}" data-desc-ru="{e(desc_ru)}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1,viewport-fit=cover">
<title>{e(title_en)}</title>
<meta name="description" content="{e(desc_en)}">
<meta name="theme-color" content="#021B2E">
<meta name="color-scheme" content="dark">
<link rel="canonical" href="{SITE}{path}">
<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml">
<link rel="apple-touch-icon" href="/assets/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tarkoz Marine">
<meta property="og:title" content="{e(title_en)}">
<meta property="og:description" content="{e(desc_en)}">
<meta property="og:url" content="{SITE}{path}">
<meta property="og:image" content="{SITE}{og}">
<meta name="twitter:card" content="summary_large_image">
<link rel="stylesheet" href="/assets/style.css">
<script>document.documentElement.classList.add('js');(function(){{try{{var l=localStorage.getItem('lang');if(l!=='ru'&&l!=='en'){{var n=(navigator.languages&&navigator.languages[0])||navigator.language||'en';l=/^(ru|uk|be|kk)/i.test(n)?'ru':'en'}}document.documentElement.lang=l}}catch(e){{}}}})()</script>
<noscript><style>.rv{{opacity:1!important;transform:none!important}}</style></noscript>
</head>
<body>
<a class="skip" href="#main">{t("Skip to content", "К содержимому")}</a>
'''


def header(current=""):
    def a(href, key, en, ru):
        cur = ' aria-current="page"' if current == key else ""
        return f'<a href="{href}"{cur}>{t(en, ru)}</a>'
    return f'''<header class="site-header"><div class="wrap bar">
<a class="brand" href="/" aria-label="Tarkoz Marine"><b>Tarkoz<i>Marine</i></b></a>
<button class="menu-btn" aria-label="Menu" aria-expanded="false">{ic("menu")}</button>
<nav class="nav" aria-label="Main">
{a("/", "home", "Home", "Главная")}
{a("/guardian/", "guardian", "Marpol Guardian", "Marpol Guardian")}
{a("/orb/", "orb", "Oil Record Book", "Oil Record Book")}
{a("/marine-docs/", "marine-docs", "Marine Docs", "Marine Docs")}
{a("/support/", "support", "Support", "Поддержка")}
<div class="lang" role="group" aria-label="Language"><button data-set="en" aria-pressed="true">EN</button><button data-set="ru" aria-pressed="false">RU</button></div>
</nav></div></header>
<main id="main">
'''


def footer():
    return f'''</main>
<footer class="site-footer"><div class="wrap">
<div class="foot">
<div><a class="brand" href="/"><b>Tarkoz<i>Marine</i></b></a>
<p class="muted small" style="margin-top:16px;max-width:30ch">{t("Practical apps for ship crews: MARPOL, record-book drafts and seafarer documents.", "Практичные приложения для экипажей судов: MARPOL, черновики журналов и документы моряка.")}</p></div>
<div><h4>{t("Apps", "Приложения")}</h4><ul>
<li><a href="/guardian/">Marpol Guardian</a></li><li><a href="/orb/">Oil Record Book</a></li><li><a href="/marine-docs/">Marine Docs</a></li></ul></div>
<div><h4>{t("Support", "Поддержка")}</h4><ul>
<li><a href="/support/">{t("Help &amp; FAQ", "Помощь и FAQ")}</a></li><li><a href="mailto:{EMAIL}">{EMAIL}</a></li></ul></div>
<div><h4>{t("Legal", "Документы")}</h4><ul>
<li><a href="/privacy/">Marpol Guardian — {t("Terms &amp; Privacy", "Условия и конфиденциальность")}</a></li>
<li><a href="/oil-record-book/legal.html">Oil Record Book — {t("Terms", "Условия")}</a></li>
<li><a href="/oil-record-book/privacy.html">Oil Record Book — {t("Privacy", "Конфиденциальность")}</a></li></ul></div>
</div>
<p class="legal">{t(
        "The apps are reference and drafting aids. They are not official record books, are not for navigation, and are not affiliated with or approved by the IMO, any classification society or flag administration. MARPOL and IMO are named only to identify the Convention and the organisation. Apple, iPhone, iPad and App Store are trademarks of Apple Inc. Android and Google Play are trademarks of Google LLC. All other names belong to their owners.",
        "Приложения — справочные и вспомогательные инструменты. Они не являются официальными журналами, не предназначены для навигации и не связаны с ИМО, классификационными обществами или администрациями флага и не одобрены ими. Названия MARPOL и IMO используются только для обозначения Конвенции и организации. Apple, iPhone, iPad и App Store — товарные знаки Apple Inc. Android и Google Play — товарные знаки Google LLC. Все прочие названия принадлежат их владельцам.")}
<br>© {YEAR} {OWNER}</p>
</div></footer>
<script src="/assets/apps.js"></script>
<script src="/assets/site.js"></script>
</body></html>
'''


def write(path, content):
    full = os.path.join(ROOT, path.lstrip("/"))
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, "w", encoding="utf-8") as f:
        f.write(content)
    print("wrote", path)


# ---------------------------------------------------------------- Marine Docs UI mock (fictional data)
def md_docs():
    def row(c, en, ru, sub_en, sub_ru, chip_en, chip_ru):
        return (f'<div class="row"><span class="dot {c}"></span><div><b>{t(en, ru)}</b><small>{t(sub_en, sub_ru)}</small></div>'
                f'<em class="{c}">{t(chip_en, chip_ru)}</em></div>')
    return (f'''<div class="screen md" role="img" aria-label="{html.escape("Marine Docs: documents list with expiry status", True)}">
<div class="sb"><span>09:41</span><span>●●● ▮</span></div>
<div class="tt">{t("Documents", "Документы")}</div>
<div class="seg"><i class="on">{t("All", "Все")} 8</i><i>{t("Soon", "Скоро")} 2</i><i>{t("Expired", "Истекли")} 1</i></div>
{row("ok", "Passport", "Паспорт", "Valid until Aug 2031", "Действует до авг 2031", "5 y", "5 л")}
{row("ok", "Seaman's book", "Паспорт моряка", "Valid until Mar 2029", "Действует до мар 2029", "2 y", "2 г")}
{row("ok", "STCW Basic Safety", "STCW Basic Safety", "Valid until Nov 2027", "Действует до ноя 2027", "11 m", "11 мес")}
{row("warn", "Medical certificate", "Медицинское заключение", "Valid until Feb 2027", "Действует до фев 2027", "75 d", "75 дн")}
{row("warn", "Advanced Fire Fighting", "Advanced Fire Fighting", "Valid until Jan 2027", "Действует до янв 2027", "40 d", "40 дн")}
{row("bad", "Yellow fever vaccination", "Вакцинация от жёлтой лихорадки", "Expired Oct 2026", "Истёк окт 2026", "Expired", "Истёк")}
<div class="tab"><span class="on">{t("Docs", "Документы")}</span><span>{t("Vessels", "Суда")}</span><span>{t("Ports", "Порты")}</span><span>{t("Calendar", "Календарь")}</span><span>{t("Letter", "Письмо")}</span></div>
</div>''')


def md_service():
    bars = [("2019", 38), ("2020", 62), ("2021", 80), ("2022", 55), ("2023", 92), ("2024", 100), ("2025", 74)]
    b = "".join(f'<b data-y="{y}" style="height:{h}%"></b>' for y, h in bars)
    return f'''<div class="screen md" role="img" aria-label="Marine Docs: sea service by year">
<div class="sb"><span>09:41</span><span>●●● ▮</span></div>
<div class="tt">{t("Sea service", "Морской стаж")}</div>
<div class="stat"><div><small>{t("Total", "Всего")}</small><b>6 {t("y", "л")} 4 {t("m", "мес")}</b></div><div><small>{t("As 3/O", "3-й пом.")}</small><b>2 {t("y", "г")} 9 {t("m", "мес")}</b></div></div>
<div class="bars">{b}</div>
<div class="row"><span class="dot ok"></span><div><b>M/T Demo Star</b><small>{t("Chief Officer · 6 m 12 d", "Ст. пом. · 6 мес 12 дн")}</small></div></div>
<div class="row"><span class="dot ok"></span><div><b>M/T Demo Pearl</b><small>{t("2nd Officer · 5 m 2 d", "2-й пом. · 5 мес 2 дн")}</small></div></div>
<div class="row"><span class="dot ok"></span><div><b>M/V Demo Trader</b><small>{t("3rd Officer · 7 m 20 d", "3-й пом. · 7 мес 20 дн")}</small></div></div>
<div class="tab"><span>{t("Docs", "Документы")}</span><span class="on">{t("Vessels", "Суда")}</span><span>{t("Ports", "Порты")}</span><span>{t("Calendar", "Календарь")}</span><span>{t("Letter", "Письмо")}</span></div>
</div>'''


def md_letter():
    return f'''<div class="screen md" role="img" aria-label="Marine Docs: cover letter preview">
<div class="sb"><span>09:41</span><span>●●● ▮</span></div>
<div class="tt">{t("Cover letter", "Сопроводительное письмо")}</div>
<div class="seg"><i class="on">{t("Classic", "Классика")}</i><i>{t("Short", "Краткое")}</i><i>{t("Formal", "Деловое")}</i></div>
<div class="paper"><h6>{t("Application for the position of Chief Officer", "Отклик на должность старшего помощника")}</h6>
<i></i><i></i><i class="s"></i><div style="height:8px"></div><i></i><i></i><i></i><i class="s"></i><div style="height:8px"></div><i></i><i class="s"></i></div>
<div class="stat"><div><small>PDF</small><b>{t("Export", "Экспорт")}</b></div><div><small>{t("Share", "Поделиться")}</small><b>→</b></div></div>
<div class="tab"><span>{t("Docs", "Документы")}</span><span>{t("Vessels", "Суда")}</span><span>{t("Ports", "Порты")}</span><span>{t("Calendar", "Календарь")}</span><span class="on">{t("Letter", "Письмо")}</span></div>
</div>'''


# ---------------------------------------------------------------- apps data
APPS = {
    "guardian": dict(
        name="Marpol Guardian", icon="icon-guardian.png", accent="", stores=(True, True),
        kicker=("MARPOL reference", "Справочник MARPOL"),
        tagline=("MARPOL compliance — made simple.", "Соблюдение MARPOL — просто."),
        blurb=("See MARPOL special areas on a sea chart, prepare record-book drafts, plan a rough route and time your fuel changeover — in one app, offline once the map is downloaded.",
               "Районы MARPOL на морской карте, черновики записей в журналы, примерный маршрут и расчёт смены топлива — в одном приложении, без интернета после загрузки карты."),
        chips=[("MARPOL map", "Карта MARPOL"), ("ECA / SECA", "ECA / SECA"), ("Record book drafts", "Черновики журналов"), ("Fuel changeover", "Смена топлива"), ("Route planner", "Маршрут"), ("Offline", "Офлайн")],
        platforms=("iPhone · Android soon", "iPhone · Android скоро"),
        title=("Marpol Guardian — MARPOL areas, record book drafts and fuel changeover for ship crews", "Marpol Guardian — районы MARPOL, черновики журналов и смена топлива для экипажей"),
        desc=("Marpol Guardian is a reference app for ship crews: MARPOL special areas and ECA on a sea chart, record book drafts, route planner and fuel changeover calculator. iPhone; Android coming soon.",
              "Marpol Guardian — справочник для экипажей: районы MARPOL и ECA на карте, черновики журналов, планировщик маршрута и расчёт смены топлива. iPhone; Android — скоро."),
        shots=[("mg-menu.jpg", "Home", "Главная"), ("mg-map.jpg", "MARPOL areas map", "Карта районов MARPOL"), ("mg-map-med.jpg", "Result for a position", "Результат для точки"),
               ("mg-books.jpg", "Record books", "Журналы"), ("mg-orb.jpg", "Draft entries", "Черновики записей"), ("mg-fuel.jpg", "Fuel changeover", "Смена топлива"), ("mg-convention.jpg", "MARPOL Convention", "Конвенция MARPOL")],
        features=[
            dict(img=("mg-map-med.jpg", "mg-map-med.jpg"), alt=("MARPOL areas on a sea chart", "Районы MARPOL на морской карте"),
                 h=("Know which rules apply — right where you are", "Какие правила действуют — прямо в вашей точке"),
                 p=("Tap the chart or enter coordinates and see the MARPOL area at that position, with a short summary of what applies.",
                    "Нажмите на карту или введите координаты — и увидите район MARPOL в этой точке с краткой сводкой требований."),
                 li=[("Special areas of Annexes I–VI and ECA/SECA zones", "Особые районы приложений I–VI и зоны ECA/SECA"),
                     ("Distance-from-land bands of 3, 12 and 50 nm", "Полосы удаления от берега: 3, 12 и 50 миль"),
                     ("Regional requirements for EU, US, UK, Canada and Australia — with sources", "Региональные требования ЕС, США, Великобритании, Канады и Австралии — со ссылками на источники"),
                     ("Works offline once the map region is downloaded", "Работает офлайн после загрузки региона карты")]),
            dict(img=("mg-orb.jpg", "mg-orb.jpg"), alt=("Record book draft entries", "Черновики записей журнала"), rev=True,
                 h=("Record book drafts that read like the real thing", "Черновики журналов — в привычном формате"),
                 p=("Prepare the wording, check it, then copy it by hand into the official paper book. Drafts never replace the record book.",
                    "Подготовьте формулировку, проверьте её и перепишите в официальный бумажный журнал. Черновик не заменяет журнал."),
                 li=[("Oil Record Book Part I and II, Cargo Record Book, Garbage Record Book", "Журнал нефтяных операций (ч. I и II), грузовой журнал, журнал мусора"),
                     ("Fields appear only when an operation needs them", "Поля появляются только там, где нужны для операции"),
                     ("Export to PDF or Excel — entries and backups stay on your device", "Экспорт в PDF и Excel — записи и копии остаются на вашем устройстве")]),
            dict(img=("mg-fuel.jpg", "mg-fuel.jpg"), alt=("Fuel changeover calculator", "Калькулятор смены топлива"),
                 h=("Time your fuel changeover before the ECA", "Рассчитайте смену топлива до входа в ECA"),
                 p=("Estimate when to start changing over — by distance or by volume — and plan a rough route between ports with the miles you spend inside an ECA.",
                    "Оцените, когда начинать смену — по расстоянию или по объёму — и спланируйте примерный маршрут с милями внутри ECA."),
                 li=[("Quick presets: HFO → MGO, ECA 0.5% → 0.1%, HSFO → LSFO", "Быстрые пресеты: HFO → MGO, ECA 0,5% → 0,1%, HSFO → LSFO"),
                     ("Rough distance and time between ports, GPX import/export", "Примерные расстояние и время между портами, импорт/экспорт GPX"),
                     ("Route from a photo of a passage plan", "Маршрут по фотографии планшета")]),
            dict(img=("mg-convention.jpg", "mg-convention.jpg"), alt=("MARPOL Convention reference", "Справка по Конвенции MARPOL"), rev=True,
                 h=("The Convention, one tap away", "Конвенция — в одно касание"),
                 p=("A short reference to MARPOL and its Annexes I–VI, with links to the official IMO materials for the full text.",
                    "Краткая справка по MARPOL и приложениям I–VI со ссылками на официальные материалы ИМО."),
                 li=[("Annex summaries: oil, NLS, packaged goods, sewage, garbage, air pollution", "Кратко по приложениям: нефть, ВЖВ, упаковка, сточные воды, мусор, загрязнение воздуха"),
                     ("Links to IMO news, circulars and the ratification status", "Ссылки на новости ИМО, циркуляры и статус ратификации")]),
        ],
        specs=[(("Platforms", "Платформы"), ("iPhone · Android soon", "iPhone · Android скоро")), (("Languages", "Языки"), ("EN · RU · FIL · ZH", "EN · RU · FIL · ZH")),
               (("Price", "Цена"), ("Free to download, 7-day trial", "Бесплатно, 7 дней пробного")), (("Then", "Далее"), ("Subscription or lifetime", "Подписка или «навсегда»")),
               (("Privacy", "Приватность"), ("No account, ads or developer servers", "Без аккаунта, рекламы и серверов разработчика")), (("Maps", "Карты"), ("Mapbox (iOS) · OpenFreeMap (Android)", "Mapbox (iOS) · OpenFreeMap (Android)"))],
        notice=("Marpol Guardian is for information only. It is not an official record book, is not affiliated with the IMO, classification societies or flag administrations, and must not be used for navigation or operational decisions. Distances are measured to the physical coastline, not to legal baselines. Always follow the official MARPOL text, your flag state requirements and the ship's SMS.",
                "Marpol Guardian носит справочный характер. Это не официальный журнал, приложение не связано с ИМО, классификационными обществами и администрациями флага и не предназначено для навигации и принятия эксплуатационных решений. Расстояния измеряются до физической береговой линии, а не до юридических исходных линий. Руководствуйтесь официальным текстом MARPOL, требованиями флага и СУБ судна."),
        legal=[("/privacy/", "Terms of Use and Privacy Policy", "Условия использования и политика конфиденциальности")],
        credits=("Map data: © Mapbox, © OpenStreetMap contributors (iOS); OpenFreeMap, © OpenMapTiles, © OpenStreetMap contributors (Android). Screenshots show the iOS app. Sources and licences are listed inside the app.",
                 "Данные карты: © Mapbox, © участники OpenStreetMap (iOS); OpenFreeMap, © OpenMapTiles, © участники OpenStreetMap (Android). На скриншотах — приложение для iOS. Источники и лицензии указаны в приложении."),
    ),
    "orb": dict(
        name="Oil Record Book", icon="icon-orb.png", accent="accent-orb", stores=(True, True),
        kicker=("MARPOL log drafts", "Черновики журналов MARPOL"),
        tagline=("MARPOL logs made simple.", "Журналы MARPOL — проще."),
        blurb=("Draft entries for the Oil Record Book (Part I and II) and the Cargo Record Book. Fill in a form, check the wording, print or export to PDF — then copy it into your paper book.",
               "Черновики записей для Журнала нефтяных операций (ч. I и II) и Грузового журнала. Заполните форму, проверьте текст, распечатайте или сохраните в PDF — и перепишите в бумажный журнал."),
        chips=[("Part I · Part II", "Часть I · Часть II"), ("Cargo Record Book (NLS)", "Грузовой журнал (ВЖВ)"), ("PDF · Excel · Backup", "PDF · Excel · Копия"), ("iPhone & iPad", "iPhone и iPad")],
        platforms=("iPhone · iPad · Android soon", "iPhone · iPad · Android скоро"),
        title=("Oil Record Book — draft MARPOL record book entries on iPhone and iPad", "Oil Record Book — черновики записей MARPOL на iPhone и iPad"),
        desc=("Oil Record Book helps ship crews draft entries for the MARPOL Oil Record Book Part I and II and the Cargo Record Book. Print or export to PDF and copy into the paper book. iPhone and iPad; Android coming soon.",
              "Oil Record Book помогает экипажам готовить черновики записей для Журнала нефтяных операций (ч. I и II) и Грузового журнала. Печать и PDF. iPhone и iPad; Android — скоро."),
        shots=[("orb-home", "Home", "Главная"), ("orb-detail", "Logbook details", "О журнале"), ("orb-log", "Entries log", "Записи"),
               ("orb-form", "Entry form", "Форма записи"), ("orb-print", "Print preview", "Предпросмотр печати"), ("orb-paywall", "Plans", "Тарифы")],
        features=[
            dict(img=("orb-form-en.jpg", "orb-form-ru.jpg"), alt=("Operation entry form", "Форма записи операции"),
                 h=("A form for every operation code", "Форма для каждого кода операции"),
                 p=("Forms follow the item numbers of the standard record book. Fields appear only when they are needed, and entries are generated in standard record-book English.",
                    "Формы повторяют нумерацию пунктов стандартного журнала. Поля появляются только по необходимости, а записи формируются на стандартном английском языке журналов."),
                 li=[("Part I (machinery spaces), Part II (cargo and ballast) and the Cargo Record Book (NLS)", "Часть I (машинные помещения), часть II (груз и балласт) и Грузовой журнал (ВЖВ)"),
                     ("Tank lists, cargo lists and crew saved once and reused", "Танки, грузы и экипаж сохраняются один раз и подставляются снова")]),
            dict(img=("orb-log-en.jpg", "orb-log-ru.jpg"), alt=("Entries log in record book layout", "Журнал записей в формате книги"), rev=True,
                 h=("Your entries, laid out like the book", "Записи — в разметке настоящего журнала"),
                 p=("See all entries in the familiar table — date, code, item number and record — ready to be copied line by line into the official book.",
                    "Все записи — в привычной таблице: дата, код, номер пункта и текст. Остаётся переписать их в официальный журнал."),
                 li=[("Edit, delete and review entries any time", "Правьте, удаляйте и просматривайте записи в любой момент"),
                     ("Dark theme for night watches", "Тёмная тема для ночной вахты")]),
            dict(img=("orb-print-en.jpg", "orb-print-ru.jpg"), alt=("Print preview marked DRAFT", "Предпросмотр печати с пометкой DRAFT"),
                 h=("Print it, export it, back it up", "Печать, экспорт, резервная копия"),
                 p=("Send an A4 page to the printer, save a PDF, export an Excel workbook or keep a JSON backup. Every printed page is clearly marked DRAFT — NOT AN OFFICIAL RECORD BOOK.",
                    "Отправьте страницу A4 на печать, сохраните PDF, выгрузите Excel или сделайте резервную копию в JSON. Каждая страница помечена: DRAFT — NOT AN OFFICIAL RECORD BOOK."),
                 li=[("A4 PDF, Excel workbook, JSON backup and restore", "PDF A4, книга Excel, резервная копия JSON и восстановление"),
                     ("Everything stays on your device — no account, no servers", "Всё остаётся на устройстве — без аккаунта и серверов")]),
            dict(img=("orb-paywall-en.jpg", "orb-paywall-ru.jpg"), alt=("Plans: free trial, subscription or lifetime", "Тарифы: пробный период, подписка или навсегда"), rev=True,
                 h=("Try everything free for 14 days", "14 дней — всё бесплатно"),
                 p=("No payment needed to start. After the trial choose a monthly subscription or a one-time lifetime purchase; prices are shown in the App Store before you buy.",
                    "Чтобы начать, оплата не нужна. После пробного периода выберите подписку на месяц или разовую покупку «навсегда»; цены показываются в App Store перед покупкой."),
                 li=[("Free to download, all features during the trial", "Бесплатная загрузка, все функции в пробный период"),
                     ("Cancel any time in your Apple ID settings", "Отмена в любой момент в настройках Apple ID")]),
        ],
        specs=[(("Platforms", "Платформы"), ("iPhone · iPad · Android soon", "iPhone · iPad · Android скоро")), (("Languages", "Языки"), ("EN · RU · FIL · ZH", "EN · RU · FIL · ZH")),
               (("Price", "Цена"), ("Free to download, 14-day trial", "Бесплатно, 14 дней пробного")), (("Then", "Далее"), ("Monthly or lifetime", "Месяц или «навсегда»")),
               (("Privacy", "Приватность"), ("No account, ads or developer servers", "Без аккаунта, рекламы и серверов разработчика")), (("Export", "Экспорт"), ("PDF · Excel · JSON", "PDF · Excel · JSON"))],
        notice=("Oil Record Book is a drafting aid. It is not an official or electronic record book and has no legal force. It is not affiliated with or approved by any classification society or flag administration. The paper record book remains the official record. Always follow the official MARPOL text, your flag state requirements and your ship's SMS.",
                "Oil Record Book — вспомогательный инструмент для черновиков. Это не официальный и не электронный журнал, юридической силы он не имеет. Приложение не связано с классификационными обществами и администрациями флага и не одобрено ими. Официальным остаётся бумажный журнал. Руководствуйтесь официальным текстом MARPOL, требованиями флага и СУБ судна."),
        legal=[("/oil-record-book/", "Oil Record Book — project page", "Oil Record Book — страница проекта"),
               ("/oil-record-book/legal.html", "Terms of Use", "Условия использования"),
               ("/oil-record-book/privacy.html", "Privacy Policy", "Политика конфиденциальности"),
               ("/oil-record-book/support.html", "Support", "Поддержка")],
    ),
    "marine-docs": dict(
        name="Marine Docs", icon="icon-marinedocs.png", accent="accent-md", stores=(True, True),
        kicker=("Seafarer's documents", "Документы моряка"),
        tagline=("Your seafarer documents, always at hand.", "Документы моряка — всегда под рукой."),
        blurb=("Keep certificates in one place, never miss an expiry date, count your sea service and write a cover letter in minutes. Scan with the camera — the app reads the dates for you.",
               "Все удостоверения в одном месте, ни одного пропущенного срока, учёт морского стажа и сопроводительное письмо за минуты. Сканируйте камерой — даты распознаются сами."),
        chips=[("Scan & OCR", "Скан и OCR"), ("Expiry reminders", "Напоминания о сроках"), ("Sea service", "Морской стаж"), ("Cover letter", "Письмо"), ("Face ID lock", "Защита Face ID")],
        platforms=("iPhone · Android soon", "iPhone · Android скоро"),
        title=("Marine Docs — seafarer documents, expiry reminders and sea service tracker", "Marine Docs — документы моряка, напоминания о сроках и учёт морского стажа"),
        desc=("Marine Docs stores seafarers' certificates, reads dates from a scan, reminds you before documents expire, tracks sea service and builds a cover letter. Coming soon.",
              "Marine Docs хранит документы моряка, распознаёт даты по скану, напоминает об истечении, считает морской стаж и готовит сопроводительное письмо. Скоро в магазинах."),
        features=[
            dict(mock="docs", alt=("Documents with expiry status", "Документы со статусом срока"),
                 h=("Every certificate, with its status at a glance", "Каждый документ — со статусом срока на виду"),
                 p=("Scan a document or import a PDF: the app reads the issue and expiry dates, the number and the issuing authority and fills the form for you.",
                    "Отсканируйте документ или импортируйте PDF: приложение распознает даты выдачи и окончания, номер и орган выдачи и заполнит форму."),
                 li=[("Colour status: green over 6 months, amber 3–6 months, red under 3, expired", "Цветовой статус: зелёный — более 6 мес., жёлтый — 3–6, красный — менее 3, истёк"),
                     ("Reminders 90, 30, 7 and 1 day before expiry", "Напоминания за 90, 30, 7 и 1 день до окончания"),
                     ("Multi-page scans, flag state, number and authority on one card", "Многостраничные сканы, флаг, номер и орган выдачи в одной карточке")]),
            dict(mock="service", alt=("Sea service by year", "Морской стаж по годам"), rev=True,
                 h=("Sea service counted for you", "Морской стаж считается сам"),
                 p=("Add vessels and contracts once. Marine Docs totals your service by rank, by year and overall — handy for every application form.",
                    "Добавьте суда и контракты один раз. Marine Docs суммирует стаж по должностям, по годам и в целом — удобно для любой анкеты."),
                 li=[("Service in days, months and years, with a calendar-year chart", "Стаж в днях, месяцах и годах с диаграммой по календарным годам"),
                     ("Ports-of-call database with search", "База портов захода с поиском")]),
            dict(mock="letter", alt=("Cover letter preview", "Предпросмотр сопроводительного письма"),
                 h=("A cover letter in minutes", "Сопроводительное письмо за минуты"),
                 p=("Pick one of five templates; your sea service is filled in automatically. Preview, copy, share or export to PDF.",
                    "Выберите один из пяти шаблонов — стаж подставится автоматически. Предпросмотр, копирование, отправка или экспорт в PDF."),
                 li=[("Summary PDF report and CSV export (opens in Excel)", "Сводный PDF-отчёт и CSV-экспорт (открывается в Excel)"),
                     ("Optional AI help for the letter — only with your consent, with identifying data removed", "Необязательный ИИ-помощник для письма — только с вашего согласия и без персональных данных")]),
        ],
        specs=[(("Platforms", "Платформы"), ("iPhone · Android soon", "iPhone · Android скоро")), (("Languages", "Языки"), ("RU · EN", "RU · EN")),
               (("Storage", "Хранение"), ("On your device", "На вашем устройстве")), (("Lock", "Защита"), ("Face ID / Touch ID", "Face ID / Touch ID")),
               (("Reminders", "Напоминания"), ("90 · 30 · 7 · 1 day", "90 · 30 · 7 · 1 день")), (("Price", "Цена"), ("Announced at launch", "Объявим к запуску"))],
        notice=("Marine Docs is a personal organiser. It does not issue or verify documents and is not an official register. The screens shown here are illustrations with fictional data.",
                "Marine Docs — личный органайзер. Он не выдаёт и не проверяет документы и не является официальным реестром. Экраны на этой странице — иллюстрации с вымышленными данными."),
        legal=[],
    ),
}


def md_mock(kind):
    return {"docs": md_docs, "service": md_service, "letter": md_letter}[kind]()


# ---------------------------------------------------------------- pages
def app_card(key, i):
    a = APPS[key]
    ios, android = a["stores"]
    if key == "guardian":
        vis = (phone(img("mg-map.jpg", "mg-map.jpg", "Marpol Guardian: MARPOL areas on a sea chart", "Marpol Guardian: районы MARPOL на карте"), "a") +
               phone(img("mg-fuel.jpg", "mg-fuel.jpg", "Marpol Guardian: fuel changeover calculator", "Marpol Guardian: расчёт смены топлива"), "b"))
    elif key == "orb":
        vis = (phone(img("orb-home-en.jpg", "orb-home-ru.jpg", "Oil Record Book: home screen", "Oil Record Book: главный экран"), "a") +
               phone(img("orb-log-en.jpg", "orb-log-ru.jpg", "Oil Record Book: entries log", "Oil Record Book: журнал записей"), "b"))
    else:
        vis = (phone(md_docs(), "a flat") + phone(md_service(), "b flat"))
    # fix: phone classes for duo
    vis = vis.replace('class="phone a', 'class="phone a').replace('class="phone b', 'class="phone b')
    chips = "".join(f"<li>{t(*c)}</li>" for c in a["chips"])
    return f'''<article class="app-card {a["accent"]} rv" id="{key}">
<div class="app-copy">
<div class="app-id"><img src="/assets/img/{a["icon"]}" alt="{a["name"]} icon" width="72" height="72" loading="lazy"><div><div class="k">{t(*a["kicker"])}</div><h3>{a["name"]}</h3></div></div>
<p class="tagline">{t(*a["tagline"])}</p>
<p class="muted">{t(*a["blurb"])}</p>
<ul class="chips">{chips}</ul>
{stores(key, ios, android)}
<div class="links"><a class="more" href="/{key}/">{t("Explore the app", "Подробнее о приложении")} {ic("arrow")}</a></div>
<p class="platforms">{t(*a["platforms"])}</p>
</div>
<div class="duo">{vis}</div>
</article>'''


def home():
    tiles = [
        ("lock", ("Private by design", "Приватность по умолчанию"), ("No accounts, no ads and no developer servers. Your entries and documents stay on your device; the developer does not receive them.", "Без аккаунтов, рекламы и серверов разработчика. Записи и документы остаются на вашем устройстве — разработчик их не получает.")),
        ("wifi-off", ("Ready for no signal", "Готовы к отсутствию связи"), ("Core features work offline once set up — at sea, in the engine room, anywhere the network is not. Map regions are downloaded in advance.", "Основные функции работают офлайн после настройки — в море, в машине, везде, где нет сети. Регионы карты загружаются заранее.")),
        ("globe", ("Your language", "На вашем языке"), ("English and Russian across the suite; Filipino and Chinese in Marpol Guardian and Oil Record Book.", "Английский и русский во всех приложениях; филиппинский и китайский — в Marpol Guardian и Oil Record Book.")),
        ("scale", ("Honest about limits", "Честно о границах"), ("Reference and drafting tools — never a substitute for the official text, the paper record book or your SMS.", "Справочные инструменты и черновики — не замена официальному тексту, бумажному журналу и СУБ судна.")),
    ]
    tl = "".join(f'<div class="tile rv"><div class="ic">{ic(i)}</div><h3>{t(*h)}</h3><p>{t(*p)}</p></div>' for i, h, p in tiles)
    cards = "".join(app_card(k, i) for i, k in enumerate(["guardian", "orb", "marine-docs"]))
    fan = (phone(img("orb-log-en.jpg", "orb-log-ru.jpg", "Oil Record Book entries log", "Oil Record Book: журнал записей", True), "p1") +
           phone(img("mg-map-med.jpg", "mg-map-med.jpg", "Marpol Guardian map of the Mediterranean MARPOL area", "Marpol Guardian: карта района MARPOL в Средиземном море", True), "p2") +
           phone(md_docs(), "p3 flat"))
    body = head("Tarkoz Marine — apps for ship crews: MARPOL, record book drafts, seafarer documents",
                "Tarkoz Marine — приложения для экипажей: MARPOL, черновики журналов, документы моряка",
                "Practical apps for ship crews: Marpol Guardian, Oil Record Book and Marine Docs. iPhone now, Android coming soon. In English and Russian.",
                "Практичные приложения для экипажей судов: Marpol Guardian, Oil Record Book и Marine Docs. iPhone — уже сейчас, Android — скоро. На русском и английском.", "/")
    body += header("home")
    body += f'''<section class="hero"><div class="wrap">{ROSE}
<div class="hero-grid">
<div>
<div class="eyebrow">{t("Apps for ship crews", "Приложения для экипажей судов")}</div>
<h1>{t("Tools for the crew.<br><em>Built for the sea.</em>", "Инструменты для экипажа.<br><em>Созданы для моря.</em>")}</h1>
<p class="lead">{t("MARPOL areas on a chart, record-book drafts and seafarer documents — three focused apps that work offline and keep your data on your device.",
                   "Районы MARPOL на карте, черновики журналов и документы моряка — три сфокусированных приложения, которые работают офлайн и хранят данные на вашем устройстве.")}</p>
<div class="hero-cta"><a class="btn" href="#apps">{t("Explore the apps", "Смотреть приложения")} {ic("arrow")}</a><a class="btn ghost" href="/support/">{t("Support", "Поддержка")}</a></div>
<ul class="hero-meta"><li>{ic("lock")}{t("No accounts or ads", "Без аккаунтов и рекламы")}</li><li>{ic("wifi-off")}{t("Offline-ready", "Готовы к офлайну")}</li><li>{ic("globe")}EN · RU</li></ul>
</div>
<div class="fan" aria-hidden="false">{fan}</div>
</div></div>{WAVES}</section>
<hr class="divider">
<section id="apps"><div class="wrap">
<div class="sec-head rv"><div class="eyebrow">{t("The suite", "Линейка")}</div><h2>{t("Three apps. One clear purpose each.", "Три приложения. У каждого — своя задача.")}</h2>
<p>{t("Pick the tool for the job — or use them together on the same watch.", "Выберите инструмент под задачу — или пользуйтесь всеми вместе.")}</p></div>
<div class="apps">{cards}</div></div></section>
<hr class="divider">
<section><div class="wrap">
<div class="sec-head rv"><div class="eyebrow">{t("Principles", "Принципы")}</div><h2>{t("Made the way a crew would want it", "Сделано так, как нужно экипажу")}</h2></div>
<div class="grid4">{tl}</div></div></section>
<hr class="divider">
<section id="support"><div class="wrap">
<div class="sec-head rv"><div class="eyebrow">{t("Support", "Поддержка")}</div><h2>{t("Questions, bugs, purchases", "Вопросы, ошибки, покупки")}</h2>
<p>{t("One inbox for all apps. Write to us — we read every message.", "Один адрес для всех приложений. Напишите нам — мы читаем каждое письмо.")}</p></div>
<div class="contact">
<div class="card rv"><h3>{t("Write to the developer", "Написать разработчику")}</h3>
<p class="muted">{t(f"Questions, bug reports, purchase or subscription help (developer {OWNER}). Please include your device model, iOS/Android version and app version.",
                    f"Вопросы, сообщения об ошибках, помощь с покупкой или подпиской (разработчик {OWNER}). Укажите модель устройства, версию iOS/Android и версию приложения.")}</p>
<a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
<div class="pills"><a href="/support/">{t("Help &amp; FAQ", "Помощь и FAQ")}</a><a href="/privacy/">{t("Privacy &amp; Terms", "Конфиденциальность и условия")}</a></div></div>
<div class="card rv"><h3>{t("Subscriptions &amp; purchases", "Подписки и покупки")}</h3>
<p class="muted">{t("Subscriptions are managed by Apple: <b>Settings &gt; Apple ID &gt; Subscriptions</b>. To restore a purchase on a new device use <b>Restore Purchases</b> on the paywall. Refunds are handled by Apple at <a href='https://reportaproblem.apple.com' rel='noopener'>reportaproblem.apple.com</a>.",
                    "Подписками управляет Apple: <b>Настройки &gt; Apple ID &gt; Подписки</b>. Чтобы вернуть покупку на новом устройстве, нажмите <b>«Восстановить покупки»</b> на экране оплаты. Возвраты рассматривает Apple на <a href='https://reportaproblem.apple.com' rel='noopener'>reportaproblem.apple.com</a>.")}</p></div>
</div></div></section>
'''
    body += footer()
    write("/index.html", body)


def app_page(key):
    a = APPS[key]
    ios, android = a["stores"]
    path = f"/{key}/"
    s = head(a["title"][0], a["title"][1], a["desc"][0], a["desc"][1], path)
    s += header(key)
    if key == "guardian":
        hero_vis = img("mg-map-med.jpg", "mg-map-med.jpg", "Marpol Guardian map", "Карта Marpol Guardian", True)
        hero_phone = phone(hero_vis, "hero-phone")
    elif key == "orb":
        hero_phone = phone(img("orb-home-en.jpg", "orb-home-ru.jpg", "Oil Record Book home", "Oil Record Book: главный экран", True), "hero-phone")
    else:
        hero_phone = phone(md_docs(), "hero-phone flat")
    s += f'''<section class="app-hero {a["accent"]}"><div class="wrap">{ROSE}
<div class="crumbs"><a href="/">Tarkoz Marine</a> / <a href="/#apps">{t("Apps", "Приложения")}</a> / {a["name"]}</div>
<div class="grid"><div>
<div class="app-id"><img src="/assets/img/{a["icon"]}" alt="{a["name"]} icon" width="96" height="96"><div><div class="k eyebrow" style="margin:0">{t(*a["kicker"])}</div></div></div>
<h1>{a["name"]}</h1>
<p class="lead" style="color:var(--sand);font-family:var(--serif);font-size:clamp(21px,2.6vw,28px);margin-bottom:10px">{t(*a["tagline"])}</p>
<p class="lead">{t(*a["blurb"])}</p>
{stores(key, ios, android)}
<p class="platforms">{t(*a["platforms"])}</p>
</div><div>{hero_phone}</div></div></div></section>
<section style="padding-top:30px"><div class="wrap">
'''
    for n, f in enumerate(a["features"]):
        if "mock" in f:
            vis = phone(md_mock(f["mock"]), "flat")
        else:
            vis = phone(img(f["img"][0], f["img"][1], f["alt"][0], f["alt"][1]))
        lis = "".join(f"<li>{t(*x)}</li>" for x in f["li"])
        rev = " rev" if f.get("rev") else ""
        s += f'''<div class="feature{rev} rv {a["accent"]}"><div class="f-copy"><div class="eyebrow">0{n + 1}</div><h3>{t(*f["h"])}</h3><p>{t(*f["p"])}</p><ul>{lis}</ul></div><div class="f-vis">{vis}</div></div>
'''
    s += '</div></section>'
    if "shots" in a:
        figs = ""
        for sh in a["shots"]:
            base, en, ru = sh
            if base.endswith(".jpg"):
                im = img(base, base, en, ru)
            else:
                im = img(base + "-en.jpg", base + "-ru.jpg", en, ru)
            figs += f'<figure>{phone(im)}<figcaption>{t(en, ru)}</figcaption></figure>'
        s += f'''<section style="padding-top:20px"><div class="wrap"><div class="sec-head rv"><div class="eyebrow">{t("Screens", "Экраны")}</div><h2>{t("A look inside", "Взгляд изнутри")}</h2></div>
<div class="gallery" tabindex="0" aria-label="Screenshots">{figs}</div></div></section>'''
    specs = "".join(f"<div><dt>{t(*k)}</dt><dd>{t(*v)}</dd></div>" for k, v in a["specs"])
    legal = "".join(f'<li><a href="{h}">{t(en, ru)}</a></li>' for h, en, ru in a["legal"])
    legal_block = (f'<div class="card rv"><h3>{t("Legal", "Документы")}</h3><ul class="legal-list">{legal}</ul></div>' if legal else
                   f'<div class="card rv"><h3>{t("Privacy", "Конфиденциальность")}</h3><p class="muted">{t("Your documents are stored on your device. The privacy policy will be published here at launch.", "Ваши документы хранятся на вашем устройстве. Политика конфиденциальности будет опубликована здесь к запуску.")}</p></div>')
    s += f'''<section style="padding-top:20px"><div class="wrap">
<div class="sec-head rv"><div class="eyebrow">{t("Details", "Детали")}</div><h2>{t("At a glance", "Коротко")}</h2></div>
<dl class="specs rv">{specs}</dl>
<div class="notice rv" style="margin-top:34px">{ic("alert")}<p>{t(*a["notice"])}</p></div>
{('<p class="muted small rv" style="margin-top:16px">' + t(*a["credits"]) + '</p>') if "credits" in a else ""}
<div class="contact" style="margin-top:34px">
<div class="card rv"><h3>{t("Need help?", "Нужна помощь?")}</h3><p class="muted">{t("Write to us with your device model, OS version and app version.", "Напишите нам, указав модель устройства, версию ОС и версию приложения.")}</p>
<a class="mail" href="mailto:{EMAIL}">{EMAIL}</a><div class="pills"><a href="/support/#{key}">{t("FAQ", "FAQ")}</a></div></div>
{legal_block}</div>
<div class="cta rv"><h2>{a["name"]}</h2><p>{t(*a["tagline"])}</p>{stores(key, ios, android)}</div>
</div></section>
'''
    s += footer()
    write(f"{path}index.html", s)


FAQ = [
    ("general", ("All apps", "Все приложения"), [
        (("Is my data sent anywhere?", "Куда отправляются мои данные?"),
         ("Marpol Guardian and Oil Record Book have no accounts and no developer servers: what you enter stays on your device. Marpol Guardian loads map tiles from third-party map services (Mapbox on iOS, OpenFreeMap on Android) and purchases go through the app store; those services work under their own privacy policies. Marine Docs also keeps documents on the device; its optional AI helper works only after you agree and sends text with identifying data removed.",
          "В Marpol Guardian и Oil Record Book нет аккаунтов и серверов разработчика: введённые данные остаются на устройстве. Marpol Guardian загружает фрагменты карты у сторонних сервисов (Mapbox на iOS, OpenFreeMap на Android), а покупки проходят через магазин приложений; эти сервисы работают по собственным политикам конфиденциальности. Marine Docs тоже хранит документы на устройстве; необязательный ИИ-помощник работает только с вашего согласия и получает текст без персональных данных.")),
        (("Can I use the apps for navigation or as the official record book?", "Можно ли использовать приложения для навигации или вместо официального журнала?"),
         ("No. They are reference and drafting tools. The paper record book is the official record, and navigation must rely on official charts and instruments.",
          "Нет. Это справочные инструменты и черновики. Официальный документ — бумажный журнал, а навигация должна опираться на официальные карты и приборы.")),
        (("How do I restore my purchase on a new phone?", "Как восстановить покупку на новом телефоне?"),
         ("iPhone/iPad: open the paywall and tap Restore Purchases, signed in with the same Apple ID. Android: sign in to the same Google account — Google Play restores purchases automatically.",
          "iPhone/iPad: откройте экран оплаты и нажмите «Восстановить покупки», войдя с тем же Apple ID. Android: войдите в тот же аккаунт Google — Google Play восстановит покупки автоматически.")),
        (("How do I cancel a subscription or ask for a refund?", "Как отменить подписку или вернуть деньги?"),
         ("Apple: Settings > Apple ID > Subscriptions; refunds at reportaproblem.apple.com. Google Play: Play Store > Payments &amp; subscriptions. The stores process payments — the developer never sees your card.",
          "Apple: Настройки > Apple ID > Подписки; возвраты — на reportaproblem.apple.com. Google Play: Play Маркет > Платежи и подписки. Платежи обрабатывают магазины — разработчик не видит данные вашей карты.")),
        (("How do I move my data to a new device?", "Как перенести данные на новое устройство?"),
         ("Make a backup in the app (Oil Record Book: Files and data > Save Backup), move the file and load it on the new device. Without a backup, data cannot be restored — it lives only on your device.",
          "Сделайте резервную копию в приложении (Oil Record Book: «Файлы и данные» > «Сохранить копию»), перенесите файл и загрузите его на новом устройстве. Без копии данные не восстановить — они хранятся только на вашем устройстве.")),
    ]),
    ("guardian", ("Marpol Guardian", "Marpol Guardian"), [
        (("Does the map work offline?", "Работает ли карта офлайн?"),
         ("Yes, once you download the map region with the gear button on the map screen.", "Да, после загрузки региона карты кнопкой-шестерёнкой на экране карты.")),
        (("How accurate are the area boundaries and distances?", "Насколько точны границы районов и расстояния?"),
         ("Boundaries are built from the Convention and IMO resolutions with rounding, and distances are measured to the physical coastline, not to legal baselines. Treat them as a guide and check official sources.",
          "Границы построены по Конвенции и резолюциям ИМО с округлением, а расстояния измеряются до физической береговой линии, а не до юридических исходных линий. Считайте их ориентиром и сверяйтесь с официальными источниками.")),
        (("How long is the free trial?", "Сколько длится пробный период?"),
         ("7 days with all features, no payment needed. Then choose a monthly, 3-month or yearly subscription, or a one-time lifetime purchase.", "7 дней со всеми функциями, без оплаты. Затем — подписка на месяц, 3 месяца или год либо разовая покупка «навсегда».")),
    ]),
    ("orb", ("Oil Record Book", "Oil Record Book"), [
        (("Why does every printed page say DRAFT?", "Почему на каждой странице написано DRAFT?"),
         ("Because the app prepares drafts only. Copy the entry by hand into the official paper record book — that book is the legal record.",
          "Потому что приложение готовит только черновики. Перепишите запись от руки в официальный бумажный журнал — именно он является юридическим документом.")),
        (("How long is the free trial?", "Сколько длится пробный период?"),
         ("14 days with all features, no payment needed. Then a monthly subscription or a one-time lifetime purchase.", "14 дней со всеми функциями, без оплаты. Затем — подписка на месяц или разовая покупка «навсегда».")),
        (("Which operations are covered?", "Какие операции охвачены?"),
         ("Every operation code of Oil Record Book Part I (machinery spaces) and Part II (cargo/ballast), and the Cargo Record Book for noxious liquid substances.",
          "Все коды операций Журнала нефтяных операций, часть I (машинные помещения) и часть II (груз/балласт), а также Грузовой журнал для вредных жидких веществ.")),
    ]),
    ("marine-docs", ("Marine Docs", "Marine Docs"), [
        (("When are expiry reminders sent?", "Когда приходят напоминания о сроках?"),
         ("90, 30, 7 and 1 day before a document expires — and you can set reminders per document.", "За 90, 30, 7 и 1 день до окончания срока; для отдельных документов напоминания настраиваются.")),
        (("Can the app lock my documents?", "Можно ли защитить документы?"),
         ("Yes — Face ID / Touch ID lock with auto-lock when the app goes to the background.", "Да — блокировка по Face ID / Touch ID с автоблокировкой при сворачивании приложения.")),
        (("When will it be in the stores?", "Когда приложение появится в магазинах?"),
         ("It is being tested now. The store buttons on this site switch on automatically when it is published.", "Сейчас идёт тестирование. Кнопки магазинов на сайте включатся автоматически после публикации.")),
    ]),
]


def support():
    s = head("Support — Tarkoz Marine apps", "Поддержка — приложения Tarkoz Marine",
             "Help for Marpol Guardian, Oil Record Book and Marine Docs: contact the developer, manage subscriptions, restore purchases and read the FAQ.",
             "Помощь по Marpol Guardian, Oil Record Book и Marine Docs: связь с разработчиком, подписки, восстановление покупок и FAQ.", "/support/")
    s += header("support")
    s += f'''<section class="app-hero" style="padding-bottom:10px"><div class="wrap"><div class="crumbs"><a href="/">Tarkoz Marine</a> / {t("Support", "Поддержка")}</div>
<div class="eyebrow">{t("Support", "Поддержка")}</div><h1>{t("How can we help?", "Чем помочь?")}</h1>
<p class="lead" style="margin-top:20px">{t("One place for all our apps: contact the developer, manage a subscription or find a quick answer.", "Одно место для всех наших приложений: связь с разработчиком, управление подпиской и быстрые ответы.")}</p></div></section>
<section style="padding-top:30px"><div class="wrap"><div class="contact">
<div class="card rv"><h3>{t("Contact the developer", "Связаться с разработчиком")}</h3>
<p class="muted">{t(f"Questions, bug reports, purchase or subscription help — developer {OWNER}. We read every message.", f"Вопросы, сообщения об ошибках, помощь с покупкой или подпиской — разработчик {OWNER}. Мы читаем каждое письмо.")}</p>
<a class="mail" href="mailto:{EMAIL}">{EMAIL}</a>
<p class="muted small" style="margin-top:18px">{t("To help us reproduce a problem, please include:", "Чтобы нам было проще воспроизвести проблему, укажите:")}</p>
<ol class="steps"><li>{t("the app name and its version (Settings &gt; About)", "название приложения и версию (Настройки &gt; О приложении)")}</li><li>{t("your device model and iOS / Android version", "модель устройства и версию iOS / Android")}</li><li>{t("what you did, what you expected and what happened", "что вы делали, чего ждали и что произошло")}</li></ol></div>
<div class="card rv"><h3>{t("Jump to", "Перейти")}</h3><div class="pills">
<a href="#general">{t("All apps", "Все приложения")}</a><a href="#guardian">Marpol Guardian</a><a href="#orb">Oil Record Book</a><a href="#marine-docs">Marine Docs</a></div>
<h3 style="margin-top:26px">{t("Legal", "Документы")}</h3><ul class="legal-list">
<li><a href="/privacy/">Marpol Guardian — {t("Terms &amp; Privacy", "Условия и конфиденциальность")}</a></li>
<li><a href="/oil-record-book/legal.html">Oil Record Book — {t("Terms", "Условия")}</a></li>
<li><a href="/oil-record-book/privacy.html">Oil Record Book — {t("Privacy", "Конфиденциальность")}</a></li></ul></div>
</div></div></section>
<section style="padding-top:20px"><div class="wrap">'''
    for sid, title, items in FAQ:
        qa = "".join(f'<details><summary>{t(*q)}</summary><div class="a"><p>{t(*a)}</p></div></details>' for q, a in items)
        s += f'<div class="rv" id="{sid}" style="margin-bottom:46px"><div class="eyebrow">FAQ</div><h2 style="font-size:clamp(26px,3vw,34px);margin-bottom:22px">{t(*title)}</h2><div class="faq">{qa}</div></div>'
    s += '</div></section>'
    s += footer()
    write("/support/index.html", s)


def not_found():
    s = head("Page not found — Tarkoz Marine", "Страница не найдена — Tarkoz Marine", "Page not found.", "Страница не найдена.", "/404.html")
    s += header("")
    s += f'''<section style="min-height:60vh;display:grid;place-items:center;text-align:center"><div class="wrap">
<div class="eyebrow" style="justify-content:center">404</div><h1>{t("Off the chart", "За пределами карты")}</h1>
<p class="lead" style="margin:20px auto 30px">{t("We could not find that page. Let's get you back to port.", "Такой страницы нет. Вернёмся в порт.")}</p>
<a class="btn" href="/">{t("Back to the home page", "На главную")}</a></div></section>'''
    s += footer()
    write("/404.html", s)


def sitemap():
    urls = ["/", "/guardian/", "/orb/", "/marine-docs/", "/support/", "/privacy/"]
    x = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + \
        "".join(f"  <url><loc>{SITE}{u}</loc></url>\n" for u in urls) + "</urlset>\n"
    write("/sitemap.xml", x)
    write("/robots.txt", f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n")


if __name__ == "__main__":
    home()
    for k in APPS:
        app_page(k)
    support()
    not_found()
    sitemap()
