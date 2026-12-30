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



# ===========================================================================
# OBI 2025 · Fase 2
# ===========================================================================

# Arara!. Oráculos: força bruta (testa todas as escolhas de N gaiolas) para
# M pequeno; para M grande, simulação gulosa (coloca cada arara na primeira
# gaiola permitida). A solução usa a fórmula 5N - 4 <= M.
# Restrições: 1 <= N, M <= 1000.
def arara() -> None:
    def bruta(n, m):
        return "S" if any(all(b - a >= 5 for a, b in zip(c, c[1:]))
                          for c in itertools.combinations(range(1, m + 1), n)) else "N"
    def gulosa(n, m):
        colocadas, ultima = 0, -10
        for g in range(1, m + 1):
            if g - ultima >= 5:
                colocadas, ultima = colocadas + 1, g
        return "S" if colocadas >= n else "N"
    for n in range(1, 5):
        for m in range(1, 17):
            assert bruta(n, m) == gulosa(n, m), (n, m)
    pares = [(2, 10), (3, 10), (3, 11), (1, 1), (2, 5), (2, 6), (1000, 1000), (200, 996), (200, 995), (1, 1000), (13, 61)]
    assert [gulosa(*p) for p in pares[:3]] == ["S", "N", "S"], "exemplos oficiais"
    gravar("2025-arara", [(f"{n} {m}\n", f"{gulosa(n, m)}\n") for n, m in pares])


# Placar do Jogo. Oráculo: junta todos os gols como (minuto, quem), ordena e
# percorre (a solução intercala as listas com dois ponteiros).
# Restrições: 0 <= P, C <= 50, minutos de 1 a 100, sem minuto repetido.
def placar_do_jogo() -> None:
    def oraculo(paulo, camila):
        p = c = 0; linhas = ["0 0"]
        for _, quem in sorted([(m, "P") for m in paulo] + [(m, "C") for m in camila]):
            p, c = (p + 1, c) if quem == "P" else (p, c + 1)
            linhas.append(f"{p} {c}")
        return "\n".join(linhas) + "\n"
    def linha(gols): return " ".join(map(str, [len(gols)] + gols))
    casos = [([24, 38], [1, 21, 63]), ([], [60, 70]), ([], []), ([5], []), ([1], [2]), ([2], [1]),
             (list(range(1, 51)), list(range(51, 101))), (list(range(2, 101, 2)), list(range(1, 100, 2)))]
    r = random.Random(23)
    for _ in range(4):
        minutos = r.sample(range(1, 101), r.randint(0, 100))
        k = r.randint(0, len(minutos))
        casos.append((sorted(minutos[:k])[:50], sorted(minutos[k:])[:50]))
    assert oraculo([24, 38], [1, 21, 63]) == "0 0\n0 1\n0 2\n1 2\n2 2\n2 3\n", "exemplo oficial"
    gravar("2025-placar-do-jogo", [(f"{linha(p)}\n{linha(c)}\n", oraculo(p, c)) for p, c in casos])


