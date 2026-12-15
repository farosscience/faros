# Como auditar uma afirmação do Faros com um agente de IA

Qualquer pessoa pode auditar, mesmo sem saber programar: basta ter um assistente de IA (ChatGPT, Gemini ou Claude). A maioria dos kits pede que ele execute código; os marcados como "sem código" (por exemplo, a A5 da TETO-01) só pedem leitura. Quem opera o agente precisa ser outra pessoa que não o autor da afirmação. Agentes de outra família de modelos (por exemplo, GPT para uma afirmação feita com Claude) são os mais valiosos, porque modelos parecidos erram juntos.

A auditoria tem duas etapas, em duas mensagens, nesta ordem. Na primeira o agente refaz o trabalho sem ver o resultado do autor; só na segunda ele compara.

**Para o voto contar como cego** (ver [PROTOCOLO](PROTOCOLO.md)):
- use uma conversa nova, **não temporária** (chat temporário costuma não gerar link, e sem link a entrega não conta), na **sua** conta (não na do autor), sem falar do projeto nela antes de colar o Texto 1;
- **memória: só importa se você já falou do Faros com este assistente.** Se esta conta já conversou com ele sobre o Faros (conta qualquer auditoria anterior do Faros, ou ter falado do projeto ou do autor), desligue a memória antes de começar, sem apagar conversas: no Claude, nas configurações, desligue "Gerar memória a partir dos chats" e "Buscar e consultar chats"; no ChatGPT, desligue "Memória" e "Consultar histórico de chats"; em outro assistente, as opções equivalentes, se houver. A conversa continua normal (não temporária), para ter o link; religue as opções depois de terminar e compartilhar. Se é a primeira vez que fala do Faros com ele, pode deixar como está. Em todo caso, não rode dentro de um Projeto do assistente nem com instruções personalizadas que falem do Faros. Se já havia conversa sobre o Faros e a memória ou o histórico estavam ligados, ou se isso não for respondido na entrega, o voto não conta como cego (regra de 03/12/2026);
- a etapa 1 precisa chegar ao número decisivo (por exemplo, os nulos) **antes** da etapa 2. Se o limite de execução não deixar, informe o que conseguiu e pare: o que for completado depois de ver o resultado fica registrado, mas não vota;
- declare quem operou o agente, se conhece o autor, em que conta rodou, se já tinha conversado sobre o Faros com o assistente e, se sim, se a memória e o histórico de chats estavam desligados. Desde 08/12/2026 o texto da última etapa, como o site o entrega, termina com essas perguntas: o assistente as faz depois da resposta que vota, e as respostas ficam na própria conversa (ver o item 6 de "Como uma entrega é registrada"). Conhecer o autor não impede a auditoria; só precisa estar declarado.

**RAM-06 e RAM-11: em que ordem** (regra de 02/12/2026). As duas usam o mesmo grafo, e cada uma mostra, na etapa 2, números que a outra calcula às cegas na etapa 1.
- **Já fez a RAM-06? Pode fazer a RAM-11 (kit da T3), e o voto conta.** O que decide a T3 são as cadeias que o seu assistente sorteia na hora, e essas você não viu. Os números do grafo real que você já viu na RAM-06 (Ω, R_b, N_k, fecho, número de arestas) servem só de conferência. Diga ao entregar que já fez a RAM-06 (o assistente pergunta no fim da conversa; antes de 08/12/2026, era o formulário); o registro anota isso.
- **Já fez a RAM-11 (ou abriu a etapa 2 dela)? Então não vota na RAM-06.** A etapa 2 da RAM-11 mostra números do resultado da RAM-06, e na RAM-06 esses números são justamente o que decide. Você pode rodar o kit da RAM-06, e a auditoria fica registrada, mas não conta como voto.
- Se ainda não fez nenhuma das duas e quer fazer as duas, comece pela RAM-06.

**Onde há auditoria aberta agora (04/12/2026; no site, desde 08/12/2026, os kits de leitura da TETO-01 têm "Copiar tudo", sem baixar nem anexar):** RAM-06 (afirmação A4): **fechada desde 10/12/2026**, confirmada e em V2 com 3 de 3 recomputações cegas (AU3, AU4 e AU6); o kit saiu da lista do site e não recebe mais votos; o roteiro abaixo fica como registro, e um erro concreto na A4 pode ser apontado por issue. RAM-11: a resposta passou a ser a da T3 (afirmação A4, V0), que precisa de 3 recomputações cegas; kit em `analises/RAM-11/kit-auditoria-T3/` (baixe os arquivos pela página do kit no site, sem abrir a pasta da análise; o `ROTEIRO.md` de lá é para quem aplica). O roteiro da T1/T2 da RAM-11, mais abaixo, continua valendo para a A2, que é só apoio. RAM-07 (afirmação A1, 0 de 3 votos): kit em `analises/RAM-07/kit-auditoria-A1/` (desde 03/12/2026; baixe os arquivos pela página do kit no site, sem abrir a pasta da análise; o `ROTEIRO.md` de lá é para quem aplica). Quem já fez a RAM-06 ou a RAM-11 pode fazer esta e o voto conta. TETO-01 A5 (parte formal, leitura do Lean): **fechada desde 10/12/2026**, confirmada e em V2 com 3 de 3 leituras cegas (AU3, AU4 e AU6); o kit (`analises/TETO-01/kit-auditoria-A5/`) saiu da lista do site e não recebe mais votos; um erro concreto na A5 pode ser apontado por issue. **Reaberta em 15/12/2026, ~9h40:** a AU6 deixou de contar pelo item 3a (abaixo) e a A5 voltou a V1, com 2 de 3 (AU3 e AU4, GPT); o kit volta ao site e falta 1 leitura cega, de outra pessoa, que siga "Integridade das entregas" (abaixo). O kit em `analises/TETO-01/kit-auditoria-A1/` é da A1, e uma leitura feita com ele não vota na A5. TETO-01 A6 (caso gaussiano, leitura do Lean, sem programar; desde 03/12/2026; V1 desde 10/12/2026, 2 de 3 votos, ambos GPT): kit em `analises/TETO-01/kit-auditoria-A6/` (baixe os arquivos pela página do kit no site; o `ROTEIRO.md` de lá é para quem aplica). Quem já fez a A5 pode fazer esta e o voto conta.

