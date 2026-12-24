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
  var S = window.SITO, $ = S.$, $$ = S.$$, calmo = document.documentElement.classList.contains('calmo') || matchMedia('(prefers-reduced-motion:reduce)').matches;

  /* Esagono visto di lato: quali facce si vedono e quanto sono in luce, per un dato angolo */
  function facce(g, r, cy, a) {
    var n = 0, rr = g.children;
    for (var k = 0; k < 6; k++) {
      var p = a + k * Math.PI / 3, m = p + Math.PI / 6; if (Math.sin(m) <= 0.001) continue;
      var y1 = cy - r * Math.cos(p), y2 = cy - r * Math.cos(p + Math.PI / 3), q = rr[n++]; if (!q) break;
      var top = Math.min(y1, y2), alto = Math.abs(y2 - y1), l = Math.round(58 + 34 * Math.max(0, Math.cos(m - 1.05)));
      q.setAttribute('y', top.toFixed(1)); q.setAttribute('height', Math.max(0, alto).toFixed(1)); q.setAttribute('fill', 'hsl(210 9% ' + l + '%)');
    }
    for (; n < rr.length; n++) rr[n].setAttribute('height', 0);
  }
  var B = $('.bull');
  if (B) {
    var dado = $('#dado', B), ff = $('.ff', dado), giri = 3, passo = 18, fine = 0;
    var pone = function (t) { dado.setAttribute('transform', 'translate(' + (t * passo).toFixed(2) + ' 0)'); facce(ff, 124, 150, Math.PI / 6 + t * 2 * Math.PI); };
    if (calmo) pone(0); else {
      var inizio = 0, scorso = function () { pone(Math.min(4, scrollY / 260)); };
      pone(giri);
      requestAnimationFrame(function passoA(ora) {
        inizio = inizio || ora; var x = Math.min(1, (ora - inizio) / 2300), e = 1 - Math.pow(1 - x, 3);
        pone(giri * (1 - e)); if (x < 1) requestAnimationFrame(passoA); else { fine = 1; }
      });
      var attesa = 0; addEventListener('scroll', function () { if (fine && !attesa) { attesa = 1; requestAnimationFrame(function () { attesa = 0; if (scrollY < innerHeight * 1.2) scorso(); }); } }, { passive: true });
    }
  }

  /* Viti: [diametro, passo grosso, chiave ISO, chiave DIN, foro da filettare, foro passante medio] */
  var V = [[3, .5, 5.5, 5.5, 2.5, 3.4], [4, .7, 7, 7, 3.3, 4.5], [5, .8, 8, 8, 4.2, 5.5], [6, 1, 10, 10, 5, 6.6], [8, 1.25, 13, 13, 6.8, 9], [10, 1.5, 16, 17, 8.5, 11], [12, 1.75, 18, 19, 10.2, 13.5], [14, 2, 21, 22, 12, 15.5], [16, 2, 24, 24, 14, 17.5], [18, 2.5, 27, 27, 15.5, 20], [20, 2.5, 30, 30, 17.5, 22], [22, 2.5, 34, 32, 19.5, 24], [24, 3, 36, 36, 21, 26]];
  function it(n) { return String(n).replace('.', ','); }
  function vite(v, px, lung) {
    var d = v[0] * px, k = v[2] * px * 1.1, h = v[0] * .66 * px, L = lung * px, p = v[1] * px, w = k + 4, y = h, zig = '', x1 = (w - d) / 2, x2 = x1 + d, righe = '';
    for (var a = y + L * .3; a < y + L - p; a += p) righe += 'M' + x1.toFixed(1) + ' ' + (a + p * .5).toFixed(1) + 'L' + x2.toFixed(1) + ' ' + a.toFixed(1);
    return '<svg width="' + w.toFixed(1) + '" height="' + (h + L + 2).toFixed(1) + '" aria-hidden="true"><rect x="' + x1.toFixed(1) + '" y="' + y + '" width="' + d.toFixed(1) + '" height="' + L.toFixed(1) + '" fill="#8d97a1"/><path d="' + righe + '" stroke="#4b545d" stroke-width="' + Math.max(.6, p * .32).toFixed(2) + '"/><rect x="2" y="0" width="' + k.toFixed(1) + '" height="' + h.toFixed(1) + '" rx="' + (h * .14).toFixed(1) + '" fill="#262c33"/><rect x="' + (2 + k * .25).toFixed(1) + '" y="0" width="' + (k * .5).toFixed(1) + '" height="' + h.toFixed(1) + '" fill="#46505a"/></svg>';
  }
  $$('[data-vere]').forEach(function (u) { u.innerHTML = [4, 6, 8, 10, 12].map(function (d) { var v = V.filter(function (x) { return x[0] === d; })[0]; return '<li>' + vite(v, 96 / 25.4 * (innerWidth < 600 ? .8 : 1.25), 12 + d * 3) + 'M' + d + '</li>'; }).join(''); });

  var M = $('#misura');
  if (M) {
    var px = 96 / 25.4, scala = $('#scala'), diam = $('#diam'), tess = $('.tessera'), tela = $('#tela'), scelto = V[4];
    try { var sv = +localStorage.getItem('fpv-scala'); if (sv > 2 && sv < 9) { px = sv; } } catch (e) { }
    scala.value = Math.round(px * 100);
    var tara = function () { px = scala.value / 100; tess.style.width = 53.98 * px + 'px'; tess.style.height = Math.min(85.6 * px, 420) + 'px'; tess.style.borderBottomStyle = 85.6 * px > 420 ? 'dashed' : 'solid'; $('#o-scala').textContent = Math.round(px / (96 / 25.4) * 100) + '%'; };
    var disegna = function () {
      var mm = diam.value / 10, w = Math.min(tela.parentNode.clientWidth - 32, 460), d = mm * px, c = w / 2, alt = 250;
      $('#o-diam').textContent = it(mm.toFixed(1)) + ' mm';
      tela.innerHTML = '<svg width="' + w + '" height="' + alt + '" role="img" aria-label="Due linee distanti ' + it(mm.toFixed(1)) + ' millimetri"><rect x="' + (c - d / 2) + '" y="0" width="' + d + '" height="' + alt + '" fill="#fff"/><path d="M' + (c - d / 2) + ' 0V' + alt + 'M' + (c + d / 2) + ' 0V' + alt + '" stroke="#d25f00" stroke-width="2"/></svg>';
      var v = V.reduce(function (a, b) { return Math.abs(b[0] - .15 - mm) < Math.abs(a[0] - .15 - mm) ? b : a; }); scelto = v;
      $('#r-m').textContent = 'M' + v[0];
      var stacco = Math.abs(v[0] - .15 - mm) > .6;
      $('#r-n').textContent = stacco ? 'La misura cade tra due diametri: può essere una vite in pollici, da legno o autofilettante. Portala al banco.' : 'Il diametro misurato è sempre un filo più piccolo di quello nominale.';
      $('#r-dl').innerHTML = [['Chiave', v[2] === v[3] ? v[2] + ' mm' : v[2] + ' mm ISO, ' + v[3] + ' mm DIN'], ['Passo grosso', it(v[1]) + ' mm'], ['Foro da filettare', it(v[4]) + ' mm'], ['Foro passante', it(v[5]) + ' mm'], ['Dado', 'M' + v[0]], ['Rondella', 'per M' + v[0]]].map(function (r) { return '<div><dt>' + r[0] + '</dt><dd>' + r[1] + '</dd></div>'; }).join('');
    };
    scala.addEventListener('input', function () { tara(); disegna(); try { localStorage.setItem('fpv-scala', px); } catch (e) { } });
    diam.addEventListener('input', disegna); addEventListener('resize', disegna);
    $('#agg-vite').addEventListener('click', function () {
      S.aggiungi($('#v-tipo').value + ' M' + scelto[0] + ($('#v-lung').value ? ' x ' + $('#v-lung').value : ''), $('#v-mat').value, Math.max(1, Math.round(+$('#v-qta').value) || 1));
    });
    tara(); disegna();
  }

  /* Quale fissaggio */
  var F = $('#fissaggio');
  if (F) {
    var R = JSON.parse(F.dataset.regole);
    var agg = function () {
      var s = $('[name=supporto]:checked', F).value, c = $('[name=carico]:checked', F).value, r = R[s][c];
      $('#f-nome').textContent = r[0]; $('#f-come').textContent = r[1]; $('#f-att').textContent = r[2] || ''; $('#f-att').hidden = !r[2];
      var b = $('#f-agg'); b.dataset.aggiungi = r[0]; b.dataset.nota = 'per ' + $('[name=supporto]:checked', F).dataset.t + ', ' + $('[name=carico]:checked', F).dataset.t;
    };
    F.addEventListener('change', agg); agg();
  }

  /* Marche per reparto */
  var MF = $('#marche-f');
  if (MF) MF.addEventListener('change', function () {
    var v = $(':checked', MF).value, n = 0;
    $$('#marche-l li').forEach(function (l) { l.hidden = v && l.dataset.r !== v; if (!l.hidden) n++; });
    $('#marche-n').textContent = n + ' marche';
  });

  /* Riga libera nella lista */
  var L = $('#riga-libera');
  if (L) L.addEventListener('submit', function (e) {
    e.preventDefault(); var t = $('#rl-t'), q = $('#rl-q'); if (!t.value.trim()) { t.focus(); return; }
    S.aggiungi(t.value.trim(), '', Math.max(1, Math.round(+q.value) || 1)); location.reload();
  });
})();
