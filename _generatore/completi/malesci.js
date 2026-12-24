/* Menu, barra in alto, filmati, archivio da scorrere, immagini da ingrandire, indice di pagina. */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto'), chiudi = tutto.querySelector('.chiudi');
  var fermo = d.documentElement.classList.contains('calmo');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); (si ? chiudi : apri).focus(); }
  apri.onclick = function () { menu(true); };
  chiudi.onclick = function () { menu(false); };
  tutto.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') { menu(false); return; }
    if (e.key !== 'Tab') return;
    var f = tutto.querySelectorAll('a,button'), primo = f[0], ultimo = f[f.length - 1];
    if (e.shiftKey && d.activeElement === primo) { e.preventDefault(); ultimo.focus(); }
    else if (!e.shiftKey && d.activeElement === ultimo) { e.preventDefault(); primo.focus(); }
  });

  /* i filmati muti girano solo quando sono sullo schermo; sui dispositivi vecchi resta la foto */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !fermo) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  if (!('IntersectionObserver' in window)) return;

  /* home: superata l'apertura la barra diventa bianca */
  var cinema = d.querySelector('.cinema');
  if (cinema) {
    var barra = cinema.querySelector('.testa');
    new IntersectionObserver(function (l) { barra.classList.toggle('piena', !l[0].isIntersecting); }, { rootMargin: '-80px 0px 0px' }).observe(cinema);
  }

  /* archivio da scorrere: le frecce spostano di quasi una schermata */
  var striscia = d.querySelector('.striscia'), frecce = d.querySelector('.frecce');
  if (striscia && frecce) {
    var f = frecce.querySelectorAll('button');
    var stato = function () { f[0].disabled = striscia.scrollLeft < 8; f[1].disabled = striscia.scrollLeft + striscia.clientWidth > striscia.scrollWidth - 8; };
    [-1, 1].forEach(function (verso, i) { f[i].onclick = function () { striscia.scrollBy({ left: verso * striscia.clientWidth * .75, behavior: fermo ? 'auto' : 'smooth' }); }; });
    striscia.addEventListener('scroll', stato, { passive: true }); addEventListener('load', stato); addEventListener('resize', stato);
    frecce.hidden = false; stato();
  }

  /* immagini d'archivio a tutto schermo: Esc o Chiudi per tornare */
  var quadri = d.querySelectorAll('.ingrandisci');
  if (quadri.length && window.HTMLDialogElement) {
    var lente = d.createElement('dialog'); lente.className = 'lente'; lente.setAttribute('aria-label', 'Immagine ingrandita');
    lente.innerHTML = '<form method="dialog"><img alt=""><div><p></p><button>Chiudi</button></div></form>'; b.appendChild(lente);
    lente.onclick = function (e) { if (e.target.tagName !== 'P') lente.close(); };
    quadri.forEach(function (q) {
      q.onclick = function () {
        var i = q.querySelector('img'), t = q.parentNode.querySelector('figcaption'), g = lente.querySelector('img');
        g.src = i.src; g.alt = i.alt; lente.querySelector('p').textContent = t ? t.textContent : i.alt; lente.showModal();
      };
    });
  }

  /* indice di pagina: segna la parte che si sta leggendo */
  var indice = d.querySelector('.indice');
  if (indice) {
    var voci = [].slice.call(indice.querySelectorAll('a'));
    var guarda = new IntersectionObserver(function (l) {
      l.forEach(function (x) {
        if (!x.isIntersecting) return;
        voci.forEach(function (v) {
          var qui = v.hash === '#' + x.target.id;
          if (qui) { v.setAttribute('aria-current', 'true'); indice.scrollLeft = v.offsetLeft - indice.clientWidth / 2 + v.offsetWidth / 2; } else v.removeAttribute('aria-current');
        });
      });
    }, { rootMargin: '-30% 0px -60%' });
    voci.forEach(function (v) { var t = d.getElementById(v.hash.slice(1)); if (t) guarda.observe(t); });
  }
})();
