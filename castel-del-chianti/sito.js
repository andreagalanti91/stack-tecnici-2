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
    var L = d.createElement('dialog'), ora = 0; L.id = 'lente'; L.setAttribute('aria-label', en ? 'Enlarged photo' : 'Foto ingrandita');
    var fr = '<svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M9 5l7 7-7 7"/></svg>';
    L.innerHTML = '<img alt=""><p aria-live="polite"></p><button type="button" class="prima" aria-label="' + (en ? 'Previous photo' : 'Foto precedente') + '">' + fr + '</button><button type="button" class="dopo" aria-label="' + (en ? 'Next photo' : 'Foto successiva') + '">' + fr + '</button><button type="button" class="x" aria-label="' + (en ? 'Close' : 'Chiudi') + '"><svg class="i" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5L5 19"/></svg></button>';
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
      if (c.required && !v) m = en ? 'Please fill in this field.' : 'Campo obbligatorio.';
      else if (c.type === 'email' && v && !/^[^\s@]+@[^\s@]+\.[^\s@]{2,}$/.test(v)) m = en ? 'Check the email address, for example name@company.com.' : "Controllate l'indirizzo, per esempio nome@azienda.it.";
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
      $('.esito', f).textContent = en ? 'Your email program is opening with the message ready to send. If it does not open, write to ' + a + '.' : 'Si apre il vostro programma di posta con il messaggio già pronto da inviare. Se non si apre, scrivete a ' + a + '.';
    });
  });
  window.SITO = { $: $, $$: $$, radice: b.dataset.radice, en: en };
})();

/* Castel del Chianti. L'apertura è ferma: qui c'è solo quello che sta sotto. */
(function () {
  'use strict';
  var S = window.SITO, $ = S.$, $$ = S.$$, en = S.en, h = document.documentElement, calmo = h.classList.contains('calmo');
  var num = function (n, d) { return n.toLocaleString(en ? 'en-GB' : 'it-IT', { maximumFractionDigits: d || 0, useGrouping: 'always' }); };

  /* I sei passaggi: il testo scelto porta con sé la foto */
  var passi = $$('.passi button'), foto = $$('.quadro img');
  passi.forEach(function (b, i) {
    b.addEventListener('click', function () {
      passi.forEach(function (x, k) { x.setAttribute('aria-pressed', k === i); foto[k].classList.toggle('on', k === i); foto[k].setAttribute('aria-hidden', k !== i); });
    });
    foto[i].setAttribute('aria-hidden', i !== 0); foto[i].loading = i ? 'lazy' : 'eager';
  });

  /* Livelli dei silos: si riempiono una volta, quando si vedono */
  var mis = $$('.misure');
  if (mis.length && !calmo) {
    h.classList.add('anima');
    var o = new IntersectionObserver(function (e) { e.forEach(function (x) { if (x.isIntersecting) { x.target.classList.add('visto'); o.unobserve(x.target); } }); }, { threshold: .3 });
    mis.forEach(function (m) { o.observe(m); });
  }

  /* Storia: l'asta graduata si riempie scorrendo */
  var asta = $('.asta');
  if (asta && !calmo) {
    var fermo = 0, agg = function () { fermo = 0; var r = asta.getBoundingClientRect(); asta.style.setProperty('--p', Math.max(.02, Math.min(1, (innerHeight * .62 - r.top) / r.height)).toFixed(4)); };
    addEventListener('scroll', function () { if (!fermo) fermo = requestAnimationFrame(agg); }, { passive: true }); addEventListener('resize', agg); agg();
  }

  /* Varietà: filtro per paese, collegato alla mappa e all'indirizzo */
  var filtri = $$('.filtri button');
  if (filtri.length) {
    var mappa = $('.mappa'), voci = $$('.cultivar li'), et = $$('.mappa li'), ordine = ['it', 'es', 'gr', 'tn', 'pt'];
    var filtra = function (p, scrivi) {
      var n = 0;
      voci.forEach(function (v) { v.hidden = !!p && v.dataset.p !== p; if (!v.hidden) n++; });
      filtri.forEach(function (b) { b.setAttribute('aria-pressed', b.dataset.f === p); });
      mappa.classList.toggle('scelta', !!p);
      $$('.orig', mappa).forEach(function (x) { x.classList.toggle('on', x.dataset.p === p); });
      et.forEach(function (x, i) { x.classList.toggle('on', ordine[i] === p); });
      $('#quante').textContent = en ? n + (n === 1 ? ' variety' : ' varieties') : n + ' varietà';
      if (scrivi) history.replaceState(null, '', p ? '?p=' + p : location.pathname);
    };
    filtri.forEach(function (b) { b.addEventListener('click', function () { filtra(b.dataset.f, true); }); });
    var q = new URLSearchParams(location.search).get('p'); if (ordine.indexOf(q) >= 0) filtra(q);
  }

  /* Richiesta: dalle tonnellate ai litri e alle autobotti grandi (densità 0,916 kg/l) */
  var qt = $('#quantita'), conto = $('#conto');
  if (qt && conto) qt.addEventListener('input', function () {
    var x = parseFloat(qt.value); if (!(x > 0)) { conto.textContent = ''; return; }
    var l = x / .916 * 1000, a = Math.ceil(l / 32700 - .005), r = num(Math.round(l / 100) * 100);
    conto.textContent = en ? 'About ' + r + ' litres, ' + (a === 1 ? 'one large tanker.' : num(a) + ' large tankers.') : 'Circa ' + r + ' litri, ' + (a === 1 ? "un'autobotte grande." : num(a) + ' autobotti grandi.');
  });
})();
