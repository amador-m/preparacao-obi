# OBI 2025 · Programação Nível 2 · Fase 1 · Tarefa 2: Dieta
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta

N, M = map(int, input().split())  # número de refeições e limite diário de calorias

consumidas = 0
for _ in range(N):
    P, G, C = map(int, input().split())  # gramas de proteína, gordura e carboidrato
    # calorias por grama: proteína 4, gordura 9, carboidrato 4
    consumidas += 4 * P + 9 * G + 4 * C

print(M - consumidas)  # o enunciado garante que o total não passa de M
