# PAP-01: pré-registro v0.2

**Estado:** escrito em 09/12/2026, antes de qualquer sorteio (v0.1 rascunho; v0.2 com as correções da auditoria cega de 09/12, ver seção 12). Nenhum enunciado (em Lean ou clássico) de teorema da população foi aberto para escrever este texto: só nomes de campos, contagens, tamanhos e hashes dos arquivos de metadados. O sorteio só pode rodar quando as condições da seção 11 estiverem cumpridas.

O estudo será publicado seja qual for o resultado, inclusive os itens que ficarem sem leitura.

## 1. Pergunta

Numa amostra sorteada dos teoremas públicos do PaperLib (a biblioteca Lean 4 do google-deepmind/formal-papers, commit 91adefe) cujo título no docstring tem a palavra "theorem" e que **as anotações do próprio PaperLib dão como `exactMatch` de um resultado provado numa obra publicada antes de 1980** (critério escrito só com metadados), em quantos o enunciado em Lean diz o que o teorema clássico diz (fiel, mais fraco, mais forte, outro problema)?

Em outras palavras: a PAP-01 mede a taxa de erro do rótulo `exactMatch` do PaperLib nesses teoremas, não a fidelidade de todos os teoremas com nome clássico do PaperLib (seção 4, "Viés de seleção").

O Lean garante que a prova vale para o enunciado formal, não que o enunciado formal é o teorema que o nome promete. O próprio catálogo usado aqui avisa: "Proved does not mean faithful". É a pergunta da LTS-01, aplicada ao PaperLib.

## 2. O que foi lido (fontes primárias, commits fixados)

- **google-deepmind/formal-papers, commit `91adefe6461210c45db016e24d90cbff62062886`** (05/12/2026, 22h52 UTC). Lidos por inteiro: README.md e LICENSE. O README diz que formalizações, documentação e notas foram geradas de forma autônoma por IAs e que a equipe espera erros; que um resultado da literatura cuja prova exigiria muita teoria ausente entra como *megatheorem*, declaração apoiada num axioma privado, com os dependentes transitivos marcados `@[megatheorem_corollary]`; e que discrepâncias de formalização devem ser relatadas por issue (modelo "Report Discrepancy / Author Note").
- **JosiahPark/paper-lib-entire-catalog, commit `34060a3040eb41b76d30f5290d466fb0accf1d4e`** (06/12/2026, 22h39 UTC), catálogo não oficial que descreve o formal-papers no commit 91adefe. Lidos por inteiro: README.md, LICENSE, NOTICE e `sortear.py` deste estudo; dos arquivos de dados, só os nomes das colunas, os valores distintos dos campos categóricos (`kind`, `relation`, `role`, `type`) e contagens. Nenhum título de teorema da população foi lido.
- Como o catálogo foi feito (README dele, "How it was built"): leitura do Lean como texto, sem compilar; uma declaração entra em `named_results.csv.gz` quando é pública e o docstring começa com um título em negrito; `results.jsonl.gz` traz os registros dos arquivos de anotação do PaperLib (`annotations/PaperLib/`): grupo de declarações, relação com a literatura (`exactMatch`, `closeMatch`, `relatedMatch`, `narrowMatch`, `broadMatch`…) e obras citadas com papel (`proves`, `defines`, `states`…). **As anotações são a afirmação do próprio PaperLib sobre si mesmo**, geradas por IA.
- Totais do catálogo (stats.json): 3.019.580 teoremas públicos, 261.726 com nome no docstring, 567 megateoremas, 3.821 resultados marcados como dependentes de megateorema.

## 3. Licenças

- formal-papers: código e documentação sob Apache-2.0 (README, seção License; LICENSE). Os enunciados em Lean podem ser copiados no kit, numa pasta à parte, com a atribuição ("Copyright 2026 Google LLC" e contribuidores, Apache-2.0) e o link fixado no commit 91adefe com a linha. Não ficam sob a CC BY 4.0 dos documentos do Faros.
- Catálogo do Josiah Park: scripts e documentação originais sob MIT; o conteúdo derivado do PaperLib (listas, dados) sob Apache-2.0 (NOTICE). O sorteio usa só os dados, citados por commit; nada do catálogo é copiado para o repositório.
- O enunciado clássico vem de livro ou artigo com direitos autorais (seção 6): o kit cita a obra (autor, título, ano, teorema ou página) e transcreve **só o enunciado**, nunca a prova, como citação curta com referência, para fins de estudo e crítica (Lei 9.610/1998, art. 46, III; fair use nos EUA). As citações **não ficam sob a CC BY 4.0** dos documentos do Faros e são marcadas assim no kit. Se o enunciado passar de ~150 palavras, o kit dá só a referência exata e o item precisa de uma fonte que o leitor consiga abrir (seção 5).
- **Divergência declarada do PROTOCOLO** ("Leituras de fidelidade", que diz que a fonte original é citada e não copiada e é lida pelo link): na PAP-01, a maior parte das fontes são artigos de periódico de 1930 a 1979, em geral pagos (10.261 de 11.861 citações a obras anteriores a 1980 na população, contagem da auditoria cega), e o leitor não conseguiria abri-las. Por isso o kit transcreve o enunciado; o leitor confia na transcrição, e é a auditoria cega do kit que a confere contra a obra. Onde este pré-registro e o PROTOCOLO divergirem, vale este pré-registro, para a PAP-01 (o PROTOCOLO, "Leituras de fidelidade", diz isso desde 09/12/2026).
- **Viés declarado:** o limite de ~150 palavras junto com a falha (d) tende a tirar itens de enunciado longo ou de fonte inacessível; o relatório lista os itens substituídos por (c) e (d).

## 4. População

Definida só por metadados do catálogo no commit 34060a3, arquivos `fields/<Campo>/data/{named_results.csv.gz, results.jsonl.gz, works.csv, megatheorems.csv}` dos 30 campos (SHA-256 do manifesto em `sortear.py`). Um item é o par `módulo::declaração`. Entra o item que cumpre todos:

1. está em `named_results.csv.gz` com `kind = theorem` (teorema público com nome no docstring);
2. `stated_not_proved = 0` e `depends_on_megatheorem = 0` (não é megateorema nem marcado como dependente de um);
3. o módulo dele não declara megateorema (`megatheorems.csv` do campo) nem contém declaração com nome marcada como megateorema ou dependente (exclusão por módulo, mais larga que a marcação);
4. existe, no mesmo módulo, um registro de `results.jsonl.gz` que lista a declaração (igual ao nome ou terminado em `.` + nome), com `relation = exactMatch` e `kind` que não é `definition`, `structure`, `class`, `inductive`, `conjecture`, `example`, `exposition`, `authority` nem `algorithm`;
5. esse registro cita, com papel `proves`, uma obra presente no `works.csv` do campo com ano (`year`) **anterior a 1980** (livro, artigo ou capítulo: o ano é o critério objetivo de "clássico");
6. o título do docstring contém a palavra `theorem` (sem diferenciar maiúsculas).

