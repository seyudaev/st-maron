# -*- coding: utf-8 -*-
"""Сборка статичного дизайн-прототипа: python _src/build.py"""
import calendar as pycal
import datetime as dt
import html
import json
import os
import sys

sys.path.insert(0, os.path.dirname(__file__))
from content import AKATHIST, ALBUMS, ANNOUNCEMENTS, CLERGY, LIFE, NEWS, PARISH, REFRAIN, SCHEDULE, SITE, TIMELINE  # noqa: E402

import admin  # noqa: E402
import brand  # noqa: E402

ROOT = os.path.normpath(os.path.join(os.path.dirname(__file__), ".."))
IMG = "assets/img/"

MONTHS_GEN = ["января", "февраля", "марта", "апреля", "мая", "июня", "июля", "августа", "сентября", "октября", "ноября", "декабря"]
MONTHS_NAME = ["Январь", "Февраль", "Март", "Апрель", "Май", "Июнь", "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь"]
DOW = ["понедельник", "вторник", "среда", "четверг", "пятница", "суббота", "воскресенье"]
DOW_SHORT = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]

e = lambda s: html.escape(str(s), quote=True)  # noqa: E731
D = lambda s: dt.date.fromisoformat(s)  # noqa: E731


def dstr(d):
    return f"{d.day} {MONTHS_GEN[d.month - 1]} {d.year}"


# ───────────────────────── иконки и знак ─────────────────────────
ICONS = {
    "home": '<path d="M4 11.5 12 4l8 7.5"/><path d="M6 10v9.5h12V10"/><path d="M10 19.5v-5h4v5"/>',
    "calendar": '<rect x="4" y="6" width="16" height="14" rx="2.5"/><path d="M4 10.5h16M8 3.5v5M16 3.5v5"/>',
    "news": '<rect x="4" y="5" width="16" height="14" rx="2.5"/><path d="M8 9h8M8 12.5h8M8 16h5"/>',
    "note": '<path d="M6 4h9l4 4v12H6z"/><path d="M15 4v4h4M9 12h6M9 15.5h6"/>',
    "more": '<circle cx="6" cy="12" r="1.2"/><circle cx="12" cy="12" r="1.2"/><circle cx="18" cy="12" r="1.2"/>',
    "menu": '<path d="M5 9h14M5 15h14"/>',
    "close": '<path d="M6 6l12 12M18 6L6 18"/>',
    "left": '<path d="M14.5 5.5 8 12l6.5 6.5"/>',
    "right": '<path d="M9.5 5.5 16 12l-6.5 6.5"/>',
    "phone": '<path d="M7 4.5h3l1.5 4-2 1.5a10.5 10.5 0 0 0 4.5 4.5l1.5-2 4 1.5v3c0 1-.9 1.9-1.9 1.8C10.7 17.9 6.1 13.3 5.2 6.4c-.1-1 .8-1.9 1.8-1.9z"/>',
    "mail": '<rect x="4" y="6" width="16" height="12" rx="2.5"/><path d="m5 8 7 5 7-5"/>',
    "pin": '<path d="M12 21s-6-5.6-6-10.2A6 6 0 0 1 18 10.8C18 15.4 12 21 12 21z"/><circle cx="12" cy="10.5" r="2"/>',
    "clock": '<circle cx="12" cy="12" r="8"/><path d="M12 7.5V12l3 2"/>',
    "send": '<path d="M20 4 4 11l5.5 2L12 19l3-5.5z"/><path d="M20 4 9.5 13"/>',
    "check": '<path d="m5 12.5 4.5 4.5L19 7.5"/>',
    "plus": '<path d="M12 5v14M5 12h14"/>',
    "edit": '<path d="M5 19h14M6 15.5 16.5 5l2.5 2.5L8.5 18z"/>',
    "coin": '<circle cx="12" cy="12" r="8"/><path d="M10 16V8h3.5a2.25 2.25 0 0 1 0 4.5H10M10 12.5H8.5M10 14.5H8.5"/>',
    "broom": '<path d="M15 4 10.5 9.5"/><path d="M10.5 9.5 15 14l-3.2 3.8c-2.8-.6-5-2.8-5.8-5.6z"/><path d="M9 13.5l-2.5 4.5M12 15.5l-1.6 3.6"/>',
    "candle": '<path d="M12 3.5c1.4 1.8 2.3 2.8 2.3 4.2a2.3 2.3 0 0 1-4.6 0c0-1.4.9-2.4 2.3-4.2z"/><rect x="9.5" y="12" width="5" height="7.5" rx="1"/><path d="M6.5 19.5h11"/>',
    "book": '<path d="M12 6.5C10.2 5 7.8 4.5 4.5 4.5v14c3.3 0 5.7.5 7.5 2 1.8-1.5 4.2-2 7.5-2v-14c-3.3 0-5.7.5-7.5 2z"/><path d="M12 6.5v14"/>',
    "heart": '<path d="M12 20s-7.5-4.6-7.5-10A4.3 4.3 0 0 1 12 7.6 4.3 4.3 0 0 1 19.5 10c0 5.4-7.5 10-7.5 10z"/>',
    "music": '<path d="M9 18.5V6l10-2v12.5"/><circle cx="6.5" cy="18.5" r="2.5"/><circle cx="16.5" cy="16.5" r="2.5"/>',
    "compass": '<circle cx="12" cy="12" r="8.5"/><path d="m15.2 8.8-1.8 4.6-4.6 1.8 1.8-4.6z"/>',
    "eye": '<path d="M3.5 12s3.2-5.5 8.5-5.5S20.5 12 20.5 12s-3.2 5.5-8.5 5.5S3.5 12 3.5 12z"/><circle cx="12" cy="12" r="2.6"/>',
    "trash": '<path d="M5.5 7.5h13M9.5 7.5V5h5v2.5M8 7.5l.8 12h6.4l.8-12M10.5 11v5M13.5 11v5"/>',
    "doc": '<path d="M6.5 4h8l3 3v13h-11z"/><path d="M9.5 11.5h5M9.5 15h5"/>',
    "image": '<rect x="4" y="5" width="16" height="14" rx="2.5"/><circle cx="9" cy="10" r="1.6"/><path d="m5 17 4.5-4.5 3 3 2.5-2.5 4 4"/>',
    "users": '<circle cx="9" cy="9" r="3.2"/><path d="M3.5 19.5c.6-3.4 2.8-5.3 5.5-5.3s4.9 1.9 5.5 5.3"/><circle cx="16.5" cy="8" r="2.5"/><path d="M16.5 13.4c2.3.2 3.8 1.9 4.2 4.6"/>',
    "settings": '<circle cx="12" cy="12" r="3"/><path d="M12 3.5v2.2M12 18.3v2.2M3.5 12h2.2M18.3 12h2.2M6 6l1.6 1.6M16.4 16.4 18 18M6 18l1.6-1.6M16.4 7.6 18 6"/>',
    "logout": '<path d="M14 4.5H6v15h8M10.5 12h10M17.5 9l3 3-3 3"/>',
    "layout": '<rect x="4" y="4" width="16" height="16" rx="2.5"/><path d="M4 10h16M10 10v10"/>',
    "copy": '<rect x="8" y="8" width="11" height="11" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>',
}


