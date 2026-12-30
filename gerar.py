"""Gera as páginas do site. Mudou preço, item ou horário? Edite aqui e rode: python3 gerar.py"""
import json, html, sys
PREVIA = '--previa' in sys.argv
e = html.escape
WHATS = '5511932399613'
MAPA = 'https://www.google.com/maps/search/?api=1&query=R.+S%C3%B3crates%2C+520+-+Vila+Sofia%2C+S%C3%A3o+Paulo'
INSTA = 'https://www.instagram.com/carlitohamburguer/'

# id, categoria, nome, preço em centavos, descrição, fotos, opções
CARDAPIO = [
 ('classico','burgers','Carlito Clássico',2890,'Pão brioche, 180g de carne bovina, queijo cheddar, alface, tomate, cebola roxa e molho especial.',['hero_burger'],None),
 ('smash','burgers','Smash Duplo',3290,'Dois smash burgers crocantes, queijo americano derretido, cebola caramelizada e molho da casa.',['smash_burger'],None),
 ('bacon','burgers','Bacon Monster',3490,'Pão com gergelim, 200g de carne, bacon crocante, cheddar, picles e molho barbecue defumado.',['bacon_burger'],None),
 ('veggie','burgers','Veggie Carlito',2990,'Hambúrguer de grão-de-bico, guacamole, rúcula, tomate seco e maionese de ervas.',['veggie_burger'],None),
 ('combo-carlito','combos','Combo Carlito',4290,'Carlito Clássico, batata frita crocante e refrigerante de 350ml.',['combo_burger'],None),
 ('combo-smash','combos','Combo Smash Duplo',4990,'Smash Duplo, batata rústica com cheddar e milkshake de 400ml.',['smash_burger','milkshake'],['Chocolate','Morango','Baunilha','Ovomaltine']),
 ('combo-familia','combos','Combo Família',14990,'4 burgers, 2 batatas grandes e 4 bebidas. Conte nas observações quais burgers você quer.',['hero_burger','fries_special','combo_burger'],None),
 ('batata','acompanhamentos','Batata Carlito',1490,'Batata frita sequinha com o tempero especial da casa.',['combo_burger:fritas'],None),
 ('loaded','acompanhamentos','Batata Loaded',1990,'Batata frita crocante coberta com cheddar cremoso, bacon em cubos e cebolinha.',['fries_special'],None),
 ('onion','acompanhamentos','Onion Rings',1690,'Anéis de cebola empanados e crocantes, com molho ranch artesanal.',['desenho'],None),
 ('milkshake','acompanhamentos','Milkshake',1590,'Escolha o sabor: chocolate, morango, baunilha ou Ovomaltine.',['milkshake'],['Chocolate','Morango','Baunilha','Ovomaltine']),
]
CATS = [('burgers','Burgers','Feitos na hora, do jeito que você gosta.'),('combos','Combos','O burger já com batata e bebida.'),
        ('acompanhamentos','Batatas, onion rings e milkshake','Para dividir. Ou não.')]
POR_ID = {i[0]: i for i in CARDAPIO}
brl = lambda c: 'R$&nbsp;' + f'{c//100},{c%100:02d}'

