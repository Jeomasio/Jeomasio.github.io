"use strict";
const fmt = v => v.toLocaleString("pt-BR", {style:"currency", currency:"BRL"});
let ofertas = [], cesta = new Set(JSON.parse(localStorage.getItem("cesta") || "[]"));
let dataConferido = "";
const $ = s => document.querySelector(s);

// tema
const temaSalvo = localStorage.getItem("tema");
if (temaSalvo) document.documentElement.dataset.tema = temaSalvo;
$("#tema").addEventListener("click", () => {
  const novo = document.documentElement.dataset.tema === "escuro" ? "claro" : "escuro";
  document.documentElement.dataset.tema = novo;
  localStorage.setItem("tema", novo);
});

// relógio relâmpago até 23:59
function tick() {
  const agora = new Date(); const fim = new Date(agora); fim.setHours(23,59,59,999);
  let s = Math.max(0, Math.floor((fim - agora) / 1000));
  const h = String(Math.floor(s/3600)).padStart(2,"0"), m = String(Math.floor(s%3600/60)).padStart(2,"0"), ss = String(s%60).padStart(2,"0");
  $("#relogio").textContent = h + ":" + m + ":" + ss;
}
tick(); setInterval(tick, 1000);

function desconto(o){ return o.precoDe ? Math.round((1 - o.preco/o.precoDe) * 100) : 0; }

function card(o, i) {
  const off = desconto(o);
  const foto = o.img
    ? '<img src="' + o.img + '" alt="' + o.nome + '" loading="lazy" width="480" height="480">'
    : '<div class="sem-foto" aria-hidden="true">%</div>';
  const nota = o.nota ? "★ " + o.nota.toFixed(1).replace(".",",") + " · " + o.avaliacoes : o.avaliacoes;
  const de = o.precoDe ? '<span class="preco-de">' + fmt(o.precoDe) + "</span> " : "";
  const review = o.blog ? '<a class="review" href="' + o.blog + '">Review completo no blog →</a>' : "";
  const dentro = cesta.has(o.id);
  return '<article class="card" style="animation-delay:' + (i*60) + 'ms">' +
    '<div class="card-foto">' + foto + (off ? '<span class="off">-' + off + '%</span>' : "") + "</div>" +
    '<div class="card-corpo"><h3>' + o.nome + '</h3><div class="nota">' + nota + '</div>' +
    '<p class="desc">' + o.desc + "</p>" +
    '<div>' + de + '<span class="preco">' + fmt(o.preco) + "<small>preço final · " + o.frete + "</small></span></div>" +
    '<div class="entrega">Entrega estimada: <strong>' + o.entrega + "</strong> · conferido em " + dataConferido + "</div>" +
    '<a class="btn" href="' + o.link + '" target="_blank" rel="nofollow sponsored noopener">Quero esse preço →</a>' +
    '<button class="btn-cesta' + (dentro ? " dentro" : "") + '" data-cesta="' + o.id + '">' + (dentro ? "✓ Na cesta" : "+ Adicionar à cesta") + "</button>" +
    review + "</div></article>";
}

function render() {
  const cat = document.querySelector(".chip.ativo").dataset.cat;
  const q = $("#busca").value.toLowerCase();
  const ord = $("#ordem").value;
  let lista = ofertas.filter(o => (cat === "todas" || o.categoria === cat) && (o.nome + " " + o.desc).toLowerCase().includes(q));
  if (ord === "preco") lista.sort((a,b) => a.preco - b.preco);
  if (ord === "desconto") lista.sort((a,b) => desconto(b) - desconto(a));
  if (ord === "nota") lista.sort((a,b) => (b.nota||0) - (a.nota||0));
  $("#grade").innerHTML = lista.length ? lista.map(card).join("") : "<p>Nenhuma oferta encontrada. Tente outra busca.</p>";
  document.querySelectorAll("[data-cesta]").forEach(b => b.addEventListener("click", () => alternarCesta(b.dataset.cesta)));
}

