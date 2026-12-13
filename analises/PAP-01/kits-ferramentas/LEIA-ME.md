# PAP-01: gerador dos kits

Escrito em 09/12/2026, **antes do sorteio** (rodada 6721886 do drand, 12/12/2026, 15h00 UTC). Nenhum item real
foi aberto: os testes usam o sorteio falso do teste do sorteio (rodada 1000, catálogo de mentira com 60 itens
`PaperLib.Falso<c>.A::…`) e arquivos Lean inventados. As partes comuns com a LTS-01 (verificação do sorteio,
reserva, escolha dos ativos, registro só de acréscimo, porta da auditoria, código do kit) estão em
`scripts/kits_comum.py`.

## O que roda

Workflow `.github/workflows/pap01-kits.yml` ("PAP-01 kits (gerador)"): só manual, só na main, sem entradas.

1. Recusa se `analises/PAP-01/sorteio/` não existir. Roda os testes do gerador.
2. Baixa os 120 arquivos de metadados do catálogo em `34060a3` e faz um clone parcial do `formal-papers` em
   `91adefe` (o gerador lê só os arquivos `.lean` dos itens). Se o formal-papers não baixar, os itens ficam
   pendentes; nunca são descartados por isso.
3. `gerar_kits.py` **confere o sorteio de novo** e para sem escrever nada se algo falhar: SHA256SUMS de todos os
   arquivos (os da pasta e os 120 do catálogo, e nenhum a mais), o `sorteio_drand.py` com o SHA-256 da seção 12 do
   pré-registro (`897fce1f…`), `GITHUB_REF=refs/heads/main`, a assinatura BLS refeita das respostas arquivadas com
   `py_ecc` e com o `drand-client` (as duas recusando o bit trocado) e o `sortear.py` rodado de novo dando o
   `sorteio.txt` idêntico.
4. Itens ativos: os 10 primeiros da ordem, menos os descartados; quem entra é sempre o próximo (além do 50º, a
   mesma conta). Ids A1–A10 do sorteio; quem entra recebe A11, A12…
5. Gera `analises/PAP-01/kits/PAP-01-A<n>/` (GUIDE.md, Text 1, Text 2, o enunciado em Lean e o enunciado clássico
   colados, CARTAO.json, SUBSTITUICOES.txt, SHA256SUMS), `kits/ITENS.md`, as afirmações em `entries/PAP-01.yaml`
   e `site/kits-pap01.yaml`. O site mostra a PAP-01 com os itens "em preparação" até cada kit ser aprovado.

## Onde não há escolha (seção 5 do pré-registro)

- **Quais itens:** descarte automático só pela falha (a) (a declaração não existe no arquivo do módulo em
  `91adefe` a partir da linha do catálogo). À mão, só (b) `axiomas_extra`, (c) `sem_enunciado`, (d)
  `sem_fonte_citavel`, (e) `obra_nao_conferida`, com justificativa e data, de item **ativo**, **antes de
  qualquer leitura**, e o registro só cresce. (c) só é aceito depois de todas as obras candidatas estarem em
  `obras_puladas`, na ordem.
- **Qual obra:** o gerador calcula, só com o catálogo, a lista ordenada de obras candidatas (passo 1: obras
  `proves` anteriores a 1980 dos registros `exactMatch`, da mais antiga, empate pela ordem do arquivo; depois o
  recurso do passo 4: livros anteriores a 1980 citados com `proves` ou `states` no mesmo módulo). O campo `obra`
  tem de ser a primeira candidata não pulada; pular exige motivo (`sem_enunciado` ou `nao_obtida`) e o registro
  das tentativas.
- **Qual Lean:** o enunciado sai do próprio arquivo, da linha da declaração até o `:=` que abre a prova, sem
  comentários nem docstring. Contexto (`namespace`, `variable`, `open`) e definições do PaperLib que o enunciado
  usa e não estão na Mathlib entram por `trechos_extra` (arquivo:linhas em `91adefe`), copiados sem comentários;
  o gerador recusa trecho que chegue à declaração, que corte um comentário ao meio ou que tenha theorem, lemma,
  example, instance ou `by` (prova).
- **Nome:** o título do catálogo sem a palavra "theorem", sem numeração e sem negrito (passo 0); o `ITENS.md`
  mostra título e nome lado a lado para a auditoria conferir.

## O que fica com pessoa (o pré-registro não define como automatizar)

`analises/PAP-01/montagem.yaml`, por item (chave = `módulo::declaração`, como no `sorteio.txt`):

