/* Menu, barra in alto, filmati, misuratore, richiesta di offerta. */
(function () {
  'use strict';
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto'), fermo = d.documentElement.classList.contains('calmo');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* scesi di una schermata, la barra resta in alto su fondo blu */
  var barra = d.querySelector('.testa');
  function alto() { barra.classList.toggle('fissa', scrollY > innerHeight * .6); }
  addEventListener('scroll', alto, { passive: true }); alto();

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  function vista(el, entra, esce, m) { new IntersectionObserver(function (l) { l.forEach(function (x) { (x.isIntersecting ? entra : esce)(x.target); }); }, { rootMargin: m || '0px' }).observe(el); }
  if (!fermo && 'IntersectionObserver' in window) d.querySelectorAll('video').forEach(function (v) {
    vista(v, function () { var p = v.play(); if (p) p.catch(function () {}); }, function () { v.pause(); }, '150px');
  });

  /* ---- misuratore ---- */
  var mis = d.getElementById('misura');
  if (mis) {
    var T = JSON.parse(d.getElementById('tabelle').textContent), r = mis.querySelector('input[type=range]'), im = mis.querySelector('.palco img'), palco = mis.querySelector('.palco'), serie = 'olio';
    var mila = function (n) { return String(n).replace(/\B(?=(\d{3})+$)/g, '.'); };
    var mostra = function () {
      var t = T[serie], x = t.r[r.value], h = palco.clientHeight / 2750;
      im.src = 'media/vista-' + (serie === 'olio' ? 'olio' : 'resina') + '.webp'; im.style.height = x[4] * h + 'px'; im.style.width = x[5] * h + 'px';
      im.alt = 'Vista frontale di un trasformatore da ' + mila(x[0]) + ' kVA, in scala con una persona';
      var kva = mila(x[0]) + ' kVA'; mis.querySelector('output').textContent = kva; r.setAttribute('aria-valuetext', kva);
      var peso = x[x.length - 1], v = [[x[4], 'mm'], [x[5], 'mm'], [x[6], 'mm'], [peso, 'kg'], [x[2], 'W'], [x[3], 'W'], [x[1], '%']];
      mis.querySelectorAll('.dati dd').forEach(function (e, i) { e.textContent = mila(v[i][0]) + ' ' + v[i][1]; });
      mis.querySelector('.bt').href = 'contatti.html?tipo=' + encodeURIComponent(t.n) + '&kva=' + x[0] + '#offerta';
    };
    mis.querySelectorAll('[data-serie]').forEach(function (x) {
      x.onclick = function () {
        var k = T[serie].r[r.value][0]; serie = x.dataset.serie; var l = T[serie].r; r.max = l.length - 1;
        var i = l.findIndex(function (q) { return +q[0] >= +k; }); r.value = i < 0 ? l.length - 1 : i;
        mis.querySelectorAll('[data-serie]').forEach(function (y) { y.setAttribute('aria-pressed', y === x); }); mostra();
      };
    });
    r.addEventListener('input', mostra); window.addEventListener('resize', mostra); mostra();
  }

  /* ---- richiesta: apre l'email già scritta ---- */
  var f = d.getElementById('modulo');
  if (f) {
    var q = new URLSearchParams(location.search);
    ['tipo', 'kva'].forEach(function (c) { if (q.get(c)) f[c].value = q.get(c); });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var righe = [].filter.call(f.elements, function (c) { return c.name && c.value; }).map(function (c) { return c.dataset.n + ': ' + c.value; });
      location.href = 'mailto:info@newtontrasformatori.it?subject=' + encodeURIComponent('Richiesta di offerta' + (f.kva.value ? ', ' + f.kva.value + ' kVA' : '')) + '&body=' + encodeURIComponent(righe.join('\n'));
    });
  }
})();