ANEIS = '''<svg class="aneis" viewBox="0 0 400 300" preserveAspectRatio="xMidYMid slice" role="img" aria-label="Desenho de onion rings"><rect width="400" height="300" fill="#1b130d"/><path d="M0 215h400v85H0Z" fill="#120c08"/><ellipse cx="200" cy="246" rx="172" ry="30" fill="#2c221b"/><ellipse cx="200" cy="241" rx="150" ry="22" fill="#3a2d23"/><g fill="none"><g transform="rotate(-8 112 205)"><ellipse cx="112" cy="212" rx="56" ry="34" stroke="#6d370e" stroke-width="25"/><ellipse cx="112" cy="205" rx="56" ry="34" stroke="#c67a28" stroke-width="24"/><ellipse cx="112" cy="205" rx="59" ry="37" stroke="#e6a548" stroke-width="13" stroke-dasharray="9 5 3 7 14 6" stroke-linecap="butt"/><ellipse cx="112" cy="205" rx="45" ry="24" stroke="#f3dcae" stroke-width="3" opacity=".8"/></g><g transform="rotate(9 284 208)"><ellipse cx="284" cy="215" rx="58" ry="33" stroke="#6d370e" stroke-width="25"/><ellipse cx="284" cy="208" rx="58" ry="33" stroke="#c67a28" stroke-width="24"/><ellipse cx="284" cy="208" rx="61" ry="36" stroke="#e6a548" stroke-width="13" stroke-dasharray="9 5 3 7 14 6" stroke-linecap="butt"/><ellipse cx="284" cy="208" rx="47" ry="23" stroke="#f3dcae" stroke-width="3" opacity=".8"/></g><g transform="rotate(0 200 214)"><ellipse cx="200" cy="221" rx="60" ry="32" stroke="#6d370e" stroke-width="25"/><ellipse cx="200" cy="214" rx="60" ry="32" stroke="#c67a28" stroke-width="24"/><ellipse cx="200" cy="214" rx="63" ry="35" stroke="#e6a548" stroke-width="13" stroke-dasharray="9 5 3 7 14 6" stroke-linecap="butt"/><ellipse cx="200" cy="214" rx="49" ry="22" stroke="#f3dcae" stroke-width="3" opacity=".8"/></g><g transform="rotate(-14 158 152)"><ellipse cx="158" cy="159" rx="52" ry="36" stroke="#6d370e" stroke-width="25"/><ellipse cx="158" cy="152" rx="52" ry="36" stroke="#c67a28" stroke-width="24"/><ellipse cx="158" cy="152" rx="55" ry="39" stroke="#e6a548" stroke-width="13" stroke-dasharray="9 5 3 7 14 6" stroke-linecap="butt"/><ellipse cx="158" cy="152" rx="41" ry="26" stroke="#f3dcae" stroke-width="3" opacity=".8"/></g><g transform="rotate(12 250 150)"><ellipse cx="250" cy="157" rx="50" ry="37" stroke="#6d370e" stroke-width="25"/><ellipse cx="250" cy="150" rx="50" ry="37" stroke="#c67a28" stroke-width="24"/><ellipse cx="250" cy="150" rx="53" ry="40" stroke="#e6a548" stroke-width="13" stroke-dasharray="9 5 3 7 14 6" stroke-linecap="butt"/><ellipse cx="250" cy="150" rx="39" ry="27" stroke="#f3dcae" stroke-width="3" opacity=".8"/></g><g transform="rotate(-5 204 98)"><ellipse cx="204" cy="105" rx="44" ry="34" stroke="#6d370e" stroke-width="25"/><ellipse cx="204" cy="98" rx="44" ry="34" stroke="#c67a28" stroke-width="24"/><ellipse cx="204" cy="98" rx="47" ry="37" stroke="#e6a548" stroke-width="13" stroke-dasharray="9 5 3 7 14 6" stroke-linecap="butt"/><ellipse cx="204" cy="98" rx="33" ry="24" stroke="#f3dcae" stroke-width="3" opacity=".8"/></g></g></svg>'''

def foto(it, lazy=True):
    fs = it[5]; l = ' loading="lazy"' if lazy else ''
    if fs == ['desenho']: return ANEIS
    t = {'hero_burger':1400,'bacon_burger':1400}
    im = ''
    for k, f in enumerate(fs):
        n, _, rec = f.partition(':'); s = t.get(n, 900)
        alt = e(it[2]) if k == 0 else ''
        im += f'<img src="foto/{n}.webp" alt="{alt}" width="{s}" height="{s}"{l}{f" class={rec}" if rec else ""}>'
    return im if len(fs) == 1 else f'<span class="junta n{len(fs)}">{im}</span>'

def cartao(id):
    it = POR_ID[id]; a = 'a partir de ' if id == 'milkshake' else ''
    return f'''<article class="menu-card" data-category="{it[1]}" data-busca="{e((it[2]+' '+it[4]).lower())}">
  <button class="card-foto" type="button" data-ver="{id}" aria-label="Ver detalhes: {e(it[2])}">{foto(it)}</button>
  <div class="menu-card-body">
    <h3>{e(it[2])}</h3>
    <p>{e(it[4])}</p>
    <div class="card-pe"><strong class="card-preco">{f'<small>{a}</small>' if a else ''}{brl(it[3])}</strong><button class="btn-add" type="button" data-add="{id}" aria-label="Adicionar {e(it[2])} à sacola">Adicionar <span aria-hidden="true">+</span></button></div>
  </div>
</article>'''

SACOLA = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M6 8h12l1 13H5L6 8Z"/><path d="M9 10V6a3 3 0 0 1 6 0v4"/></svg>'
ZAP = '<svg class="ico" viewBox="0 0 24 24" aria-hidden="true"><path fill="currentColor" d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3ZM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4A9.8 9.8 0 1 1 12 21.8Zm0-21.6A11.8 11.8 0 0 0 1.9 18L.2 24l6.1-1.6A11.8 11.8 0 1 0 12 .2Z"/></svg>'
X = '<svg class="ico" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M5 5l14 14M19 5 5 19"/></svg>'
MENU = [('index.html','Início'),('cardapio.html','Cardápio'),('casa.html','A casa'),('entrega.html','Entrega e contato')]

