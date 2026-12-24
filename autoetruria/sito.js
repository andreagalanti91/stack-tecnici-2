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
  var S = window.SITO, $ = S.$, $$ = S.$$, d = document, eur = function (n) { return n.toLocaleString('it-IT', { useGrouping: 'always' }) + ' €'; };

  /* Navetta: scelta del punto di arrivo */
  $$('.navetta').forEach(function (n) {
    var giro = 0, auto = $('.auto', n);
    function scegli(primo) {
      var r = $('[name=arrivo]:checked', n), i = r.value;
      $$('.via,.pt', n).forEach(function (x) { x.classList.toggle('su', x.dataset.i === i); });
      $('.dove b', n).textContent = r.dataset.nome;
      $('.dove span', n).textContent = r.dataset.km + ' km in linea d’aria da Volterra. Li fa il nostro autista.';
      $('[data-passaggio]', n).href = 'mailto:info@autoetruria.it?subject=' + encodeURIComponent('Passaggio per Volterra') + '&body=' + encodeURIComponent('Arrivo a: ' + r.dataset.nome + '\nGiorno e ora di arrivo: \nAuto da vedere o ritirare: \nNome e telefono: ');
      cancelAnimationFrame(giro); n.classList.remove('corre');
      if (primo || matchMedia('(prefers-reduced-motion: reduce)').matches) return;
      var v = $('.via.su', n), L = v.getTotalLength(), t0 = 0; n.classList.add('corre');
      giro = requestAnimationFrame(function passo(t) {
        t0 = t0 || t; var p = Math.min((t - t0) / 1300, 1), q = v.getPointAtLength(L * (p < .5 ? 2 * p * p : 1 - Math.pow(-2 * p + 2, 2) / 2));
        auto.setAttribute('cx', q.x); auto.setAttribute('cy', q.y); if (p < 1) giro = requestAnimationFrame(passo); else n.classList.remove('corre');
      });
    }
    n.addEventListener('change', function () { scegli(); });
    $$('.pt', n).forEach(function (p) { p.addEventListener('click', function () { var r = $('[name=arrivo][value="' + p.dataset.i + '"]', n); r.checked = true; scegli(); }); });
    scegli(true);
  });

  /* Noleggio: combinazione più conveniente delle tre tariffe pubblicate */
  var gg = $('#gg');
  if (gg) {
    var T = [[30, 750, 'mese', 'mesi'], [7, 300, 'settimana', 'settimane'], [1, 50, 'giorno', 'giorni']];
    var conta = function () {
      var n = +gg.value, best = null;
      for (var m = 0; m <= Math.ceil(n / 30); m++) for (var w = 0; w <= Math.ceil(Math.max(0, n - m * 30) / 7); w++) {
        var g = Math.max(0, n - m * 30 - w * 7), c = m * 750 + w * 300 + g * 50; if (!best || c < best.c) best = { c: c, q: [m, w, g] };
      }
      $('#gg-o').textContent = n + (n === 1 ? ' giorno' : ' giorni'); $('#c-tot').textContent = eur(best.c) + ' + IVA'; $('#c-iva').textContent = eur(Math.round(best.c * 1.22)); $('#c-km').textContent = (n * 200).toLocaleString('it-IT', { useGrouping: 'always' });
      $('#c-come').textContent = 'Conviene la tariffa di ' + best.q.map(function (q, i) { return q ? q + ' ' + T[i][q === 1 ? 2 : 3] : ''; }).filter(Boolean).join(' più ') + '.';
    };
    gg.addEventListener('input', conta); conta();
  }

  /* Catalogo: filtri, ordine e confronto */
  var F = $('#filtri');
  if (F) {
    var ul = $('.cards.sel'), C = $$('.card', ul).map(function (e) { return { e: e, a: JSON.parse(e.dataset.auto) }; }), max = $('#f-p').max, scelti = [];
    var filtra = function () {
      var v = function (n) { return $$('[name=' + n + ']:checked', F).map(function (i) { return i.value; }); }, p = +$('#f-p').value, cat = v('cat'), al = v('al'), n = 0;
      $('#f-po').textContent = eur(p);
      C.forEach(function (c) {
        var a = c.a, ok = a.p <= p && (!cat.length || cat.indexOf(a.cat) >= 0) && (!al.length || al.indexOf(a.al) >= 0) && ['neo', 'q', 'au'].every(function (k) { return !F.elements[k].checked || a[k]; });
        c.e.hidden = !ok; n += ok;
      });
      var o = $('#f-o').value, s = o[0] === '-' ? -1 : 1, k = o.replace('-', '');
      C.slice().sort(function (x, y) { return s * (x.a[k] - y.a[k]) || x.a.p - y.a.p; }).forEach(function (c) { ul.appendChild(c.e); });
      $('#n-auto').textContent = n + ' auto'; $('.vuoto-r').hidden = n > 0; $('#azzera').hidden = p == max && !$$(':checked', F).filter(function (i) { return i.type === 'checkbox'; }).length;
    };
    F.addEventListener('input', filtra); F.addEventListener('submit', function (e) { e.preventDefault(); });
    $('#azzera').addEventListener('click', function () { F.reset(); filtra(); $('#f-p').focus(); });
    var barra = $('.barra'), D = $('#confronto');
    var segna = function () {
      scelti = C.filter(function (c) { return c.i.checked; });
      C.forEach(function (c) { c.i.disabled = scelti.length >= 3 && !c.i.checked; });
      barra.hidden = !scelti.length; $('#b-n').textContent = scelti.length === 1 ? '1 auto scelta, aggiungine un’altra' : scelti.length + ' auto scelte'; $('#b-vai').hidden = scelti.length < 2;
    };
    C.forEach(function (c) { var l = d.createElement('label'); l.className = 'conf'; l.innerHTML = '<input type="checkbox"><span>Confronta<span class="sr"> </span></span>'; $('.sr', l).textContent = ' ' + c.a.n + ' ' + c.a.v; c.i = $('input', l); c.e.appendChild(l); c.i.addEventListener('change', segna); });
    $('#b-via').addEventListener('click', function () { C.forEach(function (c) { c.i.checked = false; }); segna(); });
    $('#b-vai').addEventListener('click', function () {
      var A = scelti.map(function (c) { return c.a; }), min = function (k) { return Math.min.apply(0, A.map(function (a) { return a[k]; })); }, mx = Math.max.apply(0, A.map(function (a) { return a.a; }));
      var R = [['Prezzo', function (a) { return eur(a.p); }, function (a) { return a.p === min('p'); }], ['Anno', function (a) { return a.a; }, function (a) { return a.a === mx; }], ['Chilometri', function (a) { return a.k ? a.k.toLocaleString('it-IT', { useGrouping: 'always' }) : 'Km zero'; }, function (a) { return a.k === min('k'); }], ['Alimentazione', function (a) { return a.al; }], ['Cilindrata', function (a) { return a.cc ? a.cc + ' cm³' : 'Motore elettrico'; }], ['Cambio', function (a) { return a.c; }], ['Trazione 4x4', function (a) { return a.q ? 'Sì' : 'No'; }], ['Neopatentati', function (a) { return a.neo ? 'Sì' : 'Da verificare'; }], ['Colore', function (a) { return a.cl; }], ['Garanzia', function (a) { return a.g; }]];
      $('#cf-b').innerHTML = '<table class="tab"><thead><tr><td></td>' + A.map(function (a) { return '<th scope="col"><a href="' + a.u + '/">' + a.n + '</a></th>'; }).join('') + '</tr></thead><tbody>' + R.map(function (r) { return '<tr><th scope="row">' + r[0] + '</th>' + A.map(function (a) { return '<td' + (r[2] && r[2](a) ? ' class="ok"' : '') + '>' + r[1](a) + '</td>'; }).join('') + '</tr>'; }).join('') + '</tbody></table>';
      D.showModal();
    });
    $('.x', D).addEventListener('click', function () { D.close(); }); D.addEventListener('click', function (e) { if (e.target === D) D.close(); });
    filtra();
  }

  /* Dalla scheda di un'auto al modulo già compilato */
  var N = $('[data-nomi]'), q = new URLSearchParams(location.search).get('auto');
  if (N && q) { var nomi = JSON.parse(N.dataset.nomi); if (nomi[q]) $('#auto', N).value = nomi[q]; }
})();
