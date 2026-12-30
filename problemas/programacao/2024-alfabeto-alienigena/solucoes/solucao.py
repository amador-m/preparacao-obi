# OBI 2024 · Programação Nível 2 · Fase 2 · Tarefa 2: Alfabeto Alienígena
# Enunciado oficial: https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2.pdf
# Explicação da ideia e da complexidade: ver explicacao.md nesta pasta
#
# Ideia central: a mensagem pode ser alienígena se TODO caractere dela está
# no alfabeto. Guardamos o alfabeto num conjunto (set): perguntar "x está no
# conjunto?" custa O(1), em vez de percorrer o alfabeto inteiro a cada letra.

K, N = map(int, input().split())
alfabeto = set(input().strip())
mensagem = input().strip()

# all(...) é verdadeiro se a condição vale para todos os caracteres;
# para no primeiro que falhar
print("S" if all(c in alfabeto for c in mensagem) else "N")
