# Cafeteria

> **Origem:** oficial · OBI 2025 · Programação Nível 2, Fase 1, Tarefa 3 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p2.pdf)
> **Assuntos:** força bruta, matemática · **Dificuldade:** 2/5

## O problema, em resumo

É uma versão mais difícil do [Café com Leite](../2025-cafe-com-leite/explicacao.md):
agora o café vem em doses de D ml, e pode-se colocar quantas doses couberem
no copo de capacidade C. O leite completa o resto. Existe alguma quantidade
de doses que deixa o leite entre A e B ml?

## Ideia: testar todas as quantidades (força bruta)

Com k doses, o leite é `C − k × D`. As doses cabem enquanto `k × D ≤ C`, ou
seja, k vai de 0 até `C // D`. Como C ≤ 500 e D ≥ 10, são no máximo 51
tentativas, e a força bruta é instantânea.

Assim que uma quantidade funciona, paramos (`break`) e respondemos `S`.

## Alternativa matemática

Queremos `A ≤ C − k·D ≤ B`, o que equivale a `C − B ≤ k·D ≤ C − A`. Ou seja:
**existe um múltiplo de D no intervalo [C − B, C − A]?** O menor múltiplo de D
que é ≥ C − B é `D × ⌈(C − B) / D⌉`. Basta ver se ele é ≤ C − A. Essa versão é
O(1), mas é mais fácil errar o arredondamento. Com limites tão pequenos, a
força bruta é a escolha mais segura. Os testes do projeto usam a versão
matemática como oráculo para conferir a força bruta.

## Complexidade

O(C / D), no máximo 51 iterações.

## Erros comuns

- Testar só uma quantidade de doses (como no Café com Leite).
- Esquecer k = 0. Aqui ele nunca é a resposta, porque B < C, mas incluir não
  atrapalha e evita pensar no caso.
- Não parar quando o leite fica negativo: o laço vai só até `C // D`.