def icon(name, cls="icon"):
    return f'<svg class="{cls}" viewBox="0 0 24 24" aria-hidden="true">{ICONS[name]}</svg>'


SPRITE = ''


def mark(cls="", tone="green", prefix=""):
    """Утверждённый знак (монограмма с восьмиконечным крестом) из комплекта айдентики 3.0."""
    return (f'<img class="brand-mark {cls}" src="{prefix}assets/brand/maron-mark-{tone}.svg" alt="" width="562" height="655" decoding="async">')


def brand_link(tone="green", prefix=""):
    return (f'<a class="brand" href="{prefix}index.html">{mark(tone=tone, prefix=prefix)}<span><span class="brand-name">Храм преподобного Марона<br>Пустынника Сирийского</span>'
            '<span class="brand-sub">в Старых Панех, на Якиманке</span></span></a>')


def write_favicon():
    """Favicon: тот же знак без полей, вписанный в квадрат (форма не меняется)."""
    src = os.path.join(ROOT, "assets", "brand", "maron-mark-green.svg")
    with open(src, encoding="utf-8") as f:
        svg = f.read()
    svg = svg.replace('viewBox="-12 -12 562 655"', 'viewBox="-46.5 0 631 631"', 1).replace(' role="img" aria-label="Монограмма храма преподобного Марона"', "", 1)
    with open(os.path.join(ROOT, "assets", "img", "favicon.svg"), "w", encoding="utf-8") as f:
        f.write(svg)


def img(src, alt, w, h, cls="", loading="lazy"):
    ld = f' loading="{loading}"' if loading else ""
    return f'<img src="{src}" alt="{e(alt)}" width="{w}" height="{h}" decoding="async"{ld}>'


# ───────────────────────── расписание ─────────────────────────
def tmin(t):
    h, m = t.split(":")
    return int(h) * 60 + int(m)


def day_block(day):
    d = D(day["d"])
    badge = f'<span class="day-badge">{e(day["badge"])}</span>' if day.get("badge") else ""
    ticks, services, n = "", "", 0
    for s in day["sv"]:
        if s["t"]:
            x = max(0, min(100, (tmin(s["t"]) - 360) / 1080 * 100))
            ticks += f'<span class="tick" style="--x:{x:.2f}%;--i:{n}"><span class="tick-time">{e(s["t"])}</span></span>'
            n += 1
        cls = "service" + ("" if s["t"] else " service-no-time")
        note = f'<span class="service-note">{e(s["p"])}</span>' if s["p"] else ""
        services += (f'<li class="{cls}"><time class="service-time">{e(s["t"]) or "—"}</time>'
                     f'<div><span class="service-name">{e(s["n"])}</span>{note}</div></li>')
    cols = " cols" if len(day["sv"]) > 2 else ""
    return (f'<div class="day day--{len(day["sv"])}" data-date="{day["d"]}" data-dow="{d.weekday()}" data-title="{DOW[d.weekday()]}, {d.day} {MONTHS_GEN[d.month - 1]}" hidden>'
            f'<p class="day-feast">{badge}{e(day["note"])}</p>'
            '<div class="ribbon" aria-hidden="true"><div class="ribbon-track"><span class="ribbon-bar"></span>'
            '<span class="ribbon-elapsed" hidden></span>' + ticks +
            '<span class="now" hidden></span><span class="now-label" hidden>сейчас</span></div></div>'
            f'<ol class="services{cols}">{services}</ol></div>')


def day_browser():
    blocks = "".join(day_block(d) for d in SCHEDULE)
    today = dt.date.today()
    shown = next((D(d["d"]) for d in SCHEDULE if d["d"] == today.isoformat()), D(SCHEDULE[0]["d"]))
    fallback = f"{DOW[shown.weekday()]}, {shown.day} {MONTHS_GEN[shown.month - 1]}"
    return (f'<div class="day-browser" data-first="{SCHEDULE[0]["d"]}" data-last="{SCHEDULE[-1]["d"]}">'
            f'<div class="day-switch"><p class="day-title" data-role="title">{fallback}</p>'
            f'<div class="day-nav"><button type="button" class="icon-btn" data-day="prev" aria-label="Предыдущий день">{icon("left")}</button>'
            f'<button type="button" class="icon-btn" data-day="next" aria-label="Следующий день">{icon("right")}</button></div></div>'
            '<div data-role="days">' + blocks + '</div></div>')


def month_cal(year, month, has_data):
    first = dt.date(year, month, 1)
    lead = (first.weekday())  # Monday first
    days = pycal.monthrange(year, month)[1]
    cells = "".join(f'<span class="cal-dow{" is-sun" if i == 6 else ""}">{DOW_SHORT[i]}</span>' for i in range(7))
    cells += '<span class="cal-day is-empty" aria-hidden="true"></span>' * lead
    for day in range(1, days + 1):
        iso = f"{year}-{month:02d}-{day:02d}"
        d = dt.date(year, month, day)
        cls = ["cal-day"]
        if d.weekday() == 6:
            cls.append("is-sun")
        rec = has_data.get(iso)
        if rec:
            if rec.get("feast"):
                cls.append("is-feast")
        else:
            cls.append("is-off")
        cells += f'<button type="button" class="{" ".join(cls)}" data-date="{iso}" aria-label="{d.day} {MONTHS_GEN[month - 1]}"' \
                 + ("" if rec else " disabled") + f'><span class="cal-num">{day}</span></button>'
    return (f'<div class="cal-month" data-month="{year}-{month:02d}" hidden>'
            f'<div class="cal-top"><p class="cal-title">{MONTHS_NAME[month - 1]} {year}</p>'
            f'<div class="cal-nav"><button type="button" class="icon-btn" data-cal="prev" aria-label="Предыдущий месяц">{icon("left")}</button>'
            f'<button type="button" class="icon-btn" data-cal="next" aria-label="Следующий месяц">{icon("right")}</button></div></div>'
            f'<div class="cal-grid">{cells}</div></div>')


def month_table(year, month):
    rows = ""
    for day in SCHEDULE:
        d = D(day["d"])
        if d.year != year or d.month != month:
            continue
        sv = "".join(
            f'<li><time>{e(s["t"]) or "—"}</time><div>{e(s["n"])}'
            + (f'<span class="p">{e(s["p"])}</span>' if s["p"] else "") + "</div></li>"
            for s in day["sv"])
        badge = f' <span class="day-badge">{e(day["badge"])}</span>' if day.get("badge") else ""
        rows += (f'<tr class="{"is-sun" if d.weekday() == 6 else ""}"><td>{DOW_SHORT[d.weekday()]}<small>{d.day} {MONTHS_GEN[d.month - 1]}</small></td>'
                 f'<td class="note">{e(day["note"])}{badge}</td><td><ol class="sv">{sv}</ol></td></tr>')
    return (f'<table class="month-table"><caption>{MONTHS_NAME[month - 1]} {year}</caption>'
            '<thead><tr><th scope="col">День</th><th scope="col">Память</th><th scope="col">Богослужения</th></tr></thead>'
            f'<tbody>{rows}</tbody></table>')


