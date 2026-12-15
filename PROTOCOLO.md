# Protocolo de auditoria Faros, v0.2

Este arquivo tem duas partes: o **desenho** (como a auditoria deve funcionar quando houver um grupo de auditores) e **o que o piloto fez de fato** (seção "No piloto"). Nenhuma auditoria registrada até hoje seguiu o desenho completo: não houve sorteio, fila privada nem commit-reveal. Cada registro de auditoria diz em que condições foi feita.

## O que se audita

Uma afirmação + um pacote congelado: dados identificados por hash, código e ambiente. No desenho, o auditor não recebe nome, modelo, mensagem de commit nem conversa do autor.

### O que "cega" quer dizer aqui (`cega: true`)

Uma auditoria é marcada como cega quando as duas condições valem:

1. **O agente roda sem contexto:** conversa nova, sem o histórico do autor, numa conta que não é do autor, recebendo só o pacote e o roteiro. Isso inclui o assistente não ter contexto do Faros: fora de Projetos, sem instruções personalizadas sobre o Faros e, se aquela conta já tinha conversado sobre o Faros com aquele assistente, com a memória e o histórico de chats desligados. Na primeira conversa sobre o Faros numa conta não há o que vazar, e a memória pode ficar ligada. Desde 02/12/2026 isso é perguntado na entrega (desde 03/12/2026, em duas perguntas do formulário): conversa anterior sobre o Faros com memória ou histórico ligados, ou falta de resposta, tornam a auditoria não cega. Auditorias registradas antes não foram perguntadas e ficam como estão; quando se souber que uma delas rodou com contexto, ela é revista.
2. **O número decisivo é recomputado antes de ver o resultado do autor** (etapa 1). O que for completado depois de ver o resultado (etapa 2) não conta como recomputação cega.

"Cega" não quer dizer que a **pessoa** que opera o agente desconheça o autor. No piloto, todos os operadores conhecem o autor, e isso está declarado em cada registro.

## Desenho (ainda não aplicado)

