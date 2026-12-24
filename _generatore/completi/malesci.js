/* Menu, filmati e la spiegazione animata della home (dalla molecola al farmaco). */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto'), chiudi = tutto.querySelector('.chiudi');
  var fermo = d.documentElement.classList.contains('calmo');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); (si ? chiudi : apri).focus(); }
  apri.onclick = function () { menu(true); };
  chiudi.onclick = function () { menu(false); };
  tutto.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { menu(false); return; }
    if (e.key !== 'Tab') return;
    var f = tutto.querySelectorAll('a,button'), primo = f[0], ultimo = f[f.length - 1];
    if (e.shiftKey && d.activeElement === primo) { e.preventDefault(); ultimo.focus(); }
    else if (!e.shiftKey && d.activeElement === ultimo) { e.preventDefault(); primo.focus(); }
  });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !fermo) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  /* Dalla molecola al farmaco: i punti diminuiscono a ogni fase, alla fine ne resta uno. */
  var tela = d.getElementById('molecole');
  if (!tela) return;
  var passi = [].slice.call(d.querySelectorAll('.passi button')), c = tela.getContext('2d'), N = 2600, RESTANO = [N, 240, 12, 1, 1], DURATA = 2600;
  var punti = [], fase = 0, da = 0, inizio = 0, giro = 0, lato = 0, seme = 7;
  function caso() { seme = (seme * 16807) % 2147483647; return seme / 2147483647; }
  for (var i = 0; i < N; i++) { var r = Math.sqrt((i + .5) / N) * .485, a = i * 2.399963; punti.push({ x: .5 + r * Math.cos(a), y: .5 + r * Math.sin(a), k: caso() }); }
  /* il punto che resta sta vicino al centro ma non nel centro esatto */
  punti.sort(function (p, q) { return p.k - q.k; });
  var scelto = punti.findIndex(function (p) { return Math.abs(p.x - .57) < .012 && Math.abs(p.y - .44) < .012; });
  punti.unshift(punti.splice(Math.max(scelto, 0), 1)[0]);

  function misura() { var q = Math.min(window.devicePixelRatio || 1, 2); lato = tela.clientWidth; tela.width = tela.height = Math.round(lato * q); c.setTransform(q, 0, 0, q, 0, 0); }
  function disegna(t) {   /* t: avanzamento della fase in corso, da 0 a 1 */
    var prima = RESTANO[da], dopo = RESTANO[fase], base = lato * .0052, e = 1 - Math.pow(1 - t, 3);
    c.clearRect(0, 0, lato, lato);
    for (var i = N - 1; i >= 0; i--) {
      var p = punti[i], vivo = i < dopo ? 1 : i < prima ? Math.max(0, 1 - Math.max(0, t * 1.9 - p.k * .9) * 1.6) : 0;
      if (i >= prima && i < dopo) vivo = e;
      var cresce = dopo <= 1 ? 9 : dopo <= 12 ? 2.6 : dopo <= 240 ? 1.35 : 1, eraGrande = prima <= 1 ? 9 : prima <= 12 ? 2.6 : prima <= 240 ? 1.35 : 1;
      var g = i < dopo ? eraGrande + (cresce - eraGrande) * e : i < prima ? 1 + (eraGrande - 1) * vivo : 1;
      c.beginPath(); c.arc(p.x * lato, p.y * lato, base * g, 0, 6.2832);
      c.fillStyle = vivo > .02 ? 'rgba(0,115,188,' + (.16 + .84 * vivo).toFixed(3) + ')' : 'rgba(0,115,188,.16)'; c.fill();
    }
    if (fase === 4) {   /* farmacovigilanza: il farmaco resta sotto osservazione */
      var u = punti[0]; c.strokeStyle = '#0073bc'; c.lineWidth = 2;
      [.1, .15].forEach(function (raggio, n) { c.beginPath(); c.arc(u.x * lato, u.y * lato, raggio * lato, -1.5708 + n, -1.5708 + n + 6.2832 * e); c.stroke(); });
    }
  }
  function segna() { passi.forEach(function (p, i) { if (i === fase - 1) p.setAttribute('aria-current', 'step'); else p.removeAttribute('aria-current'); }); }
  function vai(n, continua) {
    cancelAnimationFrame(giro); da = fase; fase = n; segna();
    if (fermo) { disegna(1); return; }
    inizio = 0;
    giro = requestAnimationFrame(function passo(ora) {
      if (!inizio) inizio = ora;
      var t = (ora - inizio) / DURATA; disegna(Math.min(1, t / .7));
      if (t < 1) giro = requestAnimationFrame(passo); else if (continua && fase < 4) vai(fase + 1, true);
    });
  }
  misura(); disegna(1);
  addEventListener('resize', function () { misura(); disegna(1); });
  passi.forEach(function (p, i) { p.onclick = function () { vai(i + 1, false); }; });
  if (fermo || !('IntersectionObserver' in window)) { fase = 4; segna(); disegna(1); return; }
  var s = new IntersectionObserver(function (l) { if (l[0].isIntersecting) { s.disconnect(); if (!fase) vai(1, true); } }, { threshold: .55 });
  s.observe(tela);
})();
