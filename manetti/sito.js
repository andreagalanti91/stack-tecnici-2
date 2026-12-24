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
  var $ = SITO.$, $$ = SITO.$$, d = document, CH = 'manetti-campioni', nf = function (n) { return String(Math.round(n * 10) / 10).replace('.', ','); };
  function leggi() { try { var v = JSON.parse(localStorage.getItem(CH)); return Array.isArray(v) ? v : []; } catch (e) { return []; } }
  function scrivi(v) { try { localStorage.setItem(CH, JSON.stringify(v)); } catch (e) { /* senza memoria la lista vale solo per questa pagina */ } lista = v; aggiorna(); }
  var lista = leggi();

  /* Lista campioni: resta nel browser di chi sceglie */
  function aggiorna() {
    var c = $('.conta'); if (c) { $('b', c).textContent = lista.length; c.classList.toggle('pieno', lista.length > 0); c.setAttribute('aria-label', 'Lista campioni: ' + lista.length + (lista.length === 1 ? ' modello' : ' modelli')); }
    $$('.piu').forEach(function (b) { var si = lista.indexOf(b.dataset.sigla) >= 0; b.setAttribute('aria-pressed', si); b.textContent = si ? 'Nella lista campioni' : 'Aggiungi ai campioni'; });
    var s = $('#scelti'); if (s) {
      $$('li', s).forEach(function (li) { li.hidden = lista.indexOf(li.dataset.sigla) < 0; });
      s.hidden = !lista.length; $('#vuota').hidden = lista.length > 0; $('#modelli').value = lista.join(', ');
    }
  }
  d.addEventListener('click', function (e) {
    var b = e.target.closest('.piu,[data-togli]'); if (!b) return;
    var s = b.dataset.sigla || b.dataset.togli, i = lista.indexOf(s), v = lista.slice(); if (i < 0) v.push(s); else v.splice(i, 1); scrivi(v);
    if (b.dataset.togli) { var h = $('#titolo-lista'); if (h) h.focus(); }
  });
  addEventListener('storage', function (e) { if (e.key === CH) { lista = leggi(); aggiorna(); } });
  aggiorna();

  /* Filtri del catalogo */
  var f = $('#filtri');
  if (f) {
    var voci = $$('#modelli-lista>li'), scelto = { fam: '', tal: '', dur: '' };
    var q = new URLSearchParams(location.search).get('famiglia');
    var filtra = function () {
      var n = 0;
      voci.forEach(function (v) {
        var t = +v.dataset.tal, ok = (!scelto.fam || v.dataset.fam === scelto.fam) && (!scelto.dur || v.dataset.dur.indexOf(scelto.dur) >= 0) &&
          (!scelto.tal || (scelto.tal === 'basso' ? t <= 5 : scelto.tal === 'medio' ? t > 5 && t <= 8 : t > 8));
        v.hidden = !ok; if (ok) n++;
      });
      $('#quanti').textContent = n === 1 ? '1 modello' : n ? n + ' modelli' : 'Nessun modello con queste caratteristiche. Possiamo realizzare uno stampo su misura: scrivici.';
      $$('button', f).forEach(function (b) { b.setAttribute('aria-pressed', scelto[b.dataset.k] === b.dataset.v); });
    };
    f.addEventListener('click', function (e) { var b = e.target.closest('button'); if (b) { scelto[b.dataset.k] = b.dataset.v; filtra(); } });
    if (q && $('[data-k=fam][data-v="' + CSS.escape(q) + '"]', f)) scelto.fam = q;
    filtra();
  }

  /* Spessore Zahogel in pianta: ridisegna la sezione */
  var p = $('.pianta');
  if (p) p.addEventListener('click', function (e) {
    var b = e.target.closest('button'); if (!b) return; var mm = +b.dataset.mm, t = +p.dataset.tal, B = 34;
    $$('button', p).forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
    $('#corpo').setAttribute('d', 'M10 ' + (B - t) + 'Q40 ' + (B - t) + ' 75 ' + (B - (t + mm) / 2) + 'T190 ' + (B - mm) + 'H278Q282 ' + (B - mm) + ' 282 ' + (B - mm / 2) + 'T278 ' + B + 'H12Q8 ' + B + ' 8 ' + (B - t / 2) + 'T10 ' + (B - t) + 'z');
    $('#gel').setAttribute('y', B - mm); $('#gel').setAttribute('height', mm); $('#v-pianta').textContent = nf(mm) + ' mm';
  });

  /* Cambratura: la curva cambia con tacco e plateau, la lunghezza del sottopiede resta la stessa */
  var c = $('#camb');
  if (c) {
    var EN = SITO.en, TX = EN ? { basso: ['Moulded insole', 'With a low heel the curve is gentle: thickness and material do most of the work.'], alto: ['Insole with glued or riveted reinforcement', 'With high heels the shank carries the load: a reinforcement is glued or riveted at the heel.'], pl: ['Insole with perforated reinforcement', 'With a platform the reinforcement is perforated.'], mm: ' mm' }
      : { basso: ['Sottopiede cambrato', 'Con un tacco basso la curva è dolce: contano soprattutto spessore e materiale.'], alto: ['Con rinforzo incollato o rivettato', 'Con i tacchi alti il peso si scarica sull’arco: nel tallone serve un rinforzo, incollato o rivettato.'], pl: ['Con rinforzo forato', 'Per le calzature con plateau il rinforzo è forato.'], mm: ' mm' };
    var ora = null, giro = 0, disegna = function (h, pl) {
      var FX = 470, FY = 330, S = 1.45, base = FY - pl * S, dis = Math.max(0, h - pl) * S;           /* pianta appoggiata: da FX a destra */
      var L = 118 * S, dx = L, len, k, P = [];
      for (k = 0; k < 24; k++) { len = lun(dx, dis); dx = Math.max(20, dx - (len - L) * .8); }
      function lun(x, y) { var n = 24, tot = 0, a = [0, 0]; for (var i = 1; i <= n; i++) { var b = bez(i / n, x, y); tot += Math.hypot(b[0] - a[0], b[1] - a[1]); a = b; } return tot; }
      function bez(t, x, y) { var u = 1 - t; return [3 * u * u * t * x * .42 + 3 * u * t * t * x * .62 + t * t * t * x, 3 * u * t * t * y * .92 + t * t * t * y]; }
      var hx = FX - dx, hy = base - dis, inc = Math.min(.34, dis / 620), tx = hx - 78 * Math.cos(inc), ty = hy - 78 * Math.sin(inc);
      var linea = 'M' + (FX + 128) + ' ' + (base - 7) + 'Q' + (FX + 80) + ' ' + base + ' ' + FX + ' ' + base + 'C' + (FX - dx * .42) + ' ' + base + ' ' + (FX - dx * .62) + ' ' + (base - dis * .92) + ' ' + hx + ' ' + hy + 'Q' + (hx - 30) + ' ' + (hy - 5) + ' ' + tx + ' ' + ty;
      $('#c-sol').setAttribute('d', linea);
      $('#c-rin').setAttribute('d', 'M' + (FX - dx * .12) + ' ' + base + 'C' + (FX - dx * .46) + ' ' + (base - dis * .04) + ' ' + (FX - dx * .64) + ' ' + (base - dis * .94) + ' ' + hx + ' ' + hy + 'L' + (hx - 34) + ' ' + (hy - 6));
      $('#c-rin').style.opacity = h - pl >= 60 || pl > 0 ? 1 : 0; $('#c-rin').setAttribute('stroke-dasharray', pl > 0 ? '9 5' : 'none');
      var w = Math.max(13, 62 - (h - 20) * .5);
      $('#c-tac').setAttribute('d', h < 4 ? '' : 'M' + tx + ' ' + (ty + 5) + 'L' + (hx + 2) + ' ' + (hy + 5) + 'Q' + (tx + w + 6) + ' ' + (hy + (FY - hy) * .35) + ' ' + (tx + w + 6) + ' ' + FY + 'H' + (tx + 8) + 'z');
      $('#c-pla').setAttribute('d', pl < 1 ? '' : 'M' + (FX - 10) + ' ' + (base + 5) + 'H' + (FX + 90) + 'Q' + (FX + 126) + ' ' + (base + 3) + ' ' + (FX + 124) + ' ' + (base + 2) + 'Q' + (FX + 118) + ' ' + FY + ' ' + (FX + 84) + ' ' + FY + 'H' + (FX + 4) + 'z');
    };
    var leggiC = function () {
      var h = +$('#tacco').value, pl = +$('#plateau').value, t = pl > 0 ? TX.pl : h >= 60 ? TX.alto : TX.basso;
      $('#o-tacco').textContent = h + TX.mm; $('#o-plateau').textContent = pl + TX.mm; $('#c-dis').textContent = Math.max(0, h - pl) + TX.mm;
      $('#c-tit').textContent = t[0]; $('#c-txt').textContent = t[1]; return [h, pl];
    };
    var vai = function (a, b) {
      cancelAnimationFrame(giro); var da = ora || [a, b], t0 = 0; if (matchMedia('(prefers-reduced-motion: reduce)').matches) { ora = [a, b]; return disegna(a, b); }
      giro = requestAnimationFrame(function passo(t) { t0 = t0 || t; var k = Math.min(1, (t - t0) / 1400), e = 1 - Math.pow(1 - k, 4); ora = [da[0] + (a - da[0]) * e, da[1] + (b - da[1]) * e]; disegna(ora[0], ora[1]); if (k < 1) giro = requestAnimationFrame(passo); });
    };
    c.addEventListener('submit', function (e) { e.preventDefault(); });
    c.addEventListener('input', function () { cancelAnimationFrame(giro); var v = leggiC(); ora = v; disegna(v[0], v[1]); });
    var v0 = leggiC(); disegna(v0[0], v0[1]);
    if ('IntersectionObserver' in window) { var os = new IntersectionObserver(function (es) { if (es[0].isIntersecting) { os.disconnect(); ora = [15, 0]; vai(v0[0], v0[1]); } }, { threshold: .5 }); os.observe($('#c-svg')); }
  }
})();
