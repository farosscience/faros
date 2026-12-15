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

### D3 — Desvio dos registradores: simetria, validade mecânica, quórum por categoria, ordem, cegueira da coleta e vácuo (15/12/2026, 09h30 em Brasília, 12h30 UTC)

Registrado em 15/12/2026, 09h30 em Brasília (12h30 UTC), com a redação começada em 14/12/2026, 23h40; depois do sorteio e **antes de qualquer leitura ou voto**. Conferência do passo 0, refeita na hora do registro: em `entries/PAP-01.yaml` nenhuma afirmação (A1, A3, A4, A6, A8, A9, A13, A18) tem leitura e a lista `auditorias` da entrada está vazia; `entries/LTS-01.yaml` não tem afirmação nem leitura; `AUDITORES.md` não cita a PAP-01 nem a LTS-01; o repositório não tem issue de entrega; e o autor confirmou que a planilha do formulário não tem resposta da PAP-01 nem da LTS-01. Só acréscimo: nada acima muda de texto; o que segue passa a valer por cima do que a seção 7, a seção 8 e o PROTOCOLO dizem em contrário. O mesmo desvio, com o mesmo texto adaptado, é o desvio D6 da PAP-01. **Só vale depois de aprovado pela auditoria fixada em `analises/DESVIO-2026-12-15-auditoria.md`** (todos os auditores aprovam → entra na main; algum reprova → não entra e se decide de novo).

**Por quê.** A auditoria da ABC-01 (encerrada) achou furos nas regras de quem registra e de quórum, e a varredura `analises/VARREDURA-2026-12-15-registradores.md` (branch `proposta/abc01-v0.3`, commit `9a8d4d3`; cópia neste branch) confirmou que valem aqui: (B1) quem registra decide sozinho se um voto vale, e a sequência 3 → 5 segue a ordem de chegada; (B2) só o voto contra precisa apontar um erro que os outros vejam, os votos são publicados durante a coleta e não há prazo para rever uma validação; (B3) MAIS FORTE, MAIS FRACO e OUTRO PROBLEMA somam como "refuta". Valem também dois achados da auditoria do Gemini na v1.0 da ABC-01: entregas que não valem influenciando o resultado, e implicação "verdadeira" só por vácuo (*ex falso quodlibet*).

**O que passa a valer.**

a) **Simetria.** Todo voto, de qualquer categoria, traz justificativa, com a mesma exigência de forma: para cada uma das duas direções (conjectura ⇒ Lean e Lean ⇒ conjectura), ou VALE, com o argumento que mostra a implicação, ou FALHA, com uma diferença concreta. FIEL = as duas valem, com argumento nas duas; MAIS FRACO = conjectura ⇒ Lean vale (argumento) e a volta falha (diferença concreta); MAIS FORTE = o contrário; OUTRO PROBLEMA = as duas falham (diferença concreta). FIEL, COM RESSALVAS é da categoria FIEL. A exigência da seção 8 de que só o voto que confirma traga a correspondência termo a termo e só o que refuta aponte o ponto exato fica substituída por esta, igual para todos. O Texto 1 dos kits pede as duas linhas (`CONJECTURA ⇒ LEAN:` e `LEAN ⇒ CONJECTURA:`, mais `VÁCUO:`, `MODELO E DATA DE CORTE:` e `BUSCA OU PÁGINAS ABERTAS ANTES DESTA RESPOSTA:`).

b) **Validade só por regra mecânica, conferida por script.** Uma entrega é voto válido se, e só se, cada item abaixo vale; a conferência é feita por `scripts/validate.py` sobre os campos registrados, e o código do kit por `python scripts/gerar_site.py --recibo <kit>` no commit do `texto_votado`:
1. link da conversa que abre e mostra a resposta da etapa 1 antes do Texto 2;
2. recibo que bate (AUDITAR, item 8) e código do kit igual ao do kit e da versão votados;
3. declarações de cegueira que dão "cega" pela tabela do AUDITAR, itens 5 e 6; qualquer combinação fora da tabela é inválida, **sem pergunta à pessoa**;
4. declaração de que não houve busca na web nem página aberta antes da resposta da etapa 1 (linha do Texto 1), sem nada em contrário no link;
5. data de corte do modelo declarada na resposta da etapa 1, com ao menos o ano;
6. uma entrega por pessoa em cada item: vale a primeira recebida; as seguintes são inválidas;
7. justificativa presente no formato de (a) e coerente com o veredito (as duas linhas; VALE/FALHA batendo com a categoria; marca de vácuo só com OUTRO PROBLEMA);
8. veredito decisivo (NÃO SEI não é voto), recebida dentro do prazo, e não operada pelo autor.

