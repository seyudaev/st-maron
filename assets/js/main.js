/* Храм преподобного Марона Пустынника Сирийского — интерактив дизайн-прототипа */
(function () {
  'use strict';

  var $ = function (sel, root) { return (root || document).querySelector(sel); };
  var $$ = function (sel, root) { return Array.prototype.slice.call((root || document).querySelectorAll(sel)); };
  var reduceMotion = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  if (/[?&]static=1/.test(location.search)) document.documentElement.classList.add('no-anim');

  function iso(d) {
    return d.getFullYear() + '-' + String(d.getMonth() + 1).padStart(2, '0') + '-' + String(d.getDate()).padStart(2, '0');
  }
  function toMin(t) {
    var p = t.split(':');
    return parseInt(p[0], 10) * 60 + parseInt(p[1], 10);
  }
  /* Лента дня: 6:00 → 24:00 */
  var START = 360, SPAN = 1080;

  /* ---------- Меню ---------- */
  var sheet = $('#menu-sheet');
  var headerBtn = $('.site-header .menu-btn');
  var opener = null;
  function openMenu(btn) {
    opener = btn || null;
    sheet.classList.add('is-open');
    document.body.classList.add('menu-locked');
    headerBtn.setAttribute('aria-expanded', 'true');
    sheet.scrollTop = 0;
    $('.menu-btn', sheet).focus();
  }
  function closeMenu() {
    sheet.classList.remove('is-open');
    document.body.classList.remove('menu-locked');
    headerBtn.setAttribute('aria-expanded', 'false');
    if (opener) opener.focus();
  }
  if (sheet) {
    headerBtn.addEventListener('click', function () { openMenu(headerBtn); });
    $('.menu-btn', sheet).addEventListener('click', closeMenu);
    var more = $('.tabbar button');
    if (more) more.addEventListener('click', function () { openMenu(more); });
    document.addEventListener('keydown', function (ev) {
      if (ev.key === 'Escape' && sheet.classList.contains('is-open')) closeMenu();
    });
  }

  var browsers = $$('.day-browser');
  /* ---------- День: выбор, «сейчас», подписи на ленте ---------- */

  function layoutLabels(day) {
    var track = $('.ribbon-track', day);
    if (!track) return;
    var labels = $$('.tick-time', day).sort(function (a, b) {
      return parseFloat(a.parentNode.style.getPropertyValue('--x')) - parseFloat(b.parentNode.style.getPropertyValue('--x'));
    });
    labels.forEach(function (l) { l.style.setProperty('--shift', '0px'); });
    var tr = track.getBoundingClientRect();
    var prevRight = -Infinity;
    labels.forEach(function (l) {
      var r = l.getBoundingClientRect();
      var left = r.left - tr.left;
      var shift = 0;
      if (left < 0) shift = -left;
      if (left + shift < prevRight + 4) shift = prevRight + 4 - left;
      if (shift) l.style.setProperty('--shift', shift.toFixed(1) + 'px');
      prevRight = left + shift + r.width;
    });
    var last = labels[labels.length - 1];
    if (last) {
      var over = last.getBoundingClientRect().right - tr.right;
      if (over > 0) {
        var cur = parseFloat(getComputedStyle(last).getPropertyValue('--shift')) || 0;
        last.style.setProperty('--shift', (cur - over).toFixed(1) + 'px');
      }
    }
    var nl = $('.now-label', day);
    if (nl && !nl.hidden) {
      nl.style.setProperty('--shift', '0px');
      var nr = nl.getBoundingClientRect();
      if (nr.left < tr.left) nl.style.setProperty('--shift', (tr.left - nr.left).toFixed(1) + 'px');
      if (nr.right > tr.right) nl.style.setProperty('--shift', (tr.right - nr.right).toFixed(1) + 'px');
    }
  }

  browsers.forEach(function (root) {
    var days = $$('.day', root);
    var byDate = {};
    days.forEach(function (d) { byDate[d.dataset.date] = d; });
    var first = days[0].dataset.date, last = days[days.length - 1].dataset.date;
    var titleEl = $('[data-role="title"]', root);
    var todayIso = iso(new Date());
    var tomorrow = new Date();
    tomorrow.setDate(tomorrow.getDate() + 1);
    var tomorrowIso = iso(tomorrow);
    var prevBtn = $('[data-day="prev"]', root);
    var nextBtn = $('[data-day="next"]', root);
    var current = first;

    function show(date, focusDay) {
      var day = byDate[date];
      if (!day) return;
      days.forEach(function (d) { d.hidden = d !== day; });
      current = date;
      var isToday = date === todayIso;
      var rel = isToday ? 'Сегодня, ' : (date === tomorrowIso ? 'Завтра, ' : '');
      if (titleEl) titleEl.textContent = rel ? rel + day.dataset.title : day.dataset.title.charAt(0).toUpperCase() + day.dataset.title.slice(1);
      var now = new Date();
      var nowMin = now.getHours() * 60 + now.getMinutes();
      $$('.tick', day).forEach(function (t) {
        var mins = START + parseFloat(t.style.getPropertyValue('--x')) / 100 * SPAN;
        t.classList.toggle('is-past', isToday && mins < nowMin);
      });
      $$('.service', day).forEach(function (s) {
        var t = $('time', s).textContent.trim();
        s.classList.toggle('is-past', isToday && t !== '—' && toMin(t) < nowMin);
      });
      var inRange = isToday && nowMin >= START;
      var marker = $('.now', day), label = $('.now-label', day), elapsed = $('.ribbon-elapsed', day);
      marker.hidden = label.hidden = elapsed.hidden = !inRange;
      if (inRange) day.style.setProperty('--now', ((nowMin - START) / SPAN * 100).toFixed(2) + '%');

      prevBtn.disabled = date === first;
      nextBtn.disabled = date === last;
      var months = $$('.cal-month').map(function (m) { return m.dataset.month; });
      var withData = months.filter(function (m) { return days.some(function (d) { return d.dataset.date.slice(0, 7) === m; }); });
      var calPrev = $('[data-cal="prev"]'), calNext = $('[data-cal="next"]');
      if (calPrev) calPrev.disabled = date.slice(0, 7) <= withData[0];
      if (calNext) calNext.disabled = date.slice(0, 7) >= withData[withData.length - 1];
      $$('.cal-day').forEach(function (b) { b.classList.toggle('is-selected', b.dataset.date === date); });
      $$('.cal-month').forEach(function (m) { m.hidden = m.dataset.month !== date.slice(0, 7); });
      layoutLabels(day);
      if (focusDay) {
        var target = day.closest('.sched-day-box');
        if (target && window.innerWidth < 1000) target.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth', block: 'start' });
      }
    }

    prevBtn.addEventListener('click', function () {
      var i = days.findIndex(function (d) { return d.dataset.date === current; });
      if (i > 0) show(days[i - 1].dataset.date, true);
    });
    nextBtn.addEventListener('click', function () {
      var i = days.findIndex(function (d) { return d.dataset.date === current; });
      if (i < days.length - 1) show(days[i + 1].dataset.date, true);
    });

    $$('.cal-day').forEach(function (b) {
      b.addEventListener('click', function () { show(b.dataset.date, true); });
    });
    $$('.cal-nav [data-cal]').forEach(function (b) {
      b.addEventListener('click', function () {
        var months = $$('.cal-month').map(function (m) { return m.dataset.month; });
        var i = months.indexOf(current.slice(0, 7));
        var j = b.dataset.cal === 'prev' ? Math.max(0, i - 1) : Math.min(months.length - 1, i + 1);
        if (j === i) return;
        var target = null;
        days.forEach(function (d) { if (!target && d.dataset.date.slice(0, 7) === months[j]) target = d.dataset.date; });
        if (target) show(target);
      });
    });

    var initial = byDate[todayIso] ? todayIso : first;
    if (location.hash) {
      var h = location.hash.slice(1);
      if (/^\d{4}-\d{2}-\d{2}$/.test(h) && byDate[h]) initial = h;
    }
    show(initial);
    if (!reduceMotion) {
      root.classList.add('ribbon-anim');
      root.addEventListener('animationend', function (ev) {
        if (ev.target.classList.contains('ribbon-bar')) root.classList.remove('ribbon-anim');
      });
    }
  });

  var resizeTimer;
  window.addEventListener('resize', function () {
    clearTimeout(resizeTimer);
    resizeTimer = setTimeout(function () {
      browsers.forEach(function (root) {
        var day = $('.day:not([hidden])', root);
        if (day) layoutLabels(day);
      });
    }, 120);
  });

  /* ---------- Вкладки «Новости / Анонсы» ---------- */
  var tabs = $$('.tabs [role="tab"]');
  if (tabs.length) {
    var selectTab = function (tab) {
      tabs.forEach(function (t) {
        var on = t === tab;
        t.setAttribute('aria-selected', on ? 'true' : 'false');
        t.tabIndex = on ? 0 : -1;
        document.getElementById(t.getAttribute('aria-controls')).hidden = !on;
      });
    };
    tabs.forEach(function (t) {
      t.addEventListener('click', function () { selectTab(t); });
      t.addEventListener('keydown', function (ev) {
        if (ev.key === 'ArrowRight' || ev.key === 'ArrowLeft') {
          ev.preventDefault();
          var i = tabs.indexOf(t);
          var n = tabs[(i + (ev.key === 'ArrowRight' ? 1 : tabs.length - 1)) % tabs.length];
          selectTab(n);
          n.focus();
        }
      });
    });
    var ann = document.getElementById('tab-ann');
    selectTab(location.hash === '#anonsy' ? ann : tabs[0]);
  }

  /* ---------- Просмотр фотографий ---------- */
  var dlg = $('.lightbox');
  if (dlg && typeof dlg.showModal === 'function') {
    var items = [], idx = 0;
    var imgEl = $('img', dlg), capEl = $('figcaption', dlg);
    var render = function () {
      var a = items[idx];
      if (!a) return;
      imgEl.src = a.getAttribute('href');
      imgEl.alt = a.dataset.caption || '';
      capEl.textContent = (items.length > 1 ? (idx + 1) + ' / ' + items.length + '  ·  ' : '') + (a.dataset.caption || '');
      $('.lightbox-prev', dlg).hidden = items.length < 2;
      $('.lightbox-next', dlg).hidden = items.length < 2;
    };
    var step = function (d) { idx = (idx + d + items.length) % items.length; render(); };
    $$('.js-lightbox').forEach(function (group) {
      $$('.lb', group).forEach(function (a) {
        a.addEventListener('click', function (ev) {
          ev.preventDefault();
          items = $$('.lb', group);
          idx = items.indexOf(a);
          render();
          dlg.showModal();
        });
      });
    });
    $('.lightbox-close', dlg).addEventListener('click', function () { dlg.close(); });
    $('.lightbox-prev', dlg).addEventListener('click', function () { step(-1); });
    $('.lightbox-next', dlg).addEventListener('click', function () { step(1); });
    dlg.addEventListener('keydown', function (ev) {
      if (ev.key === 'ArrowLeft') step(-1);
      if (ev.key === 'ArrowRight') step(1);
    });
    dlg.addEventListener('click', function (ev) { if (ev.target === dlg) dlg.close(); });
  }

  /* ---------- Формы дизайн-прототипа: проверка поля, состояние отправки ---------- */
  $$('.js-proto-form').forEach(function (f) {
    var field = $('textarea[required], input[required]', f);
    var error = field ? document.getElementById(field.getAttribute('aria-describedby').split(' ').filter(function (id) { return /-error$/.test(id); })[0]) : null;
    function setError(on) {
      if (!field || !error) return;
      field.setAttribute('aria-invalid', on ? 'true' : 'false');
      if (error) error.hidden = !on;
    }
    if (field) field.addEventListener('input', function () { if (field.value.trim()) setError(false); });
    f.addEventListener('submit', function (ev) {
      ev.preventDefault();
      var btn = $('button[type="submit"]', f);
      if (field && !field.value.trim()) {
        setError(true);
        field.focus();
        return;
      }
      setError(false);
      var done = f.nextElementSibling;
      if (!done || !done.classList.contains('form-done')) return;
      if (btn) { btn.setAttribute('aria-busy', 'true'); btn.disabled = true; }
      setTimeout(function () {
        if (btn) { btn.removeAttribute('aria-busy'); btn.disabled = false; }
        f.hidden = true;
        done.hidden = false;
        done.focus();
      }, reduceMotion ? 0 : 900);
    });
  });
})();
