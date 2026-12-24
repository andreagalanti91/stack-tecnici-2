
/* Castel del Chianti. L'apertura è ferma: qui c'è solo quello che sta sotto. */
(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, en = S.en, h = document.documentElement, calmo = h.classList.contains('calmo');
  var num = function (n, d) { return n.toLocaleString(en ? 'en-GB' : 'it-IT', { maximumFractionDigits: d || 0, useGrouping: 'always' }); };

  /* I sei passaggi: il testo scelto porta con sé la foto */
  var passi = $$('.passi button'), foto = $$('.quadro img');
  passi.forEach(function (b, i) {
    b.addEventListener('click', function () {
      passi.forEach(function (x, k) { x.setAttribute('aria-pressed', k === i); foto[k].classList.toggle('on', k === i); foto[k].setAttribute('aria-hidden', k !== i); });
    });
    foto[i].setAttribute('aria-hidden', i !== 0); foto[i].loading = i ? 'lazy' : 'eager';
  });

  /* Livelli dei silos: si riempiono una volta, quando si vedono */
  var mis = $$('.misure');
  if (mis.length && !calmo) {
    h.classList.add('anima');
    var o = new IntersectionObserver(function (e) { e.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('visto'); o.unobserve(x.target); } }); }, { threshold: .3 });
    mis.forEach(function (m) { o.observe(m); });
  }

  /* Storia: l'asta graduata si riempie scorrendo */
  var asta = $('.asta');
  if (asta && !calmo) {
    var fermo = 0, agg = function () { fermo = 0; var r = asta.getBoundingClientRect(); asta.style.setProperty('--p', Math.max(.02, Math.min(1, (innerHeight * .62 - r.top) / r.height)).toFixed(4)); };
    addEventListener('scroll', function () { if (!fermo) fermo = requestAnimationFrame(agg); }, { passive: true }); addEventListener('resize', agg); agg();
  }

  /* Varietà: filtro per paese, collegato alla mappa e all'indirizzo */
  var filtri = $$('.filtri button');
  if (filtri.length) {
    var mappa = $('.mappa'), voci = $$('.cultivar li'), et = $$('.mappa li'), ordine = ['it', 'es', 'gr', 'tn', 'pt'];
    var filtra = function (p, scrivi) {
      var n = 0;
      voci.forEach(function (v) { v.hidden = !!p && v.dataset.p !== p; if (!v.hidden) n++; });
      filtri.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.f === p); });
      mappa.classList.toggle('scelta', !!p);
      $$('.orig', mappa).forEach(function (x) { x.classList.toggle('on', x.dataset.p === p); });
      et.forEach(function (x, i) { x.classList.toggle('on', ordine[i] === p); });
      $('#quante').textContent = en ? n + (n === 1 ? ' variety' : ' varieties') : n + ' varietà';
      if (scrivi) history.replaceState(null, '', p ? '?p=' + p : location.pathname);
    };
    filtri.forEach(function (b) { b.addEventListener('click', function () { filtra(b.dataset.f, true); }); });
    var q = new URLSearchParams(location.search).get('p'); if (ordine.indexOf(q) >= 0) filtra(q);
  }

  /* Richiesta: dalle tonnellate ai litri e alle autobotti grandi (densità 0,916 kg/l) */
  var qt = $('#quantita'), conto = $('#conto');
  if (qt && conto) qt.addEventListener('input', function () {
    var x = parseFloat(qt.value); if (!(x > 0)) { conto.textContent = ''; return; }
    var l = x / .916 * 1000, a = Math.ceil(l / 32700 - .005), r = num(Math.round(l / 100) * 100);
    conto.textContent = en ? 'About ' + r + ' litres, ' + (a === 1 ? 'one large tanker.' : num(a) + ' large tankers.') : 'Circa ' + r + ' litri, ' + (a === 1 ? "un'autobotte grande." : num(a) + ' autobotti grandi.');
  });
})();
