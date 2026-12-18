# -*- coding: utf-8 -*-
"""Руководство по фирменному стилю: brand.html"""


def build(ROOT, H):
    icon, e, mark, sprite, write = H["icon"], H["e"], H["mark"], H["sprite"], H["write"]

    def sw(name, role, hexv, fg, text_note=""):
        return (f'<div class="sw"><div class="sw-chip" style="background:{hexv};color:{fg}"><span>Аа</span></div>'
                f'<div class="sw-meta"><b>{e(name)}</b><code>{hexv}</code><p>{e(role)}</p>{f"<p class=\"sw-note\">{e(text_note)}</p>" if text_note else ""}</div></div>')

    colors = "".join([
        sw("Охра", "Кнопки, праздники в календаре, акценты. Мелкий текст на охре не ставим.", "#D9A441", "#1B2A4A", "Цвет стен храма"),
        sw("Охра тёмная", "Даты, небольшие выделения в тексте, ссылки на светлом фоне.", "#7A560E", "#FFFFFF"),
        sw("Ночь", "Заголовки, тёмные полосы, подвал, знак.", "#1B2A4A", "#F5F7F9", "Небо над храмом после заката"),
        sw("Небо", "Подложки блоков, чередование секций.", "#D3E4F3", "#1B2A4A"),
        sw("Небо светлое", "Панели: анонсы, справка, календарь.", "#EAF1F8", "#1B2A4A"),
        sw("Известь", "Фон страницы. Белый — только для рамок фотографий и панелей.", "#F5F7F9", "#1B2A4A", "Белые наличники храма"),
        sw("Графит", "Основной текст.", "#3B4453", "#FFFFFF", "Цвет кровли"),
        sw("День", "Только внутри «ленты дня» и в знаке.", "#4F8BC7", "#FFFFFF"),
    ])

    scale = [("Название храма", "4.25rem · 68", "Piazzolla 500", "display"), ("Заголовок страницы", "3rem · 48", "Piazzolla 500", "h1"),
             ("Заголовок раздела", "2.125rem · 34", "Piazzolla 500", "h2"), ("Подзаголовок", "1.5rem · 24", "Piazzolla 500", "h3"),
             ("Лид", "1.375rem · 22", "Golos Text 400", "lead"), ("Основной текст", "1.125rem · 18 / 1.6", "Golos Text 400", "p"),
             ("Подписи и даты", "0.9375rem · 15", "Golos Text 500–600", "small")]
    scale_rows = "".join(
        f'<div class="sc-row"><div class="sc-sample {cls}">{e(t)}</div><div class="sc-meta"><b>{e(t)}</b><code>{e(s)}</code><span>{e(f)}</span></div></div>'
        for t, s, f, cls in scale)

    html = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Фирменный стиль «Небо и купол» — {e(H["SITE"]["name"])}</title>