def pagina(arq, titulo, desc, corpo, classe=''):
    li = ''.join(f'<li><a href="{h}"{" class=active aria-current=page" if h==arq else ""}>{t}</a></li>' for h, t in MENU)
    lf = ''.join(f'<li><a href="{h}">{t}</a></li>' for h, t in MENU)
    csp = '' if PREVIA else '''<meta http-equiv="Content-Security-Policy" content="default-src 'none'; script-src 'self'; style-src 'self' 'unsafe-inline'; font-src 'self'; img-src 'self' data:; connect-src 'none'; base-uri 'none'; form-action 'none'">
  <meta name="referrer" content="strict-origin-when-cross-origin">'''
    busca = f'<meta name="claude:search" content="{e(desc)} Site de demonstração de hamburgueria, com cardápio, sacola e pedido pelo WhatsApp. Visual escuro com vermelho e dourado.">' if PREVIA else ''
    pre = '<link rel="preload" as="image" href="foto/hero_burger.webp" fetchpriority="high">' if arq == 'index.html' else ''
    open(arq, 'w').write(f'''<!DOCTYPE html>
<html lang="pt-BR">
<head>
  <meta charset="UTF-8">
  <title>{e(titulo)}</title>
  {busca}
  <meta name="viewport" content="width=device-width, initial-scale=1">
  {csp}
  <meta name="robots" content="noindex">
  <meta name="description" content="{e(desc)}">
  <meta name="theme-color" content="#0d0d0d">
  <meta property="og:title" content="{e(titulo)}">
  <meta property="og:description" content="{e(desc)}">
  <meta property="og:image" content="https://bruunios.github.io/Carlito-Hamburguer/foto/hero_burger.webp">
  <link rel="icon" type="image/png" href="foto/favicon.png">
  <link rel="preload" as="font" type="font/woff2" href="fonts/oswald-latin-700-normal.woff2" crossorigin>
  {pre}
  <link rel="stylesheet" href="css/fontes.css">
  <link rel="stylesheet" href="css/base.css">
  <link rel="stylesheet" href="css/completo.css">
  <script src="js/inicio.js"></script>
</head>
<body class="{classe}">
<a class="pular" href="#conteudo">Pular para o conteúdo</a>
<div class="grain" aria-hidden="true"></div>
<div class="scroll-progress" aria-hidden="true"></div>
<header class="navbar" id="navbar">
  <div class="container nav-inner">
    <a href="index.html" class="nav-logo-link" aria-label="Carlito Hamburguer, início"><img src="foto/logo2.webp" alt="" class="navbar-logo" width="600" height="385"></a>
    <nav class="nav-menu" id="nav-menu" aria-label="Principal"><ul class="nav-links">{li}</ul></nav>
    <div class="nav-acoes">
      <button class="btn-sacola" type="button" data-abrir-sacola aria-label="Abrir sacola">{SACOLA}<span class="sacola-txt">Sacola</span><b class="sacola-num" hidden>0</b></button>
      <button class="menu-toggle" id="menu-toggle" aria-label="Abrir menu" aria-expanded="false" aria-controls="nav-menu"><span></span><span></span><span></span></button>
    </div>
  </div>
</header>
<main id="conteudo">
{corpo}
</main>
<footer class="footer">
  <div class="container">
    <div class="footer-top">
      <div class="footer-brand"><img src="foto/logo2.webp" alt="Carlito Hamburguer" class="footer-logo" width="600" height="385" loading="lazy"><p>Hambúrgueres artesanais feitos na hora, na Vila Sofia.</p></div>
      <div class="footer-col"><h2>Páginas</h2><ul>{lf}</ul></div>
      <div class="footer-col"><h2>Contato</h2><ul><li><a href="tel:+{WHATS}">(11) 93239-9613</a></li><li><a href="https://wa.me/{WHATS}" target="_blank" rel="noopener noreferrer">WhatsApp</a></li><li><a href="{INSTA}" target="_blank" rel="noopener noreferrer">Instagram</a></li><li><a href="{MAPA}" target="_blank" rel="noopener noreferrer">R. Sócrates, 520</a></li></ul></div>
      <div class="footer-col"><h2>Horários</h2><ul><li>Domingo a quinta: 11h às 23h</li><li>Sexta e sábado: 11h à meia-noite</li><li class="open-status" data-status></li></ul></div>
    </div>
    <p class="aviso-demo">Demonstração feita por <a href="https://bruunios.com.br" target="_blank" rel="noopener noreferrer">Bruno Cicero</a>. Não é o site oficial do Carlito Hamburguer.</p>
  </div>
</footer>
<button class="barra-sacola" type="button" data-abrir-sacola hidden>{SACOLA}<span data-barra-txt></span><strong data-barra-total></strong></button>

<dialog class="gaveta" id="sacola" aria-labelledby="sacola-t">
  <div class="gaveta-topo"><h2 id="sacola-t">Sua sacola</h2><button type="button" class="fechar" data-fechar aria-label="Fechar sacola">{X}</button></div>
  <div class="gaveta-lista" data-lista data-lenis-prevent></div>
  <div class="gaveta-pe" data-pe hidden><p class="linha-total"><span>Total dos itens</span><strong data-total></strong></p><a class="btn-primary" href="pedido.html">Continuar o pedido</a><button type="button" class="btn-texto" data-fechar>Escolher mais itens</button></div>
</dialog>
<dialog class="detalhe" id="detalhe" aria-labelledby="det-nome">
  <button type="button" class="fechar" data-fechar aria-label="Fechar detalhes">{X}</button>
  <div class="det-foto" data-det-foto></div>
  <form class="det-corpo" method="dialog" data-det-form data-lenis-prevent>
    <h2 id="det-nome"></h2><p data-det-desc></p>
    <fieldset data-det-opcoes hidden><legend>Sabor do milkshake</legend><div class="opcoes"></div></fieldset>
    <label for="det-obs">Alguma observação?</label><input id="det-obs" maxlength="100" autocomplete="off" placeholder="Ex.: sem cebola">
    <div class="det-pe"><div class="qtd"><button type="button" data-q="-1" aria-label="Diminuir quantidade">−</button><output data-det-qtd>1</output><button type="button" data-q="1" aria-label="Aumentar quantidade">+</button></div><button class="btn-primary" type="submit">Adicionar <span data-det-total></span></button></div>
  </form>
</dialog>
<div class="aviso" role="status" aria-live="polite"></div>
<script src="js/vendor/gsap.min.js" defer></script>
<script src="js/vendor/ScrollTrigger.min.js" defer></script>
<script src="js/vendor/SplitText.min.js" defer></script>
<script src="js/vendor/lenis.min.js" defer></script>
<script src="js/cardapio-dados.js" defer></script>
<script src="js/site.js" defer></script>
<script src="js/sacola.js" defer></script>
</body>
</html>
''')