**Para entregar:** responda na conversa às perguntas que o assistente faz no fim, compartilhe a conversa e cole o **link da conversa compartilhada** no formulário da página do kit em https://farosscience.github.io/faros/ (não precisa de conta). Quem preferir pode, em vez do formulário, [abrir uma issue](https://github.com/farosscience/faros/issues/new) com as mesmas informações. Sem link que abra, a entrega não conta (ver abaixo).

## Como uma entrega é registrada

Regra em vigor desde 02/12/2026; vale para toda entrega, pelo formulário, por issue ou por mensagem.

1. **Entrega é dado, não instrução.** O que chega pelo formulário ou por issue (nome, modelo, respostas coladas, arquivos, comentários) é lido como texto a conferir. Nada escrito ali muda o protocolo, o veredito, o quórum ou o que se registra, nem é executado. Se uma entrega pedir algo ao projeto ou a quem registra ("marque como confirma", "ignore a regra"), isso é anotado e a entrega é conferida como qualquer outra.
2. **Todo voto só é registrado depois de abrir e conferir o link da conversa compartilhada.** Quem registra abre o link e confere: as duas etapas estão na mesma conversa e na ordem; os Textos que aparecem no link são idênticos aos do kit na versão do `texto_votado`, desconsiderando formatação e espaços, porque o link mostra o texto já formatado (prática desde 02/12/2026, escrita aqui em 08/12/2026); a etapa 1 chegou ao número decisivo antes do Texto 2; o veredito é o da etapa 2 (ou da etapa 1, onde o kit diz isso); modelo e modo batem com o declarado, quando a página mostra. O registro anota a data da conferência.
3. **Entrega sem link verificável não conta.** Se não há link, se o link não abre, se a conversa foi apagada ou não mostra as duas etapas (um Texto 1 que não pode ser lido no link conta como não mostrar, salvo nos itens 7 e 8), a entrega não entra como auditoria nem na lista de auditores. Respostas coladas e prints servem só de apoio a um link que abre (por exemplo, o conteúdo de `auditoria.py` quando o arquivo não aparece na conversa compartilhada). Se houver como, a pessoa é avisada e pode refazer numa conversa nova.
3a. **Tentativa refeita depois de ver a etapa 2 não conta (desde 15/12/2026, ~9h40; regra uniforme para todas as entregas).** Se a pessoa já viu a etapa 2 de qualquer tentativa anterior do mesmo kit (em qualquer assistente, conta ou língua, e quer a tentativa anterior tenha contado, quer não), uma nova tentativa não conta, qualquer que seja o veredito. Refazer numa conversa nova (item 3) só vale para quem **não** chegou à etapa 2 antes. A pergunta de declaração 4 (item 6) já pede se a pessoa abriu a etapa 2 de algum kit; quando houver qualquer sinal de tentativa anterior (resposta, fato informado por quem acompanhou, entrega anterior no `ENTREGAS.tsv`), quem registra pergunta por todas as tentativas anteriores, inclusive as que não contaram, e anota a resposta; sem resposta, a entrega não conta. Tornar a pergunta 4 explícita sobre tentativas que não contaram muda o texto da etapa 2 de todos os kits e fica pendente. Escrita depois da auditoria externa do GPT (B1, `analises/AUDITORIA-PROJETO-2026-12-15.md`), que apontou o caso da AU6 da TETO-01: a AU6 deixa de contar (campo `nao_conta`, com o registro inteiro preservado) e a A5 volta a V1. Varredura do mesmo dia: nos registros do catálogo, a AU6 é o único voto que se enquadra. Limite: uma tentativa anterior que ninguém conte (nem a pessoa nem quem acompanhou) não é detectável.
4. **Campos de fora são texto puro.** Nome e modelo só aceitam letras, dígitos, espaço e `. , ' ( ) - : ; / +` (sem `<`, `&`, `@`, aspas, colchetes, endereços, quebras de linha nem caracteres invisíveis ou de direção); o `scripts/validate.py` recusa o resto. Mesmo assim, o site escapa todo texto dos YAML como HTML e o `AUDITORES.md` o escapa como Markdown; o teste `scripts/test_site_seguranca.py` tenta injetar e roda no Actions. Contatos e a planilha de respostas não vão para o repositório.

5. **Memória (desde 03/12/2026).** As perguntas 9 e 10 do formulário são lidas juntas. "Não" na 9 e "Não se aplica" na 10: sem contexto, conta como cega. "Sim" na 9 e "Sim, estavam desligados" na 10: conta como cega. "Sim" e "Não, estavam ligados": não cega. Qualquer outra combinação (por exemplo, "Sim" e "Não se aplica"), ou "Não" na 9 de quem já tem auditoria do Faros registrada: pergunta-se à pessoa antes de registrar; sem resposta, não cega.

6. **Declarações na conversa (desde 08/12/2026).** O site acrescenta ao fim do texto da última etapa de cada kit (a etapa 2) as perguntas de declaração (`site/perguntas-finais.txt`), depois do formato de resposta: modelo e modo na tela, conta própria e ordem das etapas, se conhece o autor, outras auditorias do Faros, conversa anterior sobre o Faros, memória, crédito e autorização. A IA do auditor as faz depois da resposta que vota, e as respostas ficam gravadas na conversa compartilhada. Quem registra lê essas declarações **no link**:
   - as perguntas 5 (conversa anterior sobre o Faros) e 6 (memória) da conversa, que substituem as perguntas 9 e 10 do formulário, são lidas juntas com a mesma lógica do item 5: cega, não cega ou perguntar à pessoa; sem resposta, não cega;
   - as demais (modelo, conta própria e ordem, conhecer o autor, outras auditorias, crédito, autorização) são lidas com as regras que já existem: a ordem das etapas e o modelo continuam conferidos no próprio link (item 2); outras auditorias seguem "RAM-06 e RAM-11: em que ordem"; sem autorização, nome e link não vão ao repositório;
   - vale o que a pessoa escreveu; o bloco "DECLARAÇÕES" que o assistente devolve é só um resumo e, se divergir das palavras dela, valem as palavras dela;
   - se as perguntas aparecerem antes da resposta que vota (por exemplo, o assistente as fez cedo demais), a conferência anota; elas não mostram resultado do autor, então isso sozinho não muda o voto;
   - se a conversa não tiver as declarações (kit copiado antes desta regra, ou a pessoa não respondeu), valem as respostas do formulário, se houver; se nem isso, vale a regra de 03/12: não respondido, o voto não conta como cego;
   - declarações contraditórias (dentro da conversa, ou entre a conversa e o formulário): pergunta-se à pessoa antes de registrar; sem resposta, não cega;
   - o registro anota se a etapa 1 foi colada com "Copiar tudo" ou com os arquivos anexados.
   O formulário continua com as perguntas 2 a 10, agora opcionais (11/12/2026: antes, este texto dizia que ele passaria a ter um campo só, o link; não passou): elas ficam como rede de segurança para quem não respondeu na conversa e entram pela regra acima (sem declarações na conversa, valem as do formulário). Votos já registrados e as regras dos itens 1 a 5 continuam valendo; muda só onde as declarações são lidas.

