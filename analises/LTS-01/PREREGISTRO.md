# LTS-01: pré-registro v0.3

**Estado:** escrito em 07/12/2026, antes de qualquer sorteio. Nenhum enunciado (formal ou original) de problema da população foi aberto para escrever este texto. A v0.1 foi reprovada por uma auditoria cega de desenho; a v0.2 foi aprovada com ressalvas por uma segunda; a v0.3 aplica essas ressalvas (AUDITORIA-desenho.md). Nenhuma das três mudou a população depois da v0.2. O sorteio só pode rodar quando as condições da seção 11 estiverem cumpridas.

O estudo será publicado seja qual for o resultado, inclusive os itens que ficarem sem leitura.

## 1. Pergunta

Numa amostra sorteada dos problemas que o Left to Solve (lefttosolve.com, repositório lefttosolve2/open-math-agents) conta como "open problems solved (statement checked)", restrita por critério escrito a conjecturas da OEIS com enunciado curto, em quantos o enunciado em Lean diz o que a conjectura original da OEIS pedia? Como perguntas secundárias e descritivas: em quantos o resultado já estava resolvido antes, e em quantos ele é trivial?

O Lean garante que a prova vale para o enunciado formal, não que o enunciado formal é o problema. É a pergunta das leituras da A5 e da A6 da TETO-01, aplicada a um projeto de fora.

## 2. O que foi lido (fontes primárias, commit fixado)

Repositório lefttosolve2/open-math-agents, commit `b4fa88609e4964ef0a5aeeb5a498ae13f400e347` (07/12/2026, 19h44 UTC). Lidos por inteiro: README.md, CONTRIBUTING.md, CONTRIBUTING_AGENTS.md, VERIFY.md, NOTICE, LICENSE, lib/outcome.ts. Lidos por trecho: components/Totaliser.tsx, lib/writeups.ts, app/p/[id]/page.tsx. Dos arquivos de dados foram lidos só a estrutura (nomes de campos), contagens, datas e tamanhos; nenhum texto de enunciado, nota ou evidência de revisão.

- **O rótulo "statement checked" vem de `content/open_review.json`, campo `confirmed`.** Em lib/outcome.ts, um problema aberto com prova aceita conta como "open problem solved" só se o id estiver em `confirmed`; até lá fica "pending". `flagged` quer dizer que o enunciado formal não diz o que o problema diz, ou é vazio ou trivial ("mis-stated, vacuous or trivial"); `known`, que o resultado já estava na literatura. Uma decisão do mantenedor em `confirmed` vence as da votação da comunidade (`content/community_review.json`).
- **`statements/` não marca estado:** guarda os enunciados em Lean escritos no próprio projeto (`statements/<id>.lean`; 40.338 arquivos no commit). O README diz que cada um é revisto por uma pessoa antes do merge. Não diz quantos revisores nem como a fidelidade é conferida.
- **`data/status_overrides.json` também não marca:** registra problemas resolvidos (`solved`, 21) ou com solução só anunciada (`claimed`, 113), mais 2 `open`; revisto em 28/11/2026.
- No commit fixado, `confirmed` tem 3.099 ids (datas de 27/11 a 05/12/2026), `flagged` 2.167 e `known` 4.569, sem sobreposição. 3.067 entradas de `confirmed` têm o campo `routine`, verdadeiro em 2.472. Pelo código da página do problema (app/p/[id]/page.tsx), `routine` quer dizer "a finite check, an identity or a short argument". As entradas não registram quem revisou.
- CONTRIBUTING.md diz que toda prova aceita de problema aberto recebe duas revisões independentes (fidelidade e ineditismo) antes de ser listada como nova. VERIFY.md lista as armadilhas que eles procuram (erro de impressão na fonte, caso degenerado, precedência de `→`/`↔`, sequência definida pela própria fórmula, gêmeo de problema já resolvido).
- Os enunciados importados vêm de google-deepmind/formal-conjectures no commit `9097e2f90e66d2f6244209cb1c07f7120d17ec53` (`meta.upstreamCommit` de data/catalog.json).

## 3. Licenças

- open-math-agents (NOTICE): código e arquivos Lean (inclusive `statements/`) sob Apache-2.0; textos e metadados vindos da OEIS, do MathOverflow e do Math.SE, em `data/` e `content/`, sob CC BY-SA 4.0; enunciados importados do formal-conjectures sob Apache-2.0 ("Copyright The Formal Conjectures Authors").
- google-deepmind/formal-conjectures (README, seção Licensing): software sob Apache-2.0, demais materiais sob CC BY 4.0; o que vem da OEIS, do MathOverflow e da Wikipedia sob CC BY-SA 4.0.
- **Consequência para o kit:** os `.lean` sorteados podem ser copiados, numa pasta à parte, sob Apache-2.0, com o NOTICE e a autoria; não ficam sob a CC BY 4.0 dos documentos do Faros. O texto da OEIS não é copiado (CC BY-SA 4.0): o kit cita cada problema pelo id do Left to Solve, pelo número A da OEIS e pelo link.

## 4. População

Definida só por metadados, no commit fixado, nesta ordem:

