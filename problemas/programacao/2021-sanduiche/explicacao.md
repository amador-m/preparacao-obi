# Sanduíche

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 2 (Turno A), Tarefa 3 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2p2.pdf)
> **Assuntos:** força bruta, máscaras de bits · **Dificuldade:** 3/5

## O problema, em resumo

Uma lanchonete tem N ingredientes diferentes, e alguns pares de ingredientes
não podem aparecer juntos no mesmo sanduíche. Dois sanduíches são diferentes
se o conjunto de ingredientes for diferente. É preciso contar quantos
sanduíches diferentes dá para montar, sabendo que todo sanduíche tem pelo
menos um ingrediente.

## A observação que decide tudo: olhe as restrições

N vai no máximo até **20**. Um sanduíche é um subconjunto dos ingredientes, e
há 2^N subconjuntos: com N = 20, são 1.048.576. É pouco para um computador.
Então a força bruta funciona: **testar todos os subconjuntos** e contar os
que não têm nenhum par proibido.

Limites pequenos como N ≤ 20 são uma pista frequente na OBI de que a solução
esperada percorre todos os subconjuntos.

## Máscaras de bits: um subconjunto vira um número

Cada subconjunto é representado por um número inteiro: o bit `i` ligado
quer dizer "o ingrediente `i` está no sanduíche". Com 3 ingredientes:

| Número | Em binário | Ingredientes |
|---|---|---|
| 0 | `000` | nenhum |
| 5 | `101` | 0 e 2 |
| 7 | `111` | 0, 1 e 2 |

Percorrer os números de 1 até 2^N − 1 é percorrer todos os subconjuntos não
vazios. As operações com bits que a solução usa:

- `1 << y`: número com só o bit `y` ligado;
- `a | b`: junta os bits de `a` e `b` (união);
- `a & b`: bits ligados nos dois (interseção); se der 0, não há nada em comum;
- `x & -x`: isola o bit ligado mais baixo de `x`.

## Ideia

1. Para cada ingrediente `i`, monte `proibidos[i]`: a máscara dos
   ingredientes que não podem ficar com ele.
2. Decida cada subconjunto reaproveitando um subconjunto menor. Um
   subconjunto é válido se:
   - ele sem o seu menor ingrediente `i` já era válido; e
   - `proibidos[i] & resto == 0`, isto é, `i` não conflita com ninguém do resto.
3. Conte os válidos e tire 1, porque o conjunto vazio não é um sanduíche.

## Por que funciona

Um subconjunto tem um par proibido se, e somente se, esse par envolve o seu
menor ingrediente `i` **ou** está inteiramente no resto. A primeira condição
é testada com `proibidos[i] & resto`; a segunda já foi decidida quando
calculamos `valido[resto]`. Como `resto < mascara`, ele sempre foi calculado
antes.

## Complexidade

O(2^N): cada subconjunto é decidido com um número fixo de operações. No pior
caso (N = 20) são cerca de 1 milhão de passos, e a solução em Python rodou em
menos de 0,2 s nos nossos testes com N = 20.

A versão mais direta, que testa todos os M pares em cada subconjunto, custa
O(2^N × M). Com M = 400, isso passa de 400 milhões de operações: lento demais
em Python.

## Alternativa: recursão escolhendo ou não cada ingrediente

Outra forma é contar recursivamente: para um ingrediente `v`, conte os
sanduíches **sem** `v` mais os sanduíches **com** `v`. No segundo caso, os
ingredientes que conflitam com `v` deixam de estar disponíveis. Quando
nenhum ingrediente disponível conflita com outro, a resposta é direta: 2^k.
Essa versão também é rápida, mas a análise de complexidade é mais difícil.

## Erros comuns

- Esquecer de tirar o conjunto vazio da contagem.
- Marcar o conflito só num sentido (`x` proíbe `y`, mas não `y` proíbe `x`).
  **Nesta** solução isso não causa erro, porque ela sempre testa a partir do
  menor ingrediente e o enunciado garante X < Y (conferimos em 3.000 entradas
  aleatórias). Mas a recursão da seção anterior, ou uma entrada sem essa
  garantia, daria resposta errada. Marcar nos dois sentidos custa uma linha
  e evita o problema.
- Esquecer que o enunciado numera os ingredientes de 1 a N, e os bits vão de 0 a N − 1.
