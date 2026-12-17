#!/usr/bin/env python3
"""Gera index.html a partir de ofertas.json (Achadinhos da Pia).

Uso: python3 gerar.py
Atualize ofertas.json (nome, preco, nota, link, imagem) e rode de novo.
"""
import json, os, html

BASE = os.path.dirname(os.path.abspath(__file__))
data = json.load(open(os.path.join(BASE, "ofertas.json"), encoding="utf-8"))
ofertas = data["ofertas"]
conf = data["ultima_conferencia"]

def brl(v):
    return f"R$ {v:,.2f}".replace(",", "X").replace(".", ",").replace("X", ".")

def card(o):
    de = ""
    badge = ""
    if o.get("preco_de"):
        de = f'<span class="preco-de">{brl(o["preco_de"])}</span>'
        pct = round((1 - o["preco"] / o["preco_de"]) * 100)
        badge = f'<span class="badge-off">-{pct}%</span>'
    prefixo = f'<span class="preco-prefixo">{html.escape(o["preco_prefixo"])}</span>' if o.get("preco_prefixo") else ""
    return f"""      <article class="card">
        <a class="card-img" href="{o['link']}" target="_blank" rel="nofollow sponsored noopener">
          <img src="{o['imagem']}" alt="{html.escape(o['nome'])}" loading="lazy" width="800" height="600">
          {badge}
          <span class="badge-selo">{html.escape(o['selo'])}</span>
        </a>
        <div class="card-body">
          <h3>{html.escape(o['nome'])}</h3>
          <p class="card-desc">{html.escape(o['descricao'])}</p>
          <p class="card-nota">⭐ {o['nota']} <span>· {html.escape(o['avaliacoes'])}</span></p>
          <p class="card-preco">{prefixo}{de}<strong>{brl(o['preco'])}</strong></p>
          <a class="btn-shopee" href="{o['link']}" target="_blank" rel="nofollow sponsored noopener">Ver na Shopee →</a>
        </div>
      </article>"""

cards = "\n".join(card(o) for o in ofertas)

page = f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Achadinhos da Pia — Ofertas Shopee verificadas todos os dias</title>
<meta name="description" content="Ofertas da Shopee com preço conferido hoje: casa, cozinha, beleza e decoração abaixo de R$ 40. Achadinhos verificados todos os dias pela Achadinhos da Pia.">
<link rel="icon" href="data:image/svg+xml,<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 100 100'><text y='.9em' font-size='90'>🛍️</text></svg>">
<meta property="og:type" content="website">
<meta property="og:title" content="Achadinhos da Pia — Ofertas verificadas de hoje">
<meta property="og:description" content="Achadinhos da Shopee com preço conferido: casa, cozinha e beleza que valem a pena.">
<meta property="og:image" content="img/fatiador.jpg">
<meta property="og:locale" content="pt_BR">
<meta name="theme-color" content="#ee4d2d">
<link rel="stylesheet" href="style.css">
</head>
<body>

<header class="topo">
  <div class="container topo-inner">
    <img class="logo" src="img/perfil.jpg" alt="Achadinhos da Pia" width="200" height="200">
    <div>
      <h1>Achadinhos da Pia</h1>
      <p class="slogan">Ofertas Shopee com preço conferido <strong>HOJE</strong> ✨</p>
    </div>
  </div>
  <div class="faixa-confianca">
    <div class="container">✅ Preços conferidos em {conf} · 🔎 Só achadinho que vale a pena · 🚚 Confira o frete no anúncio</div>
  </div>
</header>

<main class="container">

  <section id="ofertas" aria-label="Ofertas verificadas de hoje">
    <h2>🔥 Ofertas verificadas de hoje</h2>
    <p class="sub">Preço e nota conferidos na Shopee em {conf}. Toque em <strong>Ver na Shopee</strong> pra garantir o seu — oferta boa voa!</p>
    <div class="grid">
{cards}
    </div>
  </section>

  <section class="ebook" aria-label="Guia de Achadinhos">
    <div class="ebook-inner">
      <span class="ebook-emoji" aria-hidden="true">📖</span>
      <div>
        <h2>Guia de Achadinhos</h2>
        <p>36 produtos abaixo de R$ 30 selecionados a dedo, com os links prontos pra comprar sem perder tempo. Só <strong>R$ 19,90</strong>.</p>
        <a class="btn-ebook" href="https://pay.kiwify.com.br/5XcLNGa" target="_blank" rel="noopener">Quero o Guia por R$ 19,90 →</a>
      </div>
    </div>
  </section>

  <section id="canais" aria-label="Canais da Achadinhos da Pia">
    <h2>📲 Receba oferta todo dia</h2>
    <p class="sub">Segue a gente onde você já está — tem achadinho novo todo dia:</p>
    <div class="canais">
      <a class="canal" href="https://www.instagram.com/achadinhosdapia1" target="_blank" rel="noopener"><span>📸</span> Instagram<small>@achadinhosdapia1</small></a>
      <a class="canal" href="https://www.youtube.com/@achadinhosdapiaoficial" target="_blank" rel="noopener"><span>▶️</span> YouTube<small>reviews e shorts</small></a>
      <a class="canal" href="https://www.tiktok.com/@arquivossecretos2026" target="_blank" rel="noopener"><span>🎵</span> TikTok<small>vídeos de 1 min+</small></a>
      <a class="canal" href="https://t.me/achadinhosdapia" target="_blank" rel="noopener"><span>✈️</span> Telegram<small>oferta do dia</small></a>
      <a class="canal" href="https://chat.whatsapp.com/H007eoroDuaCi0N5xruxCd" target="_blank" rel="noopener"><span>💬</span> WhatsApp<small>comunidade #42</small></a>
      <a class="canal" href="https://achadinhosdapia.blogspot.com/" target="_blank" rel="noopener"><span>📝</span> Blog<small>reviews completas</small></a>
    </div>
  </section>

  <section class="como-funciona" aria-label="Como funciona">
    <h2>🤔 Como funciona?</h2>
    <ol>
      <li>Todo dia a gente confere preço, nota e avaliações direto na Shopee.</li>
      <li>Só entra aqui o que vale a pena de verdade — sem pegadinha.</li>
      <li>Você toca em <strong>Ver na Shopee</strong>, confere o frete e finaliza por lá.</li>
    </ol>
  </section>

</main>

<footer>
  <div class="container">
    <p><strong>Achadinhos da Pia</strong> — achadinhos verificados todos os dias.</p>
    <p class="aviso">Links de afiliado: posso ganhar comissão sem custo extra pra você. Preços e disponibilidade podem mudar na Shopee; última conferência em {conf}.</p>
    <p class="aviso">© <span id="ano">2026</span> Achadinhos da Pia · Feito com 💛 no Espírito Santo</p>
  </div>
</footer>

<script src="script.js"></script>
</body>
</html>
"""

out = os.path.join(BASE, "index.html")
open(out, "w", encoding="utf-8").write(page)
print(f"index.html gerado com {len(ofertas)} ofertas -> {out}")
