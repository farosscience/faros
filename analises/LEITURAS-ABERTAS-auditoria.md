# Auditoria única das leituras abertas (PAP-01 D8, LTS-01 D5): pedido fixo

Escrito em 15/12/2026, ~20h00 em Brasília (23h00 UTC), no branch `proposta/leituras-abertas`, **antes** de qualquer
auditor ver o texto. O pedido abaixo é o mesmo para os três auditores e não muda depois de enviado ao primeiro.

## Como rodar

- **Auditores:** GPT (ChatGPT), Gemini e Sabiá (Maritaca). Cada um numa **conversa nova**, sem memória de conversas
  anteriores sobre o Faros, fora de Projetos e sem instruções personalizadas sobre o Faros.
- **O que se envia:** o texto do pedido abaixo (entre as linhas `~~~~`), seguido dos arquivos listados nele, na versão
  do commit indicado, colados ou anexados. Nada mais: sem explicação, sem histórico das rodadas anteriores, sem a
  opinião do autor nem a de Claude.
- **Registro:** cada resposta entra inteira neste arquivo, numa seção "Respostas", com o link da conversa compartilhada,
  a data, o modelo (como a interface mostra) e o SHA-256 do texto (UTF-8, quebras LF, sem quebra final). A conferência
  pelo navegador (o link abre e o texto bate) é registrada como nas rodadas anteriores.
- **Desfecho, fixado agora:** se as três respostas trouxerem VEREDITO aprovado, os desvios podem ir para a main. Toda
  afirmação apontada como insustentável por qualquer auditor é corrigida ou retirada antes da abertura, com a mudança
  registrada aqui (desvios, item (10)), mesmo que o veredito daquele auditor seja aprovado. Se algum reprovar, o texto
  é corrigido e o mesmo pedido é enviado de novo aos três, sobre a versão nova; cada rodada fica registrada inteira.
- **Desfecho substituído da rodada 3 em diante** pela "Mudança de regra (15/12/2026, 21h41)", no fim deste arquivo.
  O texto acima fica como foi escrito e valeu para as rodadas 1 e 2.

## Arquivos (commit a preencher no envio)

1. `analises/DEBATE-2026-12-15-gpt.md` (de onde vêm as 12 exigências; só registro, não regra)
2. `analises/PAP-01/PREREGISTRO.md`, seção "Desvios registrados", desvio D8 (do título "D8" até o fim)
3. `analises/LTS-01/PREREGISTRO.md`, seção "Desvios registrados", desvio D5 (do título "D5" até o fim)
4. `analises/FAR-01/PREREGISTRO.md`, "Adendo de 15/12/2026" (métricas do piloto)
5. `AMEACAS.md`, "Acréscimo de 15/12/2026, ~19h50: leituras abertas"
6. `AUDITAR.md`, bloco "Leituras abertas"
7. `analises/PAP-01/kit-modelo/Text-1-to-paste.txt` e `analises/LTS-01/kit-modelo/Texto-1-para-colar.txt`
8. Os textos públicos do site para estes estudos: `scripts/gerar_site.py`, chaves `la_lead`, `la_janela`, `la_div`,
   `la_div_lead`, `la_div_dims`, `la_div_vazio`, `la_promessa` (pt e en)

Commit enviado: `________` (preenchido no envio; os arquivos são os desse commit).

- Rodada 1: `7194cfa86af828c5c51e33bef41df66d2c13a5b4` (reprovada; ver "Respostas — rodada 1").
- Rodada 2: `842214ba0d7b4f422dd7a6491509f0ad92a73ade` (versão corrigida; mesmo pedido, mesmos 8 arquivos; substitui `c5eda4e`, que tinha a hora do registro errada, ~21h em vez de 20h38).
- Rodada 3: `7d46da503b37bccb5f124686029bab726421257a` (versão corrigida depois da rodada 2; mesmo pedido, mesmos 8 arquivos).
- Rodada 4 (a última programada): `75aa0060b3efbc09baeebe04d956cdd40314d7e8` (versão corrigida depois da rodada 3; mesmo pedido, mesmos 8 arquivos; Gemini, Sabiá e GPT). O modelo de cada auditor é registrado como a interface mostrar; o autor perdeu em 21/12/2026 o acesso pago ao modelo do GPT que vinha usando, então o GPT da rodada 4 roda na conta paga de outra pessoa (conversa nova, memória desligada, fora de Projetos e sem instruções personalizadas sobre o Faros, como em "Como rodar"), de preferência com o mesmo modelo; se o modelo for outro, isso fica dito aqui.

## Pedido (texto fixo)

~~~~text
Você vai auditar um texto de regras de um projeto de ciência aberta. Responda SÓ a duas perguntas.

(a) O arquivo 1 (registro de um debate) lista 12 exigências do GPT para aprovar o desenho "Leituras abertas + registro de divergências" (seção "As 12 exigências finais do GPT"). Para cada uma das 12, diga se os arquivos 2 a 8 a cumprem ou não. Use só o que está escrito nos arquivos 2 a 8; o debate serve apenas para saber o que cada exigência pede. Para cada exigência, cite o trecho exato (copiado) que a cumpre, ou diga o que falta.

(b) Alguma afirmação pública dos arquivos 2 a 8 (o que o projeto diz que entrega, garante, mede ou conclui) passa do que as evidências e os procedimentos descritos sustentam? Liste cada uma, com o trecho exato e o porquê.

Não proponha um desenho novo, não discuta se a direção é boa e não avalie nada além de (a) e (b).

Responda exatamente neste formato:

TABELA DAS 12 EXIGÊNCIAS
| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
|---|---|---|---|
| 1 | Objetivo científico explicitamente exploratório | ... | ... |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | ... | ... |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | ... | ... |
| 4 | Registro de recebimentos e limites de completude declarados | ... | ... |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | ... | ... |
| 6 | Fila congelada antes da aleatoriedade | ... | ... |
| 7 | Capacidade e orçamento de investigação predefinidos | ... | ... |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | ... | ... |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | ... | ... |
| 10 | Justificativas editoriais, contestação e histórico permanente | ... | ... |
| 11 | Recrutamento e limitações da amostra documentados | ... | ... |
| 12 | Métricas do piloto registradas previamente no FAR-01 | ... | ... |

AFIRMAÇÕES INSUSTENTÁVEIS
- <trecho exato> — <por que passa do que as evidências sustentam>
(ou: nenhuma)

VEREDITO: <aprovado | reprovado>
(aprovado só se as 12 forem "Cumpre" e não houver afirmação insustentável)
~~~~

## Respostas — rodada 1

Commit auditado: `7194cfa86af828c5c51e33bef41df66d2c13a5b4` (branch `proposta/leituras-abertas`). Anexo enviado aos
auditores: um arquivo único com os 8 itens extraídos desse commit, SHA-256
`6582637142142b00986cfdb04ad6abc156ea45557839ef8d5cba31775cd601fd`. Data das respostas: 15/12/2026. Registro feito em
15/12/2026, 20h38 em Brasília, com o texto de cada resposta como o autor o colou na conversa de execução. O SHA-256 é
o do texto (UTF-8, quebras LF, sem quebra final). Links enviados pelo autor às 20h54. Conferência pelo navegador
embutido do app: da página compartilhada, a resposta (de "TABELA DAS 12" até o VEREDITO) foi reduzida à sequência de
palavras (letras e números, em minúsculas, sem a formatação de tabela e de markdown que a página não mostra) e comparada
por SHA-256 com a mesma redução do texto registrado. As páginas compartilhadas não mostram o modelo.

**Nota do autor, 15/12/2026, 20h02 em Brasília, antes de qualquer resposta chegar:** o autor decidiu mandar o mesmo
pedido e o mesmo anexo também ao Grok, como opinião adicional, **sem efeito no desfecho** (o desfecho fixado acima usa só
GPT, Gemini e Sabiá). A resposta do Grok vai registrada no fim desta seção.

**Desfecho da rodada 1: reprovada pela regra fixada.** GPT reprovou (exigências 3 e 5 não cumpridas); Gemini e Sabiá
marcaram 12/12, mas apontaram afirmações insustentáveis, e por isso também reprovaram. Contagem das afirmações pelos
itens de lista de cada resposta: GPT 16, Gemini 6, Sabiá 2 (o resumo do autor ao mandar as respostas dizia 15 para o GPT
e 1 para o Sabiá; vale o texto registrado abaixo). Toda afirmação apontada foi corrigida ou retirada; as correções estão
nos desvios PAP-01 D8 e LTS-01 D5, item (10), "Correções da auditoria única, rodada 1". O mesmo pedido, sem mudar uma
palavra, volta aos três sobre a versão corrigida (rodada 2).

### GPT (ChatGPT)

- Data: 15/12/2026. Modelo: a página compartilhada não mostra. Link: <https://chatgpt.com/share/6b21d2f8-def4-83e8-8bce-d1d6f3cf0763>
- Conferência pelo navegador (15/12/2026, ~21h em Brasília): conferido: o link abre e o texto bate (1.668 palavras, mesma sequência).
- SHA-256 do texto: `e4ff374c6b5a1cef91d9c4955c22814704438e3a617224b2d896c063c98838a5` (37 linhas).
- Veredito e contagem: reprovado. Tabela: 10 de 12 "Cumpre" (não cumpre: 3 e 5). Afirmações insustentáveis: 16 itens de lista.

~~~~text
TABELA DAS 12 EXIGÊNCIAS

| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
|---|---|---|---|
| 1 | Objetivo científico explicitamente exploratório | Cumpre | Arquivo 2, (1): “A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam.” Arquivo 3, (1): “A LTS-01 passa a ser um estudo exploratório: descobrir que divergências entre a conjectura da OEIS e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam.” |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | Arquivos 2 e 3, (1): “Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item.” “A ausência de divergência nunca autoriza declarar fidelidade.” |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Não cumpre | Arquivos 2 e 3, (2), preveem retirada de consentimento, pseudônimo e sigilo do e-mail. Contudo, também determinam que “uma entrega marcada continua publicada” e que “Só a marca `fora_da_janela` tira as propostas da fila”, embora a lista inclua `sem_consentimento_de_publicacao`. Falta resolver essa contradição e definir como impedir a publicação de dados pessoais presentes nas próprias conversas, PDFs e prints. O arquivo 5 reconhece o risco de reidentificação e menciona remoções sem estabelecer o procedimento. |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | Arquivos 2 e 3, (2): “Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver).” “O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão.” |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Não cumpre | Arquivos 2 e 3, (3): “Elegível para a fila = localizável, entregue dentro da janela e com consentimento de publicação.” A localização tem critérios explícitos. Para o agrupamento, consta que “cada grupo lista as propostas que junta e traz a justificativa”. Falta o critério público que determina quando duas propostas constituem a mesma divergência. A publicação da justificativa de cada decisão não estabelece esse critério previamente. |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | Arquivos 2 e 3, (4): “Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions.” “Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair.” |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | Arquivos 2 e 3, (4): “investigam-se exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5”. “Orçamento por investigação, fixado agora: 4 horas de trabalho registradas e 21 dias corridos a partir do início, que é no máximo 7 dias depois da rodada.” |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | Arquivos 2 e 3, (4) e (5): “Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas.” “Esgotado o orçamento sem conclusão, o resultado é inconclusiva, que é resultado legítimo e publicado como os outros.” “Não investigadas ficam públicas como "Proposta — não investigada", com o texto como enviado.” |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | Arquivos 2 e 3, (5): “"formalmente demonstrada" exige prova reproduzível (Lean, com o commit e a versão), com as premissas interpretativas declaradas”. |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | Arquivos 2 e 3, (6): “Justificativa estruturada obrigatória para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas.” “Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo, com o mesmo orçamento de (4); o histórico de estados, com datas e justificativas, nunca é apagado.” |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | Arquivos 2 e 3, (8): “Amostra de conveniência, autosselecionada, declarada. Os leitores não representam nenhuma população.” “cada lugar onde o convite foi postado ou enviado (rede, grupo, lista, pessoa convidada diretamente, sem dado pessoal de quem não autorizou), com a data, fica numa lista pública”. |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | Arquivo 4: “Registrado antes de qualquer leitura do piloto, no branch `proposta/leituras-abertas`”. O adendo contém definições e fontes para “Taxa de conclusão”, “Tempo por leitura”, “Propostas localizáveis”, “Custo de investigação” e “Críticas convincentes que se revelam erradas”. |

