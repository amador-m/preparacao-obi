# Como contribuir

Obrigado pelo interesse. Este guia descreve o padrão que todo problema deve seguir.

## Regras de conteúdo

1. **Nunca copie enunciados oficiais.** Use o link do caderno e escreva um resumo curto, com suas palavras.
2. **Marque a origem corretamente** (`oficial`, `adaptada` ou `autoral`).
   Uma questão adaptada deve indicar qual questão a inspirou.
3. **Nunca invente** dados sobre a OBI (ano, nível, fase, número da tarefa).
   Toda informação de `aparicoes` deve ser conferida no caderno oficial.
4. **Explique o porquê**, não só o quê: ideia, justificativa, complexidade e erros comuns.
5. **Questões autorais** precisam de gabarito conferido. Sempre que possível,
   confira com um programa de força bruta.

## Estrutura de um problema

```
problemas/programacao/<ano>-<nome-em-kebab-case>/
  problema.json
  explicacao.md
  testes/          (01.in, 01.out, 02.in, 02.out...)
  solucoes/
    solucao.py
    Solucao.java   (opcional)
    solucao.cpp    (opcional)
```

Nomes de pastas e arquivos usam letras minúsculas, sem acentos e com hífen entre as palavras.

## Formato do `problema.json`

```json
{
  "id": "2021-retangulo",
  "titulo": "Retângulo",
  "modalidade": "programacao",
  "origem": "oficial",
  "edicao": 2021,
  "nome_arquivo_oficial": "retangulo",
  "aparicoes": [
    { "nivel": "p2", "fase": 2, "turno": "A", "tarefa": 4, "caderno": "https://..." }
  ],
  "assuntos": ["somas-de-prefixo", "conjuntos", "geometria"],
  "dificuldade": 3,
  "solucoes": { "python": "solucoes/solucao.py" },
  "referencias": [ { "titulo": "...", "url": "https://..." } ]
}
```

| Campo | Valores |
|---|---|
| `modalidade` | `programacao` ou `iniciacao` |
| `origem` | `oficial`, `adaptada` ou `autoral` |
| `aparicoes[].nivel` | `pm` (Mirim), `pj` (Júnior), `p1`, `p2`, `ps` (Sênior); na Iniciação: `ij`, `i1`, `i2` |
| `aparicoes[].turno` | `"A"`, `"B"` ou `null` quando a fase teve um turno só |
| `dificuldade` | 1 a 5 (estimativa do projeto, veja a escala abaixo) |
| `assuntos` | códigos cadastrados em `ASSUNTOS`, em `scripts/gerar_site.py` (um assunto novo precisa ser cadastrado lá) |
| `gabarito_oficial` | opcional: link do ZIP com os casos de teste oficiais (veja abaixo) |
| `inspirado_em` | obrigatório quando `origem` é `adaptada`: a questão que serviu de inspiração |

Antes de enviar, rode `python scripts/gerar_site.py`. Se algum campo estiver
errado, o script lista todos os erros e não gera o site.

### Escala de dificuldade

1. Entrada/saída, condicionais e laços simples.
2. Estruturas básicas (listas, strings, dicionários) ou uma observação matemática simples.
3. Exige uma ideia algorítmica clássica (dois ponteiros, guloso, somas de prefixo) ou cuidado com eficiência.
4. Algoritmos de nível intermediário (programação dinâmica, grafos, busca binária na resposta).
5. Técnicas avançadas da ementa do Nível 2/Sênior.

## Casos de teste

Cada problema tem uma pasta `testes/` com pares `NN.in` (entrada) e `NN.out`
(saída esperada): `01.in`/`01.out`, `02.in`/`02.out`...

```
python scripts/testar.py                  # roda todas as soluções em todos os testes
python scripts/testar.py 2021-retangulo   # só um problema
```

Regras:

1. **A saída esperada nunca vem da solução que está sendo testada.** Use uma
   força bruta, uma implementação independente ou uma entrada construída a
   partir da resposta. Veja os exemplos em `scripts/gerar_testes.py`.
2. **Respeite as restrições oficiais** do enunciado. Não gere casos para
   situações que o enunciado não define.
3. **Não copie os casos de teste oficiais.** Crie casos próprios.
4. Inclua casos de borda (valores mínimos e máximos, empates, listas de um
   elemento) além dos aleatórios.

### Casos de teste oficiais (conferência local)

A OBI publica os casos de teste usados na prova (o "gabarito" de cada tarefa,
em ZIP). Coloque o link no campo `gabarito_oficial` do `problema.json` e rode:

```
python scripts/verificar_oficiais.py 2021-retangulo
```

O script baixa os casos para `.oficiais/` (ignorada pelo Git) e confere a
solução. Esses arquivos **não** devem ser copiados para o repositório: o
material é da OBI. Por isso a verificação é local e não roda no GitHub Actions.

Java e C++ são compilados automaticamente (`javac` e `g++ -O2 -std=c++17`).
Se o compilador não estiver instalado no seu computador, os testes daquela
linguagem são pulados com aviso; no GitHub Actions todos são executados.

## Padrão das soluções

- O cabeçalho do arquivo deve trazer a edição, o nível, a fase, o turno, a tarefa e o link do enunciado.
- Os comentários devem explicar a **intenção** de cada bloco, não repetir a sintaxe.
- Use apenas a biblioteca padrão da linguagem (como na prova).
- Teste com os exemplos do enunciado e, quando possível, envie no Pratique antes de abrir o PR.

## Commits

Mensagens no formato `tipo(escopo): descrição`, por exemplo
`docs(problemas): adiciona explicação do Retângulo`.
Tipos usados: `feat`, `fix`, `docs`, `refactor`, `test`, `chore`.
