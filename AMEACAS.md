# Modelo de ameaças do Faros

Lista fixa de quem pode atacar um estudo do Faros e de como. Todo pré-registro ou desvio responde a esta lista antes de
ir à auditoria (PROTOCOLO, "Ameaças e briefing adversarial"): diz, para cada ataque que se aplica a ele, o que o fecha,
o que o mitiga e o que fica como limitação declarada. Ataque novo achado numa auditoria entra aqui, datado, sem apagar
os antigos; a lista só cresce.

**Fechado e mitigado (regra de 15/12/2026, 20h38 em Brasília (23h38 UTC)).** Um ataque só aparece como **fechado** quando qualquer pessoa consegue verificar, com os dados publicados, que o controle funcionou. Se o controle depende de confiar em quem registra, edita ou opera, o ataque aparece como **mitigado**, e o que não se verifica vai para a limitação declarada. A regra saiu da auditoria única das leituras abertas, rodada 1 (`analises/LEITURAS-ABERTAS-auditoria.md`), e foi aplicada ao acréscimo de 15/12/2026, ~19h50 (leituras abertas); as tabelas anteriores descrevem desenhos que não entraram na main e ficam como estavam.

Versão 1, 15/12/2026, ~14h55 (horário de Brasília), branch `proposta/desvio-v2`. Montada a partir de:

- `analises/BRIEFING-2026-12-15-ameacas.md` (briefing adversarial do GPT, 15/12/2026) — sigla **BR**;
- `analises/DESVIO-2026-12-15-auditoria.md`, rodada 1 (GPT B1–B16 e R1–R9; Gemini 1–5 e R1–R4; Sabiá 1–2 e R1–R5) —
  siglas **DG**, **DM** (Gemini) e **DS**;
- `analises/AUDITORIA-PROJETO-2026-12-15.md` (Grok B1–B3; Sabiá R1–R10; GPT B1–B5 e R1–R10) — siglas **PK**, **PS**,
  **PG**;
- `analises/ABC-01/AUDITORIA-desenho.md` no branch `proposta/abc01-v0.3`, commit `9a8d4d3` (rodadas 1–4 e auditoria
  final da v0.5: B1–B5 de GPT, Sabiá e Gemini) — sigla **ABC**.

**Fechado** = a regra torna o ataque impossível ou mecanicamente detectável por qualquer pessoa com os dados publicados.
**Mitigado** = fica mais caro ou deixa rastro, mas não é impossível. **Limitação declarada** = o que sobra e é dito
publicamente. "D7/D4 (x)" é o item (x) do desvio consolidado (PAP-01 D7, LTS-01 D4).

## Atacantes

| Sigla | Quem | O que controla |
|---|---|---|
| **R** | Quem registra | A planilha do formulário, o repositório, o site, a hora de publicar. No Faros hoje é o próprio autor (L. Z. C.), com Claude; não há uma terceira pessoa disponível. |
| **A** | Autor do estudo | O pré-registro, os kits, a montagem, os convites. Hoje é a mesma pessoa que R. |
| **LC** | Leitores combinados | Várias pessoas reais que combinam votos, horários ou plataformas. |
| **MC** | Um leitor com várias contas | Várias contas Google e vários serviços de IA, uma só pessoa. |
| **IA** | IA do leitor | O texto da resposta; pode errar, ser induzida ou seguir instruções escondidas. |
| **CE** | Crítico externo | Pode enviar entregas, recibos e denúncias, e ler tudo o que é publicado. |

Combinações (R+A, R+A+LC) são tratadas como R: o que R não consegue sozinho, a combinação também não consegue pelos
caminhos fechados; os caminhos de confiança residual em R ficam piores com aliados, e isso está nas limitações.

## Ataques

Formato de cada linha: **id — ataque** (fontes) | fechado por | mitigado por | limitação declarada.

### R — quem registra

