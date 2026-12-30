# Game Show

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 2 (Turno B), Tarefa 1
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2-B.pdf)
> **Assuntos:** simulação, matemática · **Dificuldade:** 1/5

## O problema, em resumo

As salas são numeradas como uma árvore binária: da sala i, a porta da
esquerda leva à sala 2·i e a da direita, à sala 2·i + 1. Começando na sala 1 e
seguindo N instruções (E ou D), em que sala se chega?

## Ideia

Basta simular: começar com `sala = 1` e, a cada instrução, aplicar a regra.

## Por trás disso: números binários

Multiplicar por 2 acrescenta um 0 no fim do número em binário; multiplicar por
2 e somar 1 acrescenta um 1. Então a sala final é o número binário formado por
`1` seguido das instruções, com E = 0 e D = 1. Exemplo: `EEDE` → `1 0 0 1 0`
em binário = 18. É assim que funciona a numeração de um *heap*, a estrutura
usada na fila de prioridade.

## Complexidade

O(N). Com N ≤ 20, a sala chega no máximo a 2²¹ − 1.

## Erros comuns

- Começar a contar da sala 0 (aí a regra 2·i não funciona).
