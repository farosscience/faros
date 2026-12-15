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

### D8 — Leituras abertas + registro de divergências (15/12/2026, 19h50 em Brasília (22h50 UTC))

Registrado em 15/12/2026, 19h50 em Brasília (22h50 UTC), depois do sorteio e **antes de qualquer leitura**, no branch `proposta/leituras-abertas`. Só vale depois da auditoria única (`analises/LEITURAS-ABERTAS-auditoria.md`) e da entrada na main. **O mesmo texto está na LTS-01 (desvio D5), adaptado ao material de cada estudo.**

**Propostas reprovadas, citadas e não aplicadas.** Os números D6 e D7 desta seção ficaram com duas propostas de votação que nunca entraram na main e não valem em nada: o D6 (branch `proposta/desvio-registradores`, último commit `68362799`; na LTS-01, D3), reprovado na rodada 1 (`analises/DESVIO-2026-12-15-auditoria.md`), e o D7 (branch `proposta/desvio-v2`, commit auditado `0050bfe`; na LTS-01, D4), reprovado na rodada 2 (`analises/DESVIO-v2-auditoria.md`, "Rodada 2: reprovada"). Pelo limite de duas rodadas fixado pelo autor, a votação com veredito foi abandonada neste estudo. Este desvio usa o próximo número livre. A direção dele saiu do debate registrado em `analises/DEBATE-2026-12-15-gpt.md` (só registro, não regra); as 12 exigências do GPT listadas lá são o que a auditoria única confere.

**Conferência de que não há leitura, refeita na hora do registro (15/12/2026, ~19h45 em Brasília):** em `entries/PAP-01.yaml`, as afirmações A1, A3, A4, A6, A8, A9, A13 e A18 existem, todas em V0, `registrada`, com `auditorias: []`; a lista `auditorias` da entrada está vazia; `AUDITORES.md` não cita a PAP-01 nem a LTS-01; não há pasta de entregas no repositório. A planilha do formulário não pode ser vista daqui: o autor confirmou, na conversa da proposta reprovada (15/12/2026, ~9h30), que ela não tinha resposta da PAP-01 nem da LTS-01, e nenhum kit foi divulgado desde então; a confirmação de novo, na data da abertura, entra no manifesto de (2).

**Só acréscimo:** nada acima muda de texto. O que segue vale por cima das seções citadas e do PROTOCOLO ("Leituras de fidelidade") onde disser o contrário.

#### (1) Objetivo e o que fica suspenso

- **Objetivo exploratório declarado.** A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam. Não se estima mais a taxa de erro do rótulo `exactMatch` (seção 1, segundo parágrafo, fica suspenso como objetivo).
- **Sem veredito coletivo e sem contagem que decida.** Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item. O site e os relatórios não mostram percentual de aprovação, placar, selo nem hierarquia entre leitores.
- **A ausência de divergência nunca autoriza declarar fidelidade.** Um item sem divergência proposta, ou com todas as propostas rejeitadas, fica descrito assim ("nenhuma divergência confirmada entre as propostas recebidas"), e nunca como fiel.
- **Suspensos neste estudo:** votos, quórum e prazo de votos (seção 8), níveis V1 e V2 (as afirmações ficam em V0), a taxa populacional e os intervalos (seção 9), o leitor substituto e o envio do ponto de um refuta às leituras seguintes (seção 8). A seção 10 continua valendo e ganha (10) abaixo.
- **Não muda:** pergunta de fundo (o que o Lean diz em relação ao teorema clássico), fontes, licenças, população, sorteio, amostra, reserva, regra da fonte, montagem e auditoria cega dos kits (seções 1–6, menos o formato de resposta); as definições das categorias (seção 7), que passam a servir de vocabulário para descrever uma divergência, sem decidir o item.

#### (2) Leituras abertas

