"""Gera os casos de teste (testes/NN.in e NN.out) dos problemas de 2021.

Uso (a partir da raiz do repositório):

    python scripts/gerar_testes.py

REGRA PRINCIPAL: a resposta esperada (.out) NUNCA vem da solução que está
sendo testada. Senão o teste só confirmaria o que o código já faz, erros
incluídos. Cada problema tem um ORÁCULO independente:

  - força bruta (testa todas as possibilidades), para entradas pequenas; ou
  - uma reimplementação escrita de outro jeito, conferida com os exemplos
    oficiais do enunciado; ou
  - construção: sorteamos a resposta primeiro e montamos a entrada a
    partir dela (Passatempo).

Os sorteios usam semente fixa: rodar de novo gera exatamente os mesmos
arquivos. Cada problema tem casos de borda escritos à mão + casos aleatórios.

Todos os casos respeitam as restrições oficiais de cada enunciado; quando o
enunciado não define um comportamento (ex.: dois registros T seguidos em
"Tempo de resposta"), esse caso NÃO é gerado.

Atenção: este script reescreve a pasta testes/ apenas dos problemas listados
no final do arquivo. Problemas novos podem ter um gerador aqui ou casos
escritos à mão (veja o CONTRIBUTING.md).
"""

from __future__ import annotations

import itertools
import math
import random
from collections import deque
from pathlib import Path

RAIZ = Path(__file__).resolve().parent.parent
PASTA = RAIZ / "problemas" / "programacao"


def gravar(problema: str, casos: list[tuple[str, str]]) -> None:
    """Grava os casos como testes/01.in, 01.out, 02.in ... (apaga os antigos)."""
    pasta = PASTA / problema / "testes"
    pasta.mkdir(exist_ok=True)
    for antigo in list(pasta.glob("*.in")) + list(pasta.glob("*.out")):
        antigo.unlink()
    for i, (entrada, saida) in enumerate(casos, start=1):
        (pasta / f"{i:02d}.in").write_text(entrada, encoding="utf-8", newline="\n")
        (pasta / f"{i:02d}.out").write_text(saida, encoding="utf-8", newline="\n")
    print(f"{problema}: {len(casos)} casos")


# ---------------------------------------------------------------------------
# Idade de Camila: a resposta é a mediana das três idades.
# ---------------------------------------------------------------------------
def idade() -> None:
    def oraculo(a, b, c):
        return sorted([a, b, c])[1]
    trios = [(6, 9, 7), (22, 25, 22), (5, 5, 5), (5, 5, 6), (100, 50, 75), (7, 6, 5)]  # idades de 5 a 100
    r = random.Random(1)
    trios += [tuple(r.randint(5, 100) for _ in range(3)) for _ in range(4)]
    assert all(5 <= x <= 100 for t in trios for x in t)
    gravar("2021-idade-de-camila", [(f"{a}\n{b}\n{c}\n", f"{oraculo(a, b, c)}\n") for a, b, c in trios])


# ---------------------------------------------------------------------------
# Zero para cancelar. Oráculo diferente da pilha da solução: marca cada
# número como "válido" e, a cada zero, procura de trás para frente o último
# número ainda válido.
# ---------------------------------------------------------------------------
def zero() -> None:
    def oraculo(nums):
        valido = [False] * len(nums)
        for i, x in enumerate(nums):
            if x != 0:
                valido[i] = True
            else:
                for j in range(i - 1, -1, -1):
                    if valido[j]:
                        valido[j] = False
                        break
        return sum(x for x, v in zip(nums, valido) if v)

    listas = [
        [1, 3, 5, 4, 0, 0, 7, 0, 0, 6],   # exemplo do enunciado (resposta 7)
        [5, 0],                            # tudo cancelado
        [8],                               # um número só
        [1, 2, 3, 0, 0, 0],                # zeros cancelam em ordem inversa
        [10, 20, 0, 30, 0, 40],
    ]
    r = random.Random(2)
    for _ in range(5):
        nums = []
        for _ in range(r.randint(5, 30)):
            # só sorteia zero se houver algo para cancelar (como no enunciado)
            pode_zero = sum(1 for x in nums if x) > nums.count(0)
            nums.append(0 if pode_zero and r.random() < 0.35 else r.randint(1, 100))
        listas.append(nums)
    assert oraculo(listas[0]) == 7, "oráculo não reproduz o exemplo oficial"
    gravar("2021-zero-para-cancelar",
           [(f"{len(n)}\n" + "".join(f"{x}\n" for x in n), f"{oraculo(n)}\n") for n in listas])