# ───────────────────────── общие блоки ─────────────────────────
NAV = [("schedule", "raspisanie.html", "Расписание"), ("hram", "hram.html", "О храме"),
       ("maron", "maron.html", "Преподобный Марон"), ("news", "novosti.html", "Новости"),
       ("prihod", "prihod.html", "Приход"), ("kontakty", "kontakty.html", "Контакты")]

MENU = [
    ("Храм", [("hram", "hram.html", "О храме"), ("maron", "maron.html", "Преподобный Марон"),
              ("duhovenstvo", "duhovenstvo.html", "Духовенство"), ("schedule", "raspisanie.html", "Расписание богослужений"),
              ("kontakty", "kontakty.html", "Контакты и как добраться")]),
    ("Жизнь прихода", [("news", "novosti.html", "Новости и анонсы"), ("", "prihod.html#shkola", "Воскресная школа"),
                       ("", "prihod.html#klub", "Молодёжный клуб «Маронцы»"), ("", "prihod.html#social", "Социальное служение"),
                       ("", "prihod.html#kursy", "Курсы церковного пения"), ("", "prihod.html#palomnichestvo", "Паломничества и дача"),
                       ("gallery", "fotogalerei.html", "Фотогалереи")]),
]


def header(active):
    nav = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{e(label)}</a>' for key, href, label in NAV)
    return (f'<header class="site-header"><div class="wrap header-inner">{brand_link()}'
            f'<nav class="site-nav" aria-label="Главное меню">{nav}</nav>'
            '<div class="header-actions">'
            f'<a class="btn btn-primary btn-sm header-cta" href="treby.html">Подать записку</a>'
            f'<button type="button" class="menu-btn" aria-expanded="false" aria-controls="menu-sheet" aria-label="Открыть меню">{icon("menu")}</button>'
            '</div></div></header>')


def menu_sheet(active):
    groups = ""
    for title, items in MENU:
        links = "".join(
            f'<a class="menu-link" href="{href}"{" aria-current=\"page\"" if key == active else ""}>{e(label)}{icon("right")}</a>'
            for key, href, label in items)
        groups += f'<div class="menu-group"><p class="menu-group-title">{e(title)}</p>{links}</div>'
    return (f'<div class="menu-sheet" id="menu-sheet" aria-label="Меню" role="dialog" aria-modal="true">'
            f'<div class="menu-sheet-head">{brand_link()}'
            f'<button type="button" class="menu-btn" aria-label="Закрыть меню">{icon("close")}</button></div>'
            f'<nav>{groups}</nav>'
            '<div class="menu-actions"><a class="btn btn-primary" href="treby.html">Подать записку</a>'
            '<a class="btn btn-secondary" href="pomoshh.html">Помощь храму</a></div></div>')


def tabbar(active):
    items = [("home", "index.html", "Главная", "home"), ("schedule", "raspisanie.html", "Расписание", "calendar"),
             ("news", "novosti.html", "Новости", "news"), ("treby", "treby.html", "Записка", "note")]
    links = "".join(
        f'<a href="{href}"{" aria-current=\"page\"" if key == active else ""}>{icon(ic)}<span>{e(label)}</span></a>'
        for key, href, label, ic in items)
    return (f'<nav class="tabbar" aria-label="Основные разделы">{links}'
            f'<button type="button" aria-haspopup="dialog" aria-controls="menu-sheet">{icon("more")}<span>Ещё</span></button></nav>')


def footer(no_gap=False):
    cols = [("Храм", [("О храме", "hram.html"), ("Преподобный Марон", "maron.html"), ("Духовенство", "duhovenstvo.html"),
                      ("Расписание богослужений", "raspisanie.html"), ("Контакты", "kontakty.html")]),
            ("Жизнь прихода", [("Новости и анонсы", "novosti.html"), ("Воскресная школа", "prihod.html#shkola"),
                               ("Молодёжный клуб", "prihod.html#klub"), ("Социальное служение", "prihod.html#social"),
                               ("Курсы церковного пения", "prihod.html#kursy"), ("Фотогалереи", "fotogalerei.html")])]
    col_html = "".join(
        f'<div><p class="foot-title">{e(t)}</p><ul class="foot-list">' + "".join(f'<li><a href="{h}">{e(l)}</a></li>' for l, h in items) + "</ul></div>"
        for t, items in cols)
    return (f'<footer class="site-footer{" no-gap" if no_gap else ""}"><div class="wrap">'
            f'<div class="foot-grid"><div>{brand_link(tone="cream")}'
            f'<p class="foot-text">{e(SITE["address"])}.<br>{e(SITE["metro"])}.</p></div>'
            f'<div><p class="foot-title">Богослужения</p><ul class="foot-list">'
            '<li><p class="foot-text">Обычно литургия совершается в 8:00, в воскресенье — в 7:00 и 9:30. Вечернее богослужение — в 17:00.</p></li>'
            '<li><a href="raspisanie.html">Смотреть расписание</a></li>'
            '<li><a href="treby.html">Подать записку</a></li><li><a href="pomoshh.html">Помощь храму</a></li></ul></div>'
            f'{col_html}</div>'
            f'<ul class="foot-contacts"><li><a href="{SITE["phone_href"]}">{icon("phone")}{e(SITE["phone"])}</a></li>'
            f'<li><a href="mailto:{SITE["email"]}">{icon("mail")}{e(SITE["email"])}</a></li>'
            f'<li><a href="{SITE["telegram"]}" rel="noopener">{icon("send")}Telegram</a></li>'
            f'<li><a href="{SITE["max"]}" rel="noopener">{icon("send")}MAX</a></li></ul>'
            '<div class="foot-bottom"><p>© 2026 Храм преподобного Марона Пустынника Сирийского</p>'
            '<p>Русская Православная Церковь. Московская епархия.</p></div>'
            '</div></footer>')


