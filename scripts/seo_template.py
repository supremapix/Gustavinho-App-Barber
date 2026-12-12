#!/usr/bin/env python3
"""Template SEO Gustavinho — replica fiel da index (Header/PageHeroHeader/Footer/MobileBottomBar).
Uso: importar build_page() ou rodar para regenerar as 2 páginas da leva 1.
Regra Omar 12/12: página gerada SEMPRE igual à index; conferir visualmente antes de entregar.
"""
import re, os

LOGO = "https://img.supremasite.com.br/logo-barberaria-cwb.webp"
WA = "https://wa.me/5541998384885?text=Ol%C3%A1%2C%20gostaria%20de%20agendar%20um%20hor%C3%A1rio%20na%20barbearia!"
CSS = """
*{box-sizing:border-box}html{scroll-behavior:smooth;background:#0f0f0f}
body{margin:0;background:#0f0f0f;color:#f4f4f5;font-family:'Plus Jakarta Sans',system-ui,sans-serif;font-size:17px;line-height:1.6;-webkit-font-smoothing:antialiased}
a{color:#d4af37}::selection{background:#d4af37;color:#0f0f0f}
.wrap{max-width:80rem;margin:0 auto;padding-left:1.25rem;padding-right:1.25rem}
@media(min-width:640px){.wrap{padding-left:1.5rem;padding-right:1.5rem}}
@media(min-width:1024px){.wrap{padding-left:2rem;padding-right:2rem}}
header.site{position:fixed;top:0;left:0;right:0;z-index:40;transition:all .3s;background:linear-gradient(to bottom,#0f0f0f,rgba(15,15,15,.8),transparent);padding:1rem 0}
header.site.scrolled{background:rgba(15,15,15,.95);backdrop-filter:blur(12px);border-bottom:1px solid #27272a;padding:.875rem 0;box-shadow:0 10px 15px rgba(0,0,0,.5)}
@media(min-width:640px){header.site{padding:1.25rem 0}header.site.scrolled{padding:.875rem 0}}
.hrow{display:flex;align-items:center;justify-content:space-between;height:3.5rem}
@media(min-width:640px){.hrow{height:4rem}}
.brand{display:flex;align-items:center;gap:.75rem;text-decoration:none}
.brand .ring{position:relative;width:2.5rem;height:2.5rem;border-radius:9999px;padding:2px;border:1px solid rgba(212,175,55,.6);flex-shrink:0}
@media(min-width:640px){.brand .ring{width:2.75rem;height:2.75rem}}
.brand .ring img{width:100%;height:100%;object-fit:contain;border-radius:9999px;background:#0f0f0f;display:block}
.brand .name{font-weight:600;font-size:1.125rem;letter-spacing:-.025em;color:#fff;line-height:1.2}
@media(min-width:640px){.brand .name{font-size:1.25rem}}
.brand .name b{color:#d4af37;font-weight:600}
.brand .sub{display:none;font-size:11px;color:#a1a1aa;letter-spacing:.05em;text-transform:uppercase;font-weight:500}
@media(min-width:640px){.brand .sub{display:block}}
nav.desk{display:none;align-items:center;gap:.75rem;font-size:.875rem;font-weight:500}
@media(min-width:1024px){nav.desk{display:flex}}
@media(min-width:1280px){nav.desk{gap:1.25rem}}
nav.desk a{color:#f4f4f5;text-decoration:none;transition:color .2s;white-space:nowrap}
nav.desk a:hover{color:#d4af37}
nav.desk a.guia{color:#e5c158}
.btn{display:inline-flex;align-items:center;justify-content:center;gap:.5rem;border-radius:.75rem;font-weight:900;text-decoration:none;transition:all .2s;box-shadow:0 4px 6px rgba(0,0,0,.3)}
.btn:active{transform:scale(.95)}
.btn-gold{background:#d4af37;color:#0f0f0f}.btn-gold:hover{background:#e5c158}
.btn-wa{background:#25D366;color:#0f0f0f;font-weight:800}.btn-wa:hover{background:#20bd5a}
.btn-dark{background:#27272a;color:#fff;border:1px solid #3f3f46;font-weight:700}.btn-dark:hover{background:#3f3f46;border-color:#d4af37}
.btn-head{padding:.625rem 1.25rem;font-size:.875rem}
.head-cta{display:none}@media(min-width:1024px){.head-cta{display:flex;align-items:center}}
.menu-btn{display:flex;align-items:center;gap:.5rem;padding:.5rem .75rem;background:none;border:0;cursor:pointer;min-height:44px;color:#fff;font-family:inherit}
.menu-btn span{font-weight:700;font-size:.75rem;text-transform:uppercase;letter-spacing:.1em;color:#d4af37}
@media(min-width:1024px){.menu-btn{display:none}}
.overlay{position:fixed;inset:0;z-index:50;background:rgba(10,10,11,.98);display:none;flex-direction:column;padding:1.25rem}
.overlay.open{display:flex}
.overlay a{color:#f4f4f5;text-decoration:none;font-size:1.25rem;font-weight:700;padding:.875rem 0;border-bottom:1px solid #27272a}
.overlay a:hover{color:#d4af37}
.overlay .close{align-self:flex-end;background:none;border:1px solid #d4af37;color:#d4af37;border-radius:.75rem;padding:.5rem 1rem;font-weight:800;cursor:pointer;font-family:inherit}
.hero{position:relative;padding-top:8rem;padding-bottom:3.5rem;overflow:hidden;background:#0a0a0b;border-bottom:1px solid rgba(39,39,42,.8);margin-bottom:3rem;box-shadow:0 25px 50px rgba(0,0,0,.5)}
.hero video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;object-position:center;opacity:.8;transform:scale(1.05);pointer-events:none}
@media(min-width:640px){.hero video{opacity:.85}}
.hero .shade1{position:absolute;inset:0;background:linear-gradient(to top,#0a0a0b,rgba(10,10,11,.4),rgba(10,10,11,.2))}
.hero .shade2{position:absolute;inset:0;background:linear-gradient(to right,rgba(10,10,11,.7),rgba(10,10,11,.4),transparent)}
.hero .glow{position:absolute;top:50%;left:5rem;transform:translateY(-50%);width:24rem;height:24rem;background:rgba(212,175,55,.1);border-radius:9999px;filter:blur(100px);pointer-events:none}
.hero .inner{position:relative;z-index:10}
.crumbs{display:inline-flex;flex-wrap:wrap;align-items:center;gap:.5rem;padding:.25rem .75rem;border-radius:.5rem;background:rgba(0,0,0,.4);backdrop-filter:blur(12px);border:1px solid rgba(255,255,255,.15);font-size:.75rem;color:#d4d4d8;margin-bottom:1.25rem;max-width:100%}
.crumbs a{color:#d4d4d8;text-decoration:none}.crumbs a:hover{color:#d4af37}
.crumbs .sep{color:#6b7280}.crumbs .cur{color:#d4af37;font-weight:700}
.badge{display:inline-flex;align-items:center;gap:.375rem;padding:.25rem .75rem;border-radius:9999px;background:rgba(0,0,0,.5);backdrop-filter:blur(12px);border:1px solid rgba(212,175,55,.4);font-size:11px;font-family:ui-monospace,monospace;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:#e5c158;box-shadow:0 4px 6px rgba(0,0,0,.3);margin-bottom:.75rem}
h1{font-size:1.5rem;font-weight:700;color:rgba(255,255,255,.95);letter-spacing:-.025em;line-height:1.375;margin:0 0 1rem;text-shadow:0 4px 16px rgba(0,0,0,.85)}
@media(min-width:640px){h1{font-size:2.25rem}}
@media(min-width:1024px){h1{font-size:3rem}}
.lead{font-size:1rem;color:rgba(229,229,229,.85);max-width:42rem;line-height:1.625;margin:0;text-shadow:0 2px 8px rgba(0,0,0,.8)}
@media(min-width:640px){.lead{font-size:1.125rem}}
.hero-ctas{display:flex;flex-wrap:wrap;gap:.75rem;margin-top:1.75rem}
.hero-ctas .btn{padding:1rem 1.5rem;font-size:1rem;min-height:52px}
main{padding-bottom:4rem}
.content{max-width:56rem}
img.heroimg{width:100%;height:auto;border-radius:1rem;border:1px solid rgba(212,175,55,.35);display:block;margin:0 0 2.5rem;box-shadow:0 25px 50px rgba(0,0,0,.5)}
h2{font-size:1.5rem;font-weight:700;color:#fff;letter-spacing:-.015em;line-height:1.2;margin:2.5rem 0 .75rem}
h2:first-child{margin-top:0}
p{color:#d4d4d8;margin:0 0 1rem}
details{background:#18181b;border:1px solid #27272a;border-radius:1rem;padding:1rem 1.25rem;margin:.625rem 0}
details summary{font-weight:700;color:#fff;cursor:pointer}
details p{margin:.75rem 0 0}
.card{background:#18181b;border:2px solid rgba(212,175,55,.4);border-radius:1rem;padding:1.5rem;margin-top:2.5rem;box-shadow:0 20px 25px rgba(0,0,0,.4)}
@media(min-width:640px){.card{padding:2rem}}
.card h2{margin-top:0}
.card .row{display:flex;flex-wrap:wrap;gap:.75rem;margin-top:1.25rem}
.card .btn{padding:1rem 1.5rem;font-size:1rem;min-height:52px}
footer.site{position:relative;background:#121214;color:#f4f4f5;border-top:2px solid #27272a;padding-top:3.5rem;padding-bottom:7rem}
@media(min-width:1024px){footer.site{padding-bottom:4rem}}
.fbanner{margin-bottom:3rem;background:#18181b;border:2px solid rgba(212,175,55,.4);border-radius:1rem;padding:1.5rem;display:flex;flex-direction:column;gap:1.5rem;box-shadow:0 20px 25px rgba(0,0,0,.4)}
@media(min-width:640px){.fbanner{padding:2rem}}
@media(min-width:768px){.fbanner{flex-direction:row;align-items:center;justify-content:space-between}}
.fbanner .k{font-size:.75rem;text-transform:uppercase;letter-spacing:.1em;font-weight:800;color:#d4af37}
.fbanner h3{font-size:1.25rem;font-weight:700;color:#fff;margin:.25rem 0;line-height:1.25}
@media(min-width:640px){.fbanner h3{font-size:1.5rem}}
.fbanner p{font-size:1rem;color:#d4d4d8;max-width:36rem;margin:0}
.fbtns{display:flex;flex-direction:column;gap:.75rem;width:100%}
@media(min-width:640px){.fbtns{flex-direction:row}}
@media(min-width:768px){.fbtns{width:auto}}
.fbtns .btn{padding:1rem 1.5rem;font-size:1rem;min-height:52px;white-space:nowrap}
.fgrid{display:grid;grid-template-columns:1fr;gap:2.5rem;padding-bottom:3rem;border-bottom:1px solid #27272a}
@media(min-width:768px){.fgrid{grid-template-columns:repeat(2,1fr)}}
@media(min-width:1024px){.fgrid{grid-template-columns:repeat(5,1fr)}.fbrand{grid-column:span 2}}
.fbrand{display:flex;flex-direction:column;gap:1.25rem}
.fbrand .flogo{display:flex;align-items:center;gap:.875rem;text-decoration:none;width:fit-content}
.fbrand .flogo img{width:3.5rem;height:3.5rem;object-fit:contain;border-radius:9999px;border:2px solid #d4af37;padding:2px;background:#0f0f0f}
.fbrand .fname{font-weight:700;font-size:1.25rem;letter-spacing:-.025em;color:#fff;display:block;line-height:1.2}
@media(min-width:640px){.fbrand .fname{font-size:1.5rem}}
.fbrand .fname b{color:#d4af37}
.fbrand .fsub{font-size:.75rem;color:#a1a1aa;font-weight:500;letter-spacing:.05em;text-transform:uppercase}
.fbrand p{font-size:1rem;max-width:28rem;margin:0}
.qr{display:flex;align-items:center;gap:1rem;background:#18181b;border:1px solid rgba(212,175,55,.4);padding:1rem;border-radius:.75rem;width:fit-content;text-decoration:none}
.qr img{width:3.5rem;height:3.5rem;object-fit:contain;border-radius:.5rem;background:#fff;padding:.25rem;border:1px solid #d4af37}
.qr .a{font-size:.75rem;font-weight:700;color:#d4af37;text-transform:uppercase;letter-spacing:.05em;display:block}
.qr .b{font-size:.875rem;font-weight:800;color:#fff;display:block}
.qr .c{font-size:.75rem;color:#a1a1aa;display:block}
.fcol h3{font-size:.75rem;text-transform:uppercase;font-weight:800;letter-spacing:.05em;color:#d4af37;margin:0 0 .75rem}
.fcol ul{list-style:none;margin:0;padding:0;display:flex;flex-direction:column;gap:.75rem;font-size:1rem;color:#d4d4d8}
.fcol a{color:#d4d4d8;text-decoration:none;font-weight:500}
.fcol a:hover{color:#fff}
.fcol a.gold{color:#d4af37;font-weight:700}
.fcol .chev{color:#d4af37;font-weight:700}
.fcol .info{display:flex;flex-direction:column;gap:.875rem;font-size:1rem;color:#d4d4d8}
.fcol .info b{color:#fff}
.fcol .muted{font-size:.875rem;color:#a1a1aa}
.femail{margin-top:2rem;border-radius:1rem;border:1px solid rgba(212,175,55,.5);background:#18181b;padding:1.5rem 1rem;text-align:center}
@media(min-width:640px){.femail{padding-left:2rem;padding-right:2rem}}
.femail h3{font-size:.75rem;font-weight:800;text-transform:uppercase;letter-spacing:.05em;color:#d4af37;margin:0}
.femail .mail{margin:.5rem 0 0;font-size:1.125rem;font-weight:700;color:#fff;word-break:break-word}
@media(min-width:640px){.femail .mail{font-size:1.25rem}}
.femail .btn{margin-top:1rem;padding:.75rem 1.5rem;min-height:48px;width:100%}
@media(min-width:640px){.femail .btn{width:auto}}
.fbottom{padding-top:2rem;display:flex;flex-direction:column;align-items:center;justify-content:space-between;gap:1rem;font-size:.875rem;color:#a1a1aa;text-align:center}
@media(min-width:640px){.fbottom{flex-direction:row;text-align:left}}
.fbottom .r{display:flex;align-items:center;gap:1rem;font-size:.75rem;flex-wrap:wrap;justify-content:center}
.fbottom a{color:#d4af37;font-weight:600;text-decoration:none}
.suprema{margin-top:2rem;padding-top:1.25rem;border-top:1px solid rgba(201,162,39,.2);display:flex;justify-content:center}
.suprema a{display:inline-flex;align-items:center;justify-content:center;gap:.75rem;border-radius:9999px;border:1px solid rgba(201,162,39,.35);background:rgba(0,0,0,.4);padding:.625rem 1.25rem;font-size:.75rem;color:#a3a3a3;text-decoration:none;backdrop-filter:blur(4px)}
@media(min-width:640px){.suprema a{font-size:.875rem}}
.suprema .div{height:1rem;width:1px;background:rgba(212,175,55,.3)}
.suprema .nm{font-weight:600;color:#d4af37}
.suprema img{height:17px;width:auto;object-fit:contain;opacity:.9}
nav.bottombar{position:fixed;bottom:0;left:0;right:0;z-index:40;background:#121214;border-top:1px solid #27272a;height:68px;box-shadow:0 -10px 25px rgba(0,0,0,.5);padding-bottom:env(safe-area-inset-bottom)}
@media(min-width:1024px){nav.bottombar{display:none}}
nav.bottombar .grid{display:grid;grid-template-columns:repeat(5,1fr);align-items:center;height:100%;max-width:32rem;margin:0 auto;padding:0 .25rem}
nav.bottombar a{display:flex;flex-direction:column;align-items:center;justify-content:center;padding:.25rem 0;text-decoration:none;color:#a1a1aa;min-height:48px;height:100%;font-size:11px;font-weight:500;line-height:1}
nav.bottombar a svg{width:1.25rem;height:1.25rem;margin-bottom:.25rem}
nav.bottombar a.wa{color:#25D366}
nav.bottombar a.book{background:#d4af37;color:#0f0f0f;border-radius:.75rem;font-weight:900;height:52px;margin:.25rem 0;box-shadow:0 10px 15px rgba(0,0,0,.4);text-transform:uppercase;font-size:10px;letter-spacing:-.025em}
nav.bottombar a.book svg{color:#0f0f0f;margin-bottom:2px}
:focus-visible{outline:2px solid #d4af37;outline-offset:2px}
"""

