# Concurso

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 1, Tarefa 3 (também Júnior, Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f1p2.pdf)
> **Assuntos:** ordenação · **Dificuldade:** 2/5

## O problema, em resumo

N candidatos fizeram uma prova, e pelo menos K precisam ser aprovados. A
banca escolhe a **maior** nota de corte C tal que pelo menos K candidatos
tenham nota maior ou igual a C. Qual é C?

## Ideia

A resposta é a **K-ésima maior nota**. Ordenando da maior para a menor, ela
fica na posição `K − 1`, porque as listas começam na posição 0.

## Por que funciona

- Com C igual à K-ésima maior nota, pelo menos K candidatos têm nota ≥ C:
  os K primeiros da lista ordenada.
- Qualquer valor maior que ela deixa de fora o K-ésimo candidato, e sobram
  menos de K aprovados.

Notas repetidas não atrapalham. Por exemplo, com as notas 30, 20, 20, 20, 10
e K = 3, a 3ª maior é 20, e quatro candidatos têm nota ≥ 20.

## Alternativa: contar as notas

Como as notas vão de 1 a 100, também dá para contar quantos candidatos tiraram
cada nota e descer de 100 até a contagem acumulada chegar a K. Isso é O(N + 100),
sem ordenar. Com N ≤ 500, as duas formas são instantâneas.

## Complexidade

O(N log N) por causa da ordenação.

## Erros comuns

- Ordenar em ordem crescente e pegar a posição K − 1, o que dá a K-ésima **menor**.
- Esquecer que a posição começa em 0 e pegar `notas[K]`.
- Curiosidade: o caderno oficial chama o arquivo de `consurso`, com "s".
