"""Gera o site estático do projeto a partir dos arquivos em problemas/.

Uso (a partir da raiz do repositório):

    python scripts/gerar_site.py            # gera em _site/
    python -m http.server -d _site          # abre em http://localhost:8000

O script:
  1. lê e VALIDA cada problemas/<modalidade>/<id>/problema.json;
  2. converte explicacao.md em HTML;
  3. preenche os modelos de site/modelos/ e grava as páginas em _site/;
  4. copia os arquivos estáticos (CSS, JS) de site/estatico/.

Se algum problema tiver erro, nada é gerado e o script lista todos os erros.
"""

from __future__ import annotations

import argparse
import html
import json
import re
import shutil
import sys
import unicodedata
from dataclasses import dataclass, field
from pathlib import Path
from string import Template

import markdown

# ---------------------------------------------------------------------------
# Caminhos
# ---------------------------------------------------------------------------

RAIZ = Path(__file__).resolve().parent.parent
PASTA_PROBLEMAS = RAIZ / "problemas"
PASTA_MODELOS = RAIZ / "site" / "modelos"
PASTA_ESTATICO = RAIZ / "site" / "estatico"

# ---------------------------------------------------------------------------
# Vocabulário controlado: só estes valores são aceitos no problema.json.
# Centralizar aqui evita erros de digitação ("matematica" x "matemática")
# e dá o texto que aparece no site para cada código.
# ---------------------------------------------------------------------------

MODALIDADES = {"programacao": "Programação", "iniciacao": "Iniciação"}

ORIGENS = {
    "oficial": "Oficial",
    "adaptada": "Adaptada",
    "autoral": "Autoral",
}

NIVEIS = {
    "pm": "Programação Mirim",
    "pj": "Programação Júnior",
    "p1": "Programação Nível 1",
    "p2": "Programação Nível 2",
    "ps": "Programação Sênior",
    "ij": "Iniciação Júnior",
    "i1": "Iniciação Nível 1",
    "i2": "Iniciação Nível 2",
}

ASSUNTOS = {
    "condicionais": "Condicionais",
    "lacos": "Laços",
    "strings": "Strings",
    "matrizes": "Matrizes",
    "dicionarios": "Dicionários",
    "conjuntos": "Conjuntos",
    "pilha": "Pilha",
    "ordenacao": "Ordenação",
    "simulacao": "Simulação",
    "matematica": "Matemática",
    "divisores": "Divisores",
    "geometria": "Geometria",
    "forca-bruta": "Força bruta",
    "guloso": "Guloso",
    "dois-ponteiros": "Dois ponteiros",
    "somas-de-prefixo": "Somas de prefixo",
    "bitmask": "Máscaras de bits",
    "contagem": "Contagem",
    "varredura": "Varredura",
    "busca-binaria": "Busca binária",
    "fila-de-prioridade": "Fila de prioridade",
    "union-find": "Union-Find",
    "programacao-dinamica": "Programação dinâmica",
}

# código da linguagem -> (nome exibido, classe usada pelo highlight.js)
LINGUAGENS = {
    "python": ("Python", "python"),
    "java": ("Java", "java"),
    "cpp": ("C++", "cpp"),
}

CAMPOS_OBRIGATORIOS = {
    "id": str,
    "titulo": str,
    "modalidade": str,
    "origem": str,
    "edicao": int,
    "aparicoes": list,
    "assuntos": list,
    "dificuldade": int,
    "solucoes": dict,
}


# ---------------------------------------------------------------------------
# Modelo de dados
# ---------------------------------------------------------------------------

@dataclass
class Problema:
    """Tudo o que o site precisa saber sobre um problema."""

    pasta: Path
    dados: dict
    explicacao_html: str = ""
    solucoes: list[tuple[str, str]] = field(default_factory=list)  # (linguagem, código)

    @property
    def id(self) -> str:
        return self.dados["id"]


# ---------------------------------------------------------------------------
# Validação
# ---------------------------------------------------------------------------

