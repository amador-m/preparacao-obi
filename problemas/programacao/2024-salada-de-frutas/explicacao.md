# Salada de Frutas

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 2 (Turno B), Tarefa 2
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2-B.pdf)
> **Assuntos:** guloso, ordenação, dicionários · **Dificuldade:** 2/5

## O problema, em resumo

Juninho tem R reais e uma tabela com N frutas, cada uma com um tipo e um
preço. O mesmo tipo pode aparecer várias vezes, com preços diferentes. Ele
quer levar o **maior número de tipos diferentes**, no máximo uma fruta de cada
tipo. Quantos tipos dá para levar?

## Ideia (gulosa)

1. De cada tipo, só interessa a fruta **mais barata**. Um dicionário
   `tipo → menor preço` guarda isso.
2. Ordene esses preços e compre do mais barato para o mais caro, enquanto o
   dinheiro der.

## Por que a escolha gulosa é ótima

Suponha que a melhor compra leve k tipos. Os k preços mais baratos da lista
somam no máximo o que essa compra gastou, porque cada um é menor ou igual ao
preço correspondente dela. Então os k mais baratos também cabem no dinheiro, e
a estratégia gulosa leva pelo menos k tipos.

## Complexidade

O(N log N), por causa da ordenação.

## Erros comuns

- Ordenar todas as frutas e comprar sem cuidar dos tipos repetidos (comprando
  duas frutas do mesmo tipo).
- Continuar procurando depois do primeiro preço que não cabe: os seguintes são
  ainda mais caros, então dá para parar (`break`).