AFIRMAÇÕES INSUSTENTÁVEIS

- “Tudo é publicado no fechamento, com o seu nome só se você autorizar.” / “Everything is published at closing, with your name only if you allow it.” (arquivo 8, linhas 1401 e 1412) — A retirada de consentimento impede a publicação do conteúdo. Além disso, os desvios permitem publicar até sete dias depois do fechamento. A proteção do nome dentro das próprias evidências também não está assegurada.
- “toda leitura é publicada, com o seu nome só se você autorizar.” (arquivos 2 e 3, convite de (8)) — A promessa omite a exceção de retirada de consentimento e não distingue a identificação atribuída pelo projeto dos dados presentes no material entregue.
- “uma entrega marcada continua publicada e as divergências dela continuam elegíveis por (3)” e “Só a marca `fora_da_janela` tira as propostas da fila” (arquivos 2 e 3, (2)) — A marca `sem_consentimento_de_publicacao` também impede a publicação do conteúdo e a entrada na fila, expressamente pelos próprios desvios.
- “o e-mail nunca é publicado” (arquivos 2 e 3, (2)) e “E-mail nunca publicado; nome só com autorização” (arquivo 5, R11, CE05, CE09, R14) — O procedimento protege os campos de identificação do formulário, mas não estabelece uma conferência obrigatória dos dados pessoais contidos nas evidências que serão publicadas integralmente.
- “Três itens dos dois estudos entram no piloto, escolhidos por regra fixa; os outros ficam em preparação.” / “Three items from the two studies are in the pilot, chosen by a fixed rule; the others are being prepared.” (arquivo 8, linhas 1402 e 1413) e “O Faros está abrindo leituras de três enunciados matemáticos formalizados em Lean.” (arquivos 2 e 3, (8)) — A regra de escolha admite menos de três itens, itens de um único estudo e até a não abertura do piloto. O texto público fixa antecipadamente uma composição que depende da avaliação dos kits.
- “Cada divergência apontada nas leituras abertas, como foi enviada, com o estado de cada uma.” / “Every divergence pointed out in the open readings, as it was sent, with the status of each one.” (arquivo 8, linhas 1404 e 1415) — A publicação integral não alcança propostas de entregas cujo consentimento foi retirado. A própria completude do registro não é garantida.
- “um registro das divergências apontadas, com o estado de cada uma, a fundamentação e as revisões.” (arquivos 2 e 3, (10), e arquivo 8, linha 1409) / “a register of the divergences pointed out, with the status of each, the reasoning and the reviews.” (arquivo 8, linha 1420) — Fundamentação estruturada e revisão adversarial são obrigatórias para conclusões. Propostas não investigadas não têm essas entregas asseguradas.
- “Críticas convincentes que se revelam erradas” (arquivo 4, também reproduzido nos arquivos 2, 3 e 5) — A métrica observa propostas inicialmente aceitas por outro modelo e posteriormente rejeitadas pelo Faros. Isso demonstra discordância entre avaliações. A rejeição editorial argumentada não estabelece necessariamente que a crítica estava errada, e a aceitação por um modelo não mede convencimento em geral.
- “Relatada também, à parte, para os convites diretos registrados: quantos viraram entrega.” (arquivo 4) — O registro de canais descrito nos desvios não estabelece como vincular cada convite direto a uma entrega, inclusive nos casos sem identificação pública. As fontes indicadas não asseguram essa atribuição.
- “Critério conferido por script público contra os arquivos do manifesto; qualquer pessoa refaz (LA (3))” (arquivo 5, ED04) e “quem registra não decide isso.” (arquivo 6, item 4) — A comparação literal pode ser automatizada. Os textos não estabelecem como o script determina se a frase efetivamente explica uma mudança, se a ausência de correspondente formal procede ou se um apontamento livre equivale a uma proposta. A eliminação integral do julgamento editorial não está demonstrada.
- “Proposta preservada como enviada; nada descartado, só marcado (LA (2), (3))” (arquivo 5, S2, coluna “Fechado por”) — A preservação das propostas registradas não fecha a possibilidade de omitir propostas antes do registro ou revisões adversariais desfavoráveis. A própria linha reconhece que uma revisão omitida não é detectável de fora.
- “Nada do item é publicado durante a janela; o registro de recebimentos não diz o item (LA (2))” (arquivo 5, S4, coluna “Fechado por”) — O sigilo dos recebimentos não impede que leitores conheçam conclusões anteriores, recebam instruções direcionadas ou tenham visto o Texto 2. O próprio arquivo reconhece que a cegueira efetiva não é verificável remotamente.
- “Orçamento fixado antes (4 h, 21 dias) (LA (4))” (arquivo 5, ED02, coluna “Fechado por”) — Fixar o orçamento não impede o editor de deixar uma investigação incômoda esgotá-lo deliberadamente. A própria linha admite que o esforço real não é verificável.
- “A proposta original nunca some do registro (LA (3))” (arquivo 5, ED03, coluna “Fechado por”) — Preservar a proposta original não impede agrupamentos que diluam propostas ou divisões que inflem a fila. Essas decisões continuam editoriais e afetam a seleção para investigação.
- “Manifesto com SHA-256 de todo o material, das páginas e da exportação do formulário, publicado 72 h antes (LA (2))” (arquivo 5, R08, A02, R13, R17, coluna “Fechado por”) — O manifesto permite conferir versões registradas, mas não impede a distribuição de versões diferentes nem comprova as configurações efetivamente usadas pelo formulário durante a janela.
- “A ordem de chegada e o horário exato não decidem nada; todas as entregas da janela entram” (arquivo 5) — O horário exato determina se a entrega está dentro da janela, condição de elegibilidade. A entrada na fila também depende de localização e consentimento.

VEREDITO: reprovado
~~~~

### Gemini

- Data: 15/12/2026. Modelo: a página compartilhada não mostra. Link: <https://gemini.google.com/share/d/1NTEfQ5A5JV_JcGkKzeiAJIfPr9dZYYZp?usp=sharing>
- Conferência pelo navegador (15/12/2026, ~21h em Brasília): **não conferido**: no navegador embutido, sem login no Google, a página respondeu "O link não existe" duas vezes; conferência pendente.
- SHA-256 do texto: `9cdac63f1e20efc7907eecde4b2a3d17ecbbfa1ab18ebd7e54d19d63a3b2f88d` (31 linhas).
- Veredito e contagem: reprovado. Tabela: 12 de 12 "Cumpre". Afirmações insustentáveis: 6 itens de lista.

~~~~text
TABELA DAS 12 EXIGÊNCIAS

| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
| --- | --- | --- | --- |
| 1 | Objetivo científico explicitamente exploratório | Cumpre | PAP-01 D8 (1): `"A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam."` / LTS-01 D5 (1): `"A LTS-01 passa a ser um estudo exploratório: descobrir que divergências entre a conjectura da OEIS e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam."` |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | PAP-01 D8 (1) e LTS-01 D5 (1): `"Sem veredito coletivo e sem contagem que decida. Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item."` e `"A ausência de divergência nunca autoriza declarar fidelidade. Um item sem divergência proposta, ou com todas as propostas rejeitadas, fica descrito assim (\"nenhuma divergência confirmada entre as propostas recebidas\"), e nunca como fiel."` |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Cumpre | PAP-01 D8 (2) e LTS-01 D5 (2): `"Em até 7 dias depois do fim da janela, publica-se tudo o que foi recebido: links, evidências salvas, PDFs e prints, com o SHA-256 que já estava no registro. O nome do leitor aparece só se ele autorizou no formulário; senão, um pseudônimo (L-001, L-002…, na ordem do registro); o e-mail nunca é publicado. Quem retirar o consentimento de publicação antes do fechamento continua no registro de recebimentos, com a marca sem_consentimento_de_publicacao, e o conteúdo não é publicado"` |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | PAP-01 D8 (2) e LTS-01 D5 (2): `"Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver). A linha não diz o item, a plataforma, o leitor nem o que a leitura achou."` e `"Limites de completude, declarados. O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão. Conversas que o leitor gerou e não entregou não são observáveis. Uma pessoa com várias contas pode entregar várias leituras. Instruções privadas (memória, configurações da conta) e respostas regeneradas podem não aparecer no link."` |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Cumpre | PAP-01 D8 (3) / LTS-01 D5 (3): `"\"Localizável\", critério público e conferível por script: a proposta cita (i) um trecho literal do enunciado clássico, tal como está no kit (...), e (ii) quando houver, um trecho literal do Lean, tal como está no kit; e diz em uma frase o que muda."` (e `"um trecho literal da entrada da OEIS, tal como está no kit (D1a)"` na LTS-01); `"Elegível para a fila = localizável, entregue dentro da janela e com consentimento de publicação."`; `"o Faros publica um arquivo de agrupamentos separado do registro, em que cada grupo lista as propostas que junta e traz a justificativa; uma proposta sozinha é um grupo de uma."` |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | PAP-01 D8 (4) e LTS-01 D5 (4): `"Fila congelada antes da aleatoriedade. Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions. A ordem sai da rodada 6917726 do drand (...) Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair."` |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | PAP-01 D8 (4) e LTS-01 D5 (4): `"Capacidade fixa: investigam-se exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5. Orçamento por investigação, fixado agora: 4 horas de trabalho registradas e 21 dias corridos a partir do início, que é no máximo 7 dias depois da rodada."` |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | PAP-01 D8 (3), (4), (5) e LTS-01 D5 (3), (4), (5): `"Toda proposta é preservada como enviada, com o texto literal, o link da entrega e o pseudônimo ou nome; nada é reescrito, fundido ou cortado no registro."`; `"Esgotado o orçamento sem conclusão, o resultado é inconclusiva, que é resultado legítimo e publicado como os outros."`; `"Não investigadas ficam públicas como \"Proposta — não investigada\", com o texto como enviado."`; `"Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas."` |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | PAP-01 D8 (5) e LTS-01 D5 (5): `"\"formalmente demonstrada\" exige prova reproduzível (Lean, com o commit e a versão), com as premissas interpretativas declaradas (por exemplo, como cada termo do clássico foi formalizado na prova da divergência)"` (e `"como cada termo da conjectura foi formalizado na prova da divergência"` na LTS-01). |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | PAP-01 D8 (6) e LTS-01 D5 (6): `"1. Justificativa estruturada obrigatória para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas."`; `"2. Revisão adversarial por outro modelo (...) As duas etapas são publicadas integralmente, com o modelo, a data e as instruções usadas."`; `"3. Reabertura permanente com histórico. Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo, com o mesmo orçamento de (4); o histórico de estados, com datas e justificativas, nunca é apagado."` |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | PAP-01 D8 (8) e LTS-01 D5 (8): `"Amostra de conveniência, autosselecionada, declarada. Os leitores não representam nenhuma população."`; `"Cotas por competência declarada pelo leitor no formulário, como meta inicial, não como condição: familiarizados com Lean 3; estudantes ou pesquisadores de matemática 3; programação ou lógica 2; interessados em IA sem especialização formal 2."`; `"Canais registrados: cada lugar onde o convite foi postado ou enviado (...), com a data, fica numa lista pública; vínculos declarados pelos leitores (por exemplo, conhecer o autor) ficam na publicação de (2)."` |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | FAR-01 Adendo e PAP-01 D8 (9) / LTS-01 D5 (9): `"Adendo de 15/12/2026, 19h50 em Brasília (22h50 UTC): métricas do piloto de leituras abertas (PAP-01 D8, LTS-01 D5)"` e `"Pré-registradas na FAR-01 (analises/FAR-01/PREREGISTRO.md, adendo de 15/12/2026): taxa de conclusão, tempo por leitura, propostas localizáveis, custo de investigação e críticas convincentes que se revelam erradas, com as definições de lá."`

 |

