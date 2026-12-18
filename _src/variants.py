# -*- coding: utf-8 -*-
"""Варианты дизайна сайта (variants/): четыре характера на общей айдентике 3.0 «Под открытым небом»."""
import html as _html

e = lambda s: _html.escape(str(s), quote=True)  # noqa: E731
ORN = '<svg viewBox="0 0 22 30" aria-hidden="true" focusable="false"><path d="M1.5 29V12A9.5 9.5 0 0 1 20.5 12V29" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M4.5 29V13A6.5 6.5 0 0 1 17.5 13V29" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'
ACTIONS = ('<div class="hero-actions"><a class="btn btn-primary" href="raspisanie.html">Расписание на месяц</a>'
           '<a class="btn btn-secondary" href="treby.html">Подать записку</a>'
           '<a class="text-link" href="kontakty.html">Как добраться</a></div>')
NAME = "Храм преподобного Марона Пустынника Сирийского"
PLACE = "в Старых Панех, на Якиманке"
LEAD = "Небольшой храм на Якиманке, известный с 1642 года. Здесь совершаются богослужения, работают воскресная школа, молодёжный клуб и социальное служение."

TIMES = ('<div class="v-times" role="group" aria-label="Время суток в ленте дня">'
         + "".join(f'<button type="button" data-time="{k}" aria-pressed="false">{v}</button>' for k, v in
                   [("morning", "Утро"), ("day", "День"), ("evening", "Вечер"), ("night", "Ночь")]) + '</div>')
TIME_SCRIPT = ('<script>(function(){var b=document.querySelectorAll(".v-times button"),r=document.documentElement;'
               'function s(){b.forEach(function(x){x.setAttribute("aria-pressed",x.dataset.time===r.dataset.time?"true":"false")})}'
               's();b.forEach(function(x){x.addEventListener("click",function(){r.dataset.time=x.dataset.time;s()})})})();</script>')
TIME_HEAD = ('<script>document.documentElement.dataset.time=(function(){var h=new Date().getHours();'
             'return h<5?"night":h<11?"morning":h<17?"day":h<21?"evening":"night"})();</script>')