- **Janela fixa**, em UTC, com início inclusivo e fim exclusivo: de **19/01/2027, 15h00 UTC** (inclusive) a **09/02/2027, 15h00 UTC** (exclusive), 21 dias. Se o manifesto abaixo não estiver publicado até 16/01/2027, 15h00 UTC, ou se a avaliação de (7) mudar de data, todas as datas deste desvio andam juntas o mesmo número de semanas inteiras; cada adiamento é registrado com o motivo, e nenhum material muda por causa dele.
- **Material congelado.** Pelo menos 72 h antes do início, um manifesto é publicado (commit na main com execução do GitHub Actions, cujo horário de criação o GitHub registra): o SHA-256 de cada arquivo dos kits dos itens do piloto (os gerados pelo workflow, (7)), do texto de cada página de kit do site, do convite de (8) e de uma exportação das configurações do formulário de entrega (coleta de e-mail, edição depois do envio desligada, cópia ao respondente, perguntas). Nada disso muda durante a janela. Uma troca acidental fica registrada como incidente, com a hora, e as entregas feitas com o material trocado recebem a marca `texto_diferente_do_kit`; a janela não é prorrogada.
- **Quem lê:** qualquer pessoa, com a IA que quiser, em quantos dos itens do piloto quiser. A pessoa entrega o **link da conversa compartilhada** pelo formulário e, se quiser, um PDF ou print da conversa. O autor e agentes operados por ele não leem; ensaios do autor (por exemplo o teste de colagem de (7)) são publicados à parte, como ensaios, e não entram no registro nem na fila.
- **Registro de recebimentos durante a janela, sem conteúdo.** Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver). A linha não diz o item, a plataforma, o leitor nem o que a leitura achou. O total de entregas da janela fica visível; o total por item não.
- **Publicação no fechamento, com consentimento.** Em até 7 dias depois do fim da janela, publica-se tudo o que foi recebido: links, evidências salvas, PDFs e prints, com o SHA-256 que já estava no registro. O nome do leitor aparece só se ele autorizou no formulário; senão, um pseudônimo (`L-001`, `L-002`…, na ordem do registro); **o e-mail nunca é publicado**. Quem retirar o consentimento de publicação antes do fechamento continua no registro de recebimentos, com a marca `sem_consentimento_de_publicacao`, e o conteúdo não é publicado; as propostas dessa entrega não podem ser conferidas por ninguém de fora e por isso não entram na fila de (4).
- **Nada é descartado; problemas viram marcas.** Toda entrega fica no registro e na publicação, com as marcas que couberem, de uma lista fixa: `colado_nao_visivel` (o link não mostra o texto colado), `texto_diferente_do_kit` (o colado não é o texto do manifesto), `busca_web_visivel` (o link mostra busca na web ou página aberta antes da resposta), `viu_texto2_antes` (o leitor declarou ter visto o Text 2 do item antes), `memoria_ou_projeto` (o leitor declarou memória ligada com conversa anterior sobre o Faros, ou conversa dentro de um Projeto com instruções sobre o Faros), `link_nao_abre`, `fora_da_janela`, `entrega_repetida` (mesmo link ou mesma conversa já entregue), `plataforma_nao_identificada`, `sem_consentimento_de_publicacao`. Marca é descrição, não punição: uma entrega marcada continua publicada e as divergências dela continuam elegíveis por (3), porque uma divergência vale pelo que se consegue conferir nela, e não por quem a apontou. Só a marca `fora_da_janela` tira as propostas da fila (elas ficam publicadas como "Proposta — não investigada").
- **Limites de completude, declarados.** O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão. Conversas que o leitor gerou e não entregou não são observáveis. Uma pessoa com várias contas pode entregar várias leituras. Instruções privadas (memória, configurações da conta) e respostas regeneradas podem não aparecer no link.

#### (3) Registro de divergências

- **Unidade:** a **proposta de divergência**, isto é, cada item do bloco `DIVERGENCES` da resposta da etapa 1 (formato do Text 1, FASE B), ou um apontamento equivalente que o leitor escreva na entrega. Toda proposta é **preservada como enviada**, com o texto literal, o link da entrega e o pseudônimo ou nome; nada é reescrito, fundido ou cortado no registro.
- **"Localizável", critério público e conferível por script:** a proposta cita (i) um trecho literal do enunciado clássico, tal como está no kit (nos kits longos, que só dão a referência, a transcrição registrada no `montagem.yaml`, conferida pela auditoria cega do kit contra a obra; D3), e (ii) quando houver, um trecho literal do Lean, tal como está no kit; e diz em uma frase o que muda. Os trechos são conferidos por comparação de texto (espaços e quebras de linha normalizados; símbolos preservados) contra os arquivos do kit no manifesto. Uma hipótese ou condição que o clássico tem e o Lean não tem é marcada **"sem correspondente formal"** no lugar do trecho do Lean; o trecho do clássico continua obrigatório. **Elegível para a fila** = localizável, entregue dentro da janela e com consentimento de publicação. A resposta "NO DIVERGENCE FOUND" é registrada como tal e não é proposta.
- **Agrupamentos publicados à parte.** Duas propostas podem apontar a mesma divergência por trechos diferentes, e propostas diferentes podem citar os mesmos trechos. Por isso o agrupamento não é mecânico: o Faros publica um arquivo de agrupamentos separado do registro, em que cada grupo lista as propostas que junta e traz a justificativa; uma proposta sozinha é um grupo de uma. Qualquer pessoa pode contestar um agrupamento (issue ou formulário); a contestação e a resposta ficam publicadas, e a proposta original nunca deixa de existir no registro.

