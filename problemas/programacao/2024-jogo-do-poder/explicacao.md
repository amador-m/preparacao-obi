# Jogo do Poder

> **Origem:** oficial · OBI 2024 · Programação Nível 2, Fase 2 (Turno A), Tarefa 4 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2024/provas/ProvaOBI2024_f2p2.pdf)
> **Assuntos:** Union-Find, guloso, ordenação · **Dificuldade:** 5/5

## O problema, em resumo

Cada célula de uma grade N × M tem um monstro com uma força. O herói começa
numa célula, com a força do monstro dela, e anda para cima, baixo, esquerda ou
direita. Ao entrar numa célula com monstro vivo, ele luta: vence se a força dele
for **maior ou igual** e, nesse caso, soma a força do monstro à sua. Se perde,
o jogo acaba. Para **cada** célula inicial, qual é a maior força que o herói
consegue atingir? A grade tem até 100 mil células.

## Passo 1: a estratégia gulosa para uma célula

Começando numa célula, a melhor estratégia é sempre lutar com o monstro **mais
fraco** que estiver na fronteira (vizinho das células já conquistadas). Vencer
só aumenta a força, então nunca atrapalha. Se nem o mais fraco da fronteira
pode ser vencido, nenhum outro pode, e o jogo acabou.

Isso resolve uma célula em O(NM log NM) com uma fila de prioridade. Mas são
100 mil células iniciais: fazer isso para todas é lento demais. Usamos essa
simulação como **oráculo nos testes**: ela concordou com a solução rápida em
3.000 grades aleatórias.

## Passo 2: o que o herói conquista são "componentes"

Pense nas células em ordem crescente de força. Considere um limite x e o
conjunto das células com força ≤ x. Elas formam "ilhas" (componentes
conectados). Um herói que já conquistou uma ilha inteira tem força igual à
**soma** da ilha, e o vizinho mais fraco fora dela tem força ≥ x.

## Passo 3: a árvore de componentes (Union-Find)

Processamos as células da **menor para a maior** força. Ao processar a célula
v, juntamos v com os componentes vizinhos já processados, usando uma estrutura
**Union-Find** (conjuntos disjuntos). Isso forma uma árvore:

- cada célula v vira um nó;
- os componentes que v "engoliu" viram **filhos** de v;
- `soma[v]` é a soma das forças do componente formado em v.

Dois fatos tornam a árvore útil:

1. **Quem começa em v conquista o componente de v inteiro.** Todos os
   monstros dos filhos têm força ≤ força de v, e o herói só cresce.
2. **Quem domina o componente de um nó c (com soma S) entra no componente do
   pai p se, e só se, S ≥ força de p.** A célula p é o vizinho mais fraco que
   falta (todos os outros vizinhos de fora têm força ≥ força de p). Vencendo p,
   o herói domina também os outros filhos de p, pelo mesmo motivo do fato 1.

## Passo 4: calcular todas as respostas de uma vez

A partir do fato 2:

```
resposta(nó) = resposta(pai)   se soma(nó) >= força(pai)
resposta(nó) = soma(nó)        caso contrário
```

O pai é sempre processado **depois** do filho, então percorrendo os nós na
ordem **inversa** da ordenação, cada pai já tem a resposta quando chegamos aos
filhos. Isso evita "subir a árvore" separadamente para cada célula, o que
poderia ser lento numa árvore muito alta.

## Empates de força

Se um vizinho tem a mesma força de v e foi processado antes, o componente dele
vira filho de v, e a condição `soma ≥ força(v)` é verdadeira (a soma inclui o
próprio vizinho, de mesma força). Os dois ficam com a mesma resposta, o que está
certo, porque força igual vence.

## Complexidade

O(NM log NM) por causa da ordenação; o Union-Find (com compressão de caminho)
e o cálculo das respostas são quase lineares. Nos casos oficiais, a solução em
Python levou no máximo cerca de 0,4 s.

## Erros comuns

- Simular o jogo a partir de cada célula (correto, mas lento demais no limite).
- Esquecer que o herói vence com força **igual**.
- Usar Union-Find recursivo em Python: com 100 mil células, a recursão pode
  estourar o limite. A solução usa a versão iterativa.