1. ids em `confirmed` de `content/open_review.json` que não estão em `flagged` nem em `known` do mesmo arquivo;
2. fonte OEIS, pelo id: começa com `oeis-` ou `OeisA` (2.734 ids);
3. ids que não são variantes (sem `.variants.` no id; sai 1);
4. enunciado em Lean presente nos metadados (campo `lean` de `data/statements.json`, ou de `data/catalog.json` para os importados do formal-conjectures) com **no máximo 600 caracteres** (caracteres Unicode, como o Python conta). O teto vale para o campo de metadados, não para o arquivo que será lido.

Resultado: **2.345 problemas** (2.331 `oeis-` e 14 `OeisA`). SHA-256 da lista ordenada de ids (um por linha, sem quebra de linha final): `cdcde5c77c902119aff7a4932adb4a68679b67b863cb98b8ae423ef65280639a`. SHA-256 dos arquivos usados: em sortear.py.

Por que este critério: a OEIS é 88% de `confirmed`, e suas conjecturas costumam falar de uma sequência de inteiros, legível com ajuda de um assistente sem formação de pesquisa. O teto de 600 caracteres (entre os 2.405 OEIS com `lean`, mediana cerca de 230 e percentil 90 cerca de 440; na população, 223 e 420) tira enunciados longos, que exigem mais definições. Área não entra como filtro separado: a fonte já restringe a sequências de inteiros.

**Exclusões e desequilíbrios declarados:**
- 329 ids OEIS confirmados têm `statements/<id>.lean`, mas não aparecem em `data/statements.json` nem em `data/catalog.json` no commit fixado. Ficam fora por não terem o enunciado nos metadados; 319 deles têm `routine: true`.
- Por isso **o lote confirmado em 05/12/2026 fica sub-representado**: só 169 dos confirmados OEIS dessa data estão na população, contra mais de 90% dos de 28/11. Na população: 2.156 de 28/11, 169 de 05/12, 20 de 27/11.
- 59 ids passam de 600 caracteres; 1 é variante.
- Os 365 confirmados que não são da OEIS (MathOverflow, arXiv, Math.SE, Erdős e outros).

Na população, `routine` é verdadeiro em 1.944 (83%), falso em 381 e ausente em 20. Pela classificação deles, a população é quase toda de resultados de rotina. Isso é dito antes do sorteio para que ninguém leia "trivial" na amostra como achado novo.

## 5. Sorteio

- Script: `analises/LTS-01/sortear.py`, só biblioteca padrão, sem o módulo `random`, SHA-256 `6deac09f00358befc98452c488a5170ff3aceb4bd8c29745760954a7d55a1976` (não muda depois deste pré-registro). `contar` imprime tamanho e hash da população; `sortear` imprime os 10 primeiros ids na ordem do sorteio e mais 40 de reserva (se a reserva acabar, segue-se a mesma ordem além do 50º). Nenhum modo imprime enunciado.
- Semente publicada agora: `1608ed72a2db2c8fccb1275ea2ed9239`.
- Aleatoriedade externa, desconhecida em 07/12/2026: o valor `randomness` da rodada **6727646** do drand, cadeia padrão da League of Entropy (`8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`, período 30 s, gênese 1595431050), que corresponde a 14/12/2026, 15h00 UTC.
- **Só vale amostra feita com a assinatura BLS da rodada verificada** contra a chave pública da cadeia, por uma implementação publicada (por exemplo o cliente oficial do drand), no GitHub Actions, com o log publicado. A rodada, a assinatura, o `randomness` e a saída completa do sorteio são arquivados no repositório (os logs do Actions expiram). Não há alternativa sem drand: a rodada fica pública para sempre, e quem não conseguir buscá-la tenta de novo depois. Só se a cadeia padrão deixar de existir usa-se, no lugar, a rodada **34819012** da cadeia quicknet (`52db9ba70e0cc0f6eaf7803dd07447a1f5477735fd3f661792ba94600c84e971`, período 3 s, gênese 1692803367; também 14/12/2026, 15h00 UTC), com a mesma exigência de assinatura.
- Semente final = SHA-256 do texto `semente_publicada + randomness`. Cada id recebe a ordem SHA-256(semente_final + id); os 10 menores formam a amostra, na ordem; os seguintes são a reserva, na ordem.
- **n = 10.** Substituição só por falha objetiva, decidida antes de qualquer leitura e registrada com o motivo: o arquivo Lean do item não existe no commit fixado (`statements/<id>.lean` para os `oeis-`; o arquivo do formal-conjectures no commit `9097e2f` para os `OeisA`); a entrada da OEIS não abre nem em arquivo; não há prova aceita do item em `proofs/` no commit fixado (a população usa `confirmed`, e o rótulo do site também exige a prova); ou não dá para identificar de modo único qual conjectura da entrada o item formaliza (seção 6). Entra o próximo da reserva. Achar o item difícil não é motivo. Como quem monta o kit vê o item antes de declarar a falha, **a auditoria cega do kit julga cada substituição**, e o relatório lista todos os ids sorteados e substituídos, com o motivo.

## 6. O material de cada item

