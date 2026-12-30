# OBI 2025 · Programação Nível 2 · Fase 2 · Tarefa 3: Um Desafio Muito Distinto
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: João consegue fazer k rodadas se as k - 1 PRIMEIRAS somarem
# menos que L (senão a partida acaba antes) e se houver k valores distintos
# em [A, B]. Para as k - 1 primeiras, o melhor é usar os MENORES valores:
# A, A+1, ..., A+k-2, cuja soma é m*A + m*(m-1)/2, com m = k - 1. A última
# rodada pode usar qualquer valor que sobrou (ela conta mesmo passando de L).
# Procuramos o maior m com essa soma < L por BUSCA BINÁRIA, porque a soma
# cresce com m. Resposta: m + 1, limitada a B - A + 1 valores distintos.

import sys


def soma_menores(m, a):
    """Soma dos m menores valores distintos a partir de a: a + (a+1) + ... + (a+m-1)."""
    return m * a + m * (m - 1) // 2


def max_rodadas(L, A, B):
    lo, hi = 0, B - A          # m pode ir de 0 até (quantidade de valores - 1)
    while lo < hi:             # invariante: soma_menores(lo, A) < L
        meio = (lo + hi + 1) // 2
        if soma_menores(meio, A) < L:
            lo = meio          # meio ainda deixa a partida continuar
        else:
            hi = meio - 1
    return lo + 1


def main():
    linhas = sys.stdin.read().split()
    P = int(linhas[0])
    saida = []
    for k in range(P):
        L, A, B = (int(x) for x in linhas[1 + 3 * k: 4 + 3 * k])
        saida.append(str(max_rodadas(L, A, B)))
    print("\n".join(saida))


main()
