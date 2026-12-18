# -*- coding: utf-8 -*-
"""Варианты знака (logo.html) и варианты дизайна сайта (variants/)."""
import os

import html as _html

import logos as L

e = lambda s: _html.escape(str(s), quote=True)  # noqa: E731
ORN = '<svg viewBox="0 0 22 30" aria-hidden="true" focusable="false"><path d="M1.5 29V12A9.5 9.5 0 0 1 20.5 12V29" fill="none" stroke="currentColor" stroke-width="2"/></svg>'
ACTIONS = ('<div class="hero-actions"><a class="btn btn-primary" href="raspisanie.html">Расписание на месяц</a>'
           '<a class="btn btn-secondary" href="treby.html">Подать записку</a>'
           '<a class="text-link" href="kontakty.html">Как добраться</a></div>')
NAME = "Храм преподобного Марона Пустынника Сирийского"
PLACE = "в Старых Панех, на Якиманке"

CHURCH_ART = (
    '<symbol id="vchurch" viewBox="0 0 440 340" overflow="visible">'
    '<g fill="none" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round" stroke-linecap="round">'
    '<path d="M70 232C40 236 26 256 26 276C26 298 44 314 70 318"/><path d="M70 318V170H370V318"/>'
    '<path d="M64 170H376M70 182H370"/><path d="M82 182V318M358 182V318"/>'
    '<path d="M136 228V196A14 14 0 0 1 164 196V228Z"/><path d="M206 228V196A14 14 0 0 1 234 196V228Z"/><path d="M276 228V196A14 14 0 0 1 304 196V228Z"/>'
    '<path d="M184 262L220 232L256 262Z"/><path d="M190 262V318M250 262V318"/><path d="M204 318V282A16 16 0 0 1 236 282V318Z"/>'
    '<path d="M46 170L198 64H242L394 170"/><circle cx="220" cy="128" r="9"/>'
    '<path d="M198 64V34H242V64"/><path d="M192 64H248M192 34H248"/><path d="M208 39V59M220 39V59M232 39V59"/>'
    '<path d="M370 252L476 260V318H370"/><path d="M432 260V236H448V260"/><path d="M439 190V204M435 195H443"/>'
    '</g>'
    '<g fill="currentColor"><path d="M194 34C178 25 180 6 194 -6C206 -16 216 -24 220 -40C224 -24 234 -16 246 -6C260 6 262 25 246 34Z"/>'
    '<path d="M429 236C423 230 424 222 429 217C433 212 439 208 440 201C441 208 447 212 451 217C456 222 457 230 451 236Z"/></g>'
    '<g fill="none" stroke="currentColor" stroke-linecap="round">'
    '<path d="M220 -78V-42" stroke-width="2.6"/><path d="M209 -64H231" stroke-width="2.2"/><path d="M212.5 -48L227.5 -52" stroke-width="2"/></g>'
    '</symbol>')

STARS = "".join(f'<circle cx="{x}" cy="{y}" r="{r}"/>' for x, y, r in
                [(120, 90, 1.8), (260, 150, 1.3), (420, 70, 2), (600, 130, 1.4), (760, 60, 1.7), (980, 110, 1.3),
                 (1290, 90, 1.8), (1380, 200, 1.3), (520, 230, 1.2), (860, 190, 1.5), (60, 210, 1.4)])