- **Qual conjectura:** uma entrada da OEIS pode ter várias. Quem monta o kit identifica a linha da entrada (autor e data, quando houver) pelo texto de fonte que o Left to Solve guarda para o problema; a auditoria cega do kit confere essa correspondência. Se ela não for única, é falha objetiva (seção 5).
- **Etapa 1:** o arquivo Lean do item no commit fixado (link fixado no commit; cópia só com a atribuição CC BY-SA 4.0 para o texto da OEIS que o comentário do arquivo citar, além da Apache-2.0); o número A, o link da entrada da OEIS e a linha identificada. A leitura compara o Lean com **essa conjectura, como está na entrada da OEIS**, não com o comentário do próprio `.lean`. Se a entrada mudou depois da data do pull request da prova, vale a versão daquela data (histórico da OEIS, `oeis.org/A……/history`). Na etapa 1 não se abre nenhuma página fora da entrada da OEIS e do histórico dela: nem a página do problema no Left to Solve, que mostra a revisão deles, nem a prova. Na etapa 1 respondem-se a fidelidade (o voto) e "trivial", só pelo enunciado.
- **Etapa 1b (depois do voto, antes da etapa 2):** "já resolvido antes", com busca livre na internet, sem abrir a página do problema no Left to Solve nem a prova.
- **Etapa 2 (só depois do veredito da etapa 1):** a página do problema no Left to Solve, a nota de revisão, o campo `routine`, a prova aceita, o pull request e o sentido do resultado (prova ou refutação).

## 7. Definições

As categorias de fidelidade valem para o enunciado, seja qual for o sentido do resultado (prova ou refutação). Decide-se primeiro pela implicação; "outro problema" só quando nenhuma implicação vale. Aqui "implica" quer dizer **implicação estrutural**: vale para qualquer sequência e quaisquer parâmetros, com um argumento curto que só usa as definições, sem usar que um dos dois enunciados é verdadeiro. (Se a prova estiver certa, "o Lean implica a conjectura" vale de modo trivial no sentido lógico, e isso não conta.) Na prática, decide-se pela correspondência termo a termo da seção 8. Os exemplos são inventados.

- **Fiel:** o Lean afirma o mesmo que a conjectura, para os mesmos objetos e índices (cada um implica o outro). Diferenças só de notação contam como fiel. *Exemplo: a conjectura diz "todo termo a(n) com n ≥ 1 é ímpar"; o Lean diz `∀ n ≥ 1, Odd (a n)`, com `a` definida como na entrada.*
- **Mais fraco:** a conjectura implica o Lean, mas não o contrário. *Exemplo: a conjectura vale para todo n; o Lean só para n ≤ 1000, ou só para n primo. Também: um caso degenerado que torna o Lean vazio.*
- **Mais forte:** o Lean implica a conjectura, mas não o contrário. *Exemplo: a conjectura diz "a(n) > 0 a partir de algum n"; o Lean diz "a(n) > 0 para todo n ≥ 0". Também: um "se" da conjectura escrito como "se e só se".*
- **Outro problema:** nenhuma das duas implicações vale: outra sequência, definição trocada, índice deslocado que muda o conteúdo. *Exemplo: a entrada define a(n) como o número de divisores de n; o Lean define a soma dos divisores.*

"Não fiel" é qualquer das três últimas e **não quer dizer que o anúncio de resolução está errado**: a prova de um enunciado mais forte resolve a conjectura, e a refutação de um enunciado mais fraco a refuta. Na etapa 2 registra-se o sentido do resultado, e o relatório diz à parte quantos itens não fiéis ainda resolvem a conjectura.

Perguntas secundárias, por item (descritivas, não votos):

- **Já resolvido antes:** havia prova ou refutação publicada antes da data do pull request da prova no Left to Solve: na própria entrada da OEIS (fórmula, comentário, referência), num artigo, numa resposta do MathOverflow, numa biblioteca Lean pública. Não contam fontes derivadas da própria prova do Left to Solve (por exemplo um comentário na OEIS citando o Left to Solve). Exige link e data. Responde-se na etapa 1b. *Exemplo: a entrada diz "Conjecture: …" e, três linhas abaixo, um comentário de 2015 dá a prova.* Respostas: sim (com fonte), não achei, não sei. **Agregação:** o item conta como "sim" quando ao menos uma leitura traz fonte com data, verificável, e um auditor cego (não o autor) a confere.
- **Trivial:** o enunciado, mesmo fiel, se resolve por uma conta finita pequena, uma identidade que sai da definição ou um argumento de poucas linhas que um leitor sem especialização reconstrói. *Exemplo: "a(n) é par para todo n", com a(n) = 2·b(n) na própria definição.* Respondido na etapa 1, só pelo enunciado. Respostas: sim, não, não sei. **Agregação:** maioria das leituras que não responderam "não sei". Não é o `routine` deles; a concordância entre os dois será relatada.

## 8. Votos e quórum