Resultado: **7.345 teoremas**. SHA-256 da lista ordenada de ids (um por linha, sem quebra de linha final): `75ea1359f01940319c0d7013467bc62743e37927e97dc58a348b7cf9879dfbcf`. Contagem pelos passos (teoremas com nome, antes de deduplicar pares): 260.047 com `kind = theorem` e sem marcas; 258.093 depois da exclusão por módulo; 79.072 com registro `exactMatch` de tipo teorema; 78.484 com obra `proves` datada; 39.556 com obra anterior a 1980; 7.428 com "theorem" no título; 7.345 pares distintos.

Por campo (prefixo do módulo): Analysis 1.195, Combinatorics 879, NumberTheory 522, GroupTheory 405, Topology 383, Geometry 382, Probability 362, RingTheory 322, Optimization 305, Dynamics 265, LinearAlgebra 234, Algebra 230, MeasureTheory 206, Order 201, Computability 185, AlgebraicGeometry 163, RepresentationTheory 160, ModelTheory 157, Statistics 151, NumericalAnalysis 144, SetTheory 124, InformationTheory 107, AlgebraicTopology 80, FieldTheory 77, Logic 41, CategoryTheory 37, KnotTheory 14, Data 10, LowDimTopology 4.

**O que o critério não garante, dito antes do sorteio:**
- "Nome de teorema clássico" é aproximado por metadados: a palavra "theorem" no título, `exactMatch` e obra `proves` anterior a 1980. As três coisas são afirmações das anotações do PaperLib, escritas por IA. Um item pode ser um lema técnico com título de teorema, ou citar uma obra antiga que não é a fonte do teorema. Esses casos não saem da população; o kit lida com eles pela seção 5.
- A exclusão de dependentes de megateorema depende da marcação do PaperLib e da exclusão por módulo; um teorema que importe, de outro módulo, um resultado apoiado em megateorema sem a marca não é detectado (o catálogo não compila). Conferir `#print axioms` de cada item sorteado faz parte do kit (seção 6).
- O catálogo lê o Lean como texto; as contagens podem diferir um pouco do que o Lean diria.
- A população pesa para Análise (16%) e Combinatória (12%) e quase não tem Teoria de Categorias; o campo Condensed tem 0 itens. Nenhuma área é filtrada nem estratificada: a amostra aleatória simples é não viesada para a população inteira, e com n = 10 **não se tira conclusão por área**.
- A palavra "theorem" é procurada como palavra inteira (`\btheorem\b`): títulos só com "theorems" ficam fora. Aproximação declarada.

**Viés de seleção, dito antes do sorteio (contado com metadados, sem abrir títulos, pela auditoria cega de 09/12):** contando linhas de `named_results.csv.gz` antes de deduplicar pares (por isso os números não somam exatamente 7.345), entre as que passam por todos os outros critérios (provados, sem megateorema, "theorem" no título, registro de tipo teorema, obra `proves` anterior a 1980), 7.411 têm só `exactMatch`, 15 têm `exactMatch` e `closeMatch`, **7.682 têm só `closeMatch`**, e há ainda 233 `relatedMatch`, 33 `broadMatch` e 23 `narrowMatch`. Mais da metade dos candidatos fica fora porque o próprio PaperLib já diz que não é exato. Como o rótulo `exactMatch` é a afirmação do PaperLib de que o enunciado corresponde, a população tende a ter **menos** não fiéis que o conjunto dos teoremas com nome clássico do PaperLib; o resultado é uma estimativa da taxa de erro desse rótulo, não um limite inferior nem superior para o PaperLib em geral.

## 5. Sorteio

- Script: `analises/PAP-01/sortear.py`, só biblioteca padrão, sem o módulo `random`, SHA-256 `af4875b6deba523c8011d6d2c12737bf50735563772120bf996250640db64f4b` (não muda depois deste pré-registro). `contar` imprime tamanho e hash da população; `sortear` imprime os 10 primeiros ids na ordem e mais 40 de reserva (se a reserva acabar, segue-se a mesma ordem além do 50º). Nenhum modo imprime título ou enunciado.
- Semente publicada agora: `bb1b8fe603d8a677e279cafca23c6487`.
- `sorteio_drand.py` (onde a rodada, a cadeia, a semente e o script estão fixados; o `sortear.py` recebe o `randomness` como argumento) e o workflow `pap01-sorteio.yml` também ficam fixados por SHA-256 antes da rodada, na seção 12. Uma execução com outro `sorteio_drand.py` ou com outro workflow não vale (o `SHA256SUMS` da saída traz o hash do `sorteio_drand.py`; o do workflow se confere pelo `GITHUB_SHA` registrado em `verificacao.txt`).
- Aleatoriedade externa, desconhecida em 09/12/2026: o `randomness` da rodada **6721886** do drand, cadeia padrão da League of Entropy (`8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`, período 30 s, gênese 1595431050), que corresponde a **12/12/2026, 15h00 UTC**. Precisa estar ao menos 48 h depois do carimbo do Actions (seção 11, item 2).
- **Só vale amostra feita com a assinatura BLS da rodada verificada** por duas implementações publicadas (py_ecc e o cliente oficial drand-client), no GitHub Actions, com controle negativo (as duas recusam a assinatura com um bit trocado), com rodada, assinatura, `randomness` e saída arquivados no repositório (workflow `pap01-sorteio.yml`, cópia do da LTS-01 com os valores desta seção). Não há alternativa sem drand; quicknet só com desvio datado e auditoria cega, se a cadeia padrão deixar de existir.
- Semente final = SHA-256 do texto `semente_publicada + randomness`. Cada id recebe a ordem SHA-256(semente_final + id); os 10 menores formam a amostra; os seguintes, a reserva, na ordem.
- **n = 10**, mais 40 de reserva. Substituição só por falha objetiva, decidida antes de qualquer leitura e registrada com o motivo: (a) a declaração não existe no commit 91adefe na linha indicada; (b) `#print axioms` do item, no commit 91adefe, mostra axioma além de `propext`, `Classical.choice` e `Quot.sound` (dependente de megateorema não marcado); (c) nenhuma fonte dá um enunciado identificável do teorema pela regra da fonte abaixo; (d) o enunciado clássico não pode ser dado ao leitor (seção 3) por nenhuma fonte citável; (e) a auditoria cega do kit não consegue a obra escolhida para conferir a transcrição.
- **Regra da fonte (qual enunciado clássico vale), fixada antes do sorteio:**
  0. **Nome** do teorema = o título do docstring sem a palavra "theorem" e sem numeração. Obras sem `year` no `works.csv` não entram na regra (na população, 1 item cita uma).
  1. **Obra:** entre as obras com papel `proves`, anteriores a 1980, dos registros `exactMatch` do item, vale **a mais antiga** (pelo `year`); no empate (238 itens), a que aparece primeiro percorrendo os registros `exactMatch` do item na ordem do `results.jsonl.gz` e, dentro de cada registro, a lista `works` na ordem.
  2. **Enunciado, nesta ordem:** (i) o enunciado que a nota de anotação do registro localiza naquela obra (número ou página), se houver; (ii) senão, o primeiro enunciado numerado da obra (teorema, proposição, lema ou corolário) que traz o nome literalmente; havendo principal e corolários com o mesmo nome, o principal; (iii) senão (o caso comum em artigos antigos, em que o resultado é só "Theorem 1"), a identificação é feita por uma pessoa ou agente que vê **só o nome e a obra, sem o Lean, sem o docstring e sem a prova**, e a auditoria cega do kit refaz a identificação por conta própria, do mesmo jeito; se as duas divergirem, a obra não serve (passo 3). Edição: a do `year`; se for outra, o kit registra qual.
  3. Se a obra não der enunciado pelo passo 2, ou não for obtida, passa-se à seguinte obra `proves` anterior a 1980 do item, pela ordem do passo 1. Uma obra só conta como **não obtida** depois de tentativas registradas (DOI ou editora, biblioteca ou empréstimo entre bibliotecas, arquivo digital); se o auditor cego do kit conseguir a obra, o pulo é anulado.
  4. Esgotadas as obras citadas, e só então, recurso: a primeira obra com `type = book`, publicada antes de 1980, citada com papel `proves` ou `states` em qualquer registro do mesmo módulo, percorrendo os registros na ordem do `results.jsonl.gz` e a lista `works` na ordem, com os passos 2 e 3; se não houver, falha (c). Nenhuma outra fonte é escolhida livremente.
  5. O kit registra **todas** as obras candidatas, o que foi procurado em cada uma e todos os enunciados com o nome achados; a auditoria cega do kit vê essa lista e confere a aplicação da regra e a transcrição contra a obra. Se nenhum auditor cego do kit conseguir a obra escolhida, é falha (e).
  6. Notação e convenções antigas da fonte fazem parte do enunciado clássico; o kit não as moderniza (pode acrescentar uma nota de notação sem interpretação, marcada como tal). Achar o item difícil não é motivo. Como quem monta o kit vê o item antes de declarar a falha, **a auditoria cega do kit julga cada substituição**, e o relatório lista todos os ids sorteados e substituídos, com o motivo.

