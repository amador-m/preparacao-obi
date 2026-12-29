# Senha da Vó Zinha

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 2 (Turno B), Tarefa 4 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2bp2.pdf)
> **Assuntos:** strings, contagem, matemática · **Dificuldade:** 3/5

## O problema, em resumo

Algumas letras de uma senha ficaram borradas (marcadas com `#`). Para cada
letra borrada, há uma palavra com as letras que ela pode ter. Considerando
todas as senhas possíveis em ordem alfabética, é preciso descobrir qual é a
P-ésima.

## Por que não dá para gerar todas as senhas

Com até 500 posições borradas e até 26 letras para cada uma, podem existir
26^500 senhas, um número com mais de 700 dígitos. Gerar e ordenar está fora
de questão. Precisamos **calcular** a P-ésima senha diretamente.

## A observação: é um sistema de numeração

As letras visíveis são iguais em todas as senhas. Então, ao comparar duas
senhas em ordem alfabética, quem decide é o **primeiro `#` em que elas
diferem**. É exatamente assim que comparamos números: o dígito mais à
esquerda pesa mais.

Pense num hodômetro (o contador de quilômetros de um carro). O último
dígito gira mais rápido e, quando passa do máximo, volta ao começo e avança
o dígito da esquerda. Aqui é igual, só que cada "dígito" (cada `#`) tem a
sua própria quantidade de valores: uma **base mista**.

Exemplo: dois `#`, com as letras `{a, b}` e `{c, d}`. Em ordem:

| Posição | Dígitos | Senha (parte borrada) |
|---|---|---|
| 1ª | 0 0 | a … c |
| 2ª | 0 1 | a … d |
| 3ª | 1 0 | b … c |
| 4ª | 1 1 | b … d |

A P-ésima senha corresponde ao número **P − 1** escrito nessa base.

## Ideia

1. Para cada `#`, ordene as letras disponíveis (e remova repetições).
2. Comece com `resto = P − 1` e percorra os `#` **da direita para a
   esquerda**:
   - `digito = resto % quantidade_de_letras` escolhe a letra deste `#`;
   - `resto = resto // quantidade_de_letras` passa o restante para o `#` da esquerda.

É o mesmo processo de escrever um número em base 10: o resto da divisão por
10 dá o último dígito, e o quociente continua para os dígitos seguintes.

## Por que funciona

A ordem alfabética das senhas é a ordem dos números na base mista, com o
primeiro `#` como dígito mais significativo. A conversão de P − 1 para essa
base é única, então a senha encontrada é exatamente a P-ésima.

## Complexidade

O(N + M · K log K): ler a entrada e ordenar as letras de cada palavra. A
conversão em si faz uma divisão por `#`. Como P ≤ 10⁹, os números envolvidos
são pequenos.

## Detalhe sobre letras repetidas

O enunciado não diz se uma palavra pode ter letras repetidas (como `aab`).
A solução usa `set` para considerar cada letra uma vez só, porque uma letra
repetida não cria uma senha diferente. Se as palavras nunca tiverem letras
repetidas, isso não muda nada.

## Erros comuns

- Tentar gerar todas as senhas (com `itertools.product`, por exemplo): funciona
  só nas subtarefas pequenas.
- Usar a ordem das letras como aparecem na palavra, sem ordenar.
- Esquecer que P começa em 1: a primeira senha corresponde ao número 0.
- Converter da esquerda para a direita: o primeiro `#` é o dígito mais
  significativo, então a conversão começa pelo último.