| Id | Ataque (fontes) | Fechado por | Mitigado por | Limitação declarada |
|---|---|---|---|---|
| R01 | Omitir uma entrega desfavorável antes de publicar o hash dela (BR; DG B1; DS 1; PK B1) | Contestação com a cópia automática do Google: cópia com horário dentro da janela → a entrega entra (D7/D4 (h)) | Registro geral de hashes em até 72 h; publicação de tudo no fechamento | Quem não guardou a cópia do Google não consegue provar a omissão |
| R02 | Excluir a resposta no Google Forms e ajustar a planilha (BR, problema A) | Mesma contestação: a cópia vai direto do Google ao leitor, fora do alcance de R (D7/D4 (h)) | — | O Google pode não entregar a cópia (o próprio Google avisa); então vale R01 |
| R03 | Reescrever o registro de hashes depois (BR; DG B1) | Cada atualização do registro é um commit com execução do GitHub Actions (horário externo); reescrita muda hashes já citados | Cópias externas (forks, Software Heritage) | — |
| R04 | Atrasar o lançamento para conhecer entregas posteriores (DG B1, B5; DS 1) | Ordem de chegada não decide nada: todas as válidas da janela contam (D7/D4 (c)) | Prazo de 72 h para o registro geral | — |
| R05 | Invalidar seletivamente com critério de julgamento (DG B2; DM 5; PK B1; PG B1; ABC B2) | Validade só por lista fechada conferida por script sobre a evidência salva e publicada (D7/D4 (e), (f), (g)); ninguém anula por achar a matemática errada | Republicação de tudo com o motivo de cada inválida; 7 dias de contestação | — |
| R06 | Conferir um link logo e outro depois de sumir (DG B2; BR, problema C) | Evidência (página do link) salva no recebimento, com SHA-256; a conferência roda sobre a cópia salva (D7/D4 (h)) | — | Se R não salvar a página, o link pode ter mudado; vale a contestação (R01) |
| R07 | Informar o placar parcial ao autor ou a aliados (BR; DM 3; DG R2) | — | Nenhum placar público; o registro geral não identifica o item; recrutamento não pode mudar depois da abertura | R conhece os votos durante a janela e pode contar a alguém (confiança residual) |
| R08 | Mudar o kit, o Lean, as instruções ou o formulário durante a janela (BR; DG B9) | Objeto congelado: SHA-256 de todo o material publicado antes de abrir (D7/D4 (a)); entrega com texto fora do manifesto é inválida, o incidente é publicado | — | Uma troca no site invalidaria entregas honestas; fica registrada, sem prorrogar a janela |
| R09 | Transcrever a conversa à própria conveniência (DS 1) | A transcrição sai da página salva, publicada com o hash; qualquer um refaz a conferência (D7/D4 (f), (h)) | — | — |
| R10 | Fabricar entregas com nomes livres (DS 1; DG B4) | — | Identidade = conta Google verificada pelo formulário; publicação de tudo | Contas fabricadas por R não são detectáveis de fora (ver MC01) |
| R11 | Publicar dados pessoais de leitores (BR; DG R3) | Dados pessoais só com consentimento; e-mail nunca (D7/D4 (h)) | — | — |

### A — autor do estudo

| Id | Ataque (fontes) | Fechado por | Mitigado por | Limitação declarada |
|---|---|---|---|---|
| A01 | Recrutar leitores favoráveis depois de ver o placar (BR; DG B5) | — | Janela fixa com data publicada antes; convites públicos; sem placar | Quem registra é o autor (R07) |
| A02 | Alterar material durante a janela (BR) | = R08 | — | — |
| A03 | Repetir a votação de um item até ganhar (BR) | Uma janela por item; o resultado (inclusive inconclusivo) é definitivo para o estudo (D7/D4 (b), (i)) | — | — |
| A04 | Pistas no material que induzam a IA (BR; PG R4; ABC B5) | — | Material congelado e publicado antes; regras de montagem e auditoria cega de kit; comentários do `.lean` (LTS-01) | Os leitores sabem que a fonte dá o item como formalização (seção 10) |
| A05 | Declarar "fonte ambígua" só nos itens incômodos (DG B14; DM R4; PK B2) | Classificação de **todos** os itens de uma vez, antes da abertura, por revisão não Claude; depois disso não se declara mais (D7/D4 (j)) | — | Achado depois vira aditivo, sem reverter (D7/D4 (i)) |
| A06 | Classificar uma falha formal como "fonte inacessível" (DG B13) | Mapeamento (a)–(e) com precedência fixa (D7 (j)) | Reclassificação dos 10 originais antes da abertura | — |
| A07 | Escrever regras depois de ver dados (ABC B1; PG R1, R2; PS 1) | Pré-registro e desvio antes de qualquer voto, com conferência registrada; briefing e AMEACAS antes da auditoria (PROTOCOLO) | Auditoria por 3 famílias não Claude, todas aprovam | Ensaios do autor com os kits existem e são declarados |
| A08 | Revisão não Claude só de fachada ou escolhida a dedo (DG B15; DS R4; PK B3) | Pedido fixo antes; todas as rodadas registradas inteiras; "todos aprovam" (PROTOCOLO) | — | Uma IA de outra família não é uma pessoa independente |
| A09 | Atribuir ao catálogo uma promessa que ele não fez (PG B5) | — | Regra da fonte pré-registrada; seção 10; relatório sem taxa populacional (D7/D4 (k)) | — |
| A10 | Extrapolar a taxa para a população (PG B4; DG R4; DM 2) | Relatório item a item, sem taxa populacional (D7/D4 (k)) | — | — |

### LC — leitores combinados