#### (4) Fila e capacidade

- **Fila congelada antes da aleatoriedade.** Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions. A ordem sai da rodada **6917726** do drand (cadeia padrão da League of Entropy, `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`, 18/02/2027, 15h00 UTC; se as datas andarem por (2), a rodada anda junto, 20.160 rodadas por semana), com a assinatura BLS verificada no Actions como no sorteio (seção 5). Cada grupo recebe a ordem SHA-256(`randomness` + id do grupo); a fila é a ordem crescente. Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair.
- **Capacidade fixa:** investigam-se **exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5**. Orçamento por investigação, fixado agora: **4 horas de trabalho registradas e 21 dias corridos** a partir do início, que é no máximo 7 dias depois da rodada. Esgotado o orçamento sem conclusão, o resultado é **inconclusiva**, que é resultado legítimo e publicado como os outros.
- **Não investigadas ficam públicas** como **"Proposta — não investigada"**, com o texto como enviado. Qualquer pessoa de fora pode investigá-las pelo mesmo processo de (5) e (6) e publicar o resultado; o Faros registra essa investigação com a autoria dela.
- **Risco de inflar a fila, declarado.** O drand garante que a ordem é aleatória, não que a população da fila é íntegra: quem produzir muitas propostas distintas (por exemplo com várias contas, ou pedindo à IA divergências artificiais) aumenta a chance de ter uma investigada. O agrupamento reduz o efeito de propostas repetidas, não o de propostas diferentes; o risco fica como limitação.

#### (5) Estados de cada divergência (dimensões separadas)

| Dimensão | Valores | Regra |
|---|---|---|
| estado | não investigada / em investigação / concluída | concluída só com justificativa estruturada e revisão adversarial publicadas (6) |
| resultado | confirmada / rejeitada / inconclusiva | só existe quando o estado é concluída |
| força | argumentada / formalmente demonstrada | só para confirmada ou rejeitada; "formalmente demonstrada" exige prova reproduzível (Lean, com o commit e a versão), **com as premissas interpretativas declaradas** (por exemplo, como cada termo do clássico foi formalizado na prova da divergência) |
| contestação | nenhuma / contestada | pode coexistir com qualquer estado; cada contestação fica publicada com o link |

Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas. Um item com uma divergência confirmada é descrito como "divergência confirmada (força X) entre o enunciado clássico e o Lean", com a categoria da seção 7 quando ela couber, sem virar "não fiel" por voto.

#### (6) Autoridade editorial, declarada como limitação, com três controles

Quem atribui estado, resultado e força é o Faros (o autor, L. Z. C., com Claude). Isso é autoridade editorial, e fica declarado como limitação do piloto: não há terceiro revisor institucional independente. Três controles:

1. **Justificativa estruturada obrigatória** para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas.
2. **Revisão adversarial por outro modelo** (de família diferente de Claude) **em conversa nova**, sem memória nem histórico do debate, iniciada pelo autor a cada investigação, **em duas etapas**: primeiro, o enunciado clássico, o Lean e a divergência proposta, **sem a conclusão do Faros**, pedindo análise independente (contraexemplos, ambiguidades, erros de interpretação); depois, a investigação do Faros, pedindo crítica adversarial do argumento. As duas etapas são publicadas integralmente, com o modelo, a data e as instruções usadas. Se a segunda etapa contradisser a primeira, a mudança tem de ser justificada, e a justificativa é publicada. A revisão por outra IA é controle de qualidade, não revisão independente institucional.
3. **Reabertura permanente com histórico.** Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo, com o mesmo orçamento de (4); o histórico de estados, com datas e justificativas, nunca é apagado. Reaberturas não consomem as 5 vagas.

#### (7) Escolha dos 3 itens do piloto

