# OBI 2024 · Programação Nível 2 · Fase 1 · Tarefa 2: Relógio
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f1p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: converter o horário para "segundos desde a meia-noite",
# somar o atraso e converter de volta. O dia tem 86.400 segundos; o resto da
# divisão por 86.400 descarta os dias inteiros que se passaram (o atraso pode
# chegar a 10^9 segundos, mais de 30 anos).

H = int(input())
M = int(input())
S = int(input())
T = int(input())  # atraso em segundos

SEGUNDOS_POR_DIA = 24 * 60 * 60  # 86400

total = (H * 3600 + M * 60 + S + T) % SEGUNDOS_POR_DIA

# divmod(a, b) devolve (a // b, a % b): quociente e resto de uma vez
horas, resto = divmod(total, 3600)
minutos, segundos = divmod(resto, 60)

# imprimir inteiros já sai sem zeros à esquerda, como o enunciado pede
print(horas)
print(minutos)
print(segundos)
