"""Roda todas as soluções contra os casos de teste de cada problema.

Uso (a partir da raiz do repositório):

    python scripts/testar.py                    # todos os problemas
    python scripts/testar.py 2021-retangulo     # só os que contêm esse texto no id

Para cada problema em problemas/<modalidade>/<id>/:
  - lê as soluções cadastradas em problema.json ("solucoes");
  - compila, se for Java ou C++;
  - executa cada testes/NN.in e compara a saída com testes/NN.out.

Comparação: espaços no fim das linhas e linhas vazias no final são
ignorados (a OBI também costuma ignorá-los); todo o resto precisa ser igual.

Sai com código 1 se algum teste falhar. É isso que faz o GitHub Actions
barrar a publicação do site quando uma solução quebra.
"""

from __future__ import annotations

import json
import shutil
import subprocess
import sys
import tempfile
import time
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA_PROBLEMAS = RAIZ / "problemas"
LIMITE_SEGUNDOS = 10  # bem folgado: aqui testamos correção, não velocidade


def normalizar(saida: str) -> list[str]:
    linhas = [linha.rstrip() for linha in saida.replace("\r\n", "\n").split("\n")]
    while linhas and not linhas[-1]:
        linhas.pop()
    return linhas


def preparar(linguagem: str, arquivo: Path, pasta_temp: Path) -> list[str] | None:
    """Devolve o comando que executa a solução (compilando antes, se preciso).

    Devolve None quando o compilador não está instalado nesta máquina: o
    teste é pulado com aviso. No GitHub Actions todos estão instalados.
    """
    if linguagem == "python":
        return [sys.executable, str(arquivo)]

    if linguagem == "cpp":
        if not shutil.which("g++"):
            return None
        executavel = pasta_temp / "solucao"
        # -O2 e C++17 são as opções usuais em juízes de olimpíada
        subprocess.run(["g++", "-O2", "-std=c++17", "-o", str(executavel), str(arquivo)],
                       check=True, capture_output=True, text=True)
        return [str(executavel)]

    if linguagem == "java":
        if not shutil.which("javac"):
            return None
        subprocess.run(["javac", "-encoding", "UTF-8", "-d", str(pasta_temp), str(arquivo)],
                       check=True, capture_output=True, text=True)
        return ["java", "-cp", str(pasta_temp), arquivo.stem]

    raise ValueError(f"linguagem não suportada: {linguagem}")


def testar_problema(pasta: Path) -> tuple[int, int, list[str]]:
    """Devolve (testes que passaram, testes que falharam, mensagens)."""
    dados = json.loads((pasta / "problema.json").read_text(encoding="utf-8"))
    casos = sorted((pasta / "testes").glob("*.in"))
    passou, falhou, mensagens = 0, 0, []

    if not casos:
        mensagens.append("  AVISO  nenhum caso de teste em testes/")
        return 0, 0, mensagens

    for linguagem, caminho in dados["solucoes"].items():
        with tempfile.TemporaryDirectory() as temp:
            try:
                comando = preparar(linguagem, pasta / caminho, Path(temp))
            except subprocess.CalledProcessError as erro:
                falhou += len(casos)
                mensagens.append(f"  FALHA  {linguagem}: erro de compilação\n{erro.stderr}")
                continue
            if comando is None:
                mensagens.append(f"  AVISO  {linguagem}: compilador não instalado, testes pulados")
                continue

            pior_tempo = 0.0
            for caso in casos:
                esperado = (caso.with_suffix(".out")).read_text(encoding="utf-8")
                inicio = time.perf_counter()
                try:
                    resultado = subprocess.run(comando, input=caso.read_text(encoding="utf-8"),
                                               capture_output=True, text=True, timeout=LIMITE_SEGUNDOS)
                except subprocess.TimeoutExpired:
                    falhou += 1
                    mensagens.append(f"  FALHA  {linguagem} {caso.name}: passou de {LIMITE_SEGUNDOS}s")
                    continue
                pior_tempo = max(pior_tempo, time.perf_counter() - inicio)

                if resultado.returncode != 0:
                    falhou += 1
                    ultima = resultado.stderr.strip().splitlines()[-1:] or [""]
                    mensagens.append(f"  FALHA  {linguagem} {caso.name}: erro ao executar: {ultima[0]}")
                elif normalizar(resultado.stdout) != normalizar(esperado):
                    falhou += 1
                    mensagens.append(
                        f"  FALHA  {linguagem} {caso.name}: saída diferente\n"
                        f"         esperado: {normalizar(esperado)[:5]}\n"
                        f"         obtido:   {normalizar(resultado.stdout)[:5]}")
                else:
                    passou += 1
            mensagens.append(f"  ok     {linguagem}: {len(casos)} casos (mais lento: {pior_tempo:.2f}s)")

    return passou, falhou, mensagens


def main() -> int:
    filtro = sys.argv[1] if len(sys.argv) > 1 else ""
    pastas = [p.parent for p in sorted(PASTA_PROBLEMAS.glob("*/*/problema.json")) if filtro in p.parent.name]
    total_ok = total_falha = 0

    for pasta in pastas:
        ok, falha, mensagens = testar_problema(pasta)
        total_ok += ok
        total_falha += falha
        print(f"{'FALHOU' if falha else 'passou'}  {pasta.name}")
        for msg in mensagens:
            print(msg)

    print(f"\n{len(pastas)} problemas · {total_ok} testes passaram · {total_falha} falharam")
    return 1 if total_falha else 0


if __name__ == "__main__":
    sys.exit(main())