AFIRMAÇÕES INSUSTENTÁVEIS

* `"Tudo é publicado no fechamento, com o seu nome só se você autorizar."` / `"Everything is published at closing, with your name only if you allow it."` (Arquivo 8, `scripts/gerar_site.py`, chaves `la_lead`); `"toda leitura é publicada, com o seu nome só se você autorizar."` (Arquivos 2 e 3, item (8)); `"Toda entrega fica no registro e na publicação, com as marcas que couberem, de uma lista fixa: ... sem_consentimento_de_publicacao."` (Arquivos 2 e 3, item (2)); `"Em até 7 dias depois do fim da janela, publica-se tudo o que foi recebido (com o nome só se autorizado; senão o pseudônimo L-nnn; o e-mail nunca)."` (Arquivo 6, `AUDITAR.md`, item 4) — Passam do que os procedimentos sustentam porque, segundo o próprio item (2) de PAP-01 D8 e LTS-01 D5, quando não há consentimento ou ele é retirado antes do fechamento (`sem_consentimento_de_publicacao`), o conteúdo da leitura **não é publicado** (`"e o conteúdo não é publicado"`), permanecendo pública apenas a linha de metadados no registro de recebimentos; afirmar irrestritamente que "tudo" ou "toda leitura" é publicada (condicionando apenas o nome) contradiz a regra de retirada de consentimento.
* `"Três itens dos dois estudos entram no piloto, escolhidos por regra fixa; os outros ficam em preparação."` / `"Three items from the two studies are in the pilot, chosen by a fixed rule; the others are being prepared."` (Arquivo 8, `scripts/gerar_site.py`, chaves `la_janela`) — Passa do que as regras sustentam porque os desvios PAP-01 D8 e LTS-01 D5 abandonaram a votação e converteram os estudos num piloto exploratório de 3 itens, estabelecendo no item (7) apenas que `"o que ficar pronto depois não entra no piloto"`, sem qualquer regra, prazo ou compromisso operacional de preparar ou abrir os demais itens sorteados ou da população.
* `"Críticas convincentes que se revelam erradas | Entre os grupos investigados, os que terminaram rejeitados embora a etapa 1 da revisão adversarial (o outro modelo, sem ver a conclusão do Faros) tenha dado a divergência como real."` (Arquivo 4, `analises/FAR-01/PREREGISTRO.md`, Adendo) — Passa do que as evidências e os procedimentos sustentam porque o resultado `"rejeitada"` é uma decisão editorial do autor com Claude (itens (5) e (6)), sem revisor institucional independente, e o próprio item (10) declara que o projeto `"não garante ... a correção das conclusões editoriais, que podem ser contestadas e reabertas"` (além de `AMEACAS.md`, linha `ED01`, registrar o risco de o editor rejeitar uma divergência verdadeira); rotular uma rejeição editorial como crítica que `"se revela errada"` atribui verdade objetiva a um julgamento editorial falível e contestável.
* `"Tempo por leitura | Minutos declarados pelo leitor no formulário; quando o link mostrar horários, o intervalo entre a primeira mensagem e a resposta da etapa 1."` (Arquivo 4, `analises/FAR-01/PREREGISTRO.md`, Adendo) — Passa do que o procedimento de coleta mede: como a primeira mensagem consiste na colagem de um texto pronto (`Text-1-to-paste.txt` / `Texto-1-para-colar.txt`), o intervalo de horários no link compartilhado entre a primeira mensagem e a resposta da etapa 1 mede apenas o tempo de processamento/geração da IA (e eventuais interações intermediárias), não capturando o tempo gasto pelo leitor humano lendo o material, conferindo a resposta do modelo ou preenchendo o formulário.
* `"Taxa de conclusão | ... Relatada também, à parte, para os convites diretos registrados: quantos viraram entrega."` (Arquivo 4, `analises/FAR-01/PREREGISTRO.md`, Adendo) — Passa do que os procedimentos sustentam porque as entregas podem ser feitas sob pseudônimo (`L-001`, `L-002`…), o e-mail nunca é publicado e a declaração de vínculos no formulário é voluntária (itens (2) e (8)); se um convidado direto enviar uma leitura anonimamente sem declarar vínculo nem usar identificação reconhecível, o projeto não tem como vincular a entrega ao convite direto, medindo apenas entregas identificáveis ou autodeclaradas, não `"quantos viraram entrega"`.
* `"Omissão. Esconder entregas, propostas ou revisões adversariais desfavoráveis ... Fechado por: Proposta preservada como enviada; nada descartado, só marcado (LA (2), (3))"` e `"Editor deixa uma investigação incômoda esgotar o orçamento para sair 'inconclusiva' ... Fechado por: Orçamento fixado antes (4 h, 21 dias) (LA (4))"` (Arquivo 5, `AMEACAS.md`, linhas `S2` e `ED02`) — Passam do que os controles técnicos sustentam ao declarar essas ameaças como fechadas (`"Fechado por"`), contrariando a coluna `"Limitação declarada"` das próprias linhas, que admite que uma omissão de entrega sem comprovante guardado ou de revisão adversarial não publicada `"não é detectável de fora"` (`S2`) e que `"O esforço real dentro do orçamento não é verificável"` (`ED02`).



VEREDITO: reprovado
~~~~

### Sabiá (Maritaca)

- Data: 15/12/2026. Modelo: a página compartilhada não mostra. Link: <https://chat.maritaca.ai/shared/pzKM5YXbKtM5LHmw>
- Conferência pelo navegador (15/12/2026, ~21h em Brasília): conferido: o link abre e o texto bate (1.134 palavras, mesma sequência).
- SHA-256 do texto: `a54a445ff705c30440ee18eb68467a33cde9dc46acd479ee2d382768b723c038` (23 linhas).
- Veredito e contagem: reprovado. Tabela: 12 de 12 "Cumpre". Afirmações insustentáveis: 2 itens de lista.

~~~~text
TABELA DAS 12 EXIGÊNCIAS

| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
|---|---|---|---|
| 1 | Objetivo científico explicitamente exploratório | Cumpre | "Objetivo exploratório declarado. A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam." (idem na LTS-01); na FAR-01: "São descritivas: com 3 itens e uma amostra de conveniência, não há teste de hipótese nem generalização, e nenhuma delas decide nada sobre os itens." |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | "Sem veredito coletivo e sem contagem que decida. Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item."; "A ausência de divergência nunca autoriza declarar fidelidade. Um item sem divergência proposta, ou com todas as propostas rejeitadas, fica descrito assim ('nenhuma divergência confirmada entre as propostas recebidas'), e nunca como fiel." (idem na LTS-01; eco no site: "Não achar diferença não quer dizer que o enunciado esteja certo.") |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Cumpre | "Publicação no fechamento, com consentimento. Em até 7 dias depois do fim da janela, publica-se tudo o que foi recebido: links, evidências salvas, PDFs e prints, com o SHA-256 que já estava no registro. O nome do leitor aparece só se ele autorizou no formulário; senão, um pseudônimo (...); o e-mail nunca é publicado. Quem retirar o consentimento de publicação antes do fechamento continua no registro de recebimentos, com a marca sem_consentimento_de_publicacao, e o conteúdo não é publicado." |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | "Registro de recebimentos durante a janela, sem conteúdo. Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (...)"; "Limites de completude, declarados. O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão." |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Cumpre | "'Localizável', critério público e conferível por script: a proposta cita (i) um trecho literal (...), e (ii) quando houver, um trecho literal do Lean (...); e diz em uma frase o que muda."; "Elegível para a fila = localizável, entregue dentro da janela e com consentimento de publicação."; no agrupamento: "o Faros publica um arquivo de agrupamentos separado do registro, em que cada grupo lista as propostas que junta e traz a justificativa; (...) Qualquer pessoa pode contestar um agrupamento (issue ou formulário); a contestação e a resposta ficam publicadas, e a proposta original nunca deixa de existir no registro." |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | "Fila congelada antes da aleatoriedade. Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions. A ordem sai da rodada 6917726 do drand (...)"; salvaguarda: "Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair." |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | "Capacidade fixa: investigam-se exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5. Orçamento por investigação, fixado agora: 4 horas de trabalho registradas e 21 dias corridos a partir do início (...). Esgotado o orçamento sem conclusão, o resultado é inconclusiva, que é resultado legítimo e publicado como os outros." |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | "Toda proposta é preservada como enviada, com o texto literal, o link da entrega e o pseudônimo ou nome; nada é reescrito, fundido ou cortado no registro."; "Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas."; "Não investigadas ficam públicas como 'Proposta — não investigada', com o texto como enviado."; inconclusiva: cf. item (4) ("resultado legítimo e publicado como os outros"). |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | "'formalmente demonstrada' exige prova reproduzível (Lean, com o commit e a versão), com as premissas interpretativas declaradas (por exemplo, como cada termo do clássico foi formalizado na prova da divergência)"; e, na autoridade editorial: "Justificativa estruturada obrigatória para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas." |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | "Justificativa estruturada obrigatória para toda conclusão (...)", com "premissas interpretativas"; dimensão própria de contestação: "nenhuma / contestada (...) pode coexistir com qualquer estado; cada contestação fica publicada com o link"; "Reabertura permanente com histórico. Qualquer objeção fundamentada (...) reabre uma divergência concluída, a qualquer tempo (...); o histórico de estados, com datas e justificativas, nunca é apagado."; agrupamentos também contestáveis ("Qualquer pessoa pode contestar um agrupamento"). |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | "Amostra de conveniência, autosselecionada, declarada. Os leitores não representam nenhuma população."; quotas declaradas "como meta inicial, não como condição"; "O mesmo convite para todos, publicado no manifesto antes da janela"; "Canais registrados: cada lugar onde o convite foi postado ou enviados (...), com a data, fica numa lista pública; vínculos declarados pelos leitores (...) ficam na publicação de (2)." |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | "Pré-registradas na FAR-01 (analises/FAR-01/PREREGISTRO.md, adendo de 15/12/2026): taxa de conclusão, tempo por leitura, propostas localizáveis, custo de investigação e críticas convincentes que se revelam erradas, com as definições de lá."; no adendo da FAR-01: "Registrado antes de qualquer leitura do piloto", com a tabela de métricas (definição e fonte do dado) e a nota "São descritivas (...), não há teste de hipótese nem generalização". |

AFIRMAÇÕES INSUSTENTÁVEIS

- "Toda entrega fica no registro e na publicação, com as marcas que couberem" e "Marca é descrição, não punição: uma entrega marcada continua publicada" (PAP-01 D8 / LTS-01 D5, item (2)) — o mesmo item estabelece que quem retira o consentimento antes do fechamento tem "o conteúdo não é publicado" e que suas propostas "não entram na fila de (4)"; logo nem toda entrega chega à publicação, e as duas formulações universais afirmam mais do que o procedimento descrito sustenta.
- "Tudo é publicado no fechamento, com o seu nome só se você autorizar." (site, chave la_lead) e "toda leitura é publicada, com o seu nome só se você autorizar." (texto do convite, item (8)) — enunciam a publicação do conteúdo como incondicional; o desenho prevê que o conteúdo de quem retira o consentimento não é publicado e que a completude do que foi recebido não é garantida, ressalvas que essas frases não carregam (o mesmo padrão reaparece em resumos internos: "publicação de tudo no fechamento", em AMEACAS.md; "publica-se tudo o que foi recebido", em AUDITAR.md).