## 6. O material de cada item (o que o leitor recebe)

- **Etapa 1 (voto):** (1) o enunciado em Lean da declaração, com as definições do PaperLib que ele usa e que não estão na Mathlib (cópia com atribuição Apache-2.0 e link fixado em 91adefe, com a linha), sem docstring nem comentários do PaperLib que digam o que o teorema "é"; (2) o enunciado clássico, transcrito da fonte citável (seção 3) com a referência completa (autor, título, ano, número do teorema ou página). **Ninguém dá opinião sobre a correspondência:** nem o kit, nem as anotações do PaperLib (relação `exactMatch`, notas), nem o catálogo. O nome do teorema aparece, porque é o que se confere.
- O leitor compara o Lean com **o enunciado clássico como está na fonte**. Pode usar a Mathlib e a documentação de Lean; não abre o repositório formal-papers, o catálogo, as anotações nem a prova.
- **Etapa 2 (depois do voto):** a nota de anotação do PaperLib para o item (relação, `note`, obras), o docstring, a prova e o resultado de `#print axioms`.
- O kit é em inglês (público internacional), com tradução opcional.

## 7. Definições

As mesmas da LTS-01 (pré-registro da LTS-01, seção 7), por implicação estrutural (vale para quaisquer objetos e parâmetros, com um argumento curto que só usa as definições, sem usar que algum dos enunciados é verdadeiro):

- **Fiel:** o Lean afirma o mesmo que o enunciado clássico, para os mesmos objetos (cada um implica o outro); diferenças só de notação, ou de convenção padrão dita no próprio Lean (por exemplo, uma função totalizada com valor 0 fora do domínio, quando o enunciado só a usa dentro), contam como fiel.
- **Mais fraco:** o clássico implica o Lean, mas não o contrário (hipótese extra, caso particular, dimensão fixa, hipótese que torna o Lean vazio).
- **Mais forte:** o Lean implica o clássico, mas não o contrário.
- **Outro problema:** nenhuma das duas implicações vale (objeto definido de outro jeito, conclusão diferente).

"Não fiel" é qualquer das três últimas e não quer dizer que o Lean está errado nem que o PaperLib está errado como biblioteca: quer dizer que o nome promete outra coisa. Quando a definição do PaperLib de um objeto difere da clássica, isso conta para a categoria (a comparação é do enunciado inteiro, com as definições que ele usa).

## 8. Votos e quórum

- Depois do sorteio, cada item vira uma afirmação da entrada PAP-01: "o enunciado de `<declaração>` em `<módulo>` no commit 91adefe diz o que o `<nome>` (fonte citada) diz", com o campo `fidelidade` no formato do schema: `formal` = link para o arquivo `.lean` fixado em 91adefe (sem âncora de linha); `original` = DOI ou link da obra escolhida pela regra da fonte, ou, sem nenhum, o link do `works.csv` do campo no commit 34060a3 do catálogo; `trecho` = linha da declaração no `.lean`, referência completa da obra, número do enunciado ou página e edição; `prazo` = 2027-06-30.
- Tipo de auditoria: **`leitura_fidelidade`** (PROTOCOLO, "Leituras de fidelidade", em vigor desde a emenda da LTS-01, commit c0820ed): um voto não sobe nível; V0 até o quórum; V2 só com quórum; nunca V1 nem V3. No campo `leitura`, `ja_resolvido` é sempre registrado como `nao_sei` (a pergunta não se aplica: não há etapa 1b) e `trivial` pode ser anotado, mas não é relatado.
- **Voto** = veredito da etapa 1. **confirma** = fiel, só conta com a correspondência termo a termo (hipóteses, objetos, conclusão, definições usadas); **com ressalvas** = fiel com observações que não mudam o que é afirmado (conta como confirma); **refuta** = mais fraco, mais forte ou outro problema, só conta apontando o ponto exato. "Não sei" e voto sem a justificação exigida não são votos e levam a um leitor substituto. Depois de um refuta válido, as leituras seguintes do item recebem o ponto apontado na etapa 2 e respondem; a resposta fica registrada e não muda o voto.
- Regras de leitura cega do Faros (PROTOCOLO; AUDITAR, itens 5, 6 e 8: memória, declarações no fim da conversa, RECIBO). O autor e agentes operados por ele não votam.
- **Quórum:** 3 de 3 votos cegos concordantes; com discordância, 4 de 5. No máximo 5 votos por item. **Prazo: 30/06/2027.** Sem quórum até lá, o item fica **sem quórum** e é relatado assim; um item **contestado** (5 votos sem 4 concordantes, PROTOCOLO) conta entre os sem quórum, não entre os decididos.
- Um mesmo leitor pode ler vários itens; o relatório traz quem leu cada item e os vereditos por leitor.
- Item refutado pelo quórum é um achado sobre o PaperLib e não vira beco sem saída. A PAP-01 só passa a resolvida com todos os itens decididos ou sem quórum no prazo e o relatório agregado auditado às cegas.