def validar(dados: dict, pasta: Path) -> list[str]:
    """Devolve a lista de erros encontrados (lista vazia = tudo certo).

    Coletamos TODOS os erros em vez de parar no primeiro: assim quem
    escreveu o problema corrige tudo de uma vez.
    """
    erros = []

    for campo, tipo in CAMPOS_OBRIGATORIOS.items():
        if campo not in dados:
            erros.append(f"campo obrigatório ausente: '{campo}'")
        elif not isinstance(dados[campo], tipo) or isinstance(dados[campo], bool):
            # bool é subclasse de int em Python: true passaria como int sem esta checagem
            erros.append(f"'{campo}' deveria ser {tipo.__name__}")
    if erros:
        return erros  # sem os campos básicos, as outras checagens não fazem sentido

    if dados["id"] != pasta.name:
        erros.append(f"'id' ({dados['id']}) diferente do nome da pasta ({pasta.name})")
    if dados["modalidade"] not in MODALIDADES:
        erros.append(f"modalidade inválida: '{dados['modalidade']}'")
    if dados["origem"] not in ORIGENS:
        erros.append(f"origem inválida: '{dados['origem']}'")
    if dados["origem"] == "adaptada" and not dados.get("inspirado_em"):
        erros.append("questão adaptada precisa do campo 'inspirado_em'")
    if not 1 <= dados["dificuldade"] <= 5:
        erros.append("'dificuldade' deve estar entre 1 e 5")

    for assunto in dados["assuntos"]:
        if assunto not in ASSUNTOS:
            erros.append(f"assunto desconhecido: '{assunto}' (cadastre em ASSUNTOS)")

    if dados["origem"] == "oficial" and not dados["aparicoes"]:
        erros.append("problema oficial precisa de pelo menos uma aparição")
    for i, ap in enumerate(dados["aparicoes"]):
        onde = f"aparicoes[{i}]"
        if ap.get("nivel") not in NIVEIS:
            erros.append(f"{onde}: nível inválido '{ap.get('nivel')}'")
        if ap.get("fase") not in (1, 2, 3):
            erros.append(f"{onde}: fase deve ser 1, 2 ou 3")
        if ap.get("turno") not in (None, "A", "B"):
            erros.append(f"{onde}: turno deve ser \"A\", \"B\" ou null")
        if not isinstance(ap.get("tarefa"), int) or ap["tarefa"] < 1:
            erros.append(f"{onde}: 'tarefa' deve ser inteiro >= 1")
        if not str(ap.get("caderno", "")).startswith("https://"):
            erros.append(f"{onde}: 'caderno' deve ser um link https://")

    if not dados["solucoes"]:
        erros.append("nenhuma solução cadastrada em 'solucoes'")
    for linguagem, caminho in dados["solucoes"].items():
        if linguagem not in LINGUAGENS:
            erros.append(f"linguagem desconhecida em 'solucoes': '{linguagem}'")
        elif not (pasta / caminho).is_file():
            erros.append(f"arquivo de solução não encontrado: {caminho}")

    if "gabarito_oficial" in dados and not str(dados["gabarito_oficial"]).startswith("https://"):
        erros.append("'gabarito_oficial' (opcional) deve ser um link https://")
    if "complexidade" in dados and not isinstance(dados["complexidade"], str):
        erros.append("'complexidade' (opcional) deve ser texto, ex.: \"O(N)\"")

    if not (pasta / "explicacao.md").is_file():
        erros.append("arquivo explicacao.md não encontrado")

    return erros


# ---------------------------------------------------------------------------
# Leitura dos problemas
# ---------------------------------------------------------------------------

def remover_cabecalho(texto_md: str) -> str:
    """Remove o título (# ...) e o bloco de citação logo abaixo dele.

    No GitHub, o explicacao.md precisa desse cabeçalho para ser lido
    sozinho. No site, título, origem e links já vêm do problema.json,
    então mostrá-los de novo seria repetição.
    """
    linhas = texto_md.splitlines()
    i = 0
    if i < len(linhas) and linhas[i].startswith("# "):
        i += 1
    while i < len(linhas) and (linhas[i].startswith(">") or not linhas[i].strip()):
        i += 1
    return "\n".join(linhas[i:])


def ajustar_links(html_explicacao: str) -> str:
    """Troca links entre explicações pelo endereço da página no site.

    No GitHub, uma explicação aponta para outra como "../<id>/explicacao.md".
    No site, cada problema vira a página "problemas/<id>/", então o link
    passa a ser "../<id>/". Assim o mesmo Markdown funciona nos dois lugares.
    """
    return re.sub(r'href="\.\./([a-z0-9-]+)/explicacao\.md"', r'href="../\1/"', html_explicacao)


