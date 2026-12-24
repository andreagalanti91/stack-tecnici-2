
/* Lista della richiesta: resta nel browser di chi la compila e parte solo quando la invia per email */
(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, d = document, chiave = d.body.dataset.sito + '-lista', dati = [];
  try { dati = JSON.parse(localStorage.getItem(chiave)) || []; } catch (e) { }
  if (!Array.isArray(dati)) dati = [];
  var avviso = d.createElement('div'), tempo; avviso.className = 'avviso'; avviso.setAttribute('role', 'status'); d.body.appendChild(avviso);
  function esc(t) { var x = d.createElement('i'); x.textContent = t; return x.innerHTML.replace(/"/g, '&quot;'); }
  function testo() { return dati.map(function (r) { return r.q + ' x ' + r.t + (r.n ? ' (' + r.n + ')' : ''); }).join('\n'); }
  function salva() {
    try { localStorage.setItem(chiave, JSON.stringify(dati)); } catch (e) { }
    $$('[data-conta]').forEach(function (b) { b.textContent = dati.length; b.hidden = !dati.length; });
    var c = $('#righe'); if (c) c.value = testo() ? '\n' + testo() : '';
    d.dispatchEvent(new Event('lista'));
  }
  function aggiungi(t, n, q) {
    var r = dati.filter(function (x) { return x.t === t && x.n === (n || ''); })[0];
    if (r) r.q += q || 1; else dati.push({ t: t, n: n || '', q: q || 1 });
    salva();
    avviso.innerHTML = '<span>' + esc(t) + ': nella lista</span><a href="' + S.radice + 'lista/">Apri la lista</a>'; avviso.classList.add('su');
    clearTimeout(tempo); tempo = setTimeout(function () { avviso.classList.remove('su'); }, 4200);
  }
  d.addEventListener('click', function (e) {
    var b = e.target.closest('[data-aggiungi]'); if (!b) return;
    var s = b.dataset.nota || '', scelta = b.dataset.scelta && $(b.dataset.scelta + ' :checked'); if (scelta) s = scelta.value;
    aggiungi(b.dataset.aggiungi, s, +b.dataset.q || 1);
  });
  var ul = $('#lista-righe');
  function mostra() {
    if (!ul) return;
    $('#lista-vuota').hidden = !!dati.length; $('#lista-piena').hidden = !dati.length;
    ul.innerHTML = dati.map(function (r, i) {
      return '<li data-i="' + i + '"><div><b>' + esc(r.t) + '</b>' + (r.n ? '<small>' + esc(r.n) + '</small>' : '') + '</div><span class="conta"><button type="button" data-d="-1" aria-label="Togli uno: ' + esc(r.t) + '">−</button><b>' + r.q + '</b><button type="button" data-d="1" aria-label="Aggiungi uno: ' + esc(r.t) + '">+</button></span><button type="button" class="via" aria-label="Elimina ' + esc(r.t) + '"><svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button></li>';
    }).join('');
  }
  if (ul) {
    ul.addEventListener('click', function (e) {
      var b = e.target.closest('button'); if (!b) return; var i = +b.closest('li').dataset.i, passo = b.dataset.d;
      if (passo) dati[i].q = Math.max(1, dati[i].q + +passo); else dati.splice(i, 1);
      salva(); mostra();
      var li = ul.children[Math.min(i, dati.length - 1)], f = li && (passo ? $('[data-d="' + passo + '"]', li) : $('.via', li)); if (f) f.focus(); else $('#lista-vuota').focus();
    });
    var cp = $('#copia'); cp.addEventListener('click', function () {
      navigator.clipboard.writeText(testo()).then(function () { cp.textContent = 'Lista copiata'; }, function () { cp.textContent = 'Copia non riuscita'; }).then(function () { setTimeout(function () { cp.textContent = 'Copia il testo'; }, 2500); });
    });
    $('#svuota').addEventListener('click', function () { dati = []; salva(); mostra(); $('#lista-vuota').focus(); });
  }
  S.aggiungi = aggiungi; S.esc = esc; S.lista = function () { return dati; };
  salva(); mostra();
})();