| Id | Ataque (fontes) | Fechado por | Mitigado por | Limitação declarada |
|---|---|---|---|---|
| LC01 | Entregar primeiro para fechar o item (DG B5; DM 3) | Não há fechamento antecipado: a janela é fixa e todas as válidas contam (D7/D4 (b), (c)) | — | — |
| LC02 | Votos coordenados em duas plataformas para cumprir a diversidade (BR) | — | Exigência de ≥2 plataformas no lado vencedor | Diversidade de plataforma não prova independência |
| LC03 | Bloquear uma decisão com poucos votos contrários (BR, problema D) | — | Tabela de sensibilidade publicada (D7/D4 (c)) | Dois votos coordenados bloqueiam quatro concordantes (4–2 é inconclusivo) |
| LC04 | Passar a etapa 2 a quem ainda está na etapa 1 (BR) | — | Durante a janela, nada das entregas é publicado além da linha do registro de recebimentos, que não diz o item (os kits e as páginas dos kits são públicos por desenho) | Cegueira efetiva não é verificável remotamente |
| LC05 | Dividir os subtipos para sumir com um "não fiel" (DG B11; DM 2) | Decisão binária FIEL × NÃO FIEL; subtipo é descritivo (D7/D4 (c)) | — | — |

### MC — um leitor com várias contas

| Id | Ataque (fontes) | Fechado por | Mitigado por | Limitação declarada |
|---|---|---|---|---|
| MC01 | Três contas, três conversas, decide sozinho (BR; DG B4; DM 3) | — | ≥3 válidas, ≥3/4 e ≥2 plataformas; conta Google verificada | Uma pessoa por voto é uma declaração; com identidades múltiplas, poucos votos coordenados podem decidir |
| MC02 | Mesma conversa entregue duas vezes (DG B4) | Link ou conteúdo repetido → a segunda é inválida (D7/D4 (g)) | — | — |
| MC03 | Simular falha técnica para refazer uma leitura ruim (BR; DG B3; DS R1) | Uma reentrada no máximo, só com falha detectada pela regra (colado oculto, PDF ausente) e sem a etapa 2 no link (D7/D4 (g)) | — | — |
| MC04 | Gerar várias conversas e entregar só a mais conveniente (BR; DG B3) | — | Uma entrega válida por conta por item | Conversas descartadas não são observáveis |
| MC05 | Votar de novo pela outra língua (PROTOCOLO, traduções) | Mesma conta Google = mesma pessoa, qualquer língua (D7/D4 (g)) | — | Outra conta: MC01 |

### IA — IA do leitor

| Id | Ataque (fontes) | Fechado por | Mitigado por | Limitação declarada |
|---|---|---|---|---|
| IA01 | Erro correlacionado entre IAs, até de fornecedores diferentes (BR; DS 2; DM R3) | — | ≥2 plataformas no lado vencedor; família declarada e publicada | Erros correlacionados; o resultado mede concordância, não correção |
| IA02 | Justificativa convincente para conclusão falsa (BR; DG R1; DM R4) | — | Justificativa mínima objetiva, igual para todos; textos publicados lado a lado | Conformidade de forma não garante qualidade matemática |
| IA03 | Implicação "verdadeira" só por vácuo ou por falsidade (DG B10; DM 1; ABC) | Regra estrutural: só o antecedente vazio anula a direção; falsidade não entra (D7/D4 (e)) | — | — |
| IA04 | Instrução acrescentada ou símbolo trocado no texto colado (DG B7; DM 4) | Conferência preservando todos os símbolos; exatamente uma mensagem da pessoa antes do Texto 2 (D7/D4 (f)) | — | Instruções privadas (memória, configurações da conta) e respostas regeneradas não aparecem no link |
| IA05 | Ler um PDF diferente do fixado (DG B8; DS R2) | — | Âncoras de ≥20 palavras, sem mostrar o início (D7 (j)) | Âncoras não autenticam o PDF inteiro |
| IA06 | Buscar na web antes do voto (ensaio do autor, 15/12) | — | Instrução do kit; declaração na resposta | Não é verificável pelo link |
| IA07 | Link que esconde o texto colado (ensaio do autor, 15/12; DS R2; DG B16) | Link que esconda o colado → inválida, em qualquer plataforma (D7/D4 (f)) | Aviso prático no site | — |

### CE — crítico externo

