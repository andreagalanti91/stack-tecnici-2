/* Menu, filmati, spiegazione del taglio, scelta del pannello, distinta di taglio. */
(function () {
  var d = document, b = d.body, $ = function (s) { return d.querySelector(s); }, tutti = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var apri = $('.apri'), tutto = $('#tutto'), calmo = d.documentElement.classList.contains('calmo');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo */
  if ('IntersectionObserver' in window && !calmo) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '120px' });
    tutti('[data-auto]').forEach(function (v) { o.observe(v); });
  }

  /* filmati aziendali: YouTube si carica solo dopo il clic */
  tutti('[data-yt]').forEach(function (x) {
    x.onclick = function () { var f = d.createElement('iframe'); f.src = 'https://www.youtube-nocookie.com/embed/' + x.dataset.yt + '?autoplay=1&rel=0'; f.title = x.textContent.trim(); f.allow = 'autoplay; encrypted-media; fullscreen'; f.allowFullscreen = true; x.replaceWith(f); f.focus(); };
  });

  /* dal pannello al mobile */
  var banco = $('#banco');
  if (banco) {
    var passi = tutti('.passi button'), attese = [];
    var ferma = function () { attese.forEach(clearTimeout); attese = []; };
    var vai = function (n, sega) { banco.classList.remove('p0', 'p1', 'p2', 'sega'); banco.classList.add('p' + n); if (sega) banco.classList.add('sega'); passi.forEach(function (x, i) { x.setAttribute('aria-pressed', i === n); }); };
    var poi = function (ms, f) { attese.push(setTimeout(f, ms)); };
    passi.forEach(function (x, i) { x.onclick = function () { ferma(); if (i === 1 && banco.classList.contains('p0') && !calmo) { vai(0, true); poi(2700, function () { vai(1); }); } else vai(i); }; });
    if (!calmo && 'IntersectionObserver' in window) {
      vai(0);
      var u = new IntersectionObserver(function (l) { if (!l[0].isIntersecting) return; u.disconnect(); poi(700, function () { vai(0, true); }); poi(3500, function () { vai(1); }); poi(7000, function () { vai(2); }); }, { threshold: .55 });
      u.observe(banco);
    } else vai(1);
  }

  /* prodotti: parti dal bisogno */
  var bis = $('#bisogni');
  if (bis) {
    var fam = tutti('.fam>li'), conto = $('#conto');
    var scegli = function (k) {
      var n = 0;
      tutti('button', bis).forEach(function (x) { x.setAttribute('aria-pressed', x.dataset.k === k); });
      fam.forEach(function (l) { var si = 0; tutti('.tipi li', l).forEach(function (t) { var ok = k && (' ' + t.dataset.k + ' ').indexOf(' ' + k + ' ') >= 0; t.className = ok ? 'si' : ''; if (ok) si++; }); l.hidden = !!k && !si; if (!l.hidden) n++; });
      conto.textContent = k ? (n === 1 ? 'Una famiglia adatta, con le versioni evidenziate.' : n + ' famiglie adatte, con le versioni evidenziate.') : 'Tutte le ' + n + ' famiglie.';
    };
    bis.onclick = function (e) { var x = e.target.closest('button'); if (x) scegli(x.dataset.k); };
    scegli(new URLSearchParams(location.search).get('serve') || '');
  }

  /* distinta di taglio */
  var f = $('#distinta');
  if (!f) return;
  var corpo = $('#pezzi'), LAMA = 4, num = function (v) { return Math.round(parseFloat(String(v).replace(',', '.'))) || 0; };
  function riga(l, h, q) {
    var t = d.createElement('tr'), n = corpo.children.length + 1;
    t.innerHTML = [['Lunghezza', l], ['Larghezza', h], ['Quantità', q]].map(function (c) { return '<td><input inputmode="numeric" aria-label="' + c[0] + ', pezzo ' + n + '" value="' + (c[1] || '') + '"></td>'; }).join('') + '<td><button type="button" aria-label="Togli il pezzo">×</button></td>';
    corpo.appendChild(t); return t;
  }
  [[2050, 350, 2], [746, 350, 5], [900, 389, 2], [1100, 389, 2]].forEach(function (r) { riga(r[0], r[1], r[2]); });
  $('#aggiungi').onclick = function () { riga().querySelector('input').focus(); };
  corpo.addEventListener('click', function (e) { var x = e.target.closest('button'); if (x) { x.closest('tr').remove(); calcola(); } });
  function leggi() { return tutti('tr', corpo).map(function (t) { var i = tutti('input', t); return { l: num(i[0].value), h: num(i[1].value), q: num(i[2].value) }; }).filter(function (p) { return p.l > 0 && p.h > 0 && p.q > 0; }); }
  /* tagli passanti: strisce per tutta la lunghezza, poi i pezzi dentro ogni striscia */
  function disponi(pz, L, H, gira) {
    var a = [], fuori = [], fogli = [];
    pz.forEach(function (p) { var l = p.l, h = p.h; if (gira && h > l) { l = p.h; h = p.l; } if ((l > L || h > H) && gira && h <= L && l <= H) { var s = l; l = h; h = s; } if (l > L || h > H) { fuori.push(p); return; } for (var i = 0; i < Math.min(p.q, 400); i++) a.push([l, h]); });
    a.sort(function (x, y) { return y[1] - x[1] || y[0] - x[0]; });
    a.forEach(function (p) {
      for (var k = 0; ; k++) {
        var g = fogli[k] || (fogli[k] = { s: [], y: 0, r: [] });
        var s = g.s.filter(function (s) { return p[1] <= s.h && s.x + p[0] <= L; })[0];
        if (!s && g.y + p[1] <= H) { s = { y: g.y, h: p[1], x: 0 }; g.s.push(s); g.y += p[1] + LAMA; }
        if (s) { g.r.push([s.x, s.y, p[0], p[1]]); s.x += p[0] + LAMA; return; }
      }
    });
    return { fogli: fogli, fuori: fuori };
  }
  var ultimo;
  function calcola() {
    var L = num(f.L.value), H = num(f.H.value), pz = leggi(), es = $('#esito'), sc = $('#schema'), n = pz.reduce(function (s, p) { return s + p.q; }, 0);
    sc.innerHTML = ''; es.className = 'esito'; ultimo = '';
    if (!n) { es.textContent = 'Inserisci almeno un pezzo con lunghezza, larghezza e quantità.'; return; }
    if (L < 300 || H < 300) { es.textContent = 'Controlla le misure del pannello intero.'; es.className += ' errore'; return; }
    if (L > 6000) { es.textContent = 'Le nostre sezionatrici tagliano fino a 6 metri di lunghezza.'; es.className += ' errore'; return; }
    var r = disponi(pz, L, H, !f.vena.checked), m2 = pz.reduce(function (s, p) { return s + p.l * p.h * p.q / 1e6; }, 0);
    if (r.fuori.length) { es.textContent = 'Questo pezzo non entra nel pannello: ' + r.fuori.map(function (p) { return p.l + ' × ' + p.h; }).join(', ') + ' mm.'; es.className += ' errore'; return; }
    ultimo = r.fogli.length === 1 ? 'Circa un pannello' : 'Circa ' + r.fogli.length + ' pannelli';
    es.textContent = ultimo + ' per ' + n + (n === 1 ? ' pezzo' : ' pezzi') + ', ' + m2.toFixed(2).replace('.', ',') + ' m².';
    sc.innerHTML = r.fogli.slice(0, 3).map(function (g, i) { return '<svg viewBox="0 0 ' + L + ' ' + H + '" role="img" aria-label="Schema del pannello ' + (i + 1) + '">' + g.r.map(function (p) { return '<rect x="' + p[0] + '" y="' + p[1] + '" width="' + p[2] + '" height="' + p[3] + '"/>' + (p[2] > 420 && p[3] > 110 ? '<text x="' + (p[0] + 24) + '" y="' + (p[1] + 74) + '">' + p[2] + ' × ' + p[3] + '</text>' : ''); }).join('') + '</svg>'; }).join('') + (r.fogli.length > 3 ? '<p>E altri ' + (r.fogli.length - 3) + ' pannelli.</p>' : '');
  }
  function testo() {
    return ['Buongiorno,', 'vi chiedo un preventivo per questi pezzi tagliati a misura.', '', 'Materiale: ' + f.materiale.value, 'Spessore: ' + (f.spessore.value || 'da definire') + ' mm', 'Finitura: ' + (f.finitura.value || 'da definire'), 'Pannello intero: ' + f.L.value + ' × ' + f.H.value + ' mm', 'Venatura da rispettare: ' + (f.vena.checked ? 'sì' : 'no'), '', 'Pezzi (lunghezza × larghezza, quantità):']
      .concat(leggi().map(function (p) { return '- ' + p.l + ' × ' + p.h + ' mm, ' + p.q; })).concat(['', ultimo ? 'Stima del sito: ' + ultimo.toLowerCase() + '.' : '', f.note.value ? 'Note: ' + f.note.value : '', '', 'Nome e telefono: ' + f.nome.value]).join('\n');
  }
  f.addEventListener('input', calcola);
  f.addEventListener('submit', function (e) { e.preventDefault(); if (!leggi().length) { calcola(); return; } location.href = 'mailto:info@strambisrl.it?subject=' + encodeURIComponent('Richiesta di taglio a misura') + '&body=' + encodeURIComponent(testo()); });
  $('#copia').onclick = function () { var x = this, fine = function (t) { x.textContent = t; setTimeout(function () { x.textContent = 'Copia la lista'; }, 2500); }; if (navigator.clipboard) navigator.clipboard.writeText(testo()).then(function () { fine('Lista copiata'); }, function () { fine('Copia non riuscita'); }); else fine('Copia non riuscita'); };
  calcola();
})();
