/* Metalfin: calcolo del fino, filmato su richiesta, materiale già scelto nel modulo */
(function () {
  'use strict';
  var $ = SITO.$, $$ = SITO.$$;
  $$('[data-calc]').forEach(function (c) {
    var titoli = JSON.parse(c.dataset.calc), peso = $('[data-peso]', c), mill = $('[data-mill]', c), box = $('[data-titoli]', c), out = $('output', c), f = function (n, d) { return n.toLocaleString('it-IT', { minimumFractionDigits: d, maximumFractionDigits: d }); };
    var num = function (i) { return parseFloat(i.value.replace(/\s/g, '').replace(/\.(?=\d{3}(\D|$))/g, '').replace(',', '.')); };
    function calcola() {
      var p = num(peso), t = num(mill), okP = p > 0 && p <= 1e7, okT = t > 0 && t <= 1000, ok = okP && okT, m = $('[name=c-met]:checked', c);
      $('#c-peso-e').textContent = okP ? '' : 'Scrivi un peso in grammi maggiore di zero.';
      $('#c-mill-e').textContent = okT ? '' : 'Scrivi un titolo tra 1 e 1000 millesimi.';
      peso.setAttribute('aria-invalid', !okP); mill.setAttribute('aria-invalid', !okT);
      out.textContent = ok ? f(p * t / 1000, 2) + ' g' : '–';
      $('.quota', c).style.setProperty('--q', ok ? t / 1000 : 0);
      $('[data-f]', c).textContent = ok ? m.dataset.nome + ' fino ' + f(t / 10, 1) + '%' : '';
      $('[data-l]', c).textContent = ok ? 'altri metalli ' + f(100 - t / 10, 1) + '%' : '';
      $$('[name=c-tit]', c).forEach(function (r) { r.checked = +r.value === t; });
    }
    function metallo() {
      var k = $('[name=c-met]:checked', c).value;
      box.innerHTML = titoli[k].map(function (t) { return '<label><input type="radio" name="c-tit" value="' + t + '"><span>' + t + '</span></label>'; }).join('');
      mill.value = titoli[k][0]; calcola();
    }
    c.addEventListener('change', function (e) { if (e.target.name === 'c-met') metallo(); else if (e.target.name === 'c-tit') { mill.value = e.target.value; calcola(); } });
    peso.addEventListener('input', calcola); mill.addEventListener('input', calcola); metallo();
  });
  $$('.film button').forEach(function (b) {
    b.addEventListener('click', function () {
      var i = document.createElement('iframe'); i.src = 'https://www.youtube-nocookie.com/embed/9m0g-FWtVac?autoplay=1&rel=0'; i.title = 'Filmato di Metalfin'; i.allow = 'autoplay; encrypted-media; fullscreen'; i.allowFullscreen = true; i.referrerPolicy = 'strict-origin-when-cross-origin';
      var f = b.parentNode; f.textContent = ''; f.appendChild(i); i.focus();
    });
  });
  /* il messaggio comune del modulo da del tu: qui si scrive ad aziende */
  $$('form[data-mail]').forEach(function (f) { f.addEventListener('submit', function () { var e = $('.esito', f); if (e.textContent) e.textContent = 'Si apre il vostro programma di posta con il messaggio già pronto da inviare. Se non si apre, scrivete a ' + f.dataset.mail + '.'; }); });
  var q = new URLSearchParams(location.search), sc = function (k) { var x = q.get(k), e = x && document.getElementById(k + '-' + x); if (e && e.form) e.checked = true; };
  sc('m'); sc('r');
})();