## 9. O que se conclui

Seja m o número de itens decididos e k o número decidido como não fiel. Intervalo de Clopper-Pearson de 95% com o m real; para m = 10:

| k | intervalo de 95% |
|---|---|
| 0 | 0% a 31% |
| 1 | 0,3% a 45% |
| 2 | 2,5% a 56% |
| 3 | 7% a 65% |
| 5 | 19% a 81% |

- **k = 0:** nenhum item decidido era não fiel; compatível com até ~3 em 10 não fiéis na população.
- **k = 1:** existe ao menos um teorema que o PaperLib marca como `exactMatch` de um resultado clássico cujo enunciado não é o teorema clássico; a taxa fica muito incerta.
- **k ≥ 2:** com m = 10, ao menos 2,5% (k = 2) ou 7% (k = 3) de não fiéis, com 95% de confiança; uma taxa alta só fica estabelecida a partir de k ≈ 5.
- Itens sem quórum não são aleatórios: o relatório dá também o intervalo contando todos como fiéis e todos como não fiéis.
- n = 10 só detecta erro frequente.

## 10. O que o resultado NÃO diz

- Nada sobre o PaperLib fora da população: teoremas sem nome no docstring (a grande maioria), com fonte de 1980 em diante, sem "theorem" no título, megateoremas e dependentes, definições. Em particular, **não estima a fidelidade dos itens que o PaperLib marca como `closeMatch`, `narrowMatch`, `broadMatch` ou `relatedMatch`** (mais da metade dos candidatos; seção 4), que provavelmente têm mais diferenças.
- Nada por área (seção 4).
- Nada sobre os artigos formalizados nos repositórios `formal-papers-<período>`; a PAP-01 olha a biblioteca compartilhada.
- Nada sobre as provas, que o Lean confere e a PAP-01 não reconfere.
- "Não fiel" não quer dizer que o Lean ou a biblioteca estejam errados; quer dizer que o nome promete outra coisa.
- Vale para o commit 91adefe; não diz nada sobre correções depois.
- Depende da regra da fonte (seção 5): muitos teoremas têm várias versões, e "fiel" quer dizer fiel à versão da obra escolhida pela regra, não a todas; a auditoria cega do kit confere a aplicação da regra.
- Não há itens de controle: a sensibilidade dos leitores para achar um enunciado não fiel não é medida.
- Os leitores sabem que o PaperLib dá o item como formalização do teorema, o que pode puxar para "fiel".
- Mede leitores com assistente de IA, em geral sem especialização na área. Um "fiel" decidido por eles quer dizer que três leitores cegos não acharam diferença, não que um especialista não acharia. Para muitos itens a leitura pode exigir mais matemática que os itens da LTS-01; itens que os leitores não conseguirem ler ficam sem quórum, e isso é relatado.

## 11. Ordem, desvios e contato

1. Este pré-registro e o workflow do sorteio passam por auditoria cega antes de ir para a main.
2. **Carimbo externo:** o commit deste pré-registro na main tem de ter uma execução do GitHub Actions criada **antes de 10/12/2026, 15h00 UTC** (48 h antes da rodada; o horário de criação da execução é registrado pelo GitHub). Se não tiver, troca-se a rodada por uma futura, fixada num desvio datado com auditoria cega, antes de ela sair.
3. Sorteio, depois da rodada e dos itens 1 e 2, disparado à mão (workflow `pap01-sorteio.yml`, na main). Não conflita com o sorteio da LTS-01 (rodada e pasta diferentes).
4. Montagem do kit por item, com auditoria cega do kit (identificação do enunciado clássico, substituições, `#print axioms`, etapa 1 sem opinião de ninguém).
5. Leituras.

**Se o catálogo sumir** (commit 34060a3 inacessível antes ou na hora do sorteio): vale qualquer cópia dos 120 arquivos cujo manifesto tenha o SHA-256 pré-registrado em `sortear.py` (62c61b2d…099e), por exemplo um espelho no Software Heritage; trocar o endereço no workflow é um desvio datado, com auditoria cega, que não muda o `sortear.py`, a rodada nem a lista (o hash da lista continua conferido).

Qualquer mudança depois do sorteio entra numa seção "Desvios registrados", datada, sem apagar o texto original. Enunciados decididos como não fiéis serão comunicados ao formal-papers pelo canal oficial (issue "Report Discrepancy"), com o link das leituras, depois do quórum. A PAP-01 não depende de resposta deles nem do autor do catálogo.

## 12. Versões, auditoria e hashes fixados antes da rodada

- **v0.1** (09/12/2026, rascunho, branch `proposta/pap01-v0.1`, commit bc40d8f): não auditado.
- **Auditoria cega de 09/12/2026** (agente sem contexto, com acesso às fontes e aos metadados, sem abrir títulos da população): aprovado com ressalvas, **3 bloqueantes**, corrigidos na v0.2: (B1) a pergunta não dizia que a população é a do rótulo `exactMatch` do próprio PaperLib (seções 1, 4, 9 e 10); (B2) a escolha da versão do teorema clássico deixava margem a quem monta o kit (44% dos itens citam 2 ou mais obras `proves` anteriores a 1980; regra da fonte na seção 5); (B3) o SHA-256 do `sorteio_drand.py`, onde a rodada está escrita, não estava fixado (abaixo). Ressalvas aplicadas: divergência do PROTOCOLO sobre copiar a fonte, base legal e viés do limite de palavras (seção 3); áreas sem conclusão (seção 4); contestada conta como sem quórum e `ja_resolvido` = `nao_sei` (seção 8); recurso se o catálogo sumir (seção 11); "theorems" não pega (seção 4). Relatório em `AUDITORIA-desenho.md`.
- **Segunda rodada (09/12/2026, sobre a v0.2):** aprovado com ressalvas; B1 e B3 resolvidos; B2 ainda aberto em parte ("nome do teorema" sem definição e "não obtida" dependendo de quem procura) e contradição da seção 8 com o schema. Aplicados antes do commit carimbado: passos 0–5 da regra da fonte com o texto proposto pelo auditor (identificação cega quando o nome não aparece na obra; tentativas registradas para "não obtida"), falha (e), formato `fidelidade` do schema, `type = book` no recurso, desempate entre registros, obra sem ano, unidade das contagens, workflow na frase dos hashes, título da entrada. Não houve terceira rodada (limite de tempo): a auditoria cega do primeiro kit confere a aplicação.
- **SHA-256 fixados antes da rodada** (o carimbo é a execução do Actions do commit que traz esta seção na main):
  - `analises/PAP-01/sortear.py`: `af4875b6deba523c8011d6d2c12737bf50735563772120bf996250640db64f4b`
  - `analises/PAP-01/sorteio-ferramentas/sorteio_drand.py`: `897fce1fc9957e421e58207a8a404edd3dcd6ff1f5e0096520dc1fa6b256b558`
  - `.github/workflows/pap01-sorteio.yml`: `1e8589cb416033db5688a0fd52062828710a3a1dc6a36521d1d0e80d21904f69`


