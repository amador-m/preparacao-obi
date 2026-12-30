# OBI 2024 · Programação Nível 2 · Fase 2 (Turno B) · Tarefa 2: Salada de Frutas
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2-B.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central (gulosa):
#   1. de cada tipo, só interessa a fruta mais barata;
#   2. para levar o MAIOR número de tipos, compramos os tipos do mais barato
#      para o mais caro, enquanto o dinheiro der.

R, N = map(int, input().split())

mais_barata = {}  # tipo -> menor preço visto
for _ in range(N):
    T, P = map(int, input().split())
    if T not in mais_barata or P < mais_barata[T]:
        mais_barata[T] = P

tipos = 0
for preco in sorted(mais_barata.values()):  # do mais barato para o mais caro
    if preco > R:
        break  # os próximos são ainda mais caros: não adianta continuar
    R -= preco
    tipos += 1

print(tipos)
