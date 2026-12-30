# Mania de Ímpar

> **Origem:** oficial · OBI 2025 · Programação Nível 2, Fase 2, Tarefa 2 (também Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p2.pdf)
> **Assuntos:** matrizes, matemática · **Dificuldade:** 3/5

## O problema, em resumo

Uma bandeja N × M de biscoitos (N e M ímpares) tem uma quantidade de gotas de
chocolate em cada biscoito. Ela está "organizada" se a soma das gotas de dois
biscoitos vizinhos (lado a lado ou um em cima do outro) é sempre ímpar. Só dá
para **acrescentar** gotas. Qual é o menor número de gotas a acrescentar, e
como fica a bandeja?

## A observação principal: paridade

A soma de dois números é ímpar **se e somente se** um é par e o outro é ímpar.
Então vizinhos precisam ter paridades diferentes, e a bandeja organizada tem
que alternar par e ímpar, como as casas de um tabuleiro de xadrez.

Só existem dois tabuleiros possíveis:

| Padrão | Casas com (i + j) par | Casas com (i + j) ímpar |
|---|---|---|
| 0 | ímpares | pares |
| 1 | pares | ímpares |

## Ideia

1. Acrescentar **uma** gota troca a paridade de um biscoito, e não adianta
   acrescentar mais: 1 é o mínimo para corrigir um biscoito "errado".
2. Para cada padrão, o custo é o número de biscoitos com a paridade errada.
3. Escolha o padrão mais barato e acrescente 1 gota em cada biscoito errado.

## Por que a resposta é única (e por que N e M são ímpares)

Cada biscoito está errado em **exatamente um** dos dois padrões. Então
`custo(0) + custo(1) = N × M`. Como N e M são ímpares, N × M é ímpar, e dois
números com soma ímpar nunca são iguais: **nunca há empate**. O melhor padrão
é único, e a bandeja final também. Se o enunciado permitisse N × M par, poderia
haver empate e duas bandejas corretas diferentes.

## Complexidade

O(N × M).

## Erros comuns

- Testar só um dos padrões (por exemplo, "o canto superior esquerdo fica
  como está").
- Acrescentar 2 gotas, achando que isso "conserta" o biscoito: 2 gotas não
  mudam a paridade.