SKY = (
    '<svg class="v-sky-art v-sky-art--d" viewBox="0 0 1440 520" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false">'
    '<defs><filter id="vb" x="-30%" y="-80%" width="160%" height="260%"><feGaussianBlur stdDeviation="16"/></filter>' + CHURCH_ART + '</defs>'
    '<g class="s-sun"><circle cx="1140" cy="150" r="96" fill="#FFE7A3" opacity=".38"/><circle cx="1140" cy="150" r="54" fill="#FFE7A3"/></g>'
    '<g class="s-dawn"><circle cx="330" cy="430" r="86" fill="#FFD27A"/></g>'
    '<g class="s-moon"><path d="M1118 96A60 60 0 1 0 1186 170A50 50 0 1 1 1118 96Z" fill="#F3E9D2"/></g>'
    '<g class="s-stars" fill="#fff">' + STARS + '</g>'
    '<g class="s-clouds" fill="var(--sky-cloud)" filter="url(#vb)"><ellipse cx="300" cy="170" rx="170" ry="36"/>'
    '<ellipse cx="430" cy="146" rx="120" ry="28"/><ellipse cx="760" cy="220" rx="150" ry="30"/><ellipse cx="1230" cy="280" rx="170" ry="30"/></g>'
    '<g fill="#2E6A4A" opacity=".14"><ellipse cx="110" cy="300" rx="180" ry="200"/><ellipse cx="830" cy="360" rx="150" ry="160"/>'
    '<ellipse cx="1430" cy="240" rx="220" ry="210"/></g>'
    '<path d="M0 520V470C260 424 520 458 760 446C1020 432 1220 406 1440 452V520Z" fill="var(--sky-hill)" opacity=".55"/>'
    '<path d="M0 520V492C300 462 620 494 900 480C1130 468 1300 482 1440 494V520Z" fill="var(--sky-hill)"/>'
    '<use href="#vchurch" x="940" y="210" width="360" height="278"/></svg>'
    '<svg class="v-sky-art v-sky-art--m" viewBox="0 -95 600 395" preserveAspectRatio="xMidYMax meet" aria-hidden="true" focusable="false">'
    '<g class="s-sun"><circle cx="96" cy="30" r="54" fill="#FFE7A3" opacity=".4"/><circle cx="96" cy="30" r="34" fill="#FFE7A3"/></g>'
    '<g class="s-dawn"><circle cx="110" cy="230" r="62" fill="#FFD27A"/></g>'
    '<g class="s-moon"><path d="M86 4A40 40 0 1 0 132 54A34 34 0 1 1 86 4Z" fill="#F3E9D2"/></g>'
    '<g class="s-stars" fill="#fff"><circle cx="60" cy="20" r="1.6"/><circle cx="180" cy="50" r="1.2"/><circle cx="300" cy="10" r="1.5"/>'
    '<circle cx="420" cy="60" r="1.3"/><circle cx="520" cy="20" r="1.7"/><circle cx="560" cy="110" r="1.2"/><circle cx="240" cy="-10" r="1.2"/></g>'
    '<g class="s-clouds" fill="var(--sky-cloud)" filter="url(#vb)"><ellipse cx="200" cy="60" rx="120" ry="24"/><ellipse cx="450" cy="120" rx="110" ry="22"/></g>'
    '<g fill="#2E6A4A" opacity=".14"><ellipse cx="30" cy="200" rx="110" ry="130"/><ellipse cx="580" cy="150" rx="130" ry="140"/></g>'
    '<path d="M0 300V268C120 244 280 272 420 260C500 254 560 258 600 264V340H0Z" fill="var(--sky-hill)" opacity=".55"/>'
    '<path d="M0 300V288C150 272 320 292 470 284C530 281 570 284 600 288V340H0Z" fill="var(--sky-hill)"/>'
    '<use href="#vchurch" x="96" y="-6" width="420" height="325"/></svg>')

TIMES = ('<div class="v-times" role="group" aria-label="Время суток">'
         + "".join(f'<button type="button" data-time="{k}" aria-pressed="false">{v}</button>' for k, v in
                   [("morning", "Утро"), ("day", "День"), ("evening", "Вечер"), ("night", "Ночь")]) + '</div>')
TIME_SCRIPT = ('<script>(function(){var b=document.querySelectorAll(".v-times button"),r=document.documentElement;'
               'function s(){b.forEach(function(x){x.setAttribute("aria-pressed",x.dataset.time===r.dataset.time?"true":"false")})}'
               's();b.forEach(function(x){x.addEventListener("click",function(){r.dataset.time=x.dataset.time;s()})})})();</script>')


def build(ROOT, H):
    page, e, img, icon, write = H["page"], H["e"], H["img"], H["icon"], H["write"]
    day, sections = H["day_browser"](), H["home_sections"]()
    build_logos(ROOT, H)
    build_variants(ROOT, H, day, sections)