NAV = [("/", "Início"), ("/servicos", "Serviços"), ("/precos", "Preços"), ("/planos", "Planos"),
       ("/resultados", "Resultados"), ("/bairros", "Bairros"), ("/blog", "Blog"), ("/localizacao", "Localização")]

def header():
    links = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    links += '<a class="guia" href="/guias/minoxidil-topico.pdf" target="_blank" rel="noopener noreferrer">Guia Minoxidil</a>'
    menu = "".join(f'<a href="{h}">{t}</a>' for h, t in NAV)
    menu += f'<a href="/agendar">Agendar Horário</a><a href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp</a>'
    return f"""<header class="site" id="siteHeader"><div class="wrap hrow">
<a class="brand" href="/" aria-label="Gustavinho do Corte - Página Inicial"><span class="ring"><img src="{LOGO}" alt="Gustavinho do Corte" loading="eager"></span><span><span class="name">Gustavinho <b>do Corte</b></span><span class="sub">Barbearia no CIC • Curitiba</span></span></a>
<nav class="desk" aria-label="Navegação principal">{links}</nav>
<div class="head-cta"><a class="btn btn-gold btn-head" href="/agendar">Agendar</a></div>
<button class="menu-btn" id="menuOpen" aria-label="Abrir Menu de Navegação"><span>MENU</span><svg width="20" height="20" viewBox="0 0 24 24" fill="none" stroke="#d4af37" stroke-width="2" stroke-linecap="round"><path d="M4 6h16M4 12h16M4 18h16"/></svg></button>
</div></header>
<div class="overlay" id="mobileMenu"><button class="close" id="menuClose">Fechar</button>{menu}</div>"""

