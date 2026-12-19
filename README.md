# Achadinhos da Pia — Site de Ofertas

Site estático (HTML/CSS/JS puro) com as ofertas verificadas da Achadinhos da Pia,
pronto para publicar **grátis no GitHub Pages**.

**v2 (17/12/2026):** SEO máximo + neuromarketing + design premium.
SEO: HTML semântico, h1 único com palavra-chave, title (59 chars) e description
(153 chars) otimizados, canonical `https://achadinhosdapia.github.io/`, OG/Twitter
completos com imagem absoluta, JSON-LD (WebSite, Organization, ItemList com
Product/Offer/aggregateRating, FAQPage), `sitemap.xml`, `robots.txt`, alt texts
com palavras-chave, lazy loading, preload do hero, links internos pros reviews
do blog e FAQ visível. Conversão (honesta): ancoragem de preço com "Você
economiza R$ X", prova social em destaque, urgência com data real da
conferência, CTA binário por card, selos de confiança, sticky CTA mobile e
ordem dos cards por apelo (badges "Menor preço"/desconto só com dado real).

## Arquivos

| Arquivo | O que é |
|---|---|
| `index.html` | A página (gerada — não edite na mão) |
| `ofertas.json` | **Fonte de dados**: ofertas, preços, notas, links e data da conferência |
| `gerar.py` | Gera o `index.html` a partir do `ofertas.json` |
| `style.css` | Visual (mobile-first, laranja Shopee) |
| `script.js` | Ano automático no rodapé |
| `img/` | Fotos reais dos produtos (800×600) + foto de perfil |

## Como atualizar as ofertas (todo dia)

1. Confira preço, nota e disponibilidade na Shopee.
2. Edite `ofertas.json`:
   - `ultima_conferencia`: data de hoje (`"18/12/2026"`)
   - cada oferta: `nome`, `descricao`, `preco`, `preco_de` (ou `null`),
     `nota`, `avaliacoes`, `link` (link de afiliado `s.shopee.com.br`),
     `imagem` (caminho em `img/`), `selo` (etiqueta do card)
   - foto nova: salve em `img/` (recomendado 800×600 JPG)
3. Rode o gerador:
   ```bash
   python3 gerar.py
   ```
4. Suba o `index.html` + `ofertas.json` + fotos novas pro GitHub (commit/push
   ou arrastar os arquivos na página do repositório). O GitHub Pages atualiza
   em 1–2 minutos.

**Regras da casa:** só entra oferta com preço reconfirmado no dia e link de
afiliado da Achadinhos da Pia. Nunca inventar preço, nota ou link. Produto
esgotado/removido sai do JSON na hora.

## Como publicar no GitHub Pages (primeira vez)

1. Crie um repositório **público** no GitHub (ex.: `achadinhosdapia-site`).
2. Envie todos os arquivos desta pasta pra raiz do repositório.
3. No repositório: **Settings → Pages → Branch: `main` / (root) → Save**.
4. Em 1–2 minutos o site fica no ar em
   `https://SEU-USUARIO.github.io/achadinhosdapia-site/`.

> Dica: se o repositório se chamar `SEU-USUARIO.github.io`, o endereço fica
> só `https://SEU-USUARIO.github.io/` (sem o nome do repo no final).

## Depois de publicar

- Troque o `og:image` do `gerar.py` por URL absoluta quando o domínio existir
  (melhora a prévia ao compartilhar no WhatsApp/Instagram).
- Coloque o link do site na bio do Instagram, no blog e nos canais.
