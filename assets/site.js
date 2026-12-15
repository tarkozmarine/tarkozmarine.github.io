(function () {
  'use strict';
  var d = document, root = d.documentElement;

  /* ---------- language ---------- */
  function pick() {
    var saved = null;
    try { saved = localStorage.getItem('lang'); } catch (e) {}
    if (saved === 'ru' || saved === 'en') return saved;
    var nav = (navigator.languages && navigator.languages[0]) || navigator.language || 'en';
    return /^(ru|uk|be|kk)/i.test(nav) ? 'ru' : 'en';
  }
  function setLang(l, persist) {
    root.lang = l;
    if (persist) { try { localStorage.setItem('lang', l); } catch (e) {} }
    var t = root.getAttribute('data-title-' + l);
    if (t) d.title = t;
    var m = d.querySelector('meta[name=description]'), md = root.getAttribute('data-desc-' + l);
    if (m && md) m.setAttribute('content', md);
    d.querySelectorAll('.lang button').forEach(function (b) {
      b.setAttribute('aria-pressed', b.dataset.set === l ? 'true' : 'false');
    });
  }
  setLang(pick(), false);
  d.querySelectorAll('.lang button').forEach(function (b) {
    b.addEventListener('click', function () { setLang(b.dataset.set, true); });
  });

  /* ---------- store buttons: live link when a URL is configured ---------- */
  var cfg = window.TARKOZ_APPS || {};
  d.querySelectorAll('.store[data-app]').forEach(function (a) {
    var url = (cfg[a.dataset.app] || {})[a.dataset.store];
    if (url && /^https:\/\//.test(url)) {
      a.href = url; a.classList.remove('soon'); a.removeAttribute('aria-disabled');
      a.target = '_blank'; a.rel = 'noopener';
    }
  });

  /* ---------- mobile menu ---------- */
  var btn = d.querySelector('.menu-btn'), nav = d.querySelector('.nav');
  if (btn && nav) {
    btn.addEventListener('click', function () {
      var o = nav.classList.toggle('open');
      btn.setAttribute('aria-expanded', o ? 'true' : 'false');
    });
    nav.addEventListener('click', function (e) {
      if (e.target.closest('a')) { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
    d.addEventListener('keydown', function (e) {
      if (e.key === 'Escape') { nav.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }

  /* ---------- reveal on scroll ---------- */
  var els = d.querySelectorAll('.rv');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.08 });
    els.forEach(function (el) { io.observe(el); });
  } else {
    els.forEach(function (el) { el.classList.add('in'); });
  }
})();
