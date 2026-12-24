/* Menu, filmati, catalogo, istruzioni e modulo. */
(function () {
  var d = document, b = d.body, apri = d.querySelector('.apri'), tutto = d.getElementById('tutto'), calmo = d.documentElement.classList.contains('calmo');
  function menu(si) { tutto.hidden = !si; b.classList.toggle('menu-aperto', si); apri.setAttribute('aria-expanded', si); apri.textContent = si ? 'Chiudi' : 'Menu'; }
  apri.onclick = function () { menu(tutto.hidden); };
  tutto.addEventListener('click', function (e) { if (e.target.closest('a')) menu(false); });
  d.addEventListener('keydown', function (e) { if (e.key === 'Escape' && !tutto.hidden) { menu(false); apri.focus(); } });

  /* i filmati muti girano solo quando sono sullo schermo */
  var film = d.querySelectorAll('[data-auto]');
  if (film.length && 'IntersectionObserver' in window && !calmo) {
    var o = new IntersectionObserver(function (l) { l.forEach(function (x) { if (x.isIntersecting) { var p = x.target.play(); if (p) p.catch(function () {}); } else x.target.pause(); }); }, { rootMargin: '150px' });
    film.forEach(function (v) { o.observe(v); });
  }

  /* scheda: le miniature cambiano la foto grande */
  var mini = d.querySelector('.miniature'), vista = d.querySelector('.vista');
  if (mini) mini.addEventListener('click', function (e) {
    var t = e.target.closest('button'); if (!t) return;
    var g = vista.querySelector('img'), i = t.querySelector('img');
    g.src = i.src; g.alt = i.alt; vista.classList.toggle('intera', t.dataset.intera === '1');
    mini.querySelectorAll('button').forEach(function (k) { k.setAttribute('aria-pressed', k === t); });
  });

  var q = new URLSearchParams(location.search), piano = function (s) { return s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, ''); };
  /* parole cercate, senza la vocale finale: "scrivania" trova anche "scrivanie" */
  var cercate = function (s) { return piano(s).replace(/[-.\/]/g, ' ').split(/\s+/).filter(Boolean).map(function (p) { return p.length > 4 ? p.replace(/[aeio]$/, '') : p; }); };
  var f = d.getElementById('filtri');
  if (f) {
    var voci = [].slice.call(d.querySelectorAll('#lista li')), conto = d.getElementById('conto'), azzera = d.getElementById('azzera');
    [].forEach.call(f.elements, function (k) { if (k.name && q.get(k.name)) k.value = q.get(k.name); });
    var filtra = function () {
      var parole = cercate(f.q.value), g = f.gamma.value, z = f.finitura.value, n = 0;
      voci.forEach(function (v) { var ok = parole.every(function (p) { return v.dataset.k.indexOf(p) >= 0; }) && (!g || v.dataset.g === g) && (!z || v.dataset.f.split('|').indexOf(z) >= 0); v.hidden = !ok; n += ok; });
      azzera.hidden = !(parole.length || g || z);
      var u = new URLSearchParams(); [].forEach.call(f.elements, function (k) { if (k.name && k.value) u.set(k.name, k.value); });
      history.replaceState(null, '', u.toString() ? '?' + u : location.pathname);   /* tornando indietro da una scheda i filtri restano */
      conto.textContent = n ? (n === 1 ? '1 prodotto' : n + ' prodotti') : 'Nessun prodotto con questi criteri. Prova a togliere la finitura o chiamaci allo 0577 935281.';
    };
    azzera.onclick = function () { f.reset(); filtra(); f.q.focus(); };
    f.addEventListener('input', filtra); f.addEventListener('submit', function (e) { e.preventDefault(); filtra(); }); filtra();
  }

  var s = d.getElementById('istruzioni');
  if (s) {
    var campo = s.q, esito = d.getElementById('esito'), gruppi = [].slice.call(d.querySelectorAll('.gruppi details'));
    if (q.get('q')) campo.value = q.get('q');
    var trova = function () {
      var p = cercate(campo.value), tot = 0;
      gruppi.forEach(function (g) {
        /* se la parola sta nel nome di un pezzo si mostra quel pezzo, se sta solo nel titolo si apre tutto il gruppo */
        var titolo = piano(g.querySelector('summary').textContent), righe = [].slice.call(g.querySelectorAll('li')), testi = righe.map(function (l) { return piano(l.textContent).replace(/[-.\/]/g, ' '); });
        var bene = testi.map(function (t) { return p.every(function (w) { return t.indexOf(w) >= 0; }); }), n = bene.filter(Boolean).length;
        if (!n) { bene = testi.map(function (t) { return p.every(function (w) { return (titolo + ' ' + t).indexOf(w) >= 0; }); }); n = bene.filter(Boolean).length; }
        righe.forEach(function (l, i) { l.hidden = !bene[i]; });
        g.hidden = !n; g.open = p.length > 0 && n > 0; tot += n;
      });
      esito.textContent = !p.length ? '' : tot ? (tot === 1 ? '1 istruzione trovata' : tot + ' istruzioni trovate') : 'Nessuna istruzione con questo nome. Scrivi solo il numero dell’articolo, oppure chiama l’assistenza allo 0577 984298.';
    };
    s.addEventListener('submit', function (e) { e.preventDefault(); trova(); }); campo.addEventListener('input', trova); trova();
  }

  /* il modulo prepara un messaggio nel programma di posta di chi scrive */
  var w = d.getElementById('modulo');
  if (w) {
    if (q.get('prodotto')) w.messaggio.value = 'Vorrei informazioni su: ' + q.get('prodotto') + '\n';
    if (q.get('chi')) w.chi.value = q.get('chi');
    w.addEventListener('submit', function (e) {
      e.preventDefault();
      location.href = 'mailto:info@artexport.it?subject=' + encodeURIComponent('Richiesta dal sito, ' + w.chi.value.toLowerCase()) + '&body=' + encodeURIComponent(w.messaggio.value + '\n\n' + w.nome.value + (w.azienda.value ? '\n' + w.azienda.value : '') + (w.telefono.value ? '\n' + w.telefono.value : ''));
    });
  }
})();