# ───────────────────────── варианты знака ─────────────────────────
def stage(fn, uid):
    big = f'<div class="lg-chip">{fn(uid + "a", "lg-big")}</div><div class="lg-chip lg-chip--night">{fn(uid + "b", "lg-big")}</div>'
    sizes = (f'<div class="lg-sizes">{fn(uid + "c", "lg-s64")}{fn(uid + "d", "lg-s32")}{fn(uid + "e", "lg-s20")}{fn(uid + "f", "lg-s16")}'
             f'<span class="lg-av">{fn(uid + "g", "lg-s36")}</span><span class="lg-av lg-av--ochre">{fn(uid + "h", "lg-s36")}</span></div>')
    lock = f'<div class="lg-lock">{fn(uid + "i", "lg-s48")}<span class="lg-lock-text">Храм преподобного Марона<br>Пустынника Сирийского</span></div>'
    return big + sizes + lock


def concept(num, name, tag, idea, strong, weak, where, body_html, fit=""):
    fit_html = f'<p class="lg-fit">{fit}</p>' if fit else ""
    return (f'<section class="lg-row" id="c{num}"><div class="lg-stage">{body_html}</div><div class="lg-info">'
            f'<p class="lg-num">Вариант {num}</p><h2>«{e(name)}»</h2><p class="lg-tag">{e(tag)}</p><p>{idea}</p>'
            f'<h3>Сильные стороны</h3><p>{strong}</p><h3>Ограничения</h3><p>{weak}</p><h3>Где применять</h3><p>{where}</p>{fit_html}</div></section>')


LOGO_CSS = """
.g-doc{max-width:1160px;margin:0 auto;padding:clamp(28px,5vw,64px) var(--gutter) 96px}
.g-doc h1{margin-bottom:12px}
.g-sub{max-width:64ch;margin:0 0 8px;color:var(--muted);font-size:var(--fs-lead);line-height:1.5}
.g-rec{margin:24px 0 0;padding:clamp(18px,3vw,32px);border-radius:var(--radius-lg);background:var(--ochre-soft)}
.g-rec h2{font-size:1.375rem;margin-bottom:8px}
.lg-row{display:grid;gap:28px;padding:clamp(28px,4vw,48px) 0;border-top:1px solid var(--line)}
@media (min-width:1000px){.lg-row{grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(32px,5vw,80px);align-items:center}}
.lg-stage{display:grid;gap:16px}
.lg-chip{display:grid;place-items:center;min-height:230px;padding:24px;border-radius:18px;background:#fff}
.lg-stage{grid-template-columns:1fr 1fr}
.lg-chip--night{background:var(--night);color:#F5F7F9}
.lg-chip--wide{grid-column:1 / -1;min-height:0;gap:14px}
.lg-cap{margin:0;font-size:.9375rem;color:var(--muted);text-align:center}
.lg-chip--paper{background:#F5F1E8;color:#1E2233}
.lg-big{width:min(132px,60%);height:auto}
.lg-sizes{grid-column:1 / -1;display:flex;flex-wrap:wrap;align-items:flex-end;gap:28px;padding:20px 24px;border-radius:18px;background:var(--sky-soft)}
.lg-sizes > span{display:grid;place-items:center}
.lg-s64{width:64px;height:auto}.lg-s48{width:46px;height:auto}.lg-s36{width:36px;height:auto}
.lg-s32{width:32px;height:auto}.lg-s20{width:20px;height:auto}.lg-s16{width:16px;height:auto}
.lg-av{width:72px;height:72px;border-radius:50%;background:var(--night);color:#fff}
.lg-av--ochre{background:var(--ochre);color:var(--night)}
.lg-lock{grid-column:1 / -1;display:flex;align-items:center;gap:16px;padding:18px 24px;border-radius:18px;background:#fff}
.lg-lock-text{font-family:var(--font-display);font-weight:500;font-size:1.125rem;line-height:1.2;color:var(--night)}
.lg-num{margin:0 0 6px;font-size:.9375rem;font-weight:600;color:var(--ochre-deep)}
.lg-info h2{font-size:clamp(1.75rem,1.4rem + 1.2vw,2.5rem);margin-bottom:6px}
.lg-tag{margin:0 0 16px;font-family:var(--font-display);font-style:italic;font-size:1.1875rem;line-height:1.4;color:var(--night)}
.lg-info h3{margin:24px 0 4px;font-family:var(--font-text);font-size:.875rem;font-weight:600;letter-spacing:0;color:var(--muted)}
.lg-info p{margin:0;max-width:52ch}
.lg-fit{margin-top:20px!important;padding:12px 16px;border-left:3px solid var(--ochre);background:var(--sky-soft)}
.lg-table{width:100%;border-collapse:collapse;margin-top:16px}
.lg-table th,.lg-table td{text-align:left;vertical-align:top;padding:12px 16px 12px 0;border-top:1px solid var(--line)}
.lg-table th{font-size:.875rem;color:var(--muted);font-weight:600;border-top:0}
"""


