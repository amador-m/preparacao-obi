// Preparação OBI · comportamento das páginas
//
// Princípio: o site funciona sem JavaScript (todo o conteúdo já vem no HTML).
// Este arquivo só ACRESCENTA melhorias:
//   1. destaque de sintaxe (highlight.js)
//   2. abas de linguagem nas soluções
//   3. botão "Copiar" nos blocos de código
//   4. filtros e busca na lista de problemas
//
// Cada parte verifica se os elementos dela existem na página antes de agir,
// então o mesmo arquivo serve para todas as páginas.

"use strict";

// ---------------------------------------------------------------------------
// Utilitários
// ---------------------------------------------------------------------------

// localStorage pode falhar (modo privado, bloqueio de cookies). Envolvemos em
// try/catch para que uma falha aqui nunca quebre o resto da página.
const preferencias = {
  ler(chave) {
    try { return window.localStorage.getItem(chave); } catch { return null; }
  },
  gravar(chave, valor) {
    try { window.localStorage.setItem(chave, valor); } catch { /* sem problema: só não lembra */ }
  },
};

// "Retângulo" -> "retangulo": a busca ignora acentos e maiúsculas.
// normalize("NFD") separa a letra do acento (â -> a + ^) e a expressão
// regular remove os acentos soltos (categoria Unicode "Diacritic").
function normalizar(texto) {
  return texto.normalize("NFD").replace(/\p{Diacritic}/gu, "").toLowerCase().trim();
}

// ---------------------------------------------------------------------------
// 1. Destaque de sintaxe
// ---------------------------------------------------------------------------

if (window.hljs) {
  window.hljs.highlightAll();
}

// ---------------------------------------------------------------------------
// 2. Abas de linguagem
// ---------------------------------------------------------------------------
// Sem JS, as soluções aparecem uma embaixo da outra, cada uma com seu <h3>.
// Com JS e mais de uma linguagem, criamos uma lista de abas seguindo o padrão
// de acessibilidade WAI-ARIA "Tabs": role="tablist"/"tab"/"tabpanel",
// aria-selected e navegação com as setas do teclado.

function criarAbas(container) {
  const paineis = [...container.querySelectorAll(".solucao")];
  if (paineis.length < 2) return; // uma linguagem só: não precisa de abas

  const lista = document.createElement("div");
  lista.className = "abas";
  lista.setAttribute("role", "tablist");
  lista.setAttribute("aria-label", "Linguagem da solução");

  const abas = paineis.map((painel, i) => {
    const linguagem = painel.dataset.linguagem;
    const titulo = painel.querySelector("h3");
    const aba = document.createElement("button");
    aba.type = "button";
    aba.className = "aba";
    aba.id = `aba-${linguagem}`;
    aba.textContent = titulo.textContent;
    aba.setAttribute("role", "tab");
    aba.setAttribute("aria-controls", `painel-${linguagem}`);

    painel.id = `painel-${linguagem}`;
    painel.setAttribute("role", "tabpanel");
    painel.setAttribute("aria-labelledby", aba.id);
    painel.removeAttribute("aria-label");
    titulo.hidden = true; // a aba já mostra o nome da linguagem

    aba.addEventListener("click", () => selecionar(i, true));
    lista.appendChild(aba);
    return aba;
  });

  // Setas esquerda/direita, Home e End movem entre as abas.
  lista.addEventListener("keydown", (evento) => {
    const atual = abas.indexOf(document.activeElement);
    if (atual < 0) return;
    const destino = {
      ArrowRight: (atual + 1) % abas.length,
      ArrowLeft: (atual - 1 + abas.length) % abas.length,
      Home: 0,
      End: abas.length - 1,
    }[evento.key];
    if (destino === undefined) return;
    evento.preventDefault();
    selecionar(destino, true);
    abas[destino].focus();
  });

  function selecionar(indice, lembrar) {
    abas.forEach((aba, i) => {
      const ativa = i === indice;
      aba.setAttribute("aria-selected", String(ativa));
      aba.tabIndex = ativa ? 0 : -1; // só a aba ativa entra na ordem do Tab
      paineis[i].hidden = !ativa;
    });
    if (lembrar) preferencias.gravar("linguagem", paineis[indice].dataset.linguagem);
  }

  container.insertBefore(lista, paineis[0]);
  const preferida = paineis.findIndex((p) => p.dataset.linguagem === preferencias.ler("linguagem"));
  selecionar(preferida >= 0 ? preferida : 0, false);
}

