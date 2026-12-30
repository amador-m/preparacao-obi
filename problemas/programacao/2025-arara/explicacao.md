# Arara!

> **Origem:** oficial · OBI 2025 · Programação Nível 1, Fase 2, Tarefa 1 (também Júnior e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f2p1.pdf)
> **Assuntos:** matemática · **Dificuldade:** 2/5

## O problema, em resumo

N araras precisam ser colocadas em M gaiolas enfileiradas, no máximo uma por
gaiola, e entre duas araras quaisquer tem que haver pelo menos 4 gaiolas
vazias. Isso é possível?

## Ideia

Para saber se **alguma** arrumação funciona, basta testar a arrumação que
gasta **menos** gaiolas: a mais apertada possível, com exatamente 4 gaiolas
vazias entre cada par de araras vizinhas.

```
A _ _ _ _ A _ _ _ _ A      (N = 3: 3 araras + 2 × 4 vazias = 11 gaiolas)
```

Ela ocupa `N + 4 × (N − 1) = 5N − 4` gaiolas. A resposta é `S` se
`5N − 4 ≤ M`.

## Por que funciona

Qualquer arrumação válida tem pelo menos 4 vazias entre cada uma das N − 1
duplas de araras vizinhas, então usa pelo menos 5N − 4 gaiolas. Se a mais
apertada não cabe, nenhuma cabe; se cabe, ela mesma é a resposta.

## Complexidade

O(1). Também daria para simular colocando as araras uma a uma, em O(N), mas a
fórmula é mais simples.

## Erros comuns

- Contar 4 vazias também antes da primeira e depois da última arara.
- Esquecer que com N = 1 sempre cabe (a fórmula dá 1 ≤ M).