def build_logos(ROOT, H):
    page, e, write = H["page"], H["e"], H["write"]
    concepts = (
        concept(1, "Купол", "Силуэт храма, каким его знают прихожане",
                "<p>Четверик, четырёхскатная кровля, барабан и луковичная главка с крестом — силуэт именно этого храма. Окна, дверь и круглое окно кровли вырезаны в силуэте, поэтому знак работает на любом фоне и в любом цвете.</p>",
                "<p>Читается уже в 16 пикселях — хватает для иконки вкладки. Понятен и прихожанам, и случайному посетителю. Легко повторить в печати, вышивке, гравировке и на сувенирах.</p>",
                "<p>Одинокий силуэт храма встречается у многих приходов. Отличие — только в точной форме этой церкви.</p>",
                "<p>Шапка сайта, иконка, аватар в соцсетях, вывеска, печать, сувениры.</p>",
                stage(lambda u, c: L.church(u, c), "k")
                + '<div class="lg-chip lg-chip--wide">' + L.church("kw", "lg-big", sky=True) + '<p class="lg-cap">Праздничная версия: внутри силуэта — небо от ночи к рассвету</p></div>',
                "Мой основной кандидат: самый универсальный и стойкий в мелком размере."),
        concept(2, "Окно", "Вид на храм через арку",
                "<p>Арка храмового окна служит рамой, внутри — небо и храм. Знак соединяет два мотива стиля: окно-арку, которой обрамлены фотографии, и купол.</p>",
                "<p>Больше характера, чем у простого силуэта. Красиво смотрится крупно: на обложках, экране телефона, титульных страницах.</p>",
                "<p>В маленьком размере детали сливаются. Для иконки вкладки понадобится упрощённая версия.</p>",
                "<p>Крупные изображения: обложки соцсетей, заставки, печатные программы и афиши.</p>",
                stage(lambda u, c: L.okno(u, c), "o")),
        concept(3, "Под небом", "Преподобный Марон на горе",
                "<p>Святой стоит на горе с воздетыми руками, над ним — свод неба с лучами. Как на иконах: преподобный Марон жил под открытым небом, и небо было его кровом.</p>",
                "<p>Единственный знак, который рассказывает о самом преподобном Мароне. Тёплый и человечный.</p>",
                "<p>Фигуру трудно разобрать в маленьком размере. Это скорее второй знак прихода, а не основной.</p>",
                "<p>Страница о преподобном Мароне, акафист, паломничества, молодёжный клуб «Маронцы», открытки и закладки.</p>",
                stage(lambda u, c: L.maroon(u, c), "m")),
        concept(4, "Печать", "Знак прихода по кругу",
                "<p>Круглая печать с силуэтом храма и названием — как на документах прихода и старых фотографиях. Год 1642 — первое упоминание храма.</p>",
                "<p>Официально и торжественно. Хорошо выглядит на документах, наклейках, медалях с приходской ярмарки.</p>",
                "<p>Текст по кругу не читается в маленьком размере, а в шапке сайта печать слишком тяжёлая.</p>",
                "<p>Документы, благодарственные грамоты, наклейки, сувениры, тиснение на обложках.</p>",
                stage(lambda u, c: L.seal(u, c), "p")),
        concept(5, "Инициал", "Буква М в арке",
                "<p>Заглавная буква имени святого в арке — как буквица в летописи или на обложке «Приходского вестника». Буква М — это и Марон, и Москва, и «Маронцы».</p>",
                "<p>Простой и гибкий, хорошо стоит рядом с текстом, легко анимируется.</p>",
                "<p>Не показывает ни храм, ни святого. Зависит от шрифта: для печати букву нужно перевести в контур.</p>",
                "<p>Молодёжный клуб, краткие обозначения разделов, ярмарка, бейджи волонтёров.</p>",
                stage(lambda u, c: L.initial(c), "i")),
        concept(6, "Арка", "Знак, который стоит на сайте сейчас",
                "<p>Арка с небом и крестом. Здесь уточнены пропорции: арка стала выше и уже, крест — меньше и точнее по центру.</p>",
                "<p>Спокойный и абстрактный, работает в любом размере.</p>",
                "<p>Не связан с храмом или святым напрямую — его смысл приходится объяснять.</p>",
                "<p>Сейчас — шапка сайта и иконка вкладки.</p>",
                stage(lambda u, c: L.arka(u, c), "a")),
    )
    table = "".join(f'<tr><td><b>«{n}»</b></td><td>{d}</td></tr>' for n, d in [
        ("Купол", "со всеми; особенно удачно с вариантами «Купол» и «Летопись»"),
        ("Окно", "«Небо» и «Маронцы» — там, где нужен крупный рисунок"),
        ("Под небом", "«Небо» — как второй знак для материалов о святом"),
        ("Печать", "«Летопись» — для документов и грамот"),
        ("Инициал", "«Маронцы» — для клуба и молодёжных материалов"),
        ("Арка", "текущая версия сайта и «Небо»"),
    ])
    body = (f'<div class="g-doc"><h1>Варианты знака</h1>'
            '<p class="g-sub">Шесть направлений, от самого простого к самому рассказывающему. Каждый знак показан крупно на светлом и тёмном фоне, '
            'в четырёх размерах, в круге аватара и рядом с названием храма.</p>'
            '<div class="g-rec"><h2>Что я предлагаю</h2><p>Основным знаком сделать «Купол»: он самый стойкий и узнаваемый в любом размере. '
            '«Под небом» оставить вторым знаком — для материалов о преподобном Мароне и молодёжного клуба. «Печать» — для документов и грамот. '
            'Но выбор за вами: знаки можно смешивать, например «Окно» крупно на обложках и «Купол» мелко в шапке.</p>'
            f'<p class="mt-l"><a class="text-link" href="variants/index.html">Сравнить варианты дизайна сайта</a></p></div>'
            + "".join(concepts)
            + '<h2 class="mt-l">Как знаки сочетаются с вариантами дизайна</h2>'
            f'<table class="lg-table"><thead><tr><th scope="col">Знак</th><th scope="col">Куда подходит</th></tr></thead><tbody>{table}</tbody></table>'
            '<p class="mt-l">Векторные файлы первых знаков лежат в папке <code>assets/img/logo</code> — их можно отдать в печать или передать дизайнеру.</p></div>')
    page("logo.html", "Варианты знака", body, "", "Варианты знака храма преподобного Марона Пустынника Сирийского.",
         head=f"<style>{LOGO_CSS}</style>")
    os.makedirs(os.path.join(ROOT, "assets", "img", "logo"), exist_ok=True)
    files = {
        "kupol": L.church("f1", ""), "kupol-nebo": L.church("f2", "", sky=True), "okno": L.okno("f3", ""),
        "pod-nebom": L.maroon("f4", ""), "pechat": L.seal("f5", ""), "arka": L.arka("f6", ""),
    }
    for name, svg in files.items():
        svg = svg.replace('<svg class="" ', '<svg xmlns="http://www.w3.org/2000/svg" ', 1)
        with open(os.path.join(ROOT, "assets", "img", "logo", name + ".svg"), "w", encoding="utf-8") as f:
            f.write(svg)


