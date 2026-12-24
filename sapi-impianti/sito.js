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
