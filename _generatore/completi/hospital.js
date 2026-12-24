/* Menu, filmati, disegno dei controlli in home, filtro delle posizioni, modulo. */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto'), calmo = d.documentElement.classList.contains('calmo');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !calmo) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  var g = d.getElementById('giro');
  if (g) {
    var passi = [].slice.call(d.querySelectorAll('.passi button')), fase = 0, dal = 0, scelto = false, vista = false, attivo = false;
    var tr = d.getElementById('traccia'), on = d.getElementById('onda'), bt = d.getElementById('battito'), ox = d.getElementById('ossigeno'), si = d.getElementById('simulato'), ago = d.getElementById('ago'), pz = d.getElementById('pezzo');
    var N = 126, X0 = 320, W = 250, DURATA = [6500, 9000, 7000, 9500, 7000];
    /* un battito: onda P, complesso QRS, onda T; f va da 0 a 1 */
    function ecg(f) { function u(c, l, a) { var x = (f - c) / l; return a * Math.exp(-x * x); } return u(.2, .035, 9) - u(.345, .012, 12) + u(.375, .014, 62) - u(.408, .013, 20) + u(.62, .055, 15); }
    function polso(f) { return f < .28 ? 26 * Math.sin(f / .28 * Math.PI / 2) : 26 * Math.exp(-(f - .28) * 4.2) + (f > .5 && f < .72 ? 4 * Math.sin((f - .5) / .22 * Math.PI) : 0); }
    function disegna(t) {
      var bpm = 72, vivo = 1;
      if (fase === 1) bpm = [60, 90, 120][calmo ? 0 : Math.floor(t / 3000) % 3];
      if (fase === 3) vivo = !calmo && t > 5200 ? 1 : 0;
      var per = 60 / bpm, s = t / 1000, a = '', c = '';
      for (var i = 0; i <= N; i++) {
        var x = X0 + W * i / N, q = s + 2.6 * (i / N - 1), f = ((q / per) % 1 + 1) % 1;
        if (fase === 3 && q < 5.2 && q > .9) { a += (i ? 'L' : 'M') + x.toFixed(1) + ' 214'; c += (i ? 'L' : 'M') + x.toFixed(1) + ' 322'; continue; }
        a += (i ? 'L' : 'M') + x.toFixed(1) + ' ' + (214 - ecg(f)).toFixed(1); c += (i ? 'L' : 'M') + x.toFixed(1) + ' ' + (322 - polso(f)).toFixed(1);
      }
      tr.setAttribute('d', a); on.setAttribute('d', c);
      var fermo = fase === 3 && !vivo && (calmo || s > .9);
      bt.textContent = fermo ? '--' : bpm; ox.textContent = fermo ? '--' : 98; if (fase === 1) si.textContent = bpm;
      ago.setAttribute('d', 'M95 118L' + (95 - 50 * Math.cos(.55 + .12 * Math.sin(s * 3))).toFixed(1) + ' ' + (118 - 50 * Math.sin(.55 + .12 * Math.sin(s * 3))).toFixed(1));
      pz.setAttribute('fill', vivo && fase === 3 ? '#58d3a4' : '#ed1b2f');
    }
    function vai(n) {
      fase = n; dal = performance.now(); g.setAttribute('data-fase', n);
      passi.forEach(function (p, i) { p.setAttribute('aria-expanded', i === n); d.getElementById('passo' + i).hidden = i !== n; });
      disegna(calmo ? 1200 : 0);
    }
    function giro(t) {
      if (!vista) { attivo = false; return; }
      var q = Math.max(0, t - dal);
      if (q > DURATA[fase]) { if (scelto) { dal = t; q = 0; } else { vai((fase + 1) % passi.length); q = 0; } }
      disegna(q); requestAnimationFrame(giro);
    }
    passi.forEach(function (p, i) { p.onclick = function () { scelto = true; vai(i); }; });
    vai(0);
    if (!calmo && 'IntersectionObserver' in window) new IntersectionObserver(function (l) {
      vista = l[l.length - 1].isIntersecting;
      if (vista && !attivo) { attivo = true; dal = performance.now(); requestAnimationFrame(giro); }
    }, { threshold: .25 }).observe(g);
  }

  var z = d.getElementById('zona');
  if (z) {
    var righe = [].slice.call(d.querySelectorAll('.posti li')), conto = d.getElementById('conto');
    z.onchange = function () { var n = 0; righe.forEach(function (r) { var ok = !z.value || r.dataset.ruolo === z.value; r.hidden = !ok; n += ok; }); conto.textContent = n === 1 ? '1 posizione' : n + ' posizioni'; };
  }

  var m = d.getElementById('modulo');
  if (m) m.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = m.elements, t = 'Nome: ' + v.nome.value + '\nStruttura o azienda: ' + v.ente.value + '\nTelefono: ' + v.telefono.value + '\n\n' + v.testo.value;
    location.href = 'mailto:info@hcspa.it?subject=' + encodeURIComponent(v.tema.value) + '&body=' + encodeURIComponent(t);
    d.getElementById('esito').textContent = 'Abbiamo aperto il messaggio nel tuo programma di posta. Se non si è aperto, scrivi a info@hcspa.it.';
  });
})();
/* dalla pagina di un servizio il modulo si apre sull'argomento giusto */
(function () {
  var s = new URLSearchParams(location.search).get('tema'), m = document.getElementById('modulo');
  if (s && m) [].forEach.call(m.elements.tema.options, function (o) { if (o.dataset.s === s) o.selected = true; });
})();
