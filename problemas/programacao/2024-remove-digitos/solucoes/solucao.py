# OBI 2024 · Programação Nível 2 · Fase 2 (Turno B) · Tarefa 4: Remove Dígitos
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2-B.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central (programação dinâmica): rodadas[n] = menor número de rodadas
# para ir de n até 0. Em uma rodada, n vira n - d para algum dígito d de n,
# então rodadas[n] = 1 + menor rodadas[n - d], com d percorrendo os dígitos
# NÃO NULOS de n (subtrair 0 não muda nada). Como n - d < n, calculamos de
# 1 até N, e cada valor usa respostas já calculadas.

N = int(input())

rodadas = [0] * (N + 1)  # rodadas[0] = 0: já estamos no zero
for n in range(1, N + 1):
    melhor = n  # limite folgado: subtrair 1 de cada vez nunca passa de n rodadas
    for d in set(str(n)):          # cada dígito distinto de n
        d = int(d)
        if d > 0:
            melhor = min(melhor, rodadas[n - d] + 1)
    rodadas[n] = melhor

print(rodadas[N])
