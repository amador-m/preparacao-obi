# OBI 2021 · Programação Nível 2 · Fase 2 (Turno A) · Tarefa 4: Retângulo
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: um retângulo inscrito numa circunferência sempre tem as duas
# diagonais passando pelo centro, ou seja, as diagonais são DIÂMETROS.
# Então existe um retângulo se, e somente se, houver pelo menos DOIS pares de
# árvores diametralmente opostas (separadas por exatamente meia volta).

# lê a quantidade de árvores e os comprimentos dos arcos entre árvores vizinhas
N = int(input())
L = list(map(int, input().split()))

total = sum(L) # comprimento total da circunferência

# se o comprimento total for ímpar, "meia volta" não é um número inteiro;
# como todas as posições das árvores são inteiras, nenhuma árvore pode ter
# outra exatamente oposta a ela, então não existe diâmetro nem retângulo
if total % 2 != 0:
    print("N")
else:
    metade = total // 2 # comprimento de meia volta

    # posição de cada árvore medida ao longo da circunferência, a partir da
    # primeira árvore (posição 0): é a soma acumulada dos arcos anteriores
    pos = [0]
    for x in L[:-1]:
        pos.append(pos[-1] + x)

    # conjunto (set) para responder "existe árvore na posição q?" em O(1)
    pos_set = set(pos)

    # conta quantas árvores têm outra árvore exatamente na posição oposta.
    # O "% total" faz a volta na circunferência (posição total = posição 0).
    pares = 0
    for p in pos:
        if (p + metade) % total in pos_set:
            pares += 1

    # cada diâmetro é contado DUAS vezes (uma por extremidade): se A é oposta
    # a B, B também é oposta a A. Logo pares >= 4 significa pelo menos 2
    # diâmetros, que são as duas diagonais de um retângulo.
    if pares >= 4:
        print("S")
    else:
        print("N")