marq = ''.join(f'<span>{t}</span><i>★</i>' for t in ['Smash','Bacon','Cheddar','Artesanal','Feito na hora','Delivery'])
chamada = f'''<section class="contact-section"><div class="container"><div class="contact-box"><img src="foto/combo_burger.webp" alt="" class="contact-bg" width="900" height="900" loading="lazy">
<div class="contact-inner"><h2 class="contact-title"><span class="line"><span class="split-contact">Bateu a fome?</span></span><span class="line"><span class="split-contact gold">A gente resolve.</span></span></h2>
<p data-reveal>Monte a sacola aqui e mande tudo pronto no WhatsApp.</p><div class="contact-buttons" data-reveal><a href="cardapio.html" class="btn-primary magnetic">Montar meu pedido</a><a href="{INSTA}" target="_blank" rel="noopener noreferrer" class="btn-secondary">Ver o Instagram</a></div></div></div></div></section>'''

pagina('index.html','Carlito Hamburguer | Hambúrguer artesanal na Vila Sofia','Hambúrgueres artesanais feitos na hora na Vila Sofia, em São Paulo. Escolha, monte a sacola e peça pelo WhatsApp.',f'''
<section class="hero" id="inicio">
  <div class="hero-media" aria-hidden="true"><img src="foto/hero_burger.webp" alt="" class="hero-img" width="1400" height="1400" fetchpriority="high"></div>
  <canvas class="embers" aria-hidden="true"></canvas><div class="hero-overlay" aria-hidden="true"></div>
  <div class="container hero-content">
    <span class="hero-badge" data-hero>Hamburgueria artesanal na Vila Sofia</span>
    <h1 class="hero-title" aria-label="Carlito Hamburguer"><span class="script" data-hero aria-hidden="true">Sabor Irresistível</span><span class="line" aria-hidden="true"><span class="split">CARLITO</span></span><span class="line" aria-hidden="true"><span class="split gold">HAMBURGUER</span></span></h1>
    <p class="hero-desc" data-hero>Carne bovina de primeira, pão brioche e ingredientes frescos. Feito na hora, do jeito que você gosta.</p>
    <div class="hero-actions" data-hero><a href="cardapio.html" class="btn-primary magnetic">Montar meu pedido</a><a href="entrega.html" class="btn-secondary">Entrega e horários</a></div>
    <div class="hero-price" data-hero><span class="price-tag">Burgers a partir de R$ 28,90</span><span class="open-status" data-status></span></div>
  </div>
</section>
<div class="marquee" aria-hidden="true"><div class="marquee-track">{marq*2}</div></div>
<section class="menu-section"><div class="container">
  <div class="cab"><h2 data-reveal>Comece por <span class="script-inline">aqui</span></h2><a href="cardapio.html" class="btn-secondary" data-reveal>Ver cardápio completo</a></div>
  <div class="menu-grid">{''.join(cartao(i) for i in ['classico','smash','bacon','veggie'])}</div>
</div></section>
<section class="feature" aria-label="Bacon Monster"><div class="feature-pin"><div class="feature-media"><img src="foto/bacon_burger.webp" alt="Bacon Monster com bacon crocante e cheddar derretido" width="1400" height="1400" loading="lazy"><div class="feature-shade"></div></div>
  <div class="feature-text container"><span class="feature-kicker">O mais pedido da casa</span><h2 class="feature-title">Bacon<br>Monster</h2><p class="feature-desc">200g de carne, bacon crocante, cheddar, picles e barbecue defumado.</p><button type="button" class="btn-primary" data-add="bacon">Quero esse por R$ 34,90</button></div></div></section>
<section class="combo-faixa"><div class="container combo-grid">
  <div class="combo-foto" data-reveal><img src="foto/combo_burger.webp" alt="Burger com batata frita e refrigerante" width="900" height="900" loading="lazy"></div>
  <div><h2 data-reveal>Junte tudo num combo</h2>
  <ul class="combo-lista">{''.join(f'<li data-reveal><div><h3>{e(POR_ID[i][2])}</h3><p>{e(POR_ID[i][4].split(". ")[0].rstrip("."))}.</p></div><strong>{brl(POR_ID[i][3])}</strong><button type="button" class="mais" data-add="{i}" aria-label="Adicionar {e(POR_ID[i][2])} à sacola">+</button></li>' for i in ['combo-carlito','combo-smash','combo-familia'])}</ul></div>
</div></section>
<section class="passos-sec"><div class="container"><h2 data-reveal>Pedir leva três passos</h2><ol class="passos">
  <li data-reveal><h3>Monte a sacola</h3><p>Escolha os itens e diga se quer tirar algum ingrediente.</p></li><li data-reveal><h3>Diga onde você está</h3><p>Entrega ou retirada, e como prefere pagar.</p></li><li data-reveal><h3>Envie no WhatsApp</h3><p>O pedido chega escrito, com o total. A equipe confirma com você.</p></li></ol></div></section>
{chamada}''','p-inicio')

