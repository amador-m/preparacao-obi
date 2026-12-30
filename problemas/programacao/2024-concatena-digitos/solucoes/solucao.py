# OBI 2024 · Programação Nível 2 · Fase 2 · Tarefa 3: Concatena Dígitos
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: no potencial de uma lista com n dígitos, cada dígito d
# aparece n - 1 vezes como dezena (vale 10*d) e n - 1 vezes como unidade
# (vale d). Total: 11 * (n - 1) * (soma dos dígitos). A soma de qualquer
# intervalo sai em O(1) com SOMAS DE PREFIXO.

import sys


def main():
    dados = sys.stdin.buffer.read().split()
    N, Q = int(dados[0]), int(dados[1])
    prefixo = [0] * (N + 1)   # prefixo[k] = soma dos k primeiros dígitos
    for k in range(N):
        prefixo[k + 1] = prefixo[k] + int(dados[2 + k])

    saida = []
    pos = 2 + N
    for _ in range(Q):
        L, R = int(dados[pos]), int(dados[pos + 1])
        pos += 2
        n = R - L + 1
        soma = prefixo[R] - prefixo[L - 1]
        saida.append(str(11 * (n - 1) * soma))
    sys.stdout.write("\n".join(saida) + "\n")


main()
