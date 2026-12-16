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

### D5 — Leituras abertas + registro de divergências (15/12/2026, 19h50 em Brasília (22h50 UTC))

Registrado em 15/12/2026, 19h50 em Brasília (22h50 UTC), depois do sorteio e **antes de qualquer leitura registrada ou conhecida pelo projeto** (conferência abaixo), no branch `proposta/leituras-abertas`. Só vale depois da auditoria única (`analises/LEITURAS-ABERTAS-auditoria.md`) e da entrada na main. **O mesmo texto está na PAP-01 (desvio D8), adaptado ao material de cada estudo.**

**Propostas reprovadas, citadas e não aplicadas.** Os números D3 e D4 desta seção ficaram com duas propostas de votação que nunca entraram na main e não valem em nada: o D3 (branch `proposta/desvio-registradores`, último commit `68362799`; na PAP-01, D6), reprovado na rodada 1 (`analises/DESVIO-2026-12-15-auditoria.md`), e o D4 (branch `proposta/desvio-v2`, commit auditado `0050bfe`; na PAP-01, D7), reprovado na rodada 2 (`analises/DESVIO-v2-auditoria.md`, "Rodada 2: reprovada"). Pelo limite de duas rodadas fixado pelo autor, a votação com veredito foi abandonada neste estudo. Este desvio usa o próximo número livre. A direção dele saiu do debate registrado em `analises/DEBATE-2026-12-15-gpt.md` (só registro, não regra); as 12 exigências do GPT listadas lá são o que a auditoria única confere.

**Conferência de que não há leitura registrada ou conhecida pelo projeto, refeita na hora do registro (15/12/2026, ~19h45 em Brasília):** em `entries/LTS-01.yaml`, não há afirmação criada e a lista `auditorias` da entrada está vazia; `AUDITORES.md` não cita a PAP-01 nem a LTS-01; não há pasta de entregas no repositório. A planilha do formulário não pode ser vista daqui: o autor confirmou, na conversa da proposta reprovada (15/12/2026, ~9h30), que ela não tinha resposta da PAP-01 nem da LTS-01, e nenhum kit foi divulgado desde então; a confirmação de novo, na data da abertura, entra no manifesto de (2). Essa conferência não alcança conversas que alguém tenha gerado com o material público e não entregado, que não são observáveis (item (2), limites de completude).

**Só acréscimo:** nada acima muda de texto. O que segue vale por cima das seções citadas (inclusive D1, D1a e D2 onde for o caso) e do PROTOCOLO ("Leituras de fidelidade") onde disser o contrário.

#### (1) Objetivo e o que fica suspenso

- **Objetivo exploratório declarado.** A LTS-01 passa a ser um estudo exploratório: descobrir que divergências entre a conjectura da OEIS e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam. Não se estima mais em quantos dos problemas da população o Lean diz o que a conjectura pedia (seção 1, primeira pergunta, fica suspensa como estimativa). As perguntas secundárias "trivial" (etapa 1) e "já resolvido antes" (etapa 1b, opcional) ficam como respostas descritivas de cada leitura, publicadas como vieram, sem agregação (a agregação da seção 7 fica suspensa).
- **Sem veredito coletivo e sem contagem que decida.** Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item. O site e os relatórios não mostram percentual de aprovação, placar, selo nem hierarquia entre leitores.
- **A ausência de divergência nunca autoriza declarar fidelidade.** Um item sem divergência proposta, ou com todas as propostas rejeitadas, fica descrito assim ("nenhuma divergência confirmada entre as propostas recebidas"), e nunca como fiel.
- **Suspensos neste estudo:** votos, quórum e prazo de votos (seção 8; o prazo de 31/03/2027 deixa de ser exigido), níveis V1 e V2 (as afirmações, quando criadas, ficam em V0), a taxa populacional e os intervalos (seção 9), a agregação das perguntas secundárias (seção 7), o leitor substituto e o envio do ponto de um refuta às leituras seguintes (seção 8). A seção 10 continua valendo e ganha (10) abaixo.
- **Não muda:** pergunta de fundo (o que o Lean diz em relação à conjectura), fontes, licenças, população, sorteio, amostra, reserva, identificação da conjectura, texto da OEIS no kit (D1, D1a, D2), montagem e auditoria cega dos kits (seções 1–6, menos o formato de resposta); as definições das categorias (seção 7), que passam a servir de vocabulário para descrever uma divergência, sem decidir o item.

