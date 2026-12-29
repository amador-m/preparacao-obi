# Retângulo

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 2 (Turno A), Tarefa 4 (também Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2p2.pdf)
> **Assuntos:** somas de prefixo, conjuntos, geometria · **Dificuldade:** 3/5

## O problema, em resumo

N árvores estão plantadas sobre uma circunferência. Conhecemos o comprimento de
cada arco entre árvores vizinhas. A pergunta é se dá para escolher 4 árvores que
sejam os vértices de um retângulo. A resposta é `S` ou `N`.

## A observação geométrica

Todo retângulo inscrito numa circunferência tem as **diagonais passando pelo
centro**. Ou seja, as diagonais são **diâmetros**. Vale a volta também: dois
diâmetros diferentes sempre formam um retângulo.

Então o problema vira: **existem pelo menos dois pares de árvores
diametralmente opostas?** Duas árvores são opostas quando estão separadas por
exatamente meia volta, isto é, `total / 2`.

## Ideia

1. Se o comprimento total for ímpar, meia volta não é inteira, e nenhuma árvore
   tem oposta: a resposta é `N`.
2. Calcule a posição de cada árvore com **somas de prefixo** (soma acumulada
   dos arcos).
3. Guarde as posições num `set`, que responde "existe árvore aqui?" em O(1).
4. Para cada posição `p`, verifique se `(p + metade) % total` está no conjunto.

## Por que `pares >= 4`

Cada diâmetro é encontrado **duas vezes**: se A é oposta a B, B também é oposta
a A. Por isso, dois diâmetros geram pelo menos 4 contagens.

## Complexidade

O(N): uma passada para as posições e outra para as verificações.

## Erros comuns

- Tentar testar todas as quádruplas de árvores, que é O(N⁴) e inviável com
  N até 10⁵.
- Esquecer o `% total`: a posição oposta pode "dar a volta" na circunferência.
