# -*- coding: utf-8 -*-
"""Руководство по фирменному стилю 3.0 «Под открытым небом»: brand.html"""


ORN = '<svg viewBox="0 0 22 30" aria-hidden="true" focusable="false"><path d="M1.5 29V12A9.5 9.5 0 0 1 20.5 12V29" fill="none" stroke="currentColor" stroke-width="1.6"/><path d="M4.5 29V13A6.5 6.5 0 0 1 17.5 13V29" fill="none" stroke="currentColor" stroke-width="1.2"/></svg>'


def build(ROOT, H):
    icon, e, mark, write = H["icon"], H["e"], H["mark"], H["write"]

    def sw(name, role, hexv, fg, note=""):
        return (f'<div class="sw"><div class="sw-chip" style="background:{hexv};color:{fg}"><span>Аа</span></div>'
                f'<div class="sw-meta"><b>{e(name)}</b><code>{hexv}</code><p>{e(role)}</p>'
                + (f'<p class="sw-note">{e(note)}</p>' if note else "") + "</div></div>")

    colors = "".join([
        sw("Зелёный", "Основной цвет: знак, тонкие линии, спокойные акценты. Не заливать им большие тёмные области.", "#63805B", "#FFFFFF"),
        sw("Тёмно-зелёный", "Кнопки, ссылки, активные состояния — всё, что должно быть контрастным.", "#466247", "#FFFFFF"),
        sw("Шалфей", "Мягкие подложки, иконки на тёмном фоне, кнопки на тёмных полосах.", "#A9B79B", "#30382E"),
        sw("Светло-зелёный", "Панели, чередование секций, поля карточек.", "#E5EBDF", "#30382E"),
        sw("Тёплая бумага", "Фон страницы. Белый — только для карточек и рамок.", "#F7F4EC", "#30382E"),
        sw("Охра", "Только декоративные акценты: праздничные отметки, редкий орнамент. Не для кнопок и ссылок.", "#BEA16E", "#30382E"),
        sw("Текст", "Заголовки, основной текст, тёмные полосы и подвал.", "#30382E", "#F7F4EC"),
        sw("Вторичный текст", "Подписи, подсказки, неактивные состояния.", "#626B5F", "#FFFFFF"),
    ])
    scale = [("Заголовок страницы", "44–64 px · на телефоне 34–42", "Cormorant Garamond 500", "display"),
             ("Заголовок раздела", "32–44 px · на телефоне 28–34", "Cormorant Garamond 500–600", "h2"),
             ("Подзаголовок", "24–28 px", "Cormorant Garamond 600", "h3"),
             ("Основной текст", "16–18 px · межстрочный 1,55–1,7", "Golos Text 400", "p"),
             ("Подписи и даты", "14–15 px", "Golos Text 500", "small")]
    scale_rows = "".join(
        f'<div class="sc-row"><div class="sc-sample {cls}">{e(t)}</div><div class="sc-meta"><b>{e(t)}</b><code>{e(s)}</code><span>{e(f)}</span></div></div>'
        for t, s, f, cls in scale)

    html = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Фирменный стиль «Под открытым небом» — {e(H["SITE"]["name"])}</title>
