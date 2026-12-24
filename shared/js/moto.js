/* Decide se la pagina si anima, prima che partano gli altri script. Va caricato senza defer, subito dopo gli stili.
   - Le animazioni partono da sole, anche se sul dispositivo è attivo "riduci movimento". Non c'è un pulsante per spegnerle.
   - Restano spente se browser o computer sono troppo vecchi. Le pagine con scene 3D (data-3d sullo script) chiedono anche WebGL2
     con scheda grafica vera e, se nei primi secondi vanno a scatti, si ricaricano ferme.
   Tutto il resto (CSS e script) continua a chiedere "prefers-reduced-motion": qui si cambia solo la risposta. */
(function () {
  'use strict';
  var d = document, h = d.documentElement, me = d.currentScript, in3d = !!me && me.hasAttribute('data-3d');
  if (!window.matchMedia) return;
  var vero = window.matchMedia.bind(window), chiave = 'moto:' + location.pathname.replace(/index\.html$/, ''), RE = /\(\s*prefers-reduced-motion\s*(?::\s*(reduce|no-preference)\s*)?\)/g;
  function eraLento() { try { return sessionStorage.getItem(chiave) === 'lento'; } catch (e) { return false; } }
  function segnaLento() { try { sessionStorage.setItem(chiave, 'lento'); return true; } catch (e) { return false; } }

  function vecchio() {
    if (!window.IntersectionObserver || !window.ResizeObserver || !window.CSS || !CSS.supports || !CSS.supports('aspect-ratio', '1')) return true;
    if (navigator.connection && navigator.connection.saveData) return true;
    var pochi = navigator.hardwareConcurrency <= 2, poca = navigator.deviceMemory <= 2;
    if (in3d ? pochi || poca : pochi && poca) return true;
    if (!in3d) return false;
    try {
      var gl = d.createElement('canvas').getContext('webgl2', { failIfMajorPerformanceCaveat: true });
      if (!gl) return true;
      var i = gl.getExtension('WEBGL_debug_renderer_info'), nome = String(gl.getParameter(i ? i.UNMASKED_RENDERER_WEBGL : gl.RENDERER));
      var x = gl.getExtension('WEBGL_lose_context'); if (x) x.loseContext();
      return /swiftshader|llvmpipe|softpipe|software|basic render/i.test(nome);   /* grafica disegnata dal processore */
    } catch (e) { return true; }
  }

  var ridotto = vero('(prefers-reduced-motion: reduce)').matches, acceso = !eraLento() && !vecchio();

  if (acceso === ridotto) {   /* la risposta del dispositivo non è quella che serve */
    var cambia = function (q) { return String(q).replace(RE, function (_, v) { return (v === 'no-preference') === acceso ? '(min-width:0px)' : '(max-width:0px)'; }); };
    window.matchMedia = function (q) { return vero(cambia(q)); };
    [].forEach.call(d.querySelectorAll('style'), function (s) { var t = cambia(s.textContent); if (t !== s.textContent) s.textContent = t; });
  }
  h.classList.toggle('calmo', !acceso);

  function ricarica() { if ('scrollRestoration' in history) history.scrollRestoration = 'manual'; location.reload(); }

  /* Computer lento: si misurano 40 fotogrammi a pagina caricata e in primo piano. Sotto i 20 al secondo si passa alla versione ferma. */
  if (acceso && in3d) addEventListener('load', function () {
    setTimeout(function () {
      var tempi = [], prima = 0;
      requestAnimationFrame(function giro(t) {
        if (d.hidden || !d.hasFocus()) prima = 0;
        else { if (prima) tempi.push(t - prima); prima = t; }
        if (tempi.length < 40) { requestAnimationFrame(giro); return; }
        tempi.sort(function (a, b) { return a - b; });
        if (tempi[20] > 50 && scrollY < innerHeight && segnaLento()) ricarica();
      });
    }, 1500);
  });
})();