# Mania de Ímpar. Oráculos:
#  - força bruta (bandejas com até 9 biscoitos): testa todas as formas de
#    acrescentar 0, 1 ou 2 gotas em cada biscoito e CONFERE que a bandeja
#    ótima é única (o argumento da explicação: N * M ímpar => sem empate);
#  - para bandejas maiores: monta as duas bandejas-padrão e escolhe a de
#    menor soma de diferenças.
# Restrições: 1 <= N, M <= 100, N e M ímpares, 1 <= G <= 1000.
def mania_de_impar() -> None:
    def organizada(b):
        n, m = len(b), len(b[0])
        return all((b[i][j] + b[i][j + 1]) % 2 == 1 for i in range(n) for j in range(m - 1)) and \
               all((b[i][j] + b[i + 1][j]) % 2 == 1 for i in range(n - 1) for j in range(m))
    def bruta(b):
        n, m = len(b), len(b[0]); melhores = []
        for extra in itertools.product(range(3), repeat=n * m):
            nova = [[b[i][j] + extra[i * m + j] for j in range(m)] for i in range(n)]
            if organizada(nova):
                melhores.append((sum(extra), nova))
        menor = min(c for c, _ in melhores)
        otimas = [t for c, t in melhores if c == menor]
        assert len(otimas) == 1, "a bandeja ótima deveria ser única"
        return menor, otimas[0]
    def por_padroes(b):
        n, m = len(b), len(b[0]); candidatas = []
        for comeca_impar in (True, False):
            nova = [[g if (g % 2 == 1) == (((i + j) % 2 == 0) == comeca_impar) else g + 1
                     for j, g in enumerate(linha)] for i, linha in enumerate(b)]
            candidatas.append((sum(map(sum, nova)) - sum(map(sum, b)), nova))
        return min(candidatas)
    def saida(custo, b): return f"{custo}\n" + "".join(" ".join(map(str, l)) + "\n" for l in b)
    def entrada(b): return f"{len(b)} {len(b[0])}\n" + "".join(" ".join(map(str, l)) + "\n" for l in b)
    r = random.Random(24)
    pequenas = [[[1, 2, 1], [2, 2, 2], [1, 2, 1]], [[1, 2, 3, 4, 5]], [[7]], [[1000]], [[2, 2, 2]]]
    pequenas += [[[r.randint(1, 1000) for _ in range(m)] for _ in range(n)] for n, m in [(1, 3), (3, 3), (1, 7), (3, 1)]]
    casos = []
    for b in pequenas:
        if len(b) * len(b[0]) <= 9:
            esperado = bruta(b)
            assert esperado == por_padroes(b), "os dois oráculos discordam"
        else:
            esperado = por_padroes(b)
        casos.append((entrada(b), saida(*esperado)))
    for n, m in [(5, 5), (99, 99), (1, 99)]:
        b = [[r.randint(1, 1000) for _ in range(m)] for _ in range(n)]
        casos.append((entrada(b), saida(*por_padroes(b))))
    gravar("2025-mania-de-impar", casos)


