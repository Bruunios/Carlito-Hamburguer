// ===== CARLITO COMPLETO: animações, menu, horário e cardápio =====
// Bibliotecas: GSAP + ScrollTrigger + SplitText + Lenis (pasta js/vendor)

const root = document.documentElement;
const navbar = document.getElementById('navbar');
const navMenu = document.getElementById('nav-menu');
const menuToggle = document.getElementById('menu-toggle');
const reduceMotion = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
const finePointer = window.matchMedia('(hover: hover) and (pointer: fine)').matches;
const hasGSAP = typeof window.gsap !== 'undefined' && typeof window.ScrollTrigger !== 'undefined';
let lenis = null;

/* ---------- Aberto ou fechado agora (horário de São Paulo) ---------- */
(function horario() {
  try {
    const p = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Sao_Paulo', weekday: 'short', hour: 'numeric', hourCycle: 'h23' }).formatToParts(new Date());
    const dia = ['Sun', 'Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat'].indexOf(p.find(x => x.type === 'weekday').value);
    const hora = parseInt(p.find(x => x.type === 'hour').value, 10);
    const fecha = dia > 4 ? 24 : 23;
    const aberto = hora >= 11 && hora < fecha;
    document.querySelectorAll('[data-status]').forEach(el => {
      el.textContent = aberto ? `Aberto agora, até ${fecha === 24 ? 'meia-noite' : '23h'}` : hora < 11 ? 'Fechado agora, abre hoje às 11h' : 'Fechado agora, abre amanhã às 11h';
      el.classList.add(aberto ? 'open' : 'closed');
    });
    document.querySelectorAll(`[data-dia="${dia}"]`).forEach(tr => tr.classList.add('hoje'));
  } catch (e) {}
})();

/* ---------- Menu mobile ---------- */
function setMenu(open) {
  navMenu.classList.toggle('active', open);
  menuToggle.classList.toggle('open', open);
  menuToggle.setAttribute('aria-expanded', String(open));
  menuToggle.setAttribute('aria-label', open ? 'Fechar menu' : 'Abrir menu');
  if (lenis) open ? lenis.stop() : lenis.start();
  else document.body.style.overflow = open ? 'hidden' : '';
}
menuToggle.addEventListener('click', () => setMenu(!navMenu.classList.contains('active')));
navMenu.querySelectorAll('a').forEach(a => a.addEventListener('click', () => {
  if (navMenu.classList.contains('active')) setMenu(false);
}));

/* ---------- Links internos ---------- */
function scrollToTarget(sel) {
  const el = document.querySelector(sel);
  if (!el) return;
  if (lenis) lenis.scrollTo(el, { offset: -120, duration: 1.4 });
  else el.scrollIntoView({ behavior: reduceMotion ? 'auto' : 'smooth' });
}
document.querySelectorAll('a[href^="#"]').forEach(a => {
  a.addEventListener('click', e => {
    const id = a.getAttribute('href');
    if (id.length < 2) return;
    e.preventDefault();
    scrollToTarget(id);
  });
});

/* ---------- Navbar + botão flutuante ao rolar ---------- */
let lastY = 0;
function onScroll(y) {
  navbar.classList.toggle('scrolled', y > 40);
  navbar.classList.toggle('hidden', y > lastY && y > 500 && !navMenu.classList.contains('active'));
  root.classList.toggle('nav-visivel', !navbar.classList.contains('hidden'));
  lastY = y;
}