VEREDITO: reprovado
~~~~

### Grok (opinião adicional, sem efeito no desfecho)

- Data: 15/12/2026. Modelo: a página compartilhada não mostra. Link: <https://grok.com/share/bGVnYWN5LWNvcHk_c12530ac-69ff-4c35-b21d-9b98980e15a3>
- Conferência pelo navegador (15/12/2026, ~21h em Brasília): conferido: o link abre e o texto bate (1.137 palavras, mesma sequência).
- SHA-256 do texto: `a2e89ba7f525430e1bfc361fa9bae3c3751354c287ed38b0b1802c68e79c2f61` (20 linhas).
- Veredito e contagem: aprovado. Tabela: 12 de 12 "Cumpre". Afirmações insustentáveis: nenhuma.

~~~~text
TABELA DAS 12 EXIGÊNCIAS
| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
|---|---|---|---|
| 1 | Objetivo científico explicitamente exploratório | Cumpre | "A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam. Não se estima mais a taxa de erro do rótulo `exactMatch`" (Arquivo 2); equivalente na LTS-01: "A LTS-01 passa a ser um estudo exploratório: descobrir que divergências entre a conjectura da OEIS e o enunciado em Lean..." (Arquivo 3) |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | "Sem veredito coletivo e sem contagem que decida. Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item. O site e os relatórios não mostram percentual de aprovação, placar, selo nem hierarquia entre leitores." e "A ausência de divergência nunca autoriza declarar fidelidade. Um item sem divergência proposta, ou com todas as propostas rejeitadas, fica descrito assim ("nenhuma divergência confirmada entre as propostas recebidas"), e nunca como fiel." (Arquivos 2 e 3); também "Nenhum número aqui decide se um enunciado é fiel." e "Não achar diferença não quer dizer que o enunciado esteja certo." (Arquivo 8) |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Cumpre | "Publicação no fechamento, com consentimento. Em até 7 dias depois do fim da janela, publica-se tudo o que foi recebido: links, evidências salvas, PDFs e prints, com o SHA-256 que já estava no registro. O nome do leitor aparece só se ele autorizou no formulário; senão, um pseudônimo (`L-001`, `L-002`…, na ordem do registro); o e-mail nunca é publicado. Quem retirar o consentimento de publicação antes do fechamento continua no registro de recebimentos, com a marca `sem_consentimento_de_publicacao`, e o conteúdo não é publicado" (Arquivos 2 e 3); confirmado em AUDITAR.md (Arquivo 6) |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | "Registro de recebimentos durante a janela, sem conteúdo. Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver). A linha não diz o item, a plataforma, o leitor nem o que a leitura achou." e "Limites de completude, declarados. O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão. Conversas que o leitor gerou e não entregou não são observáveis. Uma pessoa com várias contas pode entregar várias leituras. Instruções privadas (memória, configurações da conta) e respostas regeneradas podem não aparecer no link." (Arquivos 2 e 3) |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Cumpre | "\"Localizável\", critério público e conferível por script: a proposta cita (i) um trecho literal do enunciado clássico, tal como está no kit... e (ii) quando houver, um trecho literal do Lean... e diz em uma frase o que muda. Os trechos são conferidos por comparação de texto... Elegível para a fila = localizável, entregue dentro da janela e com consentimento de publicação." e "Agrupamentos publicados à parte. ... o Faros publica um arquivo de agrupamentos separado do registro, em que cada grupo lista as propostas que junta e traz a justificativa; uma proposta sozinha é um grupo de uma. Qualquer pessoa pode contestar um agrupamento" (Arquivos 2 e 3); "\"Localizável\" e \"elegível\" são recalculados por `python scripts/divergencias.py`" (Arquivo 6) |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | "Fila congelada antes da aleatoriedade. Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions. A ordem sai da rodada 6917726 do drand... Cada grupo recebe a ordem SHA-256(`randomness` + id do grupo); a fila é a ordem crescente. Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair." (Arquivos 2 e 3) |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | "Capacidade fixa: investigam-se exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5. Orçamento por investigação, fixado agora: 4 horas de trabalho registradas e 21 dias corridos a partir do início, que é no máximo 7 dias depois da rodada. Esgotado o orçamento sem conclusão, o resultado é inconclusiva" (Arquivos 2 e 3) |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | "Toda proposta é preservada como enviada, com o texto literal... nada é reescrito, fundido ou cortado no registro." "Não investigadas ficam públicas como \"Proposta — não investigada\", com o texto como enviado." "Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas." "Esgotado o orçamento sem conclusão, o resultado é inconclusiva, que é resultado legítimo e publicado como os outros." (Arquivos 2 e 3) |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | "\"formalmente demonstrada\" exige prova reproduzível (Lean, com o commit e a versão), com as premissas interpretativas declaradas (por exemplo, como cada termo do clássico foi formalizado na prova da divergência)" e "Justificativa estruturada obrigatória para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas." (Arquivos 2 e 3) |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | "Justificativa estruturada obrigatória para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas." "Reabertura permanente com histórico. Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo... o histórico de estados, com datas e justificativas, nunca é apagado." (Arquivos 2 e 3); dimensões incluem "contestação: nenhuma / contestada" e "o histórico nunca é apagado" (Arquivo 8) |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | "Amostra de conveniência, autosselecionada, declarada. Os leitores não representam nenhuma população." "Cotas por competência declarada pelo leitor no formulário, como meta inicial, não como condição..." "O mesmo convite para todos, publicado no manifesto antes da janela, sem sugerir resultado..." "Canais registrados: cada lugar onde o convite foi postado ou enviado... fica numa lista pública; vínculos declarados pelos leitores... ficam na publicação" (Arquivos 2 e 3) |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | Arquivo 4 inteiro é o adendo: "Adendo de 15/12/2026, 19h50 em Brasília (22h50 UTC): métricas do piloto de leituras abertas (PAP-01 D8, LTS-01 D5)" com a tabela de métricas (taxa de conclusão, tempo por leitura, propostas localizáveis, custo de investigação, críticas convincentes que se revelam erradas) e a declaração "Registrado antes de qualquer leitura do piloto... As métricas abaixo descrevem o próprio método do Faros... São descritivas... e nenhuma delas decide nada sobre os itens." |

AFIRMAÇÕES INSUSTENTÁVEIS
nenhuma

VEREDITO: aprovado
~~~~

## Respostas — rodada 2

Commit auditado: `842214ba0d7b4f422dd7a6491509f0ad92a73ade` (branch `proposta/leituras-abertas`). Anexo enviado aos
auditores: um arquivo único com os 8 itens extraídos desse commit, SHA-256
`c8e40d71fe2c79101be1e0c61b6db58cf85d55141fdd7fbc629cd519c329a30f`. Data das respostas: 15/12/2026. Registro feito em
15/12/2026, 21h30 em Brasília (00h30 UTC de 16/12), com o texto de cada resposta como o autor o anexou na conversa de
execução (um arquivo por resposta, sem o nome do auditor; a correspondência entre arquivo e auditor foi feita pela
conferência pelo navegador e, para o Gemini, por exclusão). Links enviados pelo autor junto com as respostas, às 21h21.
O SHA-256 é o do texto (UTF-8, quebras LF, sem quebra final). Conferência pelo navegador embutido do app, como na
rodada 1: da página compartilhada, a resposta (da última ocorrência de "TABELA DAS 12 EXIGÊNCIAS", já que a primeira é a
do pedido, até o VEREDITO) foi reduzida à sequência de palavras (letras e números, em minúsculas) e comparada por SHA-256
com a mesma redução do texto registrado. As páginas compartilhadas não mostram o modelo. Como na rodada 1, o autor mandou
o mesmo pedido e o mesmo anexo também ao Grok, como opinião adicional, sem efeito no desfecho.

**Desfecho da rodada 2: reprovada pela regra fixada.** GPT reprovou: 12 de 12 "Cumpre", mas 6 afirmações
insustentáveis. Gemini e Sabiá aprovaram (12 de 12, nenhuma afirmação). Toda afirmação apontada foi corrigida; as
correções estão nos desvios PAP-01 D8 e LTS-01 D5, item (10), "Correções da auditoria única, rodada 2". Uma delas era
um erro de desenho, não só de redação: o id do grupo vinha da ordem do registro e mudava a posição na fila. O mesmo
pedido, sem mudar uma palavra, volta aos três sobre a versão corrigida (rodada 3).

### GPT (ChatGPT)

- Data: 15/12/2026. Modelo: a página compartilhada não mostra. Link: <https://chatgpt.com/share/6b21d3fc-d46c-83ea-b2be-bea79a2d8c44>
- Conferência pelo navegador (15/12/2026, ~21h25 em Brasília): conferido: o link abre e o texto bate (1.477 palavras, mesma sequência).
- SHA-256 do texto: `ef4d42cdf8da599ea296dbfb7067ada364440e553347267381c689518e03240e` (27 linhas).
- Veredito e contagem: reprovado. Tabela: 12 de 12 "Cumpre". Afirmações insustentáveis: 6 itens de lista.

~~~~text
TABELA DAS 12 EXIGÊNCIAS

| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
|---|---|---|---|
| 1 | Objetivo científico explicitamente exploratório | Cumpre | Arquivo 2, (1): “A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam.” Arquivo 3, (1): “A LTS-01 passa a ser um estudo exploratório: descobrir que divergências entre a conjectura da OEIS e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam.” |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | Arquivos 2 e 3, (1): “Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item.” “A ausência de divergência nunca autoriza declarar fidelidade.” |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Cumpre | Arquivos 2 e 3, (2): “Em até 7 dias depois do fechamento da janela, publica-se tudo o que foi recebido (links, evidências salvas, PDFs e prints), **exceto o conteúdo de quem retirou o consentimento de publicação antes do fechamento**”. “Cada conversa, PDF e print passa por uma checagem que remove nome, e-mail, telefone e dados de terceiros (inclusive o nome do próprio leitor, quando ele não autorizou)”. “O link da conversa só é publicado se a página dele não tiver dado pessoal a remover”. |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | Arquivos 2 e 3, (2): “Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver).” “O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão. Conversas que o leitor gerou e não entregou não são observáveis.” |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Cumpre | Arquivos 2 e 3, (3): “Os trechos são conferidos por comparação de texto (espaços e quebras de linha normalizados; símbolos preservados) contra os arquivos do kit no manifesto.” “**O script confere só a presença:** dos trechos literais no material do kit (ou da marca "sem correspondente formal") e de uma frase do que muda.” “**Elegível para a fila** = localizável, entregue dentro da janela e com consentimento de publicação.” “Duas ou mais propostas do mesmo item só se juntam num grupo da fila se citarem **exatamente os mesmos trechos literais** do original e do Lean (ou o mesmo trecho do original e, as duas, "sem correspondente formal"), comparados por script depois da normalização de cima”. |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | Arquivos 2 e 3, (4): “Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions.” “Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair.” |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | Arquivos 2 e 3, (4): “**Capacidade fixa:** investigam-se **exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5**. Orçamento por investigação, fixado agora: **4 horas de trabalho registradas e 21 dias corridos** a partir do início, que é no máximo 7 dias depois da rodada.” |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | Arquivos 2 e 3, (4) e (5): “Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas.” “Esgotado o orçamento sem conclusão, o resultado é **inconclusiva**, que é resultado legítimo e publicado como os outros.” “**Não investigadas ficam públicas** como **"Proposta — não investigada"**, com o texto como enviado.” |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | Arquivos 2 e 3, (5): “"formalmente demonstrada" exige prova reproduzível (Lean, com o commit e a versão), **com as premissas interpretativas declaradas**”. |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | Arquivos 2 e 3, (6): “**Justificativa estruturada obrigatória** para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas.” “Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo, com o mesmo orçamento de (4); o histórico de estados, com datas e justificativas, nunca é apagado.” |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | Arquivos 2 e 3, (8): “**Amostra de conveniência, autosselecionada, declarada.** Os leitores não representam nenhuma população.” “**Canais registrados:** cada lugar onde o convite foi postado ou enviado (rede, grupo, lista, pessoa convidada diretamente, sem dado pessoal de quem não autorizou), com a data, fica numa lista pública; vínculos declarados pelos leitores (por exemplo, conhecer o autor) ficam na publicação de (2).” |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | Arquivo 4: “Registrado antes de qualquer leitura do piloto, no branch `proposta/leituras-abertas`; vale quando os desvios PAP-01 D8 e LTS-01 D5 entrarem na main.” A tabela contém as definições e fontes das cinco métricas: “Taxa de conclusão”, “Tempo por leitura”, “Propostas localizáveis”, “Custo de investigação” e “Propostas que a revisão adversarial deu como reais e o editor rejeitou (discordância entre avaliações, não prova de erro)”. |