filtros = '<button class="menu-tab active" type="button" data-category="todos" aria-pressed="true">Tudo</button>' + ''.join(f'<button class="menu-tab" type="button" data-category="{c}" aria-pressed="false">{t}</button>' for c,t,_ in CATS)
grupos = ''.join(f'<section class="grupo" id="{c}" data-grupo="{c}"><div class="grupo-cab"><h2>{t}</h2><p>{d}</p></div><div class="menu-grid">{"".join(cartao(i[0]) for i in CARDAPIO if i[1]==c)}</div></section>' for c,t,d in CATS)
pagina('cardapio.html','Cardápio | Carlito Hamburguer','Burgers, combos, acompanhamentos e milkshakes do Carlito, com preço. Monte sua sacola e peça pelo WhatsApp.',f'''
<header class="topo"><div class="container"><h1>Cardápio</h1><p>Toque na foto para tirar um ingrediente ou deixar uma observação.</p></div></header>
<div class="filtro-barra"><div class="container filtro"><div class="menu-tabs" role="group" aria-label="Filtrar cardápio">{filtros}</div><label class="busca"><span class="so-leitor">Buscar no cardápio</span><input type="search" id="busca" placeholder="Buscar: bacon, cheddar…" autocomplete="off"></label></div></div>
<div class="container cardapio">{grupos}<p class="vazio" data-vazio hidden>Nada encontrado com esse nome. <button type="button" class="btn-texto" data-limpar>Ver o cardápio todo</button></p></div>''','p-cardapio')

