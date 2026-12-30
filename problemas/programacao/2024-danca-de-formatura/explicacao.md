# Dança de Formatura

> **Origem:** oficial · OBI 2024 · Programação Nível 1, Fase 2 (Turno A), Tarefa 3 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p1.pdf)
> **Assuntos:** matrizes, simulação · **Dificuldade:** 3/5

## O problema, em resumo

N × M alunos estão numa grade, numerados de 1 a N·M linha por linha. A
professora dá P comandos: trocar duas **linhas inteiras** ou trocar duas
**colunas inteiras**. Como fica a grade no final? A grade pode ter 1 milhão de
alunos, e são até 500 mil comandos.

## Por que simular direto é lento

Trocar duas colunas de verdade exige mexer em N alunos; trocar linhas, em M.
Com 500 mil comandos, isso pode passar de centenas de milhões de operações.

## A observação

Trocas de linhas nunca separam alunos que estavam na mesma linha, e trocas de
colunas nunca separam os da mesma coluna. Então o aluno que termina na posição
(i, j) é sempre o que começou na **linha original** que foi parar na posição i
e na **coluna original** que foi parar na posição j.

Basta guardar duas listas:

- `linha[i]` = qual linha original está agora na posição i;
- `coluna[j]` = qual coluna original está agora na posição j.

Cada comando troca **dois números** de uma dessas listas: O(1). No fim, o aluno
na posição (i, j) é `(linha[i] − 1) × M + coluna[j]`.

## Complexidade

O(P + N·M): os comandos custam O(1) cada, e a saída tem N·M números.

## Detalhe de desempenho em Python

A saída pode ter 1 milhão de números. Imprimir com um `print` por número é
lento; a solução monta cada linha com `" ".join(...)` e escreve tudo de uma vez
com `sys.stdout.write`. A leitura também é feita de uma vez com
`sys.stdin.buffer.read()`. Assim, o caso oficial mais pesado levou cerca de 0,6 s.

## Erros comuns

- Criar a matriz N × M e trocar os elementos a cada comando (lento demais).
- Confundir as duas direções: `linha[i]` diz qual linha original está na
  posição i, e não para onde a linha i foi.
