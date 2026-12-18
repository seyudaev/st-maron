/* Админ-панель: логика дизайн-проекта (без серверной части) */
(function () {
  'use strict';
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };
  var svg = function (d, cls) { return '<svg class="icon ' + (cls || '') + '" viewBox="0 0 24 24" aria-hidden="true">' + d + '</svg>'; };
  var I = {
    trash: svg('<path d="M5.5 7.5h13M9.5 7.5V5h5v2.5M8 7.5l.8 12h6.4l.8-12M10.5 11v5M13.5 11v5"/>'),
    plus: svg('<path d="M12 5v14M5 12h14"/>'),
    copy: svg('<rect x="8" y="8" width="11" height="11" rx="2"/><path d="M16 8V6a2 2 0 0 0-2-2H6a2 2 0 0 0-2 2v8a2 2 0 0 0 2 2h2"/>')
  };

  /* ---------- переходы между разделами ---------- */
  function route() {
    var h = (location.hash || '#home').slice(1);
    if (!document.getElementById('view-' + h)) h = 'home';
    $$('.view').forEach(function (v) { v.hidden = v.id !== 'view-' + h; });
    var key = h === 'news-edit' ? 'news' : h;
    var nav = $('.admin-nav');
    $$('.admin-nav a').forEach(function (a) {
      if (a.dataset.key === key) {
        a.setAttribute('aria-current', 'page');
        if (nav.scrollWidth > nav.clientWidth) nav.scrollLeft = Math.max(0, a.offsetLeft - nav.offsetLeft - 12);
      } else a.removeAttribute('aria-current');
    });
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', route);
  route();

  /* ---------- уведомления ---------- */
  var toast = $('.toast'), tTimer;
  function showToast(msg) {
    toast.querySelector('span').textContent = msg;
    toast.classList.add('is-on');
    clearTimeout(tTimer);
    tTimer = setTimeout(function () { toast.classList.remove('is-on'); }, 2600);
  }
  $$('.js-toast').forEach(function (b) { b.addEventListener('click', function () { showToast(b.dataset.msg); }); });

  /* ---------- фильтры списков ---------- */
  function filters(attr, view) {
    var btns = $('[' + attr + ']');
    if (!btns) return;
    $$('[' + attr + ']').forEach(function (b) {
      b.addEventListener('click', function () {
        var f = b.getAttribute(attr);
        $$('[' + attr + ']').forEach(function (x) { x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
        $$('#' + view + ' tbody tr').forEach(function (tr) {
          tr.hidden = !(f === 'all' || tr.dataset.kind === f || tr.dataset.status === f);
        });
      });
    });
  }
  filters('data-filter', 'view-news');
  filters('data-nfilter', 'view-notes');

  /* ---------- записки ---------- */
  $$('.js-note').forEach(function (b) {
    b.addEventListener('click', function () {
      var tr = b.closest('tr');
      tr.dataset.status = 'sent';
      var st = tr.querySelector('.status');
      st.className = 'status status--sent';
      st.textContent = 'Передана';
      b.disabled = true;
      b.textContent = 'Передана';
      showToast('Записка отмечена как переданная');
    });
  });

  /* ---------- расписание ---------- */
  var cal = $('#acal'), edit = $('#day-edit');
  if (!cal) return;
  var data = JSON.parse($('#sched-data').textContent);
  var byDate = {};
  data.forEach(function (d) { byDate[d.d] = d; });
  var changed = { '2026-12-20': true };
  var y = 2026, m = 12, selected = '2026-12-20';
  var DOW = ['Пн', 'Вт', 'Ср', 'Чт', 'Пт', 'Сб', 'Вс'];
  var DOWF = ['понедельник', 'вторник', 'среда', 'четверг', 'пятница', 'суббота', 'воскресенье'];
  var MONTHS = ['Январь', 'Февраль', 'Март', 'Апрель', 'Май', 'Июнь', 'Июль', 'Август', 'Сентябрь', 'Октябрь', 'Ноябрь', 'Декабрь'];
  var GEN = ['января', 'февраля', 'марта', 'апреля', 'мая', 'июня', 'июля', 'августа', 'сентября', 'октября', 'ноября', 'декабря'];
  var PRIESTS = ['Кто служит', 'о. Александр', 'о. Анатолий', 'о. Андрей', 'о. Андрей мл.', 'о. Дмитрий', 'служат все'];
  var NAMES = ['Утреня и Божественная литургия', 'Божественная литургия', 'Ранняя Божественная литургия', 'Поздняя Божественная литургия',
    'Детская Божественная литургия', 'Всенощное бдение', 'Вечернее богослужение', 'Вечерня с акафистом Богородице', 'Вечерня и утреня с полиелеем',
    'Молебен о болящих «Всецарице»', 'Молебен о семье святых Петра и Февронии', 'Молебен с акафистом преподобному Марону', 'Молебен о воинах', 'Панихида'];
  var TPL = {
    weekday: [['8:00', 'Утреня и Божественная литургия', ''], ['18:00', 'Вечернее богослужение', '']],
    sunday: [['7:00', 'Ранняя Божественная литургия', ''], ['9:30', 'Поздняя Божественная литургия', ''], ['', 'Молебен о воинах', ''], ['16:00', 'Молебен с акафистом преподобному Марону', '']],
    feast: [['8:00', 'Утреня и Божественная литургия', ''], ['17:00', 'Всенощное бдение', 'служат все']]
  };

  function pad(n) { return String(n).padStart(2, '0'); }
  function renderCal() {
    $('#acal-title').textContent = MONTHS[m - 1] + ' ' + y;
    var first = new Date(y, m - 1, 1), lead = (first.getDay() + 6) % 7, days = new Date(y, m, 0).getDate();
    var html = DOW.map(function (d, i) { return '<span class="acal-dow' + (i === 6 ? ' is-sun' : '') + '">' + d + '</span>'; }).join('');
    html += '<span class="acal-day is-off" aria-hidden="true"></span>'.repeat(lead);
    for (var d = 1; d <= days; d++) {
      var iso = y + '-' + pad(m) + '-' + pad(d);
      var cls = ['acal-day'];
      if (!byDate[iso]) cls.push('is-empty');
      if (byDate[iso] && byDate[iso].feast) cls.push('is-feast');
      if (changed[iso]) cls.push('is-changed');
      if (iso === selected) cls.push('is-selected');
      html += '<button type="button" class="' + cls.join(' ') + '" data-date="' + iso + '" aria-label="' + d + ' ' + GEN[m - 1] + '">' + d + '</button>';
    }
    cal.innerHTML = html;
  }
  function rowHtml(sv) {
    var opts = PRIESTS.map(function (p) { return '<option' + (p === sv.p ? ' selected' : '') + '>' + p + '</option>'; }).join('');
    var t = sv.t ? sv.t.split(':') : ['', ''];
    return '<li class="sv-row"><input class="input" type="time" value="' + (sv.t ? pad(t[0]) + ':' + pad(t[1]) : '') + '" aria-label="Время">'
      + '<input class="input" list="svc-names" value="' + sv.n.replace(/"/g, '&quot;') + '" aria-label="Название службы">'
      + '<button type="button" class="icon-btn sv-del" aria-label="Удалить службу">' + I.trash + '</button>'
      + '<select class="select" aria-label="Кто служит">' + opts + '</select></li>';
  }
  function renderDay() {
    var d = byDate[selected], day = new Date(selected + 'T00:00:00');
    var dow = day.getDay() === 0 ? 6 : day.getDay() - 1;
    var wf = DOWF[dow];
    var title = wf.charAt(0).toUpperCase() + wf.slice(1) + ', ' + day.getDate() + ' ' + GEN[day.getMonth()];
    var head = '<h2 style="font-family:var(--font-display);font-size:1.5rem;font-weight:500;margin-bottom:16px">' + title + '</h2>'
      + '<datalist id="svc-names">' + NAMES.map(function (n) { return '<option value="' + n + '">'; }).join('') + '</datalist>'
      + '<div class="f-group"><label>Память дня</label><input class="input js-change" value="' + (d ? d.note.replace(/"/g, '&quot;') : '') + '" placeholder="Например: преподобного Саввы Освященного"></div>'
      + '<div class="f-group"><label class="check"><input type="checkbox" class="js-change"' + (d && d.feast ? ' checked' : '') + '> Праздничный день — отмечается в календаре</label></div>'
      + '<h3 style="font-family:var(--font-text);font-size:1rem;font-weight:600;margin:22px 0 10px">Службы</h3>';
    if (!d || !d.sv.length) {
      head += '<p style="margin:0 0 12px;color:var(--muted)">Служб на этот день ещё нет. Добавьте первую службу или примените шаблон.</p>';
    }
    var rows = '<ol class="sv-rows">' + (d ? d.sv.map(rowHtml).join('') : '') + '</ol>'
      + '<button type="button" class="btn btn-secondary btn-sm sv-add">' + I.plus + 'Добавить службу</button>'
      + '<div class="day-tools"><div><label class="check" style="min-height:40px"><input type="checkbox" class="js-change"' + (changed[selected] ? ' checked' : '') + '> Изменения внесены, но не опубликованы</label></div>'
      + '<div>Шаблон дня <button type="button" class="btn btn-secondary btn-sm tpl" data-tpl="weekday">Будни</button>'
      + '<button type="button" class="btn btn-secondary btn-sm tpl" data-tpl="sunday">Воскресенье</button>'
      + '<button type="button" class="btn btn-secondary btn-sm tpl" data-tpl="feast">Праздник</button></div></div>';
    edit.innerHTML = head + rows;
  }
  function markChanged() { changed[selected] = true; renderCal(); }

  $('#acal-prev').addEventListener('click', function () { m--; if (m < 1) { m = 12; y--; } renderCal(); });
  $('#acal-next').addEventListener('click', function () { m++; if (m > 12) { m = 1; y++; } renderCal(); });
  cal.addEventListener('click', function (ev) {
    var b = ev.target.closest('.acal-day');
    if (!b) return;
    selected = b.dataset.date;
    if (!byDate[selected]) byDate[selected] = { d: selected, note: '', sv: [] };
    renderCal();
    renderDay();
    if (window.innerWidth < 1000) edit.scrollIntoView({ behavior: 'smooth', block: 'start' });
  });
  edit.addEventListener('click', function (ev) {
    var add = ev.target.closest('.sv-add'), del = ev.target.closest('.sv-del'), tpl = ev.target.closest('.tpl');
    if (add) {
      var ol = $('.sv-rows', edit);
      var li = document.createElement('li');
      ol.appendChild(li);
      li.outerHTML = rowHtml({ t: '', n: '', p: '' });
      markChanged();
    }
    if (del) {
        var row = del.closest('.sv-row');
        var items = $$('.sv-row', edit);
        if (items.length > 1) row.remove(); else row.replaceWith(Object.assign(document.createElement('li'), { className: 'sv-row', innerHTML: rowHtml({ t: '', n: '', p: '' }).replace(/^<li[^>]*>|<\/li>$/g, '') }));
        markChanged();
    }
    if (tpl) {
      var d = byDate[selected];
      d.sv = TPL[tpl.dataset.tpl].map(function (r) { return { t: r[0], n: r[1], p: r[2] }; });
      renderDay();
      markChanged();
    }
  });
  edit.addEventListener('change', function (ev) {
    if (ev.target.classList.contains('js-change') && ev.target.type === 'checkbox' && ev.target.closest('.day-tools')) {
      if (!ev.target.checked) delete changed[selected];
      renderCal();
      return;
    }
    markChanged();
  });
  renderCal();
  renderDay();
})();