## Desvios registrados

- **D1 (12/12/2026, depois do sorteio; só acréscimo, nada acima mudou): cópia do catálogo no Software Heritage.** O "save code now" de `https://github.com/JosiahPark/paper-lib-entire-catalog` foi pedido em 10/12/2026 e terminou com status *succeeded*. Conferido em 12/12/2026 na API do Software Heritage (`/api/1/origin/…/visit/latest/` e `/api/1/revision/34060a3…/`): visita 1, 10/12/2026 11:39:40 UTC, status `full`; a revisão do commit usado no sorteio está arquivada, com o mesmo diretório raiz do git (`b524fc0553b3fd654e36293267ab940007bdb604`, conferido contra `git rev-parse 34060a3^{tree}`). Identificadores:
  - revisão: `swh:1:rev:34060a3040eb41b76d30f5290d466fb0accf1d4e`
  - diretório: `swh:1:dir:b524fc0553b3fd654e36293267ab940007bdb604`
  - snapshot da visita: `swh:1:snp:32c0f178d0d8aced63ec190c1bcdf4f286efeb89`
  - com contexto: `swh:1:rev:34060a3040eb41b76d30f5290d466fb0accf1d4e;origin=https://github.com/JosiahPark/paper-lib-entire-catalog;visit=swh:1:snp:32c0f178d0d8aced63ec190c1bcdf4f286efeb89`

  É o espelho previsto na seção 11 ("Se o catálogo sumir"); a conferência continua sendo o SHA-256 do manifesto dos 120 arquivos (`sortear.py`). Este desvio não muda a população, o sorteio, a rodada nem a regra da fonte.

- **D2 (12/12/2026, depois do sorteio, decisão do autor registrada antes de qualquer leitura de kit da PAP-01; só acréscimo, nada acima mudou): `trechos_extra` de dependências fixadas.** A seção 6 fala das "definições do PaperLib que ele usa e que não estão na Mathlib". Alguns enunciados usam definições que não são do PaperLib nem da Mathlib, mas de outra biblioteca de que o PaperLib depende (por exemplo, TauCeti). A partir deste desvio, `trechos_extra` pode citar definições de **qualquer dependência fixada no `lake-manifest.json` do formal-papers no commit 91adefe**, no formato `<pacote>@<commit>:<arquivo>:<início>-<fim>`, com o commit igual ao `rev` do manifesto (o gerador confere), o link fixado no commit da dependência com as linhas e a licença lida do `LICENSE` da própria dependência (o gerador só aceita Apache-2.0; outra licença exige decisão nova). Valem as mesmas restrições dos trechos do PaperLib (sem prova, sem theorem/lemma/example/instance, sem cortar comentário). Pacotes no manifesto em 91adefe: TauCeti (d91980b), cslib-frontier (3edaa3e), cslib (22b3963), mathlib (fc4f59e), plausible, LeanSearchClient, importGraph, proofwidgets, aesop, Qq, batteries, Cli.
- **D3 (12/12/2026, mesma condição): `fonte_aberta` de A3 e A6.** O enunciado clássico transcrito de A3 (277 palavras) e de A6 (463 palavras) passa de ~150 palavras; pela seção 3, o kit dá só a referência e precisa de uma fonte que o leitor consiga abrir. Fontes abertas, testadas pelo autor em 12/12/2026 em janela anônima, sem login, abrindo para qualquer pessoa: A3 `https://doi.org/10.1016/0095-8956(73)90057-9` (arquivo aberto da Elsevier) e A6 `https://www.ams.org/journals/tran/1939-046-00/S0002-9947-1939-0000605-4` (AMS). É a mesma obra escolhida pela regra da fonte em cada item; a transcrição continua registrada no `montagem.yaml` e conferida pela auditoria cega do kit.
- **D4 (12/12/2026, mesma condição): texto do `REGRA-DA-FONTE.md` com `edicao`/`original` vazios.** O gerador escrevia "Edição: a do year. Original: (ver a afirmação)." quando esses campos estavam vazios, o que parece uma conferência que não houve. Passa a dizer que nenhuma edição foi registrada à parte (pela seção 5, passo 2, vale a do `year`, com o ano) e qual é o `original` que a afirmação usa (o mesmo cálculo da seção 8). Não muda regra nenhuma; muda o código do kit (por isso todas as auditorias de kit são feitas depois desta mudança).

- **D5 (13/12/2026, depois do sorteio, decisão do autor registrada antes de qualquer leitura de kit da PAP-01 e antes de qualquer leitura do miolo do livro; só acréscimo, nada acima mudou): prazo para obter o McCoy (A12).** A seção 5, passo 3, não fixa até quando se tenta obter uma obra. Para a primeira candidata do A12 (McCoy, *Rings and Ideals*, MAA 1948, `10.5948/9781614440086`), o autor pede cópia de capítulos por comutação bibliográfica (UNIFESP, do exemplar de 1948 do IME-USP), com os capítulos escolhidos às cegas por quem só viu o nome e o sumário/índice (`analises/PAP-01/montagem-registros/identificacao-cega-2026-12-13-rodada5.md#a12-mccoy-capitulos`). **Se a cópia não chegar até 31/12/2026 (fim do dia, horário de Brasília), o McCoy conta como não obtido** (`nao_obtida`, com as tentativas de `A12-tentativas-mccoy.md`), e passa-se à candidata seguinte, Michler e Villamayor 1973. Se o auditor cego do kit conseguir o McCoy depois, vale a regra: o pulo é anulado. Este desvio vale só para o A12 e não muda a população, o sorteio, a ordem das candidatas nem os passos 1, 2 e 4.

### D7 — Desvio consolidado: objeto congelado, janela fixa, decisão binária, custódia pelo leitor (15/12/2026, 15h00 em Brasília (18h00 UTC))