def build(ROOT, H):
    day, sections = H["day_browser"](), H["home_sections"]()
    page, write = H["page"], H["write"]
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
    rows = "".join('<tr><th scope="row">' + e(k) + "</th>" + "".join(f"<td>{e(v)}</td>" for v in vs) + "</tr>"
                   for k, *vs in [
                       ("Первое впечатление", "сам храм и службы", "свет, фото и мягкая карточка", "титул приходского издания", "праздник в приходе"),
                       ("Первый экран", "фото до края экрана", "заголовок, фото и карточка служб", "икона в киоте и текст с буквицей", "название и карточка служб"),
                       ("Углы", "прямые", "крупные скругления", "прямые", "самые крупные скругления"),
                       ("Зелёный", "тонкая линия и кнопки", "лента дня и мягкие тени", "орнамент и акценты", "шалфейная шапка и зелёные блоки"),
                       ("Охра", "не используется", "не используется", "только в орнаменте титула", "второстепенные акценты"),
                       ("Настроение", "строгое, спокойное", "светлое, мягкое", "торжественное, книжное", "тёплое, дружелюбное"),
                   ])
    css = """
.v-hub{max-width:1160px;margin:0 auto;padding:clamp(24px,4vw,56px) var(--gutter) 96px}
.v-hub .g-sub{max-width:66ch;margin:6px 0 28px;color:var(--muted);font-size:var(--fs-lead);line-height:1.55}
.v-brand{display:grid;gap:20px;margin:0 0 40px;padding:clamp(20px,3.4vw,40px);border-top:1px solid var(--night);border-bottom:1px solid var(--night)}
@media (min-width:900px){.v-brand{grid-template-columns:auto minmax(0,1fr);align-items:center;gap:clamp(32px,5vw,72px)}}
.v-brand-lock{display:flex;align-items:center;gap:18px}
.v-brand-lock img{height:104px;width:auto}
.v-brand-lock .n{font-family:var(--font-display);font-weight:600;font-size:1.5rem;line-height:1.15;color:var(--night)}
.v-brand-lock .s{display:block;margin-top:4px;font-size:.9375rem;color:var(--muted)}
.v-brand ul{display:grid;gap:6px;margin:0;padding-left:1.1em}
.vcard{display:grid;gap:24px;padding:clamp(24px,4vw,44px) 0;border-top:1px solid var(--line)}
@media (min-width:1000px){.vcard{grid-template-columns:minmax(0,7fr) minmax(0,5fr);gap:clamp(32px,5vw,72px);align-items:center}}
.vcard-shots{position:relative;display:flex;align-items:flex-start;gap:12px}
.vcard-d{display:block;flex:1;min-width:0;border-radius:12px;overflow:hidden;box-shadow:var(--shadow-card)}
.vcard-d img{width:100%;display:block}
.vcard-m{display:block;flex:none;width:26%;border-radius:14px;overflow:hidden;box-shadow:var(--shadow-card)}
.vcard-m img{width:100%;display:block}
.vcard-shots a:hover{outline:3px solid var(--ochre-deep);outline-offset:3px}
.vcard-num{margin:0 0 4px;font-size:.9375rem;font-weight:600;color:var(--ochre-deep)}
.vcard-text h2{font-size:clamp(1.75rem,1.45rem + 1.2vw,2.5rem);margin-bottom:2px}
.vcard-mood{margin:0 0 14px;font-family:var(--font-display);font-style:italic;font-size:1.3125rem;color:var(--night)}
.vcard-text h3{margin:20px 0 6px;font-family:var(--font-text);font-size:.875rem;font-weight:600;letter-spacing:0;color:var(--muted)}
.vcard-text ul{margin:0;padding-left:1.1em}
.vcard-text li{margin-bottom:4px}
.vcard-who{margin:20px 0 0;padding:12px 16px;border-left:3px solid var(--brand-primary);background:var(--brand-light)}
.vcard-go{margin:20px 0 0}
.v-cmp{width:100%;border-collapse:collapse;margin-top:16px;font-size:1rem}
.v-cmp th,.v-cmp td{text-align:left;vertical-align:top;padding:12px 16px 12px 0;border-top:1px solid var(--line)}
.v-cmp thead th{font-family:var(--font-display);font-weight:600;font-size:1.25rem;border-top:0;color:var(--night)}
.v-cmp tbody th{font-weight:500;color:var(--muted);font-size:.9375rem}
.v-scroll{overflow-x:auto}
@media (max-width:760px){.vcard-shots{flex-wrap:wrap}.vcard-m{width:34%}}
.v-next{display:grid;gap:12px;margin:0;padding:0;list-style:none}
"""
    body = (f'<div class="v-hub"><h1>Варианты дизайна сайта</h1>'
            '<p class="g-sub">Четыре характера на одном содержании и одной айдентике 3.0 «Под открытым небом»: знак-монограмма '
            'с восьмиконечным крестом, мягкий преподобнический зелёный, тёплая бумага, Cormorant Garamond и реальные фотографии. '
            'Структура страницы, тексты, расписание и мобильная навигация везде одинаковые.</p>'
            f'<div class="v-brand"><div class="v-brand-lock">{H["mark"]()}<span class="n">{NAME}<span class="s">{PLACE}</span></span></div>'
            '<ul><li>Знак — готовая монограмма из комплекта айдентики; в шапке она стоит слева от названия.</li>'
            '<li>Охра осталась только декоративным акцентом; кнопки, ссылки и активные состояния — зелёные.</li>'
            '<li>Рисованных изображений храма нет: везде фотографии храма и приходской жизни.</li></ul></div>'
            + cards
            + '<h2 class="mt-l">Чем различаются варианты</h2><div class="v-scroll"><table class="v-cmp"><thead><tr><th scope="col"></th>'
            + "".join(f'<th scope="col">«{e(v[1])}»</th>' for v in VARIANTS) + f'</tr></thead><tbody>{rows}</tbody></table></div>'
            '<h2 class="mt-l">Что остаётся общим</h2><ul class="v-next">'
            '<li>Содержание и порядок разделов: службы на сегодня, новости и анонсы, жизнь прихода, преподобный Марон, храм, помощь.</li>'
            '<li>Нижняя панель на телефоне: «Главная», «Расписание», «Новости», «Записка», «Ещё».</li>'
            '<li>«Лента дня» — службы на полосе от рассвета до полуночи.</li>'
            '<li>Форма записки, админ-панель и данные: их не придётся переделывать при любом выборе.</li></ul>'
            '<h2 class="mt-l">Как это применить</h2>'
            '<p>Варианты не смешиваются: выберите один характер, и я перенесу его на остальные страницы сайта. '
            'Правила знака, цветов и шрифтов описаны в руководстве по стилю.</p>'
            '<p class="mt-l"><a class="btn btn-primary" href="brand.html">Руководство по стилю</a> '
            '<a class="btn btn-secondary" href="index.html">Текущая версия сайта</a></p></div>')
    page("variants/index.html", "Варианты дизайна сайта", body, "", "Четыре варианта дизайна сайта храма преподобного Марона.",
         head=f"<style>{css}</style>", base="../")


