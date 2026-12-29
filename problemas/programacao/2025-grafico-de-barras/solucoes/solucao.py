# OBI 2025 · Programação Nível 2 · Fase 1 · Tarefa 4: Gráfico de Barras
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: a linha de altura h (contando de baixo para cima, começando
# em 1) tem 1 na coluna i quando a barra i alcança essa altura, ou seja,
# quando X[i] >= h. Imprimimos da linha mais alta (h = H) até a mais baixa (h = 1).

N = int(input())
X = list(map(int, input().split()))

H = max(X)  # altura do gráfico = maior barra

for h in range(H, 0, -1):  # de H até 1, de cima para baixo
    linha = ["1" if x >= h else "0" for x in X]
    print(" ".join(linha))
