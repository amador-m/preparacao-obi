# Avenida

> **Origem:** oficial · OBI 2024 · Programação Nível 1, Fase 2 (Turno A), Tarefa 1 (também Júnior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p1.pdf)
> **Assuntos:** matemática · **Dificuldade:** 1/5

## O problema, em resumo

Uma avenida de 2000 m tem pontos de ônibus a cada 400 m (em 0, 400, 800, ...,
2000). A escola fica a D metros do início. Qual é a distância até o ponto mais
próximo?

## Ideia

`D % 400` é a distância até o ponto **anterior** (o múltiplo de 400 logo abaixo
de D), e `400 − D % 400` é a distância até o **próximo**. A resposta é a menor
das duas.

Exemplo: D = 1434 → 1434 % 400 = 234 (até o ponto em 1200) e 400 − 234 = 166
(até o ponto em 1600). Resposta: 166.

## Por que funciona sem casos especiais

- Se D já é um ponto, `D % 400 = 0` e a resposta é 0.
- Em D = 2000, o último ponto, `2000 % 400 = 0` também. Não existe ponto em
  2400, mas a fórmula nunca precisa dele, porque o mínimo já é 0.

## Complexidade

O(1).

## Erros comuns

- Calcular só a distância até o ponto anterior.
- Testar os 6 pontos um por um com vários `if`: funciona, mas dá mais trabalho
  e é mais fácil errar. (Calcular `min(abs(D − p) for p in range(0, 2001, 400))`
  é uma alternativa segura.)