CAMADAS = [('pao-base','Pão brioche','A base macia segura tudo sem desmanchar.'),('molho','Molho especial','O molho da casa.'),('alface','Alface','Fresca e crocante.'),('tomate','Tomate','Em fatias.'),('cebola','Cebola roxa','Em rodelas finas.'),('carne','180g de carne bovina','Feita na hora.'),('queijo','Cheddar','Derretido por cima da carne.'),('pao-topo','E o pão de cima','Carlito Clássico pronto.')]
onda = 'M95 0 q18 -20 36 0 t36 0 t36 0 t36 0 t36 0 t36 0 t36 0 t36 0 t36 0 t36 0 t25 0'
BURGER = f'''<svg class="montagem" viewBox="0 0 560 520" role="img" aria-label="Carlito Clássico em camadas"><ellipse cx="280" cy="470" rx="215" ry="18" fill="#000" opacity=".5"/>
<g data-c="pao-base"><path d="M90 400h380v22q0 42-48 42H138q-48 0-48-42Z" fill="#b8692a"/><path d="M90 400h380v12H90Z" fill="#f0cf96"/></g>
<g data-c="molho"><path d="M96 386h368q10 0 8 10t-22 8q-10 24-20 0h-70q-9 34-20 0H214q-10 22-20 0H108q-18 0-20-8t8-10Z" fill="#e08a3c"/></g>
<g data-c="alface"><path d="M78 366q20-22 40 0t40 0 40 0 40 0 40 0 40 0 40 0 40 0 40 0 44 0q8 22-18 24-20 14-40 0-20 14-40 0-20 14-40 0-20 14-40 0-20 14-40 0-20 14-40 0-20 14-40 0-20 14-40 0-20 14-40 0-24 0-26-24Z" fill="#5d9b34"/><path d="M84 366q18-18 36 0t40 0 40 0 40 0 40 0 40 0 40 0 40 0 40 0 38 0" fill="none" stroke="#9ccc58" stroke-width="6" stroke-linecap="round"/></g>
<g data-c="tomate"><rect x="104" y="334" width="168" height="24" rx="12" fill="#c5301f"/><rect x="288" y="334" width="168" height="24" rx="12" fill="#c5301f"/><path d="M122 342h132M306 342h132" stroke="#ef7a5c" stroke-width="5" stroke-linecap="round"/></g>
<g data-c="cebola"><path d="M112 326q38-20 76 0M206 326q38-20 76 0M298 326q38-20 76 0M384 326q34-20 68 0" fill="none" stroke="#8d3a78" stroke-width="11" stroke-linecap="round"/><path d="M118 322q32-14 64 0M212 322q32-14 64 0M304 322q32-14 64 0M390 322q28-14 56 0" fill="none" stroke="#e9c4de" stroke-width="4" stroke-linecap="round"/></g>
<g data-c="carne"><path d="M88 278q0-28 30-28h324q30 0 30 28v10q0 28-30 28H118q-30 0-30-28Z" fill="#4a2616"/><path d="M104 266q20-10 44-6t60-2 70 4 66-4 60 4 48 0" fill="none" stroke="#7a4427" stroke-width="7" stroke-linecap="round"/><g fill="#2d150b"><circle cx="150" cy="292" r="6"/><circle cx="222" cy="284" r="5"/><circle cx="300" cy="296" r="7"/><circle cx="372" cy="284" r="5"/><circle cx="426" cy="294" r="6"/></g></g>
<g data-c="queijo"><path d="M84 238h392l-14 16h-54l-22 40q-7 10-14 0l-22-40H226l-16 28q-7 10-14 0l-18-28h-80Z" fill="#f2a71b"/><path d="M84 238h392l-6 7H90Z" fill="#ffd15c"/></g>
<g data-c="pao-topo"><path d="M88 232q-4-138 192-138t192 138q0 8-10 8H98q-10 0-10-8Z" fill="#c8752f"/><path d="M130 168q32-52 118-56" fill="none" stroke="#eeb06a" stroke-width="13" stroke-linecap="round" opacity=".75"/><g fill="#f6e2b5"><ellipse cx="205" cy="140" rx="8" ry="4.500" transform="rotate(-24 205 140)"/><ellipse cx="262" cy="118" rx="8" ry="4.500"/><ellipse cx="322" cy="126" rx="8" ry="4.500" transform="rotate(18 322 126)"/><ellipse cx="290" cy="156" rx="8" ry="4.500" transform="rotate(-10 290 156)"/><ellipse cx="368" cy="154" rx="8" ry="4.500" transform="rotate(30 368 154)"/><ellipse cx="236" cy="176" rx="8" ry="4.500" transform="rotate(12 236 176)"/><ellipse cx="346" cy="188" rx="8" ry="4.500" transform="rotate(-18 346 188)"/><ellipse cx="410" cy="190" rx="8" ry="4.500" transform="rotate(34 410 190)"/><ellipse cx="160" cy="194" rx="8" ry="4.500" transform="rotate(-34 160 194)"/></g></g></svg>'''
pagina('casa.html','A casa | Carlito Hamburguer','Como o Carlito Clássico é montado, camada por camada, e o que a casa leva a sério: ingrediente fresco e preparo na hora.',f'''
<header class="topo topo-casa"><img src="foto/smash_burger.webp" alt="" width="900" height="900" class="topo-img"><div class="container"><h1>Hambúrguer artesanal, feito na hora</h1><p>Nascemos da paixão por hambúrguer de verdade. Cada receita é feita com carinho, com ingredientes frescos escolhidos todos os dias.</p></div></header>
<section class="monta"><div class="container"><h2>O Clássico, camada por camada</h2><div class="monta-grid"><div class="monta-fixo">{BURGER}</div><ol class="camadas">{''.join(f'<li data-camada="{c}"><h3>{t}</h3><p>{d}</p></li>' for c,t,d in CAMADAS)}</ol></div>
<div class="monta-fim"><p>Agora é só dar a mordida.</p><button type="button" class="btn-primary" data-add="classico">Adicionar o Clássico por R$ 28,90</button></div></div></section>
<section class="about-section"><div class="container about-grid"><div class="about-image" data-reveal><img src="foto/veggie_burger.webp" alt="Veggie Carlito com guacamole" width="900" height="900" loading="lazy"></div><div class="about-content"><h2 data-reveal>Também tem para quem não come carne</h2><p data-reveal>O Veggie Carlito é um hambúrguer de grão-de-bico com guacamole, rúcula, tomate seco e maionese de ervas.</p><div data-reveal><button type="button" class="btn-primary" data-add="veggie">Adicionar o Veggie por R$ 29,90</button></div>
<div class="stats"><div class="stat"><span class="stat-num"><span data-count="40">40</span><small>min</small></span><span class="stat-label">tempo médio de entrega</span></div><div class="stat"><span class="stat-num"><span data-count="5">5</span><small>km</small></span><span class="stat-label">de entrega grátis</span></div><div class="stat"><span class="stat-num"><span data-count="100">100</span><small>%</small></span><span class="stat-label">artesanal</span></div></div></div></div></section>
{chamada}''','p-casa')