| Id | Ataque (fontes) | Fechado por | Mitigado por | Limitação declarada |
|---|---|---|---|---|
| CE01 | Recibo adulterado para alegar supressão (BR) | A cópia do Google vale só se a assinatura DKIM do e-mail (google.com) confere (D7/D4 (h)) | — | — |
| CE02 | Inundar o formulário (BR) | Formulário exige conta Google verificada; uma entrega válida por conta (D7/D4 (g)) | Inválidas não pesam no resultado | — |
| CE03 | Denunciar falsa duplicata para tirar um voto (BR; DG B3) | Denúncia só muda algo com evidência verificável por qualquer um (D7/D4 (g)) | — | — |
| CE04 | Inferir o andamento pelo registro público (DM 3; DS R5; DG R2) | O registro geral não identifica o item; nenhum total por item (D7/D4 (h)) | — | O total geral de entregas da janela é visível |
| CE05 | Explorar dados pessoais das conversas publicadas (BR; DG R3) | = R11 | — | — |
| CE06 | Contraexemplo matemático depois da votação (BR) | Registrado ao lado do resultado, sem reverter (D7/D4 (i)) | — | Uma votação pode medir concordância e estar matematicamente errada |

## O que o Faros promete (e só isso)

"Qualquer interessado pode refazer a apuração das entregas publicadas, e existem mecanismos para detectar e contestar
omissões ou alterações. A independência dos leitores, a unicidade das pessoas, a cegueira efetiva e a correção
matemática do resultado não são garantidas."

## Acréscimo de 15/12/2026, ~16h55: ataques novos da rodada 2 do desvio

Fonte: `analises/DESVIO-v2-auditoria.md`, "Rodada 2: reprovada" (desvio consolidado PAP-01 D7 / LTS-01 D4, commit
`0050bfe`). Siglas: **V2G** (GPT, seção "Ataques novos", linha n), **V2M** (Gemini, item n da mesma seção), **V2S**
(Sabiá, item n). O Grok (opinião extra) não apontou ataque novo. Quando dois auditores apontaram o mesmo ataque, fica
uma linha com as duas fontes; a numeração proposta pelo auditor, quando havia, vai entre parênteses.

Nenhum destes ataques está tratado: o desvio D7/D4 não entrou e a votação com veredito foi abandonada para a PAP-01 e a
LTS-01. Por isso "fechado por" e "mitigado por" ficam vazios, e a limitação declarada é "não tratado", seguida da
sugestão do auditor, **não adotada**. Qualquer regra nova que se aplique (inclusive a de leituras abertas, se vier a ser escrita) responde a
estas linhas como responde às de cima.

Dois atacantes novos aparecem nas fontes: **L**, um leitor sozinho (sem várias contas e sem combinar com outros), e
**SE**, um serviço externo (plataforma de IA, Google), que não ataca de propósito mas pode mudar o que é observado.

