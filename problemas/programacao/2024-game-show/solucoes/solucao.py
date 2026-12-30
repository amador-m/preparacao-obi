# OBI 2024 · Programação Nível 2 · Fase 2 (Turno B) · Tarefa 1: Game Show
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2-B.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta

N = int(input())
instrucoes = input().strip()

sala = 1
for passo in instrucoes:
    # esquerda: 2 * sala; direita: 2 * sala + 1
    sala = 2 * sala if passo == "E" else 2 * sala + 1

print(sala)