DIAS = ['Domingo','Segunda','Terça','Quarta','Quinta','Sexta','Sábado']
hor = ''.join(f'<tr data-dia="{i}"><th scope="row">{d}</th><td>{"11h à meia-noite" if i>4 else "11h às 23h"}</td></tr>' for i,d in enumerate(DIAS))
FAQ = [('Como faço o pedido?','Escolha os itens no cardápio, abra a sacola e continue. No fim, o site abre o WhatsApp com o pedido já escrito. Você só envia, e a equipe confirma.'),
 ('A entrega é grátis?','Sim, em um raio de 5 km do restaurante. Se você estiver mais longe, pergunte pelo WhatsApp antes de pedir.'),
 ('Quanto tempo demora?','O tempo médio de entrega é de 40 minutos.'),
 ('Posso tirar um ingrediente?','Pode. Toque na foto do item e escreva na observação, por exemplo “sem cebola”.'),
 ('Tem opção sem carne?','Tem o Veggie Carlito, de grão-de-bico. Se você tem alergia, avise pelo WhatsApp antes de fazer o pedido.')]
pagina('entrega.html','Entrega, horários e contato | Carlito Hamburguer','Entrega grátis em até 5 km, horários de cada dia, endereço na Vila Sofia e WhatsApp do Carlito.',f'''
<header class="topo"><div class="container"><h1>Entrega e contato</h1><p class="status-g open-status" data-status></p></div></header>
<section class="onde"><div class="container onde-grid">
 <div class="onde-info"><h2>Entrega grátis em até 5 km</h2><p>Seu pedido chega em cerca de 40 minutos. Mais longe que isso? Chame no WhatsApp e a gente vê se consegue.</p>
 <address><strong>R. Sócrates, 520</strong><br>Vila Sofia, São Paulo, SP<br><a href="tel:+{WHATS}">(11) 93239-9613</a></address>
 <div class="onde-botoes"><a class="btn-whatsapp" href="https://wa.me/{WHATS}?text=Ol%C3%A1%2C%20Carlito!%20Tenho%20uma%20d%C3%BAvida." target="_blank" rel="noopener noreferrer">{ZAP} Tirar uma dúvida</a><a class="btn-secondary" href="{MAPA}" target="_blank" rel="noopener noreferrer">Abrir no mapa</a></div></div>
 <div class="raio" aria-hidden="true"><svg viewBox="0 0 480 480"><g fill="none" stroke="#d4a853"><circle cx="240" cy="240" r="215" stroke-opacity=".9" stroke-width="2" stroke-dasharray="6 9"/><circle cx="240" cy="240" r="145" stroke-opacity=".3"/><circle cx="240" cy="240" r="75" stroke-opacity=".3"/></g><g stroke="#f5f1ea" stroke-opacity=".12" stroke-width="7" fill="none" stroke-linecap="round"><path d="M52 150Q200 190 300 120T430 150M40 290Q170 250 250 300T440 300M150 48Q170 200 130 300T170 430M320 42Q290 170 340 270T300 436"/></g><circle class="pulso" cx="240" cy="240" r="30" fill="#c62828" opacity=".35"/><path d="M240 262c-18-20-28-34-28-48a28 28 0 0 1 56 0c0 14-10 28-28 48Z" fill="#e53935"/><circle cx="240" cy="213" r="10" fill="#fff"/><text x="240" y="50" text-anchor="middle" fill="#e8c97a" font-family="Oswald" font-size="22">5 km</text></svg></div>
</div></section>
<section class="horas"><div class="container horas-grid"><div><h2>Horários</h2><table>{hor}</table></div><div><h2>Dúvidas comuns</h2>{''.join(f'<details{" open" if k==0 else ""}><summary>{q}</summary><p>{r}</p></details>' for k,(q,r) in enumerate(FAQ))}</div></div></section>''','p-entrega')

