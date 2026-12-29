# Média ou mediana

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 2 (Turno A), Tarefa 1
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2p2.pdf)
> **Assuntos:** matemática · **Dificuldade:** 2/5

## O problema, em resumo

São dados dois inteiros A e B, com A ≤ B. É preciso encontrar o **menor**
inteiro C tal que a média e a mediana de {A, B, C} sejam iguais.

## Ideia

A solução tem uma linha (`C = 2*A - B`), mas a parte importante é o raciocínio.
Analisamos onde C pode ficar em relação a A e B. A mediana é o valor do meio.

| Onde está C | Mediana | Condição média = mediana | C resultante |
|---|---|---|---|
| C ≤ A | A | (A + B + C) / 3 = A | C = 2A − B |
| A ≤ C ≤ B | C | (A + B + C) / 3 = C | C = (A + B) / 2 |
| C ≥ B | B | (A + B + C) / 3 = B | C = 2B − A |

## Por que a resposta é 2A − B

Queremos o **menor** C entre os candidatos. Como A ≤ B:

- 2A − B ≤ A (porque A ≤ B), e A ≤ (A + B)/2, então 2A − B é menor que o
  candidato do meio;
- (A + B)/2 ≤ B ≤ 2B − A, então o candidato do meio é menor que o terceiro.

Logo o menor é sempre **2A − B**. Ele pode ser negativo, e está certo: a
resposta é um número inteiro qualquer.

## Complexidade

O(1).

## Lição para provas

Quando a "solução" parece mágica, quase sempre há uma análise de casos por trás.
Vale a pena montar a tabela acima no papel antes de programar.