Faltou um item: a entrega é inválida, com o motivo da lista fixa do schema (`entregas_invalidas`). **Ninguém anula voto por achar a matemática errada.** Quando votos do mesmo item divergem na matemática, os textos de todos são publicados lado a lado com o resultado, sem veto de ninguém.

c) **Decisão só com 3 de 3 ou 4 de 5 votos válidos na mesma categoria.** Categorias: FIEL, MAIS FRACO, MAIS FORTE, OUTRO PROBLEMA. Os 3 primeiros votos válidos na mesma categoria decidem; se não, os 5 primeiros com 4 na mesma categoria decidem; 5 válidos sem 4 iguais = **contestado**; prazo sem decisão = **sem quórum**. Categorias diferentes nunca se somam. FIEL decidida = item confirmado; outra categoria decidida = item refutado, com essa categoria (`categoria_decidida`). Contestado entra na conta do relatório junto com sem quórum (fora de m). A regra da seção 8 de relatar "a categoria como foi dada, sem quórum próprio" fica substituída: a categoria do item é a que decidiu.

d) **Ordem.** Contam os primeiros votos **válidos** pelo carimbo de recebimento (o do formulário ou o da criação da issue, com fuso; empate exato, pela ordem do SHA-256 da entrega). Entregas inválidas não ocupam vaga, não contam e não influenciam nada: não abrem nem fecham a janela de 3 ou 5, não mandam nada a outro leitor e não mudam o kit. Votos válidos recebidos depois da janela que decidiu ficam registrados e não contam.

e) **Cegueira da coleta.** Ao receber uma entrega (válida ou não), publica-se na afirmação só o SHA-256 do texto da entrega e o carimbo (`recebimentos`), em até 72 horas. O texto da entrega começa pelo link da conversa, o que impede adivinhar o hash. Nada mais do item é publicado enquanto ele está aberto: nem voto, nem categoria, nem validade, nem motivo. Quando o item fecha (decidido, contestado ou sem quórum), publicam-se juntos os textos de todas as entregas em `analises/LTS-01/entregas/<item>/<sha256>.txt`, os votos e as inválidas com o motivo; o validador confere cada texto contra o hash publicado antes. A regra da seção 8 de mandar às leituras seguintes, na etapa 2, o ponto de um refuta válido fica **suspensa**: revelaria conteúdo de voto durante a coleta. O site continua sem mostrar contagem.

f) **Item decidido não reabre.** Objeção posterior vira aditivo datado ao lado do resultado (`aditivos`), sem mudar o estado do item.

g) **Ex falso / vácuo.** Uma implicação que só vale porque um dos enunciados tem hipóteses que nunca se satisfazem, ou porque um deles é falso, não conta como implicação. Nesse caso a categoria é OUTRO PROBLEMA, e o voto leva a marca **trivial** (no registro, `trivial_vacuo: true`; no kit, a linha `VÁCUO: SIM`). O exemplo da seção 7 "um caso degenerado que torna o Lean vazio" em MAIS FRACO passa para OUTRO PROBLEMA com essa marca. A marca é relatada por voto e não decide nada sozinha. Essa marca não é a pergunta descritiva TRIVIAL da seção 7 (se o enunciado se resolve por uma conta pequena), que continua como está, com a linha `TRIVIAL:` no fim do Texto 1.

h) **O que não muda:** população, sorteio, itens, kits (o material lido: Lean, entrada da OEIS colada (D1, D1a) e regras de montagem; muda só o formato de resposta do Texto 1), etapas, quórum numérico (3 de 3, 4 de 5, no máximo 5 votos), prazos (31/03/2027).

**Consequência para os kits.** Mudar o Texto 1 muda o código de auditoria de todos os kits da LTS-01. Nenhum kit da LTS-01 está aberto (os dez, A1 a A10, já estão "Kit em preparação"), então nenhum fecha por este desvio; todos dependem da auditoria cega com o código novo. A versão em inglês do modelo (`kit-modelo/Texto-1-para-colar.en.txt`) não foi refeita e não vale até ser traduzida e conferida de novo (nota em `kit-modelo/TRADUCAO.md`). Os registros antigos de auditoria de kit não foram tocados. O site só abre um kit desta entrada cujo Texto 1 tenha o formato novo (`scripts/gerar_site.py`, `MARCAS_DESVIO`).

