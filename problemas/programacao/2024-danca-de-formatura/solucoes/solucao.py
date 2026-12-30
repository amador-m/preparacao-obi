# OBI 2024 · Programação Nível 1 · Fase 2 · Tarefa 3: Dança de Formatura
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p1.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: trocar duas linhas inteiras não mistura alunos de linhas
# diferentes, e trocar duas colunas também não. Então basta guardar:
#   linha[i]  = qual linha ORIGINAL está agora na posição i
#   coluna[j] = qual coluna ORIGINAL está agora na posição j
# Cada passo troca dois números (O(1)), em vez de mover N ou M alunos.
# No fim, o aluno na posição (i, j) é o que começou na linha linha[i] e
# coluna coluna[j]: o número (linha[i] - 1) * M + coluna[j].

import sys


def main():
    dados = sys.stdin.buffer.read().split()
    N, M, P = int(dados[0]), int(dados[1]), int(dados[2])
    linha = list(range(N + 1))   # posição 0 não é usada: numeramos de 1 a N
    coluna = list(range(M + 1))

    pos = 3
    for _ in range(P):
        tipo, a, b = dados[pos], int(dados[pos + 1]), int(dados[pos + 2])
        pos += 3
        if tipo == b"L":
            linha[a], linha[b] = linha[b], linha[a]
        else:
            coluna[a], coluna[b] = coluna[b], coluna[a]

    # até 1 milhão de números na saída: montamos tudo e escrevemos de uma vez
    saida = []
    for i in range(1, N + 1):
        base = (linha[i] - 1) * M
        saida.append(" ".join(str(base + coluna[j]) for j in range(1, M + 1)))
    sys.stdout.write("\n".join(saida) + "\n")


main()
