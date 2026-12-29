# Cifra da Nlogônia

> **Origem:** oficial · OBI 2021 · Programação Nível 2, Fase 1, Tarefa 4
> **Enunciado:** [caderno oficial](https://olimpiada.ic.unicamp.br/static/extras/obi2021/provas/ProvaOBI2021_f1p2.pdf)
> **Assuntos:** strings · **Dificuldade:** 2/5

## O problema, em resumo

O alfabeto da Nlogônia não tem `w` nem `y`. Para cifrar uma palavra, as vogais
ficam iguais e cada consoante vira três letras:

1. a própria consoante;
2. a vogal mais próxima dela no alfabeto (em caso de empate, a que vem antes);
3. a próxima consoante do alfabeto (o `z`, que é a última, continua `z`).

## Ideia

Percorrer a palavra letra por letra e montar o resultado numa nova string.
Para cada consoante, o programa faz duas buscas pequenas:

- **vogal mais próxima:** compara a distância até cada uma das 5 vogais e
  guarda a menor;
- **próxima consoante:** anda no alfabeto a partir da letra atual até achar uma
  letra que não seja vogal.

## Por que o desempate funciona

As vogais são testadas na ordem `a, e, i, o, u`, e a menor distância só é
trocada quando aparece uma **estritamente menor** (`<`). Em caso de empate,
fica a vogal encontrada primeiro, que é a que vem antes no alfabeto. Exemplo:
`c` está a 2 de `a` e a 2 de `e`, e fica `a`.

## Detalhe que vale observar

A distância é calculada com `ord()`, que usa a tabela ASCII (onde `w` e `y`
existem), e não com a posição no alfabeto da Nlogônia. Isso não muda nenhuma
resposta, porque `w` e `y` ficam depois do `u`: entre uma consoante e sua vogal
mais próxima nunca há essas letras com mais de uma vogal competindo. Usar
`alfabeto.index()` nas duas buscas deixaria o código mais coerente.

## Complexidade

O(|palavra| × |alfabeto|): para cada letra, buscas em até 24 posições.

## Erros comuns

- Usar o alfabeto completo de 26 letras na busca da próxima consoante: depois
  do `v`, a resposta seria `w`, que não existe na Nlogônia.
- Inverter o desempate.