i) **Acréscimo de 15/12/2026, ~9h40 em Brasília, ainda antes de qualquer voto (integridade; auditoria externa do GPT, B2, B3 e R7, `analises/AUDITORIA-PROJETO-2026-12-15.md`; só acréscimo, nada acima mudou).** Somam-se à lista de (b), também conferidos por `scripts/validate.py`:
  9. identificador persistente da pessoa (`P0000`), o mesmo em todo o catálogo; a mesma pessoa é reconhecida também pelo nome normalizado (sem acentos, sem maiúsculas, em qualquer ordem), o que reforça o item 6; o mantenedor (autor do Faros) nunca é externo;
  10. linha da entrega no registro público encadeado `analises/ENTREGAS.tsv` (toda entrega recebida, inclusive inválidas e recusadas, com SHA-256 e carimbo, só acréscimo); as linhas do kit no registro e os `recebimentos` do item são os mesmos, nos dois sentidos;
  11. texto colado visível no link e conferido contra o kit por `scripts/conferir_colado.py` (só letras e dígitos, NFC); colado oculto não basta, mesmo com recibo;
  12. o mesmo código de kit (um por língua) que os outros votos válidos do item.

Em (c), um quórum só decide se, entre os votos decisivos (os da categoria vencedora), houver ao menos um de família não Claude; sem isso o item segue aberto (até o 5º voto válido e, depois, até o prazo). Os números do quórum não mudam. A ordem de (d) já era sequencial (decide no primeiro quórum, e votos válidos depois dele não contam); fica como estava. Uma entrega refeita depois de a pessoa ter visto a etapa 2 de qualquer tentativa anterior do mesmo kit é inválida (AUDITAR, item 3a). O resto de (h) continua sem mudar. Limitações declaradas em AUDITAR, "Integridade das entregas".

