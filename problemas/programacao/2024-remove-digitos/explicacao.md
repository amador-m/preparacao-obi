# Remove Dígitos

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 2 (Turno B), Tarefa 4
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2-B.pdf)
> **Assuntos:** programação dinâmica · **Dificuldade:** 3/5

## O problema, em resumo

Começando com um inteiro N, a cada rodada subtraímos de N um dos seus
dígitos. Qual é o menor número de rodadas para chegar a 0? N vai até 100 mil.

## Ideia: programação dinâmica

Seja `rodadas[n]` a resposta para o número n. Em uma rodada, n vira `n − d`
para algum dígito d de n. Então:

```
rodadas[0] = 0
rodadas[n] = 1 + min(rodadas[n − d])   para cada dígito d ≠ 0 de n
```

Como `n − d < n`, calculamos os valores em ordem crescente, de 1 até N, e cada
um usa respostas já prontas. Subtrair o dígito 0 não muda nada, então ele é
ignorado. Como todo número positivo tem pelo menos um dígito não nulo, sempre
há uma jogada.

## Conferindo com um exemplo

Para 14: os dígitos são 1 e 4. `rodadas[13] = 3` e `rodadas[10] = 2`
(10 → 9 → 0). Então `rodadas[14] = 1 + min(3, 2) = 3`: 14 → 10 → 9 → 0.

## Uma curiosidade: a estratégia gulosa

"Subtrair sempre o maior dígito" parece uma boa estratégia. Comparamos essa
estratégia com a programação dinâmica para **todos** os N de 1 a 100.000, e ela
deu o mesmo resultado em todos. Mas um teste não é uma prova: a programação
dinâmica é a solução segura, porque o raciocínio acima mostra diretamente por
que ela está certa.

## Complexidade

O(N × número de dígitos): cerca de 600 mil passos. Em Python, cerca de 0,15 s.

## Erros comuns

- Recursão sem memorização: recalcula os mesmos valores muitas vezes.
- Recursão com memorização em Python, partindo de N: a profundidade passa de 1000
  e estoura o limite de recursão. A versão em laço, de baixo para cima, evita isso.
