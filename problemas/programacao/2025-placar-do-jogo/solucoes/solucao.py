# OBI 2025 · Programação Nível 2 · Fase 2 · Tarefa 1: Placar do Jogo
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: os gols de cada criança já vêm em ordem de minuto. Para
# percorrer TODOS os gols em ordem cronológica, fazemos uma "intercalação"
# (merge) das duas listas, como na etapa final do merge sort: a cada passo,
# o próximo gol é o de menor minuto entre os dois primeiros que faltam.

paulo = list(map(int, input().split()))[1:]   # o primeiro número é a quantidade P
camila = list(map(int, input().split()))[1:]  # o primeiro número é a quantidade C

i = j = 0          # próximos gols ainda não contados de Paulo e de Camila
print(0, 0)        # o placar sempre começa 0 x 0
while i < len(paulo) or j < len(camila):
    # Paulo marca o próximo gol se ainda tem gols e (Camila acabou ou o gol dele vem antes)
    if j == len(camila) or (i < len(paulo) and paulo[i] < camila[j]):
        i += 1
    else:
        j += 1
    print(i, j)    # i e j são exatamente os gols de cada um até agora
