"""Confere as soluções contra os CASOS DE TESTE OFICIAIS da OBI.

Uso (a partir da raiz do repositório):

    python scripts/verificar_oficiais.py                  # todos os problemas
    python scripts/verificar_oficiais.py 2021-retangulo   # só os que contêm esse texto no id

A OBI publica, para cada tarefa, um "gabarito" em ZIP com os casos usados
na prova (arquivos .in com as entradas e .sol com as respostas). O link
fica no campo "gabarito_oficial" do problema.json.

Este script:
  1. baixa o ZIP para a pasta .oficiais/ (ignorada pelo Git: o material é
     da OBI e não é redistribuído por este repositório);
  2. roda cada solução cadastrada contra todos os casos;
  3. mostra os erros e o tempo do caso mais lento.

Ele NÃO roda no GitHub Actions de propósito: assim os pushes não dependem
do site da OBI estar no ar. Os testes próprios (scripts/testar.py) é que
rodam automaticamente.
"""

from __future__ import annotations

import json
import subprocess
import sys
import tempfile
import time
import urllib.request
import zipfile
from pathlib import Path

# Reaproveita do executor de testes: comparação de saídas e compilação.
sys.path.insert(0, str(Path(__file__).resolve().parent))
from testar import normalizar, preparar  # noqa: E402

RAIZ = Path(__file__).resolve().parent.parent
PASTA_PROBLEMAS = RAIZ / "problemas"
PASTA_OFICIAIS = RAIZ / ".oficiais"
LIMITE_SEGUNDOS = 30


def baixar(url: str, destino: Path) -> Path:
    """Baixa e extrai o ZIP (só na primeira vez; depois usa a cópia local)."""
    if destino.exists() and any(destino.rglob("*.in")):
        return destino
    destino.mkdir(parents=True, exist_ok=True)
    arquivo_zip = destino.with_suffix(".zip")
    with urllib.request.urlopen(url, timeout=60) as resposta:
        arquivo_zip.write_bytes(resposta.read())
    with zipfile.ZipFile(arquivo_zip) as z:
        for nome in z.namelist():
            # Segurança: recusa caminhos que tentariam sair da pasta de destino
            # (ex.: "../../arquivo"), um ataque conhecido como "zip slip".
            alvo = (destino / nome).resolve()
            if destino.resolve() not in alvo.parents and alvo != destino.resolve():
                raise ValueError(f"caminho suspeito dentro do ZIP: {nome}")
        z.extractall(destino)
    arquivo_zip.unlink()
    return destino


def verificar(pasta: Path) -> bool:
    dados = json.loads((pasta / "problema.json").read_text(encoding="utf-8"))
    url = dados.get("gabarito_oficial")
    if not url:
        print(f"-      {pasta.name}: sem gabarito_oficial no problema.json")
        return True

    try:
        casos_dir = baixar(url, PASTA_OFICIAIS / pasta.name)
    except Exception as erro:  # rede fora, link quebrado, ZIP inválido...
        print(f"ERRO   {pasta.name}: não foi possível obter o gabarito ({erro})")
        return False
    casos = sorted(casos_dir.rglob("*.in"))
    tudo_certo = True

    for linguagem, caminho in dados["solucoes"].items():
        with tempfile.TemporaryDirectory() as temp:
            comando = preparar(linguagem, pasta / caminho, Path(temp))
            if comando is None:
                print(f"AVISO  {pasta.name} [{linguagem}]: compilador não instalado")
                continue
            erradas, pior, pior_caso = [], 0.0, ""
            for caso in casos:
                esperado = caso.with_suffix(".sol").read_text(encoding="utf-8", errors="replace")
                inicio = time.perf_counter()
                try:
                    with caso.open("rb") as entrada:
                        r = subprocess.run(comando, stdin=entrada, capture_output=True, timeout=LIMITE_SEGUNDOS)
                except subprocess.TimeoutExpired:
                    erradas.append(f"{caso.relative_to(casos_dir).as_posix()} (> {LIMITE_SEGUNDOS}s)")
                    continue
                tempo = time.perf_counter() - inicio
                if tempo > pior:
                    pior, pior_caso = tempo, caso.relative_to(casos_dir).as_posix()
                saida = r.stdout.decode("utf-8", errors="replace")
                if r.returncode != 0 or normalizar(saida) != normalizar(esperado):
                    erradas.append(caso.relative_to(casos_dir).as_posix())
            ok = not erradas
            tudo_certo &= ok
            print(f"{'ok    ' if ok else 'FALHA '} {pasta.name} [{linguagem}]: {len(casos)} casos oficiais, "
                  f"{len(erradas)} errados, mais lento {pior:.2f}s ({pior_caso})")
            for e in erradas[:5]:
                print(f"         errado: {e}")
    return tudo_certo


def main() -> int:
    filtro = sys.argv[1] if len(sys.argv) > 1 else ""
    pastas = [p.parent for p in sorted(PASTA_PROBLEMAS.glob("*/*/problema.json")) if filtro in p.parent.name]
    resultados = [verificar(p) for p in pastas]
    print(f"\n{sum(resultados)} de {len(resultados)} problemas sem erros nos casos oficiais")
    return 0 if all(resultados) else 1


if __name__ == "__main__":
    sys.exit(main())
