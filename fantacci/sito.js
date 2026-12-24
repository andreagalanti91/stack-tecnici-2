/* Menu, testata, filmati e modulo. Nessuna animazione. */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !d.documentElement.classList.contains('calmo')) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  /* YouTube si carica solo dopo il clic */
  d.querySelectorAll('[data-yt]').forEach(function (t) {
    t.onclick = function () {
      var c = d.createElement('div'), f = d.createElement('iframe');
      c.className = 'yt'; f.src = 'https://www.youtube-nocookie.com/embed/' + t.dataset.yt + '?autoplay=1&rel=0'; f.allow = 'autoplay; fullscreen'; f.allowFullscreen = true; f.title = t.getAttribute('aria-label');
      c.appendChild(f); t.replaceWith(c); f.focus();
    };
  });

  /* scesi sotto l'apertura, la testata resta in alto */
  var primo = d.querySelector('.foto .testa');
  if (primo) { var guarda = function () { b.classList.toggle('giu', scrollY > 420); }; addEventListener('scroll', guarda, { passive: true }); guarda(); }

  var m = d.getElementById('scrivi');
  if (!m) return;
  var tema = new URLSearchParams(location.search).get('tema');
  if (tema) { if (![].some.call(m.tema.options, function (x) { return x.value === tema; })) m.tema.add(new Option(tema, tema), 0); m.tema.value = tema; }
  m.addEventListener('submit', function (e) {
    e.preventDefault();
    var t = m.testo.value + '\n\n' + [m.nome.value, m.azienda.value, m.email.value, m.tel.value].filter(Boolean).join('\n');
    location.href = 'mailto:fantacci@fantacci.it?subject=' + encodeURIComponent(m.tema.value) + '&body=' + encodeURIComponent(t);
  });
})();
