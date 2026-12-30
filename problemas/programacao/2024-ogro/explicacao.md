# Ogro

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 1, Tarefa 1 (também Júnior, Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f1p2.pdf)
> **Assuntos:** condicionais · **Dificuldade:** 1/5

## O problema, em resumo

Um ogro faz contas com os dedos: E dedos levantados na mão esquerda e D na
direita (nunca iguais). Se a esquerda tem mais dedos, o resultado é `E + D`.
Senão, é `2 × (D − E)`.

## Ideia

É uma tradução direta da regra para um `if`/`else`. Como E ≠ D, só há dois
casos: E > D ou E < D.

## Complexidade

O(1).

## Erros comuns

- Inverter a subtração no segundo caso (`E − D` daria um número negativo).
- Tratar um caso E = D, que o enunciado garante que não acontece.
