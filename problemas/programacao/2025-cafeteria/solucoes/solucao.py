# OBI 2025 · Programação Nível 2 · Fase 1 · Tarefa 3: Cafeteria
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: testar todas as quantidades k de doses de café. Como o copo
# tem no máximo 500 ml e cada dose tem pelo menos 10 ml, são no máximo 51
# tentativas: a força bruta é instantânea.

A = int(input())  # volume mínimo de leite
B = int(input())  # volume máximo de leite
C = int(input())  # capacidade do copo
D = int(input())  # volume de cada dose de café

resposta = "N"
for k in range(C // D + 1):  # k doses cabem no copo enquanto k * D <= C
    leite = C - k * D
    if A <= leite <= B:
        resposta = "S"
        break  # achamos uma quantidade que serve: não precisa continuar

print(resposta)