def hero(crumb, badge, h1, lead):
    return f"""<div class="hero"><video autoplay loop muted playsinline src="https://img.supremasite.com.br/gusta/video-barber.mp4"></video><div class="shade1"></div><div class="shade2"></div><div class="glow"></div>
<div class="wrap inner"><div class="crumbs"><a href="/">Início</a><span class="sep">/</span><span class="cur">{crumb}</span></div>
<div><span class="badge">✦ {badge}</span></div><h1>{h1}</h1><p class="lead">{lead}</p>
<div class="hero-ctas"><a class="btn btn-gold" href="/agendar">Agendamento online</a><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener noreferrer">Agendar no WhatsApp</a></div>
</div></div>"""

def footer():
    return f"""<footer class="site"><div class="wrap">
<div class="fbanner"><div><span class="k">Atendimento no CIC Curitiba</span><h3>Agendamento Online ou por Telefone</h3><p>Agende pelo sistema online em poucos cliques ou tire dúvidas direto no WhatsApp e ligação.</p></div>
<div class="fbtns"><a class="btn btn-gold" href="/agendar">Agendar no Sistema</a><a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener noreferrer">WhatsApp</a><a class="btn btn-dark" href="tel:5541998384885">Ligar</a></div></div>
<div class="fgrid">
<div class="fbrand"><a class="flogo" href="/"><img src="{LOGO}" alt="Gustavinho do Corte Logo Oficial"><span><span class="fname">Gustavinho <b>do Corte</b></span><span class="fsub">Barbearia no CIC • Curitiba</span></span></a>
<p>Corte masculino, barba na navalha com toalha quente, selagem, platinado e planos mensais no coração do CIC. Agendamento ágil e direto pelo WhatsApp.</p>
<a class="qr" href="https://g.page/r/CbmVBLZwTYenEBM/review" target="_blank" rel="noopener noreferrer"><img src="https://img.supremasite.com.br/gustavinho.png" alt="QR Code Avaliação Google"><span><span class="a">Avalie no Google Maps</span><span class="b">★ 5.0 no Google (+150 avaliações)</span><span class="c">Clique ou escaneie o QR Code</span></span></a></div>
<div class="fcol"><h3>Serviços &amp; Agendamento</h3><ul>
<li><a class="gold" href="/agendar">Agendar Horário</a></li>
<li><a href="/precos"><span class="chev">›</span> Tabela de Preços</a></li>
<li><a href="/servicos"><span class="chev">›</span> Todos os Serviços</a></li>
<li><a href="/planos"><span class="chev">›</span> Planos Mensais</a></li>
<li><a href="/resultados"><span class="chev">›</span> Galeria de Cortes</a></li>
<li><a href="/guias/minoxidil-topico.pdf" target="_blank" rel="noopener noreferrer"><span class="chev">›</span> Guia de minoxidil (PDF)</a></li>
<li><a href="/faq"><span class="chev">›</span> Perguntas Frequentes</a></li></ul></div>
<div class="fcol"><h3>Endereço no CIC</h3><div class="info">
<span><b>Gustavinho do Corte</b><br>Rua Desembargador Cid Campelo, 5212<br>CIC, Curitiba — PR</span>
<span><b>Segunda a Sábado</b><br><span class="muted">09:00 às 19:00</span></span>
<a class="gold" href="/localizacao">Ver Mapa e Como Chegar →</a></div></div>
<div class="fcol"><h3>Falar Conosco</h3><ul>
<li><a href="{WA}" target="_blank" rel="noopener noreferrer"><b>WhatsApp: (41) 99838-4885</b></a></li>
<li><a href="tel:5541998384885">Ligar: (41) 99838-4885</a></li>
<li><a href="/sobre"><span class="chev">›</span> Sobre o Gustavinho</a></li>
<li><a href="/barbearia-no-cic"><span class="chev">›</span> Atendimento CIC Curitiba</a></li></ul></div>
</div>
<section class="femail"><h3>Fale com a barbearia por e-mail</h3><p class="mail">contato@barbeiro.curitiba.br</p><a class="btn btn-gold" href="mailto:contato@barbeiro.curitiba.br">Enviar e-mail</a></section>
<div class="fbottom"><div>© 2026 Gustavinho do Corte • Barbearia no CIC Curitiba</div>
<div class="r"><span>Rua Desembargador Cid Campelo, 5212 — CIC</span><span>•</span><a href="https://share.google/2TIynyo3cCeQuoaof" target="_blank" rel="noopener noreferrer">Abrir no Google Maps</a></div></div>
<div class="suprema"><a href="https://supremasite.com.br" target="_blank" rel="noopener noreferrer" aria-label="Site desenvolvido pela Suprema Sites Express"><span>Site desenvolvido por</span><span class="div"></span><span class="nm">Suprema Sites Express</span><img src="https://img.supremamidia.com/suprema-img.png" alt="Suprema Sites Express" loading="lazy" referrerpolicy="no-referrer"></a></div>
</div></footer>
<nav class="bottombar" aria-label="Barra de Navegação Rápida"><div class="grid">
<a href="/" aria-label="Ir para a página inicial"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="m3 9 9-7 9 7v11a2 2 0 0 1-2 2H5a2 2 0 0 1-2-2z"/></svg>Início</a>
<a href="/precos" aria-label="Ver tabela de preços completa"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M12 2H2v10l9.3 9.3a1 1 0 0 0 1.4 0l8.6-8.6a1 1 0 0 0 0-1.4z"/><circle cx="7" cy="7" r="1.5"/></svg>Preços</a>
<a class="book" href="/agendar" aria-label="Agendar horário online pelo sistema"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round"><rect x="3" y="4" width="18" height="18" rx="2"/><path d="M16 2v4M8 2v4M3 10h18"/></svg>Agendar</a>
<a class="wa" href="{WA}" target="_blank" rel="noopener noreferrer" aria-label="Falar no WhatsApp (41) 99838-4885"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M21 11.5a8.38 8.38 0 0 1-.9 3.8 8.5 8.5 0 0 1-7.6 4.7 8.38 8.38 0 0 1-3.8-.9L3 21l1.9-5.7a8.38 8.38 0 0 1-.9-3.8 8.5 8.5 0 0 1 4.7-7.6 8.38 8.38 0 0 1 3.8-.9h.5a8.48 8.48 0 0 1 8 8v.5z"/></svg>WhatsApp</a>
<a href="tel:5541998384885" aria-label="Ligar por telefone para (41) 99838-4885"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"><path d="M22 16.92v3a2 2 0 0 1-2.18 2 19.79 19.79 0 0 1-8.63-3.07 19.5 19.5 0 0 1-6-6 19.79 19.79 0 0 1-3.07-8.67A2 2 0 0 1 4.11 2h3a2 2 0 0 1 2 1.72c.13.96.36 1.9.7 2.81a2 2 0 0 1-.45 2.11L8.09 9.91a16 16 0 0 0 6 6l1.27-1.27a2 2 0 0 1 2.11-.45c.91.34 1.85.57 2.81.7A2 2 0 0 1 22 16.92z"/></svg>Ligar</a>
</div></nav>
<script>
var h=document.getElementById('siteHeader');
addEventListener('scroll',function(){{h.classList.toggle('scrolled',scrollY>20)}},{{passive:true}});
var m=document.getElementById('mobileMenu');
document.getElementById('menuOpen').onclick=function(){{m.classList.add('open')}};
document.getElementById('menuClose').onclick=function(){{m.classList.remove('open')}};
</script>"""