def page(path, title, body, active="", desc="", body_class="", head="", no_gap=False, base=""):
    full = f"{title} — {SITE['name']}" if title != SITE["name"] else f"{SITE['name']} в Старых Панех"
    out = (f'<!DOCTYPE html>\n<html lang="ru">\n<head>\n<meta charset="utf-8">\n'
           + (f'<base href="{base}">\n' if base else "")
           + '<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">\n'
           f'<title>{e(full)}</title>\n<meta name="description" content="{e(desc)}">\n'
           '<meta name="theme-color" content="#F7F4EC">\n'
           '<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">\n'
           '<link rel="apple-touch-icon" href="assets/img/icon-180.png">\n'
           '<link rel="preload" href="assets/fonts/CormorantGaramond-cyrillic.woff2" as="font" type="font/woff2" crossorigin>\n'
           '<link rel="preload" href="assets/fonts/GolosText-cyrillic.woff2" as="font" type="font/woff2" crossorigin>\n'
           f'<link rel="stylesheet" href="assets/css/style.css">\n{head}</head>\n'
           f'<body class="{body_class}">\n{SPRITE}\n<a class="skip-link" href="#main">Перейти к содержанию</a>\n'
           f'{header(active)}\n<main id="main">\n{body}\n</main>\n{footer(no_gap)}\n{tabbar(active)}\n{menu_sheet(active)}\n'
           '<dialog class="lightbox" aria-label="Просмотр фотографии"><figure><img alt=""><figcaption></figcaption></figure>'
            f'<button type="button" class="icon-btn lightbox-close" aria-label="Закрыть">{icon("close")}</button>'
            f'<button type="button" class="icon-btn lightbox-prev" aria-label="Предыдущая фотография">{icon("left")}</button>'
            f'<button type="button" class="icon-btn lightbox-next" aria-label="Следующая фотография">{icon("right")}</button></dialog>\n'
           '<script src="assets/js/main.js" defer></script>\n</body>\n</html>\n')
    write(path, out)


def write(path, text):
    full = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(os.path.join(ROOT, path)) or ROOT, exist_ok=True)
    with open(full, "w", encoding="utf-8", newline="\n") as f:
        f.write(text)
    print(f"  {path:28} {len(text) // 1024:4} КБ")


def page_head(title, lead="", media=""):
    m = f'<div>{media}</div>' if media else ""
    return (f'<header class="page-head"><div class="wrap page-head-grid"><div><h1>{e(title)}</h1>'
            f'{f"<p class=\"lead\">{lead}</p>" if lead else ""}</div>{m}</div></header>')


def news_card(n):
    d = D(n["date"])
    return (f'<a class="news-card" href="novost.html"><div class="news-photo">{img(n["img"], "", 450, 338)}</div>'
            f'<time class="news-date" datetime="{n["date"]}">{d.day} {MONTHS_GEN[d.month - 1]} {d.year}</time>'
            f'<h3 class="news-title">{e(n["title"])}</h3><p class="news-excerpt">{e(n["excerpt"])}</p></a>')


def ann_item(a, href="novosti.html#anonsy"):
    return (f'<li class="ann"><h3 class="ann-title">{e(a["title"])}</h3><p class="ann-text">{e(a["text"])}</p>'
            f'<a class="ann-more" href="{href}" aria-label="{e(a["title"])}: подробнее">{icon("right")}</a></li>')


def choice(name, options, default=0, cls=""):
    out = ""
    for i, (val, label) in enumerate(options):
        fid = f"{name}-{i}"
        out += (f'<input type="radio" id="{fid}" name="{name}" value="{e(val)}"{" checked" if i == default else ""}>'
                f'<label for="{fid}">{e(label)}</label>')
    return f'<div class="choice {cls}">{out}</div>'


# ───────────────────────── страницы ─────────────────────────
PORTRAIT = "--portrait" in sys.argv  # закрытое дизайн-превью с образом преподобного; по умолчанию — достоверная икона


def saint_media():
    """Блок жития: в открытом варианте — достоверная икона в арке, в закрытом превью — образ целиком, с полями и подписью."""
    if PORTRAIT:
        return ('<figure class="portrait">' + img("assets/brand/maron-portrait.webp", "Преподобный Марон, пустынник Сирийский", 1136, 1385)
                + '<figcaption>Преподобный Марон, пустынник Сирийский. Художественный образ — до согласования с храмом</figcaption></figure>')
    return f'<figure class="arch arch-34">{img(IMG + "icons/01.jpg", "Икона преподобного Марона, пустынника Сирийского", 900, 1231)}</figure>'


def home_sections():
    cards = "".join(news_card(n) for n in NEWS[:6])
    anns = "".join(ann_item(a) for a in ANNOUNCEMENTS[:5])
    news = (f'<section class="section"><div class="wrap"><div class="home-ann"><div>'
            '<div class="section-head"><h2>Новости прихода</h2><a class="text-link" href="novosti.html">Все новости</a></div>'
            f'<div class="news-grid">{cards}</div></div>'
            f'<aside class="panel"><div class="section-head"><h2>Анонсы</h2></div><ul class="ann-list">{anns}</ul>'
            '<p class="panel-foot"><a class="text-link" href="novosti.html#anonsy">Все анонсы</a></p></aside></div></div></section>')
    tiles = "".join(
        f'<a class="tile" href="prihod.html#{t["id"]}"><div class="tile-photo">{img(t["img"], "", 640, 480)}</div>'
        f'<span class="tile-icon">{icon(t.get("icon", "doc"))}</span>'
        f'<p class="tile-title">{e(t["title"])}</p><p class="tile-text">{e(t["text"])}</p></a>' for t in PARISH)
    parish = (f'<section class="section section-sky"><div class="wrap">'
              '<div class="section-head"><div><h2>Большая семья маленького храма</h2>'
              '<p>Воскресная школа, молодёжный клуб, социальное служение, курсы церковного пения и паломничества — приход живёт не только на богослужении.</p></div>'
              '<a class="text-link" href="prihod.html">О жизни прихода</a></div>'
              f'<div class="tiles">{tiles}</div></div></section>')
    saint = (f'<section class="section"><div class="wrap split"><div class="split-media">' + saint_media() + '</div>'
             '<div><h2>Преподобный Марон, пустынник Сирийский</h2>'
             f'<div class="prose"><p>{e(LIFE)}</p><p>Память преподобного Марона совершается 14 (27) февраля — это престольный праздник нашего храма.</p></div>'
             '<div class="split-actions"><a class="btn btn-secondary" href="maron.html">Житие и акафист</a></div></div></div></section>')
    pics = [("church/01.jpg", "Храм с колокольней в XIX веке", "Таким храм был до 1930 года"),
            ("church/24.jpg", "Храм после реставрации", "Таким храм стал после возвращения Церкви")]
    stack = "".join(
        f'<figure><div class="arch arch-34">{img(IMG + p, c, 900, 1200)}</div><figcaption><b>{e(c)}</b><br>{e(t)}</figcaption></figure>'
        for p, c, t in pics)
    church = (f'<section class="section section-sky"><div class="wrap split split--flip"><div>'
              '<h2>Храм в Старых Панех</h2>'
              '<div class="prose"><p>Первое упоминание о храме Благовещения «что в Бабьем городке» встречается в 1642 году, в царствование Михаила Фёдоровича. '
              'В 1731–1747 годах был возведён каменный храм с колокольней, в 1930-м храм закрыли, а в 1992 году здание возвратили Церкви и восстановили.</p>'
              '<p>Сегодня это небольшой храм в центре Москвы, куда приходят семьями — на литургию, в воскресную школу и на приходские праздники.</p></div>'
              '<div class="split-actions"><a class="btn btn-secondary" href="hram.html">История храма</a>'
              '<a class="text-link" href="duhovenstvo.html">Духовенство</a></div></div>'
              f'<div class="split-media arch-pair">{stack}</div></div></section>')
    help_ = ('<section class="section"><div class="wrap"><div class="band on-dark"><div><h2>Помощь храму</h2>'
             '<p>У каждого есть возможность поддержать приход — пожертвованием, трудом или молитвой. Записку о здравии или упокоении можно подать в храме или на сайте.</p></div>'
             '<div class="band-actions"><a class="btn btn-primary" href="pomoshh.html">Помочь храму</a>'
             '<a class="btn btn-quiet" href="treby.html">Подать записку</a></div></div></div></section>')
    return news + parish + saint + church + help_