<link rel="icon" href="assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="assets/css/style.css">
<style>
.guide-top{{border-bottom:1px solid var(--line);background:var(--lime)}}
.guide-top .wrap{{display:flex;align-items:center;justify-content:space-between;gap:16px;min-height:72px}}
.guide-top .brand-mark{{height:48px}}
.g-doc{{max-width:960px;margin:0 auto;padding:clamp(32px,5vw,64px) var(--gutter) 96px}}
.g-doc h1{{margin-bottom:12px}}
.g-doc h2{{margin:64px 0 8px;padding-top:24px;border-top:1px solid var(--line)}}
.g-sub{{margin:0 0 28px;color:var(--muted);font-size:var(--fs-lead);line-height:1.55;max-width:64ch}}
.g-doc h3{{margin:32px 0 10px}}
.g-doc p{{max-width:66ch}}
.g-note{{margin:20px 0 0;padding:16px 20px;border-left:3px solid var(--brand-gold);background:#F6EEDC;max-width:66ch}}
.two{{display:grid;gap:28px 48px}}
@media(min-width:800px){{.two{{grid-template-columns:1fr 1fr}}}}
.principles{{display:grid;gap:16px;margin:0;padding:0;list-style:none}}
.principles li{{padding:16px 0;border-top:1px solid var(--line)}}
.principles li:first-child{{border-top:0;padding-top:0}}
.principles b{{display:block;font-family:var(--font-display);font-weight:600;font-size:1.375rem;color:var(--night)}}
.locks{{display:grid;gap:20px;margin:20px 0;grid-template-columns:1fr}}
@media(min-width:800px){{.locks{{grid-template-columns:1fr 1fr}}}}
.lock-card{{display:grid;place-items:center;min-height:200px;padding:28px;border-radius:12px;background:#fff;box-shadow:var(--shadow-card)}}
.lock-card--dark{{background:#30382E}}
.lock-h{{display:flex;align-items:center;gap:18px}}
.lock-h .brand-mark{{height:72px}}
.lock-h .n{{font-family:var(--font-display);font-weight:600;font-size:1.5rem;line-height:1.15;color:var(--night)}}
.lock-h .s{{display:block;margin-top:4px;font-family:var(--font-text);font-weight:400;font-size:.9375rem;color:var(--muted)}}
.lock-card--dark .n{{color:#F7F4EC}}
.lock-card--dark .s{{color:#C9CFC2}}
.lock-v{{display:grid;justify-items:center;gap:14px;text-align:center}}
.lock-v .brand-mark{{height:96px}}
.mark-versions{{display:grid;gap:16px;margin:20px 0;grid-template-columns:repeat(2,1fr)}}
@media(min-width:800px){{.mark-versions{{grid-template-columns:repeat(4,1fr)}}}}
.mv{{display:grid;gap:10px;justify-items:center;padding:20px 12px;border-radius:12px;background:#fff;box-shadow:var(--shadow-card);text-align:center}}
.mv--dark{{background:#30382E}}
.mv--tint{{background:var(--brand-light)}}
.mv img{{height:56px;width:auto}}
.mv p{{margin:0;font-size:.9375rem;color:var(--muted);max-width:none}}
.sizes{{display:flex;flex-wrap:wrap;align-items:flex-end;gap:32px;margin:20px 0;padding:20px 24px;border-radius:12px;background:var(--brand-light)}}
.sizes figure{{margin:0;text-align:center;font-size:.875rem;color:var(--muted)}}
.sizes img{{margin:0 auto 8px}}
.rules-list{{display:grid;gap:0;margin:0;padding:0;list-style:none}}
.rules-list li{{display:grid;gap:4px 24px;padding:14px 0;border-top:1px solid var(--line)}}
@media(min-width:800px){{.rules-list li{{grid-template-columns:220px minmax(0,1fr);align-items:baseline}}}}
.rules-list li:first-child{{border-top:0}}
.rules-list b{{color:var(--night);font-weight:600}}
.rules-list span{{color:var(--body)}}
.swatches{{display:grid;gap:20px;grid-template-columns:repeat(2,1fr);margin:24px 0 8px}}
@media(min-width:800px){{.swatches{{grid-template-columns:repeat(4,1fr)}}}}
.sw{{display:grid;grid-template-rows:auto 1fr;gap:12px}}
.sw-chip{{display:grid;place-items:center;height:120px;border-radius:12px;font-family:var(--font-display);font-weight:600;font-size:2.25rem}}
.sw-meta b{{display:block;font-weight:600;color:var(--night)}}
.sw-meta code{{font-size:.875rem;color:var(--muted)}}
.sw-meta p{{margin:6px 0 0;font-size:.9375rem;color:var(--body);max-width:none}}
.spec{{display:grid;gap:20px;margin:16px 0}}
@media(min-width:800px){{.spec{{grid-template-columns:1fr 1fr}}}}
.spec-card{{padding:28px;border-radius:12px;background:#fff;box-shadow:var(--shadow-card)}}
.spec-card .big{{font-family:var(--font-display);font-weight:600;font-size:2.125rem;line-height:1.12;color:var(--night);margin-bottom:12px}}
.spec-card .mid{{font-family:var(--font-text);font-size:1.0625rem;line-height:1.6}}
.spec-card h4{{margin:0 0 16px;font-family:var(--font-text);font-size:.8125rem;font-weight:600;color:var(--muted);letter-spacing:0}}
.scale{{display:grid;margin:16px 0;border-top:1px solid var(--line)}}
.sc-row{{display:grid;grid-template-columns:minmax(0,1fr) 240px;gap:12px 24px;align-items:baseline;padding:14px 0;border-bottom:1px solid var(--line)}}
.sc-sample{{font-family:var(--font-display);font-weight:600;color:var(--night);line-height:1.15}}
.sc-sample.h2{{font-size:2.25rem;font-weight:500}}
.sc-sample.h3{{font-size:1.625rem}}
.sc-sample.p{{font-family:var(--font-text);font-weight:400;font-size:1.0625rem}}
.sc-sample.small{{font-family:var(--font-text);font-weight:500;font-size:.9375rem;color:var(--muted)}}
.sc-meta{{display:grid;gap:2px;font-size:.875rem;color:var(--muted)}}
.sc-meta b{{color:var(--night);font-weight:600}}
.forms{{display:grid;gap:32px;align-items:start}}
@media(min-width:900px){{.forms{{grid-template-columns:minmax(0,4fr) minmax(0,8fr)}}}}
.demo{{display:flex;flex-wrap:wrap;gap:12px;align-items:center;padding:24px;border-radius:12px;background:#fff;box-shadow:var(--shadow-card)}}
.demo--dark{{background:#30382E}}
.orn{{display:flex;gap:9px;color:var(--brand-primary)}}
.orn svg{{width:34px;height:46px}}
.dbl{{width:120px;height:7px;border-top:1px solid var(--night);border-bottom:1px solid var(--night)}}
.frame-demo{{display:flex;flex-wrap:wrap;gap:24px;align-items:flex-end}}
</style>
</head>
<body class="no-anim">
<header class="guide-top"><div class="wrap">{H["brand_link"]()}
<a class="btn btn-secondary btn-sm" href="index.html">Открыть сайт</a></div></header>
<main class="g-doc">
<h1>«Под открытым небом»</h1>
<p class="g-sub">Айдентика 3.0 храма преподобного Марона Пустынника Сирийского. Руководство для тех, кто наполняет сайт и готовит материалы прихода: какие знак, цвета, шрифты и изображения использовать, чтобы всё, что мы делаем, узнавалось как наше.</p>

<h2>Идея</h2>
<div class="two">
<p class="g-lead" style="font-size:var(--fs-lead);line-height:1.55;color:var(--night)">Преподобный Марон жил под открытым небом: на вершине горы, уступая свой шалаш больным. Небо было его кровом. Отсюда — светлое, спокойное и открытое настроение стиля.</p>
<p>В основе — мягкий преподобнический зелёный, тёплая бумага, книжная типографика и реальные фотографии. Концепция открытого неба связана с житием святого, но не требует рисованного пейзажа: никаких мультяшных храмов, вымышленных куполов и золотых градиентов.</p>
</div>
<ul class="principles">
<li><b>Свет и воздух</b><span>Тёплый светлый фон, крупные поля, ни одного тяжёлого герба.</span></li>
<li><b>Мягкий зелёный</b><span>Зелёный — цвет знака и тонких линий. Контрастными тёмно-зелёными бывают только кнопки, ссылки и активные состояния.</span></li>
<li><b>Настоящие фотографии</b><span>Только реальные снимки храма и приходской жизни при естественном свете.</span></li>
</ul>

<h2>Знак</h2>
<p>Знак — монограмма «Марон» с двойными вертикальными штрихами и восьмиконечным православным крестом. Форма знака и крест утверждены и не изменяется: знак нельзя перерисовывать, заменять букву шрифтовым символом или растягивать.</p>
<div class="locks">
<div class="lock-card"><div class="lock-h">{mark()}<span class="n">Храм преподобного Марона<br>Пустынника Сирийского<span class="s">в Старых Панех, на Якиманке</span></span></div></div>
<div class="lock-card"><div class="lock-v">{mark()}<span class="n" style="font-family:var(--font-display);font-weight:600;font-size:1.25rem;line-height:1.2;color:var(--night)">Храм преподобного Марона<br>Пустынника Сирийского</span></div></div>
<div class="lock-card lock-card--dark"><div class="lock-h">{mark(tone="cream")}<span class="n">Храм преподобного Марона<br>Пустынника Сирийского<span class="s">в Старых Панех, на Якиманке</span></span></div></div>
<div class="lock-card"><div class="lock-h">{mark(tone="dark-green")}<span class="n">Храм преподобного Марона<br>Пустынника Сирийского<span class="s">в Старых Панех, на Якиманке</span></span></div></div>
</div>
<p>Горизонтальный логотип: знак слева, название и географическая подпись справа. Вертикальный: знак над названием. Высота знака в шапке сайта — 48–56 пикселей на компьютере и 40–44 на телефоне; свободное поле вокруг знака — не меньше 20% его ширины.</p>
<h3>Цветовые версии</h3>
<div class="mark-versions">
<div class="mv">{mark()}<p>Зелёный — основной</p></div>
<div class="mv mv--tint">{mark(tone="dark-green")}<p>Тёмно-зелёный — для контраста на светлых подложках</p></div>
<div class="mv mv--dark">{mark(tone="cream")}<p>Кремовый — инверсия на тёмном</p></div>
<div class="mv">{mark(tone="burgundy")}<p>Бордовый — специальные материалы</p></div>
</div>
<h3>Размеры</h3>
<div class="sizes">
<figure><img src="assets/brand/maron-mark-green.svg" height="96" width="82" alt=""><span>96 px</span></figure>
<figure><img src="assets/brand/maron-mark-green.svg" height="56" width="48" alt=""><span>56 px — шапка</span></figure>
<figure><img src="assets/brand/maron-mark-green.svg" height="44" width="38" alt=""><span>44 px — телефон</span></figure>
<figure><img src="assets/brand/maron-mark-green.svg" height="32" width="27" alt=""><span>32 px</span></figure>
<figure><img src="assets/brand/maron-mark-green.svg" height="16" width="14" alt=""><span>16 px</span></figure>
</div>
<p>В 32 пикселях монограмма и крест ещё различимы; в 16 пикселях двойные штрихи сливаются — для иконки вкладки знак вписан в квадрат без полей, а упрощение для 16 пикселей требует отдельного согласования.</p>
<ul class="rules-list">
<li><b>Нельзя</b><span>растягивать знак, менять пропорции, поворачивать его.</span></li>
<li><b>Нельзя</b><span>набирать букву шрифтом вместо знака или перерисовывать форму монограммы и креста.</span></li>
<li><b>Нельзя</b><span>ставить знак на пёстрый фон или на фотографию без светлой подложки.</span></li>
<li><b>Можно</b><span>использовать утверждённые цветовые версии из комплекта.</span></li>
</ul>

<h2>Цвета</h2>
<p>Зелёный не должен доминировать большими тёмными заливками. Белый текст на основном зелёном не используется: для текста на зелёном берут тёмно-зелёный или шалфей.</p>
<div class="swatches">{colors}</div>

<h2>Типографика</h2>
<p>Две гарнитуры. Cormorant Garamond — книжный голос храма: заголовки весом 500–600 и цитаты курсивом. Golos Text — голос разговора: текст, расписания, кнопки. Обе с полной кириллицей, файлы лежат в <code>assets/fonts/</code>.</p>
<div class="spec">
<div class="spec-card"><h4>Cormorant Garamond · заголовки</h4><div class="big">Храм преподобного Марона Пустынника Сирийского</div>
<div class="big" style="font-style:italic;font-weight:500;font-size:1.5rem">«Радуйся, Мароне пустынниче, скорбных врачу и иноков наставниче»</div>
<div class="big" style="font-size:1.25rem">Съешь же ещё этих мягких французских булок, да выпей чаю. 0123456789</div></div>
<div class="spec-card"><h4>Golos Text · текст и интерфейс</h4><div class="mid" style="font-weight:600;font-size:1.25rem;color:var(--night)">Сегодня, пятница, 18 декабря. Божественная литургия в 8:00, всенощное бдение в 17:00.</div>
<div class="mid">Съешь же ещё этих мягких французских булок, да выпей чаю. Подать записку, помощь храму, расписание богослужений.</div>
<div class="mid" style="color:var(--muted);font-size:.9375rem">Подписи: 15 августа 2026, +7 (499) 238-08-98, 0123456789</div></div>
</div>
<div class="scale">{scale_rows}</div>
<p>Длинные заголовки не набирают сплошными прописными. Строка основного текста — не длиннее 66 знаков, выравнивание по левому краю.</p>

<h2>Фирменная графика</h2>
<div class="forms"><div>
<p><b>Тонкая двойная линия</b> разделяет разделы и оформляет рамки. <b>Арка</b> — рамка для настоящей фотографии: храма, человека, иконы. <b>Орнамент из арок</b> — редкий, линейный, только на свободном поле.</p>
<p>Изображение креста не используется как повторяющийся фон. Паттерны малоконтрастны и живут только на полях.</p></div>
<div class="stack" style="display:grid;gap:16px">
<div class="demo"><span class="dbl"></span><span class="orn">{ORN}</span></div>
<div class="frame-demo"><figure class="arch arch-45" style="width:150px">{H["img"]("assets/img/church/24.jpg", "", 900, 1095)}</figure>
<figure class="arch arch-34" style="width:112px">{H["img"]("assets/img/icons/01.jpg", "", 900, 1231)}</figure>
<figure class="arch arch-34" style="width:112px">{H["img"]("assets/img/clergy/aleksandr.jpg", "", 593, 947)}</figure></div></div></div>

<h2>Фотографии</h2>
<p>Только реальные снимки московского храма, его интерьера, богослужений и приходской жизни. Естественный свет, спокойная цветокоррекция, без сильных фильтров. Текст не накладывают на лица и иконы. Если фотографии нет — оставляют светлый типографический экран, а не рисунок или сгенерированное изображение.</p>

<h2>Образ преподобного Марона</h2>
<p>В комплект айдентики входит художественный образ преподобного Марона — интерпретация православной иконографии, а не копия конкретной иконы. До согласования с храмом его показывают только в закрытом дизайн-превью; на публичных страницах стоит достоверная существующая икона.</p>
<div class="g-note"><b>Правила размещения.</b> Образ ставят целиком в блоке жития, с широкими полями и подписью. Его не используют в паттернах, иконках, кнопках, под текстом и в декоративной обрезке. Новый образ не генерируют.</div>

<h2>Элементы интерфейса</h2>
<div class="forms"><div><p>Одна главная кнопка на экране; радиус кнопок 6, карточек 12 пикселей. Минимальная область нажатия — 44 × 44 пикселя. У полей есть видимые подписи, состояния ошибки, фокуса, отключения и отправки.</p></div>
<div class="stack" style="display:grid;gap:16px"><div class="demo"><a class="btn btn-primary" href="#" onclick="return false">Подать записку</a><a class="btn btn-secondary" href="#" onclick="return false">Расписание на месяц</a><a class="text-link" href="#" onclick="return false">Все новости</a></div>
<div class="demo demo--dark"><a class="btn btn-primary" href="#" onclick="return false">Помочь храму</a><a class="btn btn-quiet" href="#" onclick="return false">Подать записку</a></div>
<div class="demo"><div class="choice"><input type="radio" id="g1" checked><label for="g1">О здравии</label><input type="radio" id="g2"><label for="g2">Об упокоении</label></div></div></div></div>

<h2>Тон сообщений</h2>
<p>Мы говорим просто и тепло, как говорят с прихожанином у входа в храм.</p>
<ul class="rules-list">
<li><b>Обращение на «вы», без канцелярита</b><span>«Записки принимают в церковной лавке», а не «осуществляется приём записок».</span></li>
<li><b>Кнопка называет действие</b><span>«Отправить записку», «Опубликовать изменения».</span></li>
<li><b>Заголовки — обычными буквами</b><span>«Благотворительная ярмарка», без сплошных прописных.</span></li>
<li><b>Даты словами, время цифрами</b><span>15 августа 2026 года; литургия в 8:00, всенощное бдение в 17:00.</span></li>
<li><b>Анонс сразу отвечает: что, когда, где</b><span>«В воскресенье после поздней литургии — молебен с акафистом преподобному Марону».</span></li>
</ul>

<p style="margin-top:40px"><a class="text-link" href="index.html">Открыть сайт</a> · <a class="text-link" href="variants/index.html">Варианты дизайна</a> · <a class="text-link" href="admin/index.html">Дизайн админ-панели</a></p>
</main>
</body>
</html>
'''
    write("brand.html", html)
