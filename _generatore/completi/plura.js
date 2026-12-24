/* Dove va il vapore: disegno di una cucina con tre modi di aspirare. Il vapore segue una curva dalla pentola alla presa d'aria. */
(function () {
  var box = document.querySelector('.vapore'); if (!box) return;
  var scena = box.querySelector('.cucina'), tela = box.querySelector('canvas'), c = tela.getContext('2d'), testo = box.querySelectorAll('[data-testo]'), scelte = box.querySelectorAll('.modi button');
  var calmo = document.documentElement.classList.contains('calmo'), modo = 'piano', L = 1200, H = 620, w, h, k, ox, oy, visto = false, giro = 0, prima = 0, nubi = [];
  var caso = function (a, b) { return a + Math.random() * (b - a); };
  function nuova(t) {
    var x = caso(545, 655), p;
    if (modo === 'piano') p = [x, 392, x - 6, caso(290, 330), caso(716, 760), caso(290, 340), caso(722, 742), 436];
    else { var y = modo === 'soffitto' ? 30 : 196, d = modo === 'soffitto' ? 95 : 130; p = [x, 392, x + caso(-50, 50), 392 - (392 - y) * .35, 600 + caso(-d, d), 392 - (392 - y) * .7, 600 + caso(-d, d), y]; }
    return { t: t, v: 1 / caso(modo === 'soffitto' ? 3.2 : 2.1, modo === 'soffitto' ? 4.6 : 3.2), r: caso(14, 34), p: p };
  }
  function riempi() { nubi = []; for (var i = 0; i < 80; i++) nubi.push(nuova(Math.random())); }
  function misura() {
    w = scena.clientWidth; h = scena.clientHeight; var d = Math.min(devicePixelRatio || 1, 2);
    tela.width = w * d; tela.height = h * d; c.setTransform(d, 0, 0, d, 0, 0);
    k = h / H; ox = (w - L * k) / 2; oy = 0; disegna();
  }
  function disegna() {
    c.clearRect(0, 0, w, h);
    nubi.forEach(function (n) {
      var t = n.t, u = 1 - t, p = n.p, a = u * u * u, b = 3 * u * u * t, d = 3 * u * t * t, e = t * t * t;
      var x = a * p[0] + b * p[2] + d * p[4] + e * p[6], y = a * p[1] + b * p[3] + d * p[5] + e * p[7];
      var r = n.r * (.35 + 1.1 * Math.sin(Math.PI * Math.min(t * .95 + .05, 1))) * k, X = ox + x * k, Y = oy + y * k;
      var g = c.createRadialGradient(X, Y, 0, X, Y, r), o = .3 * Math.min(1, t * 6) * Math.min(1, u * 5);
      g.addColorStop(0, 'rgba(255,255,255,' + o + ')'); g.addColorStop(1, 'rgba(255,255,255,0)');
      c.fillStyle = g; c.beginPath(); c.arc(X, Y, r, 0, 7); c.fill();
    });
  }
  function passo(ora) {
    giro = 0; if (!visto) return;
    var dt = Math.min(.05, (ora - (prima || ora)) / 1000); prima = ora;
    for (var i = 0; i < nubi.length; i++) { nubi[i].t += nubi[i].v * dt; if (nubi[i].t >= 1) nubi[i] = nuova(0); }
    disegna(); giro = requestAnimationFrame(passo);
  }
  function parti() { if (visto && !calmo && !giro) { prima = 0; giro = requestAnimationFrame(passo); } }
  scelte.forEach(function (b) {
    b.addEventListener('click', function () {
      modo = b.value; scena.dataset.modo = modo;
      scelte.forEach(function (x) { x.setAttribute('aria-pressed', x === b); });
      testo.forEach(function (x) { x.hidden = x.dataset.testo !== modo; });
      riempi(); disegna();
    });
  });
  riempi(); misura(); addEventListener('resize', misura);
  new IntersectionObserver(function (e) { visto = e[0].isIntersecting; parti(); }).observe(scena);
})();