- Depois do sorteio, cada item vira uma afirmação da entrada LTS-01: "o enunciado em `<arquivo>` no commit fixado diz o que a conjectura A…… (linha identificada) pede". É a afirmação do Left to Solve, posta à prova.
- **Tipo de auditoria.** Não se usa `leitura_formal` com `enunciado_formal`: pelo PROTOCOLO, o `enunciado_formal` é um Lean que prova a afirmação inteira, e fidelidade nenhum Lean prova. Antes do sorteio, PROTOCOLO, schema e `scripts/validate.py` ganham um tipo próprio (`leitura_fidelidade`, com um campo que aponta o objeto lido fixado num SHA), com estas regras, que ficam valendo desde já: só vota em afirmação de fidelidade; **um voto não sobe a V1 nem nenhum nível**; nível máximo **V2**, só com quórum; nunca V3.
- **Voto** = o veredito da etapa 1, dado antes de ver a etapa 2. **confirma** = fiel, e só conta se trouxer a correspondência termo a termo (quantificadores, faixa e índice inicial, definição de a(n)); **com ressalvas** = fiel com observações que não mudam o que é pedido (conta como confirma, PROTOCOLO); **refuta** = mais fraco, mais forte ou outro problema, e só conta se apontar o ponto exato que os outros possam ver (PROTOCOLO). Quando há um refuta válido, as leituras seguintes daquele item recebem o ponto apontado na etapa 2 e respondem a ele; a resposta fica registrada e **não muda o voto**, que é o da etapa 1. "Não sei", "inconclusivo" e voto sem a justificação exigida não são votos e levam a um leitor substituto.
- Valem as regras de leitura cega do Faros (PROTOCOLO e AUDITAR, item 5, inclusive memória e perguntas 9 e 10). O autor e agentes operados por ele não votam.
- **Quórum:** 3 de 3 votos cegos concordantes decidem o item; havendo discordância, 4 de 5 (PROTOCOLO). No máximo 5 votos por item e prazo até 31/03/2027; sem quórum até lá, o item fica **sem quórum** e é relatado como tal.
- Um mesmo leitor pode ler vários itens. Isso correlaciona os resultados; o relatório traz quem leu cada item e os vereditos por leitor.
- Entre os votos refuta de um item decidido como não fiel, a categoria é relatada como foi dada, sem quórum próprio.
- **Registro e estado** (entram na emenda da seção 11, item 3): um item refutado pelo quórum é um achado sobre o enunciado do Left to Solve e **não vira beco sem saída**; fica registrado como afirmação refutada, com a categoria. A pergunta LTS-01 só passa a resolvida quando todos os itens estiverem decididos ou sem quórum em 31/03/2027 e o relatório agregado (k de m, intervalos, perguntas secundárias) tiver passado por auditoria cega.

## 9. O que se conclui

Seja m o número de itens decididos e k o número decidido como não fiel. O intervalo é o de Clopper-Pearson de 95% com o m real; a tabela e os números abaixo são para m = 10:

| k | intervalo de 95% |
|---|---|
| 0 | 0% a 31% |
| 1 | 0,3% a 45% |
| 2 | 2,5% a 56% |
| 3 | 7% a 65% |
| 5 | 19% a 81% |

- **k = 0:** nenhum dos itens decididos estava errado. Não diz que todos os 2.345 são fiéis: é compatível com até cerca de 3 em 10 não fiéis (com m = 8, até 37%).
- **k = 1:** existe ao menos um enunciado não fiel entre os que o projeto deu como conferidos; a taxa fica muito incerta.
- **k ≥ 2:** com m = 10, a fração de não fiéis é, com 95% de confiança, de ao menos 2,5% (k = 2) ou 7% (k = 3); com o m real, os pisos mudam. Uma taxa alta só fica estabelecida a partir de k ≈ 5 (piso de 19%).
- Os itens sem quórum não são aleatórios: o relatório dá também o intervalo contando todos eles como fiéis e todos como não fiéis.
- n = 10 só detecta erro frequente. Não distingue "erro raro" de "erro de 1 em 5".
- "Já resolvido antes" e "trivial" são relatados do mesmo jeito, com o número de "não sei".

## 10. O que o resultado NÃO diz

- Nada sobre os problemas fora da população: MathOverflow, arXiv, Erdős, Math.SE e demais fontes; enunciados OEIS com mais de 600 caracteres; as variantes; os 329 que só têm `statements/<id>.lean`, e por isso **pouco sobre o lote confirmado em 05/12/2026**; os que não foram dados como conferidos (pending, flagged, known).
- Nada sobre o projeto Left to Solve inteiro, nem sobre a contagem de "settled in Lean" (que inclui passos intermediários de reduções).
- Nada sobre a qualidade das provas: a LTS-01 não as reconfere.
- Um item não fiel não quer dizer que o anúncio de "resolvido" estava errado (seção 7).
- Vale para `confirmed` no commit fixado; não diz nada sobre mudanças depois.
- Depende de a conjectura certa ter sido identificada em cada entrada (seção 6).
- Não há itens de controle (de resposta conhecida, como da lista `flagged`): a sensibilidade dos leitores para achar um enunciado não fiel não é medida.
- Os leitores sabem que todos os itens foram dados como conferidos pelo Left to Solve, o que pode puxar para "fiel".
- Itens substituídos e itens sem quórum mudam o que se estima; ficam relatados.
- Mede leitores sem especialização em pesquisa, com assistente de IA. Um "fiel" decidido por eles quer dizer que três leitores cegos não acharam diferença, não que um especialista não acharia.

## 11. Ordem, desvios e contato

