(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$;
  /* Binario: ogni voce accende il suo pezzo nel disegno */
  $$('.pezzi').forEach(function (p) {
    var bb = $$('button', p), svg = $('svg', p.closest('.binario'));
    function su(k) { bb.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.p === k); }); $$('.b-p', svg).forEach(function (x) { x.classList.toggle('su', x.dataset.p === k); }); }
    bb.forEach(function (b) { b.addEventListener('click', function () { su(b.dataset.p); }); });
    $$('.b-p', svg).forEach(function (x) { x.style.cursor = 'pointer'; x.addEventListener('click', function () { su(x.dataset.p); }); });
    su(bb[0].dataset.p);
  });
  /* Materiali: ordina quelli che lavoriamo in base a quante richieste coprono */
  var m = $('#mat');
  if (m) {
    var M = JSON.parse(m.dataset.materiali), P = JSON.parse(m.dataset.prove);
    var cerca = function () {
      var r = $$('.req input:checked', m).map(function (i) { return i.value; });
      var v = M.map(function (x) { return { x: x, n: r.filter(function (k) { return x.r.indexOf(k) > -1; }).length }; }).filter(function (o) { return o.n; }).sort(function (a, b) { return b.n - a.n; }).slice(0, 4);
      $('#mat-t').textContent = !r.length ? 'Scegli almeno una richiesta' : v[0].n === r.length ? 'Da qui partirei' : 'Nessuno copre tutto: ecco i più vicini';
      $('.cand', m).innerHTML = v.map(function (o) { return '<li><b>' + o.x.s + '</b><span>' + o.x.n + '<small>' + (r.length > 1 ? 'Copre ' + o.n + ' richieste su ' + r.length + '. ' : '') + o.x.t + '</small></span></li>'; }).join('');
      var pr = []; r.forEach(function (k) { (P[k] || []).forEach(function (q) { if (pr.indexOf(q) < 0) pr.push(q); }); });
      $('#mat-p').textContent = pr.length ? 'Le prove da fare in laboratorio: ' + pr.join(', ') + '.' : '';
    };
    $$('.req input', m).forEach(function (i) { i.addEventListener('change', cerca); }); cerca();
  }
  /* Carta d'identità del pezzo: si riempie passo dopo passo */
  var c = $('.carta');
  if (c) {
    var bb = $$('.passi button', c), rr = $$('.scheda dl div', c);
    var passo = function (n) {
      bb.forEach(function (b, i) { b.setAttribute('aria-pressed', i === n); b.classList.toggle('fatto', i < n); });
      rr.forEach(function (r) { var si = +r.dataset.n <= n; r.classList.toggle('vuoto', !si); $('dd', r).textContent = si ? r.dataset.v : 'da compilare'; });
    };
    bb.forEach(function (b, i) { b.addEventListener('click', function () { passo(i); }); }); passo(0);
  }
})();
