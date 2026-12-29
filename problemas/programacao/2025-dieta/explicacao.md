# Dieta

> **Origem:** oficial · OBI 2025 · Programação Nível 2, Fase 1, Tarefa 2 (também Júnior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p2.pdf)
> **Assuntos:** laços, matemática · **Dificuldade:** 1/5

## O problema, em resumo

Cada grama de proteína tem 4 calorias, de gordura 9 e de carboidrato 4. Dadas
N refeições (gramas de cada nutriente) e um limite diário de M calorias,
quantas calorias ainda podem ser consumidas?

## Ideia

Some as calorias de cada refeição, `4 × P + 9 × G + 4 × C`, e subtraia o
total de M. O enunciado garante que o total não passa de M, então a resposta
nunca é negativa.

## Complexidade

O(N).

## Erros comuns

- Usar 4 calorias para a gordura: a gordura tem 9.
- Ler cada refeição numa linha só junto com N e M. São N + 1 linhas: a
  primeira com N e M, e uma por refeição.