1. Este pré-registro passa por auditoria cega de desenho antes de ir para a main (AUDITORIA-desenho.md).
2. **Carimbo externo:** o commit deste pré-registro na main tem de ter uma execução do GitHub Actions criada antes de 14/12/2026, 15h00 UTC (o horário de criação da execução é registrado pelo GitHub, não pelo autor). Se não tiver, troca-se a rodada por uma futura, fixada num desvio datado, antes de ela sair.
3. Emenda do PROTOCOLO, do schema e do `validate.py` com o tipo `leitura_fidelidade` e as regras de registro e estado (seção 8), com auditoria cega.
4. Sorteio, depois da rodada e dos itens 1 a 3.
5. Montagem do kit, com auditoria cega do kit (que confere a identificação da conjectura e que a etapa 1 não vaza a revisão deles).
6. Leituras.

Qualquer mudança depois do sorteio entra numa seção "Desvios registrados", datada, sem apagar o texto original. O Faros não comenta na issue #224213 do repositório deles nem depende de resposta dela; em 07/12/2026, ~19h50 UTC, ela estava aberta e sem comentários. Enunciados decididos como não fiéis serão comunicados a eles pelo canal oficial (formulário "Review report"), com o link das leituras, depois do quórum.

## Desvios registrados

### D1 — Texto da OEIS colado no kit (14/12/2026, 21h36 em Brasília, 00h36 UTC de 15/12/2026)

Registrado depois do sorteio (rodada 6727646, commit 4ddee08) e antes de qualquer leitura (nenhuma leitura registrada em `entries/LTS-01.yaml`).

- **Antes** (seções 3 e 6): a pessoa abria o link da entrada da OEIS na versão da data de corte; o texto da OEIS não era copiado no kit.
- **Agora:** o kit traz um arquivo separado com o trecho da entrada da OEIS, sem alteração, da versão da data de corte, com atribuição (The OEIS Foundation Inc.; autores da entrada como aparecem na OEIS; número A; `https://oeis.org/A……`; versão de AAAA-MM-DD; CC BY-SA 4.0), fora da CC BY 4.0 dos documentos do Faros, como o `.lean` está sob Apache-2.0. O link da entrada continua no kit.
- **Trecho** = a linha `%N` (nome da sequência) + a linha da conjectura identificada (seção 6) + só as linhas da mesma entrada que a conjectura cita explicitamente para definir termos. Nada que venha depois da data de corte e nada do Left to Solve.
- **Motivo:** a IA do leitor não tem internet na etapa 1 (busca desligada até o fim dela); o histórico de versões da OEIS é difícil para leigos; e os ensaios da PAP-01 (13/12/2026) mostraram que texto colado é o que funciona.
- **O que não muda:** população, amostra, definições, etapas, quórum e prazo.
- **Conferência:** a auditoria cega de cada kit confere o trecho contra a OEIS (inclusive que ele não omite linha citada pela conjectura nem traz nada posterior à data de corte); um auditor cego confere este desvio (parte 2 da montagem, em outra conversa).
- Este desvio substitui, para a etapa 1, a anotação R3 da AUDITORIA-emenda ("entrada inteira, anotada no registro"): o trecho é escolhido por regra escrita acima, e não por quem lê.

### D1a e D2 — Entrada inteira da OEIS e data de corte sem pull request (14/12/2026, 22h04 em Brasília, 01h04 UTC de 15/12/2026)

Registrado depois do sorteio e do D1, antes de qualquer leitura (nenhuma leitura registrada em `entries/LTS-01.yaml`; nenhum kit aberto no site).

**D1a — muda o "Trecho" do D1** (o resto do D1 continua valendo):

- **Antes** (D1): trecho = `%N` + a linha da conjectura identificada + só as linhas que ela cita para definir termos.
- **Agora:** o arquivo traz a **entrada inteira** na versão da data de corte, **menos as linhas `%H`** (links), sem alteração, com o aviso no próprio arquivo "linhas %H (links) omitidas". O bloco da conjectura identificada (seção 6) fica marcado no arquivo com uma linha antes e outra depois, fora do texto da OEIS e claramente do Faros: `[Marcação do kit: início da conjectura testada]` e `[Marcação do kit: fim da conjectura testada]`. Para cada outra sequência A citada dentro do bloco marcado, o arquivo traz também as linhas `%N`, `%O`, `%S` e `%C` dela, na versão da mesma data de corte, com atribuição própria (autores e versão daquela entrada).
- **Motivo:** a regra do D1 deixava de fora o `%O` (índice inicial, que o Texto 1 pede para comparar) e definições que estão em `%C` (caso da A7); e a ressalva R3 da AUDITORIA-emenda já pedia a entrada inteira. A entrada inteira tira de quem monta a escolha de quais linhas entram.
- **Conferência:** a auditoria cega de cada kit confere o arquivo contra a OEIS na versão da data de corte, linha a linha, e que a marcação cerca a conjectura identificada; o gerador recusa linha de outra entrada fora das seções de sequências citadas, linha `%H`, marcação faltando ou repetida, sequência citada no bloco sem as suas linhas (ou linhas de sequência não citada) e qualquer menção ao Left to Solve.

**D2 — data de corte e identificação quando faltam dados**:

