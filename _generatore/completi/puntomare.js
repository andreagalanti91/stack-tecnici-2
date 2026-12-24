
(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, d = document;
  /* Quanto tempo hai: si accendono i piatti che escono entro quei minuti */
  var t = $('#tempo');
  if (t) {
    var P = [0, 5, 6, 8, 10, 15, 20, 30, 40, 80], piatti = $$('.pronti a');
    var mostra = function () {
      var m = P[+t.value], n = 0; $('#tempo-o').textContent = m; t.setAttribute('aria-valuetext', m + ' minuti');
      piatti.forEach(function (a) { var si = +a.dataset.min <= m; a.classList.toggle('no', !si); if (si) n++; });
      $('#tempo-n').textContent = n + ' piatti pronti ' + (m ? 'entro ' + m + ' minuti' : 'senza accendere il fuoco');
    };
    t.addEventListener('input', mostra); mostra();
  }
  /* Catalogo */
  var F = $('.filtri');
  if (F) {
    var filtra = function () {
      var v = function (n) { return $('[name=' + n + ']:checked', F).value; }, c = v('c'), m = v('t'), k = v('m'), n = 0;
      $$('.gri [data-c]').forEach(function (a) {
        var min = a.dataset.min === '' ? 999 : +a.dataset.min, si = (!c || a.dataset.c === c) && (!m || min <= +m) && (!k || a.dataset.m.split(',').indexOf(k) >= 0);
        a.hidden = !si; if (si) n++;
      });
      $('#quanti').textContent = n === 1 ? '1 prodotto' : n + ' prodotti'; $('#nessuno').hidden = n > 0;
    };
    F.addEventListener('change', filtra);
    $('#azzera').addEventListener('click', function () { $$('[value=""]', F).forEach(function (i) { i.checked = true; }); filtra(); });
    filtra();
  }
  function D() { return JSON.parse($('#dati').textContent); }
  /* La comanda: a che ora parte ogni piatto perché escano insieme */
  var ora = $('#ora');
  if (ora) {
    var dati = D(), scelti = [], ul = $('#com-l'), sel = $('#piatto');
    var hh = function (m) { m = (m + 1440) % 1440; return ('0' + Math.floor(m / 60)).slice(-2) + ':' + ('0' + m % 60).slice(-2); };
    var disegna = function () {
      var p = (ora.value || '20:30').split(':'), T = +p[0] * 60 + +p[1], max = 1;
      $('#ora-o').textContent = hh(T);
      var v = scelti.map(function (i) { return dati[i]; }).sort(function (a, b) { return b.min - a.min; });
      if (v.length) max = Math.max(v[0].min, 1);
      $('#com-v').hidden = v.length > 0;
      ul.innerHTML = v.map(function (x) {
        return '<li><time>' + hh(T - x.min) + '</time><div><b>' + S.esc(x.n) + '</b><small>' + (x.min ? x.min + ' minuti, ' + x.m : 'niente fuoco, si impiatta') + '</small></div><button type="button" class="via" data-k="' + x.k + '" aria-label="Togli ' + S.esc(x.n) + '"><svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button><span class="barra"><i style="width:' + Math.max(1.5, x.min / max * 100) + '%"></i></span></li>';
      }).join('');
      $('#com-r').textContent = v.length ? 'Il primo a partire è ' + v[0].n + ', alle ' + hh(T - v[0].min) + '.' : '';
    };
    var trova = function (k) { for (var i = 0; i < dati.length; i++) if (dati[i].k === k) return i; return -1; };
    $('#com-a').addEventListener('click', function () { var i = trova(sel.value); if (i >= 0 && scelti.indexOf(i) < 0) scelti.push(i); disegna(); });
    ul.addEventListener('click', function (e) { var b = e.target.closest('.via'); if (!b) return; scelti = scelti.filter(function (i) { return i !== trova(b.dataset.k); }); disegna(); sel.focus(); });
    ora.addEventListener('input', disegna);
    scelti = ['misto-per-cacciucco', 'totano-ripieno', 'risotto-nero-di-seppia', 'carpaccio-di-salmone'].map(trova); disegna();
  }
  /* Porzioni */
  var cop = $('#coperti');
  if (cop) {
    var pr = D(), sp = $('#p-prod'), gr = $('#grammi'), it = function (n) { return String(Math.round(n * 100) / 100).replace('.', ','); }, ultimo = '';
    var pl = function (n, s) { return n + ' ' + (n === 1 ? s : s === 'cartone' ? 'cartoni' : s === 'busta' ? 'buste' : 'vaschette'); };
    var conto = function (nuovo) {
      var x = pr.filter(function (y) { return y.k === sp.value; })[0]; if (nuovo) gr.value = x.g;
      var c = Math.max(1, Math.min(5000, Math.round(+cop.value) || 1)), kg = c * gr.value / 1000, cart = 0, pz = 0, resto = kg, r = [];
      $('#o-gr').textContent = gr.value + ' g';
      if (x.cart) { cart = Math.floor(kg / x.cart + 1e-9); resto = kg - cart * x.cart; }
      if (x.pz) { pz = Math.ceil(resto / x.pz - 1e-9); if (x.cart && pz * x.pz >= x.cart) { cart++; pz = 0; } } else if (x.cart && resto > 1e-9) cart++;
      if (cart) r.push(pl(cart, 'cartone')); if (pz) r.push(pl(pz, x.tipo));
      ultimo = r.join(' e '); $('#r-n').textContent = ultimo;
      $('#r-t').textContent = 'Per ' + c + (c === 1 ? ' coperto' : ' coperti') + ' servono ' + it(kg) + ' kg di prodotto' + (x.cart ? '. Cartone da ' + it(x.cart) + ' kg' : '') + (x.pz ? (x.cart ? ', ' + x.tipo : '. ' + x.tipo.charAt(0).toUpperCase() + x.tipo.slice(1)) + ' da ' + it(x.pz) + ' kg' : '') + '.';
    };
    sp.addEventListener('change', function () { conto(1); }); [cop, gr].forEach(function (i) { i.addEventListener('input', function () { conto(); }); });
    $('#r-a').addEventListener('click', function () { S.aggiungi(sp.options[sp.selectedIndex].text, ultimo, 1); });
    conto(1);
  }
})();
