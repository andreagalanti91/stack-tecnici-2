/* Menu, filmati e filtri del catalogo. Nessuna animazione. */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !d.documentElement.classList.contains('calmo')) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  var f = d.getElementById('filtri');
  if (!f) return;
  var righe = [].slice.call(d.querySelectorAll('#lista li')), conto = d.getElementById('conto'), q = new URLSearchParams(location.search), campi = { gamma: 'g', uso: 'u', volt: 'v', linea: 'l' };
  [].forEach.call(f.elements, function (c) { if (c.name && q.get(c.name)) c.value = q.get(c.name); });
  function filtra() {
    var parole = f.q.value.toLowerCase().split(/\s+/).filter(Boolean), n = 0;
    righe.forEach(function (r) {
      var ok = parole.every(function (p) { return r.dataset.k.indexOf(p) >= 0; });
      Object.keys(campi).forEach(function (c) { var v = f[c].value, x = r.dataset[campi[c]]; if (v && (c === 'volt' ? x.indexOf(v) < 0 : x !== v)) ok = false; });
      r.hidden = !ok; n += ok;
    });
    conto.textContent = n ? (n === 1 ? '1 cavo' : n + ' cavi') : 'Nessun cavo con questi criteri. Prova con le prime lettere della sigla, oppure chiama i tecnici allo 0583 4352440.';
  }
  f.addEventListener('input', filtra);
  f.addEventListener('submit', function (e) { e.preventDefault(); filtra(); });
  filtra();
})();