# ---------------------------------------------------------------------------
# Tempo de resposta. Oráculo: primeiro calcula o instante de cada evento
# (R ou E) e só depois soma os tempos de resposta. A solução faz tudo numa
# passada só; aqui são duas etapas separadas.
# ---------------------------------------------------------------------------
def tempo() -> None:
    def oraculo(registros):
        instantes, atual, espera_t, primeiro = [], 0, None, True
        for tipo, x in registros:
            if tipo == "T":
                espera_t = (espera_t or 0) + x
                continue
            if not primeiro:
                atual += espera_t if espera_t is not None else 1
            primeiro, espera_t = False, None
            instantes.append((tipo, x, atual))
        chegada, soma, pendente = {}, {}, set()
        for tipo, amigo, t in instantes:
            if tipo == "R":
                chegada[amigo] = t
                soma.setdefault(amigo, 0)
                pendente.add(amigo)
            elif amigo in pendente:
                soma[amigo] += t - chegada[amigo]
                pendente.discard(amigo)
        return "".join(f"{a} {-1 if a in pendente else soma[a]}\n" for a in sorted(soma))

    exemplo = [("R", 12), ("T", 2), ("R", 23), ("T", 3), ("R", 45), ("E", 45), ("R", 45),
               ("E", 23), ("R", 23), ("T", 2), ("E", 23), ("R", 34), ("E", 12), ("E", 34)]
    assert oraculo(exemplo) == "12 13\n23 8\n34 2\n45 -1\n", "oráculo não reproduz o exemplo oficial"

    casos = [
        exemplo,
        [("R", 1), ("E", 1)],                          # resposta imediata: 1 segundo
        [("R", 7)],                                    # nunca respondida: -1
        [("R", 5), ("T", 100), ("E", 5)],              # T com o valor máximo (100)
        [("R", 3), ("R", 4), ("E", 4), ("E", 3)],      # respostas fora de ordem
    ]
    r = random.Random(3)
    for _ in range(5):
        # Sequências válidas: só responde (E) a quem tem mensagem pendente e
        # só recebe (R) de quem não tem. Não começa nem termina com T.
        regs, pend = [], set()
        amigos = r.sample(range(1, 100), 5)
        while len(regs) < r.randint(6, 20):
            opcoes = ["R"] if not regs else ["R", "E", "T"]
            tipo = r.choice(opcoes)
            if tipo == "T" and regs[-1][0] != "T":
                regs.append(("T", r.randint(1, 100)))
            elif tipo == "E" and pend:
                a = r.choice(sorted(pend)); pend.discard(a); regs.append(("E", a))
            else:
                livres = [a for a in amigos if a not in pend]
                if livres:
                    a = r.choice(livres); pend.add(a); regs.append(("R", a))
        if regs[-1][0] == "T":
            regs.pop()
        casos.append(regs)
    gravar("2021-tempo-de-resposta",
           [(f"{len(c)}\n" + "".join(f"{t} {x}\n" for t, x in c), oraculo(c)) for c in casos])


# ---------------------------------------------------------------------------
# Cifra da Nlogônia. Oráculo: distâncias medidas pela posição no alfabeto da
# Nlogônia (a solução usa a tabela ASCII) e desempate explícito pela ordem.
# ---------------------------------------------------------------------------
def cifra() -> None:
    alfabeto = "abcdefghijklmnopqrstuvxz"
    vogais = "aeiou"

    def oraculo(palavra):
        saida = []
        for letra in palavra:
            if letra in vogais:
                saida.append(letra)
                continue
            i = alfabeto.index(letra)
            # min com chave (distância, posição): empate vai para a vogal que vem antes
            vogal = min(vogais, key=lambda v: (abs(alfabeto.index(v) - i), alfabeto.index(v)))
            seguintes = [c for c in alfabeto[i + 1:] if c not in vogais]
            saida.append(letra + vogal + (seguintes[0] if seguintes else letra))
        return "".join(saida)

    assert oraculo("c") == "cad" and oraculo("d") == "def", "regras do enunciado (c→a, d→e)"
    palavras = ["c", "d", "z", "aeiou", "vxz", "nlogonia", "bcdfghjklmnpqrstvxz", "rato"]
    r = random.Random(4)
    palavras += ["".join(r.choice(alfabeto) for _ in range(r.randint(3, 30))) for _ in range(4)]
    gravar("2021-cifra-da-nlogonia", [(f"{p}\n", f"{oraculo(p)}\n") for p in palavras])


