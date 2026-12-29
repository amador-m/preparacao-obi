# OBI 2025 · Programação Nível 2 · Fase 1 · Tarefa 1: Festa Junina
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: os dois roteiros possíveis (escola -> mercado -> loja -> escola
# e escola -> loja -> mercado -> escola) são o MESMO caminho percorrido ao
# contrário, então têm o mesmo comprimento. Numa rua reta, um passeio que sai
# de um ponto, passa pelos outros dois e volta precisa ir do ponto mais à
# esquerda até o mais à direita e voltar: 2 * (maior - menor).

E = int(input())  # posição da escola
S = int(input())  # posição do supermercado
L = int(input())  # posição da loja

print(2 * (max(E, S, L) - min(E, S, L)))
