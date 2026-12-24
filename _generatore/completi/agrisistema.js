/* Menu, filmati, galleria, calendario, conto delle barbatelle e modulo. Nessuna animazione. */
(function () {
  var d = document, $ = function (s) { return d.querySelector(s); }, tutti = function (s, x) { return [].slice.call((x || d).querySelectorAll(s)); };
  var apri = $('.apri');
  function menu(si) { d.body.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(!d.body.classList.contains('menu-aperto')); };
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && d.body.classList.contains('menu-aperto')) { menu(false); apri.focus(); } });

  /* sopra il filmato di apertura la testata è trasparente e scorre via con la pagina; dopo torna bianca e resta fissa */
  if (d.body.classList.contains('sopra')) {
    var testata = function () { d.body.classList.toggle('giu', window.scrollY > 160); };
    window.addEventListener('scroll', testata, { passive: true }); testata();
  }

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  if ('IntersectionObserver' in window && !d.documentElement.classList.contains('calmo')) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '120px' });
    tutti('video[data-auto]').forEach(function (v) { o.observe(v); });
  }

  /* filmati dell'azienda: YouTube si carica solo dopo il clic */
  tutti('.film').forEach(function (a) {
    a.addEventListener('click', function (e) {
      e.preventDefault(); if (a.querySelector('iframe')) return;
      var f = d.createElement('iframe'); f.src = 'https://www.youtube-nocookie.com/embed/' + a.dataset.yt + '?autoplay=1&rel=0'; f.title = a.textContent.trim();
      f.allow = 'autoplay; encrypted-media; picture-in-picture; fullscreen'; f.referrerPolicy = 'strict-origin-when-cross-origin'; a.appendChild(f); f.focus();
    });
  });

  var foto = tutti('.galleria button'), dia = $('dialog');
  if (foto.length && dia && dia.showModal) {
    var i = 0, im = dia.querySelector('img');
    var vai = function (n) { i = (n + foto.length) % foto.length; var s = foto[i].querySelector('img'); im.src = s.src; im.alt = s.alt; };
    foto.forEach(function (b, n) { b.onclick = function () { vai(n); dia.showModal(); }; });
    dia.querySelector('.x').onclick = function () { dia.close(); };
    dia.querySelector('.prima').onclick = function () { vai(i - 1); }; dia.querySelector('.dopo').onclick = function () { vai(i + 1); };
    dia.addEventListener('keydown', function (e) { if (e.key === 'ArrowLeft') vai(i - 1); if (e.key === 'ArrowRight') vai(i + 1); });
    dia.addEventListener('click', function (e) { if (e.target === dia) dia.close(); });
  }

  var me = $('#mese');
  if (me) {
    var bb = tutti('.mesi button'), ll = tutti('.lavori li');
    var mostra = function (m) {
      bb.forEach(function (b, n) { b.setAttribute('aria-pressed', n + 1 === m); });
      ll.forEach(function (l) { l.hidden = (' ' + l.dataset.m + ' ').indexOf(' ' + m + ' ') < 0; });
      me.textContent = bb[m - 1].dataset.n;
    };
    bb.forEach(function (b, n) { b.onclick = function () { mostra(n + 1); }; });
    mostra(new Date().getMonth() + 1);
  }

  /* conto delle barbatelle: superficie e distanze danno il numero di viti e i chilometri di filare */
  var c = $('#conto');
  if (c) {
    var it = function (n, k) { return n.toLocaleString('it-IT', { minimumFractionDigits: k || 0, maximumFractionDigits: k || 0, useGrouping: 'always' }); };
    var conta = function () {
      var ha = +c.ha.value, f = +c.file.value, p = +c.fila.value;
      $('#o-ha').textContent = it(ha, 1) + (ha === 1 ? ' ettaro' : ' ettari'); $('#o-file').textContent = it(f, 2) + ' m'; $('#o-fila').textContent = it(p, 2) + ' m';
      $('#e-viti').textContent = it(Math.round(ha * 10000 / (f * p) / 10) * 10); $('#e-metri').textContent = it(Math.round(ha * 10 / f * 10) / 10, 1) + ' km';
    };
    c.addEventListener('input', conta);
    c.addEventListener('submit', function (e) { e.preventDefault(); });
    conta();
  }

  var r = $('#richiesta');
  if (r) {
    var q = new URLSearchParams(location.search).get('lavoro'); if (q) tutti('option', r).forEach(function (x) { if (x.dataset.s === q) x.selected = true; });
    r.addEventListener('submit', function (e) {
      e.preventDefault(); var primo;
      tutti('[required]', r).forEach(function (x) {
        var ok = x.value.trim() && x.checkValidity(), m = d.getElementById(x.id + '-e');
        x.setAttribute('aria-invalid', !ok); m.textContent = ok ? '' : x.dataset.err; if (!ok && !primo) primo = x;
      });
      if (primo) { primo.focus(); return; }
      var t = tutti('input,select,textarea', r).filter(function (x) { return x.value.trim(); }).map(function (x) { return x.dataset.n + ': ' + x.value.trim(); }).join('\n');
      location.href = 'mailto:info@agrisistema.it?subject=' + encodeURIComponent('Richiesta dal sito: ' + r.lavoro.value) + '&body=' + encodeURIComponent(t);
      $('#fatto').textContent = 'Si è aperto un messaggio nel vostro programma di posta. Rileggetelo e inviatelo. Se non si apre, scrivete a info@agrisistema.it o chiamate lo 0578 707842.';
    });
  }
})();