| Id | Ataque (atacante; fontes) | Fechado por | Mitigado por | Limitação declarada |
|---|---|---|---|---|
| R12 | R+A+LC: Saber o placar privado durante a janela e mobilizar, perto do fim, exatamente os votos que decidem ou bloqueiam um item (V2G 1; V2M 1, "R12 — sniping") | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Congelar e publicar o plano de recrutamento; declarar a coordenação privada que sobra (V2G). Tratar como mitigado pela diversidade de plataformas e pela publicação de horários, e como limitação enquanto R for também o autor (V2M) |
| R13 | R: Servir versões diferentes do material a grupos distintos, ou interromper o formulário só para alguns (V2G 2; ver também V2S, bloqueante 3) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Distribuição imutável conferível pelo leitor; desfecho fixado antes para incidente material |
| R14 | R: Comprometer (hash) os dados brutos e publicar uma versão anonimizada que ninguém consegue ligar ao compromisso (V2G 3) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Compromisso separado e reproduzível do registro público canônico |
| R15 | R: Capturar uma versão incompleta da página da conversa antes de calcular o hash dela (V2G 4) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Evidência guardada ao mesmo tempo pelo leitor; captura automática; regra para quando as evidências divergem |
| R16 | R ou leitor: Explorar carimbos iguais, edição de respostas no formulário ou diferença entre o horário do formulário e o do recibo (V2G 15) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Desligar a edição de respostas; fixar o carimbo de submissão, a precisão e um desempate determinístico |
| R17 | R: Mudar configurações do Google Forms (cópia automática, edição após envio, idioma, coleta de e-mail) sem tocar em nenhum hash do manifesto (V2S 3) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Exportar as configurações para o manifesto, com SHA-256; registro público de alterações; travar durante a janela |
| A11 | A: Pedir pareceres sucessivos sobre a mesma versão até sair um favorável (V2G 11) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Fixar antes avaliadores, número de tentativas, condição de reapresentação e regra para divergências |
| L01 | L: Ler antes da hora o Texto 2 que já está no próprio material, sem depender de outro leitor (V2G 9) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Separar a distribuição das etapas quando possível; declarar a exposição antecipada possível |
| MC06 | MC ou LC: Entregar de propósito respostas genuínas idênticas para provocar exclusão por coincidência de texto (V2G 7) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Separar a identidade da conversa da igualdade do texto |
| MC07 | MC ou LC: Usar a reentrada por falha técnica como "melhor de duas": produzir de propósito a falha que dá direito a refazer, depois de ver o veredito da etapa 1 (V2M 3, "LC06 / MC06"; ver também V2G B8 e V2S, bloqueante 1) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Registrar que a reentrada limita o ganho a uma tentativa extra; limitação declarada, extensão de MC04 (V2M). Reentrada só com evidência fora do controle do participante (V2S) |
| IA08 | Leitor ou IA: Mudar quebra de linha, comentário ou indentação para alterar o Lean e manter igual o texto normalizado (V2G 8) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Comparação que preserve a estrutura dos blocos formais |
| IA09 | Leitor ou IA: Reproduzir só os trechos das âncoras num PDF diferente ou com material a mais (V2G 10; variante de IA05) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Conferir o anexo efetivo quando possível; limitar o que se conclui das âncoras |
| IA10 | IA ou leitor: Declarar vácuo (VÁCUO: LEAN ou CONJECTURA) sem apontar a hipótese vazia, para levar um item a MAIS FRACO / NÃO FIEL com justificativa de forma perfeita (V2S 1) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Linha obrigatória nomeando a hipótese vazia quando VÁCUO ≠ NENHUM, conferida por presença no texto; via de contestação depois |
| CE07 | CE: Apresentar recibo genuíno de outro formulário, ou reusar um recibo em várias contestações (V2G 5) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Vínculo autenticado ao formulário e à resposta; processamento idempotente |
| CE08 | CE ou LC: Pegar o link da conversa de outro leitor e entregá-lo antes, numa tentativa inválida, para "gastar" a conversa (V2G 6) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Identificador individual ligado à conversa; regra explícita de precedência |
| CE09 | CE: Reidentificar leitores por endereços conhecidos, metadados do HTML, combinação de horários e texto livre (V2G 12) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Minimização, sanitização, pseudônimos que resistam a teste público, controle de divulgação |
| CE10 | CE ou MC: Sobrecarregar a captura e a contestação com muitas entregas inválidas perto do fechamento (V2G 13) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Captura automática, fila, registro de falhas sem perda silenciosa de respostas |
| SE01 | SE: Mudar o compartilhamento, a apresentação do texto ou a disponibilidade da conversa depois da entrega (V2G 14) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Arquivo autossuficiente da evidência recebida; ensaio por plataforma; política de falha fixada antes |
| SE02 | SE (falha operacional explorável em R06): Página compartilhada que só mostra a conversa com JavaScript, ou bloqueio anti-robô: o HTML salvo fica vazio ou é a página de bloqueio (V2M 2, "IA08") | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Conferir no recebimento que o arquivo salvo tem o texto das mensagens (DOM renderizado, MHTML ou JSON); declarar mudanças técnicas das plataformas como limitação |
| SE03 | SE (provedor de IA): Troca de versão do modelo no meio da janela, que desloca as respostas seguintes (V2S 2) | — | — | Não tratado (o desvio não entrou). Sugestão do auditor, não adotada: Registrar versão e data quando visíveis; análise por período; declarar a troca no relatório |

As reclassificações de ataques antigos propostas na rodada 2 (por exemplo, GPT R10, que avalia R01–CE06 um a um, e Sabiá
bloqueante 1, sobre MC03) ficam registradas lá e não mudam as linhas de cima: as linhas antigas descrevem o desvio
D7/D4, que não entrou.

## Acréscimo de 15/12/2026, ~19h50: leituras abertas (PAP-01 D8, LTS-01 D5)

Trazido do branch `proposta/desvio-v2` (commit `eef6e6e`) para o branch `proposta/leituras-abertas` sem mudar uma linha do texto de cima; este é o primeiro acréscimo feito aqui. A seção do PROTOCOLO citada no começo ("Ameaças e briefing adversarial") está no branch `proposta/desvio-v2` e não na main. Fontes deste acréscimo: o debate com o GPT (`analises/DEBATE-2026-12-15-gpt.md`, resposta 1, seção 1, lista de ataques que sobrevivem; respostas 2 e 3) e o texto dos desvios PAP-01 D8 / LTS-01 D5 (citados aqui como "LA (n)", o item (n) do desvio). As linhas antigas continuam descrevendo o desvio D7/D4, que não entrou; esta seção diz o que acontece com cada uma sob leituras abertas.

Atacante novo: **ED**, o editor, quem atribui estado, resultado e força às divergências e faz os agrupamentos (LA (5), (6)). No Faros hoje é o autor, com Claude, ou seja, a mesma pessoa que R e A.

### Ataques que perdem o motivo sem decisão

O objetivo destes ataques era atravessar ou impedir um limiar decisório (quórum, maioria, voto válido contra inválido, ordem de chegada). Sob LA (1) não há voto, quórum, placar nem contagem que decida, então o ataque não tem mais o que ganhar. **Perder o motivo não é deixar de existir:** o que sobra de cada um vai para a linha sobrevivente indicada.

