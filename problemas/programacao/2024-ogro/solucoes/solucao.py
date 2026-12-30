# OBI 2024 · Programação Nível 2 · Fase 1 · Tarefa 1: Ogro
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f1p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta

E = int(input())  # dedos levantados na mão esquerda
D = int(input())  # dedos levantados na mão direita (o enunciado garante E != D)

if E > D:
    print(E + D)
else:
    print(2 * (D - E))
