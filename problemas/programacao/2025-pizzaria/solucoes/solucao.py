# OBI 2025 · Programação Nível 1 · Fase 1 · Tarefa 1: Pizzaria
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p1.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta

G = int(input())  # pizzas grandes (8 fatias cada)
P = int(input())  # pizzas pequenas (4 fatias cada)

fatias = 8 * G + 4 * P

# cada convidado come uma fatia; duas ficam reservadas (Larissa e a mãe)
print(fatias - 2)