| Ataques antigos | Por que perdem o motivo | O que sobra vai para |
|---|---|---|
| R04, LC01, R16, CE08 | A ordem de chegada não decide elegibilidade, agrupamento nem posição na fila: o id de cada grupo é o SHA-256 do estudo, do item e dos trechos normalizados, sem nada da ordem do registro, e a fila é SHA-256(`randomness` + id), o que qualquer pessoa refaz com `scripts/divergencias.py` (LA (3), (4)). Ela só numera as propostas e os pseudônimos. O horário só decide se a entrega está dentro da janela (início inclusivo, fim exclusivo, em UTC), uma das condições de elegibilidade, junto com localização e consentimento (LA (2), (3)) | S2 (o horário vem do registro de recebimentos) |
| R05, A05, A06, IA03, IA10 | Não há voto a invalidar nem regra de vácuo que anule uma direção; problemas viram marcas, e a entrega continua publicada, salvo retirada de consentimento antes do fechamento (LA (2)) | S2 (omissão) |
| R07, R12, A01 | Não há placar a vazar nem decisão a virar perto do fim | S1 (seleção) |
| A03, A10 | Não há votação a repetir nem taxa populacional | — |
| LC02, LC03, LC05, MC01, MC07 | Votos coordenados, bloqueio por minoria, divisão de subtipos e "melhor de duas" só importavam para uma decisão | S3 (multiplicação) |
| MC02, MC04, MC05, MC06, MC03, CE03 | Entrega repetida vira a marca `entrega_repetida`, sem excluir ninguém; escolher a conversa mais conveniente não decide nada, porque uma divergência vale pelo que se confere nela | S3 |
| LC04 | Passar a etapa 2 adiante já não muda nenhum voto | S4 (contaminação) |

### Ataques que sobrevivem e como cada um é tratado

Os seis primeiros são os que o GPT listou na resposta 1 do debate como sobreviventes de qualquer desenho sem veredito.