Registrado em 15/12/2026, 15h00 em Brasília (18h00 UTC), depois do sorteio e **antes de qualquer leitura ou voto**. **Substitui a proposta reprovada, não aplicada** (desvio D6 do branch `proposta/desvio-registradores`, último commit `68362799`, reprovado por GPT, Gemini e Sabiá na rodada 1 de `analises/DESVIO-2026-12-15-auditoria.md`; aquele texto nunca entrou na main e não vale em nada; o número D6 fica reservado a ele). O mesmo desvio, com o texto adaptado, é o desvio D4 da LTS-01. Escrito depois de um briefing adversarial de outra família (`analises/BRIEFING-2026-12-15-ameacas.md`) e respondendo ao `AMEACAS.md` (seção "Resposta ao AMEACAS.md", no fim). **Só vale depois de aprovado pela auditoria fixada em `analises/DESVIO-v2-auditoria.md`** (GPT, Gemini e Sabiá; todos aprovam → entra na main; algum reprova → não entra).

**Conferência de que não há voto, refeita na hora do registro:** em `entries/PAP-01.yaml`, A1, A3, A4, A6, A8, A9, A13 e A18 (afirmações já criadas; nenhuma com leitura); nenhuma lista `auditorias` com leitura, na entrada ou nas afirmações; `AUDITORES.md` não cita a PAP-01 nem a LTS-01; nenhuma pasta de entregas no repositório. A planilha do formulário não pode ser vista daqui: o autor confirmou na conversa da proposta reprovada (15/12/2026, ~9h30) que ela não tinha resposta da PAP-01 nem da LTS-01, e nenhum kit foi divulgado desde então (regra da rodada 1); a confirmação de novo, na data da abertura, entra no manifesto de (a).

**Só acréscimo:** nada acima muda de texto. O que segue vale por cima das seções citadas e do PROTOCOLO ("Leituras de fidelidade") onde disser o contrário.

| Muda | Seção afetada | Item |
|---|---|---|
| Material congelado por SHA-256 antes de abrir; nada muda durante a janela | 6; 11 | (a) |
| Coleta numa janela fixa de 30 dias; o prazo do item passa a ser o fim da janela (que tem de fechar até 30/06/2027) | 8 (prazo) | (b) |
| Decisão binária FIEL × NÃO FIEL, todas as válidas da janela, ≥3 válidas, ≥3/4, ≥2 plataformas no lado vencedor; senão inconclusivo | 8 (quórum); PROTOCOLO, "Leituras de fidelidade" | (c) |
| Subtipo de NÃO FIEL descritivo; `categoria_decidida` só com ≥3/4 dos NÃO FIEL num subtipo | 8 | (c) |
| Plataforma observada pelo domínio do link; família de modelo só declarada | 8 | (d) |
| Justificativa mínima objetiva, igual para todas as categorias; vácuo por direção | 7 (aplicação); 8 (confirma/refuta) | (e) |
| Conferência do colado preservando símbolos; uma mensagem da pessoa antes do Texto 2; link que esconda o colado = inválida | 8; AUDITAR 2, 3, 7, 8 | (f) |
| Uma entrega válida por pessoa por item; uma reentrada só por falha técnica comprovada, sem pergunta à pessoa | 8; AUDITAR 3, 5 | (g) |
| Custódia pelo leitor (cópia do Google), evidência salva no recebimento, registro geral de hashes, publicação no fechamento, 7 dias de contestação | 8; AUDITAR "Como uma entrega é registrada" | (h) |
| Contraexemplo posterior ao lado do resultado, sem reverter | 8 | (i) |
| Correções da proposta reprovada (ver (j)) | 5; 6; 7; 8 | (j) |
| Relatório item a item, sem taxa populacional; promessa pública exata | 9; 10 | (k) |
| Formato de resposta do Texto 1 (linhas de (e)); por isso mudam os códigos dos kits, que ficam fechados até a auditoria cega nova de cada um | 6 | (e); (k) |

| Não muda | Seção |
|---|---|
| Pergunta, fontes, licenças, população | 1–4 |
| Sorteio, amostra e reserva | 5 |
| O que o leitor lê na etapa 1 e na etapa 2 (salvo o formato de resposta e, na PAP-01, as âncoras de (j)) | 6 |
| Definições das categorias e a implicação estrutural (inclusive o exemplo de hipótese que torna o Lean vazio em MAIS FRACO, que (e) confirma) | 7 |
| Regras de leitura cega (memória, declarações), o autor e agentes operados por ele não votam | 8; PROTOCOLO |
| O que o resultado não diz (com o acréscimo de (k)) | 10 |
| Último dia possível para votos: 30/06/2027 | 8 |

| Suspenso | Seção | Por quê |
|---|---|---|
| Mandar o ponto de um refuta às leituras seguintes, na etapa 2 | 8 | revelaria conteúdo de voto durante a janela |
| Leitor substituto | 8 | todas as válidas da janela contam; não há vaga a repor |
| Máximo de 5 votos; "3 de 3 ou 4 de 5"; contestado por 5 sem 4 | 8; PROTOCOLO | substituídos por (c) |
| Intervalos de Clopper-Pearson e leitura da taxa | 9 | substituídos por (k) |
| Pergunta à pessoa (AUDITAR 5, combinação fora da tabela), conferência indireta (AUDITAR 7), recibo como substituto do colado visível (AUDITAR 8), "pode refazer" (AUDITAR 3) | AUDITAR | substituídos por (f) e (g) |

**O que passa a valer.**

a) **Objeto congelado.** Antes de abrir a janela, publica-se no repositório o manifesto `analises/PAP-01/janela/MANIFESTO.sha256`, com o SHA-256 de **todo o material de cada item**: o kit inteiro (textos a colar, arquivos colados, ROTEIRO/GUIDE, nas duas línguas quando houver), o Lean e as dependências citadas, as instruções do site, as perguntas finais, as perguntas do formulário (exportadas como texto) e as regras (este pré-registro, `AUDITAR.md`, `PROTOCOLO.md`, `AMEACAS.md` e os scripts que conferem: `scripts/conferir_colado.py`, `scripts/apuracao.py`, `scripts/validate.py`). O commit do manifesto tem uma execução do GitHub Actions criada antes da abertura (horário externo). **Nada muda durante a janela.** Se algo servido pelo site diferir do manifesto, as entregas feitas com o material diferente são inválidas ("material fora do manifesto"), o incidente é publicado e a janela não é prorrogada nem anulada.

b) **Janela fixa.** A data de abertura D é publicada no manifesto. A janela vai de D, 00:00:00 UTC (**inclusivo**), a D + 30 dias, 00:00:00 UTC (**exclusivo**): o último instante aceito é D + 29, 23:59:59 UTC. O relógio é o carimbo do Google Forms (o formulário fica no fuso UTC, declarado no manifesto). Indisponibilidade do formulário, do site ou de um assistente **não prorroga** a janela. A janela tem de fechar até 30/06/2027. **Uma janela por item:** o resultado dela é definitivo para este estudo, inclusive "inconclusivo".

