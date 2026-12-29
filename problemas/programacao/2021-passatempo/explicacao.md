# Passatempo

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 2 (Turno A), Tarefa 2 (também Sênior)
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f2p2.pdf)
> **Assuntos:** simulação, matrizes, dicionários · **Dificuldade:** 3/5

## O problema, em resumo

Uma grade L × C tem, em cada célula, o nome de uma variável (duas letras
minúsculas). A mesma variável pode aparecer várias vezes. Conhecemos a soma de
cada linha e de cada coluna. É preciso descobrir o valor de todas as variáveis
e imprimi-las em ordem alfabética.

## Ideia: propagação de restrições

É o mesmo raciocínio de quem resolve esse passatempo no papel:

1. procure uma linha (ou coluna) em que **só uma variável ainda é
   desconhecida**;
2. some os valores já conhecidos dessa linha; o que falta para chegar à soma
   da linha, dividido pelo número de vezes que a variável aparece, é o valor
   dela;
3. repita enquanto houver descobertas (a *flag* `mudou`).

## Por que funciona

Numa linha com uma única variável desconhecida que aparece `q` vezes, temos
`soma_conhecida + q × valor = soma_da_linha`, uma equação com uma incógnita.
Cada descoberta pode destravar outras linhas e colunas. Por isso o laço
`while mudou` continua até não haver mais nada a deduzir.

## Complexidade

Cada passada pela grade custa O(L × C), e cada passada útil descobre pelo menos
uma variável. Com V variáveis, o pior caso é O(V × L × C).

**Atenção:** com L e C até 100 e muitas variáveis, isso pode passar de 10⁷
operações, o que em Python pode ficar perto do limite de tempo. Ainda **não**
testamos esta solução com os casos oficiais. Envie-a no Pratique para confirmar.

## Erros comuns

- Imprimir fora da ordem alfabética.
- Dividir com `/` em vez de `//` e imprimir `5.0` em vez de `5`.