def carregar_problemas() -> tuple[list[Problema], list[str]]:
    """Lê todos os problemas. Devolve (problemas válidos, mensagens de erro)."""
    problemas, erros = [], []
    # toc com baselevel=2: "# " vira <h2>, "## " vira <h3>... Como a página já
    # tem <h2>Explicação</h2>, os títulos do Markdown ficam um nível abaixo,
    # mantendo a hierarquia correta. O toc também dá um id a cada título.
    conversor = markdown.Markdown(
        extensions=["tables", "fenced_code", "toc"],
        extension_configs={"toc": {"baselevel": 2}},
    )

    for arquivo_json in sorted(PASTA_PROBLEMAS.glob("*/*/problema.json")):
        pasta = arquivo_json.parent
        nome = pasta.relative_to(RAIZ).as_posix()
        try:
            dados = json.loads(arquivo_json.read_text(encoding="utf-8"))
        except json.JSONDecodeError as e:
            erros.append(f"{nome}/problema.json: JSON inválido ({e})")
            continue

        problemas_do_arquivo = validar(dados, pasta)
        if problemas_do_arquivo:
            erros.extend(f"{nome}: {msg}" for msg in problemas_do_arquivo)
            continue

        problema = Problema(pasta=pasta, dados=dados)
        texto = (pasta / "explicacao.md").read_text(encoding="utf-8")
        problema.explicacao_html = ajustar_links(conversor.reset().convert(remover_cabecalho(texto)))
        for linguagem in LINGUAGENS:  # ordem fixa das abas: Python, Java, C++
            if linguagem in dados["solucoes"]:
                codigo = (pasta / dados["solucoes"][linguagem]).read_text(encoding="utf-8")
                problema.solucoes.append((linguagem, codigo))
        problemas.append(problema)

    ids = [p.id for p in problemas]
    for repetido in {i for i in ids if ids.count(i) > 1}:
        erros.append(f"id repetido: '{repetido}'")

    return problemas, erros


# ---------------------------------------------------------------------------
# Geração das páginas
# ---------------------------------------------------------------------------

def e(texto) -> str:
    """Escapa texto para HTML (& < > " ').

    Todo texto vindo dos arquivos passa por aqui antes de entrar na página.
    Sem isso, um título com "<" quebraria o HTML.
    """
    return html.escape(str(texto), quote=True)


def modelo(nome: str) -> Template:
    return Template((PASTA_MODELOS / nome).read_text(encoding="utf-8"))


NIVEIS_CURTOS = {"pm": "Mirim", "pj": "Júnior", "p1": "Nível 1", "p2": "Nível 2", "ps": "Sênior",
                 "ij": "Iniciação Júnior", "i1": "Iniciação 1", "i2": "Iniciação 2"}


def descrever_curto(ap: dict) -> str:
    """Versão curta, usada nos cartões da lista: "Nível 2 · Fase 2, Turno B"."""
    texto = f"{NIVEIS_CURTOS[ap['nivel']]} · Fase {ap['fase']}"
    return texto + (f", Turno {ap['turno']}" if ap["turno"] else "")


def ordem_na_prova(p: Problema) -> tuple:
    """Chave de ordenação: edição mais recente primeiro; dentro dela, na
    ordem em que os problemas aparecem na prova (fase, turno, tarefa)."""
    ap = p.dados["aparicoes"][0] if p.dados["aparicoes"] else {}
    return (-p.dados["edicao"], ap.get("fase", 9), ap.get("turno") or "", ap.get("tarefa", 99), p.dados["titulo"])


def descrever_aparicao(ap: dict) -> str:
    texto = f"{NIVEIS[ap['nivel']]} · Fase {ap['fase']}"
    if ap["turno"]:
        texto += f" (Turno {ap['turno']})"
    return texto + f" · Tarefa {ap['tarefa']}"


