// Achadinhos da Pia — site de ofertas v2
// 1) Ano automático no rodapé
document.getElementById('ano').textContent = new Date().getFullYear();

// 2) Sticky CTA mobile: some quando a seção de ofertas está visível
//    (não faz sentido chamar pra onde a pessoa já está)
(function () {
  var barra = document.getElementById('sticky-cta');
  var ofertas = document.getElementById('ofertas');
  if (!barra || !ofertas || !('IntersectionObserver' in window)) return;
  var obs = new IntersectionObserver(function (entradas) {
    entradas.forEach(function (e) {
      barra.classList.toggle('oculto', e.isIntersecting);
    });
  }, { rootMargin: '-60px 0px 0px 0px' });
  obs.observe(ofertas);
})();