VARIANTS = [
    ("kupol", "Купол", "Сдержанный, архитектурный",
     "Сайт как хорошо напечатанный путеводитель по храму: фотография до края экрана, строгие линии, прямые углы. Первым посетитель видит сам храм и службы на сегодня.",
     ["Фотография храма занимает правую половину экрана",
      "Прямые углы и тонкие линии вместо скруглений",
      "Блок «сегодня» отмечен тонкой зелёной линией, кнопки прямоугольные"],
     "Тем, кто хочет спокойно и строго, с минимумом украшений."),
    ("nebo", "Небо", "Светлый, мягкий",
     "Светлая страница с большим фото храма и мягкой белой карточкой служб. Идея открытого неба осталась в «ленте дня»: её неяркий фон меняется по времени суток.",
     ["Первый экран — заголовок, фотография храма и карточка служб",
      "Лента дня меняет фон: рассвет, день, вечер, ночь; переключатель показывает все четыре состояния",
      "Крупные скругления и мягкие тени у карточек"],
     "Тем, кто хочет светлый и мягкий сайт без строгих линий."),
    ("letopis", "Летопись", "Классический, книжный",
     "Сайт как «Приходской вестник»: титул по центру, тонкие двойные линии, достоверная икона преподобного Марона в киоте. Спокойный и торжественный, как печатная программа прихода.",
     ["Титул по центру вместо заголовка слева",
      "Новости в две колонки с линией между ними, прямые углы",
      "Зелёные акценты и редкий орнамент из арок"],
     "Тем, кто любит печатные приходские издания."),
    ("maroncy", "Маронцы", "Тёплый, семейный",
     "Сайт как приходской праздник: мягкая шалфейная шапка, крупные карточки, каждое направление прихода живёт в своём светло-зелёном блоке. Охра осталась второстепенным акцентом.",
     ["Шапка и верх страницы в шалфейном и светло-зелёном",
      "Крупные карточки с сильными скруглениями и мягкими тенями",
      "Направления прихода — в пастельных блоках, заголовки с охристой подложкой"],
     "Тем, кто хочет дружелюбный сайт для семей с детьми."),
]


def hero_kupol(H):
    return ('<section class="v-hero"><div class="v-hero-text">'
            f'<p class="v-hero-place">{PLACE}</p><h1 class="display">{NAME}</h1>' + H["day_browser"]() + ACTIONS + '</div>'
            '<figure class="v-hero-photo">' + H["img"]("assets/img/church/24.jpg", "Храм преподобного Марона в Старых Панех", 900, 1095, loading="")
            + '<figcaption>Храм преподобного Марона в Старых Панех</figcaption></figure></section>')


def hero_nebo(H):
    return ('<section class="v-sky">' + TIMES + '<div class="wrap v-sky-top">'
            f'<p class="v-hero-place">{PLACE}</p><h1 class="display">{NAME}</h1><p class="v-sky-lead">{LEAD}</p></div>'
            '<div class="wrap v-sky-grid"><figure class="v-sky-photo">'
            + H["img"]("assets/img/church/24.jpg", "Храм преподобного Марона в Старых Панех", 900, 1095, loading="")
            + '</figure><div class="v-sky-card">' + H["day_browser"]() + ACTIONS + '</div></div></section>' + TIME_SCRIPT)


def hero_letopis(H):
    return ('<header class="v-mast"><div class="wrap"><div class="v-orn">' + ORN * 3 + '</div>'
            f'<h1>{NAME}</h1><p class="v-hero-place">{PLACE}</p><div class="v-rule"></div></div></header>'
            '<section class="v-lead"><div class="wrap v-lead-grid"><figure><div class="v-kiot">'
            + H["img"]("assets/img/icons/04.jpg", "Преподобный Марон, пустынник Сирийский", 900, 1072, loading="")
            + '</div><figcaption class="v-lead-cap">Преподобный Марон, пустынник Сирийский</figcaption></figure>'
            f'<div class="v-lead-text"><p class="v-inv">{LEAD}</p>'
            + H["day_browser"]() + ACTIONS + '</div></div></section>')


def hero_maroncy(H):
    return ('<section class="v-warm"><div class="wrap">'
            f'<h1 class="display">{NAME}</h1><p class="v-warm-place">{PLACE}</p>'
            '<div class="v-warm-grid"><div class="v-warm-card">' + H["day_browser"]() + ACTIONS + '</div>'
            '<figure class="v-warm-photo">' + H["img"]("assets/img/church/24.jpg", "Храм преподобного Марона в Старых Панех", 900, 1095, loading="")
            + '</figure></div></div></section>')


HEROES = {"kupol": hero_kupol, "nebo": hero_nebo, "letopis": hero_letopis, "maroncy": hero_maroncy}
