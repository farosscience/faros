# Modelo de ameaças do Faros

Lista fixa de quem pode atacar um estudo do Faros e de como. Todo pré-registro ou desvio responde a esta lista antes de
ir à auditoria (PROTOCOLO, "Ameaças e briefing adversarial"): diz, para cada ataque que se aplica a ele, o que o fecha,
o que o mitiga e o que fica como limitação declarada. Ataque novo achado numa auditoria entra aqui, datado, sem apagar
os antigos; a lista só cresce.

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
| LC04 | Passar a etapa 2 a quem ainda está na etapa 1 (BR) | — | Nada do item é publicado durante a janela | Cegueira efetiva não é verificável remotamente |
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
