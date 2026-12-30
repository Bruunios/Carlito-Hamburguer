// Carlito Hamburguer: filtro do cardápio, horário e animações leves
document.documentElement.classList.add('js');
const cards = [...document.querySelectorAll('.card')];
const tabs = [...document.querySelectorAll('.tabs button')];
tabs.forEach(b => b.addEventListener('click', () => {
  tabs.forEach(t => t.setAttribute('aria-pressed', String(t === b)));
  let n = 0;
  cards.forEach(c => {
    c.hidden = b.dataset.f !== 'tudo' && c.dataset.grupo !== b.dataset.f;
    c.classList.remove('entra');
    if (!c.hidden) { void c.offsetWidth; c.style.animationDelay = n++ * 50 + 'ms'; c.classList.add('entra'); }
  });
}));
const olho = new IntersectionObserver(es => es.forEach(x => { if (x.isIntersecting) { x.target.classList.add('on'); olho.unobserve(x.target); } }), { rootMargin: '0px 0px -8% 0px' });
document.querySelectorAll('.sobe').forEach(x => olho.observe(x));
new IntersectionObserver(([x]) => document.querySelector('.flutua').classList.toggle('on', !x.isIntersecting)).observe(document.querySelector('.abre'));
try {
  const p = new Intl.DateTimeFormat('en-US', { timeZone: 'America/Sao_Paulo', weekday: 'short', hour: 'numeric', hourCycle: 'h23' }).formatToParts(new Date());
  const v = t => p.find(x => x.type === t).value;
  const fecha = ['Fri', 'Sat'].includes(v('weekday')) ? 24 : 23, h = +v('hour'), ok = h >= 11 && h < fecha;
  const s = document.querySelector('[data-status]');
  s.textContent = ok ? 'Aberto agora' : 'Fechado agora';
  s.classList.add(ok ? 'aberto' : 'fechado');
} catch (e) {}
