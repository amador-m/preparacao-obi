# Um Desafio Muito Distinto

> **Origem:** oficial · OBI 2025 · Programação Nível 2, Fase 2, Tarefa 3 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p2.pdf)
> **Assuntos:** guloso, busca binária, matemática · **Dificuldade:** 4/5

## O problema, em resumo

Em cada partida, João coloca bolinhas numa caixa, rodada a rodada. Em cada
rodada ele escolhe um número x entre A e B e coloca x bolinhas, sem nunca
repetir um x. A partida acaba quando a caixa chega a L bolinhas ou mais, ou
quando não há mais valores de x disponíveis. Qual é o **maior** número de
rodadas que João consegue fazer? São até 50 mil partidas, com L até 10¹² e B
até 2 × 10⁹.

## A observação gulosa

Para fazer k rodadas, as k − 1 **primeiras** precisam deixar a caixa com
menos de L bolinhas. Se não, a partida acaba antes. A última rodada conta
mesmo que passe de L.

Então o melhor é usar nas k − 1 primeiras os **menores valores possíveis**,
`A, A + 1, ..., A + k − 2`, e guardar um valor qualquer para a última. Usar
valores maiores no começo só enche a caixa mais rápido.

Com m = k − 1, a soma dos m menores valores é:

```
A + (A + 1) + ... + (A + m − 1) = m·A + m·(m − 1)/2
```

Ainda há o limite de valores distintos: existem só `B − A + 1` valores, então
k ≤ B − A + 1.

## Encontrando o maior m: busca binária

Queremos o maior m entre 0 e B − A com `m·A + m·(m − 1)/2 < L`. A soma
**cresce** com m, então dá para fazer uma busca binária:

- se a soma para `meio` ainda é menor que L, a resposta é pelo menos `meio`;
- senão, a resposta é menor que `meio`.

Cada partida leva cerca de 31 passos, porque B − A < 2³¹. Com 50 mil partidas,
são cerca de 1,5 milhão de passos, e a solução em Python acertou todos os casos
oficiais em menos de meio segundo.

## Conferindo com os exemplos

Para L = 8, A = 3 e B = 7: com m = 2, a soma é 3 + 4 = 7 < 8; com m = 3, é
3 + 4 + 5 = 12 ≥ 8. Então m = 2, e João faz **3 rodadas** (4, 3 e depois 6, por
exemplo).

## Por que não testar m = 0, 1, 2, ... um a um?

Com A = 1 e L = 10¹², m chega a cerca de 1,4 milhão. Multiplicado por 50 mil
partidas, são dezenas de bilhões de passos. A busca binária reduz cada partida
a uns 31 passos. Também dá para resolver a desigualdade do 2º grau com raiz
quadrada, mas é fácil errar o arredondamento.

## Complexidade

O(P × log(B − A)).

## Erros comuns

- Achar que a última rodada também precisa ficar abaixo de L.
- Esquecer o limite de B − A + 1 valores distintos.
- Em C++ ou Java, usar `int`: m·A pode passar de 10¹⁸, então é preciso `long`.
