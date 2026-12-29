# Fila

> **Origem:** oficial · OBI 2025 · Programação Nível 1, Fase 1, Tarefa 3 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2025/provas/ProvaOBI2025_f1p1.pdf)
> **Assuntos:** laços, varredura · **Dificuldade:** 2/5

## O problema, em resumo

N alunos estão numa fila, e o professor fica na frente. Um aluno não é visto
se algum aluno mais perto do professor tem altura maior ou igual à dele.
Quantos alunos não são vistos?

## Primeira ideia: comparar com todos (lenta)

Para cada aluno, olhar todos os que estão à frente dele. São cerca de
N²/2 comparações: com N = 100.000, passa de 5 bilhões de operações. Isso
resolve só a subtarefa com N ≤ 1000.

## Ideia eficiente: guardar só o maior

Não importa **quem** está à frente, só se existe alguém com altura maior ou
igual. Basta saber a **maior altura** entre os alunos à frente.

Percorremos a fila **de trás para frente**, começando pelo aluno mais perto do
professor, e guardamos `maior_a_frente`:

1. se `maior_a_frente >= altura`, o aluno está escondido;
2. atualizamos `maior_a_frente = max(maior_a_frente, altura)`.

Começamos com `maior_a_frente = 0`, já que as alturas são positivas: o aluno
mais à frente sempre é visto.

## Por que funciona

Quando chegamos ao aluno i, `maior_a_frente` é exatamente o máximo das
alturas dos alunos i+1, ..., N, porque cada um deles já foi incluído. "Existe
alguém maior ou igual" é o mesmo que "o maior é maior ou igual".

## Complexidade

O(N): uma passada pela fila.

## Erros comuns

- Percorrer da esquerda para a direita, guardando o máximo **atrás** do aluno
  em vez do máximo **à frente**.
- Usar `>` em vez de `>=`: um aluno de mesma altura também esconde.
- Resolver com dois laços aninhados: passa só na subtarefa pequena.