pagina('pedido.html','Meu pedido | Carlito Hamburguer','Confira a sacola, diga se é entrega ou retirada e envie o pedido pelo WhatsApp do Carlito.',f'''
<header class="topo"><div class="container"><h1>Meu pedido</h1></div></header>
<div class="container pedido-grid">
 <section class="resumo"><h2>Sacola</h2><div data-lista></div><p class="linha-total" data-pe hidden><span>Total dos itens</span><strong data-total></strong></p></section>
 <form class="dados" id="dados" novalidate><h2>Seus dados</h2>
  <label for="p-nome">Seu nome</label><input id="p-nome" name="nome" autocomplete="name" maxlength="60" required><p class="erro" id="e-nome" hidden>Escreva seu nome.</p>
  <fieldset><legend>Como você quer receber?</legend><div class="opcoes"><label><input type="radio" name="modo" value="Entrega" checked><span>Entrega</span></label><label><input type="radio" name="modo" value="Retirada"><span>Retirar na loja</span></label></div></fieldset>
  <div data-endereco><label for="p-end">Endereço com número</label><input id="p-end" name="endereco" autocomplete="street-address" maxlength="140"><p class="erro" id="e-end" hidden>Escreva a rua, o número e o bairro.</p><label for="p-comp">Complemento ou referência <small>(opcional)</small></label><input id="p-comp" name="complemento" autocomplete="off" maxlength="80"></div>
  <p class="retira" data-retira hidden>Retirada na R. Sócrates, 520, Vila Sofia.</p>
  <fieldset><legend>Como prefere pagar?</legend><div class="opcoes"><label><input type="radio" name="pag" value="Pix" checked><span>Pix</span></label><label><input type="radio" name="pag" value="Cartão"><span>Cartão</span></label><label><input type="radio" name="pag" value="Dinheiro"><span>Dinheiro</span></label></div></fieldset>
  <div data-troco hidden><label for="p-troco">Troco para quanto? <small>(opcional)</small></label><input id="p-troco" name="troco" inputmode="decimal" autocomplete="off" maxlength="12" placeholder="Ex.: 100"></div>
  <a class="btn-whatsapp enviar" id="enviar" target="_blank" rel="noopener noreferrer" href="https://wa.me/{WHATS}">{ZAP} Enviar pedido no WhatsApp</a>
  <p class="nota">Nada é cobrado aqui. O WhatsApp abre com o pedido escrito, e a equipe confirma o valor e a entrega com você.</p>
  <details class="previa-msg"><summary>Ver a mensagem que será enviada</summary><pre data-msg></pre></details>
 </form></div>''','p-pedido')

dados = {i[0]: {'nome':i[2],'preco':i[3],'desc':i[4],'foto':foto(i,False),'opcoes':i[6],'aPartir':i[0]=='milkshake'} for i in CARDAPIO}
open('js/cardapio-dados.js','w').write('// Gerado por gerar.py. Não edite aqui.\nwindow.CARDAPIO = '+json.dumps(dados,ensure_ascii=False,indent=1)+';\nwindow.WHATS = "'+WHATS+'";\n')
print('ok', 'prévia' if PREVIA else 'final')
