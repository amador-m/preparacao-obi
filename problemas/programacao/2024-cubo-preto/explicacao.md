# Cubo Preto

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 2 (Turno A), Tarefa 1 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2.pdf)
> **Assuntos:** matemática, geometria · **Dificuldade:** 1/5

## O problema, em resumo

Um cubo de madeira N × N × N é pintado de preto por fora e depois cortado em
N³ cubinhos. Quantos cubinhos têm 0, 1, 2 e 3 faces pintadas?

## Ideia: classificar pela posição

Um cubinho tem uma face pintada para cada face do cubo grande em que ele
encosta. Então:

| Faces pintadas | Onde ficam | Quantidade |
|---|---|---|
| 3 | cantos | 8 |
| 2 | arestas, sem os cantos | 12 arestas × (N − 2) |
| 1 | miolo de cada face | 6 faces × (N − 2)² |
| 0 | interior (um cubo de lado N − 2) | (N − 2)³ |

## Conferindo

A soma das quatro quantidades tem que dar N³. Com k = N − 2:
k³ + 6k² + 12k + 8 = (k + 2)³ = N³. Para N = 4: 8 + 24 + 24 + 8 = 64.

## Complexidade

O(1).

## Erros comuns

- Contar os cantos dentro das arestas (usar N em vez de N − 2).
- Achar que N = 2 é um caso especial: a fórmula já dá 0, 0, 0 e 8.