/* ---------- Cardápio: filtro e busca ---------- */
(function cardapio() {
  const tabs = [...document.querySelectorAll('.menu-tab')];
  const busca = document.getElementById('busca');
  if (!busca) return;
  const grupos = [...document.querySelectorAll('.grupo')];
  const vazio = document.querySelector('[data-vazio]');
  const limpo = t => t.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g, '');
  let cat = 'todos';
  function aplicar(animar) {
    const q = limpo(busca.value.trim());
    let n = 0;
    const visiveis = [];
    grupos.forEach(g => {
      let no = 0;
      g.querySelectorAll('.menu-card').forEach(c => {
        const ok = (cat === 'todos' || cat === g.dataset.grupo) && limpo(c.dataset.busca).includes(q);
        c.classList.toggle('is-hidden', !ok);
        if (ok) { no++; visiveis.push(c); }
      });
      g.hidden = !no; n += no;
    });
    vazio.hidden = n > 0;
    if (hasGSAP && !reduceMotion) {
      gsap.killTweensOf('.menu-card');
      if (animar) gsap.fromTo(visiveis, { autoAlpha: 0, y: 24 }, { autoAlpha: 1, y: 0, duration: 0.5, stagger: 0.04, ease: 'expo.out', clearProps: 'all' });
      else gsap.set(visiveis, { clearProps: 'all' });
      ScrollTrigger.refresh();
    }
  }
  function escolher(c) {
    cat = c;
    tabs.forEach(t => { const on = t.dataset.category === c; t.classList.toggle('active', on); t.setAttribute('aria-pressed', String(on)); });
    aplicar(true);
    const alvo = document.querySelector('.cardapio');
    if (alvo.getBoundingClientRect().top < 0) scrollToTarget('.cardapio');
  }
  tabs.forEach(t => t.addEventListener('click', () => escolher(t.dataset.category)));
  busca.addEventListener('input', () => aplicar(false));
  document.querySelector('[data-limpar]').addEventListener('click', () => { busca.value = ''; escolher('todos'); });
})();

/* ---------- Brasas subindo no hero (canvas) ---------- */
function embers() {
  const canvas = document.querySelector('.embers');
  if (!canvas || reduceMotion) return;
  const ctx = canvas.getContext('2d');
  const dpr = Math.min(window.devicePixelRatio || 1, 2);
  let w, h, parts = [], running = true;
  const count = window.innerWidth < 768 ? 28 : 60;

  function resize() {
    w = canvas.offsetWidth; h = canvas.offsetHeight;
    canvas.width = w * dpr; canvas.height = h * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }
  function spawn(p, initial) {
    p.x = Math.random() * w;
    p.y = initial ? Math.random() * h : h + 10;
    p.r = Math.random() * 2 + 0.6;
    p.vy = Math.random() * 0.6 + 0.25;
    p.vx = (Math.random() - 0.5) * 0.3;
    p.life = Math.random() * 0.5 + 0.5;
    p.hue = 25 + Math.random() * 20;
    p.phase = Math.random() * Math.PI * 2;
  }
  resize();
  for (let i = 0; i < count; i++) { const p = {}; spawn(p, true); parts.push(p); }
  window.addEventListener('resize', resize);

  function tick(t) {
    if (!running) return;
    ctx.clearRect(0, 0, w, h);
    for (const p of parts) {
      p.y -= p.vy;
      p.x += p.vx + Math.sin(t / 900 + p.phase) * 0.25;
      const fade = Math.min(1, p.y / (h * 0.6));
      if (p.y < -10) spawn(p, false);
      ctx.beginPath();
      ctx.fillStyle = `hsla(${p.hue}, 95%, 60%, ${0.75 * p.life * fade})`;
      ctx.shadowColor = `hsla(${p.hue}, 100%, 55%, 1)`;
      ctx.shadowBlur = 8;
      ctx.arc(p.x, p.y, p.r, 0, Math.PI * 2);
      ctx.fill();
    }
    requestAnimationFrame(tick);
  }
  requestAnimationFrame(tick);

  // Pausa quando o hero sai da tela (economiza bateria)
  new IntersectionObserver(([en]) => {
    const was = running;
    running = en.isIntersecting;
    if (running && !was) requestAnimationFrame(tick);
  }).observe(canvas);
}

/* =========================================================
   INICIALIZAÇÃO
   ========================================================= */
