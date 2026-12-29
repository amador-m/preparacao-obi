# Pizzaria

> **Origem:** oficial · OBI 2025 · Programação Nível 1, Fase 1, Tarefa 1 (também Júnior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p1.pdf)
> **Assuntos:** matemática · **Dificuldade:** 1/5

## O problema, em resumo

Larissa comprou pizzas grandes (8 fatias) e pequenas (4 fatias). Cada pessoa
na festa come uma fatia, e duas fatias são dela e da mãe. Quantos amigos, no
máximo, ela pode convidar?

## Ideia

Total de fatias: `8 × G + 4 × P`. Tirando as duas reservadas, sobra uma fatia
por convidado: a resposta é `8 × G + 4 × P − 2`.

## Por que funciona

Cada convidado consome exatamente uma fatia, então o número máximo de
convidados é o número de fatias que sobram. Como G ≥ 1, há pelo menos 12
fatias, e a resposta nunca é negativa.

## Complexidade

O(1).

## Erros comuns

- Esquecer de descontar Larissa e a mãe.
- Trocar as quantidades de fatias das pizzas grandes e pequenas.
