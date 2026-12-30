# Feira de Artesanato

> **Origem:** oficial · OBI 2025 · Programação Nível 2, Fase 2, Tarefa 4 (também Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p2.pdf)
> **Assuntos:** fila de prioridade, simulação · **Dificuldade:** 4/5

## O problema, em resumo

Uma barraca tem N itens, cada um com um tipo e um preço. C clientes chegam
um de cada vez, e cada um compra no máximo um item:

- o cliente **decidido** quer um tipo específico e compra o item mais barato
  desse tipo que ainda sobrou;
- o cliente **indeciso** compra o item mais barato de todos. Em empate de
  preço, escolhe o de menor tipo.

Se não houver o que comprar, o cliente vai embora. Quanto a barraca fatura?
N, T e C chegam a 100 mil.

## Por que a força bruta não serve

Procurar o mais barato percorrendo todos os itens custa O(N) por cliente, ou
seja, O(N × C) = 10¹⁰ operações no pior caso. Precisamos de uma estrutura que
dê o mais barato rapidamente e permita removê-lo.

## Fila de prioridade (heap)

Um **heap** é uma estrutura que mantém o menor elemento sempre no topo:

- ver o menor custa O(1);
- remover o menor ou inserir um elemento custa O(log N).

Em Python, o módulo `heapq` transforma uma lista comum num heap. Tuplas são
comparadas campo a campo, então `(preço, tipo, item)` ordena por preço,
depois por tipo, que é exatamente a regra do indeciso.

## Ideia

- um heap **por tipo**, com `(preço, item)`, para os clientes decididos;
- um heap **geral**, com `(preço, tipo, item)`, para os indecisos.

## O detalhe: o mesmo item está em dois heaps

Quando um item é vendido por um heap, ele continua no outro, e remover do
meio de um heap é caro. A solução usa **remoção preguiçosa**: marca o item como
vendido e, quando ele aparecer no topo de um heap, simplesmente o descarta.
Cada item é descartado no máximo uma vez em cada heap, então o custo total
continua O((N + C) log N).

## Complexidade

O((N + C) log N). A solução em Python acertou todos os casos oficiais, e o mais
lento levou cerca de 0,4 s.

## Erros comuns

- Esquecer o desempate pelo menor tipo no cliente indeciso.
- Remover um item vendido de só um dos heaps e vendê-lo de novo pelo outro.
- Em C++ ou Java, somar o faturamento em `int`: pode passar de 2³¹ (até
  10⁵ × 10⁶ = 10¹¹), então é preciso `long`.
