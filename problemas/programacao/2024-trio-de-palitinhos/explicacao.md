# Trio de Palitinhos

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 2 (Turno B), Tarefa 3
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2-B.pdf)
> **Assuntos:** ordenação, dois ponteiros, geometria · **Dificuldade:** 3/5

## O problema, em resumo

Há N palitos com comprimentos dados. Quantos trios de palitos (escolhidos por
posição, mesmo com comprimentos iguais) formam um triângulo? Três lados formam
triângulo quando a soma de quaisquer dois é **estritamente** maior que o
terceiro. N chega a 1500.

## Primeira ideia: testar todos os trios (lenta)

São C(1500, 3) ≈ 560 milhões de trios. Funciona só na subtarefa com N ≤ 100.

## Observação 1: basta uma desigualdade

Se os lados estão em ordem, a ≤ b ≤ c, então `a + c > b` e `b + c > a` valem
sempre (c sozinho já é ≥ a e ≥ b, e os lados são positivos). Sobra só
**a + b > c**. Por isso começamos **ordenando** os comprimentos.

## Observação 2: dois ponteiros

Fixe o maior lado, `A[k]`. Precisamos contar os pares i < j < k com
`A[i] + A[j] > A[k]`. Começamos com `i = 0` e `j = k − 1`:

- se `A[i] + A[j] > A[k]`, então **todos** os pares (i, j), (i + 1, j), ...,
  (j − 1, j) também servem, porque A[i] só aumenta. São `j − i` pares de uma vez.
  Depois diminuímos j;
- se não, A[i] é pequeno demais para este j, e aumentamos i.

Os ponteiros se aproximam a cada passo, então cada k custa O(N).

## Complexidade

O(N²): cerca de 1,1 milhão de passos com N = 1500. A solução em Python levou
cerca de 0,2 s no pior caso.

## Alternativa

Para cada par (i, j), buscar com busca binária (`bisect`) quantos k > j têm
`A[k] < A[i] + A[j]`: O(N² log N). Também passa, e é o método que os testes do
projeto usam como oráculo.

## Erros comuns

- Usar `>=` em vez de `>`: três lados com a + b = c formam um segmento, não um triângulo.
- Contar o mesmo trio várias vezes (em ordens diferentes).