AFIRMAÇÕES INSUSTENTÁVEIS

- “Em até 7 dias depois do fechamento, as leituras são publicadas sem dados pessoais, com o seu nome só se você autorizar” (arquivos 2 e 3, convite de (8), e arquivo 8, linha 1401) e “Within 7 days after closing, readings are published without personal data, with your name only if you allow it” (arquivo 8, linha 1412) — A ausência de dados pessoais é afirmada categoricamente. Os próprios arquivos 2 e 3 admitem que “a checagem é feita por quem registra e pode deixar passar algo”, e o arquivo 5 admite que “uma conversa publicada ainda pode permitir reidentificação indireta”. O procedimento sustenta uma obrigação de checagem e remoção, mas não garante esse resultado.
- “o Faros publica as leituras recebidas na janela, sem dados pessoais e com o nome do leitor só se ele autorizar” (arquivos 2 e 3, (10), e arquivo 8, linha 1409), “Faros publishes the readings received in the window, without personal data and with the reader's name only if they allow it” (arquivo 8, linha 1420), “o e-mail nunca é publicado” (arquivos 2 e 3, (2)) e “E-mail nunca publicado” (arquivo 5, R11/CE05/CE09/R14) — A mesma garantia absoluta excede a eficácia reconhecidamente limitada da checagem manual, inclusive para e-mails presentes nas evidências.
- “Toda proposta é **preservada como enviada**, com o texto literal, o link da entrega e o pseudônimo ou nome; nada é reescrito, fundido ou cortado no registro.” (arquivos 2 e 3, (3)) — A preservação integral e irrestrita no registro é incompatível com as remoções obrigatórias quando o próprio texto da proposta contém dados pessoais, com a retenção de determinados links e com a retirada de consentimento, caso em que permanece somente a linha de recebimento.
- “Cada divergência apontada nas leituras publicadas, como foi enviada, com o estado de cada uma.” (arquivo 8, linha 1404) e “Every divergence pointed out in the published readings, as it was sent, with the status of each one.” (arquivo 8, linha 1415) — Um apontamento livre só vira proposta se dele forem copiados os campos exigidos. Uma divergência mencionada sem esses campos pode permanecer na leitura publicada sem receber registro individual e estado próprio. Além disso, a remoção de dados pessoais pode impedir a reprodução literal. A mesma extensão excessiva aparece em “um registro das divergências apontadas nas leituras publicadas, com o estado de cada uma” (arquivos 2 e 3, (10), e arquivo 8, linha 1409) e “a register of the divergences pointed out in the published readings, with the status of each” (arquivo 8, linha 1420).
- “A ordem de chegada não decide nada.” (arquivo 5, R04/LC01/R16/CE08) — Os arquivos 2 e 3 estabelecem que “o id do grupo vem da primeira proposta dele, na ordem do registro” e que “Cada grupo recebe a ordem SHA-256(`randomness` + id do grupo)”. Portanto, a ordem de registro pode alterar o identificador usado no sorteio e, consequentemente, quais grupos serão investigados, embora não determine um veredito de fidelidade.
- “Registrado em 15/12/2026, 19h50 em Brasília (22h50 UTC), depois do sorteio e **antes de qualquer leitura**” (arquivos 2 e 3) e “Registrado antes de qualquer leitura do piloto” (arquivo 4) — A conferência documentada demonstra ausência de leituras registradas no repositório e informa uma confirmação anterior do autor sobre a planilha. Os próprios desvios dizem “A planilha do formulário não pode ser vista daqui” e reconhecem que “Conversas que o leitor gerou e não entregou não são observáveis.” A ausência absoluta de qualquer leitura excede o que foi efetivamente conferido.

VEREDITO: reprovado
~~~~

### Gemini

- Data: 15/12/2026. Modelo: a página compartilhada não mostra. Link: <https://gemini.google.com/share/d/1K4Tm-t9JIRXDUkb_RQpaUexcH9WKW5Te>
- Conferência pelo navegador (15/12/2026, ~21h25 em Brasília): **não conferido**: no navegador embutido, sem login no Google, a página foi redirecionada para a tela inicial do Gemini, com "Can't complete this request (7)" na primeira tentativa e "O link não existe" na segunda; conferência pendente, como na rodada 1.
- SHA-256 do texto: `33e3ac1a9668f83634e305bd328c2b6e12a409a350d73b6e71d19e45d77fdb9d` (21 linhas).
- Veredito e contagem: aprovado. Tabela: 12 de 12 "Cumpre". Afirmações insustentáveis: nenhuma.

~~~~text
TABELA DAS 12 EXIGÊNCIAS

| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
| --- | --- | --- | --- |
| 1 | Objetivo científico explicitamente exploratório | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (1) (e equivalente em `analises/LTS-01/PREREGISTRO.md`, D5, (1)): `"Objetivo exploratório declarado. A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam. Não se estima mais a taxa de erro do rótulo exactMatch (seção 1, segundo parágrafo, fica suspenso como objetivo)."` |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (1) (e `analises/LTS-01/PREREGISTRO.md`, D5, (1)): `"Sem veredito coletivo e sem contagem que decida. Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item. O site e os relatórios não mostram percentual de aprovação, placar, selo nem hierarquia entre leitores."` e `"A ausência de divergência nunca autoriza declarar fidelidade. Um item sem divergência proposta, ou com todas as propostas rejeitadas, fica descrito assim (\"nenhuma divergência confirmada entre as propostas recebidas\"), e nunca como fiel."` |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (2) (e `analises/LTS-01/PREREGISTRO.md`, D5, (2)): `"Publicação no fechamento, com consentimento e sem dados pessoais. Em até 7 dias depois do fechamento da janela, publica-se tudo o que foi recebido (links, evidências salvas, PDFs e prints), exceto o conteúdo de quem retirou o consentimento de publicação antes do fechamento: dessa entrega fica só a linha do registro de recebimentos, com a marca sem_consentimento_de_publicacao, e as propostas dela não entram na fila de (4), porque ninguém de fora poderia conferi-las. O nome do leitor aparece só se ele autorizou no formulário; senão, um pseudônimo (L-001, L-002…, na ordem do registro); o e-mail nunca é publicado."` e `"Checagem obrigatória de dados pessoais, antes de publicar. Cada conversa, PDF e print passa por uma checagem que remove nome, e-mail, telefone e dados de terceiros (inclusive o nome do próprio leitor, quando ele não autorizou)"`. |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (2) (e `analises/LTS-01/PREREGISTRO.md`, D5, (2)): `"Registro de recebimentos durante a janela, sem conteúdo. Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver). A linha não diz o item, a plataforma, o leitor nem o que a leitura achou."` e `"Limites de completude, declarados. O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão. Conversas que o leitor gerou e não entregou não são observáveis. Uma pessoa com várias contas pode entregar várias leituras. Instruções privadas (memória, configurações da conta) e respostas regeneradas podem não aparecer no link."` |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (3) (e equivalente em `analises/LTS-01/PREREGISTRO.md`, D5, (3)): `"\"Localizável\", critério público e conferível por script: a proposta cita (i) um trecho literal do enunciado clássico, tal como está no kit (nos kits longos, que só dão a referência, a transcrição registrada no montagem.yaml, conferida pela auditoria cega do kit contra a obra; D3), e (ii) quando houver, um trecho literal do Lean, tal como está no kit; e diz em uma frase o que muda. Os trechos são conferidos por comparação de texto (espaços e quebras de linha normalizados; símbolos preservados) contra os arquivos do kit no manifesto."`, `"Elegível para a fila = localizável, entregue dentro da janela e com consentimento de publicação."` e `"Agrupamento mecânico. Cada proposta elegível entra na fila sozinha, como um grupo de uma. Duas ou mais propostas do mesmo item só se juntam num grupo da fila se citarem exatamente os mesmos trechos literais do original e do Lean (ou o mesmo trecho do original e, as duas, \"sem correspondente formal\"), comparados por script depois da normalização de cima (scripts/divergencias.py)"`. |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (4) (e `analises/LTS-01/PREREGISTRO.md`, D5, (4)): `"Fila congelada antes da aleatoriedade. Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions. A ordem sai da rodada 6917726 do drand (cadeia padrão da League of Entropy, 8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce, 18/02/2027, 15h00 UTC; se as datas andarem por (2), a rodada anda junto, 20.160 rodadas por semana), com a assinatura BLS verificada no Actions como no sorteio (seção 5). ... Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair."` |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (4) (e `analises/LTS-01/PREREGISTRO.md`, D5, (4)): `"Capacidade fixa: investigam-se exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5. Orçamento por investigação, fixado agora: 4 horas de trabalho registradas e 21 dias corridos a partir do início, que é no máximo 7 dias depois da rodada. Esgotado o orçamento sem conclusão, o resultado é inconclusiva, que é resultado legítimo e publicado como os outros."` |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (3), (4) e (5) (e `analises/LTS-01/PREREGISTRO.md`, D5): `"Toda proposta é preservada como enviada, com o texto literal, o link da entrega e o pseudônimo ou nome; nada é reescrito, fundido ou cortado no registro."`, `"Esgotado o orçamento sem conclusão, o resultado é inconclusiva, que é resultado legítimo e publicado como os outros."`, `"Não investigadas ficam públicas como \"Proposta — não investigada\", com o texto como enviado."` e `"Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas."` |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (5) (e `analises/LTS-01/PREREGISTRO.md`, D5, (5)): `"\"formalmente demonstrada\" exige prova reproduzível (Lean, com o commit e a versão), com as premissas interpretativas declaradas (por exemplo, como cada termo do clássico foi formalizado na prova da divergência)"`. |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (6) (e `analises/LTS-01/PREREGISTRO.md`, D5, (6)): `"1. Justificativa estruturada obrigatória para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas."`, `"2. Revisão adversarial por outro modelo (...) As duas etapas são publicadas integralmente, com o modelo, a data e as instruções usadas."` e `"3. Reabertura permanente com histórico. Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo, com o mesmo orçamento de (4); o histórico de estados, com datas e justificativas, nunca é apagado."` |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | `analises/PAP-01/PREREGISTRO.md`, D8, (8) (e `analises/LTS-01/PREREGISTRO.md`, D5, (8)): `"Amostra de conveniência, autosselecionada, declarada. Os leitores não representam nenhuma população."`, `"Cotas por competência declarada pelo leitor no formulário, como meta inicial, não como condição: familiarizados com Lean 3; estudantes ou pesquisadores de matemática 3; programação ou lógica 2; interessados em IA sem especialização formal 2."` e `"Canais registrados: cada lugar onde o convite foi postado ou enviado (rede, grupo, lista, pessoa convidada diretamente, sem dado pessoal de quem não autorizou), com a data, fica numa lista pública; vínculos declarados pelos leitores (por exemplo, conhecer o autor) ficam na publicação de (2)."` |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | `analises/FAR-01/PREREGISTRO.md`, Adendo de 15/12/2026: `"## Adendo de 15/12/2026, 19h50 em Brasília (22h50 UTC): métricas do piloto de leituras abertas (PAP-01 D8, LTS-01 D5)"` e `"Registrado antes de qualquer leitura do piloto, no branch proposta/leituras-abertas; vale quando os desvios PAP-01 D8 e LTS-01 D5 entrarem na main."` (com tabela definindo `Taxa de conclusão`, `Tempo por leitura`, `Propostas localizáveis`, `Custo de investigação` e `Propostas que a revisão adversarial deu como reais e o editor rejeitou (discordância entre avaliações, não prova de erro)`). |

