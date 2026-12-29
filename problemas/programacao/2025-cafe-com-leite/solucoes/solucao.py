# OBI 2025 · Programação Nível 1 · Fase 1 · Tarefa 2: Café com Leite
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p1.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta

A = int(input())  # volume mínimo de leite que o cliente aceita
B = int(input())  # volume máximo de leite que o cliente aceita
C = int(input())  # capacidade do copo
D = int(input())  # volume de café que a máquina coloca

leite = C - D  # o leite completa o copo depois do café

# comparação encadeada do Python: equivale a (A <= leite and leite <= B)
print("S" if A <= leite <= B else "N")
