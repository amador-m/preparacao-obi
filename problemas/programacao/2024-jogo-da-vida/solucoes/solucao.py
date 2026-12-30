# OBI 2024 · Programação Nível 2 · Fase 1 · Tarefa 4: Jogo da Vida
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f1p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: simular os Q passos. Dois cuidados:
#   1. todas as células mudam AO MESMO TEMPO: o próximo estado é calculado
#      numa grade nova, lendo só a grade antiga;
#   2. células fora da grade contam como mortas: colocamos uma MOLDURA de
#      zeros em volta (grade de (N+2) x (N+2)). Assim toda célula de verdade
#      tem 8 vizinhos dentro da lista e não precisamos testar as bordas.

N, Q = map(int, input().split())

# linha de zeros em cima e embaixo; um zero no começo e no fim de cada linha
moldura = [0] * (N + 2)
grade = [moldura[:]] + [[0] + [int(c) for c in input().strip()] + [0] for _ in range(N)] + [moldura[:]]

for _ in range(Q):
    nova = [[0] * (N + 2) for _ in range(N + 2)]
    for i in range(1, N + 1):
        acima, linha, abaixo = grade[i - 1], grade[i], grade[i + 1]
        for j in range(1, N + 1):
            vizinhos = (acima[j - 1] + acima[j] + acima[j + 1]
                        + linha[j - 1] + linha[j + 1]
                        + abaixo[j - 1] + abaixo[j] + abaixo[j + 1])
            # nasce com exatamente 3 vizinhos; uma célula viva sobrevive com 2 ou 3
            if vizinhos == 3 or (linha[j] == 1 and vizinhos == 2):
                nova[i][j] = 1
    grade = nova

# imprime só a parte de verdade (sem a moldura)
for i in range(1, N + 1):
    print("".join(str(c) for c in grade[i][1:N + 1]))
