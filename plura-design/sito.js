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
/* Dove va il vapore: disegno di una cucina con tre modi di aspirare. Il vapore segue una curva dalla pentola alla presa d'aria. */
(function () {
  var box = document.querySelector('.vapore'); if (!box) return;
  var scena = box.querySelector('.cucina'), tela = box.querySelector('canvas'), c = tela.getContext('2d'), testo = box.querySelectorAll('[data-testo]'), scelte = box.querySelectorAll('.modi button');
  var calmo = document.documentElement.classList.contains('calmo'), modo = 'piano', L = 1200, H = 620, w, h, k, ox, oy, visto = false, giro = 0, prima = 0, nubi = [];
  var caso = function (a, b) { return a + Math.random() * (b - a); };
  function nuova(t) {
    var x = caso(545, 655), p;
    if (modo === 'piano') p = [x, 392, x - 6, caso(290, 330), caso(716, 760), caso(290, 340), caso(722, 742), 436];
    else { var y = modo === 'soffitto' ? 30 : 196, d = modo === 'soffitto' ? 95 : 130; p = [x, 392, x + caso(-50, 50), 392 - (392 - y) * .35, 600 + caso(-d, d), 392 - (392 - y) * .7, 600 + caso(-d, d), y]; }
    return { t: t, v: 1 / caso(modo === 'soffitto' ? 3.2 : 2.1, modo === 'soffitto' ? 4.6 : 3.2), r: caso(14, 34), p: p };
  }
  function riempi() { nubi = []; for (var i = 0; i < 80; i++) nubi.push(nuova(Math.random())); }
  function misura() {
    w = scena.clientWidth; h = scena.clientHeight; var d = Math.min(devicePixelRatio || 1, 2);
    tela.width = w * d; tela.height = h * d; c.setTransform(d, 0, 0, d, 0, 0);
    k = h / H; ox = (w - L * k) / 2; oy = 0; disegna();
  }
  function disegna() {
    c.clearRect(0, 0, w, h);
    nubi.forEach(function (n) {
      var t = n.t, u = 1 - t, p = n.p, a = u * u * u, b = 3 * u * u * t, d = 3 * u * t * t, e = t * t * t;
      var x = a * p[0] + b * p[2] + d * p[4] + e * p[6], y = a * p[1] + b * p[3] + d * p[5] + e * p[7];
      var r = n.r * (.35 + 1.1 * Math.sin(Math.PI * Math.min(t * .95 + .05, 1))) * k, X = ox + x * k, Y = oy + y * k;
      var g = c.createRadialGradient(X, Y, 0, X, Y, r), o = .3 * Math.min(1, t * 6) * Math.min(1, u * 5);
      g.addColorStop(0, 'rgba(255,255,255,' + o + ')'); g.addColorStop(1, 'rgba(255,255,255,0)');
      c.fillStyle = g; c.beginPath(); c.arc(X, Y, r, 0, 7); c.fill();
    });
  }
  function passo(ora) {
    giro = 0; if (!visto) return;
    var dt = Math.min(.05, (ora - (prima || ora)) / 1000); prima = ora;
    for (var i = 0; i < nubi.length; i++) { nubi[i].t += nubi[i].v * dt; if (nubi[i].t >= 1) nubi[i] = nuova(0); }
    disegna(); giro = requestAnimationFrame(passo);
  }
  function parti() { if (visto && !calmo && !giro) { prima = 0; giro = requestAnimationFrame(passo); } }
  scelte.forEach(function (b) {
    b.addEventListener('click', function () {
      modo = b.value; scena.dataset.modo = modo;
      scelte.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      testo.forEach(function (x) { x.hidden = x.dataset.testo !== modo; });
      riempi(); disegna();
    });
  });
  riempi(); misura(); addEventListener('resize', misura);
  new IntersectionObserver(function (e) { visto = e[0].isIntersecting; parti(); }).observe(scena);
})();
