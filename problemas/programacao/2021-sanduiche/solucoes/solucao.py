# OBI 2021 · Programação Nível 2 · Fase 2 (Turno A) · Tarefa 3: Sanduíche
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: um sanduíche é um SUBCONJUNTO não vazio dos N ingredientes.
# Com N <= 20, há no máximo 2^20 (cerca de 1 milhão) subconjuntos: dá para
# testar todos. Cada subconjunto é representado por um número inteiro de N
# bits (máscara de bits): o bit i ligado significa "o ingrediente i está no
# sanduíche".

import sys


def main():
    # lê toda a entrada de uma vez (mais rápido que várias chamadas a input())
    dados = sys.stdin.read().split()
    N, M = int(dados[0]), int(dados[1])

    # proibidos[i] é uma máscara com os ingredientes que NÃO podem ficar
    # junto com o ingrediente i. Marcamos nos dois sentidos por segurança:
    # como o enunciado garante X < Y, este algoritmo só precisaria de
    # proibidos[x] (ele sempre testa a partir do menor ingrediente), mas a
    # marcação dupla deixa a tabela correta para qualquer outro uso.
    proibidos = [0] * N
    for k in range(M):
        x = int(dados[2 + 2 * k]) - 1  # o enunciado numera de 1 a N; aqui usamos 0 a N-1
        y = int(dados[3 + 2 * k]) - 1
        proibidos[x] |= 1 << y
        proibidos[y] |= 1 << x

    # valido[mascara] = 1 se o subconjunto "mascara" não tem nenhum par proibido.
    # Construímos a tabela do menor para o maior: um subconjunto é válido se
    #   (a) ele sem o seu menor ingrediente já era válido, e
    #   (b) esse menor ingrediente não conflita com nenhum dos outros.
    # Assim cada subconjunto é decidido com poucas operações, reaproveitando
    # a resposta de um subconjunto menor (já calculado, porque é um número menor).
    valido = bytearray(1 << N)  # bytearray: lista compacta de bytes, todos 0
    valido[0] = 1               # o conjunto vazio não tem conflitos
    for mascara in range(1, 1 << N):
        menor = mascara & -mascara        # isola o bit ligado mais baixo (ex.: 0b10100 -> 0b00100)
        i = menor.bit_length() - 1        # posição desse bit = número do ingrediente
        resto = mascara ^ menor           # o subconjunto sem esse ingrediente
        if valido[resto] and not (proibidos[i] & resto):
            valido[mascara] = 1

    # sum(valido) conta os subconjuntos válidos; tiramos 1 do conjunto vazio,
    # porque todo sanduíche precisa de pelo menos um ingrediente
    print(sum(valido) - 1)


main()
