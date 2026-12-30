# OBI 2024 · Programação Nível 2 · Fase 1 · Tarefa 3: Concurso
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f1p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: a maior nota de corte que aprova pelo menos K candidatos é a
# K-ésima maior nota. Ordenando as notas da maior para a menor, ela está na
# posição K - 1 (as listas começam na posição 0).

N, K = map(int, input().split())
notas = list(map(int, input().split()))

notas.sort(reverse=True)  # da maior para a menor
print(notas[K - 1])