AFIRMAÇÕES INSUSTENTÁVEIS
nenhuma

VEREDITO: aprovado
~~~~

### Sabiá (Maritaca)

- Data: 15/12/2026. Modelo: a página compartilhada não mostra. Link: <https://chat.maritaca.ai/shared/E30FnArVRV1fUYlt>
- Conferência pelo navegador (15/12/2026, ~21h25 em Brasília): conferido: o link abre e o texto bate (769 palavras, mesma sequência).
- SHA-256 do texto: `750e713c6c9bdc6575cb89f2b6fd75bac0611b3024af962b91222ec197354230` (22 linhas).
- Veredito e contagem: aprovado. Tabela: 12 de 12 "Cumpre". Afirmações insustentáveis: nenhuma.

~~~~text
TABELA DAS 12 EXIGÊNCIAS

| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
|---|---|---|---|
| 1 | Objetivo científico explicitamente exploratório | Cumpre | Arquivo 2 (PAP-01 D8): A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam. (Idem arquivo 3 para a LTS-01.) Arquivo 4 (FAR-01): não há teste de hipótese nem generalização, e nenhuma delas decide nada sobre os itens. |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item. • Um item sem divergência proposta, ou com todas as propostas rejeitadas, fica descrito assim ("nenhuma divergência confirmada entre as propostas recebidas"), e nunca como fiel. • Kits (arquivos 7a/7b): não há veredito a dar, e não achar diferença não quer dizer que os dois enunciados sejam iguais. |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Cumpre | Em até 7 dias depois do fechamento da janela, publica-se tudo o que foi recebido (links, evidências salvas, PDFs e prints), • dessa entrega fica só a linha do registro de recebimentos, com a marca `sem_consentimento_de_publicacao`, e as propostas dela não entram na fila de (4), porque ninguém de fora poderia conferi-las. • o e-mail nunca é publicado • Cada conversa, PDF e print passa por uma checagem que remove nome, e-mail, telefone e dados de terceiros (inclusive o nome do próprio leitor, quando ele não autorizou). |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento. • O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega. |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Cumpre | "Localizável", critério público e conferível por script: • a proposta cita (i) um trecho literal do enunciado clássico, tal como está no kit • = localizável, entregue dentro da janela e com consentimento de publicação. • Ninguém decide o agrupamento da fila, e qualquer pessoa o refaz com o script. • AMEACAS: agrupamento da fila mecânico, por trechos idênticos, conferido por script: propostas com os mesmos trechos entram uma vez (LA (3), (4)). |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions. • Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair. |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5 • Orçamento por investigação, fixado agora: • 4 horas de trabalho registradas e 21 dias corridos • a partir do início, que é no máximo 7 dias depois da rodada. |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas. • Resultado (só quando concluída): confirmada, rejeitada ou inconclusiva. • Esgotado o orçamento sem conclusão • que é resultado legítimo e publicado como os outros. • Não investigadas ficam públicas • "Proposta — não investigada" • A proposta original nunca deixa de existir no registro. |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | só para confirmada ou rejeitada; "formalmente demonstrada" exige prova reproduzível (Lean, com o commit e a versão), • com as premissas interpretativas declaradas. |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas. • cada contestação fica publicada com o link • o histórico de estados, com datas e justificativas, nunca é apagado • Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo. |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | Amostra de conveniência, autosselecionada, declarada. • Os leitores não representam nenhuma população. • publicado no manifesto antes da janela, sem sugerir resultado • cada lugar onde o convite foi postado ou enviado (rede, grupo, lista, pessoa convidada diretamente, sem dado pessoal de quem não autorizou), com a data, fica numa lista pública. |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | métricas do piloto de leituras abertas (PAP-01 D8, LTS-01 D5) • Registrado antes de qualquer leitura do piloto • Pré-registradas na FAR-01 (`analises/FAR-01/PREREGISTRO.md`, adendo de 15/12/2026). |

AFIRMAÇÕES INSUSTENTÁVEIS

nenhuma

VEREDITO: aprovado
~~~~

### Grok (opinião adicional, sem efeito no desfecho)

- Data: 15/12/2026. Modelo: a página compartilhada não mostra. Link: <https://grok.com/share/bGVnYWN5LWNvcHk_19365079-727b-4028-bcb1-740ac0555d03>
- Conferência pelo navegador (15/12/2026, ~21h25 em Brasília): conferido: o link abre e o texto bate (1.170 palavras, mesma sequência).
- SHA-256 do texto: `a9fa4113807ab52eb79c2e1527439531e6050674a944837169d9c5dfaddafd1d` (20 linhas).
- Veredito e contagem: aprovado. Tabela: 12 de 12 "Cumpre". Afirmações insustentáveis: nenhuma.

~~~~text
TABELA DAS 12 EXIGÊNCIAS
| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
|---|---|---|---|
| 1 | Objetivo científico explicitamente exploratório | Cumpre | "A PAP-01 passa a ser um estudo exploratório: descobrir que divergências entre o enunciado clássico e o enunciado em Lean leitores com IA conseguem apontar de modo localizável, quanto custa investigá-las e quantas se confirmam. Não se estima mais a taxa de erro do rótulo `exactMatch` (seção 1, segundo parágrafo, fica suspenso como objetivo)." (Arquivo 2, (1); equivalente no Arquivo 3; e "São descritivas: com até 3 itens e uma amostra de conveniência, não há teste de hipótese nem generalização" no Arquivo 4) |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | "**Sem veredito coletivo e sem contagem que decida.** Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item. O site e os relatórios não mostram percentual de aprovação, placar, selo nem hierarquia entre leitores." e "**A ausência de divergência nunca autoriza declarar fidelidade.** Um item sem divergência proposta, ou com todas as propostas rejeitadas, fica descrito assim ("nenhuma divergência confirmada entre as propostas recebidas"), e nunca como fiel." (Arquivo 2, (1); equivalente no Arquivo 3; e "Não achar diferença não quer dizer que o enunciado esteja certo." / "Nenhum número aqui decide se um enunciado é fiel." no Arquivo 8) |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Cumpre | "**Publicação no fechamento, com consentimento e sem dados pessoais.** Em até 7 dias depois do fechamento da janela, publica-se tudo o que foi recebido (links, evidências salvas, PDFs e prints), **exceto o conteúdo de quem retirou o consentimento de publicação antes do fechamento**: dessa entrega fica só a linha do registro de recebimentos, com a marca `sem_consentimento_de_publicacao`, e as propostas dela não entram na fila de (4)... O nome do leitor aparece só se ele autorizou no formulário; senão, um pseudônimo... **o e-mail nunca é publicado**." e "**Checagem obrigatória de dados pessoais, antes de publicar.** Cada conversa, PDF e print passa por uma checagem que remove nome, e-mail, telefone e dados de terceiros... publica-se a lista do que foi removido, por tipo e local... e dois SHA-256: o do original... e o do publicado. O link da conversa só é publicado se a página dele não tiver dado pessoal a remover... se tiver, o link fica retido" (Arquivo 2, (2); equivalente no Arquivo 3 e no Arquivo 6) |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | "**Registro de recebimentos durante a janela, sem conteúdo.** Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento... A linha não diz o item, a plataforma, o leitor nem o que a leitura achou." e "**Limites de completude, declarados.** O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega: quem não guardou o próprio comprovante não consegue provar uma omissão. Conversas que o leitor gerou e não entregou não são observáveis. Uma pessoa com várias contas pode entregar várias leituras. Instruções privadas... e respostas regeneradas podem não aparecer no link." (Arquivo 2, (2); equivalente no Arquivo 3 e no Arquivo 6) |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Cumpre | "**"Localizável", critério público e conferível por script:** a proposta cita (i) um trecho literal... e (ii) quando houver, um trecho literal do Lean... e diz em uma frase o que muda. Os trechos são conferidos por comparação de texto... **O script confere só a presença:** dos trechos literais no material do kit (ou da marca "sem correspondente formal") e de uma frase do que muda. Ele **não julga**..." e "**Agrupamento mecânico.** Cada proposta elegível entra na fila sozinha... só se juntam num grupo da fila se citarem **exatamente os mesmos trechos literais**... (`scripts/divergencias.py`)... Qualquer outro agrupamento... é **só descritivo**... e **não muda a fila**." e "**Elegível para a fila** = localizável, entregue dentro da janela e com consentimento de publicação." (Arquivo 2, (3); equivalente no Arquivo 3 e no Arquivo 6) |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | "**Fila congelada antes da aleatoriedade.** Em até 7 dias depois do fim da janela... o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions. A ordem sai da rodada **6917726** do drand... Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair." (Arquivo 2, (4); equivalente no Arquivo 3) |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | "**Capacidade fixa:** investigam-se **exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5**. Orçamento por investigação, fixado agora: **4 horas de trabalho registradas e 21 dias corridos** a partir do início... Esgotado o orçamento sem conclusão, o resultado é **inconclusiva**" (Arquivo 2, (4); equivalente no Arquivo 3) |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | "**Não investigadas ficam públicas** como **"Proposta — não investigada"**, com o texto como enviado." e "Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas." e "Esgotado o orçamento sem conclusão, o resultado é **inconclusiva**, que é resultado legítimo e publicado como os outros." e "Toda proposta é **preservada como enviada**, com o texto literal... nada é reescrito, fundido ou cortado no registro." (Arquivo 2, (3), (4), (5); equivalente no Arquivo 3 e no Arquivo 6) |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | "“formalmente demonstrada” exige prova reproduzível (Lean, com o commit e a versão), **com as premissas interpretativas declaradas** (por exemplo, como cada termo do clássico foi formalizado na prova da divergência)" (Arquivo 2, (5); equivalente no Arquivo 3) |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | "1. **Justificativa estruturada obrigatória** para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas." e "3. **Reabertura permanente com histórico.** Qualquer objeção fundamentada... reabre uma divergência concluída, a qualquer tempo... o histórico de estados, com datas e justificativas, nunca é apagado." (Arquivo 2, (6); equivalente no Arquivo 3 e no Arquivo 6; e "Contestação: qualquer pessoa pode contestar e pedir reabertura; o histórico nunca é apagado." no Arquivo 8) |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | "**Amostra de conveniência, autosselecionada, declarada.** Os leitores não representam nenhuma população." e "**Cotas por competência declarada pelo leitor no formulário**, como meta inicial, não como condição..." e "**O mesmo convite para todos**, publicado no manifesto antes da janela, sem sugerir resultado..." e "**Canais registrados:** cada lugar onde o convite foi postado ou enviado... fica numa lista pública; vínculos declarados pelos leitores... ficam na publicação de (2)." (Arquivo 2, (8); equivalente no Arquivo 3) |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | "Adendo de 15/12/2026... métricas do piloto de leituras abertas (PAP-01 D8, LTS-01 D5)" com a tabela completa das cinco métricas e suas definições (Arquivo 4) |

AFIRMAÇÕES INSUSTENTÁVEIS
nenhuma

