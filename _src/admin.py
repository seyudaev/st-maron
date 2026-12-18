# -*- coding: utf-8 -*-
"""Дизайн-проект админ-панели: admin/index.html (статичный, без серверной части)."""
import json


def build(ROOT, H):
    icon, e, img, dstr, mark, sprite, write = H["icon"], H["e"], H["img"], H["dstr"], H["mark"], H["sprite"], H["write"]
    mark = (lambda cls="", tone="green": H["mark"](cls, tone, "../"))  # страница лежит в /admin/
    D = lambda s: __import__("datetime").date.fromisoformat(s)  # noqa: E731

    NAV = [("home", "#home", "Обзор", "layout"), ("news", "#news", "Новости и анонсы", "news"),
           ("schedule", "#schedule", "Расписание", "calendar"), ("pages", "#pages", "Страницы", "doc"),
           ("clergy", "#clergy", "Духовенство", "users"), ("gallery", "#gallery", "Фотогалереи", "image"),
           ("notes", "#notes", "Записки", "note"), ("settings", "#settings", "Настройки сайта", "settings")]

    # ---------- обзор ----------
    recent = [
        ("Праздничная литургия в деревне Покровское", "Новость", "15 августа, 18:40", "Мария К.", "pub", "Опубликована"),
        ("Расписание на декабрь 2026", "Расписание", "28 ноября, 12:05", "Сергей С.", "pub", "Опубликовано"),
        ("Благотворительная ярмарка", "Новость", "5 апреля, 20:12", "Мария К.", "pub", "Опубликована"),
        ("Рождественский концерт 2026", "Новость", "3 декабря, 09:30", "Мария К.", "draft", "Черновик"),
    ]
    rec_rows = "".join(
        f'<tr><td class="t"><a href="#news-edit">{e(t)}</a><span class="sub">{e(k)}</span></td>'
        f'<td class="num">{e(d)}</td><td class="hide-m">{e(a)}</td><td><span class="status status--{s}">{e(st)}</span></td></tr>'
        for t, k, d, a, s, st in recent)
    overview = (
        '<div class="admin-head"><div><h1>Обзор</h1><p>Что изменилось и что ждёт вашего внимания.</p></div></div>'
        '<div class="overview"><div class="stack">'
        '<div class="card"><h2>На что обратить внимание</h2><ul class="todo">'
        '<li><div><b>Расписание опубликовано до 1 января 2027 года</b><span>Службы на январь посетители не увидят, пока вы их не добавите.</span></div>'
        '<a class="btn btn-secondary btn-sm" href="#schedule">Добавить январь</a></li>'
        '<li><div><b>Три новые записки</b><span>Записки с сайта ждут передачи в церковную лавку.</span></div>'
        '<a class="btn btn-secondary btn-sm" href="#notes">Открыть записки</a></li>'
        '<li><div><b>Черновик: «Рождественский концерт 2026»</b><span>Начат 3 декабря и не опубликован.</span></div>'
        '<a class="btn btn-secondary btn-sm" href="#news-edit">Продолжить</a></li></ul></div>'
        f'<div class="card"><h2>Последние изменения</h2><table class="table"><thead><tr><th>Материал</th><th>Когда</th><th class="hide-m">Кто</th><th>Статус</th></tr></thead>'
        f'<tbody>{rec_rows}</tbody></table></div></div>'
        '<aside class="stack"><div class="card"><h2>Быстрые действия</h2><div class="quick">'
        f'<a class="btn btn-primary" href="#news-edit">{icon("plus")}Новая новость</a>'
        f'<a class="btn btn-secondary" href="#news-edit">{icon("plus")}Новое объявление</a>'
        f'<a class="btn btn-secondary" href="#schedule">{icon("calendar")}Расписание на месяц</a>'
        f'<a class="btn btn-secondary" href="#gallery">{icon("image")}Добавить фотографии</a></div></div>'
        '<div class="card"><h2>Сайт для посетителей</h2><div class="preview">'
        '<img src="../assets/img/admin/preview-home.jpg" alt="Главная страница сайта" width="640" height="400" loading="lazy"></div>'
        '<div class="preview-links"><a class="text-link" href="../index.html" target="_blank" rel="noopener">Открыть сайт в новой вкладке</a>'
        '<a class="text-link" href="../index.html" target="_blank" rel="noopener">Проверить, как выглядит на телефоне</a></div></div></aside></div>')

    # ---------- новости: список ----------
    items = [(n, "news", "pub") for n in H["NEWS"]] + [(a, "ann", "pub") for a in H["ANNOUNCEMENTS"]]
    draft = {"title": "Рождественский концерт 2026", "date": "2026-12-03", "img": ""}
    rows = ""
    for n, kind, st in items:
        date = dstr(D(n["date"])) if n.get("date") else "Без даты"
        thumb = img("../" + n["img"], "", 64, 48, loading="") if n.get("img") else '<span class="thumb" aria-hidden="true"></span>'
        rows += (f'<tr data-kind="{kind}" data-status="{st}"><td>{thumb}</td>'
                 f'<td class="t"><a href="#news-edit">{e(n["title"])}</a></td><td><span class="kind">{"Новость" if kind == "news" else "Анонс"}</span></td>'
                 f'<td class="num">{date}</td><td><span class="status status--pub">Опубликована</span></td>'
                 f'<td class="right"><a class="text-link" href="#news-edit">Изменить</a></td></tr>')
    rows += (f'<tr data-kind="news" data-status="draft"><td><span class="thumb" aria-hidden="true"></span></td>'
             f'<td class="t"><a href="#news-edit">Рождественский концерт 2026</a></td><td><span class="kind">Новость</span></td>'
             f'<td class="num">3 декабря 2026</td><td><span class="status status--draft">Черновик</span></td>'
             f'<td class="right"><a class="text-link" href="#news-edit">Изменить</a></td></tr>')
    news = (
        '<div class="admin-head"><div><h1>Новости и анонсы</h1><p>Новости рассказывают о том, что уже случилось. Анонсы приглашают на то, что будет.</p></div>'
        '<div class="actions"><a class="btn btn-primary" href="#news-edit">' + icon("plus") + 'Новая новость</a></div></div>'
        '<div class="filters" role="group" aria-label="Показать">'
        '<button type="button" data-filter="all" aria-pressed="true">Все</button><button type="button" data-filter="news" aria-pressed="false">Новости</button>'
        '<button type="button" data-filter="ann" aria-pressed="false">Анонсы</button><button type="button" data-filter="draft" aria-pressed="false">Черновики</button></div>'
        f'<div class="card card--flush"><table class="table"><thead><tr><th></th><th>Заголовок</th><th>Тип</th><th>Дата</th><th>Статус</th><th class="right">Действия</th></tr></thead>'
        f'<tbody>{rows}</tbody></table></div>')

    # ---------- новости: редактор ----------
    n = H["NEWS"][1]
    edit = (
        '<a class="back" href="#news">' + icon("left") + 'Новости и анонсы</a>'
        '<div class="admin-head"><div><h1>Изменение новости</h1><p>Последнее сохранение: 15 августа 2026, 18:40</p></div></div>'
        '<form class="two-col" onsubmit="return false"><div class="stack"><div class="card">'
        '<div class="f-group"><label for="n-title">Заголовок</label><input class="input input--title" id="n-title" value="' + e(n["title"]) + '"></div>'
        '<div class="f-group"><label for="n-lead">Короткий текст</label><textarea class="textarea" id="n-lead" rows="3">' + e(n["excerpt"]) + '</textarea>'
        '<span class="hint">Показывается в списках и на главной странице. Одно-два предложения, до 220 знаков.</span></div>'
        '<div class="f-group"><span class="label">Текст новости</span>'
        '<div class="toolbar" role="toolbar" aria-label="Форматирование">'
        '<button type="button" class="tool-b" title="Полужирный" aria-label="Полужирный">Ж</button>'
        '<button type="button" class="tool-i" title="Курсив" aria-label="Курсив">К</button>'
        '<button type="button" class="tool-h" title="Подзаголовок" aria-label="Подзаголовок">Подзаголовок</button>'
        '<button type="button" class="tool-q" title="Цитата" aria-label="Цитата">«</button><span class="sep"></span>'
        '<button type="button" title="Список" aria-label="Список" class="tool-ul">•</button>'
        '<button type="button" title="Нумерованный список" aria-label="Нумерованный список" class="tool-ol">—</button>'
        '<button type="button" class="tool-l" title="Ссылка" aria-label="Ссылка">Ссылка</button></div>'
        '<div class="editor" contenteditable="true" role="textbox" aria-multiline="true" aria-label="Текст новости">'
        '<p>15 августа 2026 года, в день празднования памяти блаженного Василия Московского, Христа ради юродивого, чудотворца, митрополит Тверской и Кашинский Амвросий совершил Божественную литургию в Покровской церкви деревни Покровское Кимрского благочиния.</p>'
        '<blockquote>Сердечно поздравляю вас с днём памяти святого блаженного Василия.</blockquote>'
        '<p>По окончании богослужения архипастырь обратился к молящимся со словом.</p></div>'
        '<span class="hint">Чтобы вставить фотографию в текст, перетащите её сюда из папки на компьютере.</span></div></div></div>'
        '<aside class="stack"><div class="card"><h2>Публикация</h2>'
        '<div class="f-group"><span class="label">Состояние</span><p style="margin:0"><span class="status status--pub">Опубликована</span></p></div>'
        '<div class="f-group"><label for="n-date">Дата</label><input class="input" id="n-date" type="date" value="' + n["date"] + '"></div>'
        '<div class="f-group"><label for="n-author">Автор</label><input class="input" id="n-author" value="Мария К."></div>'
        '<div class="f-group" style="display:grid;gap:10px">'
        '<button type="button" class="btn btn-primary js-toast" data-msg="Изменения сохранены и опубликованы">Сохранить и опубликовать</button>'
        '<button type="button" class="btn btn-secondary js-toast" data-msg="Черновик сохранён">Сохранить как черновик</button>'
        '<a class="btn btn-quiet" style="color:var(--night);border-color:var(--line)" href="../novost.html" target="_blank" rel="noopener">Открыть на сайте</a></div></div>'
        '<div class="card"><h2>Обложка</h2><div class="cover">' + img("../" + n["img"], "", 640, 427, loading="") + '</div>'
        '<div class="f-group" style="margin-top:12px;display:grid;gap:10px"><button type="button" class="btn btn-secondary btn-sm js-toast" data-msg="Загрузите файл — в прототипе загрузка не подключена">Заменить фотографию</button></div>'
        '<span class="hint">Горизонтальный кадр, от 1200 × 800 пикселей. На главной странице фотография обрезается по формату 3:2.</span></div>'
        '<div class="card"><h2>Тип и рубрики</h2><div class="f-group"><span class="label">Тип</span><div class="seg">'
        '<input type="radio" id="k1" name="kind" checked><label for="k1">Новость</label><input type="radio" id="k2" name="kind"><label for="k2">Анонс</label></div></div>'
        '<div class="f-group"><span class="label">Рубрики</span><div class="checks">'
        + "".join(f'<label class="check"><input type="checkbox"{" checked" if t in ("Праздник", "Покровское") else ""}>{t}</label>' for t in ["Праздник", "Покровское", "Воскресная школа", "Молодёжный клуб", "Социальное служение"])
        + '</div></div></div></aside></form>')

    # ---------- расписание ----------
    sched = (
        '<div class="admin-head"><div><h1>Расписание богослужений</h1><p>Изменения видны посетителям только после публикации.</p></div>'
        '<div class="actions"><a class="btn btn-secondary" href="../raspisanie.html" target="_blank" rel="noopener">Открыть на сайте</a></div></div>'
        '<div class="pub-bar"><div><b>Опубликовано до 1 января 2027 года</b> <span>· есть непубликованные изменения за 20 декабря</span></div>'
        '<div class="actions"><button type="button" class="btn btn-secondary js-toast" data-msg="Черновик расписания сохранён">Сохранить черновик</button>'
        '<button type="button" class="btn btn-primary js-toast" data-msg="Изменения расписания опубликованы">Опубликовать изменения</button></div></div>'
        '<div class="sched-editor"><div class="card"><div class="acal-top"><h2 id="acal-title">Декабрь 2026</h2>'
        '<div class="day-nav"><button type="button" class="icon-btn" id="acal-prev" aria-label="Предыдущий месяц">' + icon("left") + '</button>'
        '<button type="button" class="icon-btn" id="acal-next" aria-label="Следующий месяц">' + icon("right") + '</button></div></div>'
        '<div class="acal-grid" id="acal"></div>'
        '<ul class="cal-legend"><li><i></i>Праздничный день</li><li><i style="background:var(--ochre-soft);box-shadow:inset 0 0 0 1.5px var(--ochre)"></i>Есть непубликованные изменения</li>'
        '<li><i style="background:transparent;box-shadow:inset 0 0 0 1.5px var(--field)"></i>Служб нет</li></ul></div>'
        '<div class="card" id="day-edit"></div></div>')

    # ---------- страницы ----------
    pages = [("Главная страница", "/", "2 декабря 2026"), ("О храме", "/hram", "20 ноября 2026"),
             ("Преподобный Марон", "/maron", "14 ноября 2026"), ("Духовенство", "/duhovenstvo", "3 ноября 2026"),
             ("Жизнь прихода", "/prihod", "28 октября 2026"), ("Подать записку", "/treby", "12 октября 2026"),
             ("Помощь храму", "/pomoshh", "12 октября 2026"), ("Контакты и как добраться", "/kontakty", "5 октября 2026")]
    prow = "".join(
        f'<tr><td class="t"><a href="#" onclick="return false">{e(t)}</a></td><td class="num">{a}</td><td class="num">{e(d)}</td>'
        f'<td class="right"><a class="text-link" href="#" onclick="return false">Изменить</a></td></tr>' for t, a, d in pages)
    pages_html = (
        '<div class="admin-head"><div><h1>Страницы</h1><p>Тексты, которые редко меняются: о храме, преподобном Мароне, приходе.</p></div></div>'
        f'<div class="card card--flush"><table class="table"><thead><tr><th>Страница</th><th>Адрес</th><th>Изменена</th><th class="right">Действия</th></tr></thead><tbody>{prow}</tbody></table></div>')

    # ---------- духовенство ----------
    crow = "".join(
        f'<tr><td><img src="../{c["img"]}" alt="" width="48" height="64"></td><td class="t">{e(c["name"])}<span class="sub">{e(c["role"])}</span></td>'
        f'<td class="num">—</td><td class="right"><button type="button" class="icon-btn" aria-label="Выше">{icon("left")}</button> '
        f'<a class="text-link" href="#" onclick="return false">Изменить</a></td></tr>' for c in H["CLERGY"])
    clergy = ('<div class="admin-head"><div><h1>Духовенство</h1><p>Порядок в этом списке повторяется на странице «Духовенство».</p></div></div>'
              f'<div class="card card--flush"><table class="table"><thead><tr><th></th><th>Имя и сан</th><th></th><th class="right">Действия</th></tr></thead><tbody>{crow}</tbody></table></div>')

    # ---------- галереи ----------
    gal = "".join(
        f'<a class="album" href="#" onclick="return false"><div class="album-photo">{img("../" + p, "", 300, 400)}</div>'
        f'<p class="album-title">{e(t)}</p><p class="album-year">{y} · {"24 фотографии" if i % 2 == 0 else "36 фотографий"}</p></a>'
        for i, (t, y, p) in enumerate(H["ALBUMS"]))
    gallery = ('<div class="admin-head"><div><h1>Фотогалереи</h1><p>Альбомы сортируются по дате: новые — первыми.</p></div>'
               '<div class="actions"><button type="button" class="btn btn-primary js-toast" data-msg="Выберите фотографии для загрузки — в прототипе загрузка не подключена">' + icon("plus") + 'Новый альбом</button></div></div>'
               f'<div class="albums">{gal}</div>')

    # ---------- записки ----------
    notes = [
        ("Сегодня, 14:32", "О здравии", "h", "Ольги, Иоанна, отрока Сергия", "Молебен", "500 ₽", "+7 916 000-00-00", "new", "Новая"),
        ("Сегодня, 11:05", "Об упокоении", "r", "Александра, Марии, Николая", "Панихида", "300 ₽", "—", "new", "Новая"),
        ("Вчера, 19:48", "О здравии", "h", "Болящего Иоанна, Веры, Людмилы", "Литургия", "1000 ₽", "+7 903 000-00-00", "new", "Новая"),
        ("16 декабря, 17:20", "О здравии", "h", "Елены, Петра", "Молебен с акафистом преподобному Марону", "Другая сумма", "—", "sent", "Передана"),
        ("15 декабря, 10:02", "Об упокоении", "r", "Анны, Ивана, Нины", "Литургия", "300 ₽", "—", "sent", "Передана"),
    ]
    nrow = ""
    for d, kind, kc, names, svc, amount, phone, st, stl in notes:
        nrow += (f'<tr data-status="{st}"><td class="num">{d}</td><td><span class="kind kind--{"rep" if kc == "r" else ""}">{kind}</span></td>'
                 f'<td class="t">{names}<span class="sub">{svc}</span></td><td class="num">{amount}</td><td class="num">{phone}</td>'
                 f'<td><span class="status status--{st}">{stl}</span></td>'
                 f'<td class="right"><button type="button" class="btn btn-secondary btn-sm js-note"{" disabled" if st == "sent" else ""}>{"Передана" if st == "sent" else "Передать в лавку"}</button></td></tr>')
    notes_html = (
        '<div class="admin-head"><div><h1>Записки</h1><p>Записки, поданные на сайте. Распечатайте список и передайте в церковную лавку.</p></div>'
        '<div class="actions"><button type="button" class="btn btn-secondary js-toast" data-msg="Список отправлен на печать">Распечатать новые</button></div></div>'
        '<div class="filters" role="group" aria-label="Показать"><button type="button" data-nfilter="all" aria-pressed="true">Все</button>'
        '<button type="button" data-nfilter="new" aria-pressed="false">Новые <span class="count" style="margin-left:6px">3</span></button>'
        '<button type="button" data-nfilter="sent" aria-pressed="false">Переданные</button></div>'
        f'<div class="card card--flush"><table class="table"><thead><tr><th>Когда</th><th>Записка</th><th>Имена</th><th>Пожертвование</th><th class="hide-m">Телефон</th><th>Статус</th><th class="right">Действия</th></tr></thead>'
        f'<tbody>{nrow}</tbody></table></div>')

    # ---------- настройки ----------
    S = H["SITE"]
    def fld(label, ctl, hint=""):
        return f'<div class="f-group"><label>{e(label)}</label>{ctl}' + (f'<span class="hint">{e(hint)}</span>' if hint else "") + "</div>"
    settings = (
        '<div class="admin-head"><div><h1>Настройки сайта</h1><p>Эти данные показываются на всех страницах: в шапке, подвале и на странице контактов.</p></div>'
        '<div class="actions"><button type="button" class="btn btn-primary js-toast" data-msg="Настройки сохранены">Сохранить</button></div></div>'
        '<div class="two-col"><div class="stack"><div class="card"><h2>Храм</h2>'
        + fld("Название храма", f'<input class="input" value="{e(S["name"])}">')
        + fld("Как назвать коротко", '<input class="input" value="Храм преподобного Марона">', "Шапка сайта и заголовок вкладки браузера")
        + '<div class="f-row">' + fld("Адрес", f'<input class="input" value="{e(S["address"])}">') + fld("Станции метро", '<input class="input" value="«Октябрьская», «Полянка»">') + '</div>'
        + '<div class="f-row">' + fld("Телефон", f'<input class="input" value="{e(S["phone"])}">') + fld("Электронная почта", f'<input class="input" value="{e(S["email"])}">') + '</div>'
        + '</div><div class="card"><h2>Помощь храму</h2>'
        + fld("Реквизиты для пожертвования", '<textarea class="textarea" rows="4" placeholder="Получатель, расчётный счёт, банк, БИК, назначение платежа"></textarea>',
              "Показываются на странице «Помощь храму».") + '</div></div>'
        '<aside class="stack"><div class="card"><h2>Церковная лавка</h2>'
        + '<div class="f-row">' + fld("Пн–Сб", '<input class="input" value="10:00–19:00, обед 14:00–14:40">') + fld("Воскресенье", '<input class="input" value="9:30–17:00">') + '</div></div>'
        '<div class="card"><h2>Социальные сети и мессенджеры</h2>'
        + fld("Telegram", f'<input class="input" value="{e(S["telegram"])}">') + fld("MAX", f'<input class="input" value="{e(S["max"])}">') + '</div>'
        '<div class="card"><h2>Редакторы</h2>'
        '<table class="table"><tbody><tr><td class="t">Мария К.<span class="sub">Редактор новостей</span></td><td class="right"><a class="text-link" href="#" onclick="return false">Изменить</a></td></tr>'
        '<tr><td class="t">Сергей С.<span class="sub">Администратор</span></td><td class="right"><a class="text-link" href="#" onclick="return false">Изменить</a></td></tr></tbody></table>'
        '<div style="margin-top:16px"><button type="button" class="btn btn-secondary btn-sm js-toast" data-msg="Приглашение отправлено">Пригласить редактора</button></div></div></aside></div>')

    views = {"home": overview, "news": news, "news-edit": edit, "schedule": sched, "pages": pages_html,
             "clergy": clergy, "gallery": gallery, "notes": notes_html, "settings": settings}
    views_html = "".join(f'<section class="view" id="view-{k}"{"" if k == "home" else " hidden"}>{v}</section>' for k, v in views.items())
    nav = "".join(
        f'<a href="{h}" data-key="{k}">{icon(ic)}<span>{e(l)}</span>' + ('<span class="count">3</span>' if k == "notes" else "") + "</a>"
        for k, h, l, ic in NAV)

    html = f'''<!DOCTYPE html>
<html lang="ru">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="robots" content="noindex">
<title>Управление сайтом — {e(S["name"])}</title>
<link rel="icon" href="../assets/img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="../assets/css/style.css">
<link rel="stylesheet" href="../assets/css/admin.css">
</head>
<body class="admin">
{sprite}
<div class="admin-shell">
  <aside class="admin-side">
    <a class="admin-brand" href="#home">{mark()}<span><b>Храм преподобного Марона</b><span>Управление сайтом</span></span></a>
    <nav class="admin-nav" aria-label="Разделы панели">{nav}</nav>
    <div class="admin-side-foot"><button type="button" class="admin-out">{icon("logout")}Выйти</button></div>
  </aside>
  <div class="admin-main">
    <div class="admin-top"><span class="proto-note">Дизайн-проект: изменения не сохраняются</span>
      <span class="admin-user"><i>МК</i>Мария К., редактор</span></div>
    {views_html}
  </div>
</div>
<script type="application/json" id="sched-data">{json.dumps(H["SCHEDULE"], ensure_ascii=False)}</script>
<div class="toast" role="status" aria-live="polite">{icon("check")}<span></span></div>
<script src="../assets/js/admin.js"></script>
</body>
</html>
'''
    write("admin/index.html", html)