document.querySelectorAll(".solucoes").forEach(criarAbas);

// ---------------------------------------------------------------------------
// 3. Botão "Copiar"
// ---------------------------------------------------------------------------
// A API de área de transferência (navigator.clipboard) só existe em páginas
// seguras (https ou localhost). Se não existir, não mostramos o botão.

if (navigator.clipboard) {
  // Uma única região aria-live anuncia "Código copiado" para leitores de tela.
  const aviso = document.createElement("p");
  aviso.className = "somente-leitor";
  aviso.setAttribute("aria-live", "polite");
  document.body.appendChild(aviso);

  document.querySelectorAll("pre > code").forEach((codigo) => {
    const pre = codigo.parentElement;
    const botao = document.createElement("button");
    botao.type = "button";
    botao.className = "copiar";
    botao.textContent = "Copiar";
    botao.setAttribute("aria-label", "Copiar código");
    pre.classList.add("com-copiar");
    pre.appendChild(botao);

    botao.addEventListener("click", async () => {
      try {
        // textContent pega só o texto, sem as tags <span> do destaque
        await navigator.clipboard.writeText(codigo.textContent);
        botao.textContent = "Copiado!";
        aviso.textContent = "Código copiado.";
      } catch {
        botao.textContent = "Não foi possível copiar";
        aviso.textContent = "Não foi possível copiar o código.";
      }
      setTimeout(() => { botao.textContent = "Copiar"; aviso.textContent = ""; }, 2000);
    });
  });
}

// ---------------------------------------------------------------------------
// 4. Filtros da lista de problemas
// ---------------------------------------------------------------------------
// Cada cartão tem atributos data-* (gerados pelo Python) com nível, fase,
// assuntos, origem e dificuldade. O filtro só esconde/mostra cartões; nada é
// buscado na internet. O estado vai para o endereço (?nivel=p2...) para que
// a página filtrada possa ser compartilhada e o "voltar" funcione.

function iniciarFiltros(formulario) {
  const itens = [...document.querySelectorAll(".item-problema")];
  const contagem = document.getElementById("contagem");
  const vazio = document.getElementById("sem-resultados");
  const campos = [...formulario.elements].filter((c) => c.name);

  // Lê ?nivel=p2&busca=... do endereço e preenche o formulário.
  const parametros = new URLSearchParams(window.location.search);
  campos.forEach((campo) => {
    const valor = parametros.get(campo.name);
    if (valor !== null && [...(campo.options || [])].some((o) => o.value === valor)) campo.value = valor;
    else if (valor !== null && campo.type === "search") campo.value = valor;
  });

  function contem(lista, valor) {
    return lista.split(" ").includes(valor);
  }

  function aplicar() {
    const f = Object.fromEntries(campos.map((c) => [c.name, c.value]));
    const busca = normalizar(f.busca || "");
    let visiveis = 0;

    itens.forEach((item) => {
      const d = item.dataset;
      const titulo = normalizar(item.querySelector("h2").textContent);
      const passa =
        (!busca || titulo.includes(busca)) &&
        (!f.nivel || contem(d.niveis, f.nivel)) &&
        (!f.fase || contem(d.fases, f.fase)) &&
        (!f.assunto || contem(d.assuntos, f.assunto)) &&
        (!f.origem || d.origem === f.origem) &&
        (!f.dificuldade || d.dificuldade === f.dificuldade);
      item.hidden = !passa;
      if (passa) visiveis += 1;
    });

    const total = itens.length;
    contagem.textContent = visiveis === total
      ? `${total} problemas`
      : `${visiveis} de ${total} problemas`;
    vazio.hidden = visiveis > 0;

    // Atualiza o endereço sem recarregar a página (só com filtros preenchidos).
    const novos = new URLSearchParams();
    campos.forEach((c) => { if (c.value) novos.set(c.name, c.value); });
    const consulta = novos.toString();
    window.history.replaceState(null, "", consulta ? `?${consulta}` : window.location.pathname);
  }

  formulario.addEventListener("input", aplicar);
  formulario.addEventListener("submit", (evento) => evento.preventDefault()); // Enter não recarrega
  formulario.addEventListener("reset", () => setTimeout(aplicar)); // espera o navegador limpar os campos

  formulario.hidden = false; // só mostramos os filtros quando o JS está funcionando
  aplicar();
}

const formularioFiltros = document.getElementById("filtros");
if (formularioFiltros) iniciarFiltros(formularioFiltros);
