# OBI 2025 · Programação Nível 1 · Fase 2 · Tarefa 1: Arara!
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p1.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: a forma de gastar MENOS gaiolas é colocar as araras o mais
# juntas possível, com exatamente 4 gaiolas vazias entre cada par vizinho.
# Isso ocupa N gaiolas com araras + 4 * (N - 1) vazias = 5N - 4 gaiolas.
# Se nem assim cabe, nenhuma outra arrumação cabe.

N, M = map(int, input().split())

gaiolas_necessarias = N + 4 * (N - 1)
print("S" if gaiolas_necessarias <= M else "N")