#### (2) Leituras abertas

- **Janela fixa**, em UTC, com início inclusivo e fim exclusivo: de **19/01/2027, 15h00 UTC** (inclusive) a **09/02/2027, 15h00 UTC** (exclusive), 21 dias. Se o manifesto abaixo não estiver publicado até 16/01/2027, 15h00 UTC, ou se a avaliação de (7) mudar de data, todas as datas deste desvio andam juntas o mesmo número de semanas inteiras; cada adiamento é registrado com o motivo, e nenhum material muda por causa dele.
- **Material congelado.** Pelo menos 72 h antes do início, um manifesto é publicado (commit na main com execução do GitHub Actions, cujo horário de criação o GitHub registra): o SHA-256 de cada arquivo dos kits dos itens do piloto (os gerados pelo workflow, (7)), do texto de cada página de kit do site, do convite de (8) e de uma exportação das configurações do formulário de entrega (coleta de e-mail, edição depois do envio desligada, cópia ao respondente, perguntas). Nada disso muda durante a janela. Uma troca acidental fica registrada como incidente, com a hora, e as entregas feitas com o material trocado recebem a marca `texto_diferente_do_kit`; a janela não é prorrogada.
- **Quem lê:** qualquer pessoa, com a IA que quiser, em quantos dos itens do piloto quiser. A pessoa entrega o **link da conversa compartilhada** pelo formulário e, se quiser, um PDF ou print da conversa. O autor e agentes operados por ele não leem; ensaios do autor (por exemplo o teste de colagem de (7)) são publicados à parte, como ensaios, e não entram no registro nem na fila.
- **Registro de recebimentos durante a janela, sem conteúdo.** Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver). A linha não diz o item, a plataforma, o leitor nem o que a leitura achou. O total de entregas da janela fica visível; o total por item não.
- **Publicação no fechamento, com consentimento e com remoção de dados pessoais.** Em até 7 dias depois do fechamento da janela, publica-se tudo o que foi recebido (links, evidências salvas, PDFs e prints), **exceto o conteúdo de quem retirou o consentimento de publicação antes do fechamento**: dessa entrega fica só a linha do registro de recebimentos, com a marca `sem_consentimento_de_publicacao`, e as propostas dela não entram na fila de (4), porque ninguém de fora poderia conferi-las. O nome do leitor aparece só se ele autorizou no formulário; senão, um pseudônimo (`L-001`, `L-002`…, na ordem do registro). O e-mail informado no formulário não entra na publicação; nome, e-mail, telefone e dados de terceiros que aparecerem nas evidências passam pela checagem abaixo, que é manual e pode falhar.
- **Checagem obrigatória de dados pessoais, antes de publicar.** Cada conversa, PDF e print passa por uma checagem que remove nome, e-mail, telefone e dados de terceiros (inclusive o nome do próprio leitor, quando ele não autorizou); cada remoção é substituída pela marca do tipo (`[nome removido]`, `[e-mail removido]`, `[telefone removido]`, `[dado de terceiro removido]`). Para cada entrega publica-se a lista do que foi removido, por tipo e local (página, mensagem ou região da imagem), sem o conteúdo removido, e dois SHA-256: o do original (o mesmo do registro de recebimentos) e o do publicado. O link da conversa só é publicado se a página dele não tiver dado pessoal a remover, porque o Faros não pode editar a página da plataforma; se tiver, o link fica retido, isso é dito na entrega, e a conferência usa a evidência publicada com as remoções. O formulário avisa que a conversa será publicada e pede que o leitor não inclua dados pessoais nela; o aviso faz parte da exportação do formulário no manifesto. **Pedido de remoção, a qualquer momento:** qualquer pessoa pode pedir a remoção de um dado pessoal publicado, pelo e-mail do projeto (`farosscience@gmail.com`) ou por uma issue no repositório que diga só a entrega e o local, sem repetir o dado; o pedido é atendido na versão publicada e registrado na lista de remoções da entrega (data do pedido, tipo e local, sem o conteúdo e sem dizer quem pediu; a issue é pública e pode ligar a conta de quem a abre à entrega, o e-mail não). Limites: a checagem é manual, feita por quem registra, e pode falhar; versões anteriores que ficaram no histórico do repositório e cópias feitas por terceiros fogem do alcance do Faros; com o link retido, quem é de fora não confere a evidência contra a página da plataforma.
- **Nada é descartado; problemas viram marcas.** Toda entrega fica no registro de recebimentos, com as marcas que couberem, de uma lista fixa: `colado_nao_visivel` (o link não mostra o texto colado), `texto_diferente_do_kit` (o colado não é o texto do manifesto), `busca_web_visivel` (o link mostra busca na web ou página aberta antes da resposta), `viu_texto2_antes` (o leitor declarou ter visto o Texto 2 do item antes), `memoria_ou_projeto` (o leitor declarou memória ligada com conversa anterior sobre o Faros, ou conversa dentro de um Projeto com instruções sobre o Faros), `link_nao_abre`, `fora_da_janela`, `entrega_repetida` (mesmo link ou mesma conversa já entregue), `plataforma_nao_identificada`, `sem_consentimento_de_publicacao`. Marca é descrição, não punição: uma entrega marcada é publicada como as outras e as divergências dela continuam elegíveis por (3), porque uma divergência vale pelo que se consegue conferir nela, e não por quem a apontou. Há só duas exceções: `sem_consentimento_de_publicacao` (o conteúdo não é publicado e as propostas não entram na fila, como acima) e `fora_da_janela` (as propostas ficam publicadas como "Proposta — não investigada" e não entram na fila).
- **Limites de completude, declarados.** O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão. Conversas que o leitor gerou e não entregou não são observáveis. Uma pessoa com várias contas pode entregar várias leituras. Instruções privadas (memória, configurações da conta) e respostas regeneradas podem não aparecer no link.

