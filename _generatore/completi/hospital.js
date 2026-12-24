/* Menu, filmati, indice dei servizi, indice delle garanzie, filtro delle posizioni, modulo. */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto'), calmo = d.documentElement.classList.contains('calmo');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !calmo) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  /* indice dei servizi: passando su un nome cambia il filmato accanto */
  var nomi = [].slice.call(d.querySelectorAll('.indice a')), quadri = [].slice.call(d.querySelectorAll('.quadri > *')), scelto = 0;
  function mostra(n) {
    if (n === scelto) return;
    [scelto, n].forEach(function (i) { nomi[i].classList.toggle('su', i === n); quadri[i].classList.toggle('su', i === n); });
    if (quadri[scelto].pause) quadri[scelto].pause();
    scelto = n;
    if (quadri[n].play && !calmo) { var p = quadri[n].play(); if (p) p.catch(function () {}); }
  }
  nomi.forEach(function (x, i) { x.addEventListener('mouseenter', function () { mostra(i); }); x.addEventListener('focus', function () { mostra(i); }); });

  /* indice delle garanzie: segna la sezione che si sta leggendo */
  var voci = [].slice.call(d.querySelectorAll('.lato a'));
  if (voci.length && 'IntersectionObserver' in window) {
    var s = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) voci.forEach(function (v) { v.classList.toggle('qui', v.hash === '#' + x.target.id); }); }); }, { rootMargin: '-20% 0px -70% 0px' });
    voci.forEach(function (v) { var t = d.querySelector(v.hash); if (t) s.observe(t); });
  }

  var z = d.getElementById('zona');
  if (z) {
    var righe = [].slice.call(d.querySelectorAll('.posti li')), conto = d.getElementById('conto');
    z.onchange = function () { var n = 0; righe.forEach(function (r) { var ok = !z.value || r.dataset.ruolo === z.value; r.hidden = !ok; n += ok; }); conto.textContent = n === 1 ? '1 posizione' : n + ' posizioni'; };
  }

  var m = d.getElementById('modulo');
  if (m) m.addEventListener('submit', function (e) {
    e.preventDefault();
    var v = m.elements, t = 'Nome: ' + v.nome.value + '\nStruttura o azienda: ' + v.ente.value + '\nTelefono: ' + v.telefono.value + '\n\n' + v.testo.value;
    location.href = 'mailto:info@hcspa.it?subject=' + encodeURIComponent(v.tema.value) + '&body=' + encodeURIComponent(t);
    d.getElementById('esito').textContent = 'Abbiamo aperto il messaggio nel tuo programma di posta. Se non si è aperto, scrivi a info@hcspa.it.';
  });
})();
/* dalla pagina di un servizio il modulo si apre sull'argomento giusto */
(function () {
  var s = new URLSearchParams(location.search).get('tema'), m = document.getElementById('modulo');
  if (s && m) [].forEach.call(m.elements.tema.options, function (o) { if (o.dataset.s === s) o.selected = true; });
})();