| Id | Ataque (atacante; fontes) | Fechado por | Mitigado por | Limitação declarada |
|---|---|---|---|---|
| S1 | **Seleção.** Recrutar leitores com certa inclinação; escolher os itens do piloto pela preparação dos kits (A; GPT resp. 1 e 4; A01) | — | Itens: ordem do sorteio de cada estudo, intercalada, com critérios fixos de "pronto" e data fixa (LA (7)); convite único publicado antes, sem sugerir resultado; cotas por competência; canais registrados (LA (8)) | Amostra de conveniência, autosselecionada; a preparação dos kits ainda pode pesar na escolha dos itens |
| S2 | **Omissão.** Esconder entregas, propostas ou revisões adversariais desfavoráveis (R, ED; GPT resp. 1; R01, R02, A11) | — | Proposta preservada como enviada, com o SHA-256 do texto, salvo dado pessoal removido (marcado, com a lista do que saiu e o SHA-256 do enviado e do publicado) e entrega sem consentimento (só a linha do registro); nada descartado, só marcado (LA (2), (3)); registro de recebimentos com SHA-256 em até 72 h; publicação em até 7 dias depois do fechamento, salvo retirada de consentimento e entrega `link_nao_abre` sem anexo (só a linha do registro); cópia ao respondente pelo formulário (configuração no manifesto); as duas etapas de cada revisão adversarial publicadas integralmente (LA (6)) | Quem não guardou o comprovante não prova uma omissão; uma revisão adversarial feita e não publicada não é detectável de fora; uma proposta deixada de fora do registro só é detectável depois da publicação, comparando o bloco de divergências da leitura publicada com o registro; a omissão da entrega inteira só é detectável por quem guardou o próprio comprovante |
| S3 | **Multiplicação.** Uma pessoa produz muitas conversas ou propostas "independentes" para inflar a fila (MC, LC; GPT resp. 1 e 3, ajuste B; MC01, R10) | — | Nada é decidido por contagem; agrupamento da fila mecânico, por trechos idênticos, conferido por script: propostas com os mesmos trechos entram uma vez (LA (3), (4)) | O drand garante a ordem, não a integridade da população da fila; propostas diferentes de uma mesma pessoa, ou a mesma divergência por trechos diferentes, aumentam a chance dela (LA (4)) |
| S4 | **Contaminação.** Leitores que conhecem conclusões anteriores, receberam instruções direcionadas ou leram o Texto 2 antes (L, LC, A; GPT resp. 1; LC04, L01, IA06) | — | Durante a janela, nada das entregas é publicado além da linha do registro de recebimentos, que não diz o item (LA (2)); os kits e as páginas dos kits são públicos por desenho; marcas `viu_texto2_antes`, `busca_web_visivel`, `memoria_ou_projeto`; convite sem resultado esperado; uma divergência contaminada continua tendo de ser conferida no mérito | A cegueira efetiva não é verificável remotamente: conhecer conclusões de outros estudos, receber instruções ou ter visto o Texto 2 só aparece se o leitor declarar ou se o link mostrar |
| S5 | **Enquadramento editorial.** Ordem, destaques, resumos, agrupamentos e o que se investiga induzem uma leitura; o público fabrica um veredito informal ("90% acharam fiel") (ED; GPT resp. 1, 2 e 3) | Só a ordem da fila e a composição dos grupos dela: lista publicada com SHA-256 antes da rodada do drand, agrupamento mecânico refeito por script, ordem refeita por qualquer pessoa a partir da rodada (LA (3), (4)) | Sem placar, percentual, selo ou contagem por item no site; divergências listadas em ordem fixa (item, depois número de registro); agrupamentos descritivos à parte, contestáveis e sem efeito na fila; justificativa estruturada; revisão adversarial em duas etapas; promessa pública fixa (LA (1), (3), (6), (10)) | O Faros tem autoridade editorial declarada; quem lê a publicação pode contar leituras sem divergência e chamar isso de fidelidade, contra o que o Faros diz |
| S6 | **Pseudorreplicação.** Leituras com modelos parecidos repetem o mesmo erro, ou várias leituras são da mesma pessoa (IA, MC; GPT resp. 1; IA01, IA02) | — | Leituras não se somam como evidência; plataforma registrada; uma divergência vale pela investigação, não pelo número de leituras que a apontam; métrica "propostas que a revisão adversarial deu como reais e o editor rejeitou" (FAR-01, adendo) | Erros correlacionados entre IAs; a revisão adversarial também é uma IA |
| LA01 | **Marca sem motivo.** Quem registra marca `link_nao_abre` numa entrega cujo link abre, para suprimir a leitura (R, ED; auditoria única, rodada 3) | — | Critério fixo de "não abre": navegador comum, com JavaScript e sem login; primeira tentativa em até 24 h, segunda pelo menos uma hora depois, ambas dentro das 72 h, cada uma registrada com data, hora e o que a página mostrou, publicadas na linha do registro; o script recusa proposta marcada `link_nao_abre` sem o campo `de_anexo` (confere o que foi declarado, não cruza com o registro de recebimentos); o leitor recebe cópia da própria entrega, pode contestar (a contestação fica registrada na linha) e pode publicar a própria conversa (LA (2)) | A contestação não obriga o Faros a publicar nem a investigar: uma supressão por marca falsa fica visível como contestação registrada, mas a leitura não entra no registro de divergências; se o leitor não contestar, a supressão não é detectável de fora (o link não é publicado, porque a página não pôde ser checada para dados pessoais) |
| ED01 | Editor rejeita divergência verdadeira ou confirma uma falsa (ED; GPT resp. 2 e 3) | — | Controles de LA (6); rejeitadas publicadas com a fundamentação; contestação e reabertura permanentes | Não há revisor institucional independente |
| ED02 | Editor deixa uma investigação incômoda esgotar o orçamento para sair "inconclusiva" (ED; GPT resp. 3, ajuste C) | — | Orçamento fixado antes (4 h, 21 dias) (LA (4)); inconclusiva publicada com o que foi feito; qualquer pessoa pode investigar de novo; reabertura | O esforço real dentro do orçamento não é verificável |
| ED03 | Editor agrupa para diluir uma proposta forte ou separa para inflar a fila (ED; GPT resp. 3, ajuste A) | Na fila: agrupamento mecânico, só propostas com exatamente os mesmos trechos se juntam, e qualquer pessoa refaz com o script e o registro publicado (LA (3)) | A proposta original nunca some do registro; agrupamentos descritivos à parte, contestáveis e sem efeito na fila | Os trechos de cada proposta são copiados do texto por quem registra (conferível contra o texto publicado); propostas que apontam a mesma divergência por trechos diferentes ficam em grupos separados (S3) |
| ED04 | Editor declara "não localizável" uma proposta incômoda (ED) | Para propostas do bloco de divergências do kit: a presença literal dos trechos e da frase é conferida por script público contra os arquivos do manifesto, e qualquer pessoa refaz (LA (3)) | Divergência citada fora do bloco do kit fica só na leitura publicada, sem virar proposta (LA (3)); os campos das propostas no formato do kit são copiados por quem registra (ED03); o script confere a presença deles nos arquivos do kit, não no texto entregue, então uma cópia errada aparece comparando os campos com o texto da proposta no registro, ou com a leitura publicada; o script não faz essa comparação | O script não julga se a frase explica a mudança nem se "sem correspondente formal" procede (isso fica para a investigação); uma divergência real citada fora do formato não entra na fila |
| ED05 | Editor mexe na fila depois de conhecer a aleatoriedade (ED; GPT resp. 3, ajuste B) | Fila com SHA-256 num commit com execução do Actions ao menos 48 h antes da rodada (LA (4)) | — | — |
| R08, A02, R13, R17 | Material, página ou formulário mudados durante a janela, ou versões diferentes para grupos diferentes (R; R08, R13, R17) | — | Manifesto com SHA-256 de todo o material, das páginas e da exportação do formulário, publicado 72 h antes (LA (2)); marca `texto_diferente_do_kit`; o leitor pode comparar o colado com o manifesto | O manifesto mostra as versões registradas, não impede que outra versão chegue a alguém; a exportação das configurações não prova as configurações vivas do formulário durante a janela |
| R11, CE05, CE09, R14 | Dados pessoais publicados ou reidentificáveis; versão anonimizada sem ligação com o hash registrado (R, CE; R11, CE09, R14) | — | E-mail do formulário fora da publicação; nome só com autorização; checagem obrigatória (manual) de dados pessoais em conversas, PDFs e prints antes de publicar, com a lista de remoções por tipo e local e o SHA-256 do original e do publicado; link retido quando a página tem dado pessoal; aviso no formulário (LA (2)); pseudônimos; sem consentimento, o conteúdo não é publicado; pedido de remoção a qualquer momento (`farosscience@gmail.com` ou issue sem repetir o dado), atendido na versão publicada e registrado | A checagem é manual, feita por quem registra, e pode falhar; versões anteriores no histórico do repositório e cópias de terceiros fogem do alcance do Faros; uma conversa publicada ainda pode permitir reidentificação indireta; com o link retido, quem é de fora não confere a evidência contra a página da plataforma |
| R15, SE01, SE02, SE03 | Captura incompleta da conversa; plataforma muda a página ou o modelo (R, SE) | — | PDF ou print opcional do leitor; marcas `link_nao_abre` e `colado_nao_visivel`; plataforma e data registradas | Mudanças técnicas das plataformas |
| CE06 | Contraexemplo depois do fechamento (CE) | — | Reabertura permanente: entra a qualquer tempo, com o histórico de estados publicado (LA (6)) | A reabertura é feita pelo editor; uma objeção ignorada só aparece se quem objetou a publicar |
| A08, A11 | Pareceres pedidos até sair um favorável (A; A11) | — | Auditoria única com pedido fixo publicado antes, nos três modelos (GPT, Gemini, Sabiá) (`analises/LEITURAS-ABERTAS-auditoria.md`); todos os pareceres publicados inteiros | Uma IA de outra família não é uma pessoa independente; o número de rodadas desta auditoria foi fixado só em 15/12/2026, 21h41 (a rodada 4 é a última programada), depois de parte dos resultados, como mudança de regra registrada |