#### (3) Registro de divergências

- **Unidade:** a **proposta de divergência**, isto é, cada item do bloco `DIVERGÊNCIAS` (ou `DIVERGENCES`, na versão em inglês) da resposta da etapa 1 (formato do Texto 1, FASE B): o formato pedido no kit. Uma divergência citada fora desse formato (num apontamento livre, por exemplo) fica na leitura publicada, mas não vira item do registro de divergências nem entra na fila. Toda proposta é **preservada como enviada**, com o texto literal, o link da entrega e o pseudônimo ou nome; nada é reescrito, fundido ou cortado no registro, **com duas exceções**: (i) trecho com dado pessoal removido pela checagem de (2) fica com a marca do tipo no lugar do que saiu, com a lista das remoções (tipo e local, sem o conteúdo) e o SHA-256 do texto como enviado e do publicado; (ii) de entrega sem consentimento de publicação fica só a linha do registro de recebimentos, sem as propostas.
- **"Localizável", critério público e conferível por script:** a proposta cita (i) um trecho literal da entrada da OEIS, tal como está no kit (D1a), e (ii) quando houver, um trecho literal do Lean, tal como está no kit; e diz em uma frase o que muda. Os trechos são conferidos por comparação de texto (espaços e quebras de linha normalizados; símbolos preservados) contra os arquivos do kit no manifesto. **O script confere só a presença:** dos trechos literais no material do kit (ou da marca "sem correspondente formal") e de uma frase do que muda. Ele **não julga** se a frase explica a mudança, se a falta de correspondente formal procede nem se a divergência é real; esse julgamento só acontece na investigação ((5), (6)). Uma hipótese ou condição que a conjectura tem e o Lean não tem é marcada **"sem correspondente formal"** no lugar do trecho do Lean; o trecho da OEIS continua obrigatório. **Elegível para a fila** = localizável, entregue dentro da janela e com consentimento de publicação. A resposta "NENHUMA DIVERGÊNCIA ENCONTRADA" (ou "NO DIVERGENCE FOUND") é registrada como tal e não é proposta.
- **Agrupamento mecânico.** Cada proposta elegível entra na fila sozinha, como um grupo de uma. Duas ou mais propostas do mesmo item só se juntam num grupo da fila se citarem **exatamente os mesmos trechos literais** do original e do Lean (ou o mesmo trecho do original e, as duas, "sem correspondente formal"), comparados por script depois da normalização de cima (`scripts/divergencias.py`); o id do grupo é derivado do conteúdo: `G-` seguido do SHA-256 do estudo, do item e dos trechos literais normalizados que definem o grupo (o do original e o do Lean, ou "sem correspondente formal"), separados por quebra de linha. Quem refizer obtém o mesmo id, e a ordem de chegada não muda o id nem, portanto, a posição do grupo na fila de (4). Ninguém decide o agrupamento da fila, e qualquer pessoa o refaz com o script. Qualquer outro agrupamento (por exemplo, propostas que apontam a mesma divergência por trechos diferentes) é **só descritivo**: publicado à parte, com a justificativa, contestável, e **não muda a fila**. A proposta original nunca deixa de existir no registro.