- **Data de corte quando a prova não entrou por pull request:** a data (UTC) do commit que criou `proofs/<id>.lean` no open-math-agents, no histórico até `b4fa886`; `link_pr` = o link desse commit, com a nota "sem pull request (commit direto)". Quando houve pull request, vale a data do pull request, como na seção 6.
- **Identificação da conjectura:** quando `data/statements.json` não traz o texto de fonte do problema (no commit fixado ele só tem `decl`, `module`, `lean` e `file`), a conjectura é identificada pelo comentário do próprio `statements/<id>.lean` no commit fixado. A auditoria cega do kit confere a correspondência, como na seção 6.
- **O que não muda (D1a e D2):** população, amostra, definições, etapas, quórum e prazo.

### D4 — Desvio consolidado: objeto congelado, janela fixa, decisão binária, custódia pelo leitor (15/12/2026, 15h00 em Brasília (18h00 UTC))

Registrado em 15/12/2026, 15h00 em Brasília (18h00 UTC), depois do sorteio e **antes de qualquer leitura ou voto**. **Substitui a proposta reprovada, não aplicada** (desvio D3 do branch `proposta/desvio-registradores`, último commit `68362799`, reprovado por GPT, Gemini e Sabiá na rodada 1 de `analises/DESVIO-2026-12-15-auditoria.md`; aquele texto nunca entrou na main e não vale em nada; o número D3 fica reservado a ele). O mesmo desvio, com o texto adaptado, é o desvio D7 da PAP-01. Escrito depois de um briefing adversarial de outra família (`analises/BRIEFING-2026-12-15-ameacas.md`) e respondendo ao `AMEACAS.md` (seção "Resposta ao AMEACAS.md", no fim). **Só vale depois de aprovado pela auditoria fixada em `analises/DESVIO-v2-auditoria.md`** (GPT, Gemini e Sabiá; todos aprovam → entra na main; algum reprova → não entra).

**Conferência de que não há voto, refeita na hora do registro:** em `entries/LTS-01.yaml`, nenhuma afirmação criada ainda; nenhuma lista `auditorias` com leitura, na entrada ou nas afirmações; `AUDITORES.md` não cita a PAP-01 nem a LTS-01; nenhuma pasta de entregas no repositório. A planilha do formulário não pode ser vista daqui: o autor confirmou na conversa da proposta reprovada (15/12/2026, ~9h30) que ela não tinha resposta da PAP-01 nem da LTS-01, e nenhum kit foi divulgado desde então (regra da rodada 1); a confirmação de novo, na data da abertura, entra no manifesto de (a).

**Só acréscimo:** nada acima muda de texto. O que segue vale por cima das seções citadas e do PROTOCOLO ("Leituras de fidelidade") onde disser o contrário.

| Muda | Seção afetada | Item |
|---|---|---|
| Material congelado por SHA-256 antes de abrir; nada muda durante a janela | 6; 11 | (a) |
| Coleta numa janela fixa de 30 dias; o prazo do item passa a ser o fim da janela (que tem de fechar até 31/03/2027) | 8 (prazo) | (b) |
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
| Último dia possível para votos: 31/03/2027 | 8 |

| Suspenso | Seção | Por quê |
|---|---|---|
| Mandar o ponto de um refuta às leituras seguintes, na etapa 2 | 8 | revelaria conteúdo de voto durante a janela |
| Leitor substituto | 8 | todas as válidas da janela contam; não há vaga a repor |
| Máximo de 5 votos; "3 de 3 ou 4 de 5"; contestado por 5 sem 4 | 8; PROTOCOLO | substituídos por (c) |
| Intervalos de Clopper-Pearson e leitura da taxa | 9 | substituídos por (k) |
| Pergunta à pessoa (AUDITAR 5, combinação fora da tabela), conferência indireta (AUDITAR 7), recibo como substituto do colado visível (AUDITAR 8), "pode refazer" (AUDITAR 3) | AUDITAR | substituídos por (f) e (g) |

**O que passa a valer.**

a) **Objeto congelado.** Antes de abrir a janela, publica-se no repositório o manifesto `analises/LTS-01/janela/MANIFESTO.sha256`, com o SHA-256 de **todo o material de cada item**: o kit inteiro (textos a colar, arquivos colados, ROTEIRO/GUIDE, nas duas línguas quando houver), o Lean e as dependências citadas, as instruções do site, as perguntas finais, as perguntas do formulário (exportadas como texto) e as regras (este pré-registro, `AUDITAR.md`, `PROTOCOLO.md`, `AMEACAS.md` e os scripts que conferem: `scripts/conferir_colado.py`, `scripts/apuracao.py`, `scripts/validate.py`). O commit do manifesto tem uma execução do GitHub Actions criada antes da abertura (horário externo). **Nada muda durante a janela.** Se algo servido pelo site diferir do manifesto, as entregas feitas com o material diferente são inválidas ("material fora do manifesto"), o incidente é publicado e a janela não é prorrogada nem anulada.

