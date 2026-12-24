
(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$;
  function dati(id) { return JSON.parse($(id).textContent); }
  /* Quanto deve pizzicare: dal delicato al piccante netto */
  var z = $('#pizzica');
  if (z) {
    var O = dati('#d-oli'), bt = $$('.fia button');
    var mostra = function () {
      var o = O[+z.value]; z.setAttribute('aria-valuetext', o.n);
      bt.forEach(function (b, i) { b.setAttribute('aria-pressed', i === +z.value); });
      $('#pz-n').textContent = o.n; $('#pz-g').textContent = o.g; $('#pz-u').textContent = o.u; $('#pz-a').href = o.h;
    };
    z.addEventListener('input', mostra);
    bt.forEach(function (b, i) { b.addEventListener('click', function () { z.value = i; mostra(); }); });
    mostra();
  }
  /* Scheda di assaggio */
  var sc = $('#scheda');
  if (sc) {
    var liv = ['niente', 'appena', 'giusto', 'deciso', 'molto'], K = dati('#d-oli'), cu = $$('input[type=range]', sc);
    var conta = function () {
      var t = cu.map(function (c) { var l = liv[c.value]; $('#o-' + c.id).textContent = l; c.setAttribute('aria-valuetext', l); return c.dataset.n + ' ' + l; });
      var p = +$('#s-pic').value, o = K[p]; $('#s-r').textContent = o.n; $('#s-g').textContent = o.g; $('#s-a').href = o.h;
      $('#gusto').value = t.join(', ') + '. Olio più vicino: ' + o.n;
    };
    cu.forEach(function (c) { c.addEventListener('input', conta); }); conta();
  }
  /* Etichetta con il nome del cliente */
  var et = $('#etic');
  if (et) {
    var svg = $('#bott'), disegna = function () {
      var n = $('#e-nome').value.trim() || 'Il tuo nome', r = $('#e-riga').value.trim() || 'Olio extravergine di oliva', col = $('[name=tinta]:checked').value, c = $('[name=cont]:checked').value;
      var scuro = col !== '#ffffff' && col !== '#e2bb30', f = scuro ? '#fff' : '#2e2410', p = n.split(' '), righe = [''];
      p.forEach(function (w) { var u = righe[righe.length - 1]; if (u && (u + ' ' + w).length > 12) righe.push(w); else righe[righe.length - 1] = (u + ' ' + w).trim(); });
      righe = righe.slice(0, 3); var lung = Math.max.apply(0, righe.map(function (x) { return x.length; })), g = Math.min(34, 230 / Math.max(6, lung)), y0 = 352 - (righe.length - 1) * g / 2;
      var corpo = { bottiglia: '<path d="M176 12h48v96c0 34 42 40 42 92v372q0 16-16 16h-100q-16 0-16-16V200c0-52 42-58 42-92z" fill="#2c3212"/><path d="M150 210v350" stroke="#fff" stroke-opacity=".18" stroke-width="9" stroke-linecap="round"/><rect x="172" y="8" width="56" height="62" rx="4" fill="' + col + '" stroke="#2e2410" stroke-opacity=".25"/>', latta: '<rect x="118" y="92" width="164" height="496" rx="6" fill="' + col + '" stroke="#2e2410" stroke-opacity=".35"/><rect x="176" y="70" width="48" height="24" rx="4" fill="#8a8562"/><path d="M118 112h164M118 568h164" stroke="#2e2410" stroke-opacity=".25" stroke-width="3"/>', pet: '<path d="M170 60h60v30c0 26 62 34 62 92v380q0 26-26 26H134q-26 0-26-26V182c0-58 62-66 62-92z" fill="#c9a520"/><path d="M108 250q92 14 184 0M108 500q92 14 184 0" fill="none" stroke="#fff" stroke-opacity=".4" stroke-width="5"/><rect x="164" y="30" width="72" height="38" rx="5" fill="#2e2410"/>' }[c];
      var lx = c === 'pet' ? 112 : 136, lw = 400 - 2 * lx;
      svg.innerHTML = corpo + '<g><rect x="' + lx + '" y="268" width="' + lw + '" height="200" fill="' + col + '"' + (c === 'latta' ? '' : ' stroke="#2e2410" stroke-opacity=".25"') + '/>' + righe.map(function (x, i) { return '<text x="200" y="' + (y0 + i * g) + '" text-anchor="middle" font-family="Alegreya,serif" font-weight="800" font-size="' + g.toFixed(1) + '" fill="' + f + '">' + S.esc(x) + '</text>'; }).join('') + '<path d="M182 408h36" stroke="' + f + '" stroke-width="2"/><text x="200" y="436" text-anchor="middle" font-family="Alegreya Sans,sans-serif" font-size="' + Math.min(15, 235 / Math.max(r.length, 12)).toFixed(1) + '" fill="' + f + '">' + S.esc(r) + '</text></g>';
      svg.setAttribute('aria-label', 'Anteprima: ' + n + ', ' + r);
    };
    et.addEventListener('input', disegna); et.addEventListener('change', disegna); disegna();
  }
  /* Consumo del ristorante */
  var cp = $('#coperti');
  if (cp) {
    var conto = function () {
      var c = Math.max(0, Math.min(5000, +cp.value || 0)), sala = c * $('#ml').value / 1000 * 4.33, cuc = $('#cuc').value * 4.33, l5 = function (l) { return Math.ceil(l / 5 - 1e-9); };
      $('#o-ml').textContent = $('#ml').value + ' ml'; $('#o-cuc').textContent = $('#cuc').value + ' litri';
      $('#r-l').textContent = Math.round(sala + cuc) + ' litri al mese';
      $('#r-d').textContent = 'In sala ' + Math.round(sala) + ' litri, in cucina ' + Math.round(cuc) + '. In confezioni da 5 litri: ' + l5(sala) + ' per la sala e ' + l5(cuc) + ' per la cucina.';
      $('#r-a').dataset.nota = 'sala ' + Math.round(sala) + ' l, cucina ' + Math.round(cuc) + ' l al mese';
    };
    [cp, $('#ml'), $('#cuc')].forEach(function (i) { i.addEventListener('input', conto); }); conto();
  }
})();