# Um Desafio Muito Distinto. Oráculos:
#  - força bruta (intervalos pequenos): simula o jogo testando todas as
#    ordens de valores distintos e guarda o maior número de rodadas;
#  - fórmula com raiz quadrada inteira (math.isqrt), corrigida para cima e
#    para baixo (a solução usa busca binária).
# Restrições: 1 <= P <= 50.000, 1 <= L <= 10^12, 1 <= A <= B <= 2 * 10^9.
def um_desafio_muito_distinto() -> None:
    def bruta(l, a, b):
        melhor = 0
        def jogar(usados, soma, rodadas):
            nonlocal melhor
            melhor = max(melhor, rodadas)
            if soma >= l:
                return
            for x in range(a, b + 1):
                if x not in usados:
                    jogar(usados | {x}, soma + x, rodadas + 1)
        jogar(frozenset(), 0, 0)
        return melhor
    def formula(l, a, b):
        # maior m com m*a + m*(m-1)/2 < l, ou seja, m^2 + (2a-1)m - 2l < 0
        m = max(0, (math.isqrt((2 * a - 1) ** 2 + 8 * (l - 1)) - (2 * a - 1)) // 2)
        while m * a + m * (m - 1) // 2 >= l:
            m -= 1
        while (m + 1) * a + (m + 1) * m // 2 < l:
            m += 1
        return min(m, b - a) + 1
    for l in range(1, 30):
        for a in range(1, 6):
            for b in range(a, a + 5):
                assert bruta(l, a, b) == formula(l, a, b), (l, a, b)
    exemplos = [(7, 3, 7, 2), (8, 3, 7, 3), (10, 1, 3, 3), (20, 10, 11, 2), (40, 1, 10, 9), (40, 10, 20, 4), (5, 5, 5, 1)]
    assert all(formula(l, a, b) == x for l, a, b, x in exemplos), "exemplos oficiais"
    partidas_lista = [[(l, a, b) for l, a, b, _ in exemplos],
                      [(10 ** 12, 1, 2 * 10 ** 9), (10 ** 12, 2 * 10 ** 9, 2 * 10 ** 9), (1, 1, 1), (1, 1, 2 * 10 ** 9),
                       (10 ** 12, 1, 1414213), (10 ** 12, 10 ** 6, 2 * 10 ** 9), (2, 1, 2)]]
    r = random.Random(25)
    for _ in range(3):
        partidas_lista.append([(r.randint(1, 60), a, a + r.randint(0, 6)) for a in [r.randint(1, 10) for _ in range(20)]])
    grandes = []
    for _ in range(5000):
        a = r.randint(1, 2 * 10 ** 9); b = r.randint(a, min(2 * 10 ** 9, a + r.choice([10, 10 ** 6, 2 * 10 ** 9])))
        grandes.append((r.randint(1, 10 ** 12), r.choice([1, a]), b))
    partidas_lista.append(grandes)
    casos = [(f"{len(p)}\n" + "".join(f"{l} {a} {b}\n" for l, a, b in p),
              "".join(f"{formula(l, a, b)}\n" for l, a, b in p)) for p in partidas_lista]
    gravar("2025-um-desafio-muito-distinto", casos)


# Feira de Artesanato. Oráculos:
#  - força bruta O(N x C): para cada cliente, procura o item certo
#    percorrendo todos;
#  - para casos maiores: listas ordenadas por preço com um ponteiro que só
#    avança (itens só saem, nunca voltam). Esse segundo método é conferido
#    contra a força bruta antes de ser usado.
# Restrições: 1 <= N, T, C <= 100.000, 1 <= p <= 10^6, 0 <= u <= T.
def feira_de_artesanato() -> None:
    def bruta(tipos, precos, clientes):
        vendido = [False] * len(tipos); total = 0
        for u in clientes:
            candidatos = [(precos[i], tipos[i], i) for i in range(len(tipos))
                          if not vendido[i] and (u == 0 or tipos[i] == u)]
            if candidatos:
                p, _, i = min(candidatos); vendido[i] = True; total += p
        return total
    def ponteiros(tipos, precos, clientes, t_max):
        ordem_geral = sorted(range(len(tipos)), key=lambda i: (precos[i], tipos[i]))
        por_tipo = [[] for _ in range(t_max + 1)]
        for i in ordem_geral:
            por_tipo[tipos[i]].append(i)
        prox = [0] * (t_max + 1); prox_geral = 0; vendido = [False] * len(tipos); total = 0
        for u in clientes:
            if u == 0:
                while prox_geral < len(ordem_geral) and vendido[ordem_geral[prox_geral]]:
                    prox_geral += 1
                if prox_geral < len(ordem_geral):
                    i = ordem_geral[prox_geral]; vendido[i] = True; total += precos[i]
            else:
                lista = por_tipo[u]
                while prox[u] < len(lista) and vendido[lista[prox[u]]]:
                    prox[u] += 1
                if prox[u] < len(lista):
                    i = lista[prox[u]]; vendido[i] = True; total += precos[i]
        return total
    def entrada(t_max, tipos, precos, clientes):
        return (f"{len(tipos)} {t_max}\n{' '.join(map(str, tipos))}\n{' '.join(map(str, precos))}\n"
                f"{len(clientes)}\n{' '.join(map(str, clientes))}\n")
    ex1 = ([4, 2, 3, 1, 10, 1, 1, 4], [34, 50, 156, 81, 97, 12, 3, 3], [0, 1, 0, 1, 5, 4, 1], 10)
    ex2 = ([1, 1, 2, 1, 2, 2, 1], [7, 3, 4, 1, 8, 5, 10], [0, 2, 0, 0, 1, 1, 1, 1], 2)
    assert bruta(*ex1[:3]) == 133 == ponteiros(*ex1) and bruta(*ex2[:3]) == 30 == ponteiros(*ex2), "exemplos oficiais"
    r = random.Random(26)
    def sorteio(n, t, c, preco_max, indecisos):
        tipos = [r.randint(1, t) for _ in range(n)]
        precos = [r.randint(1, preco_max) for _ in range(n)]
        clientes = [0 if r.random() < indecisos else r.randint(1, t) for _ in range(c)]
        return tipos, precos, clientes, t
    for _ in range(300):   # confere o oráculo eficiente contra a força bruta
        x = sorteio(r.randint(1, 12), r.randint(1, 4), r.randint(1, 15), r.choice([1, 3, 1000]), r.random())
        assert bruta(*x[:3]) == ponteiros(*x), x
    casos = [ex1, ex2, ([1], [5], [0, 0, 1], 1), ([2], [5], [1], 3),
             ([1, 2], [7, 7], [0], 2),                       # empate de preço: o indeciso leva o tipo 1
             ([1, 2], [7, 7], [0, 2], 2),                    # ...então quem quer o tipo 2 ainda encontra (14)
             ([1, 2], [7, 7], [0, 1], 2),                    # ...e quem quer o tipo 1 fica sem nada (7)
             ([3, 1, 2, 1], [5, 5, 5, 9], [0, 0, 1, 2, 3], 3),  # três tipos empatados: indecisos levam 1 e 2
             sorteio(60, 5, 80, 1, 0.5),                       # todos os preços iguais a 1
             sorteio(60, 2, 80, 50, 0.3)]
    for n, t, c, pm, ind in [(20000, 50, 20000, 10 ** 6, 0.5), (20000, 20000, 20000, 10 ** 6, 0.0), (20000, 3, 20000, 10 ** 6, 1.0)]:
        casos.append(sorteio(n, t, c, pm, ind))
    gravar("2025-feira-de-artesanato",
           [(entrada(t_max, tipos, precos, clientes), f"{ponteiros(tipos, precos, clientes, t_max)}\n")
            for tipos, precos, clientes, t_max in casos])



# ===========================================================================
# OBI 2024 · Fase 2 · Turno A
# ===========================================================================

# Avenida. Oráculo: distância até cada um dos 6 pontos, pegando a menor
# (a solução usa D % 400). Restrições: 0 <= D <= 2000.
def avenida() -> None:
    def oraculo(d): return min(abs(d - p) for p in range(0, 2001, 400))
    ds = [720, 30, 1434, 400, 0, 2000, 200, 199, 201, 1999, 1801, 1800]
    assert [oraculo(d) for d in ds[:4]] == [80, 30, 166, 0], "exemplos oficiais"
    gravar("2024-avenida", [(f"{d}\n", f"{oraculo(d)}\n") for d in ds])


# Alfabeto Alienígena. Oráculo: procura cada caractere da mensagem no
# alfabeto percorrendo a string (sem conjunto). Restrições: 1 <= K <= 68,
# 1 <= N <= 1000, símbolos a-z, A-Z, 0-9, + - * / # !
def alfabeto_alienigena() -> None:
    simbolos = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789+-*/#!"
    assert len(simbolos) == 68
    def oraculo(alf, msg):
        for c in msg:
            achou = False
            for a in alf:
                if a == c:
                    achou = True
            if not achou:
                return "N"
        return "S"
    casos = [("!1ob", "ob1!!"), ("a", "aabab"), ("abcdefghijklmnopqrstuvwxyz", "olimpiadabrasileiradeinformatica"),
             ("0123+-!ABCD", "OBI!OBI"), (simbolos, simbolos * 14), ("o", "O"), ("#", "#" * 1000), ("+-*/", "+-*/x")]
    r = random.Random(27)
    for _ in range(4):
        alf = "".join(r.sample(simbolos, r.randint(1, 68)))
        fonte = alf if r.random() < 0.5 else simbolos
        casos.append((alf, "".join(r.choice(fonte) for _ in range(r.randint(1, 1000)))))
    casos = [(a, m[:1000]) for a, m in casos]
    assert [oraculo(*c) for c in casos[:4]] == ["S", "N", "S", "N"], "exemplos oficiais"
    gravar("2024-alfabeto-alienigena", [(f"{len(a)} {len(m)}\n{a}\n{m}\n", f"{oraculo(a, m)}\n") for a, m in casos])


# Dança de Formatura. Oráculo: monta a grade de verdade e troca linhas e
# colunas inteiras a cada comando (a solução só guarda as permutações).
# Restrições: N * M <= 10^6, P <= 5 * 10^5; aqui, tamanhos menores para não
# inchar o repositório (o limite foi conferido com os casos oficiais).
def danca_de_formatura() -> None:
    def oraculo(n, m, comandos):
        grade = [[i * m + j + 1 for j in range(m)] for i in range(n)]
        for t, a, b in comandos:
            if t == "L":
                grade[a - 1], grade[b - 1] = grade[b - 1], grade[a - 1]
            else:
                for linha in grade:
                    linha[a - 1], linha[b - 1] = linha[b - 1], linha[a - 1]
        return "".join(" ".join(map(str, l)) + "\n" for l in grade)
    def entrada(n, m, comandos):
        return f"{n} {m} {len(comandos)}\n" + "".join(f"{t} {a} {b}\n" for t, a, b in comandos)
    exemplos = [(4, 3, [("C", 1, 3), ("L", 1, 4), ("C", 3, 2)]), (1, 6, [("C", 2, 5), ("C", 1, 2), ("C", 4, 3), ("C", 1, 2)]),
                (5, 2, [("C", 1, 2), ("L", 1, 3), ("L", 1, 4), ("C", 2, 1), ("L", 5, 3), ("C", 2, 1)])]
    assert oraculo(*exemplos[0]) == "12 10 11\n6 4 5\n9 7 8\n3 1 2\n", "exemplo oficial"
    r = random.Random(28)
    def sorteio(n, m, p):
        cmds = []
        for _ in range(p):
            if (r.random() < 0.5 and n > 1) or m == 1:
                a, b = r.sample(range(1, n + 1), 2); cmds.append(("L", a, b))
            else:
                a, b = r.sample(range(1, m + 1), 2); cmds.append(("C", a, b))
        return n, m, cmds
    casos = exemplos + [(2, 1, [("L", 1, 2)]), (1, 2, [("C", 1, 2), ("C", 2, 1)]),
                        sorteio(1, 1000, 1000), sorteio(1000, 2, 1000), sorteio(30, 40, 500), sorteio(100, 100, 20000)]
    gravar("2024-danca-de-formatura", [(entrada(*c), oraculo(*c)) for c in casos])


# Concatena Dígitos. Oráculos:
#  - força bruta (somar todos os pares) para trechos curtos;
#  - método incremental: acrescentar o dígito d a uma lista com k dígitos e
#    soma S cria os pares (x, d) e (d, x), que somam 11*S + 11*k*d
#    (a solução usa a fórmula fechada 11*(n-1)*soma).
# Restrições: 1 <= N, Q <= 10^5, dígitos de 1 a 9.
def concatena_digitos() -> None:
    def bruta(ds):
        return sum(10 * a + b for i, a in enumerate(ds) for j, b in enumerate(ds) if i != j)
    def incremental(ds):
        pot = soma = 0
        for k, d in enumerate(ds):
            pot += 11 * soma + 11 * k * d
            soma += d
        return pot
    r = random.Random(29)
    for _ in range(300):
        ds = [r.randint(1, 9) for _ in range(r.randint(1, 30))]
        assert bruta(ds) == incremental(ds)
    def caso(digitos, consultas):
        return (f"{len(digitos)} {len(consultas)}\n{' '.join(map(str, digitos))}\n" + "".join(f"{l} {rr}\n" for l, rr in consultas),
                "".join(f"{incremental(digitos[l - 1:rr])}\n" for l, rr in consultas))
    ex = [1, 1, 2, 3, 9]
    assert [incremental(ex[l - 1:rr]) for l, rr in [(1, 3), (1, 5), (2, 4), (3, 3)]] == [88, 704, 132, 0], "exemplo oficial"
    casos = [caso(ex, [(1, 3), (1, 5), (2, 4), (3, 3)]), caso([5], [(1, 1)]), caso([9] * 1000, [(1, 1000), (500, 500), (1, 2)])]
    for n, q in [(50, 50), (300, 300), (3000, 200)]:
        ds = [r.randint(1, 9) for _ in range(n)]
        consultas = []
        for _ in range(q):
            l = r.randint(1, n); consultas.append((l, r.randint(l, n)))
        casos.append(caso(ds, consultas))
    gravar("2024-concatena-digitos", casos)


# Cubo Preto. Oráculo: percorre todos os N^3 cubinhos e conta em quantas
# faces do cubo grande cada um encosta (a solução usa as fórmulas).
# Restrições: 2 <= N <= 100.
def cubo_preto() -> None:
    def oraculo(n):
        cont = [0, 0, 0, 0]
        borda = lambda x: x == 0 or x == n - 1
        for x in range(n):
            for y in range(n):
                for z in range(n):
                    cont[borda(x) + borda(y) + borda(z)] += 1
        return "".join(f"{c}\n" for c in cont)
    ns = [4, 2, 3, 5, 10, 37, 99, 100]
    assert oraculo(4) == "8\n24\n24\n8\n" and oraculo(2) == "0\n0\n0\n8\n", "exemplos oficiais"
    gravar("2024-cubo-preto", [(f"{n}\n", oraculo(n)) for n in ns])


# Jogo do Poder. Oráculo: simula o jogo a partir de CADA célula com a
# estratégia gulosa (sempre luta com o monstro mais fraco da fronteira, usando
# uma fila de prioridade). A solução usa a árvore de componentes.
# Restrições: N * M <= 10^5, 1 <= P <= 10^9.
def jogo_do_poder() -> None:
    import heapq
    def oraculo(n, m, g):
        res = []
        for s in range(n * m):
            forca, visto, fronteira = g[s], {s}, []
            def abre(c):
                i, j = divmod(c, m)
                for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
                    if 0 <= a < n and 0 <= b < m and a * m + b not in visto:
                        visto.add(a * m + b); heapq.heappush(fronteira, (g[a * m + b], a * m + b))
            abre(s)
            while fronteira and fronteira[0][0] <= forca:
                p, c = heapq.heappop(fronteira); forca += p; abre(c)
            res.append(forca)
        return "".join(" ".join(map(str, res[i * m:(i + 1) * m])) + "\n" for i in range(n))
    def entrada(n, m, g): return f"{n} {m}\n" + "".join(" ".join(map(str, g[i * m:(i + 1) * m])) + "\n" for i in range(n))
    ex1 = (2, 3, [2, 3, 9, 1, 7, 200])
    assert oraculo(*ex1) == "6 6 22\n1 22 222\n", "exemplo oficial"
    ex2 = (1, 7, [6, 3, 10, 1, 20, 7, 7])
    assert oraculo(*ex2) == "9 3 54 1 54 14 14\n", "exemplo oficial"
    r = random.Random(30)
    casos = [ex1, ex2, (1, 1, [5]), (1, 2, [3, 3]), (2, 2, [10 ** 9] * 4), (1, 6, [1, 2, 4, 8, 16, 32]), (1, 6, [32, 16, 8, 4, 2, 1])]
    for n, m, pmax in [(1, 300, 2), (1, 300, 10 ** 9), (20, 20, 5), (30, 30, 10 ** 9), (8, 50, 100)]:
        casos.append((n, m, [r.randint(1, pmax) for _ in range(n * m)]))
    gravar("2024-jogo-do-poder", [(entrada(*c), oraculo(*c)) for c in casos])



# ===========================================================================
# OBI 2024 · Fase 2 · Turno B
# ===========================================================================

# Game Show. Oráculo: lê o caminho como número binário, "1" + bits
# (E = 0, D = 1). A solução simula porta a porta. Restrições: 1 <= N <= 20.
def game_show() -> None:
    def oraculo(s): return int("1" + s.replace("E", "0").replace("D", "1"), 2)
    caminhos = ["EEDE", "ED", "EEEEEEEE", "E", "D", "D" * 20, "E" * 20, "DE" * 10, "ED" * 10]
    r = random.Random(31)
    caminhos += ["".join(r.choice("ED") for _ in range(r.randint(1, 20))) for _ in range(3)]
    assert [oraculo(c) for c in caminhos[:3]] == [18, 5, 256], "exemplos oficiais"
    gravar("2024-game-show", [(f"{len(c)}\n{c}\n", f"{oraculo(c)}\n") for c in caminhos])


# Salada de Frutas. Oráculo: força bruta sobre todas as escolhas de "no
# máximo uma fruta por tipo" (casos pequenos) e programação dinâmica tipo
# mochila (casos maiores). A solução é gulosa.
# Restrições: 1 <= R <= 10.000, 1 <= N <= 100, 1 <= T, P <= 100.
def salada_de_frutas() -> None:
    def bruta(r_, frutas):
        por_tipo = {}
        for t, p in frutas:
            por_tipo.setdefault(t, []).append(p)
        melhor = 0
        for escolha in itertools.product(*[[None] + ps for ps in por_tipo.values()]):
            precos = [p for p in escolha if p is not None]
            if sum(precos) <= r_:
                melhor = max(melhor, len(precos))
        return melhor
    def mochila(r_, frutas):
        por_tipo = {}
        for t, p in frutas:
            por_tipo.setdefault(t, []).append(p)
        menos = [0] + [float("inf")] * len(por_tipo)   # menos[k] = menor gasto para levar k tipos
        for precos in por_tipo.values():
            for k in range(len(por_tipo), 0, -1):
                menos[k] = min(menos[k], menos[k - 1] + min(precos))
        return max(k for k in range(len(menos)) if menos[k] <= r_)
    def caso(r_, frutas): return (f"{r_} {len(frutas)}\n" + "".join(f"{t} {p}\n" for t, p in frutas), f"{mochila(r_, frutas)}\n")
    ex = [(50, [(1, 22), (3, 30), (2, 10), (4, 12), (3, 19), (2, 25)]), (10, [(1, 18), (1, 11), (1, 31), (1, 14)]),
          (42, [(3, 5), (8, 22), (1, 58), (72, 14), (37, 22), (5, 100)])]
    assert [bruta(*e) for e in ex] == [3, 0, 3] == [mochila(*e) for e in ex], "exemplos oficiais"
    r = random.Random(32)
    for _ in range(200):
        frutas = [(r.randint(1, 4), r.randint(1, 30)) for _ in range(r.randint(1, 7))]
        rr = r.randint(1, 80)
        assert bruta(rr, frutas) == mochila(rr, frutas)
    casos = [caso(*e) for e in ex] + [caso(1, [(1, 1)]), caso(10000, [(t, 100) for t in range(1, 101)]),
                                      caso(99, [(t, 100) for t in range(1, 101)]), caso(5, [(7, 5), (7, 1), (7, 3)])]
    for _ in range(3):
        caso_frutas = [(r.randint(1, 100), r.randint(1, 100)) for _ in range(100)]
        casos.append(caso(r.randint(1, 3000), caso_frutas))
    gravar("2024-salada-de-frutas", casos)


# Trio de Palitinhos. Oráculos: força bruta O(N^3) para N pequeno; para N
# maior, para cada par (i, j) uma busca binária (bisect) conta os k > j com
# A[k] < A[i] + A[j]. A solução usa dois ponteiros.
# Restrições: 3 <= N <= 1500, 1 <= A_i <= 10^9.
def trio_de_palitinhos() -> None:
    import bisect
    def bruta(a):
        return sum(1 for x, y, z in itertools.combinations(sorted(a), 3) if x + y > z)
    def com_bisect(a):
        a = sorted(a); total = 0
        for i in range(len(a)):
            for j in range(i + 1, len(a)):
                total += bisect.bisect_left(a, a[i] + a[j], j + 1) - (j + 1)
        return total
    ex = [[7, 4, 3, 6, 3], [20, 4, 7, 1, 3, 7, 6, 12], [9, 5, 5, 5, 9, 5]]
    assert [bruta(e) for e in ex] == [6, 12, 20] == [com_bisect(e) for e in ex], "exemplos oficiais"
    r = random.Random(33)
    for _ in range(200):
        a = [r.randint(1, 12) for _ in range(r.randint(3, 12))]
        assert bruta(a) == com_bisect(a)
    def caso(a): return (f"{len(a)}\n{' '.join(map(str, a))}\n", f"{com_bisect(a)}\n")
    casos = [caso(e) for e in ex] + [caso([1, 2, 3]), caso([1, 1, 1]), caso([10 ** 9] * 3), caso([1, 10 ** 9, 10 ** 9 - 1]),
                                     caso([3] * 40 + [7] * 40), caso([r.randint(1, 100) for _ in range(300)]),
                                     caso([r.randint(1, 10 ** 9) for _ in range(600)])]
    gravar("2024-trio-de-palitinhos", casos)


# Remove Dígitos. Oráculo: busca em largura (BFS) a partir de N, em que cada
# jogada vai de n para n - d; a primeira vez que chegamos ao 0 é o mínimo. Também
# conferimos que a estratégia gulosa (sempre o maior dígito) dá o mesmo
# resultado nos casos testados. A solução usa programação dinâmica de 1 até N.
# Restrições: 1 <= N <= 100.000.
def remove_digitos() -> None:
    def bfs(n):
        dist = {n: 0}; fila = deque([n])
        while fila:
            x = fila.popleft()
            if x == 0:
                return dist[0]
            for d in set(str(x)):
                y = x - int(d)
                if d != "0" and y not in dist:
                    dist[y] = dist[x] + 1; fila.append(y)
    def guloso(n):
        passos = 0
        while n:
            n -= int(max(str(n))); passos += 1
        return passos
    ns = [23, 14, 437, 1, 9, 10, 19, 100, 99999, 100000, 54321]
    assert [bfs(n) for n in ns[:3]] == [5, 3, 75], "exemplos oficiais"
    assert all(bfs(n) == guloso(n) for n in ns)
    gravar("2024-remove-digitos", [(f"{n}\n", f"{bfs(n)}\n") for n in ns])


if __name__ == "__main__":
    for gerar in (idade, zero, tempo, cifra, media, passatempo, retangulo, calculo, lista, poligrama,
                  sanduiche, senha,
                  pizzaria, cafe_com_leite, fila, festa_junina, dieta, cafeteria, grafico_de_barras,
                  ogro, relogio, concurso, jogo_da_vida,
                  arara, placar_do_jogo, mania_de_impar, um_desafio_muito_distinto, feira_de_artesanato,
                  avenida, alfabeto_alienigena, danca_de_formatura, concatena_digitos, cubo_preto, jogo_do_poder,
                  game_show, salada_de_frutas, trio_de_palitinhos, remove_digitos):
        gerar()
