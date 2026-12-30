# OBI 2024 · Programação Nível 2 · Fase 2 · Tarefa 1: Cubo Preto
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: classificar os cubinhos pela posição no cubo grande.
#   3 faces pintadas: os 8 cantos;
#   2 faces: as arestas sem os cantos (12 arestas com N - 2 cubinhos);
#   1 face:  o miolo de cada face (6 faces com (N - 2)^2 cubinhos);
#   0 faces: o interior, um cubo de lado N - 2.

N = int(input())
k = N - 2  # cubinhos de uma aresta sem contar os dois cantos

print(k ** 3)
print(6 * k ** 2)
print(12 * k)
print(8)
