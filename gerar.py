#!/usr/bin/env python3
"""Gera index.html + sitemap.xml + robots.txt a partir de ofertas.json (v2).

Uso: python3 gerar.py
Atualize ofertas.json (nome, preco, nota, link, imagem, alt, blog) e rode de novo.
SEO: title/description otimizados, canonical, OG/Twitter, JSON-LD
(WebSite, Organization, ItemList/Product/Offer, FAQPage), sitemap e robots.
"""
import json, os, html, re
from datetime import datetime

BASE = os.path.dirname(os.path.abspath(__file__))
SITE = "https://jeomasio.github.io/"
data = json.load(open(os.path.join(BASE, "ofertas.json"), encoding="utf-8"))
ofertas = data["ofertas"]
faq = data["faq"]
conf = data["ultima_conferencia"]
conf_iso = datetime.strptime(conf, "%d/%m/%Y").strftime("%Y-%m-%d")

TITLE = "Achadinhos Shopee Hoje: Preço Conferido | Achadinhos da Pia"
DESCRIPTION = ("Achadinhos da Shopee com preço conferido hoje: casa, cozinha e beleza "
               "abaixo de R$ 40, com nota e avaliações reais. Toque e garanta o seu antes que mude!")

def brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def pct_off(o):
    if o.get("preco_de"):
        return round((1 - o["preco"] / o["preco_de"]) * 100)
    return 0

menor_preco = min(o["preco"] for o in ofertas)
mais_avaliacoes = max(o.get("avaliacoes_num", 0) for o in ofertas)

def badge_dados(o):
    """Badge só quando sustentado pelos dados reais do JSON."""
    if o["preco"] == menor_preco:
        return '<span class="badge-dados">Menor preço</span>'
    if o.get("avaliacoes_num") and o["avaliacoes_num"] == mais_avaliacoes:
        return '<span class="badge-dados">Mais avaliações</span>'
    return ""

def card(o, idx):
    de = economia = badge_off = faixa = ""
    if o.get("preco_de"):
        de = f'<span class="preco-de">{brl(o["preco_de"])}</span>'
        badge_off = f'<span class="badge-off">-{pct_off(o)}%</span>'
        economia = f'<span class="economia">Você economiza {brl(o["preco_de"] - o["preco"])}</span>'
    if o.get("preco_faixa"):
        faixa = f'<span class="preco-faixa">{html.escape(o["preco_faixa"])}</span>'
    total = f'<span class="preco-total">{html.escape(o["total_final"])}</span>' if o.get("total_final") else ""
    entrega = f'<span class="entrega">{html.escape(o["entrega"])}</span>' if o.get("entrega") else ""
    prova = o.get("avaliacoes") or o.get("vendidos") or ""
    prova_txt = f' <span>· {html.escape(prova)}</span>' if prova else ""
    prefixo = f'<span class="preco-prefixo">{html.escape(o["preco_prefixo"])}</span>' if o.get("preco_prefixo") else ""
    blog = ""
    if o.get("blog"):
        blog = (f'\n          <a class="card-blog" href="{o["blog"]}" target="_blank" rel="noopener">'
                f'{html.escape(o.get("blog_texto", "Review completo no blog"))} →</a>')
    loading = 'loading="eager" fetchpriority="high"' if idx == 0 else 'loading="lazy"'
    return f"""      <article class="card">
        <a class="card-img" href="{o['link']}" target="_blank" rel="nofollow sponsored noopener" aria-label="Ver {html.escape(o['nome'])} na Shopee">
          <img src="{o['imagem']}" alt="{html.escape(o['alt'])}" {loading} width="800" height="600">
          {badge_off}
          <span class="badges-esq">{badge_dados(o)}<span class="badge-selo">{html.escape(o['selo'])}</span></span>
        </a>
        <div class="card-body">
          <h3>{html.escape(o['nome'])}</h3>
          <p class="card-desc">{html.escape(o['descricao'])}</p>
          <p class="card-nota"><span class="estrelas" role="img" aria-label="Nota {o['nota']} de 5">★★★★★</span> <strong>{o['nota']}</strong>{prova_txt}</p>
          <p class="card-preco">{prefixo}{de}<strong>{brl(o['preco'])}</strong>{economia}{total}{entrega}{faixa}</p>
          <a class="btn-shopee" href="{o['link']}" target="_blank" rel="nofollow sponsored noopener">{html.escape(o.get('cta', 'Ver na Shopee'))} →</a>{blog}
        </div>
      </article>"""