VEREDITO: aprovado
~~~~

## Mudança de regra (15/12/2026, 21h41 em Brasília, 00h41 UTC de 16/12)

**É uma mudança do critério de desfecho feita depois de conhecer parte dos resultados da rodada 3**, e fica registrada
como tal. O desfecho fixado em "Como rodar" não é apagado: valeu para as rodadas 1 e 2 e deixa de valer da rodada 3 em
diante.

**O que já se conhecia quando a regra mudou.** Nesta conversa de execução tinha sido colada só a resposta do GPT à
rodada 3 (commit auditado `7d46da503b37bccb5f124686029bab726421257a`; anexo enviado com SHA-256
`1b6888d5fe6f6a22bba78029da4d9f4113eb48b8894bbf49de564fc7b5a53b99`): 12 de 12 "Cumpre", 7 afirmações insustentáveis,
VEREDITO reprovado; SHA-256 do texto colado `0e7ee25dc7074a5de90facf22aa8e10b5cf133fba5b3570ae141a4f7dbbf2181`
(28 linhas; registro inteiro na seção da rodada 3). As respostas de Gemini e Sabiá (e a do Grok, se houver) não tinham
sido coladas aqui; segundo o autor, ele não as tinha visto. Isto não se confere de fora: o que se confere é que esta seção
está num commit anterior ao do registro delas.

**Motivação.** Pela regra de "Como rodar", se algum auditor reprovar, o texto é corrigido e reenviado aos três. Nas
rodada 2 só o GPT reprovou, e na rodada 3 o GPT reprovou de novo (das outras ainda não se sabia nada aqui); o que ele
apontou foram, em boa parte, frases que diziam um pouco mais do que o procedimento (e uma falha de desenho na rodada 2, o
id do grupo). Quando só restam ajustes de redação, sempre há uma
frase melhor, e a regra não tem fim: não separa um protocolo cientificamente inadequado de um suficiente para começar.

**Consulta ao GPT.** O critério foi levado ao GPT antes de ser fixado. A resposta (resposta 5 de
`analises/DEBATE-2026-12-15-gpt.md`, inteira, SHA-256 `f41ea90ead1fb472fb108259f2996b1368aabdaa1efbd03a49725ec516c5cbac`)
aceitou a direção com dois ajustes, ambos adotados abaixo: classificar pelo efeito, não pelo arquivo, e acrescentar a
condição (c). Também pediu a publicação da justificativa de cada classificação e lembrou que encerrar as rodadas não
encerra a obrigação de corrigir.

**Regra nova, valendo da rodada 3 em diante:**

1. **A rodada 4 é a última programada.**
2. **Só bloqueia a abertura do piloto** uma ressalva em que algum auditor identifique, fundamentadamente:
   - **(a)** "Não cumpre" em uma das 12 exigências;
   - **(b)** afirmação que exceda as evidências ou altere uma promessa pública, uma conclusão ou uma alegação de
     anterioridade;
   - **(c)** ambiguidade operacional que permita executar o protocolo de duas maneiras razoáveis, com consequências
     científicas materialmente diferentes.
3. **Cada ressalva é classificada pelo efeito, não pelo arquivo** em que está a frase: (a), (b), (c) ou ajuste. A
   justificativa de cada classificação é publicada neste arquivo, inclusive quando o Faros discordar do auditor.
4. **O resto (ajuste) é corrigido e registrado sem nova rodada.**
5. **Encerrar as rodadas não encerra a obrigação de corrigir** erros descobertos depois, por quem for.
6. **Se a rodada 4 tiver bloqueante (a), (b) ou (c), o piloto não abre** e se decide de novo, com nova decisão
   registrada aqui antes de qualquer outra rodada.

**O que não muda.** O pedido fixo (texto entre as linhas `~~~~` acima) continua o mesmo, palavra por palavra, inclusive
a linha que define o VEREDITO de cada auditor: o veredito do auditor é registrado como ele deu; o que muda é o que o
Faros faz com ele. Cada rodada continua registrada inteira, com link, SHA-256 e conferência pelo navegador.

**Limite declarado.** A classificação é feita pelo Faros (o autor, com Claude), que é parte interessada em abrir o piloto.
Por isso a justificativa de cada classificação é publicada e pode ser contestada como qualquer decisão editorial; fixar a
regra antes de ver as respostas restantes reduz o risco de oportunismo, mas não o elimina.

## Respostas — rodada 3 (registradas em 21/12/2026, em Brasília)

Commit auditado: `7d46da503b37bccb5f124686029bab726421257a`; anexo enviado com SHA-256
`1b6888d5fe6f6a22bba78029da4d9f4113eb48b8894bbf49de564fc7b5a53b99`.

**Não há resposta de Gemini nem de Sabiá na rodada 3.** Nenhuma foi colada em conversa de execução, e o autor escreveu
em 21/12/2026, até 11h51 em Brasília, na conversa com o arquiteto, depois de perguntado se tinha aberto conversa com eles
para esta rodada (transcrito como veio): "ainda não, pelo menos eu nao lembro de ter feito neles". Isso não se confere
de fora. A rodada 3 fica só com o GPT; pela "Mudança de regra" acima, a rodada 4 (a última programada) vai aos três. Se
aparecer depois uma resposta de Gemini ou de Sabiá ao anexo da rodada 3, ela é registrada aqui inteira, com a data em que
apareceu, e classificada pela mesma regra; ela não reabre a rodada 3 nem muda a rodada 4.

**O que isso faz com a "Mudança de regra".** O commit `4795206` e o texto da mudança diziam que a regra era fixada antes
das respostas de Gemini e Sabiá à rodada 3, e o "Limite declarado" contava com isso para reduzir o risco de oportunismo.
Como essas respostas não existem, a regra acabou fixada depois de todas as respostas que a rodada 3 teve (só a do GPT):
aquela proteção não existiu. A que resta é a regra ter sido fixada antes da rodada 4.

### GPT (ChatGPT)

- Data: 15/12/2026, noite (colada na conversa de execução antes das 21h41, hora da mudança de regra).
- Link da conversa compartilhada (informado pelo autor em 21/12/2026, 12h06): https://chatgpt.com/share/6b29406a-30f0-83af-acbb-6385b21fe696
- Conferência pelo navegador (21/12/2026, ~12h10 em Brasília): a página abre sem login; mostra uma única mensagem do
  autor, de "terça-feira às 21:33", com o anexo `faros-anexos-7d46da5.md` e o pedido fixo, e uma única resposta. Do
  último "TABELA DAS 12 EXIG" até "VEREDITO: reprovado", a sequência de palavras (minúsculas, só `[\p{L}\p{N}\p{M}]+`,
  separadas por espaço) dá 1.251 palavras e SHA-256 `73a38281d5cce68dc575a77f1e93d0a359d9eb8ab70f4bb497b099c55baa9605`,
  o mesmo do texto registrado abaixo. A página não mostra o nome do modelo. O outro link que o autor mandou junto
  (`6b21d3fc…`) é da rodada 2 (anexo `faros-anexos-842214b.md`), já registrada.
- SHA-256 do texto (UTF-8, LF, sem quebra final): `0e7ee25dc7074a5de90facf22aa8e10b5cf133fba5b3570ae141a4f7dbbf2181` (28 linhas). Resultado: 12 de 12 "Cumpre", 7 afirmações
  insustentáveis, VEREDITO reprovado.

~~~~text
TABELA DAS 12 EXIGÊNCIAS

| # | Exigência | Cumpre / Não cumpre | Trecho (copiado) ou o que falta |
|---|---|---|---|
| 1 | Objetivo científico explicitamente exploratório | Cumpre | Arquivos 2 e 3, §1: “A PAP-01 passa a ser um estudo exploratório” e “A LTS-01 passa a ser um estudo exploratório”. |
| 2 | Ausência de veredito coletivo e de inferência de fidelidade por silêncio | Cumpre | Arquivos 2 e 3, §1: “Nenhum número de leituras, de propostas ou de concordâncias decide nada sobre um item.” “A ausência de divergência nunca autoriza declarar fidelidade.” |
| 3 | Publicação das entregas, respeitando consentimento e privacidade | Cumpre | Arquivos 2 e 3, §2: “Em até 7 dias depois do fechamento da janela, publica-se tudo o que foi recebido (links, evidências salvas, PDFs e prints), **exceto o conteúdo de quem retirou o consentimento de publicação antes do fechamento**”. “Cada conversa, PDF e print passa por uma checagem que remove nome, e-mail, telefone e dados de terceiros (inclusive o nome do próprio leitor, quando ele não autorizou)”. |
| 4 | Registro de recebimentos e limites de completude declarados | Cumpre | Arquivos 2 e 3, §2: “Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver).” “O registro de recebimentos reduz, mas não elimina, a possibilidade de quem registra omitir uma entrega”. “Conversas que o leitor gerou e não entregou não são observáveis.” |
| 5 | Critérios públicos de localização, agrupamento e elegibilidade | Cumpre | Arquivos 2 e 3, §3: “Os trechos são conferidos por comparação de texto (espaços e quebras de linha normalizados; símbolos preservados) contra os arquivos do kit no manifesto.” “Duas ou mais propostas do mesmo item só se juntam num grupo da fila se citarem **exatamente os mesmos trechos literais** do original e do Lean (ou o mesmo trecho do original e, as duas, "sem correspondente formal")”. “**Elegível para a fila** = localizável, entregue dentro da janela e com consentimento de publicação.” |
| 6 | Fila congelada antes da aleatoriedade | Cumpre | Arquivos 2 e 3, §4: “Em até 7 dias depois do fim da janela (até 16/02/2027, 15h00 UTC), o Faros publica a fila: a lista de grupos elegíveis (com as propostas de cada um), com o SHA-256 da lista, num commit na main com execução do Actions.” “Se a fila não estiver publicada até 48 h antes da rodada, troca-se a rodada pela da mesma hora 7 dias depois, registrada antes de ela sair.” |
| 7 | Capacidade e orçamento de investigação predefinidos | Cumpre | Arquivos 2 e 3, §4: “investigam-se **exatamente os 5 primeiros grupos da fila, ou todos, se forem menos de 5**. Orçamento por investigação, fixado agora: **4 horas de trabalho registradas e 21 dias corridos** a partir do início, que é no máximo 7 dias depois da rodada.” |
| 8 | Preservação das propostas rejeitadas, inconclusivas e não investigadas | Cumpre | Arquivos 2 e 3, §§4–5: “Rejeitadas são publicadas com a fundamentação, do mesmo jeito que as confirmadas.” “Esgotado o orçamento sem conclusão, o resultado é **inconclusiva**, que é resultado legítimo e publicado como os outros.” “**Não investigadas ficam públicas** como **"Proposta — não investigada"**, com o texto como enviado.” |
| 9 | Premissas interpretativas explícitas nas demonstrações formais | Cumpre | Arquivos 2 e 3, §5: “"formalmente demonstrada" exige prova reproduzível (Lean, com o commit e a versão), **com as premissas interpretativas declaradas**”. |
| 10 | Justificativas editoriais, contestação e histórico permanente | Cumpre | Arquivos 2 e 3, §6: “**Justificativa estruturada obrigatória** para toda conclusão: afirmação examinada, evidências (com links), raciocínio, premissas interpretativas.” “Qualquer objeção fundamentada (com afirmação, evidência e raciocínio) reabre uma divergência concluída, a qualquer tempo, com o mesmo orçamento de (4); o histórico de estados, com datas e justificativas, nunca é apagado.” |
| 11 | Recrutamento e limitações da amostra documentados | Cumpre | Arquivos 2 e 3, §8: “**Amostra de conveniência, autosselecionada, declarada.** Os leitores não representam nenhuma população.” “**Canais registrados:** cada lugar onde o convite foi postado ou enviado (rede, grupo, lista, pessoa convidada diretamente, sem dado pessoal de quem não autorizou), com a data, fica numa lista pública”. |
| 12 | Métricas do piloto registradas previamente no FAR-01 | Cumpre | Arquivo 4: “Adendo de 15/12/2026, 19h50 em Brasília (22h50 UTC): métricas do piloto de leituras abertas (PAP-01 D8, LTS-01 D5)”. Arquivos 2 e 3, §9: “taxa de conclusão, tempo por leitura, propostas localizáveis, custo de investigação e propostas que a revisão adversarial deu como reais e o editor rejeitou (discordância entre avaliações, não prova de erro)”. O adendo contém as definições e fontes das cinco métricas, com registro anterior à janela prevista. |

