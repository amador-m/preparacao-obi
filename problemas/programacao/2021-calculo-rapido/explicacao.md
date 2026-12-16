# Cálculo rápido

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 2 (Turno B), Tarefa 1 (também Nível 1)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2bp2.pdf)
> **Assuntos:** força bruta, matemática · **Dificuldade:** 1/5

## O problema, em resumo

Dados S, A e B, conte quantos números inteiros no intervalo [A, B] têm a
soma dos dígitos igual a S.

## Ideia: força bruta

Testar todos os números do intervalo e, para cada um, somar seus dígitos.

## Por que força bruta é suficiente aqui

Os limites são pequenos: A e B vão até 10 000. No máximo são 10 000 números com
até 5 dígitos cada, cerca de 50 000 operações, o que é instantâneo.

**Hábito importante para a OBI:** antes de procurar uma solução "esperta", olhe
as restrições e estime as operações. Se a força bruta cabe no tempo, ela é a
melhor escolha, porque é a mais simples e a mais difícil de errar.

## Duas formas de somar os dígitos

- Com strings: `sum(int(d) for d in str(numero))`, como na solução.
- Com aritmética: repetir `soma += n % 10` e `n //= 10` até `n` virar 0. Essa é
  a forma usual em Java e C++.

## Complexidade

O((B − A + 1) × número de dígitos).