if (!hasGSAP || reduceMotion) {
  root.classList.remove('anim');
  window.__animReady = true;
  window.addEventListener('scroll', () => onScroll(window.scrollY), { passive: true });
  document.querySelectorAll('[data-count]').forEach(el => { el.textContent = el.dataset.count; });
} else {
  init();
}

function init() {
  gsap.registerPlugin(ScrollTrigger);
  if (window.SplitText) gsap.registerPlugin(SplitText);

  if (window.Lenis) {
    lenis = new Lenis({ lerp: 0.09 });
    lenis.on('scroll', ({ scroll }) => { ScrollTrigger.update(); onScroll(scroll); });
    gsap.ticker.add(t => lenis.raf(t * 1000));
    gsap.ticker.lagSmoothing(0);
  } else {
    window.addEventListener('scroll', () => onScroll(window.scrollY), { passive: true });
  }

  gsap.to('.scroll-progress', { scaleX: 1, ease: 'none', scrollTrigger: { start: 0, end: 'max', scrub: true } });

  embers();

  const fontsReady = document.fonts && document.fonts.ready ? document.fonts.ready : Promise.resolve();
  fontsReady.then(() => {
    window.__animReady = true;
    if (document.querySelector('.hero')) heroIntro();
    if (document.querySelector('.feature-pin')) featurePin();
    if (document.querySelector('.montagem')) montagem();
    scrollAnimations();
    ScrollTrigger.refresh();
  });

  if (finePointer) magnetic();
}

/* ---------- Entrada do hero ---------- */
function heroIntro() {
  window.__animReady = true;
  let chars = [];
  if (window.SplitText) {
    document.querySelectorAll('.hero .split').forEach(el => { chars = chars.concat(new SplitText(el, { type: 'chars' }).chars); });
  }
  gsap.set(['.hero [data-hero]', '.hero .split'], { visibility: 'visible' });

  const tl = gsap.timeline({ defaults: { ease: 'expo.out' } });
  tl.from('.hero-img', { scale: 1.35, filter: 'brightness(0.2)', duration: 2.4, ease: 'power3.out' }, 0)
    .from(chars.length ? chars : '.hero .split', { yPercent: 115, rotate: 8, duration: 1.2, stagger: 0.035 }, 0.3)
    .from('.hero [data-hero]', { y: 30, autoAlpha: 0, duration: 1.1, stagger: 0.08 }, 0.7);

  // Ao rolar: imagem aproxima e o texto sobe
  gsap.to('.hero-img', { scale: 1.15, yPercent: 8, ease: 'none', scrollTrigger: { trigger: '.hero', start: 'top top', end: 'bottom top', scrub: true } });
  gsap.to('.hero-content', { y: -100, autoAlpha: 0, ease: 'none', scrollTrigger: { trigger: '.hero', start: '30% top', end: 'bottom top', scrub: true } });
}

/* ---------- Destaque: imagem expande com a rolagem ---------- */
function featurePin() {
  const mm = gsap.matchMedia();
  mm.add({ desktop: '(min-width: 769px)', mobile: '(max-width: 768px)' }, ctx => {
    const { mobile } = ctx.conditions;
    const tl = gsap.timeline({
      scrollTrigger: { trigger: '.feature-pin', start: 'top top', end: '+=120%', pin: true, scrub: 1 }
    });
    tl.fromTo('.feature-media',
      { clipPath: mobile ? 'inset(14% 8% 14% 8% round 24px)' : 'inset(18% 28% 18% 28% round 32px)' },
      { clipPath: 'inset(0% 0% 0% 0% round 0px)', ease: 'none', duration: 1 }, 0)
      .fromTo('.feature-media img', { scale: 1.35 }, { scale: 1, ease: 'none', duration: 1 }, 0)
      .fromTo('.feature-shade', { opacity: 0 }, { opacity: 1, duration: 0.5 }, 0.5)
      .from('.feature-kicker', { y: 40, autoAlpha: 0, duration: 0.3 }, 0.6)
      .from('.feature-title', { y: 60, autoAlpha: 0, duration: 0.3 }, 0.68)
      .from('.feature-desc', { y: 40, autoAlpha: 0, duration: 0.3 }, 0.76)
      .from('.feature-text .btn-primary', { y: 30, autoAlpha: 0, duration: 0.16 }, 0.84);
  });
}