def home():
    hero = (f'<section class="hero"><div class="wrap hero-grid"><div>'
            '<h1 class="display">Храм преподобного Марона Пустынника Сирийского</h1>'
            f'<p class="hero-place">{e(SITE["place"])}</p>{day_browser()}'
            '<div class="hero-actions"><a class="btn btn-primary" href="raspisanie.html">Расписание на месяц</a>'
            '<a class="btn btn-secondary" href="treby.html">Подать записку</a>'
            '<a class="text-link" href="kontakty.html">Как добраться</a></div></div>'
            f'<figure class="hero-figure arch arch-45">{img(IMG + "church/24.jpg", "Храм преподобного Марона Пустынника Сирийского в Старых Панех", 900, 1095, loading="")}</figure>'
            '</div></section>')
    page("index.html", SITE["name"], hero + home_sections(), "home",
         "Храм преподобного Марона Пустынника Сирийского в Старых Панех: расписание богослужений, новости прихода, воскресная школа, социальное служение.",
         body_class="page-home", no_gap=True)


def schedule_pages():
    has = {d["d"]: d for d in SCHEDULE}
    cals = "".join(month_cal(2026, 11, has)) + "".join(month_cal(2026, 12, has)) + "".join(month_cal(2027, 1, has)) + "".join(month_cal(2027, 2, has))
    weekly = [("Вторник, 18:00", "Молебен о болящих перед иконой «Всецарица»"),
              ("Среда, 19:00", "Молебен о семье святых Петра и Февронии"),
              ("Четверг, 18:30", "Молебен с акафистом перед иконой «Неупиваемая Чаша»"),
              ("Пятница, 18:00", "Вечерня с акафистом Богородице"),
              ("Воскресенье, 16:00", "Молебен с акафистом преподобному Марону")]
    wk = "".join(f'<li><b>{e(a)}</b><span>{e(b)}</span></li>' for a, b in weekly)
    body = (page_head("Расписание богослужений", "Расписание опубликовано с 1 декабря 2026 года по 1 января 2027 года. Нажмите на день в календаре, чтобы увидеть службы.")
            + '<section class="wrap sched"><div class="box">' + cals +
            '<ul class="cal-legend"><li><i></i>Праздник и всенощное бдение</li><li><i class="lg-ring"></i>Сегодня</li></ul></div>'
            f'<div class="box sched-day-box">{day_browser()}</div>'
            f'<div class="aside-box weekly"><h2>Каждую неделю</h2><p>Молебны и акафисты по расписанию на декабрь.</p><ul class="weekly-list">{wk}</ul></div>'
            f'<div class="aside-box"><h2>Церковная лавка</h2><p>Записки принимают в церковной лавке.</p><dl><dt>Пн–Сб</dt><dd>10:00–19:00, обед 14:00–14:40</dd><dt>Воскресенье</dt><dd>9:30–17:00</dd></dl>'
            f'<p class="mt-l"><a class="text-link" href="{SITE["phone_href"]}">{e(SITE["phone"])}</a></p></div></section>'
            '<section class="wrap mt-l"><h2>Расписание на месяц</h2>' + month_table(2026, 12) + month_table(2027, 1) + '</section>')
    page("raspisanie.html", "Расписание богослужений", body, "schedule",
         "Расписание богослужений храма преподобного Марона Пустынника Сирийского на декабрь 2026 года.")


def news_pages():
    cards = "".join(news_card(n) for n in NEWS)
    anns = "".join(
        f'<a class="news-card news-card--text" href="novosti.html#anonsy"><time class="news-date">Анонс</time>'
        f'<h3 class="news-title">{e(a["title"])}</h3><p class="news-excerpt">{e(a["text"])}</p></a>' for a in ANNOUNCEMENTS)
    body = (page_head("Новости и анонсы", "События, праздники и повседневная жизнь прихода храма преподобного Марона.")
            + '<section class="wrap"><div class="tabs" role="tablist" aria-label="Тип материалов">'
            '<button type="button" role="tab" id="tab-news" aria-selected="true" aria-controls="panel-news">Новости</button>'
            '<button type="button" role="tab" id="tab-ann" aria-selected="false" aria-controls="panel-ann" tabindex="-1">Анонсы</button></div>'
            f'<div id="panel-news" role="tabpanel" aria-labelledby="tab-news"><div class="news-grid">{cards}</div></div>'
            f'<div id="panel-ann" role="tabpanel" aria-labelledby="tab-ann"><div class="news-grid">{anns}</div></div></section>')
    page("novosti.html", "Новости и анонсы", body, "news", "Новости и анонсы прихода храма преподобного Марона Пустынника Сирийского.")

    n = NEWS[1]
    d = D(n["date"])
    more = "".join(news_card(x) for x in (NEWS[0], NEWS[2]))
    article = (f'<header class="page-head"><div class="wrap"><div class="article-head">'
               f'<p class="article-meta"><time datetime="{n["date"]}">{dstr(d)}</time><span class="tag">Праздник</span><span class="tag">Покровское</span></p>'
               f'<h1>{e(n["title"])}</h1><p class="article-lead">{e(n["excerpt"])}</p></div></div></header>'
               f'<section class="wrap"><figure class="article-photo">{img(n["img"], "Крестный ход вокруг Покровского храма в деревне Покровское", 900, 600, loading="")}'
               '<figcaption>Покровский храм в деревне Покровское, день памяти блаженного Василия Московского.</figcaption></figure>'
               f'<div class="article-body"><div class="prose">{n["body"]}</div>'
               '<div class="article-foot"><a class="text-link" href="novosti.html">Все новости</a></div></div></section>'
               f'<section class="section"><div class="wrap"><div class="section-head"><h2>Ещё из жизни прихода</h2><a class="text-link" href="novosti.html">Все новости</a></div>'
               f'<div class="news-grid">{more}</div></div></section>')
    page("novost.html", n["title"], article, "news", n["excerpt"])


