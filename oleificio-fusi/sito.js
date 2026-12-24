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
