# OBI 2025 · Programação Nível 2 · Fase 2 · Tarefa 2: Mania de Ímpar
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: a soma de dois números é ímpar se, e só se, eles têm
# paridades diferentes. Então biscoitos vizinhos precisam alternar par/ímpar,
# como as casas de um tabuleiro de xadrez. Só existem dois padrões possíveis:
#   padrão 0: casas com (i + j) par são ÍMPARES (e as outras, pares);
#   padrão 1: casas com (i + j) par são PARES (e as outras, ímpares).
# Somar 1 gota troca a paridade, então cada biscoito "errado" custa 1 gota.
# Escolhemos o padrão mais barato. Como cada biscoito está errado em
# exatamente um dos dois padrões, os custos somam N * M, que é ímpar:
# nunca há empate, e a resposta é única.

N, M = map(int, input().split())
bandeja = [list(map(int, input().split())) for _ in range(N)]

def precisa_ser_impar(i, j, padrao):
    return (i + j) % 2 == padrao  # padrão 0: (i+j) par -> ímpar; padrão 1: (i+j) ímpar -> ímpar

def custo(padrao):
    return sum(1 for i in range(N) for j in range(M)
               if (bandeja[i][j] % 2 == 1) != precisa_ser_impar(i, j, padrao))

melhor = 0 if custo(0) < custo(1) else 1

print(custo(melhor))
for i in range(N):
    linha = []
    for j in range(M):
        g = bandeja[i][j]
        if (g % 2 == 1) != precisa_ser_impar(i, j, melhor):
            g += 1  # uma gota a mais troca a paridade
        linha.append(g)
    print(*linha)