AFIRMAÇÕES INSUSTENTÁVEIS

- “antes de qualquer leitura registrada ou conhecida pelo projeto” (arquivos 2 e 3) e “Registrado antes de qualquer leitura do piloto registrada ou conhecida pelo projeto” (arquivo 4) — A conferência do repositório ocorreu por volta das 19h45, mas a última confirmação da planilha ocorreu por volta das 9h30. A ausência de divulgação de novos kits não demonstra ausência de recebimentos nesse intervalo. A anterioridade à janela programada está documentada, mas a anterioridade a qualquer leitura já registrada em todos os canais não está demonstrada.
- “Cada entrega recebe uma linha pública em até 72 h: número sequencial, data e hora do recebimento (UTC) e o SHA-256 da evidência salva no recebimento (a página da conversa e o anexo, se houver).” (arquivos 2 e 3, §2) — O próprio procedimento admite `link_nao_abre` e torna o anexo opcional. Quando o link não abre e não existe anexo, não há evidência da conversa disponível para produzir o hash prometido. O procedimento não especifica o que será registrado nesse caso.
- “Em até 7 dias depois do fechamento, o Faros publica as leituras recebidas na janela” (arquivos 2 e 3, §10, e arquivo 8, linha 1409) e “Within 7 days after closing, Faros publishes the readings received in the window” (arquivo 8, linha 1420) — A promessa, mesmo considerada a exceção expressa de consentimento, abrange entregas cujo conteúdo pode estar inacessível. Um link que não abre, sem PDF ou print, permite publicar o registro do recebimento, mas não a leitura propriamente dita.
- “Nada do item é publicado durante a janela” (arquivo 5, S4) — O procedimento assegura que o registro de recebimentos não identifica o item e posterga a publicação das entregas. Os próprios kits e suas páginas são públicos. A afirmação é mais abrangente que a restrição efetivamente descrita.
- “uma proposta deixada de fora do registro ou uma revisão adversarial feita e não publicada não é detectável de fora” (arquivo 5, S2) — Uma proposta omitida do registro pode ser detectada comparando o bloco de divergências da leitura publicada com o registro. A impossibilidade de detecção não vale para todas as omissões mencionadas.
- “então não há cópia de campos feita por quem registra” (arquivo 5, ED04) — O arquivo 6 declara expressamente que “os trechos citados e a frase do que muda são copiados do texto, sem correção”. O próprio arquivo 5, ED03, afirma que “Os trechos de cada proposta são copiados do texto por quem registra”. A exclusão dos apontamentos livres não elimina a cópia dos campos das propostas formatadas.
- “Nenhuma divergência registrada: as leituras são publicadas só no fechamento da janela.” (arquivo 8, linha 1406) e “No divergence recorded: readings are published only when the window closes.” (arquivo 8, linha 1417) — O procedimento admite publicação até sete dias depois do fechamento. Além disso, um registro vazio pode persistir depois da publicação das leituras, inclusive quando nenhuma delas apresenta proposta no formato exigido. O estado vazio, por si só, não sustenta a explicação apresentada.

VEREDITO: reprovado
~~~~

## Classificação das ressalvas da rodada 3 (pela regra nova; 21/12/2026)

Classificação pelo efeito, não pelo arquivo: (a) "Não cumpre"; (b) afirmação que excede as evidências ou altera promessa
pública, conclusão ou anterioridade; (c) ambiguidade operacional com consequências científicas materialmente diferentes;
ajuste. Na rodada 3, sob a regra nova, as ressalvas (b) e (c) foram corrigidas antes da rodada 4 (desvios PAP-01 D8 /
LTS-01 D5, item (10), "Correções da auditoria única, rodada 3"); é a rodada 4 que decide a abertura, e nela (a), (b) ou
(c) bloqueiam.

| # | Ressalva do GPT (resumo) | Classe | Justificativa | Correção (resumo; o texto está nos arquivos citados) |
|---|---|---|---|---|
| 1 | Anterioridade: "antes de qualquer leitura registrada ou conhecida pelo projeto" (D8/D5, FAR-01) | (b) | É uma alegação de anterioridade, e a conferência de 15/12 não cobria a planilha entre ~9h30 e ~19h50. | Reescrita para "antes da janela do piloto e sem nenhuma leitura de que o projeto tivesse conhecimento na hora do registro"; nova conferência dos formulários pelo autor em 21/12 (nenhuma resposta da PAP-01 nem da LTS-01; a mensagem das 11h51, "vazio", foi corrigida por ele às 12h22, e os 6 links existentes foram conferidos), com a condição de que nenhuma resposta tenha sido apagada e o que as conferências não alcançam (cabeçalho de D8/D5; nota de 21/12 na FAR-01). |
| 2 | Linha do registro em 72 h com SHA-256 da evidência quando o link não abre e não há anexo | (c) | Dava para executar de dois jeitos razoáveis (não registrar a entrega, ou registrar sem hash), e o primeiro tira uma entrega do registro de recebimentos. | A evidência só vale se salva no recebimento; critério de "não abre" (navegador comum, com JavaScript e sem login; duas tentativas, uma hora entre elas, dentro das 72 h, registradas); marca `link_nao_abre` com o SHA-256 do link; dessa entrega fica só a linha, sem proposta no registro salvo as tiradas do anexo (`scripts/divergencias.py`, com teste); a contestação do leitor fica registrada e não publica conteúdo (D8/D5 (2) e (3), AUDITAR, AMEACAS LA01). |
| 3 | Promessa de publicar as leituras recebidas (D8/D5 (10), site pt/en) | (b) | Promessa pública que não se cumpre quando não há evidência acessível. | Terceira exceção explícita, a mesma no item (2), no convite de (8), no item (10), no site e no AUDITAR: de uma entrega cujo link não abriu no recebimento e sem PDF nem print, só a linha do registro. |
| 4 | Nada do item é publicado durante a janela (AMEACAS LC04, S4) | (b) | Os kits e as páginas dos kits são públicos; a frase garantia mais do que o procedimento. | LC04 e S4 passaram a falar das entregas: durante a janela, nada delas é publicado além da linha do registro, que não diz o item; os kits são públicos por desenho. |
| 5 | Proposta omitida ou revisão adversarial não publicada não é detectável de fora (AMEACAS S2) | ajuste | A frase subestimava o que é detectável; não prometia nada a mais nem mudava procedimento. Corrigida mesmo assim. | Separado: revisão adversarial não publicada não é detectável; proposta omitida é detectável depois da publicação, comparando a leitura com o registro; a omissão da entrega inteira, só por quem guardou o comprovante. |
| 6 | Não há cópia de campos feita por quem registra (AMEACAS ED04) | (b) | Contradiz ED03 e o AUDITAR (os campos são copiados por quem registra); declarava inexistente um canal de manipulação que existe. | ED04 diz que os campos são copiados por quem registra e que o script confere a presença deles nos arquivos do kit, não no texto entregue; uma cópia errada só aparece comparando à mão o registro com a leitura publicada (conferido contra `scripts/divergencias.py`). |
| 7 | Registro vazio: as leituras são publicadas só no fechamento (site pt/en) | (b) | Texto público com prazo diferente do prometido (em até 7 dias depois) e explicação que não vale para o registro vazio depois da publicação. | O site diz que as leituras são publicadas em até 7 dias depois do fechamento e que, depois disso, pela regra, um registro vazio quer dizer que nenhuma leitura publicada trouxe proposta no formato do kit. |

**Conferência interna antes de publicar (21/12/2026).** As correções passaram por auditores cegos internos (agentes novos,
sem contexto além do pedido, dos arquivos e da lista de bloqueantes anteriores, que não sabiam quem as fez), cada um sobre
a versão que recebeu:

- Primeiro: reprovou, com 3 bloqueantes que as próprias correções tinham criado: a ED04 dizia que o script confere os
  campos contra o texto entregue, quando confere contra os arquivos do kit (demonstrado com um teste); a promessa de
  publicação ficou contraditória entre o item (2), o item (10), o convite, o AUDITAR, o AMEACAS e o site; não estava dito
  quando se avalia `link_nao_abre`.
- Segundo (agente novo, sobre a versão corrigida): reprovou, com 2 bloqueantes: a correção do primeiro tinha criado um
  novo teste do link na publicação, que deixava entrar na fila um conteúdo salvo semanas depois do recebimento, e a
  exceção da promessa tinha condição diferente da do item (2). A solução adotada foi a mais simples: a evidência só vale
  se salva no recebimento, com critério fixo de "não abre"; o resto das ressalvas dele também foi aplicado (prazo em S2,
  linha LA01, LEIA-ME, métrica da FAR-01, transcrição da mensagem do autor, aspas só em citações).
- Terceiro (agente novo, sobre a versão seguinte): reprovou, com 3 bloqueantes: o texto dizia que as propostas de uma
  contestação aceita ficavam fora da fila, mas `scripts/divergencias.py` as tornava elegíveis (ele demonstrou com um
  teste); a conferência da planilha de 21/12 dizia "nenhuma resposta", e o repositório registra respostas do mesmo
  formulário para a TETO-01 (09/12); a promessa dizia "só a linha" e a contestação aceita publicava conteúdo, sem prazo.
  Correções: a contestação passou a ficar só registrada, sem publicar conteúdo nem mudar a marca; o script recusa
  proposta de entrega `link_nao_abre` que não venha do anexo (campo `de_anexo`, com teste); a definição de elegível
  cita isso; a frase da planilha foi refeita com o que o autor esclareceu (cabeçalho de D8/D5); critério de navegador
  (com JavaScript), prazo da primeira tentativa e atraso registrado como incidente.
- Quarto (agente novo, sobre a versão seguinte): 1 bloqueante, uma frase que sobrou da versão anterior na checagem de
  dados pessoais ("numa evidência salva depois de contestação, o da hora em que foi salva"), que supunha publicar
  conteúdo salvo depois da contestação; disse que, apagada a frase e preenchido este parágrafo, a versão ficaria aprovada.
  A frase foi apagada nos dois desvios. Ressalvas dele aplicadas: o que vale com atraso de quem registra (a evidência
  salva assim vale; a marca só depois de duas tentativas que falharam); o caso `link_nao_abre` com anexo; o que o script
  realmente confere (o campo declarado, sem cruzar com o registro de recebimentos), documentado no cabeçalho do
  `divergencias.yaml`; a ED04 sobre onde aparece uma cópia errada; esta frase e a dos agentes. Ressalvas não aplicadas:
  as crases de `link_nao_abre` aparecem literais no site (o texto tem de ser idêntico ao item (10)); a conferência dos 6
  links do formulário depende de capturas de tela do autor e de um link privado, o que já está declarado.
- O ajuste final (só as mudanças acima) voltou ao quarto auditor antes do commit: bloqueantes nenhum; VEREDITO aprovado.
  Ressalvas dele aplicadas: a condição "sem instruções personalizadas" na linha da rodada 4 e o item 2 do `AUDITAR.md`
  com o atraso e o caso com anexo. Ressalva não aplicada: com anexo e link que não abre, o link não é publicado, como
  já acontece com o link retido por dado pessoal.
