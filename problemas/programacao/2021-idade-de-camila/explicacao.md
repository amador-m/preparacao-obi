# Idade de Camila

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 1, Tarefa 1 (também no Nível Júnior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f1p2.pdf)
> **Assuntos:** condicionais, ordenação · **Dificuldade:** 1/5

## O problema, em resumo

São dadas as idades de três irmãs, em ordem qualquer. Camila é a irmã do meio
(uma nasceu antes dela e outra depois), e o programa deve mostrar a idade dela.
Idades repetidas são permitidas.

## Ideia

A irmã do meio tem a **mediana** das três idades: o valor que fica no meio
quando as três são ordenadas.

## Por que funciona

Se Cibele nasceu antes, ela é a mais velha (idade maior ou igual); se Celeste
nasceu depois, ela é a mais nova (idade menor ou igual). Então a idade de
Camila está entre as outras duas. Os sinais `<=` e `>=` cobrem o caso de
gêmeas, em que duas ou três idades são iguais.

## Duas formas de resolver

1. **Comparações** (a que o programa executa): testa, para cada idade, se ela
   está entre as outras duas.
2. **Ordenação** (no fim do arquivo, dentro de `"""..."""`, como alternativa
   que não é executada): `sort()` e pega `idades[1]`. É mais curta e menos
   sujeita a erro, porque não depende de acertar todas as combinações de
   comparação.

A versão com comparações foi conferida em todas as 884.736 combinações de
idades permitidas pelo enunciado (de 5 a 100).

## Complexidade

O(1): são sempre três números.

## Erros comuns

- Usar `<` e `>` estritos: o programa falha quando há idades iguais.
- Imprimir a média em vez da mediana.