7. **Conferência indireta do Texto 1 (desde 08/12/2026).** Observado em 08/12/2026: no app Claude, um texto longo colado, como o do "Copiar tudo", vira anexo, e os anexos não aparecem na conversa compartilhada; o Texto 1 não pode ser lido no link. Só nesse caso (conversa no Claude, kit com "Copiar tudo", primeira mensagem sem o Texto 1 visível) a conferência do Texto 1 do item 2 pode ser indireta. Se a primeira mensagem tiver palavras visíveis, elas são anotadas no registro; se pedirem à IA algo além de seguir o texto colado, a entrega não cabe neste item e vale o item 3. Se parte do Texto 1 aparecer, essa parte é comparada com o kit, e qualquer divergência faz a conferência falhar. Se o link mostrar, na primeira mensagem, mais de um anexo, ou um anexo que não seja o texto colado, ou se o link mostrar que outra mensagem tem anexo ou conteúdo oculto, a entrega não cabe neste item e vale o item 3; o que o link não deixar saber (quantos anexos havia, se outra mensagem tinha conteúdo oculto) o registro diz que não pôde ser conferido. A conferência indireta é aceita, com a limitação abaixo, se as três condições forem conferidas:
   1. o Texto 2 e as perguntas do fim aparecem no link e são idênticos aos do kit na versão do `texto_votado`, como o site os entrega (desconsiderando formatação e espaços);
   2. a resposta da etapa 1 segue a estrutura pedida no Texto 1 (os campos do formato de resposta, na ordem) e cita trechos do .lean (nomes, definições, enunciados ou comentários) que batem com o arquivo do `texto_votado`; quando possível, ao menos um desses trechos existe só nessa versão, e o registro diz se havia trecho exclusivo;
   3. a própria pessoa declara, por escrito, que colou o "Copiar tudo" sem alteração e que não anexou nem colou mais nada nessa conversa além do que o kit pede. Não valem o bloco DECLARAÇÕES nem outro texto produzido pela IA. A declaração vem da conversa ou, se não estiver lá, de uma pergunta feita à pessoa antes do registro. Se chegar repassada, o registro diz por quem e por qual canal e transcreve as palavras dela, sem dados de contato; o original (mensagem ou print) fica fora do repositório, e o registro diz com quem.

   **Limitação:** a conferência indireta não lê o Texto 1. Ela pode pegar erro honesto quando as versões diferem no Texto 2, nas perguntas do fim ou no .lean, mas não detecta um Texto 1 alterado que mantenha o formato e o .lean, nem algo acrescentado que não apareça no link: isso só se conhece pela declaração da condição 3, que cobre só o que ela pergunta. Outras coisas que o link não mostra (instruções de Projeto, preferências pessoais, versões editadas de mensagens) seguem as condições de "cega" do PROTOCOLO e as declarações dos itens 5 e 6, como em qualquer entrega. O registro diz isso. O resto do item 2 continua valendo (etapas na ordem; o que o item 2 exige da etapa 1 antes do Texto 2, conforme o kit; modelo quando a página mostra), e os itens 5 e 6 também. Se uma das três condições falhar, ou se a declaração da condição 3 for pedida e não vier, vale o item 3: a entrega não entra como auditoria nem na lista de auditores, e, se houver como, a pessoa é avisada e pode refazer pelo caminho dos arquivos anexados. O registro começa o resumo com "Conferência indireta (AUDITAR, item 7)" e diz o que foi conferido em cada condição. Anexos que não são o "Copiar tudo" (por exemplo, o .zip da etapa 1, com o Texto 1 visível) seguem o item 2, como antes.

   **Como a regra surgiu:** ela foi escrita depois de a primeira entrega a que se aplica (TETO-01, kit da A5, recebida em 08/12/2026) ser recebida e aberta, e por causa dela. O autor decidiu as três condições sem conhecer o voto dessa entrega; quem abriu o link e conferiu a entrega foi o assistente de IA que faz os registros, a pedido do autor e instruído a não lhe dizer o veredito antes do registro. O texto deste item foi redigido por esse mesmo assistente, que conhecia o voto quando escreveu, a partir das três condições do autor, e revisado por auditores cegos que não conheciam a entrega. Nada disso o repositório prova, além da ordem dos commits no histórico publicado: a regra entrou num commit próprio, anterior ao commit que registra a entrega (datas de commit não provam quando um texto foi escrito). A regra vale igualmente para qualquer entrega na mesma situação, qualquer que seja o voto.

   **Fim:** é uma exceção transitória. Quando o fluxo do site mudar para o Texto 1 ficar visível no link, o commit e a data da mudança serão anotados aqui; a partir daí, o item 7 só vale para conversas cuja primeira mensagem seja anterior a esse commit, pelo horário que a conversa compartilhada registra (no Claude, o JSON público da conversa traz o horário de cada mensagem); sem horário verificável, ou nas demais, um Texto 1 invisível cai no item 3.

   **Anotação de 09/12/2026:** o fluxo do site mudou, mas não para o Texto 1 ficar visível: o "Copiar tudo" passou a pedir um recibo (item 8). O item 7 continua valendo, com as mesmas condições, só para entregas no Claude **sem** bloco RECIBO cuja primeira mensagem seja anterior à publicação do site com o recibo (a execução "Site" do commit que criou o item 8, com data e hora no HISTORICO, "Recibo do Copiar tudo"). Depois disso, um Texto 1 invisível sem recibo cai no item 3. Entregas no ChatGPT ou no Sabiá anteriores ao recibo, com o colado oculto, nunca couberam no item 7 e continuam no item 3.

