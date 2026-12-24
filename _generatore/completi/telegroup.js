(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, en = S.en, calmo = document.documentElement.classList.contains('calmo');
  function n(x, c) { return x.toLocaleString(en ? 'en-GB' : 'it-IT', { minimumFractionDigits: c || 0, maximumFractionDigits: c || 0, useGrouping: 'always' }); }
  function val(id) { var s = $(id).value.trim(); if (/^[1-9]\d{0,2}(\.\d{3})+(,\d+)?$/.test(s)) s = s.replace(/\./g, ''); var v = parseFloat(s.replace(',', '.')); return isFinite(v) && v > 0 ? v : 0; }
  function tan(c) { return Math.sqrt(1 - c * c) / c; }

  /* Apertura: tensione (bianca) e corrente (verde) si riallineano quando il cosfi sale */
  var o = $('.onde');
  if (o) {
    var tela = $('.tela', o), cx = tela.getContext('2d'), r = $('input', o), L = 0, H = 0, tocco = false, visto = true, t0 = 0, cos = 0.65;
    var misura = function () { var q = Math.min(devicePixelRatio || 1, 2); L = tela.clientWidth; H = tela.clientHeight; tela.width = L * q; tela.height = H * q; cx.setTransform(q, 0, 0, q, 0, 0); };
    var scrivi = function () {
      var t = tan(cos) * 100;
      $('#on-c').textContent = n(cos, 2); $('#on-k').textContent = n(t); $('#on-i').textContent = '+' + n((1 / cos - 1) * 100) + '%';
      $('#on-s').textContent = t > 33 ? (en ? 'above the 33% limit: you pay for it' : 'sopra la soglia di 33: si paga') : (en ? 'below the 33% limit: nothing to pay' : 'sotto la soglia di 33: non si paga');
      r.setAttribute('aria-valuetext', 'cosfi ' + n(cos, 2));
    };
    var disegna = function (f) {
      var A = H * 0.27, fi = Math.acos(cos), k = 2 * Math.PI / Math.max(L / 2.4, 300), I = A * Math.min(1 / cos, 1.75), m = H / 2, x;
      cx.clearRect(0, 0, L, H);
      var v = function (x) { return m - A * Math.sin(k * x - f); }, i = function (x) { return m - I * Math.sin(k * x - f - fi); };
      /* dove tensione e corrente hanno segno opposto la potenza torna indietro */
      cx.fillStyle = 'rgba(196,240,80,.17)'; cx.beginPath();
      for (x = 0; x <= L; x += 2) { if ((v(x) - m) * (i(x) - m) < 0) cx.rect(x, Math.min(v(x), i(x)), 2, Math.abs(v(x) - i(x))); }
      cx.fill();
      [[v, '#fff', 3], [i, '#c4f050', 4.5]].forEach(function (g) { cx.strokeStyle = g[1]; cx.lineWidth = g[2]; cx.lineJoin = 'round'; cx.beginPath(); for (x = -4; x <= L + 4; x += 3) cx.lineTo(x, g[0](x)); cx.stroke(); });
    };
    var giro = function (t) {
      if (!visto) { t0 = 0; return; }
      if (!t0) t0 = t;
      if (!tocco) {
        var s = ((t - t0) / 1000) % 13, p = s < 2 ? 0 : s < 6 ? (s - 2) / 4 : s < 10.5 ? 1 : 1 - (s - 10.5) / 2.5;
        p = p * p * (3 - 2 * p); cos = 0.65 + 0.32 * p; r.value = Math.round(cos * 100); scrivi();
      }
      disegna(t / 1100); requestAnimationFrame(giro);
    };
    r.addEventListener('input', function () { tocco = true; cos = r.value / 100; scrivi(); if (calmo) disegna(0.6); });
    addEventListener('resize', function () { misura(); if (calmo) disegna(0.6); });
    misura(); scrivi();
    if (calmo) disegna(0.6); else new IntersectionObserver(function (e) { var p = visto; visto = e[0].isIntersecting; if (visto && (!p || !t0)) requestAnimationFrame(giro); }).observe(tela);
  }

  /* Che carico hai? */
  $$('.scelta').forEach(function (s) {
    var b = $$('.v button', s), p = $$('.p', s);
    b.forEach(function (x, i) { x.addEventListener('click', function () { b.forEach(function (y, j) { y.setAttribute('aria-pressed', i === j); p[j].hidden = i !== j; }); }); });
  });

  /* Quanti kvar servono */
  var c = $('#calc');
  if (c) {
    var q = new URLSearchParams(location.search), radio = function (k) { return $('input[name=' + k + ']:checked', c).value; };
    if (+q.get('cos') >= 0.4 && +q.get('cos') <= 0.96) $('#c-cos').value = Math.round(q.get('cos') * 100);
    if (q.get('carico')) { var z = $('input[name=carico][value="' + q.get('carico').replace(/[^a-z]/g, '') + '"]', c); if (z) z.checked = true; }
    if (q.get('nome')) { $('#c-nome').hidden = false; $('#c-nome').textContent = 'Partiamo dal valore tipico per: ' + q.get('nome') + '.'; }
    var SER = JSON.parse(c.dataset.serie);
    var conta = function () {
      var P = val('#c-p'), a = $('#c-cos').value / 100, b = +radio('ob'), V = +radio('ten'), Q = Math.max(0, P * (tan(a) - tan(b))), s = SER[radio('carico')];
      $('#c-cos-o').textContent = n(a, 2);
      var ia = P * 1000 / (Math.sqrt(3) * V * a), ib = P * 1000 / (Math.sqrt(3) * V * Math.max(a, b));
      $('#r-q').innerHTML = n(Q) + '<small>kvar</small>';
      $('#r-m').textContent = Q ? 'da ' + n(Q * 1.15) + ' a ' + n(Q * 1.2) + ' kvar' : 'niente da aggiungere';
      $('#r-i').textContent = n(ia) + ' A'; $('#r-j').textContent = n(ib) + ' A'; $('#r-d').textContent = Q ? 'meno ' + n((1 - ib / ia) * 100) + '%' : 'uguale';
      $('#r-a').textContent = n(P / a - P / Math.max(a, b)) + ' kVA';
      $('#r-s').textContent = s[0]; $('#r-t').textContent = s[1] + (V !== 400 ? ' La tensione di ' + V + ' V si realizza su specifica.' : ''); $('#r-l').href = S.radice ? S.radice + s[2] : '../' + s[2];
    };
    c.addEventListener('input', conta); conta();
  }

  /* Che cosa dice la bolletta */
  var bo = $('#boll');
  if (bo) {
    var leggi = function () {
      var a = val('#b-a'), k = val('#b-r'), out = $('#b-out'), t = a ? k / a * 100 : 0, cs = a ? 1 / Math.sqrt(1 + t * t / 1e4) : 1;
      $('.livello i', bo).style.setProperty('--x', Math.min(t, 100) + '%');
      if (!a) { out.textContent = 'Scrivi i due numeri della bolletta.'; $('#b-pct').innerHTML = '–'; ['#b-cos', '#b-1', '#b-2', '#b-e'].forEach(function (x) { $(x).textContent = '–'; }); return; }
      var u = Math.max(0, Math.min(k, a * 0.75) - a * 0.33), w = Math.max(0, k - a * 0.75), p1 = val('#b-p1'), p2 = val('#b-p2');
      $('#b-pct').innerHTML = n(t) + '<small>kvarh ogni 100 kWh</small>'; $('#b-cos').textContent = n(cs, 2); $('#b-1').textContent = n(u) + ' kvarh'; $('#b-2').textContent = n(w) + ' kvarh';
      $('#b-e').textContent = (u && !p1) || (w && !p2) ? 'scrivi i prezzi' : n(u * p1 + w * p2, 2) + ' €';
      out.textContent = t <= 33 ? 'Sei sotto la soglia: su questi mesi la reattiva non si paga.' : t <= 75 ? 'Sei nella prima fascia: paghi la parte oltre il 33%.' : 'Sei nella fascia più alta: paghi due volte, oltre il 33% e oltre il 75%.';
    };
    bo.addEventListener('input', leggi); leggi();
  }

  /* Fotovoltaico: i kW comprati scendono, i kvar no */
  var fv = $('#fv');
  if (fv) {
    var sole = function () {
      var P = +$('#f-p').value, F = Math.min(+$('#f-f').value, P * 0.95), co = $('#f-c').value / 100, Q = P * tan(co), G = P - F, g = G / Math.sqrt(G * G + Q * Q);
      $('#f-p-o').textContent = n(P) + ' kW'; $('#f-f-o').textContent = n(F) + ' kW'; $('#f-c-o').textContent = n(co, 2);
      $('#g-c').textContent = n(g, 2); $('#g-p').textContent = n(G) + ' kW'; $('#g-q').textContent = n(Q) + ' kvar'; $('#g-k').textContent = n(Math.max(0, Q - G * tan(0.95))) + ' kvar';
      $('#g-t').textContent = F < 1 ? 'Senza sole la rete vede lo stesso cosfi del tuo impianto.' : 'Dalla rete compri ' + n(F) + ' kW in meno, ma la reattiva resta uguale. Il cosfi al contatore scende da ' + n(co, 2) + ' a ' + n(g, 2) + '.';
    };
    fv.addEventListener('input', sole); sole();
  }

  /* Tabelle dei quadri fissi */
  var fx = $('#fissi');
  if (fx) {
    var D = JSON.parse(fx.dataset.tab), fisso = function () {
      var t = D.tr[$('#x-t').value], m = D.mo[$('#x-m').value];
      $('#x-tr').innerHTML = String($('input[name=iso]:checked', fx).value === 'olio' ? t[1] : t[2]).replace('.', ',') + '<small>kvar</small>';
      $('#x-mo').innerHTML = m[1 + (+$('#x-g').value)] + '<small>kvar</small>';
    };
    fx.addEventListener('input', fisso); fisso();
  }

  /* Referenze */
  var rf = $('#ref');
  if (rf) {
    var rr = $$('tbody tr', rf), filtra = function () {
      var k = $('#rf-q').value.trim().toLowerCase(), s = $('#rf-s').value, p = $('#rf-p').value, tot = 0, q = 0;
      rr.forEach(function (r) { var d = r.dataset, si = (!k || r.textContent.toLowerCase().indexOf(k) > -1) && (!s || d.s === s) && (!p || d.p === p); r.hidden = !si; if (si) { tot += +d.k; q++; } });
      $('#rf-c').textContent = q ? q + (q === 1 ? ' impianto, ' : ' impianti, ') + n(tot) + ' kvar' : 'Nessun impianto con questi filtri';
    };
    ['#rf-q', '#rf-s', '#rf-p'].forEach(function (x) { $(x).addEventListener('input', filtra); }); filtra();
  }

  /* Glossario */
  var gl = $('#gl-q');
  if (gl) gl.addEventListener('input', function () {
    var k = gl.value.trim().toLowerCase(), q = 0; $$('.gloss div').forEach(function (d) { d.hidden = k && d.textContent.toLowerCase().indexOf(k) < 0; if (!d.hidden) q++; });
    $('#gl-c').textContent = k ? (q ? q + (q === 1 ? ' voce' : ' voci') : 'Nessuna voce con questa parola') : '';
  });
})();