/* ---------- O burger se monta conforme a rolagem ---------- */
function montagem() {
  const itens = gsap.utils.toArray('.camadas li');
  gsap.set(itens, { opacity: 0.35 });
  itens.forEach(li => {
    const peca = document.querySelector(`.montagem [data-c="${li.dataset.camada}"]`);
    gsap.fromTo(peca, { y: -190, autoAlpha: 0 }, { y: 0, autoAlpha: 1, ease: 'power2.in', scrollTrigger: { trigger: li, start: 'top 82%', end: 'top 50%', scrub: 0.4 } });
    ScrollTrigger.create({ trigger: li, start: 'top 68%', end: 'bottom 40%', onToggle: st => gsap.to(li, { opacity: st.isActive ? 1 : 0.35, duration: 0.3 }) });
  });
}

/* ---------- Animações ao rolar ---------- */
function scrollAnimations() {
  gsap.utils.toArray('[data-reveal]').forEach(el => {
    gsap.from(el, { y: 50, autoAlpha: 0, duration: 1.1, ease: 'expo.out', scrollTrigger: { trigger: el, start: 'top 90%', once: true } });
  });

  // Cards do cardápio em cascata
  ScrollTrigger.batch('.menu-card', {
    start: 'top 92%', once: true,
    onEnter: batch => gsap.from(batch, { y: 60, autoAlpha: 0, scale: 0.95, duration: 1, stagger: 0.08, ease: 'expo.out', clearProps: 'transform' })
  });

  // Parallax nas imagens
  if (document.querySelector('.about-image')) gsap.to('.about-image img', { yPercent: -15, ease: 'none', scrollTrigger: { trigger: '.about-image', start: 'top bottom', end: 'bottom top', scrub: true } });
  if (document.querySelector('.contact-box')) gsap.to('.contact-bg', { yPercent: 12, ease: 'none', scrollTrigger: { trigger: '.contact-box', start: 'top bottom', end: 'bottom top', scrub: true } });

  // Contadores
  gsap.utils.toArray('[data-count]').forEach(el => {
    const o = { n: 0 };
    gsap.to(o, { n: +el.dataset.count, duration: 1.8, ease: 'power2.out', scrollTrigger: { trigger: el, start: 'top 92%', once: true }, onUpdate: () => { el.textContent = Math.round(o.n); } });
  });

  // Título do contato
  if (document.querySelector('.contact-title')) gsap.from('.split-contact', { yPercent: 110, duration: 1.3, stagger: 0.15, ease: 'expo.out', scrollTrigger: { trigger: '.contact-title', start: 'top 88%', once: true } });
}

/* ---------- Botões magnéticos ---------- */
function magnetic() {
  document.querySelectorAll('.magnetic').forEach(btn => {
    const xTo = gsap.quickTo(btn, 'x', { duration: 0.6, ease: 'elastic.out(1, 0.4)' });
    const yTo = gsap.quickTo(btn, 'y', { duration: 0.6, ease: 'elastic.out(1, 0.4)' });
    btn.addEventListener('mousemove', e => {
      const r = btn.getBoundingClientRect();
      xTo((e.clientX - r.left - r.width / 2) * 0.3);
      yTo((e.clientY - r.top - r.height / 2) * 0.3);
    });
    btn.addEventListener('mouseleave', () => { xTo(0); yTo(0); });
  });
}

window.CarlitoRolagem = { parar() { if (lenis) lenis.stop(); }, voltar() { if (lenis) lenis.start(); } };
root.classList.add('nav-visivel');
