# OBI 2024 · Programação Nível 2 · Fase 2 · Tarefa 4: Jogo do Poder
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central (detalhada na explicação):
#  1. Processamos as células da MENOR para a MAIOR força. Ao processar a
#     célula v, juntamos (Union-Find) v com os componentes vizinhos já
#     processados. Isso forma uma ÁRVORE: o componente criado em v é "pai"
#     dos componentes que ele engoliu.
#  2. Um herói que já domina o componente de um filho (com soma S) consegue
#     entrar no pai se S >= força de v (v é o vizinho mais fraco que ainda
#     falta); e aí domina o componente do pai inteiro.
#  3. Logo: resposta(nó) = resposta(pai) se soma(nó) >= força(pai);
#     senão, soma(nó). Calculamos de cima para baixo na árvore.

import sys


def main():
    dados = sys.stdin.buffer.read().split()
    N, M = int(dados[0]), int(dados[1])
    forca = [int(x) for x in dados[2:2 + N * M]]
    total = N * M

    # Union-Find com compressão de caminho (versão iterativa: sem recursão)
    dono = list(range(total))
    def raiz(x):
        while dono[x] != x:
            dono[x] = dono[dono[x]]
            x = dono[x]
        return x

    topo = list(range(total))   # topo[r] = nó da árvore que representa o componente de raiz r
    pai = [-1] * total          # pai na árvore de componentes (-1 = raiz da árvore)
    soma = forca[:]             # soma das forças do componente criado em cada nó
    processado = [False] * total

    ordem = sorted(range(total), key=forca.__getitem__)
    for v in ordem:
        i, j = divmod(v, M)
        vizinhos = []
        if i > 0: vizinhos.append(v - M)
        if i < N - 1: vizinhos.append(v + M)
        if j > 0: vizinhos.append(v - 1)
        if j < M - 1: vizinhos.append(v + 1)
        for u in vizinhos:
            if not processado[u]:
                continue
            ru, rv = raiz(u), raiz(v)
            if ru == rv:
                continue              # já juntamos esse componente por outro vizinho
            filho = topo[ru]
            pai[filho] = v
            soma[v] += soma[filho]
            dono[ru] = rv             # junta o componente de u ao de v
            topo[rv] = v
        processado[v] = True

    # De cima para baixo: na ordem inversa, o pai sempre vem antes do filho
    resposta = [0] * total
    for v in reversed(ordem):
        p = pai[v]
        if p != -1 and soma[v] >= forca[p]:
            resposta[v] = resposta[p]
        else:
            resposta[v] = soma[v]

    saida = [" ".join(str(resposta[i * M + j]) for j in range(M)) for i in range(N)]
    sys.stdout.write("\n".join(saida) + "\n")


main()