#### (4) Fila e capacidade

- **Fila congelada antes da aleatoriedade.** Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions. A ordem sai da rodada **6917726** do drand (cadeia padrão da League of Entropy, `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`, 18/02/2027, 15h00 UTC; se as datas andarem por (2), a rodada anda junto, 20.160 rodadas por semana), com a assinatura BLS verificada no Actions como no sorteio (seção 5; aqui com duas implementações, como no da PAP-01). Cada grupo recebe a ordem SHA-256(`randomness` + id do grupo); a fila é a ordem crescente. Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair.
- **Capacidade fixa:** investigam-se **exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5**. Orçamento por investigação, fixado agora: **4 horas de trabalho registradas e 21 dias corridos** a partir do início, que é no máximo 7 dias depois da rodada. Esgotado o orçamento sem conclusão, o resultado é **inconclusiva**, que é resultado legítimo e publicado como os outros.
- **Não investigadas ficam públicas** como **"Proposta — não investigada"**, com o texto como enviado. Qualquer pessoa de fora pode investigá-las pelo mesmo processo de (5) e (6) e publicar o resultado; o Faros registra essa investigação com a autoria dela.
- **Risco de inflar a fila, declarado.** O drand garante que a ordem é aleatória, não que a população da fila é íntegra: quem produzir muitas propostas distintas (por exemplo com várias contas, ou pedindo à IA divergências artificiais) aumenta a chance de ter uma investigada. O agrupamento mecânico só junta propostas que citam os mesmos trechos; propostas que apontam a mesma divergência por trechos diferentes entram como grupos separados. O risco fica como limitação.

#### (5) Estados de cada divergência (dimensões separadas)

| Dimensão | Valores | Regra |
|---|---|---|
| estado | não investigada / em investigação / concluída | concluída só com justificativa estruturada e revisão adversarial publicadas (6) |
| resultado | confirmada / rejeitada / inconclusiva | só existe quando o estado é concluída |
| força | argumentada / formalmente demonstrada | só para confirmada ou rejeitada; "formalmente demonstrada" exige prova reproduzível (Lean, com o commit e a versão), **com as premissas interpretativas declaradas** (por exemplo, como cada termo da conjectura foi formalizado na prova da divergência) |
| contestação | nenhuma / contestada | pode coexistir com qualquer estado; cada contestação fica publicada com o link |

Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas. Um item com uma divergência confirmada é descrito como "divergência confirmada (força X) entre a conjectura e o Lean", com a categoria da seção 7 quando ela couber, sem virar "não fiel" por voto, e sem dizer que a resolução anunciada está errada (seção 7: a prova de um enunciado mais forte resolve a conjectura).

#### (6) Autoridade editorial, declarada como limitação, com três controles

Quem atribui estado, resultado e força é o Faros (o autor, L. Z. C., com Claude). Isso é autoridade editorial, e fica declarado como limitação do piloto: não há terceiro revisor institucional independente. Três controles:

1. **Justificativa estruturada obrigatória** para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas.
2. **Revisão adversarial por outro modelo** (de família diferente de Claude) **em conversa nova**, sem memória nem histórico do debate, iniciada pelo autor a cada investigação, **em duas etapas**: primeiro, o trecho da OEIS, o Lean e a divergência proposta, **sem a conclusão do Faros**, pedindo análise independente (contraexemplos, ambiguidades, erros de interpretação); depois, a investigação do Faros, pedindo crítica adversarial do argumento. As duas etapas são publicadas integralmente, com o modelo, a data e as instruções usadas. Se a segunda etapa contradisser a primeira, a mudança tem de ser justificada, e a justificativa é publicada. A revisão por outra IA é controle de qualidade, não revisão independente institucional.
3. **Reabertura permanente com histórico.** Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo, com o mesmo orçamento de (4); o histórico de estados, com datas e justificativas, nunca é apagado. Reaberturas não consomem as 5 vagas.

#### (7) Escolha de até 3 itens do piloto

- **Ordem:** intercalar começando pela PAP-01: 1º item = PAP-01, 2º = LTS-01, 3º = PAP-01. Dentro de cada estudo, na ordem do próprio sorteio (aqui, a posição no `sorteio.txt`: A1 a A10, nessa ordem; na PAP-01, A1, A3, A4, A6, A8, A9, A12, A13, A17, A18), vale o primeiro item cujo kit cumpre **todos** os critérios de "pronto" e que ainda não foi escolhido.
- **Critérios de "pronto" (lista fixa):** (P1) **kit gerado pelo workflow** do estudo (`lts01-kits.yml`) numa execução na main a partir do **commit X**, o primeiro commit da main que traz o kit-modelo de leituras abertas (Texto 1 sem voto); se o kit-modelo mudar depois, X passa a ser o commit da mudança e os kits são regerados; os arquivos do kit batem com o `SHA256SUMS` dessa execução; (P2) **auditoria cega aprovada** do kit gerado em X (relatório com a linha exata `VEREDITO: aprovado`, como na porta atual do gerador); (P3) **recibo conferido**: os valores de `python scripts/gerar_site.py --recibo <kit>` batem com o texto do kit gerado em X, conferência registrada; (P4) **teste de colagem visível em ≥2 plataformas**: o texto de "Copiar tudo" do kit, colado numa conversa nova em pelo menos duas plataformas de fornecedores diferentes, com link compartilhado em que o colado aparece inteiro; links publicados como ensaio do autor.
- **Data da avaliação, fixada agora:** **12/01/2027, 15h00 UTC**, ou, se a auditoria única não tiver aprovado este desvio até lá, o 7º dia depois do commit da aprovação na main, às 15h00 UTC (e então as datas de (2) e (4) andam por semanas inteiras, como lá). Avalia-se o estado registrado no repositório naquela hora; o que ficar pronto depois não entra no piloto. Se um estudo não tiver item pronto, a vaga dele passa ao próximo item pronto do outro estudo, na ordem do outro estudo, e isso é declarado; se houver menos de 3 itens prontos, o piloto abre com os que houver; com nenhum, não abre, e a avaliação se repete 14 dias depois, no máximo três vezes; se na terceira repetição ainda não houver item pronto, o piloto não abre por este desvio, e isso é registrado. Os itens que não forem escolhidos não entram neste piloto; nada aqui promete abri-los depois.
- **Viés declarado:** a preparação dos kits ainda pode pesar (um kit mais difícil de montar fica pronto depois). A ordem do sorteio e a lista fixa reduzem a escolha, não a eliminam.

#### (8) Recrutamento documentado

- **Amostra de conveniência, autosselecionada, declarada.** Os leitores não representam nenhuma população.
- **Cotas por competência declarada pelo leitor no formulário**, como meta inicial, não como condição: familiarizados com Lean 3; estudantes ou pesquisadores de matemática 3; programação ou lógica 2; interessados em IA sem especialização formal 2. A competência é autodeclarada e o relatório diz quantas leituras vieram de cada grupo.
- **O mesmo convite para todos**, publicado no manifesto antes da janela, sem sugerir resultado, sem mencionar suspeita sobre nenhum item e sem dizer o que outras leituras acharam. Texto: *"O Faros está abrindo leituras de até três enunciados matemáticos formalizados em Lean. Em cada um, você cola um texto pronto na IA que preferir, ela compara o enunciado em Lean com o enunciado original e aponta, se encontrar, diferenças com o trecho exato. Não há voto nem resposta certa esperada. Em até 7 dias depois do fechamento, as leituras são publicadas, com o seu nome só se você autorizar; antes, removemos nome, e-mail, telefone e dados de terceiros, mas a checagem é manual e pode falhar, e qualquer pessoa pode pedir remoção a qualquer momento (farosscience@gmail.com); quem retirar o consentimento antes do fechamento não tem a leitura publicada. A conversa será publicada: não coloque dados pessoais nela. Janela: de [início] a [fim] (UTC). Página: [link]."*
- **Canais registrados:** cada lugar onde o convite foi postado ou enviado (rede, grupo, lista, pessoa convidada diretamente, sem dado pessoal de quem não autorizou), com a data, fica numa lista pública; vínculos declarados pelos leitores (por exemplo, conhecer o autor) ficam na publicação de (2).

