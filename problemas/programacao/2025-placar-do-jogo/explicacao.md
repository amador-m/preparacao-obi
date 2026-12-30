# Placar do Jogo

> **Origem:** oficial · OBI 2025 · Programação Nível 2, Fase 2, Tarefa 1 (também Júnior e Nível 1)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p2.pdf)
> **Assuntos:** dois ponteiros, simulação · **Dificuldade:** 2/5

## O problema, em resumo

Paulo e Camila jogaram uma partida. Conhecemos os minutos em que cada um
marcou gol, em ordem crescente, e nunca houve dois gols no mesmo minuto. É
preciso listar todos os placares da partida em ordem, começando em 0 × 0.

## Ideia: intercalar as duas listas

Os gols de cada um já estão ordenados. Para percorrer **todos** os gols em
ordem cronológica, usamos dois ponteiros, `i` para Paulo e `j` para Camila.
A cada passo, o próximo gol é o de menor minuto entre `paulo[i]` e
`camila[j]`. Avançamos esse ponteiro e imprimimos o placar.

Isso é exatamente a etapa de **intercalação** (*merge*) do algoritmo merge
sort, e o placar é sempre `i × j`: quantos gols de cada um já foram contados.

## Cuidado com as bordas

Quando uma das listas acaba, os gols restantes são todos da outra. A
condição da solução trata isso: Paulo marca o próximo gol se ainda tiver gols
**e** se a lista de Camila tiver acabado ou o gol dele vier antes.

Também é preciso cuidar da leitura: com P = 0, a linha tem só o número `0`.

## Complexidade

O(P + C).

## Alternativa

Juntar todos os gols numa lista de pares (minuto, quem), ordenar pelo minuto e
percorrer. Funciona igual, em O((P + C) log(P + C)). A intercalação aproveita
que as listas já vêm ordenadas.

## Erros comuns

- Esquecer o placar inicial 0 × 0.
- Acessar `camila[j]` depois que a lista de Camila acabou.
