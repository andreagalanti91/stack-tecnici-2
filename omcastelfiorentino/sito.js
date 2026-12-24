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
  var S = window.SITO, $ = S.$, $$ = S.$$, nf = function (v, d) { return v.toLocaleString(S.lang || 'it-IT', { maximumFractionDigits: d || 0 }); };

  /* Calandra: la lamiera entra piatta fra i tre rulli ed esce curva. Il disegno segue diametro e spessore scelti. */
  var c = $('.calandra');
  if (c) {
    var L = $('#cal-lam'), rulli = $$('.cal-r', c), D = $('#c-d'), sp = $('#c-s'), la = $('#c-l'), fase = 0, vai = !matchMedia('(prefers-reduced-motion: reduce)').matches, visto = false, prima = 0;
    var DENS = { ac: 7850, inox: 7930 };
    var disegna = function (f) {
      /* f da 0 a 1: quanta lamiera è già curva. Scala: il diametro più grande riempie il disegno. */
      var R = 62 + (+D.value - 300) / 2700 * 96, w = 4 + +sp.value * .55, x0 = 330, y0 = 292, giro = f * Math.PI * 2 * .985, tot = 2 * Math.PI * R, resta = (1 - f) * tot, p = [];
      if (resta > 1) p.push('M' + (x0 - resta).toFixed(1) + ' ' + y0 + 'L' + x0 + ' ' + y0); else p.push('M' + x0 + ' ' + y0);
      for (var i = 1; i <= 80; i++) { var a = giro * i / 80; p.push('L' + (x0 + R * Math.sin(a)).toFixed(1) + ' ' + (y0 - R + R * Math.cos(a)).toFixed(1)); }
      L.setAttribute('d', p.join('')); L.setAttribute('stroke-width', w.toFixed(1));
      var r = 22, g = r + w / 2;
      [[x0, y0 - g], [x0 - 46, y0 + g], [x0 + 40, y0 + g - Math.min(16, 900 / R)]].forEach(function (q, k) { rulli[k].setAttribute('transform', 'translate(' + q[0] + ' ' + q[1].toFixed(1) + ') rotate(' + (k ? 1 : -1) * (fase * 360).toFixed(0) + ')'); });
    };
    var conta = function () {
      var d = +D.value, s = +sp.value, l = +la.value, m = $('[name=c-m]:checked', c).value, sv = Math.PI * (d - s), kg = sv / 1000 * l / 1000 * s / 1000 * DENS[m], n = Math.ceil(sv / 6000);
      $('#c-d-o').textContent = nf(d) + ' mm'; $('#c-s-o').textContent = s + ' mm'; $('#c-l-o').textContent = nf(l) + ' mm';
      $('#e-sv').textContent = nf(sv) + ' mm'; $('#e-kg').textContent = nf(kg) + ' kg'; $('#e-n').textContent = n;
      var v = $('.verd', c); v.className = 'verd ok';
      $('b', v).textContent = n === 1 ? 'Si fa con una lamiera sola' : 'Si fa con ' + n + ' lamiere unite';
      $('span', v).textContent = (n === 1 ? 'Lo sviluppo sta nei 6 metri: una sola saldatura per chiudere il giro.' : 'Lo sviluppo supera i 6 metri della lamiera: si calandrano ' + n + ' settori e si saldano fra loro.') + ' Il diametro minimo per questo spessore lo verifichiamo noi.';
      if (!vai) disegna(1);
    };
    [D, sp, la].forEach(function (i) { i.addEventListener('input', conta); });
    $$('[name=c-m]', c).forEach(function (i) { i.addEventListener('change', conta); });
    conta(); disegna(vai ? .35 : 1);
    if (vai) {
      new IntersectionObserver(function (e) { visto = e[0].isIntersecting; if (visto) { prima = 0; requestAnimationFrame(giro); } }).observe(c);
      var giro = function (t) {
        if (!visto) return; if (prima) fase += Math.min(60, t - prima) / 7000; prima = t; if (fase >= 1) fase = 0;
        var f = fase < .72 ? fase / .72 : 1; disegna(f < 1 ? 1 - Math.pow(1 - f, 1.6) : 1); requestAnimationFrame(giro);
      };
    }
  }

  /* Ci sta in officina? Confronta le misure con i limiti delle macchine. */
  var o = $('#sta');
  if (o) {
    var dati = JSON.parse(o.dataset.limiti), sel = $$('[name=lav]', o), box = $('#sta-campi'), esito = $('.verd', o);
    var prova = function () {
      var k = $('[name=lav]:checked', o).value, l = dati[k], no = [], vuoti = 0;
      $$('input', box).forEach(function (i, n) { var v = parseFloat(i.value.replace(',', '.')), q = l.c[n]; if (!(v > 0)) { vuoti++; return; } if (v > q[2]) no.push(q[0].toLowerCase() + ' fino a ' + nf(q[2]) + ' ' + q[1]); });
      esito.className = 'verd' + (!vuoti && !no.length ? ' ok' : '');
      $('b', esito).textContent = no.length ? 'Fuori dalle nostre macchine' : vuoti ? 'Scrivi le misure del pezzo' : 'Sì, ci sta';
      $('span', esito).textContent = no.length ? 'Qui lavoriamo ' + no.join(', ') + '. Mandaci comunque il disegno: si può valutare di dividerlo o di passare da un partner.' : vuoti ? 'Le confrontiamo con i limiti delle macchine in officina.' : l.ok;
    };
    var campi = function () {
      var l = dati[$('[name=lav]:checked', o).value];
      box.innerHTML = l.c.map(function (q, n) { return '<div class="campo"><label for="st' + n + '">' + q[0] + ' <small>(' + q[1] + ', massimo ' + nf(q[2]) + ')</small></label><input id="st' + n + '" inputmode="decimal" autocomplete="off"></div>'; }).join('');
      $$('input', box).forEach(function (i) { i.addEventListener('input', prova); }); prova();
    };
    sel.forEach(function (r) { r.addEventListener('change', campi); }); campi();
  }

  /* Peso di una lamiera */
  var p = $('#peso');
  if (p) {
    var pesa = function () {
      var v = ['p-a', 'p-b', 'p-s', 'p-n'].map(function (i) { return parseFloat($('#' + i).value.replace(',', '.')) || 0; }), d = +$('[name=p-m]:checked', p).value, kg = v[0] * v[1] * v[2] / 1e9 * d;
      $('#p-1').textContent = nf(kg, kg < 100 ? 1 : 0) + ' kg'; $('#p-t').textContent = nf(kg * v[3], kg * v[3] < 100 ? 1 : 0) + ' kg'; $('#p-mq').textContent = nf(v[2] / 1000 * d, 1) + ' kg';
    };
    $$('input', p).forEach(function (i) { i.addEventListener('input', pesa); i.addEventListener('change', pesa); }); pesa();
  }
})();