<link rel="icon" href="assets/img/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
<style>
.guide-top{{border-bottom:1px solid var(--line);background:var(--lime)}}
.guide-top .wrap{{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:64px}}
.guide-top .brand-sub{{display:block}}
.g-doc{{max-width:960px;margin:0 auto;padding:clamp(32px,5vw,64px) var(--gutter) 96px}}
.g-doc h1{{font-size:var(--fs-1);margin-bottom:12px}}
.g-doc h2{{margin:64px 0 8px;padding-top:24px;border-top:1px solid var(--line)}}
.g-doc h2:first-of-type{{border-top:0;padding-top:0}}
.g-sub{{margin:0 0 28px;color:var(--muted);font-size:var(--fs-lead);max-width:60ch}}
.g-doc h3{{margin:32px 0 10px;font-size:1.25rem}}
.g-doc p{{max-width:66ch}}
.g-lead{{font-size:var(--fs-lead);line-height:1.5;color:var(--night)}}
.two{{display:grid;gap:28px 48px}}
@media(min-width:800px){{.two{{grid-template-columns:1fr 1fr}}}}
.principles{{display:grid;gap:16px;margin:0;padding:0;list-style:none}}
.principles li{{padding:16px 0;border-top:1px solid var(--line)}}
.principles li:first-child{{border-top:0;padding-top:0}}
.principles b{{display:block;font-family:var(--font-display);font-weight:500;font-size:1.25rem;color:var(--night)}}
.principles span{{color:var(--body)}}
.g-grid{{display:grid;gap:20px;grid-template-columns:repeat(2,1fr)}}
@media(min-width:800px){{.g-grid{{grid-template-columns:repeat(4,1fr)}}}}
.g-cell{{display:grid;gap:12px;padding:24px;border-radius:14px;background:#fff;place-items:center;text-align:center}}
.g-cell p{{margin:0;font-size:.9375rem;color:var(--muted);max-width:none}}
.g-cell--night{{background:var(--night)}}
.g-cell--night p{{color:var(--on-night-muted)}}
.mark-xl{{width:96px;height:134px}}
.mark-l{{width:56px;height:78px}}
.mark-m{{width:32px;height:45px}}
.mark-s{{width:20px;height:28px}}
.mark--outline path:first-child{{stroke:rgba(245,247,249,.7);stroke-width:1.2}}
.mark--mono path:first-child{{fill:#1B2A4A}}
.mark--mono path:last-child{{stroke:#F5F7F9}}
.clear{{position:relative;display:grid;place-items:center;width:100%;height:134px;border:1px dashed var(--ochre-deep);border-radius:4px}}
.donts{{display:grid;gap:20px;grid-template-columns:repeat(2,1fr);margin:0;padding:0;list-style:none}}
@media(min-width:800px){{.donts{{grid-template-columns:repeat(4,1fr)}}}}
.donts li{{display:grid;gap:10px;padding:20px;border-radius:14px;background:#fff;text-align:center;font-size:.9375rem;color:var(--muted)}}
.donts li b{{color:var(--night);font-weight:600}}
.donts svg{{width:56px;height:78px;margin:0 auto}}
.swatches{{display:grid;gap:20px;grid-template-columns:repeat(2,1fr);margin:24px 0 8px}}
@media(min-width:800px){{.swatches{{grid-template-columns:repeat(4,1fr)}}}}
.sw{{display:grid;grid-template-rows:auto 1fr;gap:12px}}
.sw-chip{{display:grid;place-items:center;height:132px;border-radius:14px;font-family:var(--font-display);font-size:2.5rem;box-shadow:inset 0 0 0 1px rgba(27,42,74,.08)}}
.sw-meta b{{display:block;font-weight:600;color:var(--night)}}
.sw-meta code{{font-size:.875rem;color:var(--muted)}}
.sw-meta p{{margin:6px 0 0;font-size:.9375rem;color:var(--body);max-width:none}}
.sw-meta .sw-note{{color:var(--muted)}}
.spec{{display:grid;gap:20px;margin:16px 0}}
@media(min-width:800px){{.spec{{grid-template-columns:1fr 1fr}}}}
.spec-card{{padding:28px;border-radius:14px;background:#fff}}
.spec-card .big{{font-family:var(--font-display);font-weight:500;font-size:2rem;line-height:1.15;color:var(--night);margin-bottom:12px}}
.spec-card .mid{{font-family:var(--font-text);font-size:1.125rem;line-height:1.6}}
.spec-card h4{{margin:0 0 16px;font-family:var(--font-text);font-size:.875rem;font-weight:600;color:var(--muted);letter-spacing:0}}
.scale{{display:grid;margin:16px 0;border-top:1px solid var(--line)}}
.sc-row{{display:grid;grid-template-columns:minmax(0,1fr) 220px;gap:12px 24px;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--line)}}
.sc-sample{{font-family:var(--font-display);font-weight:500;color:var(--night);line-height:1.15}}
.sc-sample.lead{{font-family:var(--font-text);font-weight:400}}
.sc-sample.p{{font-family:var(--font-text);font-weight:400;font-size:1.125rem}}
.sc-sample.small{{font-family:var(--font-text);font-weight:600;font-size:.9375rem;color:var(--ochre-deep)}}
.sc-meta{{display:grid;gap:2px;font-size:.875rem;color:var(--muted)}}
.sc-meta b{{color:var(--night);font-weight:600}}
.sc-meta code{{color:var(--muted)}}
.forms{{display:grid;gap:32px;align-items:start}}
@media(min-width:900px){{.forms{{grid-template-columns:minmax(0,4fr) minmax(0,8fr)}}}}
.demo{{display:flex;flex-wrap:wrap;gap:12px;align-items:center;padding:24px;border-radius:14px;background:#fff}}
.demo--night{{background:var(--night)}}
.rules{{display:grid;gap:0;margin:0;padding:0;list-style:none}}
.rules li{{display:grid;gap:4px 24px;padding:16px 0;border-top:1px solid var(--line)}}
@media(min-width:800px){{.rules li{{grid-template-columns:220px minmax(0,1fr);align-items:baseline}}}}
.rules li:first-child{{border-top:0}}
.rules b{{color:var(--night);font-weight:600}}
.rules span{{color:var(--body)}}
.bad{{color:#8A3B4A;text-decoration:line-through}}
.good{{color:#1F6A35;font-weight:600}}
</style>
</head>
<body class="no-anim">
{sprite}
<header class="guide-top"><div class="wrap"><a class="brand" href="index.html">{mark()}<span><span class="brand-name">Фирменный стиль сайта</span>
<span class="brand-sub">Храм преподобного Марона Пустынника Сирийского</span></span></a>
<a class="btn btn-secondary btn-sm" href="index.html">Открыть сайт</a></div></header>
<main class="g-doc">
<h1>«Небо и купол»</h1>
<p class="g-sub">Руководство для тех, кто наполняет сайт и готовит материалы прихода: какие цвета, шрифты и формы использовать, чтобы всё, что мы делаем, узнавалось как наше.</p>

<h2>Идея</h2>
<div class="two">
<p class="g-lead">Преподобный Марон жил под открытым небом: на вершине горы, в бывшем языческом храме, уступая свой шалаш больным. Небо было его кровом. Наш храм — небольшой жёлтый дом с тёмным куполом под московским небом, ему почти триста лет.</p>
<p>Стиль соединяет эти две вещи: <b>горизонт неба</b> и <b>вертикаль купола</b>. Поэтому в дизайне много воздуха и света, главные фотографии стоят в арках-окнах, а расписание показано как небо от рассвета до полуночи.</p>
</div>
<ul class="principles">
<li><b>Небо вместо крова</b><span>Открытость и простор: светлый фон, крупные поля, ничего тесного.</span></li>
<li><b>Охра и ночь</b><span>Цвета взяты с фасада храма и с неба над ним. Новых цветов не добавляем.</span></li>
<li><b>Окно-арка</b><span>Арка — для главного: храм, икона, человек. Остальные фотографии — прямоугольные.</span></li>
</ul>

<h2>Знак</h2>
<p>Знак — арка храмового окна. Внутри неё небо: ночью вверху, днём в середине и охра стен внизу. Крест стоит в небе, как купол над храмом.</p>
<div class="g-grid" style="margin-top:20px">
<div class="g-cell">{mark("mark-xl")}<p>Основной: на светлом фоне</p></div>
<div class="g-cell g-cell--night">{mark("mark-xl mark--outline")}<p>На тёмном: тонкая светлая обводка</p></div>
<div class="g-cell">{mark("mark-xl mark--mono")}<p>Монохром: для печати и гравировки</p></div>
<div class="g-cell"><span class="clear">{mark("mark-l")}</span><p>Свободное поле вокруг — не меньше ширины знака</p></div>
</div>
<p style="margin-top:16px">Минимальная ширина знака на экране — 20 пикселей (иконка вкладки), рядом с названием храма — 28–32 пикселя.</p>
<h3>Как нельзя</h3>
<ul class="donts">
<li>{mark("mark-l")}<b>Не растягивать</b>Пропорции арки неизменны</li>
<li><svg viewBox="0 0 40 56" style="width:56px;height:78px;margin:0 auto"><path d="M2 54V20a18 18 0 0 1 36 0v34z" fill="#B5476B"/><path d="M20 9.5v12M14 14.5h12" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg><b>Не перекрашивать</b>Дополнительные цвета не используются</li>
<li><span style="display:grid;place-items:center;width:56px;height:78px;margin:0 auto;border-radius:8px;background:repeating-linear-gradient(45deg,#D9A441 0 8px,#4F8BC7 8px 16px)">{mark("mark-s")}</span><b>Не ставить на пёстрое</b>Только ровный фон или подложка</li>
<li><svg viewBox="0 0 40 56" style="width:56px;height:78px;margin:0 auto;transform:rotate(35deg)"><path d="M2 54V20a18 18 0 0 1 36 0v34z" fill="#1B2A4A"/><path d="M20 9.5v12M14 14.5h12" stroke="#fff" stroke-width="2.6" stroke-linecap="round"/></svg><b>Не поворачивать</b>Арка всегда стоит вертикально</li>
</ul>

<h2>Цвета</h2>
<p>Восемь цветов, и этого достаточно. Если нужен новый — сначала проверьте, нельзя ли обойтись этими.</p>
<div class="swatches">{colors}</div>

<h2>Типографика</h2>
<p>Две гарнитуры. Piazzolla — голос храма: заголовки, названия, цитаты. Golos Text — голос разговора: текст, расписания, кнопки. Обе хорошо читаются на телефоне и полностью поддерживают кириллицу.</p>
<div class="spec">
<div class="spec-card"><h4>Piazzolla · заголовки</h4><div class="big">Храм преподобного Марона Пустынника Сирийского</div>
<div class="big" style="font-style:italic;font-size:1.375rem">«Радуйся, Мароне пустынниче, скорбных врачу и иноков наставниче»</div>
<div class="mid" style="font-family:var(--font-display);font-size:1.0625rem">Съешь же ещё этих мягких французских булок, да выпей чаю. 0123456789</div></div>
<div class="spec-card"><h4>Golos Text · текст и интерфейс</h4><div class="mid" style="font-weight:600;font-size:1.25rem;color:var(--night)">Сегодня, пятница, 18 декабря. Божественная литургия в 8:00, всенощное бдение в 17:00.</div>
<div class="mid">Съешь же ещё этих мягких французских булок, да выпей чаю. Подать записку, помощь храму, расписание богослужений.</div>
<div class="mid" style="color:var(--muted);font-size:.9375rem">Подписи: 15 августа 2026 · +7 (499) 238-08-98 · 0123456789</div></div>
</div>
<div class="scale">{scale_rows}</div>
<p>Строка основного текста — не длиннее 66 знаков. Текст выравнивается по левому краю, без переноса слов и набора вразрядку.</p>

<h2>Форма</h2>
<h3>Арка</h3>
<div class="forms"><div><p>Верх арки — половина окружности, поэтому арка выглядит как окно храма и как икона в киоте. Вокруг фотографии — белая рамка 7 пикселей, как наличник.</p>
<p><b>В арке:</b> храм, иконы, портреты духовенства, главная страница. <b>Без арки:</b> новости, альбомы, фотографии мероприятий.</p></div>
<div class="demo" style="gap:24px"><figure class="arch arch-45" style="width:160px">{H["img"]("assets/img/church/24.jpg", "", 900, 1095)}</figure><figure class="arch arch-34" style="width:120px">{H["img"]("assets/img/icons/01.jpg", "", 900, 1231)}</figure><figure class="arch arch-34" style="width:120px">{H["img"]("assets/img/clergy/aleksandr.jpg", "", 593, 947)}</figure></div></div>

<h3>Лента дня</h3>
<div class="forms"><div><p>Службы одного дня показаны на полосе неба от 6:00 до полуночи: рассвет слева, ночь справа. Каждая служба — метка со временем, кружок «сейчас» показывает, сколько дня прошло.</p>
<p>Лента всегда сопровождается обычным списком служб: метки на ленте — только ориентир.</p></div>
<div class="demo"><div style="width:100%"><div class="ribbon" aria-hidden="true"><div class="ribbon-track"><span class="ribbon-bar"></span><span class="ribbon-elapsed" style="--now:41%"></span><span class="tick" style="--x:13.33%"><span class="tick-time">8:00</span></span><span class="tick" style="--x:62.22%"><span class="tick-time">17:00</span></span><span class="now" style="--now:41%"></span><span class="now-label" style="--now:41%">сейчас</span></div></div></div></div></div>

<h3>Фотографии</h3>
<p>Светлые, естественные снимки: храм среди зелени, люди за общим делом, дети, трапеза. Без тяжёлых фильтров, тёмных плашек и стоковых картинок. Для главной страницы — горизонтальные кадры от 1200 пикселей по ширине.</p>

<h2>Элементы интерфейса</h2>
<div class="forms"><div><p>Одна главная кнопка на экран. Действие называется словами: «Отправить записку», «Опубликовать изменения».</p></div>
<div class="stack" style="gap:16px"><div class="demo"><a class="btn btn-primary" href="#" onclick="return false">Подать записку</a><a class="btn btn-secondary" href="#" onclick="return false">Расписание на месяц</a><a class="text-link" href="#" onclick="return false">Все новости</a></div>
<div class="demo demo--night"><a class="btn btn-primary" href="#" onclick="return false">Помочь храму</a><a class="btn btn-quiet" href="#" onclick="return false">Подать записку</a></div>
<div class="demo"><div class="choice"><input type="radio" id="g1" checked><label for="g1">О здравии</label><input type="radio" id="g2"><label for="g2">Об упокоении</label></div></div></div></div>

<h2>Тон сообщений</h2>
<p>Мы говорим просто и тепло, как говорят с прихожанином у входа в храм.</p>
<ul class="rules">
<li><b>Обращение на «вы», без канцелярита</b><span><span class="bad">Осуществляется приём записок</span> → <span class="good">Записки принимают в церковной лавке</span></span></li>
<li><b>Кнопка называет действие</b><span><span class="bad">Отправить</span> → <span class="good">Отправить записку</span>, <span class="good">Опубликовать</span></span></li>
<li><b>Заголовки — обычными буквами</b><span><span class="bad">БЛАГОТВОРИТЕЛЬНАЯ ЯРМАРКА</span> → <span class="good">Благотворительная ярмарка</span></span></li>
<li><b>Даты словами, время цифрами</b><span>15 августа 2026 года; литургия в 8:00, всенощное бдение в 17:00</span></li>
<li><b>Анонс сразу отвечает: что, когда, где</b><span>«В воскресенье после поздней литургии — молебен с акафистом преподобному Марону»</span></li>
</ul>

<h2>Применение</h2>
<div class="g-grid" style="margin-top:20px">
<div class="g-cell"><span style="display:grid;place-items:center;width:96px;height:96px;border-radius:50%;background:var(--night)">{mark("mark-m")}</span><p>Аватар Telegram, MAX и других каналов</p></div>
<div class="g-cell"><span style="display:grid;place-items:center;width:96px;height:96px;border-radius:50%;background:var(--ochre)">{mark("mark-m mark--mono")}</span><p>Печать, наклейки, бейджи волонтёров</p></div>
<div class="g-cell">{mark("mark-s")}<p>Иконка сайта в браузере и на телефоне</p></div>
<div class="g-cell">{mark()}<p>В шапке рядом с названием храма</p></div>
</div>
<p style="margin-top:40px"><a class="text-link" href="index.html">Открыть сайт</a> · <a class="text-link" href="admin/index.html">Открыть дизайн админ-панели</a></p>
</main>
</body>
</html>
'''
    write("brand.html", html)
