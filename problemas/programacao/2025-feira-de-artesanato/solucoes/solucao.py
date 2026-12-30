# OBI 2025 · Programação Nível 2 · Fase 2 · Tarefa 4: Feira de Artesanato
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: precisamos responder, muitas vezes e rápido, "qual o item
# mais barato ainda à venda" — de um tipo específico ou de todos. Uma FILA DE
# PRIORIDADE (heap, módulo heapq) faz isso em O(log N). Usamos:
#   - um heap por tipo, com (preço, item);
#   - um heap geral, com (preço, tipo, item): em empate de preço, o tipo
#     menor vem primeiro, que é a regra do cliente indeciso.
# Quando um item é vendido por um heap, ele continua no outro. Em vez de
# removê-lo de lá (caro), marcamos como vendido e o descartamos quando ele
# aparecer no topo ("remoção preguiçosa").

import heapq
import sys


def main():
    dados = sys.stdin.buffer.read().split()  # leitura rápida: até 300 mil números
    pos = 0
    def proximo():
        nonlocal pos
        pos += 1
        return int(dados[pos - 1])

    N, T = proximo(), proximo()
    tipos = [proximo() for _ in range(N)]
    precos = [proximo() for _ in range(N)]
    C = proximo()
    clientes = [proximo() for _ in range(C)]

    por_tipo = [[] for _ in range(T + 1)]
    geral = []
    for item in range(N):
        por_tipo[tipos[item]].append((precos[item], item))
        geral.append((precos[item], tipos[item], item))
    for h in por_tipo:
        heapq.heapify(h)   # transforma a lista em heap em O(tamanho)
    heapq.heapify(geral)

    vendido = [False] * N
    faturamento = 0

    def mais_barato(heap):
        """Descarta do topo os itens já vendidos; devolve o item do topo ou None."""
        while heap and vendido[heap[0][-1]]:
            heapq.heappop(heap)
        return heap[0][-1] if heap else None

    for u in clientes:
        heap = geral if u == 0 else por_tipo[u]
        item = mais_barato(heap)
        if item is not None:
            heapq.heappop(heap)
            vendido[item] = True
            faturamento += precos[item]

    print(faturamento)


main()