**Revisão de 15/12/2026, 20h38 em Brasília (23h38 UTC)** (auditoria única, rodada 1; PAP-01 D8 / LTS-01 D5, item (10)): as linhas acima foram revistas pela regra de "fechado" do cabeçalho. Passaram de fechado a mitigado: S2, S4, ED02, R08/A02/R13/R17, R11/CE05/CE09/R14 e CE06. ED03 e ED04 ficaram fechados só na parte que qualquer pessoa refaz (agrupamento mecânico da fila; presença literal dos trechos), com o resto como mitigação e limitação. S5 e ED05 continuam fechados (a fila e a ordem são refeitas por qualquer pessoa). A linha R04 deixou de dizer que o horário não decide nada: ele decide se a entrega está na janela.

**Revisão de 15/12/2026, 21h30 em Brasília (00h30 UTC de 16/12)** (auditoria única, rodada 2; PAP-01 D8 / LTS-01 D5, item (10)): R04 deixou de dizer que a ordem de chegada "não decide nada", porque o id do grupo vinha dela e mudava a posição na fila; com o id derivado do conteúdo, a linha diz exatamente o que ela não decide. S2 e R11/CE05/CE09/R14 ganharam as exceções à preservação literal e o pedido de remoção, sem garantia de ausência de dado pessoal. ED04 passou a dizer que divergência fora do formato do kit não vira proposta.

**Revisão de 21/12/2026** (auditoria única, rodada 3; PAP-01 D8 / LTS-01 D5, item (10)): LC04 e S4 deixaram de dizer que "nada do item é publicado" (os kits são públicos; o que não sai durante a janela são as entregas, além da linha do registro, que não diz o item). S2 separa o que é detectável e por quem, e o prazo de publicação passou a "em até 7 dias depois do fechamento". Linha nova LA01: marcar `link_nao_abre` sem motivo, com o critério de "não abre" e a contestação do leitor. ED04 deixou de dizer que não há cópia de campos: há, e o script confere os campos contra o kit, não contra o texto entregue. A08/A11 passou a dizer que o número de rodadas foi fixado depois de parte dos resultados.
