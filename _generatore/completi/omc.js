(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, nf = function (v, d) { return v.toLocaleString(S.lang || 'it-IT', { maximumFractionDigits: d || 0 }); };

  /* Calandra: la lamiera entra piatta fra i tre rulli ed esce curva. Il disegno segue diametro e spessore scelti. */
  var c = $('.calandra');
  if (c) {
    var L = $('#cal-lam'), rulli = $$('.cal-r', c), D = $('#c-d'), sp = $('#c-s'), la = $('#c-l'), fase = 0, vai = !matchMedia('(prefers-reduced-motion: reduce)').matches, visto = false, prima = 0;
    var DENS = { ac: 7850, inox: 7930 };
    var disegna = function (f) {
      /* f da 0 a 1: quanta lamiera è già curva. Scala: il diametro più grande riempie il disegno. */
      var R = 62 + (+D.value - 300) / 2700 * 96, w = 4 + +sp.value * .55, x0 = 330, y0 = 292, giro = f * Math.PI * 2 * .985, tot = 2 * Math.PI * R, resta = (1 - f) * tot, p = [];
      if (resta > 1) p.push('M' + (x0 - resta).toFixed(1) + ' ' + y0 + 'L' + x0 + ' ' + y0); else p.push('M' + x0 + ' ' + y0);
      for (var i = 1; i <= 80; i++) { var a = giro * i / 80; p.push('L' + (x0 + R * Math.sin(a)).toFixed(1) + ' ' + (y0 - R + R * Math.cos(a)).toFixed(1)); }
      L.setAttribute('d', p.join('')); L.setAttribute('stroke-width', w.toFixed(1));
      var r = 22, g = r + w / 2;
      [[x0, y0 - g], [x0 - 46, y0 + g], [x0 + 40, y0 + g - Math.min(16, 900 / R)]].forEach(function (q, k) { rulli[k].setAttribute('transform', 'translate(' + q[0] + ' ' + q[1].toFixed(1) + ') rotate(' + (k ? 1 : -1) * (fase * 360).toFixed(0) + ')'); });
    };
    var conta = function () {
      var d = +D.value, s = +sp.value, l = +la.value, m = $('[name=c-m]:checked', c).value, sv = Math.PI * (d - s), kg = sv / 1000 * l / 1000 * s / 1000 * DENS[m], n = Math.ceil(sv / 6000);
      $('#c-d-o').textContent = nf(d) + ' mm'; $('#c-s-o').textContent = s + ' mm'; $('#c-l-o').textContent = nf(l) + ' mm';
      $('#e-sv').textContent = nf(sv) + ' mm'; $('#e-kg').textContent = nf(kg) + ' kg'; $('#e-n').textContent = n;
      var v = $('.verd', c); v.className = 'verd ok';
      $('b', v).textContent = n === 1 ? 'Si fa con una lamiera sola' : 'Si fa con ' + n + ' lamiere unite';
      $('span', v).textContent = (n === 1 ? 'Lo sviluppo sta nei 6 metri: una sola saldatura per chiudere il giro.' : 'Lo sviluppo supera i 6 metri della lamiera: si calandrano ' + n + ' settori e si saldano fra loro.') + ' Il diametro minimo per questo spessore lo verifichiamo noi.';
      if (!vai) disegna(1);
    };
    [D, sp, la].forEach(function (i) { i.addEventListener('input', conta); });
    $$('[name=c-m]', c).forEach(function (i) { i.addEventListener('change', conta); });
    conta(); disegna(vai ? .35 : 1);
    if (vai) {
      new IntersectionObserver(function (e) { visto = e[0].isIntersecting; if (visto) { prima = 0; requestAnimationFrame(giro); } }).observe(c);
      var giro = function (t) {
        if (!visto) return; if (prima) fase += Math.min(60, t - prima) / 7000; prima = t; if (fase >= 1) fase = 0;
        var f = fase < .72 ? fase / .72 : 1; disegna(f < 1 ? 1 - Math.pow(1 - f, 1.6) : 1); requestAnimationFrame(giro);
      };
    }
  }

  /* Ci sta in officina? Confronta le misure con i limiti delle macchine. */
  var o = $('#sta');
  if (o) {
    var dati = JSON.parse(o.dataset.limiti), sel = $$('[name=lav]', o), box = $('#sta-campi'), esito = $('.verd', o);
    var prova = function () {
      var k = $('[name=lav]:checked', o).value, l = dati[k], no = [], vuoti = 0;
      $$('input', box).forEach(function (i, n) { var v = parseFloat(i.value.replace(',', '.')), q = l.c[n]; if (!(v > 0)) { vuoti++; return; } if (v > q[2]) no.push(q[0].toLowerCase() + ' fino a ' + nf(q[2]) + ' ' + q[1]); });
      esito.className = 'verd' + (!vuoti && !no.length ? ' ok' : '');
      $('b', esito).textContent = no.length ? 'Fuori dalle nostre macchine' : vuoti ? 'Scrivi le misure del pezzo' : 'Sì, ci sta';
      $('span', esito).textContent = no.length ? 'Qui lavoriamo ' + no.join(', ') + '. Mandaci comunque il disegno: si può valutare di dividerlo o di passare da un partner.' : vuoti ? 'Le confrontiamo con i limiti delle macchine in officina.' : l.ok;
    };
    var campi = function () {
      var l = dati[$('[name=lav]:checked', o).value];
      box.innerHTML = l.c.map(function (q, n) { return '<div class="campo"><label for="st' + n + '">' + q[0] + ' <small>(' + q[1] + ', massimo ' + nf(q[2]) + ')</small></label><input id="st' + n + '" inputmode="decimal" autocomplete="off"></div>'; }).join('');
      $$('input', box).forEach(function (i) { i.addEventListener('input', prova); }); prova();
    };
    sel.forEach(function (r) { r.addEventListener('change', campi); }); campi();
  }

  /* Peso di una lamiera */
  var p = $('#peso');
  if (p) {
    var pesa = function () {
      var v = ['p-a', 'p-b', 'p-s', 'p-n'].map(function (i) { return parseFloat($('#' + i).value.replace(',', '.')) || 0; }), d = +$('[name=p-m]:checked', p).value, kg = v[0] * v[1] * v[2] / 1e9 * d;
      $('#p-1').textContent = nf(kg, kg < 100 ? 1 : 0) + ' kg'; $('#p-t').textContent = nf(kg * v[3], kg * v[3] < 100 ? 1 : 0) + ' kg'; $('#p-mq').textContent = nf(v[2] / 1000 * d, 1) + ' kg';
    };
    $$('input', p).forEach(function (i) { i.addEventListener('input', pesa); i.addEventListener('change', pesa); }); pesa();
  }
})();
