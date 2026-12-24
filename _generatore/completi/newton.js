/* Menu, filmati, disegno del trasformatore (unica animazione, in home), misuratore, richiesta di offerta. */
(function () {
  'use strict';
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto'), fermo = d.documentElement.classList.contains('calmo');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  function vista(el, entra, esce, m) { new IntersectionObserver(function (l) { l.forEach(function (x) { (x.isIntersecting ? entra : esce)(x.target); }); }, { rootMargin: m || '0px' }).observe(el); }
  if (!fermo && 'IntersectionObserver' in window) d.querySelectorAll('video').forEach(function (v) {
    vista(v, function () { var p = v.play(); if (p) p.catch(function () {}); }, function () { v.pause(); }, '150px');
  });

  /* ---- come lavora un trasformatore ---- */
  var s = d.getElementById('trafo');
  if (s) {
    var ns = 'http://www.w3.org/2000/svg', $ = function (i) { return d.getElementById(i); }, caso, t0 = 0, gira = false;
    var CASI = [{ da: '132.000 V', a: '20.000 V', sx: 33, dx: 5, ha: 92, hb: 14 }, { da: '20.000 V', a: '400 V', sx: 50, dx: 1, ha: 92, hb: 4 }];
    var avvolgi = function (g, x, n) {            /* n spire viste di fronte, sul braccio largo 110 centrato in x */
      g.textContent = '';
      var alto = 260, passo = alto / Math.max(n, 5), w = Math.min(passo * .74, 34), y0 = 280 - (n - 1) * passo / 2;
      for (var i = 0; i < n; i++) {
        var p = d.createElementNS(ns, 'path'), y = y0 + i * passo;
        p.setAttribute('d', 'M' + (x - 78) + ' ' + (y + 4) + 'Q' + x + ' ' + (y + 20) + ' ' + (x + 78) + ' ' + (y - 4));
        p.setAttribute('stroke-width', w); g.appendChild(p);
      }
    };
    var onda = function (el, x0, x1, h, f) { var p = '', x; for (x = x0; x <= x1; x += 4) p += (p ? 'L' : 'M') + x + ' ' + (280 - h * Math.sin((x - x0) / 46 - f)).toFixed(1); el.setAttribute('d', p); };
    var disegna = function (t) {
      var f = t * 2.6, m = Math.sin(f);
      onda($('onda-a'), 0, 262, caso.ha, f); onda($('onda-b'), 938, 1200, caso.hb, f);
      $('flusso').style.strokeDashoffset = (-Math.sin(f) * 130).toFixed(1);
      $('flusso').style.opacity = (.35 + .65 * Math.abs(Math.cos(f))).toFixed(2);
    };
    var scegli = function (i) {
      caso = CASI[i]; avvolgi($('spire-a'), 390, caso.sx); avvolgi($('spire-b'), 810, caso.dx);
      $('v-a').textContent = caso.da; $('v-b').textContent = caso.a;
      $('n-a').textContent = caso.sx + ' spire'; $('n-b').textContent = caso.dx + (caso.dx === 1 ? ' spira' : ' spire');
      s.setAttribute('aria-label', 'Disegno di un trasformatore: a sinistra entrano ' + caso.da + ' su ' + caso.sx + ' spire, a destra ne escono ' + caso.a + ' con ' + caso.dx);
      d.querySelectorAll('[data-caso]').forEach(function (x) { x.setAttribute('aria-pressed', +x.dataset.caso === i); });
      disegna(t0);
    };
    d.querySelectorAll('[data-caso]').forEach(function (x) { x.onclick = function () { scegli(+x.dataset.caso); }; });
    t0 = .6; scegli(0);
    if (!fermo && 'IntersectionObserver' in window) {
      var prima = 0, passo = function (ora) { if (!gira) return; t0 += Math.min(ora - prima, 60) / 1000; prima = ora; disegna(t0); requestAnimationFrame(passo); };
      vista(s, function () { if (!gira) { gira = true; prima = performance.now(); requestAnimationFrame(passo); } }, function () { gira = false; });
    }
  }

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
