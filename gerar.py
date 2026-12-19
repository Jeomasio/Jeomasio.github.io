#!/usr/bin/env python3
"""Gera offers.json + sitemap.xml do site Achadinhos da Pia.

Como atualizar as ofertas do dia:
1. Edite a lista OFERTAS abaixo (preço final, janela, link de afiliado verificado).
2. Rode: python3 gerar.py
3. Publique offers.json e sitemap.xml no repositório (commit).

O index.html lê offers.json em tempo real — não precisa mexer no HTML.
Preços devem ser reconfirmados no anúncio Shopee antes de publicar.
Nunca prometa entrega antes do Natal fora da janela real do anúncio.
"""
import json
from datetime import date

OFERTAS = [
    # id, nome, desc, preco, precoDe, nota, avaliacoes, entrega, frete, link, img, categoria, blog, cesta
    ("pote-dosador", "Pote hermético dosador 2,5L", "Despeja arroz e mantimentos direto no copo medidor, sem derramar.", 17.88, 29.00, 4.9, "55 mil avaliações · 100 mil+ vendidos", "26–28/dez", "frete grátis com cupom", "https://s.shopee.com.br/60U2BfzjsU", "img/pote-dosador.jpg", "organizacao", "https://achadinhosdapia.blogspot.com/2026/12/pote-dosador-25l-shopee-vale-pena.html", False),
    ("processador", "Processador manual de cordinha 500ml", "Tritura alho, cebola e temperos puxando a cordinha, sem eletricidade.", 24.47, None, 4.9, "17,4 mil avaliações", "26–28/dez", "cupom da loja + frete grátis", "https://s.shopee.com.br/9fNHGIKj8l", "img/processador.jpg", "cozinha", "https://achadinhosdapia.blogspot.com/2026/12/processador-manual-shopee-vale-pena.html", True),
    ("descascador", "Descascador de legumes 3 em 1", "Descasca, tira fatias e faz julienne sem trocar de utensílio.", 11.89, 37.99, 4.9, "2 mil avaliações", "23–28/dez", "frete grátis com cupom", "https://s.shopee.com.br/2qWx7jG55a", "img/descascador.jpg", "cozinha", None, True),
    ("afiador", "Afiador de facas 3 posições", "Afia, restaura e pole a faca em 3 posições, sem pedra de amolar.", 15.99, 29.94, 4.8, "43,7 mil avaliações", "23–28/dez", "frete grátis com cupom", "https://s.shopee.com.br/30qNK2FRkb", "img/afiador.jpg", "cozinha", None, True),
    ("fatiador", "Fatiador de legumes 16 em 1", "Corta, rala e fatia em segundos. O queridinho da cozinha prática.", 39.99, 89.00, 4.8, "64,2 mil avaliações", "22–28/dez", "frete grátis com cupom (Kit16; Kit6 R$ 29,99)", "https://s.shopee.com.br/2qWyovgsrY", "img/fatiador.jpg", "cozinha", "https://achadinhosdapia.blogspot.com/2026/12/fatiador-16-em-1-da-shopee-vale-pena.html", False),
    ("escorredor", "Escorredor de pia retrátil ajustável", "Encaixa sobre a pia, escorre louça e legumes sem ocupar bancada.", 15.88, 50.00, 4.9, "6,7 mil avaliações", "26–28/dez", "total a partir de R$ 20,95 sozinho · frete grátis em compras a partir de R$ 80", "https://s.shopee.com.br/3LTDieEB4d", "img/escorredor.jpg", "organizacao", None, True),
    ("liquidificador", "Mini liquidificador portátil USB", "Shake e vitamina em 30 segundos, recarregável. Cor aleatória no menor preço.", 24.88, 47.79, 4.7, "45,5 mil avaliações · 80 mil+ vendidos", "26–28/dez", "frete grátis com cupom", "https://s.shopee.com.br/40iwZmOSfV", None, "cozinha", None, False),
    ("umidificador", "Mini umidificador Egg USB", "Ar mais agradável no quarto ou escritório, com LED. O mais avaliado da lista.", 18.99, 31.98, 4.8, "203,7 mil avaliações", "23–29/dez", "frete grátis com cupom", "https://s.shopee.com.br/9AQxhpZBUS", "img/umidificador.jpg", "beleza", "https://achadinhosdapia.blogspot.com/2026/12/umidificador-egg-da-shopee-vale-pena.html", False),
    ("vela", "Vela aromática perfumada", "Presente barato com cara de caro: cheirinho de casa arrumada, com tampa de madeira.", 26.80, 59.90, 4.8, "24,8 mil avaliações", "23–28/dez", "frete grátis com cupom (100g)", "https://s.shopee.com.br/gSWCxIHuD", "img/vela.jpg", "natal", "https://achadinhosdapia.blogspot.com/2026/12/vela-aromatica-shopee-vale-pena.html", False),
    ("mini-arvore", "Mini árvore de Natal LED kit 3", "O item mais clicado pelos leitores do blog. Pilhas não incluídas.", 32.90, 60.90, 4.8, "2,3 mil avaliações · 6 mil+ vendidos", "22–28/dez", "frete grátis com cupom", "https://s.shopee.com.br/3g619kSurr", "img/mini-arvore.jpg", "natal", "https://achadinhosdapia.blogspot.com/2026/12/mini-arvore-natal-led-kit3-shopee-vale-pena.html", False),
]

CAMPOS = ["id", "nome", "desc", "preco", "precoDe", "nota", "avaliacoes", "entrega", "frete", "link", "img", "categoria", "blog", "cesta"]
PAGINAS = ["", "jogo.html", "sobre.html", "contato.html", "politica-de-privacidade.html", "termos-de-uso.html"]


def main():
    hoje = date.today().isoformat()
    dados = {
        "atualizadoEm": hoje,
        "nota": f"Preços finais reconfirmados em {hoje}. Reconfirme no anúncio antes de reutilizar.",
        "ofertas": [dict(zip(CAMPOS, o)) for o in OFERTAS],
    }
    with open("offers.json", "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False, indent=1)
    urls = "\n".join(
        f"  <url><loc>https://achadinhosdapia.github.io/{p}</loc><lastmod>{hoje}</lastmod></url>"
        for p in PAGINAS
    )
    with open("sitemap.xml", "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "\n</urlset>\n")
    print(f"offers.json ({len(OFERTAS)} ofertas) e sitemap.xml gerados para {hoje}.")


if __name__ == "__main__":
    main()