j) **Acréscimo de 15/12/2026, ~10h10 em Brasília (13h10 UTC), ainda antes de qualquer voto (fluxo de entrega, comentários do `.lean`, fonte ambígua, ambiguidade depois do resultado, licença da OEIS e uso de IA; auditorias externas do projeto, `analises/AUDITORIA-PROJETO-2026-12-15.md`; só acréscimo, nada acima mudou).** Conferência do passo 0 refeita na hora: `entries/LTS-01.yaml` e `entries/PAP-01.yaml` sem auditoria, leitura nem recebimento; `analises/ENTREGAS.tsv` só com o cabeçalho. O mesmo acréscimo, adaptado, é o item (j) do desvio D6 da PAP-01.

  1. **Fluxo de entrega (GPT B2; Sabiá R3).** A pessoa cola o texto do kit na caixa de mensagem e não anexa arquivo; a entrega é o link da conversa compartilhada. O item 11 de (b) passa a ser: a **primeira mensagem da pessoa no link é igual ao texto do kit** ("Copiar tudo"), conferida por `scripts/conferir_colado.py` (só letras e dígitos, em NFC; nada antes nem depois). Texto acrescentado, faltando, em outra mensagem ou oculto torna a entrega inválida. A pergunta de declaração 4 pede **todas** as tentativas anteriores com o mesmo kit, inclusive as que não contaram; sem resposta a ela, a entrega é inválida. Os textos do kit deixam de dizer "se veio anexado, é o mesmo arquivo".
  2. **Comentários do `.lean` fora da etapa 1 (GPT R4).** O `.lean` colado na etapa 1 vai **sem nenhum comentário** (`--`, `/- -/`, `/-- -/`, `/-! -/`), com o código igual, caractere a caractere; o arquivo inteiro, com os comentários (inclusive os que explicam a interpretação, afirmam equivalência, citam controles da prova ou identificam a IA que formalizou), vai na etapa 2 (`<kit>-<id>-completo.lean.txt`), e o Texto 2 pede, em uma frase, se eles mudam a leitura (sem mudar o voto). A regra é mecânica (sai todo comentário, sem escolha de quem monta), mais larga que as quatro categorias apontadas. Feito em `kits-ferramentas/gerar_kits.py` (`sem_comentarios`), com teste (`teste/test_sem_comentarios.py` e `teste/test_gerar_kits.py`). Muda o código de todos os kits da LTS-01 (A1 a A10), todos ainda em preparação. Este item muda o material lido na etapa 1 e por isso é exceção declarada ao (h) ("kits ... não mudam").
  3. **Fonte ambígua (GPT B5): regra geral.** Uma ambiguidade na identificação da conjectura (duas leituras da linha da OEIS que a seção 6 não separa), registrada no repositório antes do primeiro voto do item, faz o item ser relatado como **"fonte ambígua"**, fora da taxa (fora de m); as leituras são feitas e publicadas, e o resultado vai como limitação do item. Uma divergência que dependa dessa escolha não conta como erro do rótulo do Left to Solve. Nenhum item está nesse caso hoje.
  4. **Ambiguidade achada depois do resultado (Sabiá R1; GPT R3).** Nada reverte: o item fica como foi decidido, e a ambiguidade vira **aditivo datado** ao lado do resultado (`aditivos`, como em (f)), citado no relatório junto da taxa.
  5. **Licença da OEIS (GPT R6; Sabiá R7).** Cada arquivo de `analises/LTS-01/oeis-trechos/` ganha um cabeçalho de linhas "# " com a atribuição, a licença CC BY-SA 4.0 e as modificações do Faros; o gerador não leva esse cabeçalho ao kit (o kit tem o seu). README (regra 5) e NOTICE declaram a exceção à CC BY 4.0 dos documentos.
  6. **Uso de IA e conflitos (Grok B3; GPT R7).** Vale a seção "Uso de IA e conflitos" do PROTOCOLO: a identificação da conjectura (seção 6), cada substituição e cada desvio só valem com revisão de ao menos uma família não Claude; nenhum kit abre antes de ela estar registrada junto da auditoria cega do kit. Cinco dos dez `.lean` sorteados citam Claude ou a Anthropic como autoria da formalização (GPT R7); com o item 2, isso só aparece na etapa 2.

  k) **Acréscimo de 15/12/2026, ~10h40 em Brasília (13h40 UTC), ainda antes de qualquer voto (ensaio do autor com o "Copiar tudo" em cinco assistentes; só acréscimo, nada acima mudou).** Conferência do passo 0 refeita na hora: `entries/PAP-01.yaml` e `entries/LTS-01.yaml` sem auditoria, leitura nem recebimento; `analises/ENTREGAS.tsv` só com o cabeçalho. O mesmo acréscimo, adaptado, é o item (k) do desvio D6 da PAP-01.

  1. **Ensaio do autor de 15/12/2026, ~10h25 (não é voto).** O "Copiar tudo" do kit PAP-01-A8 foi colado na caixa de mensagem de uma conversa nova em ChatGPT, Gemini, Sabiá, Grok e Claude, e o link compartilhado de cada conversa foi aberto numa aba anônima. ChatGPT, Gemini, Sabiá e Grok: o texto colado aparece no link como mensagem. Claude: o texto colado vira um anexo, e o link mostra "Arquivos ocultos ao compartilhar"; o colado não é conferível (link do ensaio: https://claude.ai/share/4877b6d3-832f-4091-bc57-052133e9baee). No mesmo ensaio, o Claude fez busca na web apesar da instrução do kit de não buscar. O ensaio foi feito pelo autor, que conhece o kit; não entra em nenhuma contagem e não é registrado em `analises/ENTREGAS.tsv` (não é entrega). Limitação: um ensaio só, num kit só, em 15/12/2026; as interfaces dos assistentes mudam.
  2. **Regra (explícita; já decorre do item 11 de (b), na redação do item (j) 1: primeira mensagem igual ao kit, oculto invalida).** Enquanto o link compartilhado do Claude esconder o texto colado, **entrega feita no Claude não conta**: a primeira mensagem da pessoa não aparece no link e não pode ser conferida por `scripts/conferir_colado.py`, e texto oculto torna a entrega inválida pela regra mecânica (não ocupa vaga). Não é uma regra nova sobre famílias de modelo: vale para qualquer assistente cujo link esconda o colado, e deixa de valer para o Claude se o link dele passar a mostrar o texto colado como mensagem (verificado por um novo ensaio registrado, com data, antes de a primeira entrega no Claude ser aceita). A pessoa que entregar no Claude é avisada e pode refazer em outro assistente, nas condições de AUDITAR, item 3a.
  3. **O que o leitor vê.** O site (página dos kits e página inicial), o ROTEIRO do kit-modelo e os ROTEIROs e o GUIDE das outras entradas (pt e en) passam a dizer, em linguagem simples: "Use ChatGPT, Gemini, Sabiá ou Grok. No Claude, o texto colado vira um arquivo oculto no link compartilhado e o voto não pode ser conferido." (em inglês: "Use ChatGPT, Gemini, Sabiá or Grok. In Claude, the pasted text becomes a hidden file in the shared link, and the vote cannot be checked."). O "Antes de começar" do site passa a abrir com essa frase e reforça, em destaque: **desligar a busca na web antes de colar**. A frase em inglês seguiu a regra de tradução (tradução de volta por um agente sem contexto e comparação por um auditor cego; registro em `analises/TETO-01/kit-auditoria-A5/TRADUCAO.md`, acréscimo de 15/12/2026, ~10h40).
  4. **O que não muda.** O texto colado dos kits (Text 1/Texto 1 e os arquivos colados) não muda; os códigos dos kits não mudam por este item. A busca feita pelo Claude no ensaio já era coberta pela regra existente (busca antes do veredito quebra a leitura cega); o item só reforça o aviso.
