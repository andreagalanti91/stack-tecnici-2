(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, d = document, eur = function (n) { return n.toLocaleString('it-IT', { useGrouping: 'always' }) + ' €'; };

  /* Navetta: scelta del punto di arrivo */
  $$('.navetta').forEach(function (n) {
    var giro = 0, auto = $('.auto', n);
    function scegli(primo) {
      var r = $('[name=arrivo]:checked', n), i = r.value;
      $$('.via,.pt', n).forEach(function (x) { x.classList.toggle('su', x.dataset.i === i); });
      $('.dove b', n).textContent = r.dataset.nome;
      $('.dove span', n).textContent = r.dataset.km + ' km in linea d’aria da Volterra. Li fa il nostro autista.';
      $('[data-passaggio]', n).href = 'mailto:info@autoetruria.it?subject=' + encodeURIComponent('Passaggio per Volterra') + '&body=' + encodeURIComponent('Arrivo a: ' + r.dataset.nome + '\nGiorno e ora di arrivo: \nAuto da vedere o ritirare: \nNome e telefono: ');
      cancelAnimationFrame(giro); n.classList.remove('corre');
      if (primo || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      var v = $('.via.su', n), L = v.getTotalLength(), t0 = 0; n.classList.add('corre');
      giro = requestAnimationFrame(function passo(t) {
        t0 = t0 || t; var p = Math.min((t - t0) / 1300, 1), q = v.getPointAtLength(L * (p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2));
        auto.setAttribute('cx', q.x); auto.setAttribute('cy', q.y); if (p < 1) giro = requestAnimationFrame(passo); else n.classList.remove('corre');
      });
    }
    n.addEventListener('change', function () { scegli(); });
    $$('.pt', n).forEach(function (p) { p.addEventListener('click', function () { var r = $('[name=arrivo][value="' + p.dataset.i + '"]', n); r.checked = true; scegli(); }); });
    scegli(true);
  });

  /* Noleggio: combinazione più conveniente delle tre tariffe pubblicate */
  var gg = $('#gg');
  if (gg) {
    var T = [[30, 750, 'mese', 'mesi'], [7, 300, 'settimana', 'settimane'], [1, 50, 'giorno', 'giorni']];
    var conta = function () {
      var n = +gg.value, best = null;
      for (var m = 0; m <= Math.ceil(n / 30); m++) for (var w = 0; w <= Math.ceil(Math.max(0, n - m * 30) / 7); w++) {
        var g = Math.max(0, n - m * 30 - w * 7), c = m * 750 + w * 300 + g * 50; if (!best || c < best.c) best = { c: c, q: [m, w, g] };
      }
      $('#gg-o').textContent = n + (n === 1 ? ' giorno' : ' giorni'); $('#c-tot').textContent = eur(best.c) + ' + IVA'; $('#c-iva').textContent = eur(Math.round(best.c * 1.22)); $('#c-km').textContent = (n * 200).toLocaleString('it-IT', { useGrouping: 'always' });
      $('#c-come').textContent = 'Conviene la tariffa di ' + best.q.map(function (q, i) { return q ? q + ' ' + T[i][q === 1 ? 2 : 3] : ''; }).filter(Boolean).join(' più ') + '.';
    };
    gg.addEventListener('input', conta); conta();
  }

  /* Catalogo: filtri, ordine e confronto */
  var F = $('#filtri');
  if (F) {
    var ul = $('.cards.sel'), C = $$('.card', ul).map(function (e) { return { e: e, a: JSON.parse(e.dataset.auto) }; }), max = $('#f-p').max, scelti = [];
    var filtra = function () {
      var v = function (n) { return $$('[name=' + n + ']:checked', F).map(function (i) { return i.value; }); }, p = +$('#f-p').value, cat = v('cat'), al = v('al'), n = 0;
      $('#f-po').textContent = eur(p);
      C.forEach(function (c) {
        var a = c.a, ok = a.p <= p && (!cat.length || cat.indexOf(a.cat) >= 0) && (!al.length || al.indexOf(a.al) >= 0) && ['neo', 'q', 'au'].every(function (k) { return !F.elements[k].checked || a[k]; });
        c.e.hidden = !ok; n += ok;
      });
      var o = $('#f-o').value, s = o[0] === '-' ? -1 : 1, k = o.replace('-', '');
      C.slice().sort(function (x, y) { return s * (x.a[k] - y.a[k]) || x.a.p - y.a.p; }).forEach(function (c) { ul.appendChild(c.e); });
      $('#n-auto').textContent = n + ' auto'; $('.vuoto-r').hidden = n > 0; $('#azzera').hidden = p == max && !$$(':checked', F).filter(function (i) { return i.type === 'checkbox'; }).length;
    };
    F.addEventListener('input', filtra); F.addEventListener('submit', function (e) { e.preventDefault(); });
    $('#azzera').addEventListener('click', function () { F.reset(); filtra(); $('#f-p').focus(); });
    var barra = $('.barra'), D = $('#confronto');
    var segna = function () {
      scelti = C.filter(function (c) { return c.i.checked; });
      C.forEach(function (c) { c.i.disabled = scelti.length >= 3 && !c.i.checked; });
      barra.hidden = !scelti.length; $('#b-n').textContent = scelti.length === 1 ? '1 auto scelta, aggiungine un’altra' : scelti.length + ' auto scelte'; $('#b-vai').hidden = scelti.length < 2;
    };
    C.forEach(function (c) { var l = d.createElement('label'); l.className = 'conf'; l.innerHTML = '<input type="checkbox"><span>Confronta<span class="sr"> </span></span>'; $('.sr', l).textContent = ' ' + c.a.n + ' ' + c.a.v; c.i = $('input', l); c.e.appendChild(l); c.i.addEventListener('change', segna); });
    $('#b-via').addEventListener('click', function () { C.forEach(function (c) { c.i.checked = false; }); segna(); });
    $('#b-vai').addEventListener('click', function () {
      var A = scelti.map(function (c) { return c.a; }), min = function (k) { return Math.min.apply(0, A.map(function (a) { return a[k]; })); }, mx = Math.max.apply(0, A.map(function (a) { return a.a; }));
      var R = [['Prezzo', function (a) { return eur(a.p); }, function (a) { return a.p === min('p'); }], ['Anno', function (a) { return a.a; }, function (a) { return a.a === mx; }], ['Chilometri', function (a) { return a.k ? a.k.toLocaleString('it-IT', { useGrouping: 'always' }) : 'Km zero'; }, function (a) { return a.k === min('k'); }], ['Alimentazione', function (a) { return a.al; }], ['Cilindrata', function (a) { return a.cc ? a.cc + ' cm³' : 'Motore elettrico'; }], ['Cambio', function (a) { return a.c; }], ['Trazione 4x4', function (a) { return a.q ? 'Sì' : 'No'; }], ['Neopatentati', function (a) { return a.neo ? 'Sì' : 'Da verificare'; }], ['Colore', function (a) { return a.cl; }], ['Garanzia', function (a) { return a.g; }]];
      $('#cf-b').innerHTML = '<table class="tab"><thead><tr><td></td>' + A.map(function (a) { return '<th scope="col"><a href="' + a.u + '/">' + a.n + '</a></th>'; }).join('') + '</tr></thead><tbody>' + R.map(function (r) { return '<tr><th scope="row">' + r[0] + '</th>' + A.map(function (a) { return '<td' + (r[2] && r[2](a) ? ' class="ok"' : '') + '>' + r[1](a) + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table>';
      D.showModal();
    });
    $('.x', D).addEventListener('click', function () { D.close(); }); D.addEventListener('click', function (e) { if (e.target === D) D.close(); });
    filtra();
  }

  /* Dalla scheda di un'auto al modulo già compilato */
  var N = $('[data-nomi]'), q = new URLSearchParams(location.search).get('auto');
  if (N && q) { var nomi = JSON.parse(N.dataset.nomi); if (nomi[q]) $('#auto', N).value = nomi[q]; }
})();
