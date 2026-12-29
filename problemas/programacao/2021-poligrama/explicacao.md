# Poligrama

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 2 (Turno B), Tarefa 3 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2bp2.pdf)
> **Assuntos:** strings, divisores, força bruta · **Dificuldade:** 3/5

## O problema, em resumo

Uma palavra é um **poligrama** quando pode ser dividida em dois ou mais pedaços
consecutivos de mesmo tamanho, todos **anagramas** uns dos outros (mesmas letras,
em qualquer ordem). O primeiro pedaço é a **raiz**. O programa deve imprimir a
raiz mais curta, ou `*` se a palavra não for um poligrama.

## Ideia

1. O tamanho da raiz precisa **dividir** N, senão os pedaços não fecham certinho.
2. Testamos os divisores em ordem crescente, de modo que o primeiro que
   funcionar é a raiz mais curta.
3. Para cada tamanho, verificamos se todos os blocos são anagramas do primeiro.
   Duas strings são anagramas se, ordenadas, ficam iguais (`sorted`).
4. O `for ... else` do Python executa o `else` só se o laço terminar **sem**
   `break`, ou seja, quando nenhum tamanho funcionou: aí imprimimos `*`.

## Por que funciona

O laço vai de 1 até N − 1. Então, se um tamanho é aceito, há pelo menos 2 blocos.
Como os tamanhos são testados do menor para o maior, a primeira raiz encontrada
é a mais curta.

## Complexidade

Para cada divisor d de N, ordenar N/d blocos de tamanho d custa O(N log d).
O total é O(d(N) × N log N), onde d(N) é a quantidade de divisores de N (no máximo
128 para N ≤ 10⁵).

**Atenção:** em Python, isso pode ficar pesado nos maiores casos. Ainda **não**
testamos esta solução com os casos oficiais. Uma melhoria possível é comparar
**contagens de letras** (26 contadores por bloco) em vez de ordenar.

## Erros comuns

- Testar tamanhos que não dividem N.
- Aceitar a própria palavra inteira como raiz (só 1 bloco não é poligrama).
