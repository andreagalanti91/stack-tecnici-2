/* Nelle pagine con l'apertura a tutta larghezza il menu resta in alto e diventa bianco quando l'immagine e finita. */
(function () {
  var apertura = document.querySelector('.su .scena'); if (!apertura || !window.IntersectionObserver) return;
  new IntersectionObserver(function (v) { document.body.classList.toggle('giu', !v[0].isIntersecting); }, { rootMargin: '-84px 0px 0px' }).observe(apertura);
})();
