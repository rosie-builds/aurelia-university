/* Aurelia University — interaction layer */
(function () {
  var root = document.documentElement;
  document.documentElement.classList.add('js');

  /* ---------- theme ---------- */
  function setTheme(t) {
    root.setAttribute('data-theme', t);
    try { localStorage.setItem('aurelia-theme', t); } catch (e) {}
    document.querySelectorAll('[data-theme-toggle]').forEach(function (b) {
      b.setAttribute('aria-label', t === 'dark' ? b.dataset.labelLight : b.dataset.labelDark);
    });
  }
  document.querySelectorAll('[data-theme-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      setTheme(root.getAttribute('data-theme') === 'dark' ? 'light' : 'dark');
    });
  });

  /* ---------- language ---------- */
  function setLang(l) {
    root.setAttribute('data-lang', l);
    root.setAttribute('lang', l);
    root.setAttribute('dir', l === 'ar' ? 'rtl' : 'ltr');
    try { localStorage.setItem('aurelia-lang', l); } catch (e) {}
    document.querySelectorAll('[data-lang-toggle]').forEach(function (b) {
      b.textContent = l === 'ar' ? 'EN' : 'ع';
      b.setAttribute('aria-label', l === 'ar' ? 'Switch to English' : 'التبديل إلى العربية');
    });
    document.querySelectorAll('option[data-en]').forEach(function (o) {
      o.textContent = l === 'ar' ? o.dataset.ar : o.dataset.en;
    });
    document.querySelectorAll('[data-ph-en]').forEach(function (i) {
      i.placeholder = l === 'ar' ? i.dataset.phAr : i.dataset.phEn;
    });
  }
  document.querySelectorAll('[data-lang-toggle]').forEach(function (btn) {
    btn.addEventListener('click', function () {
      setLang(root.getAttribute('data-lang') === 'ar' ? 'en' : 'ar');
    });
  });

  /* sync toggles with stored state */
  setLang(root.getAttribute('data-lang') === 'ar' ? 'ar' : 'en');
  setTheme(root.getAttribute('data-theme') === 'dark' ? 'dark' : 'light');

  /* ---------- header ---------- */
  var header = document.querySelector('.header');
  var bar = document.querySelector('.progress');
  var toTop = document.querySelector('.to-top');
  function onScroll() {
    var y = window.scrollY || window.pageYOffset;
    if (header) header.classList.toggle('is-stuck', y > 24);
    if (bar) {
      var h = document.body.scrollHeight - window.innerHeight;
      bar.style.width = (h > 0 ? (y / h) * 100 : 0) + '%';
    }
    if (toTop) toTop.classList.toggle('show', y > 900);
    document.querySelectorAll('[data-parallax]').forEach(function (el) {
      var speed = parseFloat(el.dataset.parallax) || 0.06;
      var rect = el.getBoundingClientRect();
      if (rect.bottom > -200 && rect.top < window.innerHeight + 200) {
        el.style.transform = 'translate3d(0,' + (-(rect.top - window.innerHeight / 2) * speed).toFixed(1) + 'px,0)';
      }
    });
  }
  window.addEventListener('scroll', onScroll, { passive: true });
  onScroll();
  if (toTop) toTop.addEventListener('click', function () { window.scrollTo({ top: 0, behavior: 'smooth' }); });

  /* ---------- reveal ---------- */
  var revealEls = document.querySelectorAll('[data-reveal]');
  if ('IntersectionObserver' in window) {
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) {
        if (e.isIntersecting) { e.target.classList.add('in'); io.unobserve(e.target); }
      });
    }, { rootMargin: '0px 0px -8% 0px', threshold: 0.06 });
    revealEls.forEach(function (el) { io.observe(el); });
  } else {
    revealEls.forEach(function (el) { el.classList.add('in'); });
  }

  /* ---------- dropdown ---------- */
  document.querySelectorAll('.dropdown').forEach(function (dd) {
    var btn = dd.querySelector('button');
    btn.addEventListener('click', function (e) {
      e.stopPropagation();
      var open = dd.classList.toggle('open');
      btn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  });
  document.addEventListener('click', function () {
    document.querySelectorAll('.dropdown.open').forEach(function (dd) {
      dd.classList.remove('open');
      var b = dd.querySelector('button');
      if (b) b.setAttribute('aria-expanded', 'false');
    });
  });

  /* ---------- drawer ---------- */
  var drawer = document.querySelector('.drawer');
  document.querySelectorAll('[data-menu-open]').forEach(function (b) {
    b.addEventListener('click', function () { drawer.classList.add('open'); document.body.style.overflow = 'hidden'; });
  });
  document.querySelectorAll('[data-menu-close]').forEach(function (b) {
    b.addEventListener('click', function () { drawer.classList.remove('open'); document.body.style.overflow = ''; });
  });

  /* ---------- accordion ---------- */
  document.querySelectorAll('.acc-item').forEach(function (item) {
    var btn = item.querySelector('.acc-btn');
    var panel = item.querySelector('.acc-panel');
    btn.addEventListener('click', function () {
      var open = item.classList.contains('open');
      var group = item.closest('.acc');
      if (group && group.dataset.single === 'true') {
        group.querySelectorAll('.acc-item.open').forEach(function (o) {
          o.classList.remove('open');
          o.querySelector('.acc-panel').style.height = '0px';
          o.querySelector('.acc-btn').setAttribute('aria-expanded', 'false');
        });
      }
      if (open) {
        item.classList.remove('open');
        panel.style.height = '0px';
        btn.setAttribute('aria-expanded', 'false');
      } else {
        item.classList.add('open');
        panel.style.height = panel.firstElementChild.offsetHeight + 'px';
        btn.setAttribute('aria-expanded', 'true');
      }
    });
  });
  window.addEventListener('resize', function () {
    document.querySelectorAll('.acc-item.open .acc-panel').forEach(function (p) {
      p.style.height = p.firstElementChild.offsetHeight + 'px';
    });
  });

  /* ---------- programme filters ---------- */
  var progGrid = document.querySelector('[data-prog-grid]');
  if (progGrid) {
    var cards = Array.prototype.slice.call(progGrid.querySelectorAll('.prog'));
    var levelBtns = document.querySelectorAll('[data-level]');
    var facSelect = document.querySelector('[data-fac-select]');
    var search = document.querySelector('[data-prog-search]');
    var countEl = document.querySelector('[data-prog-count]');
    var emptyEl = document.querySelector('[data-prog-empty]');
    var state = { level: 'all', fac: 'all', q: '' };

    function apply() {
      var shown = 0;
      cards.forEach(function (c) {
        var okLevel = state.level === 'all' || c.dataset.level === state.level;
        var okFac = state.fac === 'all' || c.dataset.fac === state.fac;
        var okQ = !state.q || (c.dataset.title || '').toLowerCase().indexOf(state.q) > -1;
        var show = okLevel && okFac && okQ;
        c.style.display = show ? '' : 'none';
        if (show) shown++;
      });
      if (countEl) countEl.textContent = shown;
      if (emptyEl) emptyEl.style.display = shown ? 'none' : 'block';
    }
    levelBtns.forEach(function (b) {
      b.addEventListener('click', function () {
        levelBtns.forEach(function (x) { x.setAttribute('aria-pressed', 'false'); });
        b.setAttribute('aria-pressed', 'true');
        state.level = b.dataset.level;
        apply();
      });
    });
    if (facSelect) facSelect.addEventListener('change', function () { state.fac = facSelect.value; apply(); });
    if (search) search.addEventListener('input', function () {
      state.q = search.value.trim().toLowerCase();
      apply();
    });
    apply();
  }

  /* ---------- news filters ---------- */
  var newsGrid = document.querySelector('[data-news-grid]');
  if (newsGrid) {
    var items = Array.prototype.slice.call(newsGrid.querySelectorAll('[data-cat]'));
    var chips = document.querySelectorAll('[data-cat-filter]');
    chips.forEach(function (chip) {
      chip.addEventListener('click', function () {
        chips.forEach(function (c) { c.setAttribute('aria-pressed', 'false'); });
        chip.setAttribute('aria-pressed', 'true');
        var cat = chip.dataset.catFilter;
        items.forEach(function (it) {
          it.style.display = (cat === 'all' || it.dataset.cat === cat) ? '' : 'none';
        });
      });
    });
  }

  /* ---------- current year ---------- */
  document.querySelectorAll('[data-year]').forEach(function (el) { el.textContent = new Date().getFullYear(); });

  /* ---------- hero intro ---------- */
  function loaded() {
    document.body.classList.add('is-loaded');
    setTimeout(function () { document.documentElement.classList.add('anim-done'); }, 2600);
  }
  if (document.readyState === 'loading') {
    document.addEventListener('DOMContentLoaded', function () { requestAnimationFrame(loaded); });
  } else { requestAnimationFrame(loaded); }
  window.addEventListener('load', loaded);
})();
