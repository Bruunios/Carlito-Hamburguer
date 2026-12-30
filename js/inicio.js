// Esconde o hero até a animação começar (evita "piscar"). Se falhar, mostra em 3s.
if (!window.matchMedia('(prefers-reduced-motion: reduce)').matches) {
  document.documentElement.classList.add('anim');
  setTimeout(function () { if (!window.__animReady) document.documentElement.classList.remove('anim'); }, 3000);
}