#### (9) Métricas do piloto

Pré-registradas na FAR-01 (`analises/FAR-01/PREREGISTRO.md`, adendo de 15/12/2026): taxa de conclusão, tempo por leitura, propostas localizáveis, custo de investigação e propostas que a revisão adversarial deu como reais e o editor rejeitou (discordância entre avaliações, não prova de erro), com as definições de lá. São descritivas e não decidem nada sobre os itens.

#### (10) Promessa pública (e só isso)

"Em até 7 dias depois do fechamento, o Faros publica as leituras recebidas na janela, com o nome do leitor só se ele autorizar, exceto o conteúdo de quem retirou o consentimento antes do fechamento. Antes de publicar, remove nome, e-mail, telefone e dados de terceiros; a checagem é manual e pode falhar, e qualquer pessoa pode pedir remoção a qualquer momento (farosscience@gmail.com), pedido que é atendido e registrado. Publica também um registro de cada proposta de divergência registrada no formato pedido no kit, com o estado de cada uma; uma divergência citada fora desse formato fica na leitura publicada, mas não vira item do registro nem entra na fila. A fundamentação e as revisões existem para as divergências concluídas; as não investigadas aparecem só com o texto como enviado. Não declara nenhum enunciado fiel, não estima taxa de erro e não garante a independência dos leitores, a unicidade das pessoas, a completude do que foi recebido nem a correção das conclusões editoriais, que podem ser contestadas e reabertas."

Qualquer afirmação pública sobre este estudo que a auditoria única apontar como insustentável sai do texto antes da abertura. **O prazo não prevalece sobre a honestidade:** se para cumprir uma data for preciso afirmar mais do que as evidências sustentam, a data muda.

**Correções da auditoria única, rodada 1 (acréscimo de 15/12/2026, 20h38 em Brasília (23h38 UTC)).** A rodada 1 (`analises/LEITURAS-ABERTAS-auditoria.md`, "Respostas — rodada 1", sobre o commit `7194cfa`) reprovou pela regra fixada (GPT marcou as exigências 3 e 5 como não cumpridas e os três apontaram afirmações insustentáveis). O desenho não mudou; o texto foi corrigido assim, aqui, no desvio PAP-01 D8, no `AUDITAR.md`, no `AMEACAS.md`, no adendo da FAR-01, no `scripts/divergencias.py` e no site (pt e en):

- (a) Consentimento sem contradição: publica-se tudo o que foi recebido, exceto o conteúdo de quem retirou o consentimento antes do fechamento (fica só a linha do registro; as propostas não entram na fila); "toda entrega... continua publicada", "só a marca `fora_da_janela` tira da fila", "tudo é publicado", "toda leitura é publicada" e "cada divergência apontada" foram reescritos; o prazo é "em até 7 dias depois do fechamento".
- (b) Dados pessoais dentro das evidências: checagem obrigatória antes de publicar, lista de remoções por tipo e local, SHA-256 do original e do publicado, link retido quando a página tem dado pessoal, aviso no formulário (item (2)).
- (c) Agrupamento da fila mecânico, por trechos idênticos, conferido por script; outros agrupamentos só descritivos, sem efeito na fila (item (3)).
- (d) "Localizável": o script confere só a presença dos trechos literais e da frase; não julga se a frase explica a mudança, o que só acontece na investigação (item (3)).
- (e) Itens: "até três", com o que acontece se houver menos de três ou nenhum, e sem promessa sobre os outros (item (7), convite de (8), site).
- (f) Registro de divergências: fundamentação e revisões existem para as concluídas; as não investigadas aparecem só com o texto como enviado (promessa acima e site).
- (g) FAR-01: a métrica passou a se chamar "propostas que a revisão adversarial deu como reais e o editor rejeitou (discordância entre avaliações, não prova de erro)"; tempo por leitura só pelo que o leitor declarar; convites diretos que viraram entrega só entre os que se identificaram ou declararam vínculo.
- (h) `AMEACAS.md`: "fechado" só quando qualquer pessoa consegue verificar com os dados publicados, senão "mitigado"; as linhas do acréscimo de 15/12 foram revistas por essa regra, e a frase sobre o horário passou a dizer que ele decide se a entrega está na janela.