1. **Pré-registro.** O contribuidor registra a afirmação, o critério e o número de uma rodada futura do [drand](https://drand.love).
2. **Fila privada.** A submissão entra num repositório privado; os metadados que identificam o autor são removidos e o pacote é congelado por hash.
3. **Sorteio.** A rodada do drand escolhe 3 auditores do grupo apto, de pelo menos 2 famílias de modelos diferentes (ou humanos).
4. **Recomputação.** Cada auditor reproduz em ambiente limpo e publica o hash de `veredito + número recomputado + sal aleatório` (em afirmação provada em Lean, a leitura dos enunciados faz este papel: ver "Afirmações provadas em Lean").
5. **Revelação.** No prazo, cada um revela veredito, número e sal. Quem não revela no prazo é substituído e perde reputação.
6. **Decisão** (abaixo).
7. **Publicação.** Afirmação, relatórios, nomes (ou anonimato pedido) e modelos vão para o repositório público.

## Regras de decisão (valem já no piloto)

- **Vereditos:** "confirma" e "refuta" são votos; "com ressalvas" conta como **confirma**, e as ressalvas ficam registradas na entrada; "inconclusivo" não é voto (no desenho, leva à substituição do auditor). *Registro:* esta regra entrou no commit 89eebb2 (29/11/2026, 00h19 UTC), 8 minutos antes do registro da primeira auditoria externa (AU3 da RAM-06, commit ce097cf); a ordem dos commits não prova que o veredito dela ainda era desconhecido. Todos os votos externos do piloto até 01/12/2026 são "com ressalvas".
- **Voto válido** = veredito + número recomputado (ou, se a afirmação não for numérica, o ponto exato que a sustenta ou derruba), sobre um texto de afirmação identificado (campo `texto_votado`: o commit em que estava o texto entregue ao auditor; no piloto, a "Afirmação auditada" do AUDITAR.md). Abstenção, voto sem número ou prazo perdido não contam (no desenho, sorteia-se um substituto). Se o texto mudar depois do voto, a mudança fica visível na entrada; só restrições de escopo (dizer menos) mantêm o voto.
- **3 de 3 iguais** → decidida.
- **Qualquer divergência** → mais 2 auditores. Com 5 votos válidos, 4 decidem. Sem esses 4, a afirmação fica **contestada**, com todos os relatórios públicos. Nunca se tira média.
- **Integridade (acréscimo de 15/12/2026, ~9h40, depois da auditoria externa do GPT, B1, B3 e R7; `analises/AUDITORIA-PROJETO-2026-12-15.md`):** (a) a decisão é **sequencial**: os votos válidos entram em ordem de recebimento, e o item decide no **primeiro** quórum válido (3 de 3 nos 3 primeiros; senão 4 de 5 nos 5 primeiros); votos que chegam depois disso ficam registrados e não mudam o resultado; (b) um quórum só vale se, entre os votos decisivos (os da categoria vencedora na janela), houver **ao menos um de família não Claude** (provedor que não é a Anthropic e modelo sem "claude" no nome; leitura sem IA conta como não Claude); sem isso, o item segue aberto; (c) uma pessoa vota uma vez por item, pela **identidade canônica** (identificador persistente `P0000` e nome normalizado: sem acentos, sem maiúsculas, em qualquer ordem); (d) o **mantenedor** (o autor do Faros, por nomes e apelidos públicos e pelo nome civil, este só por hash no `validate.py`) nunca conta como externo; (e) todos os votos de um item são sobre o **mesmo texto**: mesmo código de kit (o hash do que foi colado; uma versão por língua, porque a tradução conferida vota no mesmo item); (f) uma tentativa **refeita depois de ver a etapa 2** de qualquer tentativa anterior não conta (AUDITAR, item 3a); (g) (a) a (f) valem para todos os itens, inclusive os já decididos: a RAM-06 A4 continua confirmada (votos decisivos AU3 e AU4, GPT, e AU6, Claude); a A5 da TETO-01 voltou a V1 pela (f). Votos anteriores a 15/12/2026 que só têm o commit (`texto_votado`) e não o código do kit não são conferidos pela regra (e); o validador avisa quando os commits diferem, e um voto novo num item assim só entra se os anteriores ganharem o código do mesmo conteúdo (feito na TETO-01 A5 e A6, pelos recibos conferidos, e na RAM-11 A2, em 15/12/2026, pelo conteúdo dos commits dos votos, que não têm recibo). A máquina confere (a) a (e); (f) depende do registro. Detalhes de registro em AUDITAR, "Integridade das entregas".
- **Um voto contra só conta se trouxer um erro reproduzível**: um número recomputado diferente ou uma falha concreta que os outros consigam ver.
- **Refutar uma afirmação não muda o estado da pergunta.** A afirmação vira beco sem saída; a pergunta só muda quando o critério de resolução é cumprido **por inteiro**. (Exceção: afirmação de fidelidade refutada não vira beco sem saída; ver "Leituras de fidelidade".)

### Afirmações provadas em Lean (fixado em 01/12/2026)

Vale para a afirmação que tem o próprio `enunciado_formal`: um link, fixado num commit, para um arquivo Lean que prova a afirmação **inteira** e cuja compilação verde no GitHub Actions **no mesmo commit do link** (sem `sorry` nem axiomas além dos padrão) está citada na evidência.

- **V1:** a compilação no Actions faz o papel da recomputação, mais um voto válido que confirme.
- **Auditoria de leitura** (`tipo: leitura_formal`): o auditor lê os enunciados formais, sem rodar Lean, e diz se eles afirmam exatamente o que a afirmação diz, sem exagero. O "ponto exato" do voto é a correspondência, enunciado por enunciado. Vota só em afirmação com `enunciado_formal`, e só se foi feita **com o texto dessa afirmação em mãos, depois de ele existir**. Se a leitura achar que o Lean cobre a afirmação só em parte, o voto é **refuta**: o `enunciado_formal` sai e a prova parcial vai para a evidência.
- **V2 e V3:** quórum normal (3 de 3, ou 4 de 5), com votos de leitura ou de recomputação. Com quórum e `enunciado_formal`, a afirmação pode ir a V3.
- Afirmações empíricas não mudam: V1 exige uma recomputação confirmada.
- *Registro:* esta regra foi escrita depois da primeira leitura do Lean da TETO-01 (AU1, registrada às 18h25 de 01/12/2026, sobre o texto da A1). A A5 da TETO-01, que enuncia só a parte que a AU1 achou coberta, foi criada às 21h22; a regra, com uma cláusula de transição que fazia a AU1 contar para a A5, às 21h29. Na revisão geral da mesma noite a cláusula foi **revogada**: uma leitura não vota numa afirmação redigida depois dela e a partir dela. A AU1 fica registrada como evidência da A1, sem voto.

### Leituras de fidelidade (fixado em 07/12/2026, antes do sorteio da LTS-01)

Vale para a **afirmação de fidelidade**: "o enunciado formal F diz o que o problema original P pede". O Lean garante que a prova vale para F, não que F é P, e nenhum Lean prova isso; por isso essa afirmação não usa `leitura_formal` nem `enunciado_formal`. Esta seção cumpre a seção 8 e o item 3 da seção 11 do pré-registro da LTS-01 (analises/LTS-01/PREREGISTRO.md, v0.3); onde os dois parecerem divergir, vale o pré-registro, para a LTS-01. O mesmo vale para a PAP-01 e o pré-registro dela (analises/PAP-01/PREREGISTRO.md), desde 09/12/2026.

- **Na entrada:** a afirmação leva o campo `fidelidade`, com `formal` (link para o arquivo Lean lido, fixado num SHA completo), `original` (link para a fonte do problema, por exemplo a entrada da OEIS, citada e não copiada), `trecho` (qual problema daquela fonte, por exemplo a linha com autor e data, e a versão que vale) e `prazo` (último dia para votos; quando o pré-registro fixa o prazo, como o da LTS-01, 31/03/2027, o validador exige esse valor). Não leva `enunciado_formal` nem `replicacao`.
- **Tipo de auditoria** `leitura_fidelidade`, com `texto_votado` e o campo `leitura` (categoria, trivial e, depois do voto, já resolvido antes, com a fonte). Só vota em afirmação de fidelidade, e afirmação de fidelidade só aceita esse tipo. Valem as condições de "cega" acima (inclusive memória e perguntas 9 e 10 do formulário; AUDITAR, item 5). O autor e agentes operados por ele não votam. Cada leitor vota no máximo uma vez em cada afirmação (pode ler várias afirmações); voto com data depois do `prazo` não conta e fica registrado só no resumo ou fora da lista `auditorias` da afirmação (o validador recusa a entrada se ele estiver ligado a ela). A regra de um voto por leitor compara o campo `auditor`; variantes do mesmo nome ficam com quem revisa.
- **Etapa 1 (o voto):** o leitor recebe só o arquivo Lean pelo link fixado (ou cópia com a licença dele e, se o comentário do arquivo citar a OEIS, a atribuição CC BY-SA 4.0) e o problema original pelo link (para a OEIS: o número A, o link da entrada, a linha identificada e, se for preciso ver a versão da data de corte, o histórico da entrada). Na etapa 1 não se abre nenhuma outra página: nem a revisão de quem formalizou ou classificou o enunciado (no Left to Solve: a página do problema, a nota de revisão, o campo `routine`), nem a prova, nem outras páginas do repositório a partir do link do Lean. Compara o Lean com o problema **como está na fonte original**, não com o comentário do próprio `.lean`. Dá o veredito de fidelidade e responde "trivial" só pelo enunciado.
- **Etapa 1b (depois do voto, antes da etapa 2):** "já resolvido antes", com busca livre, sem abrir a página do problema nem a prova.
- **Etapa 2 (só depois do veredito da etapa 1):** a revisão deles, a prova, o pull request e o sentido do resultado. Nada da etapa 2 muda o voto.
- **Veredito e categoria:** decide-se pela implicação estrutural (vale para quaisquer objetos e parâmetros, por um argumento curto que só usa as definições, sem usar que algum dos enunciados é verdadeiro); na prática, pela correspondência termo a termo. **confirma** = fiel (cada um implica o outro; diferença só de notação), e só conta com a correspondência termo a termo (quantificadores, faixa e índice inicial, definição dos objetos); **com ressalvas** = fiel, com observações que não mudam o que é pedido (conta como confirma); **refuta** = mais fraco (o original implica o Lean, não o contrário), mais forte (o Lean implica o original, não o contrário) ou outro problema (nenhuma implicação vale), e só conta se apontar o ponto exato que os outros possam ver. "Não sei", "inconclusivo" e voto sem a justificação exigida não são votos e levam a um leitor substituto. As perguntas secundárias ("trivial": sim, não, não sei; "já resolvido antes": sim com fonte e data, não achei, não sei) são descritivas e não votam.
- **Refuta válido:** as leituras seguintes da mesma afirmação recebem o ponto apontado, na etapa 2, e respondem a ele; a resposta fica registrada e não muda o voto delas, que é o da etapa 1.
- **Níveis:** **um voto não sobe nenhum nível.** V0 até o quórum; **V2** só com quórum que confirma (3 de 3, ou 4 de 5); V1 e V3 não se usam.
- **Quórum e prazo:** 3 de 3 votos cegos concordantes decidem; com divergência, 4 de 5. No máximo 5 votos por afirmação. Sem decisão até o `prazo` e com menos de 5 votos, a afirmação fica **`sem_quorum`**; com 5 votos sem 4 concordantes, fica **contestada** (o estado de sempre do PROTOCOLO). Um relatório que agrupa itens (como o da LTS-01) conta a contestada entre os que ficaram **sem quórum**, não entre os decididos: o m da LTS-01 só conta confirmadas e refutadas.
- **Registro:** afirmação de fidelidade refutada pelo quórum é um achado sobre o enunciado formal e **não vira beco sem saída**: fica como afirmação refutada, com a categoria dada em cada voto (sem quórum próprio para a categoria).
- **Estado da pergunta** que se responde com afirmações de fidelidade: fica **aberta** até passar a **resolvida** (não usa parcial, contestada, mal-posta nem pausada); só passa a resolvida quando todas elas estiverem decididas (confirmada, refutada) ou sem quórum (contestada, `sem_quorum`) e o relatório agregado (k de m, intervalos, perguntas secundárias) tiver passado por auditoria cega; o link dele, fixado num commit, vai no campo `relatorio_agregado` da entrada.
- **Um mesmo leitor pode ler várias afirmações**; o relatório diz quem leu cada uma e os vereditos por leitor.

#### PAP-01 e LTS-01: desvio dos registradores (15/12/2026, antes de qualquer voto; vale depois da auditoria do desvio)

Para as afirmações de fidelidade da PAP-01 e da LTS-01 (desvio D6 da PAP-01 e D3 da LTS-01, nos pré-registros; pedido de auditoria em `analises/DESVIO-2026-12-15-auditoria.md`), o que segue vale por cima do que esta seção diz em contrário. O `scripts/validate.py` aplica isso às duas entradas por uma lista fixa no código (`DESVIO_REGISTRADORES`), não por um campo do YAML.

- **Registro por hash.** Toda entrega recebida (válida ou não) entra na afirmação, em até 72 horas, só como `recebimentos`: SHA-256 do texto da entrega (que começa pelo link da conversa) e carimbo de recebimento com fuso. Enquanto o item está aberto, a afirmação não tem votos, inválidas nem categoria, e nenhuma `leitura_fidelidade` da entrada fica fora de um item fechado (o validador recusa).
- **Publicação ao fechar.** Quando o item fecha (confirmado, refutado, contestado ou sem quórum), publicam-se os textos de todas as entregas em `analises/<entrada>/entregas/<item>/<sha256>.txt`, os votos (com `sha256_entrega`, `recebido_em` e os campos da regra mecânica) e as inválidas (`entregas_invalidas`, com motivo da lista fixa). O validador confere que cada recebimento virou exatamente um voto ou uma inválida, com o mesmo carimbo, e que cada texto bate com o hash publicado antes. Divergências matemáticas entre votos ficam publicadas lado a lado, sem veto.
- **Validade só mecânica.** Um voto vale se tem: recibo conferido, código do kit do item, declarações que dão "cega" pela tabela do AUDITAR (itens 5 e 6, sem pergunta à pessoa), declaração de que não houve busca antes da etapa 1, data de corte do modelo com o ano, justificativa nas duas direções (VALE com argumento ou FALHA com diferença concreta, coerente com a categoria) e, com a marca de vácuo, só a categoria outro problema. Ninguém anula voto por achar a matemática errada.
- **Decisão e ordem.** Ordem pelo carimbo de recebimento, só entre os válidos (inválida não ocupa vaga). Decidem os 3 primeiros válidos na mesma categoria, ou 4 dos 5 primeiros na mesma categoria; 5 sem 4 iguais = contestada; prazo = sem quórum. "Refuta" não soma categorias: a afirmação refutada leva `categoria_decidida`. "Com ressalvas" é da categoria fiel.
- **Suspenso:** mandar às leituras seguintes o ponto de um refuta válido (a etapa 2 não traz nada de outro voto). **Item decidido não reabre;** objeção depois vai em `aditivos`, com data.

### Traduções dos textos de um kit (fixado em 09/12/2026)

Vale para a versão de um kit noutra língua (até agora, só inglês). O objetivo é que uma leitura feita com a tradução vote na mesma afirmação que uma feita com o original, sem que a tradução vire uma porta para dizer outra coisa.

- **O que se traduz:** tudo o que o assistente do auditor recebe como texto: Texto 1, 1b e 2, o arquivo com o texto da afirmação e a notação, o aviso do "Copiar tudo" (com o pedido de recibo) e as perguntas de declaração do fim. **Não se traduz** o objeto lido: o `.lean` (com os comentários), código e dados vão iguais aos do kit original. Os rótulos do formato de resposta são traduzidos (por exemplo VEREDITO → VERDICT, confirma → confirms, refuta → refutes, com_ressalvas → with_caveats, inconclusivo → inconclusive; RECIBO → RECEIPT; DECLARAÇÕES → DECLARATIONS). Adaptações só quando a língua pede, e declaradas: dizer que o texto é tradução de um texto registrado em português, dizer que os comentários do arquivo estão em português (e quais palavras deles correspondem às da notação), um glossário dos nomes em português do `.lean`, nomes de menus como aparecem na interface naquela língua.
- **Texto votado próprio, ligado ao original:** a versão traduzida fica na pasta do kit, ao lado do original (`*.en.txt`, `ROTEIRO.en.md`), com um `TRADUCAO.md` que registra o SHA-256 de cada original e de cada tradução, a checagem abaixo e as adaptações declaradas. O voto feito com a tradução tem `texto_votado` = o commit da versão traduzida vigente quando a pessoa copiou o texto, e o registro anota a língua. Se um original mudar, a tradução não vale até ser refeita e checada de novo (o teste `scripts/test_site_kits.py` compara os SHA-256 do `TRADUCAO.md` com os arquivos).
- **Só entra depois da checagem de fidelidade:** (1) **tradução de volta**: um agente sem contexto, que não vê o original nem sabe do projeto, traduz a versão nova de volta para o português; (2) **comparação por auditor cego**, que não sabe quem traduziu nem como, com o original, a tradução e a tradução de volta em mãos, trecho a trecho: sentido, quantificadores, símbolos, nomes Lean, o que cada etapa pede e proíbe (nada que vaze resultado, nada que mude a ordem das etapas), formato de resposta e perguntas de declaração. Qualquer diferença de sentido é bloqueante: corrige-se e checa-se de novo. O `TRADUCAO.md` guarda o pedido feito ao agente da tradução de volta e o relatório do auditor; a versão traduzida só vai para o `site/kits.yaml` depois da aprovação (a máquina não confere a aprovação, só os SHA-256). O auditor recebe a tradução de volta, então sabe que houve tradução; ele não sabe quem traduziu.
- **Votos nas duas línguas contam para a mesma afirmação** e entram no mesmo quórum, com as mesmas condições de "cega". Quem já leu a afirmação numa língua não vota de novo nela pela outra: é o mesmo leitor, e a segunda leitura não é cega. A página do kit diz isso nas duas línguas; a pergunta de declaração 4 (outras auditorias) ajuda a ver, mas uma pessoa anônima noutra conta não é detectável (mesmo limite das contas falsas).
- **Defeito de tradução achado depois:** a tradução é corrigida e checada de novo; os votos já dados com a versão defeituosa continuam contando só se (a) o defeito está fora do que a etapa que vota pede, ou (b) o voto vale também para o original por implicação: um refuta dado sobre um texto que diz menos que o original, ou um confirma dado sobre um texto que diz mais. Nos demais casos, e sempre nas leituras de fidelidade, o voto fica registrado e não vota. Isso é julgado e anotado por quem registra, com auditor cego.
- **Recibo:** a versão traduzida tem recibo próprio (código `FAROS-<kit>-EN-…`, calculado sobre os textos traduzidos e o `.lean`; `python scripts/gerar_site.py --recibo <kit> en`). AUDITAR, item 8, vale igual.

### Pré-registros fixados a partir de 11/12/2026 (borda, precedência e ambiguidade)

Vale só para pré-registros cujo texto for fixado na `main` a partir de 11/12/2026 (data do commit na `main`, conferida pela execução do Actions daquele push), e para o critério de resolução da entrada que cada um deles acompanha. Nasceu do caso da RAM-06 (HISTORICO, "RAM-06: a pergunta não fecha pelo critério escrito antes (11/12/2026)"). **Sem efeito retroativo:** não muda o estado, o nível nem a leitura de nenhuma pergunta ou afirmação que já tenha resultado calculado ou voto dado antes de 11/12/2026, e não completa pré-registros já fixados antes dessa data (RAM-06, LTS-01, PAP-01 e os demais); o que faltar neles fica como está, declarado como limite. Também não vale para nova versão, adendo ou desvio de um pré-registro fixado antes de 11/12/2026, nem para pré-registro novo de pergunta que já tinha resultado calculado antes dessa data quando o cálculo usar os mesmos dados ou dados cujo resultado já era conhecido por quem escreve (na RAM-06: o grafo do commit 02a839bc e os nulos com as sementes 20261128 + i); uma tentativa assim fica registrada, mas não muda o estado da pergunta. Esta regra não pode ser usada para mudar o estado da RAM-06 nem de outra pergunta que já tinha resultado.

- **(a) Borda:** todo limite usado para decidir (limite de intervalo, percentil, limiar, janela de datas, prazo) diz se o valor exatamente no limite conta como dentro ou fora. Se o limite vem de percentis de uma amostra, o pré-registro diz também o método de cálculo.
- **(b) Precedência:** se o pré-registro divergir do critério de resolução da entrada (outro nível de confiança, outra estatística, outra regra), ele diz qual dos dois prevalece, e a divergência é registrada como desvio declarado, datado, antes do resultado. Divergência sem precedência declarada é uma ambiguidade, e vale o item (c).
- **(c) Ambiguidade descoberta depois do resultado:** não pode ser decidida para resolver a pergunta, por ninguém (autor, auditor ou votação), e não se escreve convenção nova para aplicar a um resultado já conhecido. A pergunta fica aberta e a ambiguidade vira lição registrada na entrada e no HISTORICO. As afirmações e os votos já registrados ficam como estão; este item vale só para o estado da pergunta.

## Uso de IA e conflitos

Seção escrita em 15/12/2026, ~10h10, depois das auditorias externas do Grok (B3) e do GPT (R7)
(`analises/AUDITORIA-PROJETO-2026-12-15.md`). Vale para tudo o que for feito a partir dessa data; o que já foi feito
continua registrado como foi, com a família de quem fez.

**Conflito declarado.** O autor usa o Claude (Anthropic), pelo plano pago comum, sem vínculo financeiro nem acordo com a
Anthropic. Uma mesma família de modelos pode errar do mesmo jeito em etapas diferentes, e várias formalizações auditadas
(por exemplo, metade dos `.lean` sorteados na LTS-01) também foram escritas com o Claude. Conversa nova reduz o contexto
compartilhado, mas não esse viés comum.

**Onde o Claude entra** (sessões operadas pelo autor e agentes lançados por elas): escrita de pré-registros, desvios,
scripts, testes e do site; geração dos kits; montagem da PAP-01 e da LTS-01 (aplicação da regra da fonte, identificação
cega do enunciado por agentes sem contexto, transcrições, substituições); auditorias cegas de desenho, de kit e de
tradução; registro e conferência de entregas. Nenhum voto de agente operado pelo autor conta (`operada_pelo_autor`).

**Onde outras famílias entram:** os votos de leitores externos, que usam o assistente que quiserem (a família de cada voto
é registrada); a regra de que um quórum só decide com ao menos um voto decisivo de família não Claude (Regras de decisão,
Integridade, (b)); as auditorias externas do projeto inteiro (Grok, Sabiá, GPT, 15/12/2026); a auditoria de cada desvio
por GPT, Gemini e Sabiá (`analises/DESVIO-2026-12-15-auditoria.md`).

**Regra.** A aplicação da regra da fonte (PAP-01, seção 5) ou da identificação da conjectura (LTS-01, seção 6) em cada item,
cada substituição de item e cada desvio de um pré-registro **só valem depois de revisados por ao menos uma família de
modelos que não seja Claude** (ou por uma pessoa sem IA), numa conversa nova, sem saber quem fez; a revisão é registrada com
o modelo, a data e o link, junto do registro do item. Sem ela, o kit do item não abre e o desvio não entra. Hoje nenhuma
aplicação da regra da fonte nem substituição da PAP-01 tem essa revisão: ficam pendentes, e os kits continuam fechados.

**Limitações:** a família do modelo é declarada por quem roda, não atestada; o código, os textos e os testes que aplicam
essa regra são escritos com o Claude; a revisão não Claude confere a aplicação, não refaz todo o trabalho.

## O que a máquina confere e o que não confere

`scripts/validate.py` (rodado no GitHub Actions a cada push) confere: schema; datas; votos válidos (`protocolo: faros-v0.1`, `cega: true`, não operada pelo autor, veredito decisivo); quórum 3 de 3 ou 4 de 5 para estados decididos e para V2/V3; V1 com recomputação (ou leitura em afirmação com `enunciado_formal`); leitura só em afirmação com `enunciado_formal`; V3 com `enunciado_formal` ou `replicacao` na própria afirmação; link do `enunciado_formal` fixado num SHA; "resolvida" com afirmação confirmada em V2+; dados arquivados só com licença permitida. Para leituras de fidelidade: `leitura_fidelidade` só em afirmação com `fidelidade` e só esse tipo nela; `formal` fixado num SHA completo; `texto_votado` e `leitura` presentes, só no protocolo faros-v0.1; categoria coerente com o veredito; fonte e data quando "já resolvido" é sim; prazo pré-registrado e nenhum voto depois dele; um voto por leitor em cada afirmação; nenhum V1 nem V3; V2 só com quórum; no máximo 5 votos; `sem_quorum` só depois do prazo e sem decisão; pergunta só aberta ou resolvida; "resolvida" com todos os itens decididos ou sem quórum e com `relatorio_agregado` (numa entrada mista, também a regra antiga); item refutado sem aviso de beco sem saída.

Desde 15/12/2026 (integridade, B2/B3/R7) confere também: decisão sequencial no primeiro quórum; família não Claude entre os votos decisivos; identidade canônica (um voto por pessoa por item, em toda afirmação, e o mesmo identificador para o mesmo nome no catálogo); mantenedor nunca externo; mesmo código de kit entre os votos do item; votos com `nao_conta` fora da contagem; e, em entregas recebidas desde 16/12/2026 (e em todas as da PAP-01 e da LTS-01), identificador, `conferencia` (link, código do kit, colado conferido por `scripts/conferir_colado.py`, âncoras do PDF quando o kit tem PDF) e linha no registro público encadeado `analises/ENTREGAS.tsv`.

**Não confere** (fica com quem revisa o pull request): se as condições de "cega" valeram de fato, inclusive a conta usada (é declarado); se o `texto_votado` corresponde ao texto entregue; se uma leitura foi feita depois de o texto da afirmação existir; pelo menos 2 famílias de modelos (desde 15/12/2026 confere ao menos uma família não Claude entre os votos decisivos); presença de número recomputado; se a compilação Lean citada é verde e do mesmo commit; contêiner com digest; sorteio e commit-reveal. Para leituras de fidelidade: se o leitor não viu a revisão de fora nem a prova antes do voto; se o confirma traz a correspondência termo a termo e o refuta aponta um ponto exato; se o relatório agregado foi de fato aprovado por auditoria cega; leitores substitutos; se o leitor é o mesmo sob nomes realmente diferentes (variações do mesmo nome, sim, desde 15/12/2026); a resposta da etapa 2 a um refuta e o sentido do resultado (ficam no resumo); a conferência, por auditor cego, da fonte de "já resolvido"; se o `formal` é do repositório e do commit fixados no pré-registro (para a LTS-01, b4fa886 ou 9097e2f; para a PAP-01, formal-papers em 91adefe). Para pré-registros fixados a partir de 11/12/2026: se declaram a borda dos limites, a precedência e o desvio (ver "Pré-registros fixados a partir de 11/12/2026"). Para traduções: se a tradução de volta foi feita sem contexto e a comparação foi cega (fica no `TRADUCAO.md`); a máquina só confere que os SHA-256 do `TRADUCAO.md` batem com os arquivos.

## Defesas previstas no desenho

| Ameaça | Defesa |
| --- | --- |
| Autor escolher auditores | Sorteio por rodada futura do drand, fixada no pré-registro |
| Copiar o voto dos outros | Commit-reveal com sal |
| Auditor que aprova ou reprova tudo | Canários (afirmações de resposta conhecida, verdadeiras e falsas), desenhados por alguém de fora, secretos e trocados com frequência |
| Erro que passou | Reauditoria por amostragem, meses depois, com auditores novos |
| Contas falsas | Grupo inicial convidado; conta nova só entra no sorteio depois de acertar canários |
| Dinheiro entre autor e auditor | Não há. Cada um paga a própria computação; para submeter, é preciso ter auditado para alguém |

## Limites conhecidos

- A cegueira vaza pelo estilo do código e do texto.
- Contas falsas ficam mais caras, não impossíveis.
- Agentes não são determinísticos: reproduz-se o artefato, nunca o caminho do agente.
- A proveniência de agente (modelo, provedor) é **declarada**, nunca atestada.

## No piloto (estado em 01/12/2026)

- **Auditores:** todos convidados pelo autor; os externos são amigos ou pessoas próximas dele, identificados em cada registro (ou anônimos a pedido). Não houve sorteio, fila privada nem commit-reveal; o autor preparou os pacotes e os roteiros.
- **Agentes:** todas as auditorias externas usaram IA (GPT, Gemini ou Claude), com o modelo declarado.
- **Auditorias operadas pelo autor** (`operada_pelo_autor: true`) ficam registradas, mas não votam. As de 23/11/2026 são `legado`: não sobem nível nem decidem estado.
- **Revisão geral de 01/12/2026:** auditores cegos revisaram o repositório antes de ele ser divulgado. Por causa dela: a AU5 da RAM-06 e a AU4 da RAM-11 deixaram de contar como cegas (nulos completados depois de ver o resultado; conta do autor), e as duas perguntas voltaram de "resolvida" para "aberta"; a A3 da TETO-01 foi corrigida; a cláusula de transição da regra do Lean foi revogada.
- **Histórico do git reescrito em 01/12/2026:** dados de terceiros e detalhes pessoais saíram também dos commits antigos. Os 30 primeiros commits mantêm o hash; os 37 seguintes mudaram, e os hashes antigos citados nos textos e kits continuam válidos pela tabela em [HISTORICO.md](HISTORICO.md).
