// ===== SACOLA E PEDIDO =====
(() => {
  const DADOS = window.CARDAPIO;
  const CHAVE = 'carlito_sacola';
  const MAX = 20;
  const $ = (s, r = document) => r.querySelector(s);
  const $$ = (s, r = document) => [...r.querySelectorAll(s)];
  const real = c => 'R$ ' + (c / 100).toFixed(2).replace('.', ',');
  const calmo = matchMedia('(prefers-reduced-motion: reduce)').matches;
  const texto = (v, n) => String(v ?? '').replace(/[\u0000-\u001f\u007f]+/g, ' ').trim().slice(0, n);

  // O que está salvo no navegador pode ter sido alterado: só entra o que existe no cardápio.
  function ler() {
    try {
      const v = JSON.parse(localStorage.getItem(CHAVE) || '[]');
      if (!Array.isArray(v)) return [];
      return v.filter(i => i && Object.hasOwn(DADOS, i.id)).slice(0, 40).map(i => {
        const ops = DADOS[i.id].opcoes;
        return { id: i.id, qtd: Math.min(MAX, Math.max(1, parseInt(i.qtd, 10) || 1)), op: ops ? (ops.includes(i.op) ? i.op : ops[0]) : '', obs: texto(i.obs, 100) };
      });
    } catch (e) { return []; }
  }
  let itens = ler();
  const guardar = () => { try { localStorage.setItem(CHAVE, JSON.stringify(itens)); } catch (e) {} };
  const total = () => itens.reduce((s, i) => s + DADOS[i.id].preco * i.qtd, 0);
  const conta = () => itens.reduce((s, i) => s + i.qtd, 0);

  function no(tag, props = {}, ...filhos) {
    const el = document.createElement(tag);
    for (const [k, v] of Object.entries(props)) k in el ? el[k] = v : el.setAttribute(k, v);
    el.append(...filhos.filter(f => f != null));
    return el;
  }

  function linha(i, k) {
    const d = DADOS[i.id];
    const foto = no('div', { className: 'item-foto' });
    foto.innerHTML = d.foto; // HTML fixo do cardápio, nunca texto digitado
    const bt = (n, t, s) => { const b = no('button', { type: 'button', textContent: s }); b.setAttribute('aria-label', `${t} ${d.nome}`); b.addEventListener('click', () => mudar(k, n)); return b; };
    return no('div', { className: 'item' }, foto, no('div', {},
      no('h3', { textContent: d.nome }),
      i.op ? no('small', { textContent: `Milkshake de ${i.op.toLowerCase()}` }) : null,
      i.obs ? no('small', { textContent: i.obs }) : null,
      no('div', { className: 'item-pe' }, no('div', { className: 'qtd' }, bt(-1, i.qtd > 1 ? 'Diminuir' : 'Remover', '−'), no('span', { textContent: i.qtd }), bt(1, 'Aumentar', '+')), no('strong', { textContent: real(d.preco * i.qtd) }))));
  }

  function desenhar() {
    const n = conta();
    $$('[data-lista]').forEach(l => {
      const cardapio = !!document.getElementById('busca');
      l.replaceChildren(...(itens.length ? itens.map(linha) : [no('div', { className: 'sacola-vazia' }, no('p', { textContent: 'Sua sacola está vazia. Que tal começar por um burger?' }), cardapio ? null : no('a', { className: 'btn-primary', href: 'cardapio.html', textContent: 'Ver cardápio' }))]));
    });
    $$('[data-pe]').forEach(p => { p.hidden = !n; });
    $$('[data-total]').forEach(t => { t.textContent = real(total()); });
    const num = $('.sacola-num'); num.hidden = !n; num.textContent = n;
    $('.btn-sacola').setAttribute('aria-label', n ? `Abrir sacola, ${n} ${n === 1 ? 'item' : 'itens'}` : 'Abrir sacola');
    const barra = $('.barra-sacola'), noPedido = !!$('#dados');
    barra.hidden = !n || noPedido;
    document.documentElement.classList.toggle('tem-sacola', !barra.hidden);
    $('[data-barra-txt]').textContent = `Ver sacola (${n})`;
    $('[data-barra-total]').textContent = real(total());
    if (noPedido) mensagem();
  }

  function mudar(k, d) {
    const i = itens[k];
    if (!i) return;
    i.qtd += d;
    if (i.qtd < 1) { itens.splice(k, 1); avisar('Item removido'); }
    else if (i.qtd > MAX) i.qtd = MAX;
    guardar(); desenhar();
  }

  function juntar(id, qtd, op, obs) {
    const igual = itens.find(i => i.id === id && i.op === op && i.obs === obs);
    if (igual) igual.qtd = Math.min(MAX, igual.qtd + qtd);
    else itens.push({ id, qtd, op, obs });
    guardar(); desenhar();
    avisar(`${DADOS[id].nome} na sacola`);
  }

  let tempo;
  function avisar(t) {
    const a = $('.aviso'); a.textContent = t; a.classList.add('on');
    clearTimeout(tempo); tempo = setTimeout(() => a.classList.remove('on'), 2200);
  }

  // A foto do item voa até a sacola
  function voar(origem, id) {
    const alvo = $('.sacola-num'); alvo.classList.remove('pula'); void alvo.offsetWidth; alvo.classList.add('pula');
    const nome = (DADOS[id].foto.match(/foto\/[\w-]+\.webp/) || [])[0];
    if (calmo || !nome || !origem.animate) return;
    const a = origem.getBoundingClientRect(), b = $('.btn-sacola').getBoundingClientRect();
    const img = no('img', { className: 'voa', src: nome, alt: '' });
    img.style.left = a.left + a.width / 2 - 32 + 'px'; img.style.top = a.top + a.height / 2 - 32 + 'px';
    document.body.append(img);
    const dx = b.left + b.width / 2 - (a.left + a.width / 2), dy = Math.max(20, b.top + b.height / 2) - (a.top + a.height / 2);
    img.animate([{ transform: 'none', opacity: 1 }, { transform: `translate(${dx * .5}px, ${dy * .5 - 90}px) scale(1.15)`, opacity: 1, offset: .5 }, { transform: `translate(${dx}px, ${dy}px) scale(.2)`, opacity: .3 }], { duration: 650, easing: 'cubic-bezier(.4,0,.3,1)' }).onfinish = () => img.remove();
  }

  /* ---------- Janelas ---------- */
  const rol = window.CarlitoRolagem;
  const abrir = d => { if (!d.open) { d.showModal(); rol.parar(); } };
  $$('dialog').forEach(d => {
    d.addEventListener('close', () => rol.voltar());
    d.addEventListener('click', e => { if (e.target === d || e.target.closest('[data-fechar]')) d.close(); });
  });
  const gaveta = $('#sacola'), det = $('#detalhe');
  $$('[data-abrir-sacola]').forEach(b => b.addEventListener('click', () => abrir(gaveta)));

  /* ---------- Detalhe do item ---------- */
  let atual, qtd = 1;
  function somaDet() { $('[data-det-qtd]').textContent = qtd; $('[data-det-total]').textContent = real(DADOS[atual].preco * qtd); }
  function ver(id) {
    const d = DADOS[id]; atual = id; qtd = 1;
    $('[data-det-foto]').innerHTML = d.foto;
    $('#det-nome').textContent = d.nome; $('[data-det-desc]').textContent = d.desc; $('#det-obs').value = '';
    const f = $('[data-det-opcoes]'); f.hidden = !d.opcoes;
    $('.opcoes', f).replaceChildren(...(d.opcoes || []).map((o, k) => no('label', {}, no('input', { type: 'radio', name: 'sabor', value: o, checked: k === 0 }), no('span', { textContent: o }))));
    somaDet(); abrir(det);
  }
  $$('[data-q]').forEach(b => b.addEventListener('click', () => { qtd = Math.min(MAX, Math.max(1, qtd + +b.dataset.q)); somaDet(); }));
  $('[data-det-form]').addEventListener('submit', e => {
    e.preventDefault();
    const op = DADOS[atual].opcoes ? $('input[name=sabor]:checked').value : '';
    juntar(atual, qtd, op, texto($('#det-obs').value, 100)); det.close(); voar($('.btn-sacola'), atual);
  });
  document.addEventListener('click', e => {
    const v = e.target.closest('[data-ver]'), a = e.target.closest('[data-add]');
    if (v) ver(v.dataset.ver);
    else if (a) {
      const id = a.dataset.add;
      if (DADOS[id].opcoes || id === 'combo-familia') return ver(id);
      juntar(id, 1, '', ''); voar(a, id);
    }
  });

  /* ---------- Página do pedido ---------- */
  const form = $('#dados');
  const val = n => { const c = form.elements[n]; return texto(c.value, 140); };
  function mensagem() {
    const l = ['Olá, Carlito! Quero fazer este pedido:', ''];
    itens.forEach(i => {
      const d = DADOS[i.id];
      l.push(`${i.qtd}x ${d.nome}: ${real(d.preco * i.qtd)}`);
      if (i.op) l.push(`   Milkshake de ${i.op.toLowerCase()}`);
      if (i.obs) l.push(`   Obs.: ${i.obs}`);
    });
    l.push('', `Total dos itens: ${real(total())}`, '', `Nome: ${val('nome')}`);
    if (val('modo') === 'Entrega') { l.push(`Entrega: ${val('endereco')}`); if (val('complemento')) l.push(`Complemento: ${val('complemento')}`); }
    else l.push('Vou retirar na loja');
    l.push(`Pagamento: ${val('pag')}${val('pag') === 'Dinheiro' && val('troco') ? ` (troco para ${val('troco')})` : ''}`);
    const t = l.join('\n');
    $('[data-msg]').textContent = t;
    const b = $('#enviar'); b.href = `https://wa.me/${window.WHATS}?text=${encodeURIComponent(t)}`; b.setAttribute('aria-disabled', String(!itens.length));
  }
  function checar(campo, erro, ok) { campo.setAttribute('aria-invalid', String(!ok)); campo.setAttribute('aria-describedby', erro.id); erro.hidden = ok; return ok; }
  if (form) {
    form.addEventListener('submit', e => { e.preventDefault(); $('#enviar').click(); });
    form.addEventListener('input', e => {
      $('[data-endereco]').hidden = val('modo') !== 'Entrega'; $('[data-retira]').hidden = val('modo') === 'Entrega'; $('[data-troco]').hidden = val('pag') !== 'Dinheiro';
      if (e.target.value && e.target.getAttribute('aria-invalid') === 'true') { e.target.setAttribute('aria-invalid', 'false'); $('#' + e.target.getAttribute('aria-describedby')).hidden = true; }
      mensagem();
    });
    $('#enviar').addEventListener('click', e => {
      mensagem();
      if (!itens.length) { e.preventDefault(); avisar('Coloque um item na sacola primeiro'); return; }
      const nome = $('#p-nome'), end = $('#p-end');
      const a = checar(nome, $('#e-nome'), !!val('nome')), b = val('modo') !== 'Entrega' || checar(end, $('#e-end'), val('endereco').length > 5);
      if (!a || !b) { e.preventDefault(); (a ? end : nome).focus(); }
    });
  }
  window.addEventListener('pageshow', e => { if (e.persisted) { itens = ler(); desenhar(); } });
  desenhar();
})();