cards = "\n".join(card(o, i) for i, o in enumerate(ofertas))

def faq_html():
    items = []
    for i, f in enumerate(faq):
        aberto = " open" if i == 0 else ""
        items.append(f"""      <details class="faq-item"{aberto}>
        <summary>{html.escape(f['pergunta'])}</summary>
        <p>{f['resposta']}</p>
      </details>""")
    return "\n".join(items)

def texto_puro(s):
    return re.sub(r"<[^>]+>", "", s)

produtos_ld = []
for i, o in enumerate(ofertas, 1):
    produtos_ld.append({
        "@type": "ListItem",
        "position": i,
        "item": {
            "@type": "Product",
            "name": o["nome"],
            "image": SITE + o["imagem"],
            "description": o["descricao"],
            "offers": {
                "@type": "Offer",
                "url": o["link"],
                "priceCurrency": "BRL",
                "price": f"{o['preco']:.2f}",
                "availability": "https://schema.org/InStock",
            },
        },
    })
    if o.get("avaliacoes_num"):
        produtos_ld[-1]["item"]["aggregateRating"] = {
            "@type": "AggregateRating",
            "ratingValue": o["nota"].replace(",", "."),
            "ratingCount": o["avaliacoes_num"],
            "bestRating": "5",
        }

jsonld = {
    "@context": "https://schema.org",
    "@graph": [
        {
            "@type": "WebSite",
            "@id": SITE + "#website",
            "url": SITE,
            "name": "Achadinhos da Pia",
            "description": DESCRIPTION,
            "inLanguage": "pt-BR",
            "publisher": {"@id": SITE + "#organizacao"},
        },
        {
            "@type": "Organization",
            "@id": SITE + "#organizacao",
            "name": "Achadinhos da Pia",
            "url": SITE,
            "logo": SITE + "img/logo.png",
            "sameAs": [
                "https://www.instagram.com/achadinhosdapia1",
                "https://www.youtube.com/@achadinhosdapiaoficial",
                "https://www.tiktok.com/@arquivossecretos2026",
                "https://t.me/achadinhosdapia",
                "https://achadinhosdapia.blogspot.com/",
            ],
        },
        {
            "@type": "ItemList",
            "@id": SITE + "#ofertas",
            "name": "Achadinhos da Shopee com preço conferido hoje",
            "numberOfItems": len(ofertas),
            "itemListElement": produtos_ld,
        },
        {
            "@type": "FAQPage",
            "@id": SITE + "#faq",
            "mainEntity": [
                {
                    "@type": "Question",
                    "name": f["pergunta"],
                    "acceptedAnswer": {"@type": "Answer", "text": texto_puro(f["resposta"])},
                }
                for f in faq
            ],
        },
    ],
}
jsonld_str = json.dumps(jsonld, ensure_ascii=False, indent=2)

hero = next((o for o in ofertas if o["nome"].startswith("Vela")), max(ofertas, key=pct_off))  # vela: hero de Natal (-55%)

page = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{TITLE}</title>
<meta name="description" content="{DESCRIPTION}">
<link rel="canonical" href="{SITE}">
<meta name="robots" content="index, follow">
<meta name="google-site-verification" content="077fVLxx0TKiiR8JTdfdXsu5PCQL2ZlqP7C5xJPo6sA" />
<meta name="author" content="Achadinhos da Pia">
<link rel="icon" href="img/favicon.ico" sizes="16x16 32x32 48x48">
<link rel="apple-touch-icon" href="img/apple-touch-icon.png">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Achadinhos da Pia">
<meta property="og:title" content="{TITLE}">
<meta property="og:description" content="{DESCRIPTION}">
<meta property="og:url" content="{SITE}">
<meta property="og:image" content="{SITE}img/logo.png">
<meta property="og:image:width" content="512">
<meta property="og:image:height" content="512">
<meta property="og:image:alt" content="Logo da Achadinhos da Pia — apresentadora com asas douradas e sacola de achadinhos da Shopee">
<meta property="og:locale" content="pt_BR">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{TITLE}">
<meta name="twitter:description" content="{DESCRIPTION}">
<meta name="twitter:image" content="{SITE}img/logo.png">
<meta name="theme-color" content="#ee4d2d">
<link rel="preload" as="image" href="{hero['imagem']}" fetchpriority="high">
<link rel="stylesheet" href="style.css">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-EE36QKPS5R"></script>
<script>
window.dataLayer = window.dataLayer || [];
function gtag(){{dataLayer.push(arguments);}}
gtag('js', new Date());
gtag('config', 'G-EE36QKPS5R');
document.addEventListener('click', function(e){{
var a = e.target.closest('a'); if(!a) return;
var href = a.getAttribute('href') || '';
if (href.indexOf('s.shopee.com.br') > -1) {{
var card = a.closest('article');
var nome = card? (card.querySelector('h3')||{{}}).textContent: 'hero';
gtag('event', 'offer_click', {{produto: (nome||'').trim(), destino: href}});
}} else if (href.indexOf('pay.kiwify.com.br') > -1) {{
gtag('event', 'guia_click');
}} else if (href.indexOf('chat.whatsapp.com') > -1 || href.indexOf('t.me/') > -1) {{
gtag('event', 'canal_click', {{destino: href}});
}}
}});
</script>
<script type="application/ld+json">
{jsonld_str}
</script>
</head>
<body>

<header class="topo">
  <nav class="nav container" aria-label="Navegação principal">
    <a class="marca" href="{SITE}">
      <img class="logo" src="img/logo.png" alt="Logo da Achadinhos da Pia — apresentadora com asas douradas e sacola de achadinhos da Shopee" width="200" height="200">
      <span>Achadinhos da Pia</span>
    </a>
    <ul class="nav-links">
      <li><a href="#ofertas">Ofertas</a></li>
      <li><a href="#guia">Guia</a></li>
      <li><a href="#canais">Canais</a></li>
      <li><a href="#faq">Dúvidas</a></li>
    </ul>
  </nav>

  <div class="hero container">
    <div class="hero-texto">
      <h1>Achadinhos da Shopee com preço conferido hoje</h1>
      <p class="hero-sub">Produtos baratos da Shopee de <strong>casa e cozinha</strong>, beleza e decoração — preço, nota e avaliações conferidos um a um em <strong>{conf}</strong>. Só entra aqui o que vale a pena de verdade.</p>
      <div class="hero-ctas">
        <a class="btn-hero" href="#ofertas">Ver ofertas de hoje ↓</a>
        <a class="btn-hero-sec" href="https://muse.ai/s/jogo-de-girar-e-ganhar-cupom-sxs7c0p2nh8xg/lU9ZgZ1um4VfqjL1QHOewRPBy8GYlw4982MwBHevjEI" target="_blank" rel="noopener">🎮 Jogar grátis</a>
      </div>
      <ul class="selos" aria-label="Garantias">
        <li>🛡️ Compra protegida pela Shopee</li>
        <li>✅ Links verificados</li>
        <li>💬 Sem pegadinha</li>
      </ul>
    </div>
    <a class="hero-img" href="{hero['link']}" target="_blank" rel="nofollow sponsored noopener" aria-label="Ver {html.escape(hero['nome'])} na Shopee">
      <img src="{hero['imagem']}" alt="{html.escape(hero['alt'])}" width="800" height="600" fetchpriority="high">
      <span class="hero-selo">-{pct_off(hero)}% · a partir de {brl(hero['preco'])} · conferido {conf}</span>
    </a>
  </div>

  <div class="faixa-urgencia">
    <div class="container">⏰ Preços e janelas de entrega conferidos em {conf} — reconfirme o total no anúncio, a Shopee pode mudar a qualquer momento. 🚚 Nenhum item abaixo tem entrega garantida antes do Natal: confira a janela do seu CEP.</div>
  </div>