- **Ordem:** intercalar começando pela PAP-01: 1º item = PAP-01, 2º = LTS-01, 3º = PAP-01. Dentro de cada estudo, na ordem do próprio sorteio (aqui, a posição no `sorteio.txt` dos itens ativos: A1, A3, A4, A6, A8, A9, A12, A13, A17, A18), vale o primeiro item cujo kit cumpre **todos** os critérios de "pronto" e que ainda não foi escolhido.
- **Critérios de "pronto" (lista fixa):** (P1) **kit gerado pelo workflow** do estudo (`pap01-kits.yml`) numa execução na main a partir do **commit X**, o primeiro commit da main que traz o kit-modelo de leituras abertas (Text 1 sem voto); se o kit-modelo mudar depois, X passa a ser o commit da mudança e os kits são regerados; os arquivos do kit batem com o `SHA256SUMS` dessa execução; (P2) **auditoria cega aprovada** do kit gerado em X (relatório com a linha exata `VEREDITO: aprovado`, como na porta atual do gerador); (P3) **recibo conferido**: os valores de `python scripts/gerar_site.py --recibo <kit>` batem com o texto do kit gerado em X, conferência registrada; (P4) **teste de colagem visível em ≥2 plataformas**: o texto de "Copiar tudo" do kit, colado numa conversa nova em pelo menos duas plataformas de fornecedores diferentes, com link compartilhado em que o colado aparece inteiro; links publicados como ensaio do autor.
- **Data da avaliação, fixada agora:** **12/01/2027, 15h00 UTC**, ou, se a auditoria única não tiver aprovado este desvio até lá, o 7º dia depois do commit da aprovação na main, às 15h00 UTC (e então as datas de (2) e (4) andam por semanas inteiras, como lá). Avalia-se o estado registrado no repositório naquela hora; o que ficar pronto depois não entra no piloto. Se um estudo não tiver item pronto, a vaga dele passa ao próximo item pronto do outro estudo, na ordem do outro estudo, e isso é declarado; se houver menos de 3 itens prontos, o piloto abre com os que houver; com nenhum, não abre, e a avaliação se repete 14 dias depois, no máximo três vezes.
- **Viés declarado:** a preparação dos kits ainda pode pesar (um kit mais difícil de montar fica pronto depois). A ordem do sorteio e a lista fixa reduzem a escolha, não a eliminam.

#### (8) Recrutamento documentado

- **Amostra de conveniência, autosselecionada, declarada.** Os leitores não representam nenhuma população.
- **Cotas por competência declarada pelo leitor no formulário**, como meta inicial, não como condição: familiarizados com Lean 3; estudantes ou pesquisadores de matemática 3; programação ou lógica 2; interessados em IA sem especialização formal 2. A competência é autodeclarada e o relatório diz quantas leituras vieram de cada grupo.
- **O mesmo convite para todos**, publicado no manifesto antes da janela, sem sugerir resultado, sem mencionar suspeita sobre nenhum item e sem dizer o que outras leituras acharam. Texto: *"O Faros está abrindo leituras de três enunciados matemáticos formalizados em Lean. Em cada um, você cola um texto pronto na IA que preferir, ela compara o enunciado em Lean com o enunciado original e aponta, se encontrar, diferenças com o trecho exato. Não há voto nem resposta certa esperada: toda leitura é publicada, com o seu nome só se você autorizar. Janela: de [início] a [fim] (UTC). Página: [link]."*
- **Canais registrados:** cada lugar onde o convite foi postado ou enviado (rede, grupo, lista, pessoa convidada diretamente, sem dado pessoal de quem não autorizou), com a data, fica numa lista pública; vínculos declarados pelos leitores (por exemplo, conhecer o autor) ficam na publicação de (2).

#### (9) Métricas do piloto

Pré-registradas na FAR-01 (`analises/FAR-01/PREREGISTRO.md`, adendo de 15/12/2026): taxa de conclusão, tempo por leitura, propostas localizáveis, custo de investigação e críticas convincentes que se revelam erradas, com as definições de lá. São descritivas e não decidem nada sobre os itens.

#### (10) Promessa pública (e só isso)

"O Faros publica todas as leituras recebidas na janela, com o consentimento dos leitores, e um registro das divergências apontadas, com o estado de cada uma, a fundamentação e as revisões. Não declara nenhum enunciado fiel, não estima taxa de erro e não garante a independência dos leitores, a unicidade das pessoas, a completude do que foi recebido nem a correção das conclusões editoriais, que podem ser contestadas e reabertas."

Qualquer afirmação pública sobre este estudo que a auditoria única apontar como insustentável sai do texto antes da abertura. **O prazo não prevalece sobre a honestidade:** se para cumprir uma data for preciso afirmar mais do que as evidências sustentam, a data muda.

O que o resultado não diz, além da seção 10: nada sobre a taxa de erro do rótulo `exactMatch`; nada sobre itens fora dos 3 do piloto; uma divergência confirmada diz respeito ao enunciado e à fonte escolhidos pela regra da fonte, não ao PaperLib em geral; "nenhuma divergência confirmada" não quer dizer fiel.

Ameaças: `AMEACAS.md`, acréscimo de 15/12/2026, ~19h50 ("Leituras abertas").
