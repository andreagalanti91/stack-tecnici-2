(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, d = document, en = d.documentElement.lang === 'en', loc = en ? 'en-GB' : 'it-IT';
  function T(i, e) { return en ? e : i; }

  /* Apertura: la bottiglia nel bagno. Tempi e rugosità vengono dai dati tecnici di Sapifrost. */
  var r = $('#sec');
  if (r) {
    var B = $('.bottiglia'), a = 0, t0 = 0, mosso = false, ult = '';
    var segna = function (x) {
      B.style.setProperty('--f', Math.min(1, Math.pow(x / 13, .8)).toFixed(3)); B.style.setProperty('--r', Math.max(0, Math.min(1, (x - 18) / 18)).toFixed(3));
      var n = Math.round(x), t = n < 3 ? T('Trasparente: la luce passa e riflette.', 'Clear: light goes through and reflects.') : n < 10 ? T('La superficie comincia a opacizzarsi.', 'The surface starts to turn opaque.') : n < 20 ? T('Vellutato al tatto, struttura uniforme.', 'Velvety to the touch, uniform structure.') : n < 34 ? T('Troppo a lungo: la superficie si irruvidisce.', 'Too long: the surface gets rougher.') : T('Ruvido al tatto, struttura irregolare.', 'Rough to the touch, irregular structure.');
      $('#sec-o').textContent = n + T(n === 1 ? ' secondo' : ' secondi', n === 1 ? ' second' : ' seconds'); if (t !== ult) $('#sec-t').textContent = ult = t;
    };
    /* da 0 a 15 secondi, una sosta, poi si torna al vetro lucido */
    var giro = function (t) {
      if (mosso) return; t0 = t0 || t; var p = ((t - t0) / 1000) % 13, x = p < 1.2 ? 0 : p < 7 ? (p - 1.2) / 5.8 * 15 : p < 11.5 ? 15 : 15 * (1 - (p - 11.5) / 1.5);
      r.value = x; segna(x); a = requestAnimationFrame(giro);
    };
    $('#sec-t').setAttribute('role', 'presentation');
    r.addEventListener('input', function () { if (!mosso) { mosso = true; cancelAnimationFrame(a); $('#sec-t').setAttribute('role', 'status'); } segna(+r.value); });
    r.addEventListener('pointerdown', function () { mosso = true; cancelAnimationFrame(a); });
    if (matchMedia('(prefers-reduced-motion: reduce)').matches) { r.value = 15; segna(15); } else { segna(0); a = requestAnimationFrame(giro); }
  }

  /* Componi la linea */
  var L = $('.linea');
  if (L) {
    var M = JSON.parse(L.dataset.linea), F = $('form', L), num = function (n) { return n.toLocaleString(loc, { useGrouping: 'always' }); };
    var calcola = function () {
      var c = F.elements.cosa.value, n = +$('#pz').value, k, nota = '';
      $('#q-pz').hidden = c === 'cris'; $('#pz-o').textContent = num(n);
      if (c === 'cris') { k = 'lucidatura'; nota = T('Vasca, lavatrice e stoccaggio degli acidi, dimensionati sui tuoi pezzi.', 'Tank, washer and acid storage, sized for your pieces.'); }
      else {
        k = n <= 1000 ? 'manuale' : c === 'prof' ? 'profumeria' : c === 'bicc' || n <= 2000 ? 'bracci' : 'bottiglie';
        nota = n <= M[k].r ? T('Arriva a circa ' + num(M[k].r) + ' pezzi all’ora: per ' + num(n) + ' basta una macchina.', 'It reaches about ' + num(M[k].r) + ' pieces per hour: one machine is enough for ' + num(n) + '.') : T('Una macchina arriva a circa ' + num(M[k].r) + ' pezzi all’ora: per ' + num(n) + ' ne servono ' + Math.ceil(n / M[k].r) + ', o un progetto su misura.', 'One machine reaches about ' + num(M[k].r) + ' pieces per hour: ' + num(n) + ' takes ' + Math.ceil(n / M[k].r) + ', or a custom project.');
      }
      var acc = ['miscela', 'fumi', 'pozzino', 'acque', 'filtropressa'];
      if (k === 'bracci' || k === 'manuale') acc.push('spruzzo'); if (k !== 'lucidatura') acc.push('forni'); if ($('#serig').checked) acc.push('spazzole');
      $('#l-m').textContent = M[k].n; $('#l-n').textContent = nota;
      $('#l-a').innerHTML = acc.map(function (x) { return '<li><a href="' + M[x].u + '">' + M[x].n + '</a></li>'; }).join('');
      $('#l-v').href = L.dataset.contatti + '?m=' + k + (c === 'cris' ? '' : '&p=' + n);
    };
    F.addEventListener('input', calcola); F.addEventListener('submit', function (e) { e.preventDefault(); }); calcola();
  }

  /* Modulo già compilato quando si arriva da una macchina */
  var N = $('[data-nomi]'), q = new URLSearchParams(location.search);
  if (N && q.get('m')) {
    var nomi = JSON.parse(N.dataset.nomi), m = q.get('m'); if (nomi[m]) $('#impianto', N).value = nomi[m]; if (/^\d+$/.test(q.get('p') || '')) $('#pezzi', N).value = q.get('p');
    var i = { lucidatura: 1, fumi: 2, acque: 2, filtropressa: 2, pozzino: 2, sapifrost: 3, plastica: 4 }[m] || 0; $$('.scelte input', N)[i].checked = true;
  }
})();