def pagina(saida: Path, caminho: str, titulo: str, descricao: str, conteudo: str,
           secao: str = "", com_codigo: bool = False, com_js: bool = False) -> None:
    """Embrulha o conteúdo no modelo base e grava em _site/<caminho>/index.html.

    `raiz` é o caminho relativo até a raiz do site (ex.: "../../"). Usar
    caminhos relativos faz o site funcionar tanto em localhost quanto em
    amador-m.github.io/preparacao-obi/, sem configurar a URL base.

    `secao` marca o item do menu da página atual (aria-current).
    `com_codigo` inclui o highlight.js (só nas páginas que têm código) e
    `com_js` inclui o site.js (abas, copiar, filtros).
    """
    profundidade = len([p for p in caminho.split("/") if p])
    raiz = "../" * profundidade or "./"
    atual = ' aria-current="page"'
    # "defer": o navegador baixa o script em paralelo e só o executa depois
    # de montar a página, na ordem em que aparecem (highlight.js antes).
    scripts = []
    if com_codigo:
        scripts.append(f'<script src="{raiz}estatico/vendor/highlight/highlight.min.js" defer></script>')
    if com_codigo or com_js:
        scripts.append(f'<script src="{raiz}estatico/js/site.js" defer></script>')
    scripts = "\n".join(scripts)
    # Na página inicial o título já é o nome do site: evita "Preparação OBI · Preparação OBI".
    titulo_aba = titulo if titulo == "Preparação OBI" else f"{titulo} · Preparação OBI"
    html_final = modelo("base.html").substitute(
        titulo_aba=e(titulo_aba),
        descricao=e(descricao),
        raiz=raiz,
        conteudo=conteudo,
        nav_problemas=atual if secao == "problemas" else "",
        nav_sobre=atual if secao == "sobre" else "",
        scripts=scripts,
    )
    destino = saida / caminho / "index.html"
    destino.parent.mkdir(parents=True, exist_ok=True)
    destino.write_text(html_final, encoding="utf-8")


def barra_dificuldade(n: int) -> str:
    """5 segmentos, os n primeiros preenchidos. role="img" + aria-label faz o
    leitor de tela anunciar "Dificuldade 3 de 5" em vez de ler 5 elementos vazios."""
    segmentos = "".join('<i class="cheio"></i>' if i < n else "<i></i>" for i in range(5))
    return f'<span class="barra" role="img" aria-label="Dificuldade {n} de 5">{segmentos}</span>'


def etiquetas_assuntos(assuntos: list[str]) -> str:
    return "".join(f'<li class="etiqueta">{e(ASSUNTOS[a])}</li>' for a in assuntos)


def gerar_pagina_problema(saida: Path, p: Problema) -> None:
    d = p.dados
    aparicoes = "".join(
        f'<li>{e(descrever_aparicao(ap))} · '
        f'<a href="{e(ap["caderno"])}" rel="noopener">caderno oficial</a></li>'
        for ap in d["aparicoes"]
    )
    referencias = "".join(
        f'<li><a href="{e(r["url"])}" rel="noopener">{e(r["titulo"])}</a></li>'
        for r in d.get("referencias", [])
    )
    solucoes = "".join(
        f'<section class="solucao" data-linguagem="{lang}" aria-label="Solução em {e(LINGUAGENS[lang][0])}">'
        f'<h3>{e(LINGUAGENS[lang][0])}</h3>'
        f'<pre><code class="language-{LINGUAGENS[lang][1]}">{e(codigo)}</code></pre>'
        f'</section>'
        for lang, codigo in p.solucoes
    )
    conteudo = modelo("problema.html").substitute(
        titulo=e(d["titulo"]),
        origem_codigo=e(d["origem"]),
        origem=e(ORIGENS[d["origem"]]),
        edicao=e(d["edicao"]),
        barra=barra_dificuldade(d["dificuldade"]),
        complexidade=(f'<dt>Complexidade</dt><dd><code>{e(d["complexidade"])}</code></dd>'
                      if d.get("complexidade") else ""),
        linguagens=e(", ".join(LINGUAGENS[lang][0] for lang, _ in p.solucoes)),
        assuntos=etiquetas_assuntos(d["assuntos"]),
        aparicoes=aparicoes,
        explicacao=p.explicacao_html,
        solucoes=solucoes,
        referencias=referencias,
    )
    descricao = f"OBI {d['edicao']}: {d['titulo']}. Explicação e solução comentada."
    pagina(saida, f"problemas/{p.id}", f"{d['titulo']} (OBI {d['edicao']})", descricao, conteudo,
           secao="problemas", com_codigo=True)


def campo_filtro(nome: str, rotulo: str, opcoes: list[tuple[str, str]]) -> str:
    """Um <select> de filtro. A primeira opção (valor vazio) significa "qualquer"."""
    itens = "".join(f'<option value="{e(v)}">{e(t)}</option>' for v, t in opcoes)
    return (f'      <div class="campo">\n'
            f'        <label for="f-{nome}">{e(rotulo)}</label>\n'
            f'        <select id="f-{nome}" name="{nome}"><option value="">Qualquer</option>{itens}</select>\n'
            f'      </div>\n')


