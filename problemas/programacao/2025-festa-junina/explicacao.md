# Festa Junina

> **Origem:** oficial · OBI 2025 · Programação Nível 2, Fase 1, Tarefa 1 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p2.pdf)
> **Assuntos:** matemática · **Dificuldade:** 1/5

## O problema, em resumo

Numa rua reta, Luísa sai da escola (posição E), precisa passar pelo
supermercado (S) e pela loja (L), em qualquer ordem, e voltar à escola.
Qual é a menor distância total?

## Solução direta

Há só duas ordens possíveis. Basta calcular as duas e pegar a menor:

- escola → supermercado → loja → escola: `|E − S| + |S − L| + |L − E|`;
- escola → loja → supermercado → escola: `|E − L| + |L − S| + |S − E|`.

## A observação que simplifica

Esses dois roteiros são **o mesmo caminho percorrido ao contrário**, então têm
sempre o mesmo comprimento. E, numa rua reta, um passeio que sai de um ponto,
passa pelos outros dois e volta precisa ir do ponto mais à esquerda até o
mais à direita e voltar. A resposta é:

```
2 × (maior posição − menor posição)
```

A solução usa essa fórmula. Os testes do projeto conferem o resultado com a
solução direta, que calcula os dois roteiros.

## Complexidade

O(1).

## Erros comuns

- Esquecer a volta até a escola.
- Somar distâncias sem valor absoluto (posições podem estar em qualquer ordem).