def hram_page():
    history = (
        "<p>Первое упоминание о <b>храме преподобного Марона Пустынника (Благовещения) в Старых Панех</b> встречается в 1642 году, в царствование Михаила Фёдоровича при Святейшем Патриархе Иосифе: он был известен как храм Благовещения «что в Бабьем городке».</p>"
        "<p>12 июня 1730 года указом императрицы Анны Иоанновны велено строить тёплую каменную церковь Благовещения с Мароновским приделом. Во исполнение «Высочайшего указа» в течение 1731–1747 годов возведён каменный двупрестольный храм с колокольней.</p>"
        "<p>Во время Отечественной войны 1812 года храм сильно пострадал, был осквернён, и некоторое время богослужения в нём не совершались. В 1831 году на средства купцов Лепешкиных храм был восстановлен и выстроена новая двухпрестольная трапезная. Полное освящение храма было совершено 29 октября 1844 года святителем Московским митрополитом Филаретом (Дроздовым).</p>"
        "<p>В 1885 году при храме была открыта первая в Москве церковно-приходская школа. В храме был один из лучших в Москве подбор колоколов, на которых звонил известный московский звонарь К. К. Сараджев — послушать его звон собирались известные музыканты Москвы.</p>")
    later = (
        "<p>В 1930 году храм был закрыт. К 1990-м годам здание церкви было полуразрушено, ограда сломана. В стене храма пробили ворота для автомашин, пристроили трубы, внутри разместились мастерские по ремонту автомашин. Купола были разрушены, отсутствовали отопление и оконные рамы, четверик разделили на четыре этажа.</p>"
        "<p>В таком состоянии в 1992 году храм был возвращён Русской Православной Церкви. В 1993 году под руководством настоятеля отца Александра Марченкова начались реставрационные работы. В 2001 году храм стал лауреатом Девятого конкурса на лучшую реставраацию и реконструкцию памятников архитектуры.</p>"
        "<p>5 апреля 2008 года Святейший Патриарх Московский и всея Руси Алексий II совершил Великое освящение трёх престолов храма преподобного Марона, пустынника Сирийского, в Старых Панех.</p>")
    media = f'<figure class="arch arch-34">{img(IMG + "church/24.jpg", "Храм преподобного Марона в Старых Панех", 900, 1095, loading="")}</figure>'
    tl = ""
    for year, title, text, photo, cap in TIMELINE:
        ph = f'<figure>{img(photo, cap, 900, 700)}<figcaption>{e(cap)}</figcaption></figure>' if photo else ""
        tl += (f'<li class="event"><span class="event-year">{e(year)}</span><div class="event-body"><h3>{e(title)}</h3><p>{e(text)}</p>{ph}</div></li>')
    photos = ["church/01.jpg", "church/04.jpg", "church/08.jpg", "church/12.jpg", "church/18.jpg", "church/21.jpg", "church/22.jpg", "church/24.jpg"]
    caps = ["Вид на храм. XIX век", "Иконостас до закрытия храма", "Храм после закрытия", "Храм в 1990-е годы",
            "Прислужники у Чаши", "Крестный ход у храма", "Освящение храма", "Храм сегодня"]
    gal = "".join(f'<a class="album lb" href="{IMG + p}" data-caption="{e(c)}"><div class="album-photo">{img(IMG + p, c, 900, 700)}</div></a>' for p, c in zip(photos, caps))
    body = (page_head("О храме", "Небольшой храм в Бабьем городке на Якиманке, известный с 1642 года.", media)
            + f'<section class="wrap"><div class="split"><div><div class="prose">{history}</div></div>'
              f'<div><div class="prose">{later}</div></div></div>'
              '<div class="hero-actions"><a class="btn btn-secondary" href="duhovenstvo.html">Духовенство</a>'
              '<a class="text-link" href="raspisanie.html">Расписание богослужений</a></div></section>'
            f'<section class="section"><div class="wrap"><div class="section-head"><h2>Летопись храма</h2></div><ol class="timeline">{tl}</ol></div></section>'
            f'<section class="section section-sky"><div class="wrap"><div class="section-head"><h2>История храма в фотографиях</h2>'
            f'<p class="mt-0">Нажмите на фотографию, чтобы рассмотреть её крупнее.</p></div><div class="gallery gallery--6 js-lightbox">{gal}</div></div></section>')
    page("hram.html", "О храме", body, "hram", "История храма преподобного Марона Пустынника Сирийского в Старых Панех с 1642 года до наших дней.")


def maron_page():
    icons = [("01.jpg", "Преподобный Марон, пустынник Сирийский"), ("18.jpg", "Преподобный Марон с учениками"),
             ("19.jpg", "Преподобный Марон в молении"), ("28.jpg", "Преподобный Марон с свитком"),
             ("16.jpg", "Преподобный Марон, фреска"), ("04.jpg", "Преподобный Марон на горе")]
    gal = "".join(f'<a class="album lb" href="{IMG + "icons/" + p}" data-caption="{e(c)}"><div class="album-photo">{img(IMG + "icons/" + p, c, 900, 1200)}</div></a>' for p, c in icons)
    ak = "".join(f'<p>{e(t)}<br><span class="refrain">{e(txt)}</span></p>' for t, txt in AKATHIST)
    media = (f'<figure class="portrait">' + img("assets/brand/maron-portrait.webp", "Преподобный Марон, пустынник Сирийский", 1136, 1385, loading="")
              + '<figcaption>Преподобный Марон, пустынник Сирийский. Художественный образ — до согласования с храмом</figcaption></figure>') if PORTRAIT \
        else f'<figure class="arch arch-34">{img(IMG + "icons/04.jpg", "Преподобный Марон, пустынник Сирийский", 900, 1072, loading="")}</figure>'
    body = (page_head("Преподобный Марон, пустынник Сирийский", "Память 14 февраля по старому стилю, 27 февраля по новому стилю — престольный праздник храма.", media)
            + f'<section class="wrap"><div class="prose measure"><h2>Житие</h2><p>{e(LIFE)}</p>'
              "<p>И Подвигоположник Бог благодатью Своею подкреплял святого подвижника и по молитвам его исцелял приходивших к нему для исцеления. Вскоре преподобный стал известен тем, что одною только молитвою исцелял горячку, лихорадку и многие другие болезни, а также изгонял бесов. В течение своей жизни он основал множество обителей и подвигами поста многих иноков сделал угодными Богу. Таким образом, усердно подвизаясь в добродетели, святой Марон врачевал в то же время и тела, и души людей.</p>"
              "<p>Перенесши множество различных недугов, преподобный после кратковременной болезни оставил эту жизнь и с миром отошёл ко Господу.</p>"
              "<p>Учениками преподобного Марона были Иаков Отшельник (память 26 ноября), Лимний (память 22 февраля) и Домнина (память 1 марта). Святой Марон основал множество обителей в Кирской области.</p></div></section>"
              f'<section class="section"><div class="wrap split"><div><h2>Акафист преподобному Марону</h2>'
              '<div class="prose"><p>Акафист — хвалебное пение, которое читают стоя. В нашем храме молебен с акафистом преподобному Марону служится по воскресеньям после поздней литургии.</p></div>'
              '<div class="split-actions"><a class="btn btn-secondary" href="raspisanie.html">Когда служится молебен</a></div></div>'
              f'<div class="liturgy"><h3>Начало акафиста</h3>{ak}<p>{e(REFRAIN)}</p></div></div></section>'
              f'<section class="section section-sky"><div class="wrap"><div class="section-head"><h2>Изображения преподобного Марона</h2>'
              f'<p>Иконы, фрески и мозаики из собрания прихода.</p></div><div class="gallery gallery--6 js-lightbox">{gal}</div></div></section>')
    page("maron.html", "Преподобный Марон, пустынник Сирийский", body, "maron",
         "Житие, акафист и изображения преподобного Марона Пустынника Сирийского.")


