/* Menu, filmati, galleria, calendario, conto delle barbatelle e modulo.
   Una sola animazione, in home e nella pagina del trapianto: la trapiantatrice che pianta le file nel conto delle barbatelle. */
(function () {
  var d = document, $ = function (s) { return d.querySelector(s); }, tutti = function (s, x) { return [].slice.call((x || d).querySelectorAll(s)); };
  var apri = $('.apri');
  function menu(si) { d.body.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(!d.body.classList.contains('menu-aperto')); };
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && d.body.classList.contains('menu-aperto')) { menu(false); apri.focus(); } });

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

  /* Conto delle barbatelle. Il disegno mostra il campo dall'alto, 12 x 8 metri: la trapiantatrice percorre le file
     e lascia le viti alla distanza scelta. Gira solo quando si vede; sui dispositivi vecchi resta il campo finito. */
  var c = $('#conto');
  if (c) {
    var it = function (n, k) { return n.toLocaleString('it-IT', { minimumFractionDigits: k || 0, maximumFractionDigits: k || 0, useGrouping: 'always' }); };
    var K = 50, H = 400, fermo = d.documentElement.classList.contains('calmo') || !('IntersectionObserver' in window), piante = $('#piante'), linee = $('#linee'), mezzo = $('#mezzo'), guida = $('#guida');
    var file = [], viti = [], t0 = 0, giro = 0, attesa = 0, visto = false, PASSO = 2100, GIRA = 500, SOSTA = 4500;
    var crea = function (tag, a, su) { var x = d.createElementNS('http://www.w3.org/2000/svg', tag); for (var k in a) x.setAttribute(k, a[k]); su.appendChild(x); return x; };
    var finito = function () { mezzo.style.display = guida.style.display = 'none'; viti.forEach(function (v) { v.o.style.display = ''; }); file.forEach(function (f) { f.l.setAttribute('y1', 0); f.l.setAttribute('y2', H); }); };
    var passo = function (t) {
      if (!visto) { giro = 0; return; }
      if (!t0) t0 = t;
      var tot = file.length * (PASSO + GIRA), q = t - t0;
      if (q > tot + SOSTA) { t0 = t; q = 0; }
      if (q >= tot) finito();
      else {
        var n = Math.floor(q / (PASSO + GIRA)), z = Math.min(1, (q - n * (PASSO + GIRA)) / PASSO), giu = n % 2 === 0, y = giu ? -70 + z * (H + 140) : H + 70 - z * (H + 140), f = file[n];
        mezzo.style.display = guida.style.display = '';
        mezzo.setAttribute('transform', 'translate(' + f.x + ' ' + y + ')' + (giu ? '' : ' rotate(180)'));
        guida.setAttribute('x1', f.x); guida.setAttribute('x2', f.x);
        file.forEach(function (g, i) { var su = i < n ? [0, H] : i > n ? [0, 0] : giu ? [0, Math.max(0, Math.min(H, y - 44))] : [Math.max(0, Math.min(H, y + 44)), H]; g.l.setAttribute('y1', su[0]); g.l.setAttribute('y2', su[1]); });
        viti.forEach(function (v) { v.o.style.display = v.n < n || (v.n === n && (giu ? v.y < y - 44 : v.y > y + 44)) ? '' : 'none'; });
      }
      giro = requestAnimationFrame(passo);
    };
    var parti = function () { if (!fermo && visto && !giro) { t0 = 0; giro = requestAnimationFrame(passo); } };
    var conta = function () {
      var ha = +c.ha.value, f = +c.file.value, p = +c.fila.value, x, y, i = 0;
      $('#o-ha').textContent = it(ha, 1) + (ha === 1 ? ' ettaro' : ' ettari'); $('#o-file').textContent = it(f, 2) + ' m'; $('#o-fila').textContent = it(p, 2) + ' m';
      $('#e-viti').textContent = it(Math.round(ha * 10000 / (f * p) / 10) * 10); $('#e-metri').textContent = it(Math.round(ha * 10 / f * 10) / 10, 1) + ' km';
      piante.textContent = linee.textContent = ''; file = []; viti = [];
      for (x = f / 2; x < 11.99; x += f, i++) {
        file.push({ x: x * K, l: crea('line', { x1: x * K, x2: x * K, y1: 0, y2: H }, linee) });
        for (y = p / 2; y < 8; y += p) viti.push({ n: i, y: y * K, o: crea('circle', { cx: x * K, cy: y * K, r: 9 }, piante) });
      }
      /* le due misure, tra le prime due file e tra le prime due viti */
      var x1 = f / 2 * K, y1 = p / 2 * K, y2 = Math.ceil(4 / p) * p * K + y1;
      $('#q-file').setAttribute('d', 'M' + x1 + ' ' + (y2 + p * K / 2) + 'h' + f * K); $('#t-file').setAttribute('x', x1 + f * K / 2); $('#t-file').setAttribute('y', y2 + p * K / 2 - 9); $('#t-file').textContent = it(f, 2) + ' m';
      $('#q-fila').setAttribute('d', 'M' + (x1 + 18) + ' ' + y1 + 'v' + p * K); $('#t-fila').setAttribute('x', x1 + 28); $('#t-fila').setAttribute('y', y1 + p * K / 2 + 7); $('#t-fila').textContent = it(p, 2) + ' m';
      finito();
    };
    c.addEventListener('input', function () { cancelAnimationFrame(giro); giro = 0; conta(); clearTimeout(attesa); attesa = setTimeout(parti, 900); });
    c.addEventListener('submit', function (e) { e.preventDefault(); });
    conta();
    if (!fermo) new IntersectionObserver(function (l) { visto = l[0].isIntersecting; if (visto) parti(); }, { threshold: .35 }).observe($('.pianta'));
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
