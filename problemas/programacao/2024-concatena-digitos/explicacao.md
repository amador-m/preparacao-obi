# Concatena Dígitos

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 2 (Turno A), Tarefa 3 (também Nível 1)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2.pdf)
> **Assuntos:** somas de prefixo, matemática · **Dificuldade:** 3/5

## O problema, em resumo

O "potencial" de uma lista de dígitos é a soma de todos os números de dois
dígitos formados por pares de posições diferentes (o primeiro vira a dezena e
o segundo, a unidade). Para Q consultas, cada uma com um intervalo [L, R], é
preciso calcular o potencial desse trecho. N e Q chegam a 100 mil.

## Primeira ideia: somar todos os pares (lenta)

Um trecho com n dígitos tem n(n − 1) pares ordenados. Fazer isso para cada
consulta custa O(n²) por consulta: só funciona nas subtarefas pequenas.

## A observação: cada dígito aparece um número fixo de vezes

Pegue um dígito `d` do trecho. Ele forma par com os outros n − 1 dígitos:

- n − 1 vezes como **dezena**, valendo `10·d` em cada uma;
- n − 1 vezes como **unidade**, valendo `d` em cada uma.

Ao todo, `d` contribui com `11·(n − 1)·d`. Somando sobre todos os dígitos:

```
potencial = 11 · (n − 1) · (soma dos dígitos do trecho)
```

Exemplo: `1 1 2` tem n = 3 e soma 4: 11 × 2 × 4 = 88. Conferindo à mão:
11 + 12 + 11 + 12 + 21 + 21 = 88.

## Somas de prefixo

Para a soma de qualquer trecho em O(1), calcule antes `prefixo[k]`, a soma dos
k primeiros dígitos. A soma de [L, R] é `prefixo[R] − prefixo[L − 1]`.

## Complexidade

O(N + Q).

## Erros comuns

- Esquecer o caso n = 1: não há pares, e a fórmula já dá 0 (porque n − 1 = 0).
- Erro de um no prefixo: `prefixo[R] − prefixo[L]` deixa de fora o dígito L.
- Em C++ ou Java: o potencial chega a 11 × 99.999 × 900.000 ≈ 10¹². Use `long`.
