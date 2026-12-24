
/* ---- Putsch Meniconi */
(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, en = S.en, d = document;

  /* Trova la macchina: materiale, lunghezza, modo. I valori arrivano anche dall'indirizzo (?mat=legno&lun=4200) */
  var f = $('#trova');
  if (f) {
    var conta = $('.conta', f), voci = $$('.fam li'), q = new URLSearchParams(location.search);
    ['mat', 'lun', 'modo'].forEach(function (k) { if (q.get(k)) f.elements[k].value = q.get(k); });
    var filtra = function (e) {
      var m = f.elements.mat.value, l = +f.elements.lun.value || 0, o = f.elements.modo.value, n = 0;
      voci.forEach(function (v) {
        var ok = (!m || v.dataset.mat.split(' ').indexOf(m) >= 0) && +v.dataset.lun >= l && (!o || v.dataset.modo === o);
        v.hidden = !ok; if (ok) n++;
      });
      $$('.fam').forEach(function (s) { s.hidden = !$('li:not([hidden])', s); });
      conta.textContent = n === 0 ? conta.dataset.zero : n === 1 ? conta.dataset.uno : conta.dataset.piu.replace('#', n);
      if (e) { var p = new URLSearchParams(); [['mat', m], ['lun', l || ''], ['modo', o]].forEach(function (x) { if (x[1]) p.set(x[0], x[1]); }); history.replaceState(null, '', location.pathname + (p.toString() ? '?' + p : '')); }
    };
    f.addEventListener('change', filtra); f.addEventListener('submit', function (e) { e.preventDefault(); });
    filtra();
  }

  /* Contatti: la macchina scelta nella scheda arriva gia selezionata */
  var sm = $('#macchina'), pm = new URLSearchParams(location.search).get('macchina');
  if (sm) {
    if (pm && $('option[value="' + CSS.escape(pm) + '"]', sm)) sm.value = pm;
    /* il modulo comune legge input e textarea: la scelta entra nel testo della richiesta */
    sm.form.addEventListener('submit', function () { sm.form.dataset.oggetto = sm.form.dataset.base + (sm.value ? ': ' + sm.selectedOptions[0].textContent : ''); }, true);
    sm.form.dataset.base = sm.form.dataset.oggetto;
  }

  /* Interviste con l'audio: si caricano solo quando si preme il pulsante */
  $$('.intervista button').forEach(function (b) {
    b.addEventListener('click', function () {
      var c = b.parentNode, v = d.createElement('video');
      v.controls = true; v.playsInline = true; v.src = c.dataset.film; v.poster = $('img', c).src;
      c.replaceChildren(v); v.focus();
      var p = v.play(); if (p) p.catch(function () {});
    });
  });
})();
