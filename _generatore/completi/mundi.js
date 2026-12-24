(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$, d = document;

  /* Apertura: i tre filmati si allargano una volta in sequenza, poi seguono il puntatore */
  var pan = $$('.pan');
  if (pan.length) {
    var su = function (n) { pan.forEach(function (p, i) { p.classList.toggle('su-di', i === n); }); };
    var giro = [], ferma = function () { giro.forEach(clearTimeout); };
    if (!d.documentElement.classList.contains('calmo')) [0, 1, 2, -1].forEach(function (n, i) { giro.push(setTimeout(function () { su(n); }, 700 + i * 1300)); });
    pan.forEach(function (p, i) {
      p.addEventListener('pointerenter', function (e) { if (e.pointerType === 'mouse') { ferma(); su(i); } });
      p.addEventListener('pointerleave', function (e) { if (e.pointerType === 'mouse') su(-1); });
      p.addEventListener('focusin', function () { ferma(); su(i); });
      p.addEventListener('focusout', function () { su(-1); });
    });
  }

  /* Negozi: aperto o chiuso adesso, con l'ora italiana. data-orari: sette giorni da domenica, fasce in minuti */
  var neg = $$('[data-orari]');
  function adesso() {
    var p = {}; new Intl.DateTimeFormat('en-GB', { timeZone: 'Europe/Rome', year: 'numeric', month: 'numeric', day: 'numeric', hour: 'numeric', minute: 'numeric', hourCycle: 'h23' }).formatToParts(window.ORA_PROVA ? new Date(window.ORA_PROVA) : new Date()).forEach(function (x) { p[x.type] = +x.value; });
    return { a: p.year, m: p.month, g: p.day, s: new Date(Date.UTC(p.year, p.month - 1, p.day)).getUTCDay(), min: p.hour * 60 + p.minute };
  }
  function festa(a, m, g) {
    if (['1-1', '1-6', '4-25', '5-1', '6-2', '8-15', '11-1', '12-8', '12-25', '12-26'].indexOf(m + '-' + g) >= 0) return true;
    /* lunedì di Pasqua, calendario gregoriano */
    var c = a % 19, h = Math.floor(a / 100), i = a % 100, k = (19 * c + h - Math.floor(h / 4) - Math.floor((h - Math.floor((h + 8) / 25) + 1) / 3) + 15) % 30,
      l = (32 + 2 * (h % 4) + 2 * Math.floor(i / 4) - k - i % 4) % 7, q = Math.floor((c + 11 * k + 22 * l) / 451), t = k + l - 7 * q + 114;
    var L = new Date(Date.UTC(a, Math.floor(t / 31) - 1, t % 31 + 2)); return L.getUTCMonth() + 1 === m && L.getUTCDate() === g;
  }
  var ora = function (m) { return Math.floor(m / 60) + (m % 60 ? ':' + ('0' + m % 60).slice(-2) : ''); };
  var giorni = ['domenica', 'lunedì', 'martedì', 'mercoledì', 'giovedì', 'venerdì', 'sabato'];
  function stati() {
    var t = adesso();
    neg.forEach(function (n) {
      var o = JSON.parse(n.dataset.orari), testo = '', aperto = false;
      if (festa(t.a, t.m, t.g)) testo = 'Oggi è festa, telefona prima di passare';
      else {
        o[t.s].forEach(function (f) { if (t.min >= f[0] && t.min < f[1]) { aperto = true; testo = 'Aperto adesso, fino alle ' + ora(f[1]); } });
        for (var i = 0; !testo && i < 8; i++) o[(t.s + i) % 7].forEach(function (f) {
          if (!testo && (i || f[0] > t.min)) testo = 'Chiuso adesso, apre ' + (i === 0 ? 'oggi' : i === 1 ? 'domani' : giorni[(t.s + i) % 7]) + ' alle ' + ora(f[0]);
        });
      }
      n.classList.toggle('si', aperto); $('.stato', n).textContent = testo;
    });
  }
  if (neg.length) { stati(); setInterval(stati, 60000); }

  /* Dove lo trovo */
  var cerca = $('#cerca');
  if (cerca) {
    var liscio = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '').replace(/[’']/g, ' '); };
    var voci = JSON.parse($('#voci').textContent), out = $('#esiti'), conta = $('#conta');
    var trova = function () {
      var q = liscio(cerca.value).trim(); out.textContent = '';
      if (q.length < 2) { conta.textContent = ''; return; }
      var par = q.split(/\s+/).map(function (p) { return p.length > 3 ? p.slice(0, -1) : p; });
      var r = voci.filter(function (v) { var t = ' ' + liscio(v[0] + ' ' + v[1] + ' ' + v[4]); return par.every(function (p) { return t.indexOf(' ' + p) >= 0; }); }).slice(0, 7);
      r.forEach(function (v) { var a = d.createElement('a'), li = d.createElement('li'), s = d.createElement('span'); a.href = SITO.radice + 'reparti/' + v[3] + '/'; a.textContent = v[0]; s.textContent = v[1]; a.appendChild(s); li.appendChild(a); out.appendChild(li); });
      conta.textContent = r.length ? (r.length === 1 ? 'Un risultato' : r.length + ' risultati') : 'Non lo troviamo nell’elenco, ma forse in negozio c’è. Chiama lo 0577 236600.';
    };
    cerca.addEventListener('input', trova); $('#trova').addEventListener('submit', function (e) { e.preventDefault(); var a = $('a', out); if (a) location.href = a.href; }); trova();
  }

  /* Foglia malata */
  $$('.foglia').forEach(function (f) {
    var b = $$('.sintomi button', f), sv = $('.f', f), dice = $('.dice', f), camp = $('#sintomo');
    b.forEach(function (x) { x.addEventListener('click', function () {
      b.forEach(function (y) { y.setAttribute('aria-pressed', y === x); }); sv.dataset.s = x.dataset.s; dice.textContent = x.dataset.t; if (camp) camp.value = x.textContent;
    }); });
  });

  /* Mese in corso */
  var cal = $('#mesi');
  if (cal) {
    var bm = $$('.mesi button', cal), mm = $$('.mese', cal);
    var mostra = function (n) { bm.forEach(function (x, i) { x.setAttribute('aria-pressed', i === n); }); mm.forEach(function (x, i) { x.hidden = i !== n; }); };
    bm.forEach(function (x, i) { x.addEventListener('click', function () { mostra(i); }); }); mostra(adesso().m - 1);
  }

  /* Conti */
  var nf = function (x, k) { return x.toLocaleString('it-IT', { maximumFractionDigits: k || 0 }); }, pl = function (n, a, b) { return nf(n) + ' ' + (n === 1 ? a : b); };
  var conti = {
    terriccio: function (v) {
      var l = v.forma === 'tondo' ? Math.PI * v.a * v.a / 4 * v.h / 1000 : v.a * v.b * v.h / 1000; l *= v.n;
      var s = Math.ceil(l / v.sacco - 1e-9); return [pl(s, 'sacco', 'sacchi') + ' da ' + nf(v.sacco) + ' litri', 'Servono circa ' + nf(Math.ceil(l)) + ' litri di terriccio.'];
    },
    prato: function (v) { var k = v.mq / 50; return [nf(Math.ceil(k * 10) / 10, 1) + ' kg di seme', 'Con un chilo ogni 50 metri quadri. Per riseminare i buchi ne basta meno.']; },
    recinzione: function (v) { var p = Math.max(0, v.m - v.c * v.l), n = Math.ceil(p / v.p) + (v.c ? v.c : 0), r = Math.ceil(p / v.r); return [pl(n, 'paletto', 'paletti') + ', ' + pl(r, 'rotolo', 'rotoli'), 'Per ' + nf(p, 1) + ' metri di rete, cancelli esclusi. Negli angoli e nei cambi di pendenza servono anche le saette.']; },
    bottiglie: function (v) { var b = Math.floor(v.l / .75), q = Math.ceil(v.l / 54); return [pl(b, 'bottiglia', 'bottiglie') + ' da 0,75', 'E altrettanti tappi: prendine qualcuno in più. Se preferisci la damigiana, ne ' + (q === 1 ? 'serve una' : 'servono ' + nf(q)) + ' da 54 litri.']; },
    galline: function (v) { var k = v.n * .12 * 30, s = Math.ceil(k / 25); return [nf(k, 1) + ' kg al mese', pl(s, 'sacco', 'sacchi') + ' da 25 kg. Il conto è su 120 grammi al giorno per una gallina adulta. Se razzolano libere mangiano meno mangime.']; }
  };
  $$('[data-conto]').forEach(function (c) {
    var fai = function () {
      var v = {}, ok = true;
      $$('input,select', c).forEach(function (i) { if (i.closest('[hidden]')) return; v[i.name] = i.tagName === 'SELECT' && isNaN(+i.value) ? i.value : +i.value; if (i.type === 'number' && (i.value === '' || !i.checkValidity())) ok = false; });
      var r = ok ? conti[c.dataset.conto](v) : ['Controlla i numeri', 'Una misura manca o è fuori scala.'];
      $('.cartellino b', c).textContent = r[0]; $('.cartellino span', c).textContent = r[1];
    };
    var forma = $('[name=forma]', c);
    if (forma) forma.addEventListener('change', function () { var t = forma.value === 'tondo'; $('.lato', c).hidden = t; $('.primo', c).textContent = t ? 'Diametro, cm' : 'Lunghezza, cm'; fai(); });
    c.addEventListener('input', fai); fai();
  });
})();