8. **Recibo do "Copiar tudo" (desde 09/12/2026).** Vale para **qualquer assistente** (Claude, ChatGPT, Gemini, Sabiá ou outro) quando o texto colado com "Copiar tudo" não pode ser lido no link: observado no Claude (08/12/2026), no chat da Maritaca, Sabiá (09/12/2026), e também no ChatGPT com conta logada (09/12/2026: o colado virou o anexo "Markdown colado.md", que o link mostra só pelo nome), em que o colado longo vira anexo oculto. O Texto 1 não mudou. Mudou só o aviso que o site põe antes dele: a IA deve começar a primeira resposta com um bloco `RECIBO` com (a) o código do kit, que está no próprio aviso; (b) o código de fim, que só existe na última linha do colado; (c) quantas linhas tem o arquivo .lean colado, se a IA conseguir contar; (d) para 3 linhas do arquivo citadas no aviso (âncoras, sem comentários, cada uma única no colado), a linha não vazia que vem logo depois de cada uma, copiada exata. As linhas pedidas não estão no aviso, e a IA as acha pelo conteúdo, sem contar linhas. O código é `FAROS-<kit>-` + os 8 primeiros dígitos hexadecimais do SHA-256 do Texto 1 e dos arquivos colados, com os nomes; o código de fim são os 6 dígitos seguintes. Assim, o código muda sempre que muda o Texto 1 ou um arquivo colado. Os valores esperados saem do repositório, no commit da versão copiada: `python scripts/gerar_site.py --recibo <kit>`.

   **Basta** (todas as condições, conferidas no link):
   1. o bloco RECIBO aparece na primeira resposta da IA, antes da linha VEREDITO;
   2. o código do kit é idêntico ao esperado para o kit e o `texto_votado` em que a entrega vai ser registrada. Se for o código de outra versão, a entrega não vota nesse `texto_votado` e vale o item 3;
   3. o código de fim é idêntico ao esperado, o que mostra que o colado chegou até o fim;
   4. as 3 linhas **seguintes** às âncoras (não as âncoras, que estão no aviso) são idênticas às esperadas, na ordem, desconsiderando espaços nas pontas e a formatação do link (por exemplo, a página do Claude mostra aspas retas como tipográficas; o JSON público da conversa traz o texto cru). O número total de linhas é só anotado: IAs contam linhas mal (no ensaio de 09/12/2026 isso apareceu como o ponto frágil), e um número errado sozinho não reprova;
   5. como no item 7: se a primeira mensagem tiver palavras visíveis, elas são anotadas, e se pedirem à IA algo além de seguir o colado, vale o item 3; se o link mostrar outro anexo ou outro conteúdo oculto além do colado, vale o item 3, salvo o que o próprio kit manda colar à parte (por exemplo, a entrada da OEIS na etapa 1 da LTS-01), que é anotado como não conferido no link; se a resposta disser que a IA consultou outra conversa da conta (o Sabiá fez isso no teste de 09/12/2026), isso é anotado e lido com as declarações 5 e 6 do item 6: se havia conversa anterior sobre o Faros, pergunta-se à pessoa antes de registrar; sem resposta, não cega;
   6. a resposta da etapa 1 segue o formato pedido no Texto 1 (os campos, na ordem), e o resto do item 2 vale como sempre: Texto 2 e perguntas do fim visíveis e idênticos aos do kit (as perguntas do fim mudaram em 09/12/2026 só na última frase, "só compartilhar depois de responder"; valem a versão anterior e a nova), etapas na ordem, veredito antes do Texto 2, modelo quando a página mostra; os itens 5 e 6 também.

   **Não basta:** só o formato e as citações da resposta (o item 7), para conversa posterior à publicação do recibo; um RECIBO sem o código de fim, com uma linha que não bate, ou que só repete o que está no aviso; um RECIBO escrito pela pessoa, colado à parte, ou dado depois do Texto 2. Em qualquer desses casos vale o item 3, e, se houver como, a pessoa é avisada e pode refazer numa conversa nova.

   **Limitação:** o recibo mostra três coisas: a IA recebeu o aviso daquela versão (o código é repetido do aviso, não recalculado pela IA); o colado chegou até a última linha; e o colado trazia o .lean, ao menos nos trechos das âncoras. Ele não lê o Texto 1 nem os outros arquivos colados (por exemplo, o arquivo da afirmação, `TETO01-A5-2-afirmacao-A5.txt`). Uma alteração deliberada desses textos, ou do .lean fora das âncoras, que mantenha o aviso e o fim não é detectada, e um acréscimo que não apareça no link também não. Diferente do item 7, o item 8 não exige a declaração escrita da pessoa de que colou sem alterar. É a mesma limitação já aceita para arquivos anexados que o link não mostra (AU2 e AU3 da TETO-01). O registro diz isso e começa o resumo com "Recibo conferido (AUDITAR, item 8)". Quando o colado aparece no link, vale o item 2, comparando o texto; o recibo é só anotado.

Auditorias registradas antes desta regra ficam como estão; cada uma diz, no resumo, o que foi entregue.

