# OBI 2024 · Programação Nível 1 · Fase 2 · Tarefa 1: Avenida
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p1.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: as paradas ficam nos múltiplos de 400. D % 400 é a
# distância até a parada anterior; 400 - (D % 400), até a próxima.
# A resposta é a menor das duas.

D = int(input())

resto = D % 400
print(min(resto, 400 - resto))