function alternarCesta(id) {
  cesta.has(id) ? cesta.delete(id) : cesta.add(id);
  localStorage.setItem("cesta", JSON.stringify([...cesta]));
  render(); renderCesta();
}

const META_CESTA = 68.23;
function renderCesta() {
  const itens = ofertas.filter(o => cesta.has(o.id));
  const total = itens.reduce((s,o) => s + o.preco, 0);
  $("#cesta-lista").innerHTML = itens.length
    ? itens.map(o => "<li><span>" + o.nome + "</span><span><strong>" + fmt(o.preco) + '</strong> <a href="' + o.link + '" target="_blank" rel="nofollow sponsored noopener">abrir na Shopee</a> <button data-tirar="' + o.id + '" aria-label="Remover ' + o.nome + '">✕</button></span></li>').join("")
    : "<li>Sua cesta está vazia — adicione itens das ofertas acima.</li>";
  document.querySelectorAll("[data-tirar]").forEach(b => b.addEventListener("click", () => alternarCesta(b.dataset.tirar)));
  $("#cesta-total").textContent = fmt(total);
  $("#mini-total").textContent = "Cesta: " + fmt(total);
  const pct = Math.min(100, total / META_CESTA * 100);
  $("#barra").style.width = pct + "%";
  $("#falta").textContent = total >= META_CESTA
    ? "Cesta completa! Você montou o kit de utilidades por " + fmt(total) + "."
    : "Faltam " + fmt(META_CESTA - total) + " para fechar a cesta de utilidades (meta " + fmt(META_CESTA) + ").";
}

document.querySelectorAll(".chip").forEach(c => c.addEventListener("click", () => {
  document.querySelectorAll(".chip").forEach(x => x.classList.remove("ativo"));
  c.classList.add("ativo"); render();
}));
$("#busca").addEventListener("input", render);
$("#ordem").addEventListener("change", render);
$("#montar-v7").addEventListener("click", () => {
  cesta = new Set(ofertas.filter(o => o.cesta).map(o => o.id));
  localStorage.setItem("cesta", JSON.stringify([...cesta]));
  render(); renderCesta();
  document.getElementById("cesta").scrollIntoView({behavior:"smooth"});
});
$("#copiar").addEventListener("click", async () => {
  try { await navigator.clipboard.writeText("SORTE10"); $("#copiar").textContent = "Copiado!"; }
  catch(e) { $("#copiar").textContent = "SORTE10"; }
  setTimeout(() => $("#copiar").textContent = "Copiar", 2000);
});

// GA4: cliques em oferta, Guia e canais
document.addEventListener("click", e => {
  const a = e.target.closest("a[href]");
  if (!a || typeof gtag !== "function") return;
  const href = a.href;
  if (href.indexOf("s.shopee.com.br") > -1) {
    const cardEl = a.closest(".card");
    const nome = cardEl ? (cardEl.querySelector("h3") || {}).textContent : "";
    gtag("event", "offer_click", {produto: (nome || "").trim(), destino: href});
  } else if (href.indexOf("pay.kiwify.com.br") > -1 || href.indexOf("kit.com/amostra-guia") > -1) {
    gtag("event", "guia_click", {destino: href});
  } else if (href.indexOf("t.me/") > -1 || href.indexOf("chat.whatsapp.com") > -1) {
    gtag("event", "canal_click", {destino: href});
  }
});

fetch("offers.json").then(r => r.json()).then(d => {
  ofertas = d.ofertas;
  const partes = d.atualizadoEm.split("-");
  dataConferido = partes[2] + "/" + partes[1];
  $("#atualizado").textContent = "Preços conferidos em " + partes.reverse().join("/");
  render(); renderCesta();
}).catch(() => { $("#grade").innerHTML = "<p>Não foi possível carregar as ofertas agora. Recarregue a página.</p>"; });

if ("serviceWorker" in navigator) navigator.serviceWorker.register("sw.js").catch(() => {});
