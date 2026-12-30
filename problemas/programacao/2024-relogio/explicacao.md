# Relógio

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 1, Tarefa 2 (também Nível 1)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f1p2.pdf)
> **Assuntos:** matemática · **Dificuldade:** 2/5

## O problema, em resumo

Um jogo foi adiado em exatamente T segundos. Dado o horário original
(horas, minutos e segundos, no formato de 24 horas), qual é o novo horário?
T pode chegar a 10⁹ segundos.

## Ideia: tudo em segundos

Somar horas, minutos e segundos separadamente exige tratar vários
"vai-um" (60 segundos viram 1 minuto, 60 minutos viram 1 hora, 24 horas
voltam a 0). É mais simples converter tudo para uma unidade só:

1. horário em segundos desde a meia-noite: `H × 3600 + M × 60 + S`;
2. some T;
3. tire os dias inteiros com `% 86400` (um dia tem 24 × 60 × 60 = 86.400 s);
4. converta de volta: `horas = total // 3600`, `minutos = (total % 3600) // 60`,
   `segundos = total % 60`. A solução usa `divmod`, que devolve o quociente e
   o resto de uma vez.

## Por que funciona

O horário do relógio só depende de quantos segundos se passaram desde a
última meia-noite. Somar um número inteiro de dias não muda o horário, e é
exatamente isso que o `% 86400` descarta.

## Complexidade

O(1), mesmo com T = 10⁹. Uma solução que avança o relógio um segundo de cada
vez faria até 10⁹ passos: passa nas subtarefas pequenas, mas não na última.

## Erros comuns

- Esquecer de voltar para 0 depois das 23:59:59.
- Imprimir com zeros à esquerda (`09`): o enunciado pede sem.
- Em C++ ou Java, cuidado com o tipo da soma: `H × 3600 + M × 60 + S + T` chega
  a 1.000.086.399. Isso cabe num `int` (limite de 2.147.483.647), mas sem muita
  folga. Usar `long` é a escolha prudente.
