# Jogo da Vida

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 1, Tarefa 4 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f1p2.pdf)
> **Assuntos:** simulação, matrizes · **Dificuldade:** 2/5

## O problema, em resumo

O Jogo da Vida de Conway acontece numa grade N × N de células vivas (1) ou
mortas (0). A cada passo, todas as células mudam ao mesmo tempo, conforme o
número de vizinhas vivas (até 8, contando as diagonais):

- uma célula morta com exatamente 3 vizinhas vivas nasce;
- uma célula viva com 2 ou 3 vizinhas vivas continua viva;
- nos outros casos, a célula fica (ou passa a ficar) morta.

Células fora da grade contam como mortas. É preciso mostrar a grade depois
de Q passos.

## Ideia: simular, com dois cuidados

**1. Todas mudam ao mesmo tempo.** Se você atualizar a grade "no lugar",
uma célula já atualizada vai influenciar a vizinha que ainda não foi
calculada, e o resultado sai errado. A solução lê sempre a grade **antiga** e
escreve numa grade **nova**; no fim do passo, a nova substitui a antiga.

**2. As bordas.** Uma célula do canto tem só 3 vizinhas dentro da grade. Em
vez de testar se cada vizinha existe, a solução coloca uma **moldura** de
zeros em volta, ficando com uma grade (N + 2) × (N + 2). Assim, toda célula de
verdade tem 8 vizinhas na lista, e as da moldura, sempre mortas, não mudam a
contagem.

## Complexidade

O(Q × N²) passos, cada um olhando 8 vizinhas: no pior caso,
100 × 2500 × 8 = 2 milhões de operações. Em Python, a versão com moldura levou
cerca de 0,12 s no pior caso; a versão que testa os limites em cada vizinha
levou 0,5 s.

## Erros comuns

- Atualizar a grade no lugar (erro 1 acima). É o mais comum.
- Contar a própria célula como vizinha.
- Esquecer as diagonais.
- Na moldura: imprimir a grade inteira, com a moldura, em vez de só a parte N × N.
