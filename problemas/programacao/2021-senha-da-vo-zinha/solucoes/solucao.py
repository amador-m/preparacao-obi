# OBI 2021 · Programação Nível 2 · Fase 2 (Turno B) · Tarefa 4: Senha da Vó Zinha
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2bp2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: as letras visíveis são iguais em todas as senhas possíveis,
# então a ordem alfabética das senhas depende só das letras escolhidas para
# os '#', da esquerda para a direita. Isso é exatamente como contar num
# sistema de numeração de "base mista": cada '#' é um dígito, e a base desse
# dígito é a quantidade de letras disponíveis para ele. A P-ésima senha é o
# número P-1 escrito nessa base, com o primeiro '#' como dígito mais
# significativo. Não precisamos gerar as senhas (podem ser 26^500).


def main():
    N, M, K = map(int, input().split())
    senha = list(input().strip())
    # Para cada '#': letras disponíveis, sem repetição e em ordem alfabética.
    # (Usamos set para que uma letra repetida na palavra não gere senhas duplicadas.)
    opcoes = [sorted(set(input().strip())) for _ in range(M)]
    P = int(input())

    # posições dos '#' na senha, da esquerda para a direita
    borroes = [i for i, c in enumerate(senha) if c == "#"]

    # Converte P-1 para a base mista, começando pelo dígito MENOS significativo
    # (o último '#'). É o mesmo processo de escrever um número em base 10:
    # o resto da divisão dá o último dígito, e o quociente segue para o próximo.
    resto = P - 1
    for posicao, letras in zip(reversed(borroes), reversed(opcoes)):
        resto, digito = divmod(resto, len(letras))  # divmod devolve (quociente, resto)
        senha[posicao] = letras[digito]

    print("".join(senha))


main()
