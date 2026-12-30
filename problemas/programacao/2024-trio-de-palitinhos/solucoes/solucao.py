# OBI 2024 · Programação Nível 2 · Fase 2 (Turno B) · Tarefa 3: Trio de Palitinhos
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2-B.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: com os comprimentos em ordem (a <= b <= c), as três
# desigualdades do triângulo se reduzem a UMA: a + b > c (as outras valem
# sozinhas, porque c é o maior). Ordenamos os palitos e, para cada palito k
# como o maior do trio, contamos os pares i < j < k com A[i] + A[j] > A[k]
# usando DOIS PONTEIROS: O(N) por k, O(N^2) no total.

N = int(input())
A = sorted(map(int, input().split()))

trios = 0
for k in range(2, N):
    i, j = 0, k - 1
    while i < j:
        if A[i] + A[j] > A[k]:
            # se A[i] + A[j] já passa de A[k], então A[i'] + A[j] também passa
            # para todo i' entre i e j - 1 (são maiores ou iguais a A[i])
            trios += j - i
            j -= 1
        else:
            i += 1  # A[i] é pequeno demais para este j: tentamos um maior

print(trios)