# ───────────────────────── варианты дизайна ─────────────────────────
VARIANTS = [
    ("kupol", "Купол", "Сдержанный, архитектурный",
     "Сайт как хорошо напечатанный путеводитель по храму: фотография до края экрана, строгие линии, прямые углы. Первым посетитель видит сам храм и службы на сегодня.",
     ["Фотография храма занимает правую половину экрана — без рамки-арки",
      "Прямые углы и тонкие линии вместо скруглений",
      "Блок «сегодня» выделен вертикальной линией охры, кнопки прямоугольные"],
     "Тем, кто хочет спокойно и строго, с минимумом украшений."),
    ("nebo", "Небо", "Живой, иллюстративный",
     "Небо над храмом — главная картинка сайта. Оно нарисовано и меняется по времени суток: утром рассвет, днём синева, вечером закат, ночью звёзды. Преподобный Марон жил под открытым небом — и сайт встречает посетителя небом.",
     ["На первом экране — рисунок храма на фоне неба вместо фотографии",
      "Небо зависит от времени: переключатель в правом верхнем углу показывает все четыре варианта",
      "Крупные скругления, мягкие тени и карточки; остальная страница светлее и мягче"],
     "Тем, кто хочет, чтобы сайт запоминался и отличался от других приходских сайтов."),
    ("letopis", "Летопись", "Классический, книжный",
     "Сайт как «Приходской вестник»: бумажный фон, тонкие двойные линии, икона преподобного Марона в киоте. Спокойный и торжественный, как печатная программа прихода.",
     ["Титул по центру вместо заголовка слева",
      "Бумажный фон и тёмно-золотой акцент вместо охры",
      "Новости в две колонки с линией между ними, прямые углы, икона в раме с двойной линией"],
     "Тем, кто любит печатные приходские издания и хочет более традиционный облик."),
    ("maroncy", "Маронцы", "Тёплый, семейный",
     "Сайт как приходской праздник: охры много, формы мягкие, каждое направление прихода живёт в своём цветном блоке. Из всех вариантов этот ближе всего к настроению сайта-ориентира voskresenie-prihod.ru.",
     ["Шапка и верх страницы в охре",
      "Крупные карточки с сильными скруглениями и мягкими тенями",
      "Направления прихода — в пастельных блоках, заголовки с жёлтой подложкой, всё крупнее"],
     "Тем, кто хочет дружелюбный сайт для семей с детьми."),
]