def build_page(old_html, crumb, badge):
    head = old_html[:old_html.find("</head>")]
    # troca style antigo pelo CSS da index + fontes iguais à home
    head = re.sub(r"<style>.*?</style>", "", head, flags=re.S)
    head = re.sub(r'<link rel="preconnect"[^>]*><link href="https://fonts\.googleapis[^>]*>', "", head)
    head += ('<link rel="preconnect" href="https://fonts.googleapis.com">'
             '<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>'
             '<link href="https://fonts.googleapis.com/css2?family=Cinzel:wght@600;700;800;900&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">'
             f"<style>{CSS}</style>")
    body = old_html[old_html.find("<main>")+6:old_html.find("</main>")]
    h1 = re.search(r"<h1>(.*?)</h1>", body, re.S).group(1)
    lead = re.search(r"</h1><p>(.*?)</p>", body, re.S).group(1)
    rest = body[body.find("</p>", body.find("</h1>"))+4:]
    # remove CTAs antigos (hero já tem os da index) e card final vira card padrão
    rest = re.sub(r'<p><a class="cta".*?</p>', "", rest, count=1, flags=re.S)
    rest = rest.replace('<img class="hero"', '<img class="heroimg"')
    rest = rest.replace('<a class="cta" href="https://wa.me/5541998384885?text=Ol%C3%A1!%20Vi%20o%20site%20e%20quero%20agendar%20um%20hor%C3%A1rio%20na%20Gustavinho%20do%20Corte.">Chamar no WhatsApp</a><a class="cta cta2" href="/precos">Ver preços</a>',
                        f'<a class="btn btn-wa" href="{WA}" target="_blank" rel="noopener noreferrer">Chamar no WhatsApp</a><a class="btn btn-dark" href="/precos">Ver preços</a>')
    rest = rest.replace('<p><a class="btn', '<div class="row"><a class="btn').replace('Ver preços</a></p>', 'Ver preços</a></div>')
    return (head + '</head><body class="dark">' + header() + hero(crumb, badge, h1, lead)
            + f'<main><div class="wrap"><div class="content">{rest}</div></div></main>' + footer() + "</body></html>")

if __name__ == "__main__":
    base = os.path.expanduser("~/workspace/gustavinho-layout-fix")
    pages = [
        ("/tmp/gusta/repo/public__barbeiro-perto-de-mim__index.html", "Barbeiro perto de mim", "Barbearia no CIC e região",
         f"{base}/public/barbeiro-perto-de-mim/index.html"),
        ("/tmp/gusta/repo/public__barbearia-no-cic-e-regiao__index.html", "Barbearia no CIC e região", "Raio de 10 km do CIC",
         f"{base}/public/barbearia-no-cic-e-regiao/index.html"),
    ]
    for src, crumb, badge, dest in pages:
        out = build_page(open(src).read(), crumb, badge)
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        open(dest, "w").write(out)
        print(dest, len(out))