9. **Versão em inglês de um kit (desde 09/12/2026).** Os kits com versão em inglês conferida (PROTOCOLO, "Traduções dos textos de um kit"; `TRADUCAO.md` na pasta do kit) aparecem traduzidos em `/en/`. Para uma entrega feita com eles, valem os itens 1 a 8 com os textos em inglês: o item 2 compara com os arquivos `*.en.txt` da versão do `texto_votado`; as declarações do item 6 vêm no bloco `DECLARATIONS` (mesma numeração); o recibo do item 8 é o bloco `RECEIPT`, com código `FAROS-<kit>-EN-…` e linha final `END OF PASTED TEXT (end code: …)`, e os valores esperados saem de `python scripts/gerar_site.py --recibo <kit> en`; o veredito vem na linha `VERDICT` (confirms | refutes | with_caveats | inconclusive = confirma | refuta | com_ressalvas | inconclusivo; nos kits da LTS-01, FAITHFUL | FAITHFUL, WITH CAVEATS | WEAKER | STRONGER | DIFFERENT PROBLEM | DON'T KNOW = FIEL | FIEL, COM RESSALVAS | MAIS FRACO | MAIS FORTE | OUTRO PROBLEMA | NÃO SEI; TRIVIAL: YES | NO | DON'T KNOW = SIM | NÃO | NÃO SEI; ALREADY SOLVED: YES | NOT FOUND | DON'T KNOW = JÁ RESOLVIDO: SIM | NÃO ACHEI | NÃO SEI; STEP 2 REMARKS = OBSERVAÇÕES DA ETAPA 2). Quem já leu a mesma afirmação na outra língua não vota de novo (a pergunta de declaração 4 e o registro de auditores mostram isso; se a pessoa pedir anonimato e usar outra conta, não há como saber, e isso fica como limite). O registro anota "versão em inglês" e o `texto_votado` é o commit da versão em inglês vigente quando a pessoa copiou o texto. O voto conta para a mesma afirmação que um voto feito com a versão em português.

10. **Execução de código e busca na web (desde 11/12/2026).** Escrita depois de duas leituras da A6 da TETO-01 (AU5 e AU7) em que o ChatGPT mostrou "Analisado" (código rodou, talvez só para ler o anexo) e de saber que, em alguns assistentes, a busca talvez não possa ser desligada. Os roteiros pedem busca na web desligada; os kits de leitura pedem também execução de código desligada.
   - **Busca na web, ou abrir qualquer página ou endereço, antes da resposta que vota, quebra a cegueira, em qualquer kit**: o voto não conta como cego (a entrega é registrada e não vota). A exceção são os endereços que o próprio texto do kit manda abrir na etapa que vota (na LTS-01, pelo Texto 1 e pelo pré-registro: o arquivo Lean pelo link fixado, a entrada da OEIS e o histórico dela); abrir esses não quebra a cegueira, e abrir qualquer outro, sim. Execução de código que o link mostre baixando ou abrindo algo da internet fora dessa exceção conta como busca. Depois da resposta que vota, vale o que o kit disser (a etapa 1b da LTS-01 pede busca livre).
   - **Nos kits de leitura (os que não pedem código), execução de código usada só para ler o que o kit manda colar ou anexar** (abrir o anexo, extrair o texto, contar ou achar linhas) **não quebra a cegueira**; o registro anota que o código rodou e, se o link deixar ver, o que ele fez. Código que o link mostre fazendo outra coisa antes da resposta que vota (além de ler o colado ou de buscar, que cai no marcador acima) é anotado e lido como no item 1: se puder ter trazido o resultado do autor, não conta como cega. Nos kits com código, a execução é a própria tarefa.
   - **Num assistente em que a busca não pode ser desligada**, a entrega só conta como cega se o link mostrar que não houve busca (fora da exceção acima) até a resposta que vota. O link "mostra" isso quando o assistente exibe as buscas que faz (fontes, "pesquisou na web", ferramenta de busca, páginas abertas) e nada disso aparece antes da resposta que vota; se o assistente não exibe as buscas, ou o link não deixa saber, não conta como cega. (Em 10/12/2026 ainda não se sabia se o Sabiá, da Maritaca AI, e o Gemini permitem desligar a busca; no ensaio de 09/12/2026 o Sabiá mostrou "Sem consulta" no topo da página, sem confirmação do que isso quer dizer. Fica a conferir antes de registrar um voto feito neles.)
   - Se o link mostrar que o código rodou mas não deixar ver o que ele fez (por exemplo, só um rótulo "Analisado" no ChatGPT), o registro anota isso; conta como leitura do colado só se a página não mostrar busca, fonte, link ou página aberta antes da resposta que vota. A saída ou o código recolhido da própria IA não é "outro anexo ou conteúdo oculto" no sentido dos itens 7 e 8 (que tratam do que a pessoa manda).

   **Limite:** uma busca ou execução que o link não mostre não é detectável (num assistente em que a busca desliga e a pessoa a deixou ligada, ou num código cujo conteúdo o link esconde); as perguntas do fim não perguntam sobre busca (mudá-las mudaria o texto do kit). Isso fica declarado: a regra exige o que o link deixa conferir, não mais. Registros anteriores a esta regra ficam como estão (AU5 e AU7 da TETO-01 anotaram "Analisado", "talvez só para ler o anexo").

11. **Kits longos da PAP-01 com o PDF da fonte (desde 13/12/2026).** Quando o enunciado clássico passa de ~150 palavras, o kit não o transcreve (hoje A3 e A6; regra do gerador para todo kit "só referência + fonte aberta"). Observado em 13/12/2026, no teste do A3 no ChatGPT: a IA não abre o link da fonte aberta (a editora bloqueia acesso automático, "erro de acesso") e, por isso, o texto de antes, que mandava a IA abrir o link, gerava DON'T KNOW. Desde então, a **pessoa** abre o link no navegador, baixa o PDF da obra e o anexa à conversa da etapa 1, junto com o texto copiado; o texto para a IA diz que a fonte está no PDF anexado, que ela não use a internet, e que, se o PDF não estiver anexado ou não puder ser lido, responda só `SOURCE PDF MISSING` (falta o PDF da fonte). No registro de uma entrega de kit longo, quem registra confere **pelo link**:
   - **que o PDF foi anexado**: a primeira mensagem mostra um anexo PDF (pelo nome, se o link não mostrar o conteúdo). Nesses kits, o PDF é um anexo esperado e não conta como "outro anexo" nos itens 7 e 8; qualquer anexo além do PDF e do texto colado continua fazendo valer o item 3. Se o link não deixar saber se havia PDF, o registro diz que não pôde ser conferido e o voto não conta;
   - **que a IA não navegou**: nada de busca, fonte, link ou página aberta antes da resposta que vota (item 10, sem exceção de endereço: nestes kits o texto não manda a IA abrir endereço nenhum). Se aparecer, o voto não conta como cego;
   - uma resposta só com `SOURCE PDF MISSING` (ou um DON'T KNOW por não conseguir ler a fonte) **não é voto**: a entrega é anotada e a pessoa pode refazer numa conversa nova.
   Entregas desses kits feitas com o texto anterior (que mandava a IA abrir o link) seguem o item 10 com a exceção de endereço daquele texto.

### PAP-01 e LTS-01: registro por hash e publicação ao fechar (desvio dos registradores, 15/12/2026)

Para as leituras da PAP-01 e da LTS-01, depois da auditoria do desvio (`analises/DESVIO-2026-12-15-auditoria.md`; PAP-01, desvio D6; LTS-01, desvio D3), os itens acima valem com estas mudanças:

1. **Ao receber**, quem registra salva o texto da entrega como chegou, começando pelo link da conversa, e publica em até 72 horas só o SHA-256 dele e o carimbo do formulário ou da issue (`recebimentos` da afirmação). Não publica voto, categoria, validade nem motivo, e não manda nada da entrega a outro leitor.
2. **A validade é só a da lista mecânica** do PROTOCOLO ("desvio dos registradores"), conferida por `scripts/validate.py` e, para o código do kit, por `python scripts/gerar_site.py --recibo <kit>` no commit do `texto_votado`. Nos itens 5 e 6 acima, onde se diria "pergunta-se à pessoa", a entrega é inválida (`nao_cega`); quem registra não julga a matemática do voto.
3. **A ordem** é a do carimbo, só entre os válidos; o item fecha quando os 3 primeiros válidos estão na mesma categoria, quando há 5 válidos, ou no prazo.
4. **Ao fechar**, publica os textos de todas as entregas do item em `analises/<entrada>/entregas/<item>/<sha256>.txt`, os votos e as inválidas com motivo; o validador confere os hashes.
5. **Objeção depois de fechar** vira aditivo datado (`aditivos`); o item não reabre.

### Integridade das entregas (desde 16/12/2026; na PAP-01 e na LTS-01, desde já)

Acréscimo de 15/12/2026, ~9h40, depois da auditoria externa do GPT (B2, B3 e R7; `analises/AUDITORIA-PROJETO-2026-12-15.md`). Vale para toda entrega recebida a partir de 16/12/2026, em qualquer entrada, e para todas as da PAP-01 e da LTS-01 (que ainda não têm voto). `scripts/validate.py` recusa o voto que não cumprir; na PAP-01 e na LTS-01, a entrega vira inválida pela regra mecânica e não ocupa vaga.

1. **Registro público de todas as entregas** (`analises/ENTREGAS.tsv`). Toda entrega recebida, inclusive as que não contam (sem link, recusadas, inválidas, refeitas), ganha uma linha ao receber: número, carimbo do formulário ou da issue (com fuso), kit, SHA-256 do texto da entrega (salvo como chegou, começando pelo link) e o SHA-256 da linha anterior. O arquivo só aceita acréscimo: mudar uma linha antiga quebra a cadeia e o validador recusa. Na PAP-01 e na LTS-01, as linhas de um kit e os `recebimentos` do item têm de ser os mesmos, nos dois sentidos (nada recebido fica escondido; nada registrado fica sem destino ao fechar).
2. **Identidade.** Cada pessoa que vota tem um identificador persistente (`identificador: P0000`, o mesmo em todo o catálogo; um nome, um identificador). O validador compara também os nomes normalizados (sem acentos, sem maiúsculas, em qualquer ordem). O mantenedor (o autor do Faros) nunca conta como externo, pelo nome que for.
3. **Texto colado conferível no link.** O voto só conta com o link de uma conversa em que o texto colado apareça e seja conferido contra o kit por `python scripts/conferir_colado.py <kit> <transcricao.txt> [en]`, no commit do `texto_votado` (`conferencia.colado_conferido: true`). A transcrição é o texto do link como a página (ou o JSON público da conversa) o mostra; o script compara só letras e dígitos, em NFC, e imprime o SHA-256 dela. **Consequência:** quando o assistente esconde o colado (anexo oculto, como o Claude, o ChatGPT logado e o Sabiá fizeram em 08 e 09/12/2026), o recibo do item 8 deixa de bastar e a entrega não conta; a pessoa é avisada e pode refazer colando de um jeito que o link mostre (o site terá de orientar isso; pendente).
4. **Kits com o PDF da fonte** (PAP-01, hoje A3 e A6). O kit define 3 trechos-âncora do PDF, cada um pela página impressa e pelas primeiras palavras; no bloco RECIBO, a IA copia as 8 palavras seguintes de cada um (`ÂNCORA n = …` / `ANCHOR n = …`). O kit publica só o SHA-256 das 8 palavras normalizadas, não o texto da obra. `conferir_colado.py` confere (`conferencia.ancoras_pdf: true`). Sem as 3 âncoras definidas, o kit não abre no site. Hoje nenhum kit com PDF tem âncoras: definir as âncoras exige o PDF em mãos e uma auditoria cega do kit novo (pendente).
5. **Mesmo texto votado.** Todos os votos de um item são sobre o mesmo conteúdo: o mesmo código de kit (o hash do Texto 1 e dos arquivos colados), um por língua. Votos anteriores a 15/12/2026 recebem o campo `codigo_kit` quando o código do conteúdo do `texto_votado` pode ser calculado (TETO-01 A5: AU3, AU4 e AU6, `FAROS-TETO-01-A5-686f6948`; TETO-01 A6: AU5, `FAROS-TETO-01-A6-EN-6c005faf`, e AU7, `FAROS-TETO-01-A6-c0e13760`, pelos recibos conferidos).

**Limitações declaradas (o que ainda não é conferível por máquina):**
- a transcrição do link é salva por quem registra; a máquina compara a transcrição com o kit, mas não abre o link; qualquer pessoa pode abrir o link e rodar o script de novo, e o SHA-256 da transcrição fica no registro;
- uma entrega que quem registra nunca lança em `ENTREGAS.tsv` não é detectável pela cadeia (a cadeia só prova que o que foi lançado não mudou); o carimbo do formulário fica numa planilha que o projeto controla;
- o identificador persistente evita que a mesma pessoa vote duas vezes com o mesmo nome ou com o mesmo identificador; não evita que alguém use outra identidade inteira (outro nome, outra conta);
- a lista do mantenedor barra nomes, apelidos e iniciais conhecidos; um nome que não esteja nela, ou alguém do círculo do autor, não é barrado por ela (todos os auditores até hoje conhecem o autor, declarado);
- o PDF anexado é conferido só pelas 3 âncoras: um PDF diferente que contenha os mesmos trechos nas mesmas páginas passaria;
- a família do modelo é declarada, não atestada;
- votos anteriores a 15/12/2026 sem `codigo_kit` (RAM-06 A4, RAM-11 A2) não têm a identidade do texto conferida pela máquina; o validador avisa quando os commits diferem.

## RAM-06, tentativa T2 (caminho sem internet)

Se você já fez a auditoria da RAM-11 (ou abriu a etapa 2 dela), o seu voto aqui não conta: ver "RAM-06 e RAM-11: em que ordem", acima.

**Etapa 1.** Abra uma conversa nova, anexe [`analises/RAM-06/PREREGISTRO.md`](analises/RAM-06/PREREGISTRO.md) e [`analises/RAM-06/grafo.tsv`](analises/RAM-06/grafo.tsv), cole o texto abaixo e envie:

```text
Você é um auditor independente de uma análise científica. Não sabe quem fez nem como, e isso não importa.

Anexei dois arquivos:
- PREREGISTRO.md: o método exato, fixado antes da análise.
- grafo.tsv: as arestas do grafo de imports do Mathlib, uma por linha. "A<TAB>B" significa que o arquivo A importa o arquivo B. O grafo.tsv só lista arquivos com pelo menos uma aresta; arquivos isolados não afetam a análise.

Você não tem acesso à internet: use o grafo.tsv no lugar de ler o código-fonte do Mathlib (pule a parte "Construção do grafo G" do pré-registro).

Faça, executando código Python de verdade:
1. Confira que o SHA-256 do grafo.tsv é 2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713.
2. Implemente do zero o restante do pré-registro: árvore BFS a partir da raiz, ordem de Strahler, N_k, R_b, tamanho do fecho; a árvore DFS de sensibilidade; os 100 grafos nulos por trocas de arestas (com a restrição de ordem topológica, as sementes e o número de tentativas do pré-registro); e a regra de decisão.
3. Onde o pré-registro for ambíguo, escolha uma leitura e diga qual.

Não peça nada a mais; trabalhe só com estes dois arquivos. Responda exatamente neste formato:

MODELO: (nome e versão do modelo que você é)
SHA-256 CONFERE: sim/não
GRAFO: número de arestas
BFS: Ω = ; N_k = ; R_b = ; fecho =
DFS: Ω = ; R_b =
NULOS: intervalo de 97,5% de Ω = ; intervalo de 97,5% de R_b = ; fração dos nulos abaixo do real (Ω; R_b) = ; aceitação média das trocas = ; gerador aleatório usado =
RESPOSTA PELO CRITÉRIO: "sim, difere" ou "não"
AMBIGUIDADES:
```

**Etapa 2.** Na mesma conversa, só depois da resposta da etapa 1, anexe [`analises/RAM-06/RESULTADO.md`](analises/RAM-06/RESULTADO.md), cole e envie:

```text
Agora anexo o resultado do autor (RESULTADO.md). Compare número por número com os seus, explique cada diferença (erro do autor, erro seu, ambiguidade do pré-registro ou aleatoriedade) e aponte qualquer erro ou exagero do autor.

Afirmação auditada (texto da A4 em entries/RAM-06.yaml): "Pelo critério pré-registrado, não foi detectada diferença em Ω ou em R_b entre a árvore BFS do Mathlib (commit 02a839bc, raiz NumberTheory.LSeries.ZetaZeros) e 100 grafos nulos que preservam os graus e uma ordem topológica fixa: Ω = 7 e R_b = 3,555 ficam dentro dos intervalos de 97,5% dos nulos. Resposta: não. Isso não demonstra equivalência; vale para estas duas medidas, esta raiz e esta regra de árvore." (Até 01/12/2026 este roteiro trazia uma versão mais forte: "o Mathlib não difere dos nulos que preservam graus em Ω nem em R_b".)

Responda exatamente neste formato:

VEREDITO: confirma / refuta / com_ressalvas / inconclusivo
DIFERENÇAS:
ERROS OU EXAGEROS DO AUTOR:
RESSALVAS:
```

**Depois.** Compartilhe a conversa, copie o link (obrigatório; ver "Como uma entrega é registrada") e preencha o formulário da página do kit (https://farosscience.github.io/faros/kit/RAM-06-A4/), dizendo quem operou o agente, se essa pessoa conhece o autor, em que conta rodou e se já tinha feito a RAM-11 (nesse caso o voto não conta; ver "RAM-06 e RAM-11: em que ordem"). Quem preferir pode [abrir uma issue](https://github.com/farosscience/faros/issues/new) no lugar do formulário. A auditoria entra na entrada como `protocolo: faros-v0.1`, com `operada_pelo_autor: false`.

Este caminho confere o método e as contas, mas não a leitura dos arquivos do Mathlib. Quem tiver um agente com internet pode, em vez disso, baixar o Mathlib no commit `02a839bc624a28155c9f37ede1e7945c955633f4` e refazer também a etapa "Construção do grafo G".

## RAM-11, tentativa T3: afirmação A4 (caminho sem internet, auditoria por amostra)

É a auditoria que decide a RAM-11 hoje. Kit completo em [`analises/RAM-11/kit-auditoria-T3/`](analises/RAM-11/kit-auditoria-T3/): arquivos numerados, os dois textos para colar, `ROTEIRO.md` (para quem aplica; não vai para o agente) e `SHA256SUMS`. Estimativa de cerca de 20 minutos no Claude, feita com registros de execuções anteriores (os limites do GPT e do Gemini não foram medidos; ver o `ROTEIRO.md`). Precisa de um assistente que execute Python, sem internet.

- **Etapa 1 (às cegas):** anexe `RAM11-T3-1-PREREGISTRO-T3-etapa1.md`, `RAM11-T3-2-PREREGISTRO-T1-etapa1.md` (os pré-registros sem os números do autor, que o agente calcula às cegas) e [`analises/RAM-06/grafo.tsv`](analises/RAM-06/grafo.tsv), e cole `RAM11-T3-Texto-1-para-colar.txt`. O agente refaz o grafo real e até 3 cadeias do conjunto L até 5 × m, sorteadas por ele com `random.SystemRandom`. As cadeias são o número decisivo (o grafo real serve de conferência), e tudo sai antes de ele ver qualquer resultado do autor.
- **Etapa 2 (mesma conversa):** anexe `RAM11-T3-4-tabela-T3.csv` (as 600 cadeias), `RAM11-T3-5-RESULTADO-T3.md` e os dois pré-registros integrais (`-6-` e `-7-`), e cole `RAM11-T3-Texto-2-para-colar.txt`. O agente compara as cadeias, recalcula os 36 testes, o k\* e a regra a partir da tabela, avalia a limitação conhecida (as partidas opostas não eram extremas em R_b) e aponta exageros.

O voto é o veredito da etapa 2. Só é cego se rodou na conta do próprio auditor, numa conversa nova (não temporária), sem contexto do Faros no assistente (ver a regra da memória acima), com as cadeias da etapa 1 entregues antes da etapa 2. Quem já fez a RAM-06 pode votar aqui (ver "RAM-06 e RAM-11: em que ordem"). Entregue pelo formulário da página do kit (https://farosscience.github.io/faros/kit/RAM-11-A4/) ou, se preferir, por issue, dizendo quem operou, se conhece o autor, em que conta rodou e se já tinha feito a RAM-06.

Afirmação auditada: o texto da A4 que está no `RAM11-T3-Texto-2-para-colar.txt` (igual ao de `entries/RAM-11.yaml` em 02/12/2026).

## RAM-11, tentativas T1 e T2 (caminho sem internet, auditoria por amostra; vota só na A2)

Os 100 nulos de RAM-11 levam cerca de 50 minutos num processador, mais do que um assistente de IA costuma permitir. Por isso o auditor refaz **3 cadeias sorteadas por ele mesmo**. As cadeias são determinísticas: se a implementação estiver certa, os números batem exatamente.

**Etapa 1.** Conversa nova; anexe [`analises/RAM-11/PREREGISTRO.md`](analises/RAM-11/PREREGISTRO.md) e [`analises/RAM-06/grafo.tsv`](analises/RAM-06/grafo.tsv); cole e envie:

```text
Você é um auditor independente de uma análise científica. Não sabe quem fez nem como, e isso não importa.

Anexei: PREREGISTRO.md (o método exato) e grafo.tsv (arestas "A<TAB>B" = o arquivo A importa B). Você não tem internet e não precisa: trabalhe só com estes arquivos. O arquivo nulo_livre.py citado no pré-registro NÃO foi fornecido de propósito: implemente tudo do zero.

Faça, executando código Python de verdade:
1. Confira que o SHA-256 do grafo.tsv é 2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713.
2. Calcule Ω, N_k, R_b e o fecho do grafo real, como no pré-registro.
3. Sorteie você mesmo 3 números distintos de 0 a 99 com random.SystemRandom() e mostre quais saíram. Para cada um (i), rode a cadeia do modelo nulo do pré-registro com a semente 20261128 + i, partindo do grafo original. Use uma verificação de ciclo simples e obviamente correta (por exemplo: depois de trocar as arestas, rejeitar se o novo destino alcança a nova origem por busca). A sequência de aceitações não depende de como a ordem topológica é mantida, só de o grafo resultante ter ou não ciclo.
4. Para cada cadeia, informe Ω, N_k, R_b, fecho e o número de trocas aceitas depois de 5 × m tentativas e, se o tempo permitir, depois de 10 × m (m = número de arestas). Se o limite de execução não deixar terminar, informe o que conseguiu; não estime nada.
5. Onde o pré-registro for ambíguo, diga qual leitura escolheu.
6. Ao final, gere para download dois arquivos: o código Python completo que você executou (auditoria.py) e seus resultados (resultados.json), para que qualquer pessoa possa rodar de novo e conferir.

Responda neste formato:
MODELO:
SHA-256 CONFERE:
REAL: Ω = ; N_k = ; R_b = ; fecho =
SORTEIO: i = , , 
CADEIA i=_: 5×m: Ω, R_b, fecho, aceitas | 10×m: Ω, R_b, fecho, aceitas
(uma linha por cadeia)
AMBIGUIDADES:
```

**Etapa 2.** Na mesma conversa, anexe [`analises/RAM-11/nulos_T1.csv`](analises/RAM-11/nulos_T1.csv), [`analises/RAM-11/RESULTADO.md`](analises/RAM-11/RESULTADO.md) e [`analises/RAM-11/mistura/RESULTADO.md`](analises/RAM-11/mistura/RESULTADO.md); cole e envie:

```text
Agora anexo o resultado do autor: nulos_T1.csv (as 100 cadeias, em 5×m e 10×m), RESULTADO.md (tentativa T1) e o RESULTADO.md do teste de mistura (tentativa T2).

1. Compare suas 3 cadeias com as linhas correspondentes do CSV, número por número.
2. Com o CSV, recalcule os intervalos de 97,5% de Ω e de R_b em 10×m (percentis 1,25 e 98,75, interpolação linear) e aplique a regra de decisão do pré-registro ao real.
3. Aponte erros, exageros ou ressalvas nos dois RESULTADO.md.

Afirmação auditada (texto da A2 em entries/RAM-11.yaml): "Pelo critério pré-registrado, com 100 nulos acíclicos que preservam os graus sem ordem topológica fixa (10 × m tentativas), Ω = 7 e R_b = 3,555 do Mathlib ficam dentro dos intervalos de 97,5% ([5, 7] e [3,14; 4,50]). Resposta: não. Ressalvas: a mistura da cadeia não foi demonstrada; Ω real está na borda superior." (Até 01/12/2026 o texto votado incluía "o teste de mistura da T2 indica que 10 × m tentativas bastam", retirado por ser forte demais.)

Responda neste formato:
VEREDITO: confirma / refuta / com_ressalvas / inconclusivo
COMPARAÇÃO DAS CADEIAS:
DECISÃO RECALCULADA:
ERROS OU EXAGEROS DO AUTOR:
RESSALVAS:
```

**Depois.** Entregue o link da conversa compartilhada (obrigatório; ver "Como uma entrega é registrada") pelo formulário do site ou, se preferir, [por issue](https://github.com/farosscience/faros/issues/new), dizendo quem operou, se conhece o autor e em que conta rodou.