```yaml
itens:
  PaperLib.X.Y::nome:
    obra: w-…                     # a primeira candidata não pulada (o gerador recusa outra)
    obras_puladas: []             # [{obra, motivo: sem_enunciado|nao_obtida, registro: "tentativas…"}]
    passo: ii                     # passo 2: i (nota da anotação), ii (nome na obra) ou iii (identificação cega)
    por_que_nao_passos_anteriores: "…"   # nos passos ii e iii: por que i (e ii) não serviram
    identificacao_cega: "…"       # só no passo iii: quem identificou vendo só nome e obra, e onde está o registro
    enunciado_classico: "…"       # transcrição, até ~150 palavras (acima disso, fonte_aberta: https://… e só a referência)
    referencia: "Autor, Título, ano, Teorema 3, p. 12"
    edicao: "…"                   # se não for a do year
    nota_notacao: "…"             # opcional, marcada como nota do kit
    trechos_extra: ["PaperLib/X/Y.lean:10-14"]   # contexto e definições; [] se não houver; desde o desvio D2 (12/12/2026)
                                  # também "<pacote>@<rev do lake-manifest em 91adefe>:<arquivo>.lean:a-b" (só Apache-2.0)
    axiomas: "[propext, Classical.choice, Quot.sound], log: https://…"   # #print axioms em 91adefe (etapa 2)
    original: "https://doi.org/…" # opcional; sem ele, o link do works.csv no catálogo
    pontos_refuta: "…"            # etapa 2, depois de um refuta válido
    auditoria_kit: analises/PAP-01/kits-auditoria/<arquivo>.md
descartes:
  - {id: …, motivo: axiomas_extra, justificativa: "…", data: "AAAA-MM-DD"}
```

O kit só ganha "Começar" com tudo preenchido e uma seção única `## PAP-01-A<n>` em
`analises/PAP-01/kits-auditoria/` com o código de auditoria do kit (no `ITENS.md`), a linha exata
`VEREDITO: aprovado` e cada id que saiu na cadeia até ele. Desde 12/12/2026 a porta também recusa a seção que tenha outra linha de conclusão
(`Conclusão:`, `Resultado:`, `Decisão:`, `Status:`, `Parecer:`…), palavra de reprovação em qualquer lugar (reprova, rejeit,
recus, "não aprov", "não deve abrir", "falha (a)–(e)", fail) ou `BLOQUEANTES` com conteúdo que não seja "nenhum". Quem escreve
a seção de um kit aprovado evita essas palavras (mesmo em frases como "não há motivo para reprovar"): na dúvida, a porta fecha. O código inclui o kit inteiro como o site o lê
(`CARTAO.json`: cartão, regras extras, arquivos) e o `REGRA-DA-FONTE.md` (candidatas, puladas, passo).

**Formato fixo desde 13/12/2026 (tarde)**, depois de um auditor cego da porta achar relatórios que reprovavam e passavam: a seção aprovada termina com a linha `VEREDITO: aprovado` (sem recuo, última linha não vazia, nada depois); tem exatamente uma linha `- BLOQUEANTES: nenhum` (ou `BLOQUEANTES: nenhum.`) e nenhuma outra menção a bloqueante; não tem bloco de código (```) nem caractere invisível ou letra cirílica. A porta também recusa conclusões com qualificador (`Parecer final:`), "inaceitável", "não posso aprovar", "não está pronto", "não procede", "rejeição", "fails", "condicionado", e não aceita "falha (x)" numa linha com negação que cite o item que saiu. Os ataques estão nos testes do gerador (`test_gerar_kits.py`, "auditor cego, 13/12").


**Pontos de um refuta** (`pontos_refuta`, seção 8) ficam fora do kit e do código: o gerador os grava em
`analises/PAP-01/pontos-refuta/<kit>.txt` e o site os acrescenta só ao texto da etapa 2. Assim o kit não fecha no
meio das leituras (o que revelaria o refuta). Pela mesma razão, enquanto as leituras estão abertas o site não mostra
contagem de leituras por item, nem total, nem quem leu qual item (vale também para a LTS-01).

## Idiomas

O kit sai em inglês (texto votado, seção 6). **A versão em português ainda não existe:** pela seção "Traduções"
do PROTOCOLO, ela precisa de `TRADUCAO.md` com SHA-256, tradução de volta sem contexto e auditor cego antes de
entrar no site. Pendência registrada; o gerador não a faz.

## Passo a passo de sábado, 12/12/2026

1. Depois de **12h00 em Brasília (15h00 UTC)**: Actions → "PAP-01 sorteio (drand 6721886)" → Run workflow (main).
   Se recusar por relay fora do ar, tentar de novo mais tarde.
2. Quando o sorteio terminar (o site republica sozinho), Actions → "PAP-01 kits (gerador)" → Run workflow (main).
   Resultado: o site mostra os 10 teoremas "em preparação" e `analises/PAP-01/kits/ITENS.md` diz o que falta.
3. Numa conversa nova com Claude: preencher `montagem.yaml`, rodar o `#print axioms`, a auditoria cega de cada
   kit e o gerador de novo.

## Testes

`teste/test_gerar_kits.py` (workflow `pap01-kits-teste.yml` e antes de cada geração real), num diretório
temporário, com o `GITHUB_*` do Actions tirado do ambiente durante o sorteio falso.
