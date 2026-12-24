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

/* Francini: rimorchio animato, ricerca, versioni, contatti */
(function () {
  'use strict';
  var d = document, $ = function (s, r) { return (r || d).querySelector(s); }, $$ = function (s, r) { return [].slice.call((r || d).querySelectorAll(s)); };
  var punti = function (n) { return String(n).replace(/\B(?=(\d{3})+$)/g, '.'); };

  /* Rimorchio: scarica l'uva, si abbassa, carica il cingolato e riparte */
  var sc = $('#scena');
  if (sc) {
    var NS = 'http://www.w3.org/2000/svg', FINE = 20, P = [900, 292], Q = [680, 293], N = 110, acini = [];
    var liscio = function (t, a, b) { t = Math.max(0, Math.min(1, (t - a) / (b - a))); return t * t * (3 - 2 * t); };
    var gira = function (x, y, c, g) { var r = g * Math.PI / 180, dx = x - c[0], dy = y - c[1]; return [c[0] + dx * Math.cos(r) - dy * Math.sin(r), c[1] + dx * Math.sin(r) + dy * Math.cos(r)]; };
    var caso = function (n) { var v = Math.sin(n * 127.1) * 43758.5; return v - Math.floor(v); };
    for (var i = 0; i < N; i++) {
      var c = d.createElementNS(NS, 'circle'), x = 484 + caso(i) * 430, gobba = 1 - Math.pow((x - 700) / 240, 2);
      c.setAttribute('r', 9 + caso(i + 300) * 4); c.setAttribute('class', 'a' + i % 3); $('#uva').appendChild(c);
      acini.push({ c: c, x: x, y: 272 - caso(i + 600) * (44 + 34 * gobba), via: 3.6 + (914 - x) / 430 * 2.2 + caso(i + 900) * .5, vx: 20 + caso(i + 50) * 120, giu: 362 + caso(i + 77) * 26 });
    }
    var el = {}; ['rim', 'tram', 'pist', 'sotto', 'casse', 'sponde', 'rampa', 'ruota', 'cing'].forEach(function (k) { el[k] = $('#' + k); });
    var dadi = $('.dadi', el.ruota), maglie = $('.maglie', el.cing);
    var disegna = function (t) {
      var viaggio = 1700 * (1 - liscio(t, -1.4, 1.6)) - 1700 * liscio(t, 17.4, 20), rib = 40 * (liscio(t, 2.4, 4.4) - liscio(t, 7, 8.2)), giu = 21.5 * (liscio(t, 9, 10.4) - liscio(t, 14.2, 15.7)), sponde = liscio(t, 8.3, 9) - liscio(t, 18.9, 19.9);
      el.rim.setAttribute('transform', 'translate(' + viaggio + ' 0)');
      el.casse.setAttribute('transform', 'rotate(' + rib + ' ' + P + ')');
      el.sotto.setAttribute('transform', 'rotate(' + giu + ' ' + Q + ')');
      el.sponde.setAttribute('transform', 'translate(0 ' + 284 * sponde + ') scale(1 ' + (1 - sponde) + ')');
      el.rampa.setAttribute('transform', 'translate(930 294) rotate(' + (-90 + 2.25 * rib + 79 * (liscio(t, 9.2, 10.4) - liscio(t, 14.4, 15.6))) + ')');
      dadi.setAttribute('transform', 'rotate(' + viaggio / 48 * 57.3 + ')');
      var su = gira(590, 292, P, rib); el.pist.setAttribute('d', rib > .5 ? 'M560 306L' + su : 'M0 0');
      el.tram.setAttribute('transform', 'translate(' + 700 * (1 - liscio(t, .4, 1.8) + liscio(t, 7.6, 8.8)) + ' 0)');
      acini.forEach(function (a) {
        var p, k = t - a.via, dur = (984 - a.x) / 560 + .12;
        if (k < 0) p = gira(a.x, a.y, P, rib);
        else if (k < dur) p = gira(a.x + (984 - a.x) * k * k / dur / dur, a.y + (278 - a.y) * k / dur, P, rib);
        else { var f = k - dur; p = gira(984, 278, P, rib); p = [p[0] + a.vx * Math.min(f, .7), p[1] + 520 * f * f]; if (p[1] > a.giu) p[1] = a.giu; p[0] += 700 * liscio(t, 7.6, 8.8); }
        a.c.setAttribute('cx', p[0] + viaggio * (t < 2 ? 1 : 0)); a.c.setAttribute('cy', p[1]);
      });
      /* il cingolato segue il terreno, poi il pianale */
      var s = 1650 - 1020 * liscio(t, 9.2, 13.8), base = gira(994, 296, Q, giu), y = 400, g = 0;
      if (t > 10.4 || s < base[0]) {
        var r = giu * Math.PI / 180, inc = function (x) { return Math.min(400, 284 + (x - Q[0]) * Math.tan(r)); };
        var A = inc(s - 62), B = inc(s + 62); y = (A + B) / 2; g = Math.atan2(B - A, 124) * 57.3;
      }
      el.cing.setAttribute('transform', 'translate(' + (s + (t > 16 ? viaggio : 0)) + ' ' + y + ') rotate(' + g + ')');
      maglie.style.strokeDashoffset = -s;
    };
    if (d.documentElement.classList.contains('calmo')) disegna(5);
    else {
      var t = 1.7, prima = 0, giro = 0;
      var passo = function (ora) { t += Math.min(.05, (ora - (prima || ora)) / 1000); prima = ora; if (t > FINE) t = 0; disegna(t); giro = requestAnimationFrame(passo); };
      disegna(t); sc.vai = function (x) { cancelAnimationFrame(giro); disegna(x); };
      new IntersectionObserver(function (e) { cancelAnimationFrame(giro); prima = 0; if (e[0].isIntersecting) giro = requestAnimationFrame(passo); }).observe(sc);
    }
  }

  /* Ricerca per carico e portata */
  var tr = $('#trova');
  if (tr) {
    var D = JSON.parse($('#dati-r').textContent), kg = $('#kg'), quanti = 9, FR = { m: 'meccanico', i: 'idraulico', p: 'pneumatico' };
    var q = new URLSearchParams(location.search).get('c');
    $$('[name=c]', tr).forEach(function (x) { if (x.value === q) x.checked = true; });
    var vedi = function () {
      var c = tr.elements.c.value, fr = tr.elements.fr.value, ru = tr.elements.ru.value, w = +kg.value, m = {};
      $('#kg-o').textContent = punti(w) + ' kg';
      D.r.forEach(function (r) {
        var f = D.f[r[0]]; if (f.c.indexOf(c) < 0 || r[4] < w || (fr && r[6].indexOf(fr) < 0) || (ru && r[7] !== ru)) return;
        var k = r[0] + '|' + r[2] + '|' + r[3]; if (!m[k]) m[k] = { f: f, r: r, v: '' }; r[6].split('').forEach(function (z) { if (m[k].v.indexOf(z) < 0) m[k].v += z; });
        if (r[4] > m[k].r[4]) m[k].r = r;
      });
      var l = Object.keys(m).map(function (k) { return m[k]; }).sort(function (a, b) { return a.r[4] - b.r[4]; });
      $('#tr-n').textContent = l.length ? (l.length === 1 ? 'Un modello adatto' : l.length + ' modelli adatti, dal più leggero') : 'Nessun modello con questi filtri. Abbassa il peso o togli un filtro, oppure chiamaci: 055 8077551.';
      $('#tr-l').innerHTML = l.slice(0, quanti).map(function (x) {
        var r = x.r; return '<li><a href="' + x.f.u + '?v=' + r[1] + '"><img src="' + x.f.i + '" alt="" loading="lazy"><span><b>' + (r[2] || x.f.n) + '</b><span>' + x.f.n + '</span></span><span>' + r[3].replace(/^cisterna/, 'Cisterna') + (/×/.test(r[3]) ? ' m' : '') + '<small>' + (x.v ? 'freno ' + x.v.split('').map(function (z) { return FR[z]; }).join(', ') : '') + '</small></span><span class="kg"><b>' + punti(r[4]) + ' kg</b><small>portata utile</small></span></a></li>';
      }).join('');
      $('#tr-p').hidden = l.length <= quanti;
      var anche = D.f.filter(function (f, n) { return f.c.indexOf(c) >= 0 && !D.r.some(function (r) { return r[0] === n; }); });
      $('#tr-a').hidden = !anche.length; $('#tr-a ul').innerHTML = anche.map(function (f) { return '<li><a href="' + f.u + '">' + f.n + '</a></li>'; }).join('');
    };
    tr.addEventListener('input', function () { quanti = 9; vedi(); });
    tr.addEventListener('submit', function (e) { e.preventDefault(); });
    $('#tr-p').addEventListener('click', function () { var da = quanti; quanti += 12; vedi(); var a = $$('#tr-l a')[da]; if (a) a.focus(); });
    vedi();
  }

  /* Versioni della scheda tecnica */
  var va = $('.varianti');
  if (va) {
    var chiedi = $('#chiedi'), base = chiedi.getAttribute('href'), v0 = new URLSearchParams(location.search).get('v');
    var scegli = function () {
      var x = $('[name=v]:checked', va); $$('.versione').forEach(function (p) { p.hidden = p.dataset.v !== x.value; });
      chiedi.href = base + '&v=' + encodeURIComponent(x.parentNode.textContent.trim());
    };
    $$('[name=v]', va).forEach(function (x) { if (x.value === v0) x.checked = true; });
    d.documentElement.classList.add('js'); va.addEventListener('change', scegli); scegli();
  }

  /* Contatti: il rimorchio scelto arriva già scritto */
  var nomi = $('[data-nomi]');
  if (nomi) {
    var u = new URLSearchParams(location.search), n = JSON.parse(nomi.dataset.nomi)[u.get('m')], v = (u.get('v') || '').slice(0, 80);
    if (n) $('#modello').value = u.get('m') === 'accessori' ? '' : n + (v ? ', ' + v.toLowerCase() : '');
    if (u.get('m') === 'accessori') $('[value=Accessori]', nomi).checked = true;
  }
})();