</header>

<main class="container">

  <section id="jogo" aria-labelledby="jogo-titulo" style="background:linear-gradient(135deg,#ff8c00,#ffb300);border-radius:18px;padding:20px;margin:22px 0;color:#fff;box-shadow:0 6px 18px rgba(0,0,0,.15)">
    <div style="display:flex;gap:18px;align-items:center;flex-wrap:wrap">
      <img src="img/achadinho-jogo.jpg" alt="Achadinho, mascote 3D do jogo Achadinhos da Sorte" width="180" height="225" style="border-radius:14px;border:4px solid #fff;max-width:42vw;height:auto" loading="lazy">
      <div style="flex:1;min-width:240px">
        <h2 id="jogo-titulo" style="margin:0 0 8px;font-size:1.7rem;text-shadow:0 2px 0 rgba(160,60,0,.55)">🎮 NOVO: Achadinhos da Sorte — jogue grátis!</h2>
        <p style="margin:0 0 12px;font-size:1.05rem">Gire a roleta, monte a cesta e cuide do Achadinho 🧸 — ele come, toma banho e dorme. Tem prêmio de verdade: <strong>amostra grátis do Guia de Achadinhos</strong> e as ofertas do dia. Sem cadastro, direto no celular.</p>
        <a href="https://muse.ai/s/jogo-de-girar-e-ganhar-cupom-sxs7c0p2nh8xg/lU9ZgZ1um4VfqjL1QHOewRPBy8GYlw4982MwBHevjEI" target="_blank" rel="noopener" style="display:inline-block;background:#c81e1e;color:#fff;font-weight:800;font-size:1.15rem;padding:14px 28px;border-radius:999px;border:3px solid #fff;text-decoration:none">JOGAR AGORA →</a>
      </div>
    </div>
  </section>

  <section id="ofertas" aria-labelledby="ofertas-titulo">
    <h2 id="ofertas-titulo">🔥 Ofertas Shopee hoje: achadinhos verificados</h2>
    <p class="sub">Garimpamos <strong>ofertas da Shopee hoje</strong> em utilidades de cozinha baratas, achadinhos de casa, beleza e presentes baratos — tudo abaixo de R$ 40, com nota e avaliações reais. Toque em <strong>Quero esse preço</strong> e finalize na Shopee com compra protegida.</p>
    <div class="grid">
{cards}
    </div>
  </section>

  <section id="guia" class="ebook" aria-labelledby="guia-titulo">
    <div class="ebook-inner">
      <span class="ebook-emoji" aria-hidden="true">📖</span>
      <div>
        <h2 id="guia-titulo">Guia de Achadinhos: 36 produtos abaixo de R$ 30</h2>
        <p>Quer a lista completa sem garimpar? O Guia reúne <strong>36 achadinhos da Shopee abaixo de R$ 30</strong> selecionados a dedo, com os links prontos pra comprar sem perder tempo. Acesso imediato por só <strong>R$ 19,90</strong> — menos que um lanche.</p>
        <a class="btn-ebook" href="https://pay.kiwify.com.br/5XcLNGa" target="_blank" rel="noopener">Quero o Guia por R$ 19,90 →</a>
        <a class="btn-amostra" href="https://achadinhos-da-pia.kit.com/amostra-guia?utm_source=site&utm_medium=social&utm_campaign=amostra-guia" target="_blank" rel="noopener">🎁 Amostra grátis do Guia</a>
        <p class="ebook-nota">Pagamento seguro via Kiwify · acesso imediato · <a href="https://achadinhosdapia.blogspot.com/p/guia-de-achadinhos.html" target="_blank" rel="noopener">ver detalhes no blog</a></p>
      </div>
    </div>
  </section>

  <section id="canais" aria-labelledby="canais-titulo">
    <h2 id="canais-titulo">📲 Cupons e ofertas todo dia</h2>
    <p class="sub">Entre nos canais gratuitos e receba <strong>cupons da Shopee</strong> e os achadinhos do dia direto no celular:</p>
    <div class="canais">
      <a class="canal destaque" href="https://chat.whatsapp.com/H007eoroDuaCi0N5xruxCd" target="_blank" rel="noopener"><span>💬</span> WhatsApp<small>comunidade #42 · ofertas do dia</small></a>
      <a class="canal destaque" href="https://t.me/achadinhosdapia" target="_blank" rel="noopener"><span>✈️</span> Telegram<small>canal de ofertas e cupons</small></a>
      <a class="canal" href="https://www.instagram.com/achadinhosdapia1" target="_blank" rel="noopener"><span>📸</span> Instagram<small>@achadinhosdapia1</small></a>
      <a class="canal" href="https://www.youtube.com/@achadinhosdapiaoficial" target="_blank" rel="noopener"><span>▶️</span> YouTube<small>reviews e shorts</small></a>
      <a class="canal" href="https://www.tiktok.com/@arquivossecretos2026" target="_blank" rel="noopener"><span>🎵</span> TikTok<small>vídeos de 1 min+</small></a>
      <a class="canal" href="https://achadinhosdapia.blogspot.com/" target="_blank" rel="noopener"><span>📝</span> Blog<small>reviews completas</small></a>
    </div>
  </section>

  <section class="como-funciona" aria-labelledby="como-titulo">
    <h2 id="como-titulo">🤔 Como funciona?</h2>
    <ol class="passos">
      <li><strong>Garimpamos:</strong> todo dia procuramos achadinhos da Shopee de casa, cozinha, beleza e decoração.</li>
      <li><strong>Conferimos:</strong> preço, nota, avaliações e disponibilidade direto no anúncio — só fica o que vale a pena.</li>
      <li><strong>Você compra:</strong> toca no botão, confere o frete e finaliza na Shopee com compra protegida.</li>
    </ol>
  </section>

  <section id="faq" aria-labelledby="faq-titulo">
    <h2 id="faq-titulo">❓ Perguntas frequentes</h2>
{faq_html()}
  </section>

