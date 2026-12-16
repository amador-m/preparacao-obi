# Tempo de resposta

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 1, Tarefa 3 (também Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f1p2.pdf)
> **Assuntos:** simulação, dicionários · **Dificuldade:** 2/5

## O problema, em resumo

Há uma lista de registros de um aplicativo de mensagens: mensagem recebida de
um amigo (`R`), resposta enviada a um amigo (`E`) e passagem de tempo (`T`).
Quando não há registro `T` entre dois eventos seguidos, passa exatamente
1 segundo entre eles. Para cada amigo, em ordem crescente de número, é preciso
somar quanto tempo cada mensagem dele esperou até ser respondida, ou indicar
`-1` se alguma mensagem dele ficou sem resposta.

## Ideia

**Simular** o relógio, registro por registro, guardando por amigo:

- `recebido[x]`: o instante em que chegou a mensagem que espera resposta;
- `pendente[x]`: se há mensagem dele esperando;
- `total[x]`: soma dos tempos de resposta até agora.

Dicionários (`dict`) são a estrutura natural, porque os números dos amigos não
são 0, 1, 2…: podem ser 12, 23, 45.

## Por que funciona

O ponto delicado é o relógio. A solução soma 1 segundo sempre que dois eventos
consecutivos não são `T`, e soma `X` quando aparece `T X`. Assim o instante de
cada evento fica correto, e o tempo de resposta é só
`instante da resposta − instante do recebimento`.

## Complexidade

O(N log N) por causa da ordenação final dos amigos (com N ≤ 20, é instantâneo).

## Erros comuns

- Somar 1 segundo também depois de um `T X`: o `T X` já diz quanto tempo passou.
- Esquecer de imprimir os amigos em ordem crescente.
- Esquecer o `-1` para quem ainda tem mensagem pendente no final.
