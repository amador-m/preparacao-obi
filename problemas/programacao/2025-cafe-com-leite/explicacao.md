# Café com Leite

> **Origem:** oficial · OBI 2025 · Programação Nível 1, Fase 1, Tarefa 2 (também Júnior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p1.pdf)
> **Assuntos:** condicionais · **Dificuldade:** 1/5

## O problema, em resumo

A máquina coloca D ml de café num copo de capacidade C, e o resto do copo é
completado com leite. O cliente quer entre A e B ml de leite (inclusive). O
café com leite serve para ele?

## Ideia

O volume de leite é `C − D`. A resposta é `S` se `A ≤ C − D ≤ B`, e `N`
caso contrário.

## Detalhe de Python

`A <= leite <= B` é uma **comparação encadeada**: o Python lê como
`A <= leite and leite <= B`. Em Java e C++ é preciso escrever as duas
comparações com `&&`.

## Complexidade

O(1).

## Erros comuns

- Usar `<` em vez de `<=`: o intervalo inclui os extremos (um dos exemplos
  oficiais tem o leite exatamente igual a A e a B).
- Comparar o volume de **café** com o intervalo, em vez do volume de leite.
- Este problema tem uma versão mais difícil no Nível 2: a
  [Cafeteria](../2025-cafeteria/explicacao.md), em que o número de doses de café pode variar.