def hero_kupol(H):
    return ('<section class="v-hero"><div class="v-hero-text">'
            f'<p class="v-hero-place">{PLACE}</p><h1 class="display">{NAME}</h1>' + H["day_browser"]() + ACTIONS + '</div>'
            '<figure class="v-hero-photo">' + H["img"]("assets/img/church/24.jpg", "Храм преподобного Марона в Старых Панех", 900, 1095, loading="")
            + '<figcaption>Храм преподобного Марона в Старых Панех</figcaption></figure></section>')


def hero_nebo(H):
    return ('<section class="v-sky">' + TIMES + '<div class="wrap"><div class="v-sky-text">'
            f'<p class="v-hero-place">{PLACE}</p><h1 class="display">{NAME}</h1>'
            '<div class="v-sky-card">' + H["day_browser"]() + '</div>' + ACTIONS + '</div></div>' + SKY + '</section>' + TIME_SCRIPT)


def hero_letopis(H):
    return ('<header class="v-mast"><div class="wrap"><div class="v-orn">' + ORN * 3 + '</div>'
            f'<h1>{NAME}</h1><p class="v-hero-place">{PLACE}</p><div class="v-rule"></div></div></header>'
            '<section class="v-lead"><div class="wrap v-lead-grid"><figure><div class="v-kiot">'
            + H["img"]("assets/img/icons/04.jpg", "Преподобный Марон, пустынник Сирийский", 900, 1072, loading="")
            + '</div><figcaption class="v-lead-cap">Преподобный Марон, пустынник Сирийский</figcaption></figure>'
            '<div class="v-lead-text"><p class="v-inv">Небольшой храм на Якиманке, известный с 1642 года. '
            'Сегодня здесь совершаются богослужения, работают воскресная школа, молодёжный клуб и социальное служение.</p>'
            + H["day_browser"]() + ACTIONS + '</div></div></section>')


def hero_maroncy(H):
    return ('<section class="v-warm"><div class="wrap">'
            f'<h1 class="display">{NAME}</h1><p class="v-warm-place">{PLACE}</p>'
            '<div class="v-warm-grid"><div class="v-warm-card">' + H["day_browser"]() + ACTIONS + '</div>'
            '<figure class="v-warm-photo">' + H["img"]("assets/img/church/24.jpg", "Храм преподобного Марона в Старых Панех", 900, 1095, loading="")
            + '</figure></div></div></section>')