c) **Decisão binária.** Contam **todas** as entregas válidas recebidas na janela, sem ordem de chegada e sem limite de número. Lado FIEL = FIEL e FIEL, COM RESSALVAS; lado NÃO FIEL = MAIS FRACO, MAIS FORTE e OUTRO PROBLEMA. Com N válidas e s votos num lado, esse lado vence se, e só se: **N ≥ 3**, **4·s ≥ 3·N** (fração ≥ 3/4, sem arredondamento) e há **≥ 2 plataformas observadas distintas** (de (d)) entre os votos desse lado. Senão o item é **inconclusivo**, com o primeiro motivo que se aplica nesta ordem: **poucos votos** (N < 3), **sem supermaioria** (nenhum lado com 4·s ≥ 3·N), **sem diversidade** (o lado com supermaioria tem uma plataforma só). FIEL decidido = afirmação confirmada (V2); NÃO FIEL decidido = afirmação refutada (não vira beco sem saída); inconclusivo = `sem_quorum` (poucos votos) ou `contestada` (os outros dois motivos), com o motivo registrado. O subtipo de NÃO FIEL é **descritivo**: os votos de subtipo são publicados lado a lado; `categoria_decidida` só existe quando NÃO FIEL vence e um subtipo tem ≥ 3/4 dos votos NÃO FIEL (4·c ≥ 3·n), senão `nao_fiel_sem_subtipo`.

   Sensibilidade (supondo a diversidade cumprida; o mesmo vale trocando os lados):

   | FIEL | NÃO FIEL | Resultado |
   |---:|---:|---|
   | 3 | 0 | FIEL |
   | 3 | 1 | FIEL (3/4) |
   | 3 | 2 | inconclusivo (3/5) |
   | 4 | 2 | inconclusivo (2/3) |
   | 6 | 2 | FIEL (3/4) |

   **Limitação declarada:** poucos votos coordenados podem **bloquear** uma decisão (dois votos impedem quatro concordantes) ou, com identidades múltiplas, **decidir** um item sem outros participantes (três contas em duas plataformas).

d) **Plataforma observada.** É o domínio do link entregue, por esta tabela fechada: `chatgpt.com` (e `chat.openai.com`) → ChatGPT; `gemini.google.com` (e `g.co/gemini/share`) → Gemini; `chat.maritaca.ai` → Sabiá; `grok.com` (e `x.com/i/grok/share`) → Grok; `claude.ai` → Claude. Link de outro domínio → inválida ("plataforma fora da lista"). A **família de modelo** (e a versão, quando a página mostra) é declarada pela pessoa e publicada, **sem efeito na decisão**: o domínio diz qual serviço compartilhou a conversa, não qual modelo respondeu.

e) **Justificativa simétrica mínima e objetiva.** Todo voto, de qualquer categoria, traz as duas linhas de direção e a linha de vácuo, no texto da resposta da etapa 1:
   `CLASSICAL ⇒ LEAN: <HOLDS | FAILS> — <argumento ou diferença>`
   `LEAN ⇒ CLASSICAL: <HOLDS | FAILS> — <argumento ou diferença>`
   `VACUOUS: NONE | LEAN | CLASSICAL | BOTH`
   Cada linha de direção vale se tem HOLDS ou FAILS, **ao menos um nome do Lean** e **ao menos um termo do original**, das listas publicadas no manifesto para o item (`nomes_lean`: identificadores do enunciado e das definições coladas; `termos_original`: palavras de 4 letras ou mais do enunciado original, sem palavras gramaticais). A mesma exigência vale para todas as categorias. O par HOLDS/FAILS tem de bater com o veredito: FIEL = HOLDS, HOLDS; MAIS FRACO = HOLDS, FAILS; MAIS FORTE = FAILS, HOLDS; OUTRO PROBLEMA = FAILS, FAILS. A conferência é feita por `scripts/apuracao.py`; ela confere forma, não mérito. **Ninguém anula voto por achar a matemática errada.**
   **Vácuo, por direção.** A implicação estrutural **independe de os enunciados serem verdadeiros ou falsos** (não se usa "ou porque um deles é falso"). Uma direção A ⇒ B é anulada (conta como FAILS) só quando o **antecedente** A é vazio (hipóteses que nunca se satisfazem); quando só o consequente é vazio, a direção vale normalmente. Daí: só o Lean vazio → MAIS FRACO; só o enunciado clássico vazio → MAIS FORTE; os dois → OUTRO PROBLEMA. A linha de vácuo tem de bater com isso (LEAN → MAIS FRACO; CLASSICAL → MAIS FORTE; BOTH/AMBOS → OUTRO PROBLEMA; NONE/NENHUM → qualquer). A marca é registrada por voto (`vacuo`) e relatada; a seção 8 diz que `trivial` "pode ser anotado, mas não é relatado"; continua assim para a pergunta descritiva, e a marca de vácuo de (e) é outro campo, obrigatório e relatado.

f) **Conferência do colado.** Por `scripts/conferir_colado.py`, sobre a transcrição da página salva em (h): a **primeira** mensagem da pessoa é igual ao texto do kit ("Copiar tudo"), **preservando todos os símbolos e a pontuação**; a normalização mexe só em espaços e quebras de linha (sequências viram um espaço), aspas tipográficas (viram retas) e markdown (aceita-se também o texto do kit como o markdown dele seria exibido: cercas de código, `#` de título, `**`, `*`/`_` de ênfase e crases em pares; nunca um símbolo solto). No kit com PDF, a única coisa a mais é o anexo do PDF. Há **exatamente uma** mensagem da pessoa antes do Texto 2, e a segunda mensagem da pessoa é o Texto 2 do kit, conferido do mesmo jeito; o voto é a resposta do assistente à primeira mensagem. Link que esconda o colado (anexo oculto, "arquivos ocultos ao compartilhar") torna a entrega **inválida, em qualquer plataforma**. A regra não cita nenhuma plataforma; o aviso prático (hoje, sobre o Claude) fica no site.

g) **Uma entrega válida por pessoa por item.** Pessoa = conta Google verificada pelo formulário (o e-mail nunca é publicado; publica-se o SHA-256 dele com um sal do manifesto). Entre as entregas da mesma pessoa no mesmo item, em qualquer língua, vale a **primeira**; as seguintes são inválidas ("duplicata"). **Reentrada:** no máximo uma, e só quando a primeira é inválida por **falha técnica comprovada pela própria regra** — colado oculto (f) ou `SOURCE PDF MISSING` na resposta — **e** o link da primeira não mostra o Texto 2 (a pessoa não viu a etapa 2). É mecânico, **sem pergunta à pessoa**; isso substitui, para este estudo, o item 3 ("pode refazer") e a pergunta do item 5 do AUDITAR. A mesma conversa (mesmo link ou mesma transcrição) entregue duas vezes, por qualquer pessoa, vale só na primeira. Denúncia de duplicata feita por terceiro só muda algo com evidência que qualquer um possa conferir; sem isso, é registrada e não muda nada.

