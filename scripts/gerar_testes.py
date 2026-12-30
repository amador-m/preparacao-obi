"""Gera os casos de teste (testes/NN.in e NN.out) dos problemas cadastrados.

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


# ---------------------------------------------------------------------------
# Sanduíche. Dois oráculos:
#  - força bruta ingênua (N <= 12): para cada subconjunto, testa um por um
#    todos os pares proibidos (a solução faz isso com máscaras e reaproveita
#    subconjuntos menores; aqui não há nenhum truque);
#  - fórmula, para N = 20, em grafos com resposta conhecida.
# Restrições: 1 <= N <= 20, 0 <= M <= 400, 1 <= X < Y <= N. Como só existem
# 190 pares distintos com N = 20, o limite M <= 400 admite pares repetidos.
# ---------------------------------------------------------------------------
def sanduiche() -> None:
    def oraculo(n, pares):
        total = 0
        for k in range(1, n + 1):
            for grupo in itertools.combinations(range(1, n + 1), k):
                presentes = set(grupo)
                if not any(x in presentes and y in presentes for x, y in pares):
                    total += 1
        return total

    def caso(n, pares, resposta):
        return (f"{n} {len(pares)}\n" + "".join(f"{x} {y}\n" for x, y in pares), f"{resposta}\n")

    exemplos = [(3, [(2, 3), (1, 2)], 4), (3, [], 7), (3, [(1, 2), (2, 3), (1, 3)], 3)]
    for n, pares, esperado in exemplos:
        assert oraculo(n, pares) == esperado, "oráculo não reproduz os exemplos oficiais"

    casos = [caso(n, pares, oraculo(n, pares)) for n, pares in [
        (1, []),                                  # um ingrediente só
        (2, [(1, 2)]),                            # o único par é proibido
        (4, [(1, 2), (1, 2), (3, 4)]),            # par repetido conta como uma proibição
    ]]
    # N = 20, resposta por fórmula
    todos = list(itertools.combinations(range(1, 21), 2))
    casos.append(caso(20, [], 2 ** 20 - 1))                                    # nenhuma proibição
    casos.append(caso(20, todos, 20))                                          # tudo proibido: só sanduíches de 1 ingrediente
    casos.append(caso(20, [(2 * i + 1, 2 * i + 2) for i in range(10)], 3 ** 10 - 1))  # 10 pares separados: 3 escolhas por par
    casos.append(caso(20, [(1, j) for j in range(2, 21)], 2 ** 19))           # estrela: sem o 1 (2^19 - 1) + só o 1 (1)
    casos.append(caso(20, todos + todos[:210], 20))                            # M = 400 com repetições
    r = random.Random(11)
    for _ in range(4):
        n = r.randint(4, 12)
        pares = [tuple(sorted(r.sample(range(1, n + 1), 2))) for _ in range(r.randint(0, 2 * n))]
        casos.append(caso(n, pares, oraculo(n, pares)))
    gravar("2021-sanduiche", casos)


# ---------------------------------------------------------------------------
# Senha da Vó Zinha. Dois oráculos independentes, conferidos entre si:
#  - força bruta (casos pequenos): gera todas as senhas, ordena e pega a P-ésima;
#  - contagem gulosa (casos grandes): da esquerda para a direita, escolhe a
#    menor letra cujo "bloco" de senhas ainda contém a P-ésima. A solução
#    converte P - 1 para base mista da direita para a esquerda; aqui o
#    raciocínio é outro (descontar blocos inteiros).
# Restrições: 1 <= N <= 500, 1 <= M <= N, 1 <= K <= 26, 1 <= P <= 10^9 e P
# não passa do total de senhas. O enunciado não diz se uma palavra pode ter
# letras repetidas, então os testes só usam palavras com letras distintas.
# ---------------------------------------------------------------------------
def senha() -> None:
    def bruta(modelo, palavras, p):
        todas = set()
        for escolha in itertools.product(*palavras):
            letras = iter(escolha)
            todas.add("".join(next(letras) if c == "#" else c for c in modelo))
        return sorted(todas)[p - 1]

    def gulosa(modelo, palavras, p):
        tamanhos = [len(set(w)) for w in palavras]
        saida, k = [], 0
        for c in modelo:
            if c != "#":
                saida.append(c)
                continue
            depois = math.prod(tamanhos[k + 1:])  # senhas para cada escolha desta letra
            for letra in sorted(set(palavras[k])):
                if p <= depois:
                    saida.append(letra)
                    break
                p -= depois
            k += 1
        return "".join(saida)

    def caso(modelo, palavras, p, resposta):
        return (f"{len(modelo)} {len(palavras)} {len(palavras[0])}\n{modelo}\n"
                + "".join(f"{w}\n" for w in palavras) + f"{p}\n", f"{resposta}\n")

    alfabeto = "abcdefghijklmnopqrstuvwxyz"
    exemplos = [("x#yy#z", ["ab", "cd"], 3, "xbyycz"), ("#gof", ["abc"], 2, "bgof")]
    for modelo, palavras, p, esperado in exemplos:
        assert bruta(modelo, palavras, p) == esperado == gulosa(modelo, palavras, p), "exemplos oficiais"

    pequenos = [("#", ["z"], 1), ("a#b", ["cab"], 3), ("##", ["ba", "dc"], 1), ("##", ["ba", "dc"], 4),
                ("#x#x#", ["ab", "ab", "ab"], 6)]
    r = random.Random(12)
    for _ in range(4):
        m, k = r.randint(1, 4), r.randint(1, 4)
        n = r.randint(m, m + 5)
        posicoes = set(r.sample(range(n), m))
        modelo = "".join("#" if i in posicoes else r.choice(alfabeto) for i in range(n))
        palavras = ["".join(r.sample(alfabeto, k)) for _ in range(m)]
        pequenos.append((modelo, palavras, r.randint(1, k ** m)))
    casos = []
    for modelo, palavras, p in pequenos:
        resposta = bruta(modelo, palavras, p)
        assert resposta == gulosa(modelo, palavras, p), "os dois oráculos discordam"
        casos.append(caso(modelo, palavras, p, resposta))

    # casos grandes (só a contagem gulosa; a força bruta seria impossível)
    grande = "#" * 500
    palavras = ["".join(r.sample(alfabeto, 26)) for _ in range(500)]
    casos.append(caso(grande, palavras, 10 ** 9, gulosa(grande, palavras, 10 ** 9)))   # N = M = 500, K = 26, P máximo
    casos.append(caso("#" + "a" * 499, [alfabeto[::-1]], 26, gulosa("#" + "a" * 499, [alfabeto[::-1]], 26)))  # última senha
    gravar("2021-senha-da-vo-zinha", casos)



# ===========================================================================
# OBI 2025 · Fase 1
# ===========================================================================

# Pizzaria. Oráculo: monta a lista de fatias, uma a uma, e conta as que
# sobram depois das duas reservadas. Restrições: 1 <= G, P <= 10.
def pizzaria() -> None:
    def oraculo(g, p):
        fatias = ["grande"] * (8 * g) + ["pequena"] * (4 * p)
        return len(fatias[2:])
    pares = [(2, 3), (7, 4), (1, 2), (1, 1), (10, 10), (10, 1), (1, 10)]
    r = random.Random(13)
    pares += [(r.randint(1, 10), r.randint(1, 10)) for _ in range(3)]
    assert [oraculo(*p) for p in pares[:3]] == [26, 70, 14], "exemplos oficiais"
    gravar("2025-pizzaria", [(f"{g}\n{p}\n", f"{oraculo(g, p)}\n") for g, p in pares])


# Café com Leite. Oráculo: o conjunto de volumes aceitos pelo cliente
# (range) e a pergunta "o volume de leite está nele?".
# Restrições: 100 <= C <= 500, 0 <= A <= B < C, 10 <= D <= 100.
def cafe_com_leite() -> None:
    def oraculo(a, b, c, d):
        return "S" if (c - d) in range(a, b + 1) else "N"
    casos = [(130, 150, 170, 30), (220, 230, 240, 30), (0, 200, 300, 45), (120, 120, 200, 80),
             (90, 90, 100, 10), (0, 0, 100, 100), (0, 398, 500, 100), (401, 499, 500, 100)]
    r = random.Random(14)
    while len(casos) < 12:
        c, d = r.randint(100, 500), r.randint(10, 100)
        a = r.randint(0, c - 1); b = r.randint(a, c - 1)
        casos.append((a, b, c, d))
    assert all(100 <= c <= 500 and 0 <= a <= b < c and 10 <= d <= 100 for a, b, c, d in casos)
    assert [oraculo(*x) for x in casos[:4]] == ["S", "N", "N", "S"], "exemplos oficiais"
    gravar("2025-cafe-com-leite", [(f"{a}\n{b}\n{c}\n{d}\n", f"{oraculo(a, b, c, d)}\n") for a, b, c, d in casos])


# Fila. Oráculos: força bruta O(N^2) (compara cada aluno com todos à
# frente) para N pequeno; fórmula para N = 100.000 em filas com resposta
# conhecida. Restrições: 1 <= N <= 100.000, 1 <= a_i <= 10^9.
def fila() -> None:
    def bruta(a):
        return sum(1 for i in range(len(a)) if any(a[j] >= a[i] for j in range(i + 1, len(a))))
    def caso(a, resposta):
        return (f"{len(a)}\n{' '.join(map(str, a))}\n", f"{resposta}\n")
    exemplos = [([200, 180, 190, 140, 160], 2), ([180, 180, 170, 150, 190], 4), ([150, 150], 1)]
    assert all(bruta(a) == x for a, x in exemplos), "exemplos oficiais"
    casos = [caso(a, bruta(a)) for a in ([7], [1, 2], [2, 1], [10 ** 9, 10 ** 9, 1], [3, 1, 2])]
    r = random.Random(15)
    for _ in range(4):
        a = [r.randint(1, 6) for _ in range(r.randint(2, 40))]
        casos.append(caso(a, bruta(a)))
    n = 100_000
    casos.append(caso(list(range(1, n + 1)), n - 1))       # crescente: todos menos o último escondidos
    casos.append(caso(list(range(n, 0, -1)), 0))           # decrescente: todos visíveis
    casos.append(caso([5] * n, n - 1))                      # todos iguais: só o último visível
    gravar("2025-fila", casos)


# Festa Junina. Oráculo: calcula explicitamente os DOIS roteiros e pega o
# menor (a solução usa a fórmula 2 * (máximo - mínimo)).
# Restrições: 0 <= E, S, L <= 1000, posições distintas.
def festa_junina() -> None:
    def oraculo(e, s, l):
        return min(abs(e - s) + abs(s - l) + abs(l - e), abs(e - l) + abs(l - s) + abs(s - e))
    trios = [(10, 5, 13), (4, 25, 17), (1000, 0, 500), (0, 1, 2), (2, 1, 0), (500, 0, 1000), (0, 1000, 999)]
    r = random.Random(16)
    while len(trios) < 11:
        trios.append(tuple(r.sample(range(0, 1001), 3)))
    assert all(len(set(t)) == 3 for t in trios)
    assert [oraculo(*t) for t in trios[:3]] == [16, 42, 2000], "exemplos oficiais"
    gravar("2025-festa-junina", [(f"{e}\n{s}\n{l}\n", f"{oraculo(e, s, l)}\n") for e, s, l in trios])


# Dieta. Oráculo: definição direta (soma das calorias), escrita com uma
# tabela de calorias por nutriente. Restrições: 1 <= N <= 30,
# 1 <= M <= 300.000, 0 <= P, G, C <= 500 e o total não passa de M.
def dieta() -> None:
    caloria = {"proteina": 4, "gordura": 9, "carboidrato": 4}
    def oraculo(m, refeicoes):
        total = sum(caloria["proteina"] * p + caloria["gordura"] * g + caloria["carboidrato"] * c for p, g, c in refeicoes)
        return m - total
    def caso(m, refeicoes):
        return (f"{len(refeicoes)} {m}\n" + "".join(f"{p} {g} {c}\n" for p, g, c in refeicoes), f"{oraculo(m, refeicoes)}\n")
    assert oraculo(2000, [(65, 15, 20), (40, 20, 25), (50, 10, 35)]) == 655 and oraculo(3700, [(50, 300, 200)]) == 0
    casos = [caso(1, [(0, 0, 0)]), caso(300_000, [(0, 0, 0)]),
             caso(255_000, [(500, 500, 500)] * 30)]           # máximo de refeições e de gramas: exatamente 255.000
    r = random.Random(17)
    while len(casos) < 10:
        refeicoes = [tuple(r.randint(0, 500) for _ in range(3)) for _ in range(r.randint(1, 30))]
        total = sum(4 * p + 9 * g + 4 * c for p, g, c in refeicoes)
        m = r.randint(total, 300_000) if total <= 300_000 else None
        if m:
            casos.append(caso(m, refeicoes))
    gravar("2025-dieta", casos)


# Cafeteria. Oráculo matemático: existe múltiplo de D em [C - B, C - A]?
# (a solução testa todas as quantidades de doses). Os dois métodos também
# são comparados em TODAS as entradas com C <= 200, para ganhar confiança.
# Restrições: 100 <= C <= 500, 0 <= A <= B < C, 10 <= D <= 100.
def cafeteria() -> None:
    def oraculo(a, b, c, d):
        menor_multiplo = -(-(c - b) // d) * d   # D * teto((C - B) / D)
        return "S" if menor_multiplo <= c - a else "N"
    def forca_bruta(a, b, c, d):
        return "S" if any(a <= c - k * d <= b for k in range(c // d + 1)) else "N"
    for c in range(100, 201, 7):
        for d in range(10, 101, 3):
            for a in range(0, c, 5):
                for b in range(a, c, 5):
                    assert oraculo(a, b, c, d) == forca_bruta(a, b, c, d), (a, b, c, d)
    casos = [(130, 150, 200, 30), (200, 210, 250, 30), (120, 120, 295, 35), (0, 10, 500, 90),
             (0, 0, 100, 10), (0, 0, 100, 30), (499, 499, 500, 100), (0, 499, 500, 100)]
    r = random.Random(18)
    while len(casos) < 14:
        c, d = r.randint(100, 500), r.randint(10, 100)
        a = r.randint(0, c - 1); b = r.randint(a, min(c - 1, a + r.choice([0, 5, 30])))
        casos.append((a, b, c, d))
    assert all(100 <= c <= 500 and 0 <= a <= b < c and 10 <= d <= 100 for a, b, c, d in casos)
    assert [oraculo(*x) for x in casos[:4]] == ["S", "N", "S", "N"], "exemplos oficiais"
    gravar("2025-cafeteria", [(f"{a}\n{b}\n{c}\n{d}\n", f"{oraculo(a, b, c, d)}\n") for a, b, c, d in casos])


# Gráfico de Barras. Oráculo: monta a matriz coluna por coluna (cada barra
# de baixo para cima) e depois a lê linha por linha, de cima para baixo.
# Restrições: 1 <= N <= 100, 0 <= X_i <= 100, pelo menos um X_i > 0.
def grafico_de_barras() -> None:
    def oraculo(xs):
        h = max(xs)
        colunas = [["1"] * x + ["0"] * (h - x) for x in xs]       # índice 0 = base
        return "".join(" ".join(col[linha] for col in colunas) + "\n" for linha in range(h - 1, -1, -1))
    listas = [[4, 2, 5, 3], [1, 2, 1, 2, 1], [1, 2, 3, 4, 5, 6, 7, 8], [1], [0, 0, 3, 0], [100] * 100, [100] + [0] * 99]
    r = random.Random(19)
    while len(listas) < 10:
        xs = [r.randint(0, 12) for _ in range(r.randint(1, 15))]
        if max(xs) > 0:
            listas.append(xs)
    assert oraculo([1, 2, 1, 2, 1]) == "0 1 0 1 0\n1 1 1 1 1\n", "exemplo oficial"
    gravar("2025-grafico-de-barras", [(f"{len(x)}\n{' '.join(map(str, x))}\n", oraculo(x)) for x in listas])



# ===========================================================================
# OBI 2024 · Fase 1
# ===========================================================================

# Ogro. Oráculo: tabela com TODAS as 30 entradas válidas, montada pela regra
# do enunciado; os testes usam todas. Restrições: 0 <= E, D <= 5, E != D.
def ogro() -> None:
    tabela = {(e, d): (e + d if e > d else 2 * (d - e)) for e in range(6) for d in range(6) if e != d}
    assert tabela[(1, 0)] == 1 and tabela[(2, 5)] == 6, "exemplos oficiais"
    gravar("2024-ogro", [(f"{e}\n{d}\n", f"{r}\n") for (e, d), r in sorted(tabela.items())])


# Relógio. Oráculo: a biblioteca datetime do Python soma o atraso a uma data
# qualquer (a solução faz a conta em segundos com % 86400).
# Restrições: 0 <= H <= 23, 0 <= M, S <= 59, 0 <= T <= 10^9.
def relogio() -> None:
    from datetime import datetime, timedelta
    def oraculo(h, m, s, t):
        novo = datetime(2000, 1, 1, h, m, s) + timedelta(seconds=t)
        return f"{novo.hour}\n{novo.minute}\n{novo.second}\n"
    casos = [(3, 14, 15, 1), (11, 59, 59, 1), (20, 24, 0, 2024), (1, 0, 1, 99101),
             (0, 0, 0, 0), (23, 59, 59, 1), (23, 59, 59, 10 ** 9), (0, 0, 0, 86400), (12, 30, 45, 86399)]
    r = random.Random(20)
    casos += [(r.randint(0, 23), r.randint(0, 59), r.randint(0, 59), r.randint(0, 10 ** 9)) for _ in range(3)]
    assert oraculo(20, 24, 0, 2024) == "20\n57\n44\n" and oraculo(1, 0, 1, 99101) == "4\n31\n42\n", "exemplos oficiais"
    gravar("2024-relogio", [(f"{h}\n{m}\n{s}\n{t}\n", oraculo(h, m, s, t)) for h, m, s, t in casos])


# Concurso. Oráculo: a definição do enunciado, testando todos os cortes
# possíveis (1 a 100) e pegando o maior que aprova pelo menos K.
# Restrições: 1 <= K <= N <= 500, 1 <= A_i <= 100.
def concurso() -> None:
    def oraculo(k, notas):
        return max(c for c in range(1, 101) if sum(1 for a in notas if a >= c) >= k)
    def caso(k, notas):
        return (f"{len(notas)} {k}\n{' '.join(map(str, notas))}\n", f"{oraculo(k, notas)}\n")
    exemplos = [(1, [92, 83, 98], 98), (2, [1, 2, 3, 4], 3), (3, [20, 20, 10, 20, 30], 20), (5, [1, 2, 2, 1, 2, 2, 1, 1, 1, 1], 1)]
    assert all(oraculo(k, n) == x for k, n, x in exemplos), "exemplos oficiais"
    casos = [caso(1, [7]), caso(500, [100] * 500), caso(500, list(range(1, 101)) * 5), caso(1, list(range(1, 101)) * 5)]
    r = random.Random(21)
    for _ in range(6):
        n = r.randint(1, 500)
        casos.append(caso(r.randint(1, n), [r.randint(1, r.choice([2, 100])) for _ in range(n)]))
    gravar("2024-concurso", casos)


# Jogo da Vida. Oráculo com outra representação: o conjunto das células
# vivas e um dicionário que conta, para cada posição, quantas vivas há em
# volta (a solução usa uma matriz com moldura). Padrões clássicos conferem
# o oráculo: bloco (não muda), pisca-pisca (período 2) e planador.
# Restrições: 1 <= N <= 50, 1 <= Q <= 100.
def jogo_da_vida() -> None:
    from collections import Counter
    def oraculo(n, q, linhas):
        vivas = {(i, j) for i in range(n) for j in range(n) if linhas[i][j] == "1"}
        for _ in range(q):
            contagem = Counter((i + di, j + dj) for i, j in vivas
                               for di in (-1, 0, 1) for dj in (-1, 0, 1) if di or dj)
            vivas = {p for p, c in contagem.items()
                     if 0 <= p[0] < n and 0 <= p[1] < n and (c == 3 or (c == 2 and p in vivas))}
        return "".join("".join("1" if (i, j) in vivas else "0" for j in range(n)) + "\n" for i in range(n))
    def caso(q, linhas):
        return (f"{len(linhas)} {q}\n" + "".join(l + "\n" for l in linhas), oraculo(len(linhas), q, linhas))
    bloco = ["0000", "0110", "0110", "0000"]
    pisca = ["00000", "00100", "00100", "00100", "00000"]
    assert oraculo(4, 7, bloco) == "".join(l + "\n" for l in bloco), "o bloco não muda"
    assert oraculo(5, 2, pisca) == "".join(l + "\n" for l in pisca), "o pisca-pisca volta em 2 passos"
    assert oraculo(5, 1, pisca) == "00000\n00000\n01110\n00000\n00000\n", "o pisca-pisca gira"
    planador = ["0100000000", "0010000000", "1110000000"] + ["0" * 10] * 7
    p4 = oraculo(10, 4, planador).split()
    assert p4[1] == "0010000000" and p4[2] == "0001000000" and p4[3] == "0111000000", "o planador anda 1 diagonal a cada 4 passos"
    casos = [caso(1, ["1"]), caso(1, ["0"]), caso(7, bloco), caso(1, pisca), caso(100, pisca),
             caso(4, planador), caso(100, planador),        # o planador bate no canto e vira um bloco
             caso(1, ["1" * 50] * 50)]                       # tudo vivo: só os 4 cantos sobrevivem
    r = random.Random(22)
    casos.append(caso(100, ["".join(r.choice("01") for _ in range(50)) for _ in range(50)]))   # pior caso
    casos.append(caso(r.randint(1, 20), ["".join(r.choice("0001") for _ in range(12)) for _ in range(12)]))
    gravar("2024-jogo-da-vida", casos)


if __name__ == "__main__":
    for gerar in (idade, zero, tempo, cifra, media, passatempo, retangulo, calculo, lista, poligrama,
                  sanduiche, senha,
                  pizzaria, cafe_com_leite, fila, festa_junina, dieta, cafeteria, grafico_de_barras,
                  ogro, relogio, concurso, jogo_da_vida):
        gerar()