HEROES = {"kupol": hero_kupol, "nebo": hero_nebo, "letopis": hero_letopis, "maroncy": hero_maroncy}
TIME_HEAD = ('<script>document.documentElement.dataset.time=(function(){var h=new Date().getHours();'
             'return h<5?"night":h<11?"morning":h<17?"day":h<21?"evening":"night"})();</script>')


def build_variants(ROOT, H, day, sections):
    page, e, write = H["page"], H["e"], H["write"]
    for key, title, mood, _, _, _ in VARIANTS:
        banner = (f'<div class="v-banner">Вариант дизайна «{e(title)}» · <a href="variants/index.html">сравнить все варианты</a>'
                  ' <span class="v-banner-more">· <a href="index.html">текущая версия сайта</a></span></div>')
        page(f"variants/{key}.html", f"Вариант дизайна «{title}»", banner + HEROES[key](H) + sections, "",
             f"Вариант дизайна «{title}»: {mood.lower()}.", body_class=f"variant v-{key}",
             head='<link rel="stylesheet" href="assets/css/variants.css">' + (TIME_HEAD if key == "nebo" else ""),
             base="../", no_gap=True)

    cards = ""
    for i, (key, title, mood, idea, changes, who) in enumerate(VARIANTS, 1):
        li = "".join(f"<li>{c}</li>" for c in changes)
        cards += (f'<article class="vcard" id="{key}"><div class="vcard-shots">'
                  f'<a class="vcard-d" href="variants/{key}.html" aria-label="Открыть вариант «{e(title)}»">'
                  f'<img src="assets/img/variants/{key}-d.jpg" alt="Вариант «{e(title)}» на компьютере" width="720" height="450" loading="lazy"></a>'
                  f'<a class="vcard-m" href="variants/{key}.html" aria-label="Открыть вариант «{e(title)}» на телефоне">'
                  f'<img src="assets/img/variants/{key}-m.jpg" alt="Вариант «{e(title)}» на телефоне" width="195" height="422" loading="lazy"></a></div>'
                  f'<div class="vcard-text"><p class="vcard-num">{i}</p><h2>«{e(title)}»</h2><p class="vcard-mood">{e(mood)}</p>'
                  f'<p>{idea}</p><h3>Что меняется</h3><ul>{li}</ul><p class="vcard-who"><b>Кому ближе.</b> {who}</p>'
                  f'<p class="vcard-go"><a class="btn btn-primary" href="variants/{key}.html">Открыть вариант «{e(title)}»</a></p></div></article>')
    rows = "".join(f'<tr><th scope="row">{e(k)}</th>' + "".join(f"<td>{e(v)}</td>" for v in vs) + "</tr>"
                   for k, *vs in [
                       ("Первое впечатление", "сам храм и службы", "небо и храм на рисунке", "титул приходского издания", "праздник в приходе"),
                       ("Главный приём", "фото до края экрана", "небо по времени суток", "колонки и двойные линии", "цветные карточки"),
                       ("Углы", "прямые", "крупные скругления", "прямые", "самые крупные скругления"),
                       ("Фон", "холодный светлый", "небо + светлый", "бумажный", "кремовый с охрой"),
                       ("Настроение", "строгое, спокойное", "живое, поэтичное", "торжественное, книжное", "тёплое, дружелюбное"),
                       ("Риск", "может показаться слишком сухим", "рисунок нужно доработать с художником", "старомодно для молодых", "слишком игриво для официальных новостей"),
                   ])
    css = """
.v-hub{max-width:1160px;margin:0 auto;padding:clamp(24px,4vw,56px) var(--gutter) 96px}
.v-hub .g-sub{max-width:66ch;margin:6px 0 32px;color:var(--muted);font-size:var(--fs-lead);line-height:1.5}
.vcard{display:grid;gap:24px;padding:clamp(24px,4vw,44px) 0;border-top:1px solid var(--line)}
@media (min-width:1000px){.vcard{grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(32px,5vw,72px);align-items:center}}
.vcard-shots{position:relative;display:flex;align-items:flex-start;gap:12px}
.vcard-d{display:block;flex:1;min-width:0;border-radius:12px;overflow:hidden;box-shadow:0 18px 44px rgba(15,24,44,.16)}
.vcard-d img{width:100%;display:block}
.vcard-m{display:block;flex:none;width:26%;border-radius:14px;overflow:hidden;box-shadow:0 18px 44px rgba(15,24,44,.18)}
.vcard-m img{width:100%;display:block}
.vcard-shots a:hover{outline:3px solid var(--ochre);outline-offset:3px}
.vcard-num{margin:0 0 4px;font-size:.9375rem;font-weight:600;color:var(--ochre-deep)}
.vcard-text h2{font-size:clamp(1.75rem,1.4rem + 1.2vw,2.5rem);margin-bottom:2px}
.vcard-mood{margin:0 0 14px;font-family:var(--font-display);font-style:italic;font-size:1.1875rem;color:var(--night)}
.vcard-text h3{margin:20px 0 6px;font-family:var(--font-text);font-size:.875rem;font-weight:600;letter-spacing:0;color:var(--muted)}
.vcard-text ul{margin:0;padding-left:1.1em}
.vcard-text li{margin-bottom:4px}
.vcard-who{margin:20px 0 0;padding:12px 16px;border-left:3px solid var(--ochre);background:var(--sky-soft)}
.vcard-go{margin:20px 0 0}
.v-cmp{width:100%;border-collapse:collapse;margin-top:16px;font-size:1rem}
.v-cmp th,.v-cmp td{text-align:left;vertical-align:top;padding:12px 16px 12px 0;border-top:1px solid var(--line)}
.v-cmp thead th{font-family:var(--font-display);font-weight:500;font-size:1.125rem;border-top:0;color:var(--night)}
.v-cmp tbody th{font-weight:600;color:var(--muted);font-size:.9375rem}
.v-scroll{overflow-x:auto}
@media (max-width:760px){.vcard-shots{flex-wrap:wrap}.vcard-m{width:34%}}
.v-next{display:grid;gap:12px;margin:0;padding:0;list-style:none}
"""
    body = (f'<div class="v-hub"><h1>Варианты дизайна сайта</h1>'
            '<p class="g-sub">Четыре характера на одном и том же содержании. Структура страницы, тексты и мобильная навигация везде одинаковые — '
            'меняется первый экран, формы, фон и настроение. Откройте каждый вариант и пролистайте его целиком, на компьютере и на телефоне.</p>'
            + cards
            + '<h2 class="mt-l">Чем различаются варианты</h2><div class="v-scroll"><table class="v-cmp"><thead><tr><th scope="col"></th>'
            + "".join(f'<th scope="col">«{e(v[1])}»</th>' for v in VARIANTS) + f'</tr></thead><tbody>{rows}</tbody></table></div>'
            '<h2 class="mt-l">Что остаётся общим</h2><ul class="v-next">'
            '<li>Содержание и порядок разделов: службы на сегодня, новости и анонсы, жизнь прихода, преподобный Марон, храм, помощь.</li>'
            '<li>Нижняя панель на телефоне: «Главная», «Расписание», «Новости», «Записка», «Ещё».</li>'
            '<li>«Лента дня» — службы на полосе неба от рассвета до полуночи.</li>'
            '<li>Форма записки, админ-панель и руководство по стилю: их не придётся переделывать при любом выборе.</li></ul>'
            '<h2 class="mt-l">Как это применить</h2>'
            '<p>Варианты можно смешивать: например, взять первый экран из «Неба», а остальную страницу — из «Купола». '
            'Знак и дизайн тоже сочетаются по-разному — сравнения есть на странице знаков.</p>'
            '<p class="mt-l"><a class="btn btn-primary" href="logo.html">Смотреть варианты знака</a> '
            '<a class="btn btn-secondary" href="index.html">Текущая версия сайта</a></p></div>')
    page("variants/index.html", "Варианты дизайна сайта", body, "", "Четыре варианта дизайна сайта храма преподобного Марона.",
         head=f"<style>{css}</style>", base="../")