b) **Janela fixa.** A data de abertura D é publicada no manifesto. A janela vai de D, 00:00:00 UTC (**inclusivo**), a D + 30 dias, 00:00:00 UTC (**exclusivo**): o último instante aceito é D + 29, 23:59:59 UTC. O relógio é o carimbo do Google Forms (o formulário fica no fuso UTC, declarado no manifesto). Indisponibilidade do formulário, do site ou de um assistente **não prorroga** a janela. A janela tem de fechar até 31/03/2027. **Uma janela por item:** o resultado dela é definitivo para este estudo, inclusive "inconclusivo".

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
   `CONJECTURA ⇒ LEAN: <VALE | FALHA> — <argumento ou diferença>`
   `LEAN ⇒ CONJECTURA: <VALE | FALHA> — <argumento ou diferença>`
   `VÁCUO: NENHUM | LEAN | CONJECTURA | AMBOS`
   Cada linha de direção vale se tem VALE ou FALHA, **ao menos um nome do Lean** e **ao menos um termo do original**, das listas publicadas no manifesto para o item (`nomes_lean`: identificadores do enunciado e das definições coladas; `termos_original`: palavras de 4 letras ou mais do enunciado original, sem palavras gramaticais). A mesma exigência vale para todas as categorias. O par VALE/FALHA tem de bater com o veredito: FIEL = VALE, VALE; MAIS FRACO = VALE, FALHA; MAIS FORTE = FALHA, VALE; OUTRO PROBLEMA = FALHA, FALHA. A conferência é feita por `scripts/apuracao.py`; ela confere forma, não mérito. **Ninguém anula voto por achar a matemática errada.**
   **Vácuo, por direção.** A implicação estrutural **independe de os enunciados serem verdadeiros ou falsos** (não se usa "ou porque um deles é falso"). Uma direção A ⇒ B é anulada (conta como FALHA) só quando o **antecedente** A é vazio (hipóteses que nunca se satisfazem); quando só o consequente é vazio, a direção vale normalmente. Daí: só o Lean vazio → MAIS FRACO; só a conjectura vazio → MAIS FORTE; os dois → OUTRO PROBLEMA. A linha de vácuo tem de bater com isso (LEAN → MAIS FRACO; CONJECTURA → MAIS FORTE; BOTH/AMBOS → OUTRO PROBLEMA; NONE/NENHUM → qualquer). A marca é registrada por voto (`vacuo`) e relatada; a pergunta descritiva TRIVIAL da seção 7 continua como está, com a linha `TRIVIAL:`; a marca de vácuo de (e) é outro campo, obrigatório e relatado.

f) **Conferência do colado.** Por `scripts/conferir_colado.py`, sobre a transcrição da página salva em (h): a **primeira** mensagem da pessoa é igual ao texto do kit ("Copiar tudo"), **preservando todos os símbolos e a pontuação**; a normalização mexe só em espaços e quebras de linha (sequências viram um espaço), aspas tipográficas (viram retas) e markdown (aceita-se também o texto do kit como o markdown dele seria exibido: cercas de código, `#` de título, `**`, `*`/`_` de ênfase e crases em pares; nunca um símbolo solto). No kit com PDF, a única coisa a mais é o anexo do PDF. Adaptado à etapa 1b desta entrada: antes do Texto 2 há **exatamente** duas mensagens da pessoa, o Texto 1 e o Texto 1b, nessa ordem, e a mensagem seguinte da pessoa é o Texto 2 do kit, conferidos do mesmo jeito; nenhuma mensagem da pessoa entre o Texto 1 e a resposta que vota; o voto é a resposta do assistente à primeira mensagem. Link que esconda o colado (anexo oculto, "arquivos ocultos ao compartilhar") torna a entrega **inválida, em qualquer plataforma**. A regra não cita nenhuma plataforma; o aviso prático (hoje, sobre o Claude) fica no site.

g) **Uma entrega válida por pessoa por item.** Pessoa = conta Google verificada pelo formulário (o e-mail nunca é publicado; publica-se o SHA-256 dele com um sal do manifesto). Entre as entregas da mesma pessoa no mesmo item, em qualquer língua, vale a **primeira**; as seguintes são inválidas ("duplicata"). **Reentrada:** no máximo uma, e só quando a primeira é inválida por **falha técnica comprovada pela própria regra** — colado oculto (f) ou `SOURCE PDF MISSING` na resposta — **e** o link da primeira não mostra o Texto 2 (a pessoa não viu a etapa 2). É mecânico, **sem pergunta à pessoa**; isso substitui, para este estudo, o item 3 ("pode refazer") e a pergunta do item 5 do AUDITAR. A mesma conversa (mesmo link ou mesma transcrição) entregue duas vezes, por qualquer pessoa, vale só na primeira. Denúncia de duplicata feita por terceiro só muda algo com evidência que qualquer um possa conferir; sem isso, é registrada e não muda nada.

