(function () {
  'use strict';
  var d = document, b = d.body, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var en = d.documentElement.lang === 'en';

  /* Menu: tendine su computer, pannello su telefono */
  var menu = $('#menu'), burger = $('.burger'), tend = $$('.tendina>button');
  function chiudi(tranne) { tend.forEach(function (t) { if (t !== tranne) t.setAttribute('aria-expanded', 'false'); }); }
  tend.forEach(function (t) { t.addEventListener('click', function () { chiudi(t); t.setAttribute('aria-expanded', t.getAttribute('aria-expanded') !== 'true'); }); });
  function pannello(apri) { menu.classList.toggle('aperto', apri); burger.setAttribute('aria-expanded', apri); d.documentElement.classList.toggle('fermo', apri); }
  burger.addEventListener('click', function () { pannello(burger.getAttribute('aria-expanded') !== 'true'); });
  menu.addEventListener('click', function (e) { if (e.target.closest('a')) pannello(false); });
  d.addEventListener('click', function (e) { if (!e.target.closest('.tendina')) chiudi(); });
  d.addEventListener('keydown', function (e) {
    if (e.key !== 'Escape') return;
    var a = tend.filter(function (t) { return t.getAttribute('aria-expanded') === 'true'; })[0];
    if (a) { chiudi(); a.focus(); } else if (menu.classList.contains('aperto')) { pannello(false); burger.focus(); }
  });
  matchMedia('(min-width:1121px)').addEventListener('change', function () { pannello(false); chiudi(); });

  /* Filmati: partono da soli quando si vedono. Il pulsante su ciascuno li ferma nella pagina aperta.
     Con dispositivi vecchi o risparmio dati (classe "calmo", vedi moto.js) resta l'immagine e il filmato si carica solo su richiesta. */
  var fermi = d.documentElement.classList.contains('calmo'), video = [];
  function stato(o, va) { o.btn.classList.toggle('fermo', !va); o.btn.setAttribute('aria-label', va ? (en ? 'Pause video' : 'Ferma il filmato') : (en ? 'Play video' : 'Avvia il filmato')); }
  function avvia(o) {
    if (!o.v.src) o.v.src = o.src + (innerWidth * Math.min(devicePixelRatio, 2) > 1400 ? '' : '-m') + '.mp4';
    var p = o.v.play(); if (p) p.catch(function () { stato(o, false); });
  }
  var oss = 'IntersectionObserver' in window && new IntersectionObserver(function (es) {
    es.forEach(function (e) { var o = video[e.target.dataset.n]; o.vista = e.isIntersecting; if (!o.vista) o.v.pause(); else if (!fermi) avvia(o); });
  }, { rootMargin: '80px' });
  $$('[data-video]').forEach(function (x, n) {
    var o = { v: $('video', x), btn: $('button', x), src: x.dataset.video }; video.push(o); x.dataset.n = n;
    o.v.muted = true; o.btn.hidden = false; stato(o, false);
    o.v.addEventListener('playing', function () { stato(o, true); });
    o.v.addEventListener('pause', function () { stato(o, false); });
    o.btn.addEventListener('click', function () {
      fermi = !o.v.paused;
      if (fermi) video.forEach(function (k) { k.v.pause(); }); else avvia(o);
    });
    if (oss) oss.observe(x);
  });

  /* Foto a tutto schermo */
  var foto = $$('button.foto');
  if (foto.length) {
    var L = d.createElement('dialog'), ora = 0; L.id = 'lente'; L.setAttribute('aria-label', 'Foto ingrandita');
    var fr = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';
    L.innerHTML = '<img alt=""><p aria-live="polite"></p><button type="button" class="prima" aria-label="Foto precedente">' + fr + '</button><button type="button" class="dopo" aria-label="Foto successiva">' + fr + '</button><button type="button" class="x" aria-label="Chiudi"><svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button>';
    b.appendChild(L);
    var viste = function () { return foto.filter(function (f) { return f.offsetParent; }); };
    var mostra = function (n) { var v = viste(); ora = (n + v.length) % v.length; var i = $('img', v[ora]); $('img', L).src = i.src; $('img', L).alt = i.alt; $('p', L).textContent = i.alt; };
    foto.forEach(function (f) { f.addEventListener('click', function () { mostra(viste().indexOf(f)); L.showModal(); }); });
    $('.x', L).addEventListener('click', function () { L.close(); });
    $('.prima', L).addEventListener('click', function () { mostra(ora - 1); });
    $('.dopo', L).addEventListener('click', function () { mostra(ora + 1); });
    L.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') mostra(ora - 1); if (e.key === 'ArrowRight') mostra(ora + 1); });
    L.addEventListener('click', function (e) { if (e.target === L || e.target.tagName === 'IMG') L.close(); });
  }

  /* Moduli: controllo dei campi e messaggio pronto nel programma di posta */
  $$('form[data-mail]').forEach(function (f) {
    f.noValidate = true;
    function prova(c) {
      var v = c.value.trim(), m = '';
      if (c.required && !v) m = en ? 'Please fill in this field.' : 'Compila questo campo.';
      else if (c.type === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) m = en ? 'Check the email address, for example name@company.com.' : "Controlla l'indirizzo, per esempio nome@azienda.it.";
      var e = d.getElementById(c.id + '-e'); if (e) e.textContent = m;
      if (m) c.setAttribute('aria-invalid', 'true'); else c.removeAttribute('aria-invalid');
      return !m;
    }
    var campi = $$('.campo input,.campo textarea', f);
    campi.forEach(function (c) {
      c.addEventListener('input', function () { if (c.hasAttribute('aria-invalid')) prova(c); });
      /* poco dopo l'uscita dal campo: un avviso che compare subito sposterebbe il pulsante sotto il dito */
      c.addEventListener('blur', function () { if (c.value) setTimeout(function () { prova(c); }, 200); });
    });
    f.addEventListener('submit', function (e) {
      e.preventDefault();
      var no = campi.filter(function (c) { return !prova(c); }); if (no.length) { no[0].focus(); return; }
      var r = [];
      $$('fieldset', f).forEach(function (s) { var v = $$(':checked', s).map(function (i) { return i.value; }); if (v.length) r.push(s.dataset.nome + ': ' + v.join(', ')); });
      campi.forEach(function (c) { if (c.value.trim()) r.push((c.dataset.nome || $('label', c.closest('.campo')).firstChild.textContent.trim()) + ': ' + c.value.trim()); });
      var a = f.dataset.mail, dest = $('[data-reparto]:checked', f); if (dest) a = dest.dataset.reparto;
      location.href = 'mailto:' + a + '?subject=' + encodeURIComponent(f.dataset.oggetto) + '&body=' + encodeURIComponent(r.join('\n'));
      $('.esito', f).textContent = en ? 'Your email program is opening with the message ready to send. If it does not open, write to ' + a + '.' : 'Si apre il tuo programma di posta con il messaggio già pronto da inviare. Se non si apre, scrivi a ' + a + '.';
    });
  });
  window.SITO = { $: $, $$: $$, radice: b.dataset.radice, en: en };
})();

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
