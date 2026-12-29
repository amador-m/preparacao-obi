# OBI 2025 · Programação Nível 1 · Fase 1 · Tarefa 3: Fila
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p1.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: o aluno i fica escondido se ALGUM aluno mais à frente tem
# altura maior ou igual à dele. Isso é o mesmo que perguntar se a MAIOR
# altura entre os alunos à frente é >= a_i. Percorrendo a fila de trás para
# frente (do professor para o fundo), mantemos essa maior altura numa
# variável: cada aluno é verificado em O(1), e a fila toda em O(N).

N = int(input())
alturas = list(map(int, input().split()))

escondidos = 0
maior_a_frente = 0  # nenhum aluno à frente do último: ele sempre é visto

for altura in reversed(alturas):  # do aluno mais perto do professor para o mais longe
    if maior_a_frente >= altura:
        escondidos += 1
    maior_a_frente = max(maior_a_frente, altura)

print(escondidos)