h) **Custódia pelo próprio leitor.** O projeto **não tem uma terceira pessoa disponível** para ser conferente independente, e isso é declarado. Por isso:
   1. o formulário envia **automaticamente** ao participante a cópia da resposta, com o horário do Google ("enviar cópia das respostas: sempre");
   2. no recebimento, quem registra salva a página do link (HTML) e publica depois o SHA-256 dela, porque o link pode mudar ou sumir; a conferência de (f) roda sobre essa cópia;
   3. **durante a janela, nenhum placar**: só um registro geral de hashes (`analises/LTS-01/janela/RECEBIMENTOS.tsv`), sem identificar o item, atualizado em até 72 h; cada linha é o SHA-256 da serialização da entrega (linha do formulário em JSON canônico + SHA-256 da página salva + um sal aleatório de 32 bytes gerado no recebimento, revelado no fechamento);
   4. **no fechamento**: publica-se tudo — válidas e inválidas, com o motivo, as transcrições, os sais e as páginas salvas; nome e link só com consentimento (senão, ocultados, ficando o hash), e-mail nunca; o resultado sai **provisório**, com **7 dias de contestação**;
   5. **contestação**: qualquer leitor pode provar uma omissão ou uma alteração com a cópia do Google. Regra de decisão, escrita antes: e-mail original com assinatura DKIM válida do Google e horário **dentro da janela** → **a entrega entra** e é apurada pelas mesmas regras (sobre o link como estiver na contestação, se a página não foi salva); fora da janela ou sem DKIM válido → não entra. Cada contestação e a decisão ficam publicadas. Depois dos 7 dias, o resultado vira definitivo.
   **Limitação declarada:** sobra confiança no registrador: a omissão de quem não guardou a cópia do Google não é detectável, e quem registra conhece os votos durante a janela. Se um dia houver um conferente independente, a dupla custódia entra por um desvio próprio.

i) **Contraexemplo posterior.** O resultado da votação fica como histórico. Uma refutação matemática demonstrada depois (com argumento que qualquer um confere, ou Lean compilado) é registrada **ao lado**, como aditivo datado, **sem reverter** o resultado. Vale o mesmo para uma ambiguidade achada depois do resultado.

j) **Correções da proposta reprovada.**
  1. A regra de vácuo de (e) substitui a da proposta reprovada; "ou porque um deles é falso" não existe aqui (GPT B10; Gemini 1).
  2. A decisão de (c) substitui o quórum por categoria (GPT B11; Gemini 2) e a ordem de chegada (GPT B5; Gemini 3).
  3. **Exigência de revisão não Claude**, com efeito definido: a classificação do item 6 e a aplicação da regra da fonte só valem com parecer **favorável** de ao menos uma família não Claude, registrado inteiro com o material revisado identificado por SHA-256; todas as tentativas de parecer são registradas, inclusive as desfavoráveis (GPT B15).
  4. **Identificação da conjectura (GPT B14).** A regra da seção 5 de substituir uma conjectura que não possa ser identificada de modo único continua, mas só vale **antes da abertura**: depois do manifesto de (a), nenhuma substituição por identificação; uma dúvida achada depois vai pelo item 6 (fonte ambígua não se declara mais) e por (i).
  5. **Etapa 1b.** "Já resolvido antes" continua como está (seção 7), descritivo, fora da decisão.
  6. **fonte ambígua (conjectura que a regra de identificação não separa de outra), só antes da abertura.** Todos os itens do estudo são classificados **de uma vez**, antes do manifesto de (a), por revisão não Claude (item 3), com o critério escrito: ambígua = dois enunciados que a regra da fonte ou de identificação não separa. Item ambíguo é lido e publicado, e relatado como ambíguo. Depois do manifesto, nada mais é declarado ambíguo; um achado posterior vai por (i).
  7. **Espelho e remissões.** Este desvio e o desvio D7 da PAP-01 dizem o mesmo, adaptado; as remissões ao D1, D1a e D2 continuam valendo; a seção "Uso de IA e conflitos" citada pela proposta reprovada não existe na main, e a regra de revisão não Claude fica no próprio item 6 e na seção nova do PROTOCOLO ("Ameaças e briefing adversarial").

k) **Relatório e promessa.** O relatório diz o que as leituras acharam **em cada item**: cada item sorteado com o seu desfecho, e as substituições feitas antes da abertura à parte, com os votos por lado e por subtipo, as plataformas, as famílias declaradas, as marcas de vácuo, as justificativas e as inválidas com o motivo. Pode contar quantos itens ficaram em cada desfecho, mas **não estima taxa na população** nem dá intervalo de confiança (a seção 9 fica suspensa). A promessa pública do Faros, no README, no site e no PROTOCOLO, passa a ser exatamente: "Qualquer interessado pode refazer a apuração das entregas publicadas, e existem mecanismos para detectar e contestar omissões ou alterações. A independência dos leitores, a unicidade das pessoas, a cegueira efetiva e a correção matemática do resultado não são garantidas."

**Kits.** O formato de resposta de (e) muda o Texto 1 e, com ele, o código de todos os kits do estudo. Os kits ficam fechados ("Kit em preparação") até serem gerados de novo pelo modelo novo e aprovados por auditoria cega nova; só então entram no manifesto de (a). Textos em português (inglês pela regra de tradução).

**Resposta ao AMEACAS.md.** Os ataques R01–R11, A01–A10, LC01–LC05, MC01–MC05, IA01–IA07 e CE01–CE06 do `AMEACAS.md` (versão 1) se aplicam a este estudo; para cada um, a coluna "fechado por" ou "mitigado por" aponta o item deste desvio que o trata, e a coluna "limitação declarada" é parte deste desvio. Os que ficam só como limitação: R07, A01, LC02, LC03, LC04, MC01, MC04, IA01, IA02, IA06, e a parte residual de R01, R02, R08, A04, A08, IA04, IA05, CE04 e CE06.