def clergy_page():
    people = ""
    for p in CLERGY:
        facts = "".join(f'<li><b>{e(k)}</b>{e(v)}</li>' for k, v in p["facts"])
        people += (f'<article class="person"><div class="person-photo arch arch-34">{img(p["img"], p["name"], 600, 800)}</div>'
                   f'<h2 class="person-name">{e(p["name"])}</h2><p class="person-role">{e(p["role"])}</p><ul class="person-facts">{facts}</ul></article>')
    body = (page_head("Духовенство", "Настоятель и клирики храма преподобного Марона Пустынника Сирийского.")
            + f'<section class="wrap"><div class="people">{people}</div></section>')
    page("duhovenstvo.html", "Духовенство", body, "hram", "Настоятель и клирики храма преподобного Марона Пустынника Сирийского.")


def prihod_page():
    units = [
        ("shkola", "Воскресная школа", "assets/img/parish/school-1.jpg",
         "<p>Воскресная школа — составная и неотъемлемая часть прихода храма преподобного Марона Пустынника Сирийского. Школа призвана осуществлять православное духовное просвещение и воспитание детей и родителей, содействовать их воцерковлению и формированию образа жизни православного христианина.</p>"
         "<p>Дети и взрослые вместе постигают закон Божий, готовят праздники, ставят спектакли и выезжают на приходскую дачу. Одно из главных условий работы школы — тесное взаимодействие с семьями: родители участвуют во всех мероприятиях вместе с детьми.</p>",
         [("Для кого", "Дети и родители"), ("Занятия", "По воскресеньям"), ("Директор школы", "Т. В. Кашина")]),
        ("klub", "Молодёжный клуб «Маронцы»", "assets/img/gallery/rozhdestvo-2020.jpg",
         "<p>Молодёжная приходская православная организация «Маронцы» начала свою работу 14 июля 2004 года. Ребята, окончившие старшие классы воскресной школы, не разошлись, а стали общаться и служить вместе — одной приходской семьёй.</p>"
         "<p>Основные направления клуба: пение на литургии, творческие вечера и спектакли, работа с детским домом, паломничества и путешествия, помощь в храме и приходском кафе по выходным. За каждым направлением закреплён куратор.</p>",
         [("Существует с", "14 июля 2004 года"), ("Хор клуба", "Основа сводного хора Синодального отдела по делам молодёжи")]),
        ("social", "Социальное служение", "assets/img/parish/social.jpg",
         "<p>При храме действует группа «Милосердие» из числа добровольцев-прихожан и мобильная группа помощи. Помощь оказывают пожилым и тяжелобольным прихожанам: посещение и уход, прогулки, закупка продуктов, уборка и приготовление еды.</p>"
         "<p>Социальная служба обеспечивает нуждающихся средствами ухода и медтехникой, трижды в год организует праздничные трапезы для пожилых прихожан и ветеранов, ведёт кабинет первичной консультации для людей в трудной жизненной ситуации.</p>",
         [("Координатор", "Надежда Скрынченко, +7 916 949 79 48"), ("Психологические консультации", "Четверг, 11:00–17:00, Б. Якиманка, 38, по записи")]),
        ("kursy", "Курсы церковного пения", "assets/img/parish/courses.jpg",
         "<p>Регентско-певческие курсы открыты в 2005 году по благословению настоятеля храма протоиерея Александра Марченкова. Цель обучения — подготовка регентов, певчих церковных хоров и чтецов со знанием устава богослужения.</p>"
         "<p>В курсах три отделения: певческое, регентское и отделение церковных чтецов. Занятия проходят вечером два раза в неделю, предоставляется практика пения и чтения в храме. При курсах работает сводный хор «Благозвучие».</p>",
         [("Запись и справки", "maronlik@ya.ru, +7 916 790 18 90"), ("Адрес", "Москва, ул. Большая Якиманка, 38")]),
        ("palomnichestvo", "Паломничества и семейная дача", "assets/img/gallery/dacha.jpg",
         "<p>Приход регулярно ездит по святым местам: в Троице-Сергиеву лавру, Валаам, Псково-Печерский и Спасо-Преображенский монастыри, Оптину пустынь, на Святую землю, Афон и в Сербию.</p>"
         "<p>Летом работает семейная приходская дача «Дружба» в деревне Садуново Тверской области: мастер-классы, игры, походы, совместные богослужения. Смены проходят в три потока — с конца июня по середину августа.</p>",
         [("Место", "Деревня Садуново"), ("Администрация дачи", "Александра Панасенко, +7 919 994 82 90")]),
    ]
    nav = "".join(f'<a href="#{i[0]}">{e(i[1])}</a>' for i in units)
    out = ""
    for key, title, photo, text, facts in units:
        fl = "".join(f'<li><b>{e(k)}</b>{e(v)}</li>' for k, v in facts)
        out += (f'<section class="unit" id="{key}"><div><h2>{e(title)}</h2><div class="prose unit-text">{text}</div>'
                f'<ul class="facts">{fl}</ul></div><div class="unit-media">{img(photo, "", 1200, 675)}</div></section>')
    body = (page_head("Жизнь прихода", "Приход храма преподобного Марона — это не только богослужения. Школа, молодёжный клуб, социальное служение и курсы церковного пения открыты для всех.")
            + f'<section class="wrap"><nav class="prihod-nav" aria-label="Разделы жизни прихода">{nav}</nav>{out}</section>')
    page("prihod.html", "Жизнь прихода", body, "prihod", "Воскресная школа, молодёжный клуб, социальное служение, курсы церковного пения и паломничества прихода храма преподобного Марона.")