h) **Custódia pelo próprio leitor.** O projeto **não tem uma terceira pessoa disponível** para ser conferente independente, e isso é declarado. Por isso:
   1. o formulário envia **automaticamente** ao participante a cópia da resposta, com o horário do Google ("enviar cópia das respostas: sempre");
   2. no recebimento, quem registra salva a página do link (HTML) e publica depois o SHA-256 dela, porque o link pode mudar ou sumir; a conferência de (f) roda sobre essa cópia;
   3. **durante a janela, nenhum placar**: só um registro geral de hashes (`analises/PAP-01/janela/RECEBIMENTOS.tsv`), sem identificar o item, atualizado em até 72 h; cada linha é o SHA-256 da serialização da entrega (linha do formulário em JSON canônico + SHA-256 da página salva + um sal aleatório de 32 bytes gerado no recebimento, revelado no fechamento);
   4. **no fechamento**: publica-se tudo — válidas e inválidas, com o motivo, as transcrições, os sais e as páginas salvas; nome e link só com consentimento (senão, ocultados, ficando o hash), e-mail nunca; o resultado sai **provisório**, com **7 dias de contestação**;
   5. **contestação**: qualquer leitor pode provar uma omissão ou uma alteração com a cópia do Google. Regra de decisão, escrita antes: e-mail original com assinatura DKIM válida do Google e horário **dentro da janela** → **a entrega entra** e é apurada pelas mesmas regras (sobre o link como estiver na contestação, se a página não foi salva); fora da janela ou sem DKIM válido → não entra. Cada contestação e a decisão ficam publicadas. Depois dos 7 dias, o resultado vira definitivo.
   **Limitação declarada:** sobra confiança no registrador: a omissão de quem não guardou a cópia do Google não é detectável, e quem registra conhece os votos durante a janela. Se um dia houver um conferente independente, a dupla custódia entra por um desvio próprio.

i) **Contraexemplo posterior.** O resultado da votação fica como histórico. Uma refutação matemática demonstrada depois (com argumento que qualquer um confere, ou Lean compilado) é registrada **ao lado**, como aditivo datado, **sem reverter** o resultado. Vale o mesmo para uma ambiguidade achada depois do resultado.

j) **Correções da proposta reprovada.**
  1. A regra de vácuo de (e) substitui a da proposta reprovada; "ou porque um deles é falso" não existe aqui (GPT B10; Gemini 1).
  2. A decisão de (c) substitui o quórum por categoria (GPT B11; Gemini 2) e a ordem de chegada (GPT B5; Gemini 3).
  3. **Exigência de revisão não Claude**, com efeito definido: a classificação do item 6 e a aplicação da regra da fonte só valem com parecer **favorável** de ao menos uma família não Claude, registrado inteiro com o material revisado identificado por SHA-256; todas as tentativas de parecer são registradas, inclusive as desfavoráveis (GPT B15).
  4. **Falhas (a)–(e) da seção 5 → desfechos, com precedência (GPT B13).** Cada um dos 10 sorteados originais termina em exatamente um desfecho, o primeiro que se aplica nesta ordem: (a) declaração inexistente no commit 91adefe → **item sem objeto**; (b) `#print axioms` com axioma extra → **falha formal (axioma)**; (c) nenhuma fonte dá enunciado identificável → **fonte sem enunciado identificável**; **fonte ambígua** (item 6 abaixo); (d) enunciado que não pode ser dado ao leitor e (e) obra que a auditoria cega do kit não consegue → **fonte inacessível**; senão, o desfecho da votação de (c) do desvio (FIEL, NÃO FIEL ou inconclusivo). Problema formal nunca é relatado como problema de acesso. A classificação dos 10 originais é refeita com esta precedência antes da abertura, junto com o item 6, e publicada. Os substitutos (posição 11 em diante) são relatados à parte, item a item.
  5. **Âncoras do PDF (A3 e A6; GPT B8; Sabiá R2).** Nos kits em que a pessoa anexa o PDF da obra, cada âncora é dada só por página impressa e posição (por exemplo "p. 138, início do 2º parágrafo"), **sem mostrar nenhuma palavra do trecho**; a IA copia as **20 primeiras palavras** a partir dali. O manifesto de (a) traz o SHA-256 dessas 20 palavras normalizadas (minúsculas, espaços simples, NFC), conferido contra o PDF cujo SHA-256 já está registrado. Três âncoras por kit, em páginas diferentes quando possível. Limitação declarada: as âncoras mostram que a IA leu aquelas páginas, não que o PDF inteiro é o fixado.
  6. **fonte ambígua, só antes da abertura.** Todos os itens do estudo são classificados **de uma vez**, antes do manifesto de (a), por revisão não Claude (item 3), com o critério escrito: ambígua = dois enunciados que a regra da fonte ou de identificação não separa. Item ambíguo é lido e publicado, e relatado como ambíguo. Depois do manifesto, nada mais é declarado ambíguo; um achado posterior vai por (i).
  7. **Espelho e remissões.** Este desvio e o desvio D4 da LTS-01 dizem o mesmo, adaptado; a seção "Uso de IA e conflitos" citada pela proposta reprovada não existe na main; a regra de revisão não Claude fica no próprio item 6 e na seção nova do PROTOCOLO ("Ameaças e briefing adversarial").

k) **Relatório e promessa.** O relatório diz o que as leituras acharam **em cada item**: os 10 originais, cada um com o desfecho do item 4 de (j), e os substitutos à parte, com os votos por lado e por subtipo, as plataformas, as famílias declaradas, as marcas de vácuo, as justificativas e as inválidas com o motivo. Pode contar quantos itens ficaram em cada desfecho, mas **não estima taxa na população** nem dá intervalo de confiança (a seção 9 fica suspensa). A promessa pública do Faros, no README, no site e no PROTOCOLO, passa a ser exatamente: "Qualquer interessado pode refazer a apuração das entregas publicadas, e existem mecanismos para detectar e contestar omissões ou alterações. A independência dos leitores, a unicidade das pessoas, a cegueira efetiva e a correção matemática do resultado não são garantidas."

**Kits.** O formato de resposta de (e) muda o Texto 1 e, com ele, o código de todos os kits do estudo. Os kits ficam fechados ("Kit em preparação") até serem gerados de novo pelo modelo novo e aprovados por auditoria cega nova; só então entram no manifesto de (a). Textos em inglês.

**Resposta ao AMEACAS.md.** Os ataques R01–R11, A01–A10, LC01–LC05, MC01–MC05, IA01–IA07 e CE01–CE06 do `AMEACAS.md` (versão 1) se aplicam a este estudo; para cada um, a coluna "fechado por" ou "mitigado por" aponta o item deste desvio que o trata, e a coluna "limitação declarada" é parte deste desvio. Os que ficam só como limitação: R07, A01, LC02, LC03, LC04, MC01, MC04, IA01, IA02, IA06, e a parte residual de R01, R02, R08, A04, A08, IA04, IA05, CE04 e CE06.
