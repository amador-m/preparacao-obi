# Gráfico de Barras

> **Origem:** oficial · OBI 2025 · Programação Nível 2, Fase 1, Tarefa 4 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p2.pdf)
> **Assuntos:** matrizes, laços · **Dificuldade:** 2/5

## O problema, em resumo

Dados N valores, desenhe um gráfico de barras com 0 e 1: a altura do gráfico é
o maior valor, e a coluna i tem X[i] uns na parte de baixo e zeros acima. A
saída é impressa de cima para baixo, com os dígitos separados por espaço.

## Ideia

Numere as linhas de baixo para cima: 1, 2, ..., H. Na linha de altura `h`, a
coluna i tem `1` exatamente quando a barra i alcança essa altura, isto é,
quando `X[i] >= h`. Imprimimos de `h = H` até `h = 1`.

Não é preciso montar a matriz inteira na memória: cada linha é calculada e
impressa na hora.

## Complexidade

O(H × N): no máximo 100 × 100 = 10.000 dígitos.

## Erros comuns

- Imprimir de baixo para cima (a primeira linha da saída é a de cima).
- Errar a comparação na borda: com `X[i] > h` em vez de `X[i] >= h`, cada barra
  fica uma unidade mais baixa.
- Esquecer os espaços entre os dígitos, ou deixar espaço sobrando no fim.
