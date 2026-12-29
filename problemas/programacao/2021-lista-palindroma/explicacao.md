# Lista palíndroma

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 2 (Turno B), Tarefa 2 (também Nível 1 e Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2bp2.pdf)
> **Assuntos:** dois ponteiros, guloso · **Dificuldade:** 3/5

## O problema, em resumo

A operação permitida é a **contração**: trocar dois elementos vizinhos por um
único elemento igual à soma deles (a lista diminui em 1). É preciso descobrir o
número mínimo de contrações para que a lista fique palíndroma, ou seja, igual
lida de frente para trás e de trás para frente.

## Ideia: dois ponteiros e escolha gulosa

Usamos um ponteiro `i` no início e outro `j` no fim e comparamos as pontas:

- **iguais:** essas pontas já combinam; avançamos os dois para dentro;
- **esquerda menor:** a esquerda precisa crescer, e o único jeito é somá-la ao
  vizinho da direita (uma contração);
- **direita menor:** o mesmo, do outro lado.

## Por que a escolha gulosa é ótima

Na lista final, o primeiro elemento e o último precisam ser iguais. A ponta
menor **não tem como** ficar igual à maior sem absorver o vizinho: ela não pode
diminuir, e contrair do outro lado só aumenta a ponta que já é maior. Ou seja,
toda solução ótima faz exatamente essa contração. Como a escolha é forçada,
segui-la nunca gasta operações a mais.

## Complexidade

O(N): a cada passo, `i` ou `j` se move, e eles se encontram em no máximo
N passos. Isso é essencial, porque N vai até 10⁶.

## Erros comuns

- Tentar todas as combinações de contrações, o que é exponencial.
- Ler 10⁶ números com várias chamadas a `input()`: leia a linha inteira de uma
  vez, como faz a solução.
