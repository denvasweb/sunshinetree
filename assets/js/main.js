/* Sunshine Tree & Stump — demo site behavior (no tracking, no network calls) */
(function () {
  'use strict';
  var doc = document.documentElement;
  doc.classList.remove('no-js');
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;

  /* header shadow + scroll progress + hero parallax */
  var header = document.querySelector('.site-header');
  var bar = document.querySelector('.progress');
  var heroImg = document.querySelector('.arch img');
  var ticking = false;
  function onScroll() {
    var y = window.scrollY || 0;
    if (header) header.classList.toggle('scrolled', y > 8);
    if (bar) {
      var h = doc.scrollHeight - window.innerHeight;
      bar.style.transform = 'scaleX(' + (h > 0 ? Math.min(y / h, 1) : 0) + ')';
    }
    if (heroImg && !reduce && y < 900) {
      heroImg.style.marginTop = (-y * 0.05) + 'px';
    }
    ticking = false;
  }
  window.addEventListener('scroll', function () {
    if (!ticking) { ticking = true; requestAnimationFrame(onScroll); }
  }, { passive: true });
  onScroll();

  /* mobile menu */
  var burger = document.querySelector('.burger');
  var menu = document.querySelector('.menu');
  if (burger && menu) {
    burger.addEventListener('click', function () {
      var open = menu.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && menu.classList.contains('open')) {
        menu.classList.remove('open');
        burger.setAttribute('aria-expanded', 'false');
        burger.focus();
      }
    });
  }

  /* reveal on scroll */
  var items = document.querySelectorAll('.rv');
  if ('IntersectionObserver' in window && !reduce) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { en.target.classList.add('in'); io.unobserve(en.target); }
      });
    }, { threshold: 0.12, rootMargin: '0px 0px -6% 0px' });
    items.forEach(function (el) { io.observe(el); });
  } else {
    items.forEach(function (el) { el.classList.add('in'); });
  }

  /* animated counters */
  var counters = document.querySelectorAll('[data-count]');
  function runCounter(el) {
    var end = parseFloat(el.getAttribute('data-count'));
    var suffix = el.getAttribute('data-suffix') || '';
    var dur = 1600, start = null;
    function tick(t) {
      if (start === null) start = t;
      var p = Math.min((t - start) / dur, 1);
      var eased = 1 - Math.pow(1 - p, 4);
      el.textContent = Math.round(end * eased).toLocaleString('en-US') + suffix;
      if (p < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }
  if ('IntersectionObserver' in window && !reduce) {
    var co = new IntersectionObserver(function (entries) {
      entries.forEach(function (en) {
        if (en.isIntersecting) { runCounter(en.target); co.unobserve(en.target); }
      });
    }, { threshold: 0.6 });
    counters.forEach(function (el) { co.observe(el); });
  } else {
    counters.forEach(function (el) {
      el.textContent = Number(el.getAttribute('data-count')).toLocaleString('en-US') + (el.getAttribute('data-suffix') || '');
    });
  }

  /* cursor glow on cards */
  document.querySelectorAll('.glow').forEach(function (card) {
    card.addEventListener('pointermove', function (e) {
      var r = card.getBoundingClientRect();
      card.style.setProperty('--mx', (e.clientX - r.left) + 'px');
      card.style.setProperty('--my', (e.clientY - r.top) + 'px');
    });
  });

  /* visual-only estimate form */
  function formatPhone(v) {
    var d = v.replace(/\D/g, '');
    if (d.length > 10 && d.charAt(0) === '1') d = d.slice(1);
    d = d.slice(0, 10);
    if (d.length > 6) return '(' + d.slice(0, 3) + ') ' + d.slice(3, 6) + '-' + d.slice(6);
    if (d.length > 3) return '(' + d.slice(0, 3) + ') ' + d.slice(3);
    if (d.length > 0) return '(' + d;
    return '';
  }
  document.querySelectorAll('form[data-estimate]').forEach(function (form) {
    var name = form.elements.name, phone = form.elements.phone, svc = form.elements.service;
    phone.addEventListener('input', function () { phone.value = formatPhone(phone.value); });
    function setErr(input, bad) {
      input.closest('.field').classList.toggle('err', bad);
      input.setAttribute('aria-invalid', bad ? 'true' : 'false');
      return bad;
    }
    [name, phone, svc].forEach(function (el) {
      el.addEventListener('input', function () { el.closest('.field').classList.remove('err'); });
      el.addEventListener('change', function () { el.closest('.field').classList.remove('err'); });
    });
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var bad = false;
      bad = setErr(name, name.value.trim().length < 2) || bad;
      bad = setErr(phone, phone.value.replace(/\D/g, '').length !== 10) || bad;
      bad = setErr(svc, !svc.value) || bad;
      if (bad) { form.querySelector('.err input, .err select').focus(); return; }
      var wrap = form.closest('.estimate');
      var first = wrap.querySelector('.who-name');
      if (first) first.textContent = name.value.trim().split(/\s+/)[0];
      wrap.classList.add('done');
      /* Demo only: nothing is sent anywhere. */
    });
  });

  /* smooth focus on "Free estimate" links */
  document.querySelectorAll('a[href="#estimate"]').forEach(function (a) {
    a.addEventListener('click', function () {
      var f = document.querySelector('#estimate input[name="name"]');
      if (f) setTimeout(function () { f.focus({ preventScroll: true }); }, 500);
    });
  });
})();
