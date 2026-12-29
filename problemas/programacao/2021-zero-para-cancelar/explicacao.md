# Zero para cancelar

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 1, Tarefa 2 (também Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f1p2.pdf)
> **Assuntos:** laços, pilha · **Dificuldade:** 1/5

## O problema, em resumo

Uma sequência de números é ditada. Cada zero significa "apague o último número
que ainda está na lista". No fim, é preciso informar a soma dos números que
sobraram.

## Ideia

Isso é exatamente o comportamento de uma **pilha** (*stack*): o último que
entrou é o primeiro que sai. Em Python, uma lista funciona como pilha:

- `append(x)` empilha (coloca no topo);
- `pop()` desempilha (remove o topo).

## Por que funciona

Cada zero cancela o número mais recente ainda válido. Como `pop()` remove
sempre o último elemento da lista, a lista guarda, a cada momento, exatamente
os números que ainda não foram cancelados.

## Complexidade

O(N): cada número entra e sai da pilha no máximo uma vez.

## Erros comuns

- Chamar `pop()` com a lista vazia gera erro em Python; a solução verifica
  `if numeros:` antes.
- Guardar só a soma e subtrair "o último número": depois de dois zeros
  seguidos, você precisa saber qual era o penúltimo, e a soma não guarda isso.

## Equivalente em Java e C++

`ArrayDeque<Integer>` com `push`/`pop` em Java, `std::vector` com
`push_back`/`pop_back` (ou `std::stack`) em C++.