O mesmo pedido fixo volta aos três auditores sobre a versão corrigida.

**Correções da auditoria única, rodada 2 (acréscimo de 15/12/2026, 21h30 em Brasília (00h30 UTC de 16/12)).** A rodada 2 (`analises/LEITURAS-ABERTAS-auditoria.md`, "Respostas — rodada 2", sobre o commit `842214b`) reprovou pela regra fixada: GPT marcou 12 de 12 e apontou 6 afirmações insustentáveis; Gemini e Sabiá aprovaram (12 de 12, nenhuma afirmação). Toda afirmação apontada foi corrigida assim, aqui, no desvio PAP-01 D8, no `AUDITAR.md`, no `AMEACAS.md`, no adendo da FAR-01, no `scripts/divergencias.py` (com testes), no cabeçalho do `analises/LEITURAS-ABERTAS/divergencias.yaml` e no site (pt e en):

- (a) "Sem dados pessoais" e "o e-mail nunca é publicado" saíram (item (2), convite de (8), promessa acima, `AUDITAR.md`, `AMEACAS.md` R11/CE05/CE09/R14, site): no lugar, o procedimento real (removemos nome, e-mail, telefone e dados de terceiros antes de publicar; a checagem é manual e pode falhar) e o pedido de remoção a qualquer momento, pelo e-mail `farosscience@gmail.com` ou por issue que não repita o dado, atendido na versão publicada e registrado, com o limite do histórico do repositório e das cópias de terceiros.
- (b) "Toda proposta é preservada como enviada" ganhou as duas exceções: trechos com dado pessoal removido (marcados, com a lista do que saiu e os dois SHA-256) e entregas sem consentimento (só a linha do registro) (item (3)); o script recusa no registro proposta de entrega sem consentimento e confere as remoções.
- (c) "Cada divergência apontada" virou "cada proposta registrada no formato pedido no kit": uma divergência citada fora do formato fica na leitura publicada, mas não vira item do registro nem entra na fila (item (3), promessa acima, site). O caminho que transformava um apontamento livre em proposta, copiando os campos, saiu.
- (d) Erro de desenho corrigido: o id do grupo vinha da primeira proposta, na ordem do registro, e a ordem da fila é SHA-256(`randomness` + id), então a ordem de chegada mudava a posição na fila. Agora o id é derivado do conteúdo (item (3)); `scripts/divergencias.py` calcula assim, ordena grupos e propostas por id e ganhou `ordem_da_fila`; os testes conferem que o mesmo conjunto de propostas, em todas as ordens de chegada, dá a mesma fila. A frase do `AMEACAS.md` sobre a ordem de chegada passou a dizer exatamente o que ela não decide.
- (e) "Antes de qualquer leitura" virou "antes de qualquer leitura registrada ou conhecida pelo projeto", com a conferência que foi feita e o que ela não alcança (cabeçalho deste desvio e adendo da FAR-01).

O mesmo pedido fixo volta aos três auditores sobre a versão corrigida (rodada 3).

O que o resultado não diz, além da seção 10: nada sobre a fração de enunciados fiéis entre os 2.345 da população; nada sobre itens fora do piloto; uma divergência confirmada diz respeito ao enunciado e à conjectura identificada (seção 6), não ao Left to Solve em geral, e não quer dizer que a resolução anunciada esteja errada; "nenhuma divergência confirmada" não quer dizer fiel.

Ameaças: `AMEACAS.md`, acréscimo de 15/12/2026, ~19h50 ("Leituras abertas").