# ---------------------------------------------------------------------------
# Média ou mediana. Oráculo: força bruta sobre C num intervalo que com
# certeza contém a resposta (2A − B ≥ −B).
# ---------------------------------------------------------------------------
def media() -> None:
    def oraculo(a, b):
        return min(c for c in range(-b - 1, 3 * b + 2) if 3 * sorted([a, b, c])[1] == a + b + c)

    pares = [(1, 3), (5, 5), (1, 1), (2, 100), (10, 11)]
    r = random.Random(5)
    for _ in range(5):
        a = r.randint(1, 60)
        pares.append((a, r.randint(a, 80)))
    gravar("2021-media-ou-mediana", [(f"{a} {b}\n", f"{oraculo(a, b)}\n") for a, b in pares])


# ---------------------------------------------------------------------------
# Passatempo. Oráculo por CONSTRUÇÃO: sorteamos os valores das variáveis,
# montamos a grade e calculamos as somas. A resposta certa é conhecida desde
# o início. Só aproveitamos grades que dão para resolver por dedução (uma
# incógnita por linha/coluna de cada vez), que é o que o problema garante.
# ---------------------------------------------------------------------------
def passatempo() -> None:
    def resolvivel(grade, linhas, colunas):
        conhecidos = set()
        grupos = [list(l) for l in grade] + [list(c) for c in zip(*grade)]
        mudou = True
        while mudou:
            mudou = False
            for g in grupos:
                faltam = set(g) - conhecidos
                if len(faltam) == 1:
                    conhecidos |= faltam
                    mudou = True
        return conhecidos == {v for l in grade for v in l}

    def montar(grade, valores):
        L, C = len(grade), len(grade[0])
        entrada = f"{L} {C}\n"
        for linha in grade:
            entrada += " ".join(linha) + f" {sum(valores[v] for v in linha)}\n"
        entrada += " ".join(str(sum(valores[grade[i][j]] for i in range(L))) for j in range(C)) + "\n"
        saida = "".join(f"{v} {valores[v]}\n" for v in sorted(valores))
        return entrada, saida

    # Restrições oficiais: 1 <= L <= 100, 2 <= C <= 100; somas podem ser negativas.
    casos = [montar([["aa", "aa"]], {"aa": 7}),
             montar([["aa", "aa"], ["bb", "aa"]], {"aa": 3, "bb": 10}),
             montar([["xy", "zz", "xy"]], {"xy": -4, "zz": 0})]
    r = random.Random(6)
    nomes = ["".join(p) for p in itertools.product("abcdefghij", repeat=2)]
    while len(casos) < 10:
        L, C = r.randint(1, 5), r.randint(2, 5)
        variaveis = r.sample(nomes, r.randint(1, min(6, L * C)))
        grade = [[r.choice(variaveis) for _ in range(C)] for _ in range(L)]
        usadas = sorted({v for l in grade for v in l})
        if resolvivel(grade, L, C):
            casos.append(montar(grade, {v: r.randint(-50, 50) for v in usadas}))
    gravar("2021-passatempo", casos)


# ---------------------------------------------------------------------------
# Retângulo. Oráculo geométrico: coloca as árvores de verdade no círculo
# (seno e cosseno) e testa todas as quádruplas: é retângulo quando as duas
# diagonais têm o mesmo ponto médio e o mesmo comprimento.
# ---------------------------------------------------------------------------
def retangulo() -> None:
    def oraculo(arcos):
        total = sum(arcos)
        pos = [sum(arcos[:i]) for i in range(len(arcos))]
        pts = [(math.cos(2 * math.pi * p / total), math.sin(2 * math.pi * p / total)) for p in pos]
        perto = lambda a, b: abs(a - b) < 1e-9
        for q in itertools.combinations(pts, 4):
            for (a, b), (c, d) in [((0, 1), (2, 3)), ((0, 2), (1, 3)), ((0, 3), (1, 2))]:
                A, B, Cc, D = q[a], q[b], q[c], q[d]
                if (perto(A[0] + B[0], Cc[0] + D[0]) and perto(A[1] + B[1], Cc[1] + D[1])
                        and perto(math.dist(A, B), math.dist(Cc, D))):
                    return "S"
        return "N"

    listas = [[3, 3, 4, 2, 6, 2, 2, 2],  # exemplo do enunciado (S)
              [1, 1, 1, 1],               # quadrado
              [1, 2, 1, 2],               # retângulo não quadrado
              [1, 1, 1, 2],               # total ímpar
              [2, 1, 2, 1, 1, 1]]         # um diâmetro só: N
    r = random.Random(7)
    for _ in range(6):
        listas.append([r.randint(1, 4) for _ in range(r.randint(4, 9))])
    assert oraculo(listas[0]) == "S"
    gravar("2021-retangulo", [(f"{len(l)}\n{' '.join(map(str, l))}\n", f"{oraculo(l)}\n") for l in listas])