def treby_page():
    form = (
        '<form class="js-proto-form" novalidate><fieldset class="field"><legend>Записка</legend>'
        + choice("kind", [("О здравии", "О здравии"), ("О упокоении", "Об упокоении")], cls="choice--block") + '</fieldset>'
        '<div class="field"><label for="names">Имена</label><textarea id="names" name="names" required aria-describedby="names-hint names-error" placeholder="Имена в родительном падеже, через запятую"></textarea>'
        '<span class="hint" id="names-hint">Пишите имена в том виде, в каком они даны при крещении: «Ольги, Иоанна, отрока Сергия».</span>'
        '<span class="field-error" id="names-error" hidden>Напишите хотя бы одно имя — без него записку не передать в храм.</span></div>'
        '<div class="field"><label for="type">Вид поминовения</label><select id="type" name="type"><option>Литургия</option><option>Молебен</option>'
        '<option>Панихида</option><option>Молебен с акафистом преподобному Марону</option><option>Молебен о болящих перед иконой «Всецарица»</option></select></div>'
        '<div class="field"><label for="phone">Телефон для связи</label><input type="tel" id="phone" name="phone" autocomplete="tel" placeholder="Не обязателен">'
        '<span class="hint">Если нужна справка о поданной записке, оставьте номер — позвоним.</span></div>'
        '<div class="field"><span class="field-label">Пожертвование, ₽</span>'
        + choice("sum", [("300", "300"), ("500", "500"), ("1000", "1000"), ("other", "Другая сумма")], default=1) +
        '<span class="hint">Размер пожертвования добровольный. В дизайн-прототипе оплата не подключена.</span></div>'
        '<button class="btn btn-primary" type="submit">Отправить записку</button>'
        '<p class="form-note">Нажимая кнопку, вы соглашаетесь на обработку введённых данных для передачи записки в храм.</p></form>'
        '<div class="form-done" hidden tabindex="-1"><h2>Записка отправлена</h2><p>Спаси вас Господи! Записку передадут на ближайшее богослужение.</p>'
        '<span class="proto">Это дизайн-прототип: записка никуда не отправлена</span></div>')
    body = (page_head("Подать записку", "Записки о здравии и упокоении принимаются на литургию, молебен и панихиду.")
            + f'<section class="wrap form-grid"><div>{form}</div><aside><div class="aside-box"><h2>Записки в храме</h2>'
              f'<p>Записки принимают в церковной лавке.</p><dl><dt>Пн–Сб</dt><dd>10:00–19:00, обед 14:00–14:40</dd><dt>Воскресенье</dt><dd>9:30–17:00</dd></dl>'
              f'<p class="mt-l">Вопросы по телефону: <a href="{SITE["phone_href"]}">{e(SITE["phone"])}</a></p></div>'
              '<div class="aside-box mt-l"><h2>Как подать записку</h2><p>Выберите, о здравии записка или об упокоении, перечислите имена и укажите вид поминовения. '
              'Имена пишут в родительном падеже, полностью, на русском языке.</p></div></aside></section>')
    page("treby.html", "Подать записку", body, "treby", "Подать записку о здравии или упокоении в храм преподобного Марона Пустынника Сирийского.")


def pomoshh_page():
    ways = [
        ("coin", "Пожертвование", "Пожертвования идут на содержание храма, богослужение и приходские дела.",
         "Реквизиты", "Номер счёта и реквизиты для пожертвования уточняются у старосты храма."),
        ("broom", "Трудом", "Сделать уборку, помочь на трапезе, отвезти продукты — любая помощь нужна.",
         "Социальное служение", "Координатор — Надежда Скрынченко, +7 916 949 79 48."),
        ("candle", "Молитвой", "Прийти на богослужение и помолиться вместе с приходом.",
         "Расписание богослужений", "Литургия обычно в 8:00, в воскресенье — в 7:00 и 9:30."),
    ]
    tiles = "".join(
        f'<div class="way"><span class="way-icon">{icon(ic)}</span><h2>{e(t)}</h2><p>{e(d)}</p>'
        f'<p class="way-note"><b>{e(k)}</b>{e(v)}</p></div>' for ic, t, d, k, v in ways)
    body = (page_head("Помощь храму", "Храм существует на пожертвования прихожан. Поддержать его можно по-разному.")
            + f'<section class="wrap"><div class="ways">{tiles}</div></section>')
    page("pomoshh.html", "Помощь храму", body, "", "Как помочь храму преподобного Марона Пустынника Сирийского: пожертвование, помощь трудом и молитва.")


def kontakty_page():
    lst = (
        f'<li>{icon("pin")}<div><b>Адрес</b><span>{e(SITE["address"])}</span></div></li>'
        f'<li>{icon("send")}<div><b>Как добраться</b><span>{e(SITE["metro"])}</span></div></li>'
        f'<li>{icon("phone")}<div><b>Телефон</b><span><a href="{SITE["phone_href"]}">{e(SITE["phone"])}</a></span></div></li>'
        f'<li>{icon("mail")}<div><b>Электронная почта</b><span><a href="mailto:{SITE["email"]}">{e(SITE["email"])}</a></span></div></li>'
        f'<li>{icon("clock")}<div><b>Церковная лавка</b><span>{e(SITE["shop_hours"])}</span></div></li>')
    body = (page_head("Контакты и как добраться", "Храм находится в центре Москвы, на Большой Якиманке.")
            + f'<section class="wrap contact-grid"><ul class="contact-list">{lst}</ul>'
              '<div class="map"><iframe title="Карта: храм преподобного Марона, Большая Якиманка, 32" loading="lazy" '
              'src="https://yandex.ru/map-widget/v1/?text=Москва%2C%20Большая%20Якиманка%2C%2032%20стр%202&z=17"></iframe>'
              '<span class="map-note">Храм во дворе дома 32 по Большой Якиманке</span></div></section>')
    page("kontakty.html", "Контакты и как добраться", body, "kontakty", "Адрес, телефон и как добраться до храма преподобного Марона Пустынника Сирийского.")


def gallery_page():
    albums = "".join(
        f'<a class="album" href="#"><div class="album-photo">{img(p, t, 900, 1200)}</div><p class="album-title">{e(t)}</p><p class="album-year">{e(y)}</p></a>'
        for t, y, p in ALBUMS)
    body = (page_head("Фотогалереи", "Праздники, паломничества и будни прихода в фотографиях.")
            + f'<section class="wrap"><div class="gallery">{albums}</div></section>')
    page("fotogalerei.html", "Фотогалереи", body, "gallery", "Фотографии из жизни прихода храма преподобного Марона Пустынника Сирийского.")


if __name__ == "__main__":
    print("Сборка прототипа st-maron")
    home()
    schedule_pages()
    news_pages()
    hram_page()
    maron_page()
    clergy_page()
    prihod_page()
    treby_page()
    pomoshh_page()
    kontakty_page()
    gallery_page()
    helpers = {"icon": icon, "e": e, "img": img, "dstr": dstr, "mark": mark,
               "sprite": SPRITE, "page": page, "brand_link": brand_link,
               "MONTHS_NAME": MONTHS_NAME, "MONTHS_GEN": MONTHS_GEN, "DOW_SHORT": DOW_SHORT, "DOW": DOW,
               "SCHEDULE": SCHEDULE, "NEWS": NEWS, "ANNOUNCEMENTS": ANNOUNCEMENTS, "CLERGY": CLERGY,
               "ALBUMS": ALBUMS, "SITE": SITE, "write": write, "home_sections": home_sections,
               "day_browser": day_browser, "sprite": SPRITE}
    admin.build(ROOT, helpers)
    brand.build(ROOT, helpers)
    import variants  # noqa: E402
    variants.build(ROOT, helpers)
    write_favicon()
    print("Готово." + (" (закрытое превью с образом преподобного)" if PORTRAIT else ""))
