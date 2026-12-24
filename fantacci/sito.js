/* Menu, filmati, modulo e, in home, la sezione che mostra come nasce il profilo. */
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

  /* YouTube si carica solo dopo il clic */
  d.querySelectorAll('[data-yt]').forEach(function (t) {
    t.onclick = function () {
      var c = d.createElement('div'), f = d.createElement('iframe');
      c.className = 'yt'; f.src = 'https://www.youtube-nocookie.com/embed/' + t.dataset.yt + '?autoplay=1&rel=0'; f.allow = 'autoplay; fullscreen'; f.allowFullscreen = true; f.title = t.getAttribute('aria-label');
      c.appendChild(f); t.replaceWith(c); f.focus();
    };
  });

  var nasce = d.querySelector('.nasce');
  if (nasce) profilo(nasce);

  /* Sezione dell'anta vista di taglio: fuori in alto, dentro in basso. Tutto dipende da quanto si è scesi nella pagina (0-1);
     solo i coltelli girano da soli, e solo mentre l'utensile è in vista. */
  function profilo(sez) {
    var svg = sez.querySelector('svg'), passi = sez.querySelectorAll('li'), ferma = d.documentElement.classList.contains('calmo');
    var X = 650, S = 180, SU = 130, GIU = 630;                       /* il pezzo squadrato */
    var DX = [[130, 520], [228, 520], [228, 498], [262, 498], [262, 560], [372, 560], [380, 568], [380, 600], [470, 600], [470, 582], [492, 582], [492, 600], [530, 600], [530, 642], [538, 650], [630, 650]];
    var SX = [[130, 180], [206, 180], [206, 292], [630, 292]];
    var NS = 'http://www.w3.org/2000/svg';
    function el(tipo, att, padre) { var x = d.createElementNS(NS, tipo); for (var k in att) x.setAttribute(k, att[k]); (padre || svg).appendChild(x); return x; }
    function linea(p) { return 'M' + p.map(function (q) { return q[0].toFixed(1) + ' ' + q[1]; }).join('L') + 'Z'; }
    function tra(p, a, b) { p = Math.min(1, Math.max(0, (p - a) / (b - a))); return p * p * (3 - 2 * p); }

    var defs = el('defs', {});
    function sfuma(id, passi) { var g = el('linearGradient', { id: id }, defs); passi.forEach(function (c, i) { el('stop', { offset: i / (passi.length - 1), 'stop-color': c }, g); }); }
    sfuma('g-rosso', ['#7d0a12', '#c1121c', '#e2404a', '#c1121c', '#8d0b14', '#5f070d']);
    sfuma('g-ferro', ['#77828c', '#c9d1d8', '#f4f6f8', '#aab4bd', '#66717b']);
    function ritaglio(id) { return el('path', {}, el('clipPath', { id: id }, defs)); }
    var tAnta = ritaglio('t-anta'), tTelaio = ritaglio('t-telaio');

    /* legno lamellare: tre strati con gli anelli girati in versi diversi */
    function legno(clip, x, larga, base, segno) {
      var g = el('g', { 'clip-path': 'url(#' + clip + ')' });
      [[130, 297], [297, 463], [463, 630]].forEach(function (s, i) {
        var id = clip + i; el('rect', { x: x, y: s[0], width: larga, height: s[1] - s[0] }, el('clipPath', { id: id }, defs));
        var h = el('g', { 'clip-path': 'url(#' + id + ')' }, g);
        el('rect', { x: x, y: s[0], width: larga, height: s[1] - s[0], fill: base[i] }, h);
        var cx = x + larga * [.35, .7, .45][i], cy = i % 2 ? s[0] - 90 : s[1] + 90;
        for (var r = 60; r < 620; r += 13 + (r * 7) % 9) el('circle', { cx: cx, cy: cy, r: r, fill: 'none', stroke: segno, 'stroke-width': 1.4 + (r % 5) * .7, opacity: .5 }, h);
        if (i) el('path', { d: 'M' + x + ' ' + s[0] + 'h' + larga, stroke: '#8a5a2b', 'stroke-width': 1.6, opacity: .6 }, h);
      });
      return g;
    }

    /* vetro triplo e fermavetro */
    var vetro = el('g', {});
    [[216, 20], [280, 14], [338, 20]].forEach(function (v) { el('rect', { x: -80, y: v[0], width: 362, height: v[1], fill: '#9cc7d6', stroke: '#4d8397', 'stroke-width': 1.5 }, vetro); });
    [[236, 44], [294, 44]].forEach(function (v) { el('rect', { x: 256, y: v[0], width: 18, height: v[1], fill: '#2c3a45' }, vetro); });
    var listello = el('path', { d: 'M180 372L290 372L290 630L204 630L180 596Z', fill: '#d9a765', stroke: '#8a5a2b', 'stroke-width': 1.6 });

    /* il telaio è il negativo dell'anta, con l'aria per aprire e chiudere */
    var telaio = el('g', {}), TX = DX.filter(function (q) { return q[0] < 520; }).map(function (q) { return [Math.max(q[1], q[0] > 225 && q[0] < 265 ? 520 : q[0] > 465 ? 600 : 0) + 12, q[0]]; });
    tTelaio.setAttribute('d', linea(TX.concat([[612, 520], [980, 520], [980, 130]])));
    telaio.appendChild(legno('t-telaio', 500, 490, ['#c98f4d', '#c08443', '#c98f4d'], '#9a6430'));
    [[571, 318], [611, 425]].forEach(function (q) { el('rect', { x: q[0] - 13, y: q[1] - 17, width: 16, height: 34, rx: 8, fill: '#1c2730' }, telaio); });

    legno('t-anta', 170, 500, ['#e6bb7c', '#dfb06d', '#e6bb7c'], '#b98243');
    var bordo = el('path', { fill: 'none', stroke: '#8a5a2b', 'stroke-width': 2.4 });

    /* un utensile: dischi impilati su un albero, coltelli in acciaio; il contorno copia il profilo */
    function utensile(prof, asse, verso) {
      var g = el('g', {}), t = el('g', {}, g), dischi = [];
      el('rect', { x: asse - 34, y: 10, width: 68, height: 760, fill: 'url(#g-ferro)' }, t);
      for (var i = 0; i < prof.length - 1; i++) {
        if (prof[i][0] === prof[i + 1][0] || prof[i + 1][0] - prof[i][0] < 9) continue;
        var y = prof[i][0], h = prof[i + 1][0] - y, r = Math.abs(asse - prof[i][1]);
        if (prof === SX && i === 0) continue;
        el('rect', { x: asse - r + 9, y: y, width: 2 * r - 18, height: h, fill: 'url(#g-rosso)', stroke: '#5f070d', 'stroke-width': 1.5 }, t);
        for (var k = 0; k < 4; k++) dischi.push({ r: r, f: k * Math.PI / 2 + i * .55, e: el('rect', { y: y + 2, height: h - 4, fill: '#dfe5ea', stroke: '#5c6872', 'stroke-width': 1 }, t) });
      }
      [84, 646].forEach(function (y) { el('rect', { x: asse - 62, y: y, width: 124, height: 30, fill: 'url(#g-ferro)', stroke: '#66717b' }, t); });
      return { gira: function (a) { dischi.forEach(function (c) {
          var s = Math.sin(a + c.f), z = Math.cos(a + c.f), l = 5 + 17 * Math.abs(z);
          c.e.setAttribute('x', (asse + s * c.r - (s > 0 ? l : 0)).toFixed(1)); c.e.setAttribute('width', l.toFixed(1)); c.e.style.display = z > -.12 ? '' : 'none'; }); },
        metti: function (q) { g.setAttribute('transform', 'translate(' + (verso * q).toFixed(1) + ' 0)'); g.style.display = q > 640 ? 'none' : ''; } };
    }
    var uno = utensile(DX, 890, 1), due = utensile(SX, 40, -1);

    /* trucioli: ognuno parte in un punto preciso del taglio e ricade */
    var trucioli = [], caso = 7; function a01() { caso = (caso * 16807) % 2147483647; return caso / 2147483647; }
    for (var n = 0; n < 84; n++) { var destra = n < 54; trucioli.push({ d: destra, t: destra ? .2 + a01() * .16 : .55 + a01() * .09, y: destra ? 150 + a01() * 440 : 230 + a01() * 380, vx: 120 + a01() * 420, vy: -340 + a01() * 260, g: a01() * 360, w: a01() * 900 - 450,
      e: el('path', { d: 'M-13 0Q0 ' + (-7 - a01() * 7).toFixed(1) + ' 13 0', fill: 'none', stroke: ['#d9a765', '#c98f4d', '#e6bb7c'][n % 3], 'stroke-width': 5, 'stroke-linecap': 'round' }) }); }

    var fuori = el('text', { x: 700, y: 92 }), dentro = el('text', { x: 700, y: 610 });
    fuori.textContent = 'Fuori'; dentro.textContent = 'Dentro';

    function disegna(p) {
      var q1 = p < .37 ? 330 * (1 - tra(p, .08, .2)) + 160 * (1 - (Math.min(1, Math.max(0, (p - .18) / .18)))) : 660 * tra(p, .38, .47);
      if (p < .08) q1 = 660 - 170 * tra(p, 0, .08);
      var q2 = p < .65 ? 560 * (1 - tra(p, .45, .54)) + 125 * (1 - Math.min(1, Math.max(0, (p - .53) / .11))) : 660 * tra(p, .66, .74);
      uno.metti(q1); due.metti(q2);
      svg.setAttribute('viewBox', (110 - 210 * (tra(p, .45, .53) - tra(p, .68, .77))).toFixed(1) + ' 20 1000 720');
      var a = p < .37 ? q1 : 0, b = p < .65 ? q2 : 0;
      var contorno = DX.map(function (v) { return [Math.min(X, v[1] + a), v[0]]; }).concat(SX.slice().reverse().map(function (v) { return [Math.max(S, v[1] - b), v[0]]; }));
      var forma = linea(contorno); tAnta.setAttribute('d', forma); bordo.setAttribute('d', forma);
      trucioli.forEach(function (c) {
        var t = (p - c.t) / .075, si = t > 0 && t < 1; c.e.style.display = si ? '' : 'none'; if (!si) return;
        var x = (c.d ? 600 : 250) + (c.d ? 1 : -1) * c.vx * t * .75, y = c.y + c.vy * t + 620 * t * t;
        c.e.setAttribute('transform', 'translate(' + x.toFixed(1) + ' ' + y.toFixed(1) + ') rotate(' + (c.g + c.w * t).toFixed(0) + ')'); c.e.setAttribute('opacity', Math.min(1, (1 - t) * 3).toFixed(2));
      });
      telaio.setAttribute('transform', 'translate(' + (640 * (1 - tra(p, .75, .87))).toFixed(1) + ' 0)');
      vetro.setAttribute('transform', 'translate(' + (-420 * (1 - tra(p, .78, .89))).toFixed(1) + ' 0)');
      listello.setAttribute('transform', 'translate(0 ' + (640 * (1 - tra(p, .85, .94))).toFixed(1) + ')');
      fuori.setAttribute('opacity', tra(p, .87, .93)); dentro.setAttribute('opacity', tra(p, .87, .93));
      var ora = p < .12 ? 0 : p < .46 ? 1 : p < .74 ? 2 : 3;
      passi.forEach(function (x, i) { x.classList.toggle('ora', !ferma && i === ora); });
    }

    if (ferma || !('IntersectionObserver' in window)) { ferma = true; sez.classList.add('ferma'); disegna(1); return; }
    var vista = false, giro = 0, vecchio = -1;
    function passo(t) {
      if (!vista) { giro = 0; return; }
      var r = sez.getBoundingClientRect(), p = Math.min(1, Math.max(0, -r.top / (r.height - innerHeight)));
      if (p !== vecchio) { disegna(p); vecchio = p; }
      if (p < .75) { uno.gira(t / 420); due.gira(-t / 420); }
      giro = requestAnimationFrame(passo);
    }
    disegna(0); uno.gira(0); due.gira(0);
    new IntersectionObserver(function (l) { vista = l[l.length - 1].isIntersecting; if (vista && !giro) giro = requestAnimationFrame(passo); }).observe(sez);
  }

  var m = d.getElementById('scrivi');
  if (!m) return;
  var tema = new URLSearchParams(location.search).get('tema');
  if (tema) { if (![].some.call(m.tema.options, function (x) { return x.value === tema; })) m.tema.add(new Option(tema, tema), 0); m.tema.value = tema; }
  m.addEventListener('submit', function (e) {
    e.preventDefault();
    var t = m.testo.value + '\n\n' + [m.nome.value, m.azienda.value, m.email.value, m.tel.value].filter(Boolean).join('\n');
    location.href = 'mailto:fantacci@fantacci.it?subject=' + encodeURIComponent(m.tema.value) + '&body=' + encodeURIComponent(t);
  });
})();