# ---------------------------------------------------------------------------
# Cálculo rápido. Oráculo: força bruta, somando os dígitos com aritmética
# (% 10 e // 10), e não convertendo para texto como a solução.
# ---------------------------------------------------------------------------
def calculo() -> None:
    def soma_digitos(n):
        s = 0
        while n:
            s, n = s + n % 10, n // 10
        return s

    def oraculo(s, a, b):
        return sum(1 for n in range(a, b + 1) if soma_digitos(n) == s)

    trios = [(1, 1, 10000), (36, 1, 10000), (35, 1, 10000), (5, 5, 5), (5, 6, 6), (9, 1, 100)]  # 1 <= S <= 36
    r = random.Random(8)
    for _ in range(4):
        a = r.randint(1, 10000)
        trios.append((r.randint(1, 36), a, r.randint(a, 10000)))
    assert all(1 <= s <= 36 and 1 <= a <= b <= 10000 for s, a, b in trios)
    gravar("2021-calculo-rapido", [(f"{s}\n{a}\n{b}\n", f"{oraculo(s, a, b)}\n") for s, a, b in trios])


# ---------------------------------------------------------------------------
# Lista palíndroma. Oráculo: busca em largura (BFS) sobre todas as listas
# alcançáveis por contrações; a primeira palíndroma encontrada usa o mínimo
# de operações. Exponencial: só para listas pequenas (N <= 8).
# ---------------------------------------------------------------------------
def lista() -> None:
    def oraculo(valores):
        inicio = tuple(valores)
        vistos, fila = {inicio}, deque([(inicio, 0)])
        while fila:
            atual, passos = fila.popleft()
            if atual == atual[::-1]:
                return passos
            for i in range(len(atual) - 1):
                nova = atual[:i] + (atual[i] + atual[i + 1],) + atual[i + 2:]
                if nova not in vistos:
                    vistos.add(nova)
                    fila.append((nova, passos + 1))

    listas = [[7], [1, 2, 1], [1, 2], [1, 1, 1, 1], [3, 1, 2, 4, 2], [1, 2, 3, 4, 5]]
    r = random.Random(9)
    for _ in range(6):
        listas.append([r.randint(1, 5) for _ in range(r.randint(2, 8))])
    gravar("2021-lista-palindroma",
           [(f"{len(l)}\n{' '.join(map(str, l))}\n", f"{oraculo(l)}\n") for l in listas])


# ---------------------------------------------------------------------------
# Poligrama. Oráculo: aplica a definição diretamente, contando letras
# (a solução ordena os pedaços; aqui comparamos contagens).
# ---------------------------------------------------------------------------
def poligrama() -> None:
    from collections import Counter

    def oraculo(p):
        n = len(p)
        for t in range(1, n):
            if n % t == 0:
                blocos = [Counter(p[i:i + t]) for i in range(0, n, t)]
                if all(b == blocos[0] for b in blocos):
                    return p[:t]
        return "*"

    palavras = ["a", "aa", "ab", "abba", "abcbca", "abcde", "aabbab", "abcabcabc", "ababab"]
    r = random.Random(10)
    for _ in range(4):
        raiz = "".join(r.choice("abc") for _ in range(r.randint(1, 4)))
        partes = ["".join(r.sample(raiz, len(raiz))) for _ in range(r.randint(1, 4))]
        palavras.append("".join(partes))  # às vezes um poligrama, às vezes não (1 parte)
    gravar("2021-poligrama", [(f"{len(p)}\n{p}\n", f"{oraculo(p)}\n") for p in palavras])


if __name__ == "__main__":
    for gerar in (idade, zero, tempo, cifra, media, passatempo, retangulo, calculo, lista, poligrama):
        gerar()
