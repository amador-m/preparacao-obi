# Alfabeto Alienígena

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 2 (Turno A), Tarefa 2 (também Júnior, Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2.pdf)
> **Assuntos:** strings, conjuntos · **Dificuldade:** 1/5

## O problema, em resumo

Dado o alfabeto dos alienígenas (K símbolos distintos) e uma mensagem com N
caracteres, a mensagem pode ter sido escrita por eles? Isso acontece quando
**todos** os caracteres da mensagem estão no alfabeto.

## Ideia

Guarde o alfabeto num **conjunto** (`set`) e verifique cada caractere da
mensagem. A função `all(...)` devolve verdadeiro só se a condição vale para
todos, e para no primeiro caractere que falhar.

## Por que um conjunto

Perguntar "`c` está no conjunto?" custa O(1) em média, porque o `set` usa
uma tabela de dispersão (*hash*). Procurar numa string ou lista custaria
O(K) a cada caractere. Com K ≤ 68 e N ≤ 1000, as duas formas são rápidas, mas
o conjunto é a ferramenta certa para "pertence ou não pertence".

Em C++, o equivalente é um vetor de 128 posições indexado pelo código do
caractere (ou um `std::set`); em Java, um `boolean[128]` ou um `HashSet`.

## Complexidade

O(K + N).

## Erros comuns

- Diferenciar maiúsculas e minúsculas: `O` e `o` são símbolos diferentes (o
  quarto exemplo do enunciado depende disso).
- Fazer o contrário (verificar se todo símbolo do alfabeto aparece na mensagem).