def montar_filtros(problemas: list[Problema]) -> str:
    """Só oferece opções que existem nos problemas cadastrados: não faz
    sentido filtrar por "Sênior" se nenhum problema do Sênior existe."""
    aparicoes = [ap for p in problemas for ap in p.dados["aparicoes"]]
    niveis = [(n, NIVEIS[n]) for n in NIVEIS if any(ap["nivel"] == n for ap in aparicoes)]
    fases = [(str(f), f"Fase {f}") for f in sorted({ap["fase"] for ap in aparicoes})]
    usados = {a for p in problemas for a in p.dados["assuntos"]}
    assuntos = sorted(((a, ASSUNTOS[a]) for a in usados), key=lambda par: normalizar_ordem(par[1]))
    origens = [(o, ORIGENS[o]) for o in ORIGENS if any(p.dados["origem"] == o for p in problemas)]
    difs = [(str(n), f"{n} de 5") for n in sorted({p.dados["dificuldade"] for p in problemas})]
    return (campo_filtro("nivel", "Nível", niveis) + campo_filtro("fase", "Fase", fases)
            + campo_filtro("assunto", "Assunto", assuntos) + campo_filtro("origem", "Origem", origens)
            + campo_filtro("dificuldade", "Dificuldade", difs))


def normalizar_ordem(texto: str) -> str:
    """Ordena "Árvores" junto com "Arrays": remove acentos só para comparar."""
    return "".join(c for c in unicodedata.normalize("NFD", texto) if unicodedata.category(c) != "Mn").lower()


def gerar_lista(saida: Path, problemas: list[Problema]) -> None:
    """Página com todos os problemas.

    Os atributos data-* guardam os valores usados pelos filtros em
    JavaScript (passo 4). Sem JavaScript, a lista aparece completa.
    """
    itens = []
    for p in sorted(problemas, key=ordem_na_prova):
        d = p.dados
        niveis = " ".join(sorted({ap["nivel"] for ap in d["aparicoes"]}))
        fases = " ".join(sorted({str(ap["fase"]) for ap in d["aparicoes"]}))
        primeira = descrever_curto(d["aparicoes"][0]) if d["aparicoes"] else ""
        itens.append(modelo("item_lista.html").substitute(
            id=e(p.id),
            titulo=e(d["titulo"]),
            edicao=e(d["edicao"]),
            origem_codigo=e(d["origem"]),
            origem=e(ORIGENS[d["origem"]]),
            onde=e(primeira),
            dificuldade=d["dificuldade"],
            barra=barra_dificuldade(d["dificuldade"]),
            assuntos=etiquetas_assuntos(d["assuntos"]),
            data_niveis=e(niveis),
            data_fases=e(fases),
            data_assuntos=e(" ".join(d["assuntos"])),
        ))
    conteudo = modelo("lista.html").substitute(
        total=len(problemas), itens="".join(itens), filtros=montar_filtros(problemas))
    pagina(saida, "problemas", "Problemas", "Lista de problemas da OBI com soluções comentadas.", conteudo,
           secao="problemas", com_js=True)


def gerar(saida: Path) -> int:
    problemas, erros = carregar_problemas()
    if erros:
        print("Erros encontrados; o site NÃO foi gerado:\n", file=sys.stderr)
        for erro in erros:
            print(f"  - {erro}", file=sys.stderr)
        return 1

    # Segurança: só apagamos a pasta de saída se ela estiver dentro do
    # repositório e se chamar _site, para nunca remover outra coisa por engano.
    saida = saida.resolve()
    if saida.exists():
        if saida.name != "_site" or RAIZ not in saida.parents:
            print(f"Recusando apagar {saida}: use uma pasta _site dentro do repositório.", file=sys.stderr)
            return 1
        shutil.rmtree(saida)
    saida.mkdir(parents=True)

    shutil.copytree(PASTA_ESTATICO, saida / "estatico")
    for p in problemas:
        gerar_pagina_problema(saida, p)
    gerar_lista(saida, problemas)
    pagina(saida, "", "Preparação OBI", "Material aberto de estudo para a Olimpíada Brasileira de Informática.",
           modelo("inicio.html").substitute(total=len(problemas)))
    pagina(saida, "sobre", "Sobre", "Sobre o projeto, licenças e materiais recomendados.",
           modelo("sobre.html").substitute(), secao="sobre")

    print(f"Site gerado em {saida} ({len(problemas)} problemas).")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--saida", type=Path, default=RAIZ / "_site", help="pasta de saída (padrão: _site)")
    args = parser.parse_args()
    return gerar(args.saida)


if __name__ == "__main__":
    sys.exit(main())