</main>

<footer>
  <div class="container">
    <p><strong>Achadinhos da Pia</strong> — achadinhos da Shopee com preço conferido todos os dias.</p>
    <p class="aviso">Links de afiliado: posso ganhar comissão sem custo extra pra você. Preços e disponibilidade podem mudar na Shopee; última conferência em {conf}. Confira sempre o valor final e o frete no anúncio.</p>
    <p class="aviso">© <span id="ano">2026</span> Achadinhos da Pia · Feito com 💛 no Espírito Santo · <a href="sobre.html">Sobre</a> · <a href="contato.html">Contato</a> · <a href="politica-de-privacidade.html">Política de Privacidade</a> · <a href="termos-de-uso.html">Termos de Uso</a> · <a href="https://achadinhosdapia.blogspot.com/" target="_blank" rel="noopener">Blog</a></p>
  </div>
</footer>

<div class="sticky-cta" id="sticky-cta">
  <a href="#ofertas">🔥 Ver ofertas de hoje</a>
</div>

<script src="script.js" defer></script>
</body>
</html>
"""

open(os.path.join(BASE, "index.html"), "w", encoding="utf-8").write(page)

paginas = ["sobre.html", "contato.html", "politica-de-privacidade.html", "termos-de-uso.html"]
urls_extras = "".join(
    f"  <url>\n    <loc>{SITE}{p}</loc>\n    <lastmod>{conf_iso}</lastmod>\n    <changefreq>monthly</changefreq>\n    <priority>0.5</priority>\n  </url>\n"
    for p in paginas
)
sitemap = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{SITE}</loc>
    <lastmod>{conf_iso}</lastmod>
    <changefreq>daily</changefreq>
    <priority>1.0</priority>
  </url>
{urls_extras}</urlset>
"""
open(os.path.join(BASE, "sitemap.xml"), "w", encoding="utf-8").write(sitemap)

robots = f"""User-agent: *
Allow: /

Sitemap: {SITE}sitemap.xml
"""
open(os.path.join(BASE, "robots.txt"), "w", encoding="utf-8").write(robots)

print(f"index.html gerado com {len(ofertas)} ofertas + sitemap.xml + robots.txt")
print(f"title: {len(TITLE)} chars | description: {len(DESCRIPTION)} chars")
