# Auditoria do desvio consolidado (PAP-01, desvio D7; LTS-01, desvio D4) — rodada 2

Pedido fixo, escrito em 15/12/2026, ~15h25 (horário de Brasília), antes de qualquer envio e antes de qualquer voto na
PAP-01 e na LTS-01. Não muda depois de enviado ao primeiro auditor; uma correção do desvio pede uma rodada nova, com este
mesmo pedido e os anexos novos. A rodada 1 (proposta reprovada, não aplicada, do branch `proposta/desvio-registradores`)
está em `analises/DESVIO-2026-12-15-auditoria.md`. Segue o PROTOCOLO, "Ameaças e briefing adversarial": briefing não
Claude antes (`analises/BRIEFING-2026-12-15-ameacas.md`) e resposta ao `AMEACAS.md` dentro do desvio.

## Regra fixada agora

- **Quem audita:** três modelos de outra família, um de cada: GPT (ChatGPT), Gemini e Sabiá (Maritaca). Cada um numa
  conversa nova, sem memória ligada, sem instruções personalizadas, sem nenhuma conversa anterior sobre o Faros. Quem
  cola não acrescenta nada ao pedido.
- **Todos aprovam** ("aprovado" ou "aprovado com ressalvas", sem bloqueante aberto) → o branch `proposta/desvio-v2` entra
  na main (merge), com as ressalvas aplicadas ou registradas como ficaram.
- **Algum reprova** (ou aponta bloqueante) → o branch **não entra**; os kits da PAP-01 e da LTS-01 seguem **sem
  divulgação** e se decide de novo, numa conversa nova. Ataques novos achados entram no `AMEACAS.md`, datados.
- Nenhum voto da PAP-01 ou da LTS-01 é pedido enquanto isso não se resolve.
- Registrar aqui, ao receber: o texto integral de cada auditor, o link da conversa e o SHA-256 do texto colado.

## O que anexar (e nada mais)

Os arquivos do branch `proposta/desvio-v2`, no commit indicado em "Commit auditado", baixados (não o link, para o
auditor não navegar pelo repositório):

1. `analises/PAP-01/PREREGISTRO.md` (o desvio é o D7, no fim);
2. `analises/LTS-01/PREREGISTRO.md` (o desvio é o D4, no fim);
3. `AMEACAS.md`;
4. `AUDITAR.md` (só a seção "PAP-01 e LTS-01: janela fixa (desvio D7 / D4)" e a nota no começo de "Como uma entrega é
   registrada");
5. `PROTOCOLO.md` (só as seções "O que o Faros promete" e "Ameaças e briefing adversarial").

Não se anexam o código, os testes, o briefing nem a conversa que escreveu o desvio: o pedido é sobre o texto. O auditor
não sabe quem escreveu nem como.

## Commit auditado

`0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76` (branch `proposta/desvio-v2`), com as fases A (texto) e B (código e testes).

## Texto a colar (igual para os três)

```
Você vai auditar, como revisor independente e adversário, UMA mudança de regras ("desvio") feita em dois
pré-registros de estudos que ainda não receberam nenhum voto. Cinco arquivos estão anexos. Audite SÓ: o D7 no fim
do primeiro arquivo (PAP-01) e o D4 no fim do segundo (LTS-01); o terceiro arquivo (AMEACAS.md) inteiro; no quarto
(AUDITAR.md), só a seção "PAP-01 e LTS-01: janela fixa (desvio D7 / D4)" e a nota no começo de "Como uma entrega é
registrada"; no quinto (PROTOCOLO.md), só as seções "O que o Faros promete" e "Ameaças e briefing adversarial".
O resto dos arquivos serve só de contexto.

Contexto mínimo: cada estudo sorteou itens (um enunciado matemático e a versão formal dele em Lean) e pede a
leitores, cada um com um assistente de IA, um voto sobre se a versão formal é fiel ao enunciado. Os votos chegam
por um formulário Google. Quem registra é o próprio autor do estudo, e não há uma terceira pessoa disponível. Uma
versão anterior deste desvio foi reprovada; esta a substitui.

Tente quebrar o desvio. Para cada ponto abaixo, procure um caminho concreto pelo qual alguém (quem registra, o autor,
leitores combinados, um leitor com várias contas, a IA do leitor, um crítico externo) consiga mudar o resultado de
um item, ou pelo qual a regra trate dois lados de forma desigual:

1. AMEAÇAS: confira o desvio contra o AMEACAS.md, ataque por ataque. O que a coluna "fechado por" diz está mesmo
   fechado pelo item citado? Algum "mitigado" é na verdade aberto? Falta algum atacante ou ataque? Alguma limitação
   declarada esconde um furo que daria para fechar com baixo custo?
2. OBJETO CONGELADO E JANELA (itens a, b): o manifesto cobre todo o material? As bordas da janela (início inclusivo,
   fim exclusivo, relógio do Google, fuso, indisponibilidade) estão fechadas? O que acontece se algo mudar durante a
   janela?
3. DECISÃO (item c): todas as válidas contam; FIEL × NÃO FIEL; ≥3 válidas, fração ≥3/4 sem arredondar, ≥2
   plataformas no lado vencedor; subtipo descritivo. É simétrica entre os lados? A tabela de sensibilidade e a
   limitação estão certas e completas?
4. PLATAFORMA (item d): o domínio do link é um critério mecânico e suficiente para a diversidade exigida? Dá para
   forjar?
5. JUSTIFICATIVA E VÁCUO (item e): a exigência mínima (VALE/FALHA, um nome do Lean, um termo do original, par
   coerente com o veredito) é igual para todas as categorias e conferível por script? A regra "só o antecedente vazio
   anula a direção" é coerente com a implicação estrutural e com as definições das categorias?
6. COLADO (item f): a normalização (só espaços, quebras, aspas tipográficas e o markdown do próprio kit) fecha a
   troca de símbolos e o acréscimo de instruções? A exigência sobre as mensagens antes do Texto 2 (adaptada na
   LTS-01 à etapa 1b) fecha mensagens intermediárias? A regra é agnóstica à plataforma?
7. UMA ENTREGA POR PESSOA E REENTRADA (item g): a regra é mecânica, sem pergunta à pessoa? Fecha a escolha entre
   respostas já obtidas e a falsa falha técnica? A denúncia de duplicata por terceiro pode tirar um voto legítimo?
8. CUSTÓDIA (item h): sem conferente independente, a cópia automática do Google, a página salva no recebimento, o
   registro geral de hashes sem item, a publicação no fechamento e os 7 dias de contestação com regra escrita (DKIM e
   horário) detectam omissão e alteração? A limitação de confiança residual está completa e certa? Os dados
   pessoais estão tratados?
9. CONTRAEXEMPLO, CORREÇÕES E RELATÓRIO (itens i, j, k): a precedência das falhas (a)–(e) na PAP-01, as âncoras do
   PDF, a "fonte ambígua" só antes da abertura e a revisão não Claude com parecer favorável fecham os achados da
   versão reprovada? O relatório sem taxa populacional e a promessa pública exata prometem só o que o desvio
   entrega?
10. COERÊNCIA: os dois desvios dizem a mesma coisa, adaptada? A tabela muda / não muda / suspenso é verdadeira (o
   desvio muda algo que diz não mudar)? Há contradição com o texto anterior que o desvio não resolve? O desvio foi
   feito antes de qualquer voto, como declara?

Responda exatamente neste formato:

BLOQUEANTES
(cada um: o trecho exato do desvio, o caminho concreto de falha, e a correção proposta;
 escreva "nenhum" se não houver)

RESSALVAS
(problemas menores ou de redação, com a correção proposta; "nenhuma" se não houver)

ATAQUES NOVOS PARA O AMEACAS.md
(atacante, ataque e tratamento sugerido; "nenhum" se não houver)

VEREDITO: <aprovado | aprovado com ressalvas | reprovado>
(aprovado com ressalvas só se nenhum bloqueante ficar aberto)
```

## Resultados (preencher ao receber, com o relatório integral, como devolvido)

| Auditor | Modelo e data | Link da conversa | SHA-256 do texto colado | Veredito |
|---|---|---|---|---|
| GPT | GPT (OpenAI), 15/12/2026 | https://chatgpt.com/share/6b218c0b-0f04-83e9-bea6-14fc51f00f86 | `3cce7d851571662468ecbd1d5d0ee39b8b756ed3f75894e4b2dda7d421ef3ba5` | reprovado |
| Gemini | Gemini (Google), 15/12/2026 | https://gemini.google.com/share/d/1X2wWctl3GuEsFe8ilAIP6N3xJTqVENQ8 | `bbb7c67dc3aab994364dd0bd4c6949cd88d97df3bfe7b917fcdded9030b27c38` | reprovado |
| Sabiá | Sabiá (Maritaca AI), 15/12/2026 | https://chat.maritaca.ai/shared/m4CZ503BUfC2DoLY | `97639fedcb7d0d4bfaebf385de325ad42f92ce199dba1b3a43a934f5f4d4f308` | reprovado |

Decisão pela regra acima: o branch não entra (ver "Rodada 2: reprovada", no fim).

Links dos anexos no commit auditado (baixar e anexar o arquivo; não colar o link):

- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/analises/PAP-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/analises/LTS-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/AMEACAS.md
- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/AUDITAR.md
- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/PROTOCOLO.md

## Rodada 2: reprovada (registrada em 15/12/2026, ~16h50 em Brasília, no branch `proposta/desvio-v2`)

Textos colados pelo autor em 15/12/2026, sobre o commit `0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76` do branch
`proposta/desvio-v2`, pelo pedido fixo acima. **Os três auditores da regra (GPT, Gemini, Sabiá) reprovam.** O Grok (xAI)
também recebeu o pedido, fora da regra fixada: é **opinião extra e não decide**. A atribuição de cada texto e os links
são os informados pelo autor ao colar.

| Auditor | Link da conversa | Veredito | Contagem | SHA-256 do arquivo como recebido | SHA-256 do texto abaixo |
|---|---|---|---|---|---|
| GPT (OpenAI) | https://chatgpt.com/share/6b218c0b-0f04-83e9-bea6-14fc51f00f86 | reprovado | 16 bloqueantes (B1–B16); 10 ressalvas (R1–R10); 15 ataques novos | `3cce7d851571662468ecbd1d5d0ee39b8b756ed3f75894e4b2dda7d421ef3ba5` | `816814309e05484e63165ccd8a450813efa7c10885af9c67da3e913bea06aca6` |
| Gemini (Google) | https://gemini.google.com/share/d/1X2wWctl3GuEsFe8ilAIP6N3xJTqVENQ8 | reprovado | 7 bloqueantes; 5 ressalvas; 3 ataques novos | `bbb7c67dc3aab994364dd0bd4c6949cd88d97df3bfe7b917fcdded9030b27c38` | `4225e8c45d59379da37a510056cda25a241890e0fc807cb389ac78175ed562b5` |
| Sabiá (Maritaca AI) | https://chat.maritaca.ai/shared/m4CZ503BUfC2DoLY | reprovado | 3 bloqueantes; 11 ressalvas; 3 ataques novos | `97639fedcb7d0d4bfaebf385de325ad42f92ce199dba1b3a43a934f5f4d4f308` | `7b8ae78fe9a24126b5550329257576dddcd7e9e6fe89389880c2d0cd9dcd9153` |
| Grok (xAI), extra, não decide | https://grok.com/share/bGVnYWN5LWNvcHk_1c70fde6-6586-412a-8be4-cf146cd702e6 | aprovado com ressalvas | nenhum bloqueante; 3 ressalvas; nenhum ataque novo | — (colado no corpo da mensagem, não como arquivo) | `31035fb2d4e5030f063f1611106c9a6f2c829aebde6a5c60d8f2fe457220b37d` |

Os dois hashes: o "arquivo como recebido" é o anexo que o autor colou no chat (UTF-8, quebras de linha CRLF, sem quebra
final); o "texto abaixo" é o mesmo texto com as quebras trocadas por LF e sem quebra final, que é exatamente o que está
entre as linhas `~~~~` abaixo (as linhas `~~~~` não fazem parte dele). Nenhum outro caractere foi tocado. O texto do Sabiá
começa com quatro linhas em que o modelo narra a própria leitura dos anexos, antes de "BLOQUEANTES"; ficam, porque o
registro é do texto inteiro como devolvido.

Conferência pelos links: **não feita** neste registro (só registro, tempo fixado de 30 min). Fica pendente, como na
rodada 1: abrir cada link e comparar a resposta com o texto abaixo. (Feita depois: ver "Conferência pelo navegador",
logo abaixo.)

**Conferência pelo navegador (acréscimo de 15/12/2026, ~19h40; Claude, no navegador do app do autor).** Cada link foi
aberto e a resposta do modelo foi tirada da página (o menor bloco que contém a resposta inteira). Nos dois lados
(página e texto registrado) aplicou-se a mesma normalização: tiram-se espaços e quebras de linha, `*` e crases. Só do
texto registrado tiram-se ainda as marcas de markdown que a página não mostra como texto: `#` de título, marcadores de
lista no começo da linha (`-`, `•`, `*`, `1.`/`1)`), barras e linhas separadoras de tabela, linhas de cerca de código e os
delimitadores de fórmula `\(` `\)` `\[` `\]` `$`. Só da página: as fórmulas renderizadas são trocadas pela fonte TeX
que a própria página guarda, e saem os botões e o rótulo `lean` do bloco de código. Nenhum outro caractere é tocado.

| Auditor | Resultado | Caracteres normalizados | SHA-256 do texto normalizado (página = registro) |
|---|---|---|---|
| GPT | **abre e bate** | 27.061 | `806519c236bec44f1f9b18858a526b12b097576971e0e9d5d14d3d37006f676a` |
| Gemini | **não abre**: o link redireciona para `https://gemini.google.com/app` ("Olá, eu sou o Gemini"), sem a conversa. Não conferido; o mesmo limite da rodada 1 (link de conta institucional). | — | — |
| Sabiá | **abre e bate a partir de "Auditei os trechos pedidos"**. As quatro primeiras linhas do texto registrado (o modelo narrando a leitura dos anexos) não aparecem na página compartilhada; o resto é idêntico | 10.318 | `44bc8ed6ff69d3556a6416905ed4edcdcb93174eb70dfa89b62900c9a6de664c` |
| Grok (extra) | **abre e bate** | 960 | `54ba78bff921d43cd590b0c97c23364c7431f7fe429106b375e520aa15959545` |

O texto registrado não mudou. O do Gemini continua conferido só pela cópia que o autor tirou da conversa. Limite: o
navegador usado é o do autor, e a conferência foi feita por Claude; ninguém de fora abriu os links ainda.

**Decisão pela regra acima.** Algum reprova → o branch `proposta/desvio-v2` **não entra na main** e fica como histórico;
os kits da PAP-01 e da LTS-01 seguem sem divulgação; nenhum voto foi pedido. Pelo **limite fixado pelo autor (no máximo
duas rodadas de auditoria para este desvio)**, não há rodada 3: a **votação com veredito** (FIEL × NÃO FIEL, D7/D4) é
**abandonada para a PAP-01 e a LTS-01**. Nada mais das regras muda por este registro. O que se fará com os dois estudos
é decidido à parte: a direção discutida depois, "leituras abertas + registro de divergências", está registrada como
debate (proposta, não regra) em `analises/DEBATE-2026-12-15-gpt.md`. Os ataques novos apontados pelos auditores entram
no `AMEACAS.md`, no acréscimo datado de 15/12/2026.

### GPT — texto integral

~~~~text
BLOQUEANTES

**B1 — O registro de hashes não é publicamente reconferível como especificado (R03, R05, R09).**

**Trecho exato — D7/D4 (h.3):** “linha do formulário em JSON canônico + SHA-256 da página salva + um sal aleatório de 32 bytes gerado no recebimento, revelado no fechamento”.

**Trecho exato — (h.4):** “nome e link só com consentimento (senão, ocultados, ficando o hash), e-mail nunca”.

**Falha:** a linha original contém, pelo menos, o e-mail verificado. Quem recebe a versão pública sem esse campo não consegue recalcular o compromisso publicado durante a janela. Se a linha comprometida já for anonimizada, falta especificar essa transformação. R pode apresentar uma linha pública diferente da recebida sem que terceiros consigam demonstrar a divergência pelo procedimento escrito.

Além disso, o sal secreto até o fechamento impede o próprio leitor de verificar, durante a janela, se sua entrega entrou no registro. Um commit com Actions também não garante sozinho que uma versão anterior do registro permanecerá acessível.

**Correção:** definir um registro público canônico, anonimizado antes do cálculo, com esquema, codificação, ordenação, tratamento de ausências e algoritmo de serialização fixados. Comprometer exatamente os bytes que serão publicados. Fornecer ao leitor um identificador e o compromisso de sua entrega no recebimento. Encadear as atualizações e preservar os compromissos anteriores fora do controle exclusivo de R. Reclassificar R03 como mitigado enquanto isso não existir.

**B2 — O recibo não autentica a evidência decisiva da conversa (R01, R02, R06, R09).**

**Trecho exato — D7/D4 (h.2):** “no recebimento, quem registra salva a página do link (HTML) e publica depois o SHA-256 dela”.

**Trecho exato — (h.5):** “sobre o link como estiver na contestação, se a página não foi salva”.

**Falha:** R recebe três votos FIEL, um deles na única segunda plataforma, e um NÃO FIEL. Deixa de salvar justamente a página daquela segunda plataforma. Quando o leitor contesta, o compartilhamento desapareceu. Mesmo com recibo autêntico, o voto não satisfaz (f). Um resultado FIEL de 3–1 vira inconclusivo.

Há ainda o caminho inverso. R pode salvar uma página incompleta, selecionar uma versão posterior ou alterar a cópia antes de calcular seu hash. O recibo atesta o que foi entregue pelo formulário, mas não necessariamente o conteúdo da página naquele instante. Se existir uma cópia salva adulterada, a regra sequer manda substituí-la por outra evidência.

**Correção:** receber também uma representação congelada da conversa, vinculada à entrega e guardada pelo leitor, com compromisso incluído no recibo. Automatizar a captura, registrar instante, URL final, conteúdo efetivamente exibido e falhas de captura. Fixar precedência entre evidências divergentes. Sem isso, declarar expressamente a confiança em R para a integridade e tempestividade da captura. R01, R02, R06 e R09 não estão fechados.

**B3 — A contestação aceita uma prova insuficientemente especificada (CE01, R01, R02).**

**Trecho exato — D7/D4 (h.5):** “e-mail original com assinatura DKIM válida do Google e horário dentro da janela → **a entrega entra**”.

**Falha:** um recibo autêntico de outro formulário, com as mesmas perguntas, pode satisfazer os dois requisitos escritos. A assinatura do remetente não identifica, por si só, o formulário oficial do estudo. Também não se exige vinculação inequívoca entre destinatário, conta verificada, item, conteúdo integral e identificador da resposta.

Outra divergência ocorre na borda. Uma resposta enviada às 23:59:59 UTC pode gerar e-mail depois da meia-noite. Pelo item (b), conta. Se o horário usado em (h) for o do e-mail, perde a contestação.

Falta igualmente uma regra para contestar erro de classificação, duplicata ou transcrição de uma entrega já publicada. O texto resolve apenas sua entrada.

**Correção:** testar o recibo real antes de abrir. Fixar os campos autenticados necessários, a identificação inequívoca do formulário oficial, a conta, o identificador da resposta, os dados entregues e o carimbo de submissão. Se o recibo real não contiver esses elementos autenticados, reduzir a garantia ou implementar um recibo complementar verificável. Definir reapuração integral, deduplicação das contestações, canal, termo inicial e fim exclusivo dos sete dias, além da decisão sobre divergências.

**B4 — A publicação integral contradiz a proteção prometida aos participantes (R11, CE05).**

**Trecho exato — D7/D4 (h.4):** “publica-se tudo — válidas e inválidas, com o motivo, as transcrições, os sais e as páginas salvas”.

**Trecho exato — (g):** “publica-se o SHA-256 dele com um sal do manifesto”.

**Falha:** ocultar as colunas nome e link não remove esses dados do HTML, dos metadados, das declarações ou do texto da conversa. Uma entrega inválida pode inclusive conter dados de terceiros. Um crítico pode ainda testar endereços conhecidos contra o hash de e-mail, pois o sal é público.

Há um conflito adicional com a publicação de cada contestação. O e-mail original usado para verificar a assinatura pode revelar precisamente os dados que se promete nunca publicar.

**Correção:** separar arquivos brutos privados de evidências públicas sanitizadas, estabelecer uma transformação determinística, comprometer ambas as versões e especificar quais verificações públicas continuam possíveis. Usar pseudônimo não reversível por simples teste de endereços conhecidos, por exemplo mediante chave secreta custodiada, declarando a confiança residual na deduplicação. Publicar a decisão da contestação sem publicar o e-mail bruto. Definir retenção e descarte. R11 e CE05 estão abertos.

**B5 — FIEL, COM RESSALVAS não tem regra de validação própria (R05, IA02).**

**Trecho exato — D7/D4 (c):** “Lado FIEL = FIEL e FIEL, COM RESSALVAS”.

**Trecho exato — D4 (e):** “FIEL = VALE, VALE; MAIS FRACO = VALE, FALHA; MAIS FORTE = FALHA, VALE; OUTRO PROBLEMA = FALHA, FALHA”.

**Falha:** a quinta categoria existe na decisão e desaparece na tabela obrigatória de coerência. Com dois FIEL, um FIEL COM RESSALVAS e um NÃO FIEL, aceitar a terceira resposta decide FIEL. Rejeitá-la deixa 2–1. A lacuna atinge somente um lado.

Além disso, AUDITAR exige literalmente VALE/FALHA, enquanto a PAP usa HOLDS/FAILS. Não há gramática fechada para respostas duplicadas, contraditórias, traduções, identificação de palavras inteiras ou nomes que também sejam termos do original.

**Correção:** incluir expressamente FIEL COM RESSALVAS no mesmo par de FIEL. Fixar gramática por língua, uma ocorrência de cada campo, tratamento de contradições e comparação por tokens no argumento de cada linha. Exigir listas não vazias para cada kit e testes positivos e negativos para todas as categorias. Declarar explicitamente substituídas as antigas exigências distintas de correspondência termo a termo e ponto exato.

**B6 — A regra do vácuo força uma implicação estrutural que pode não existir (IA03).**

**Trecho exato — D7 (e):** “quando só o consequente é vazio, a direção vale normalmente. Daí: só o Lean vazio → MAIS FRACO; só o enunciado clássico vazio → MAIS FORTE; os dois → OUTRO PROBLEMA”.

**Falha:** há duas leituras incompatíveis. Se “vale normalmente” significa avaliar estruturalmente a direção restante, a conclusão automática não decorre da regra. Se significa aprová-la automaticamente, a definição estrutural foi modificada.

Exemplo:

- Original — para todo natural \(n\), \(P(n)\).
- Lean — para todo natural \(n\), se \(n<0\), então \(Q(n)\), com \(Q\) sem relação estrutural com \(P\).

A direção original ⇒ Lean pode ser obtida dispensando inteiramente o original, pela impossibilidade da hipótese interna do Lean. Não há correspondência entre as conclusões. Um leitor que registre LEAN e FALHA/FALHA por mudança simultânea de objeto ou conclusão será invalidado.

O exemplo antigo de acrescentar uma hipótese impossível ao **mesmo** enunciado não resolve esse caso mais geral.

**Correção:** separar vacuidade da correspondência estrutural. Declarar que antecedente vazio impede usar aquela direção como evidência e que a direção restante ainda exige correspondência estrutural independente da impossibilidade. Admitir OUTRO PROBLEMA quando essa correspondência faltar. Alternativamente, assumir explicitamente a classificação automática como nova convenção operacional e retirar da tabela a afirmação de que as definições não mudaram.

**B7 — A normalização admite alterações semanticamente relevantes (IA04).**

**Trecho exato — D7/D4 (f):** “espaços e quebras de linha (sequências viram um espaço)”.

**Falha:** em Lean, uma quebra de linha pode terminar um comentário. Os dois textos abaixo se tornam iguais pela normalização anunciada.

```lean
-- hipótese auxiliar
∀ n : ℕ, P n
```

```lean
-- hipótese auxiliar ∀ n : ℕ, P n
```

No segundo, o enunciado está comentado. A indentação também pode ter função sintática. Aspas e caracteres de markdown podem fazer parte de código ou notação matemática. Mesmo a alternativa de aceitar o markdown renderizado do próprio kit precisa distinguir os trechos de código da prosa.

A conferência fecha a inclusão literal de muitas instruções extras, mas não demonstra identidade semântica do conteúdo entregue.

**Correção:** separar prosa e blocos formais. Preservar quebras, indentação, aspas e símbolos no código. Admitir apenas transformações de apresentação enumeradas e testadas sobre o kit de referência, sem remover delimitadores arbitrariamente da mensagem recebida. Exigir transcrição que preserve essas distinções ou invalidar a plataforma para aquele kit. Reclassificar IA04.

**B8 — A reentrada não comprova falha técnica nem ausência de leitura anterior (MC03, MC04).**

**Trecho exato — D7/D4 (g):** “colado oculto (f) ou `SOURCE PDF MISSING` na resposta — **e** o link da primeira não mostra o Texto 2 (a pessoa não viu a etapa 2)”.

**Falha:** um leitor pode deliberadamente não anexar o PDF, começar por uma plataforma que oculte o colado ou entregar uma conversa interrompida depois de observar uma resposta desfavorável. Pode ter visto a etapa 2 em outra conversa. A evidência descrita não exclui nenhuma dessas possibilidades.

Também não se define se a primeira tentativa pode conter simultaneamente um veredito decisivo e a marca de erro, nem se outra causa de invalidade impede a reentrada.

O ataque principal continua ainda mais simples. Gerar várias conversas e entregar apenas a preferida não custa nenhuma reentrada. A restrição por conta não mitiga essa seleção anterior à entrega.

**Correção:** retirar a inferência “a pessoa não viu a etapa 2”. Definir reentrada somente diante de erro em campo próprio, ausência de qualquer voto decisivo, ausência de outras causas impeditivas e limite de duas tentativas registradas. Se a intenção for realmente impedir escolha posterior à leitura, exigir compromisso de participação anterior à geração do voto e reconhecer o que continua inobservável. MC03 é mitigado, no máximo. MC04 permanece aberto como limitação.

**B9 — Uma pessoa pode inutilizar a entrega legítima de outra (MC02, CE03, R04).**

**Trecho exato — D7/D4 (g):** “A mesma conversa (mesmo link ou mesma transcrição) entregue duas vezes, por qualquer pessoa, vale só na primeira”.

**Trecho exato:** “Denúncia de duplicata feita por terceiro só muda algo com evidência que qualquer um possa conferir”.

**Falha:** um terceiro que obtenha o link antes da submissão legítima pode entregá-lo primeiro com uma declaração que o invalide. A leitura legítima posterior passa a ser duplicata da conversa. A regra não diz se uma entrega inválida consome a conversa para terceiros.

Também não define se duas respostas genuínas e textualmente idênticas constituem duplicata, como tratar URLs equivalentes, qual o desempate de carimbos iguais ou quais provas autorizam atribuir duas contas à mesma pessoa. Uma denúncia com evidência pública de semelhança não prova identidade.

Em particular, a ordem de chegada ainda decide admissibilidade. R04 só está fechado para a agregação de votos já admitidos.

**Correção:** distinguir duplicata de conta, reutilização de conversa e denúncia. Vincular a conversa à entrega por identificador individual previamente emitido. Fixar precedência, desempate por identificador imutável da resposta e tratamento das inválidas. Proibir que mera semelhança textual ou denúncia retire um voto. Restringir alterações a predicados expressamente enumerados e reproduzíveis.

**B10 — O domínio informado não basta para comprovar a plataforma (LC02, MC01, IA01).**

**Trecho exato — D7/D4 (d):** “É o domínio do link entregue, por esta tabela fechada”.

**Falha:** a própria tabela mistura domínios e caminhos, como `g.co/gemini/share` e `x.com/i/grok/share`. Não especifica destino final, formato de compartilhamento, redirecionamentos, identificação da conversa ou vínculo entre serviço e página capturada.

Dois votos ChatGPT e uma entrega com endereço nominal de outro serviço podem satisfazer a diversidade se o verificador considerar somente o endereço inicial, mesmo quando o conteúdo final não comprova uma conversa naquele serviço. Não é necessário presumir que algum serviço específico atualmente aceite esse caminho para constatar que o predicado escrito é insuficiente.

**Correção:** exigir HTTPS, hostname exato extraído por analisador de URL, caminhos oficiais de compartilhamento, cadeia permitida de redirecionamentos, URL final e identificador canônico da conversa. Validar a estrutura da página por serviço e publicar o resultado dessas verificações. Manter a distinção correta entre serviço observado e família declarada.

**B11 — O congelamento permite interferência seletiva na coleta (R07, R08, A01, A02).**

**Trecho exato — D7/D4 (a):** “as entregas feitas com o material diferente são inválidas (‘material fora do manifesto’), o incidente é publicado e a janela não é prorrogada nem anulada”.

**Falha:** R conhece o placar. Pode servir uma versão divergente a determinados leitores ou alterar temporariamente instruções que não aparecem no colado. Um voto contrário esperado é invalidado ou deixa de chegar. A publicação do incidente não restaura a oportunidade perdida. Mudanças em configurações do formulário podem impedir submissões sem gerar nenhuma entrega auditável.

O manifesto enumera as perguntas exportadas, mas não congela expressamente o identificador e a configuração integral do formulário, a política de edição de respostas, as ramificações, os componentes de geração e distribuição e o plano de recrutamento. `gerar_site.py`, citado em AUDITAR, não aparece entre os três scripts enumerados no desvio.

AMEACAS afirma que “recrutamento não pode mudar depois da abertura”. Falta a regra correspondente em (a)–(k). A pode recrutar seletivamente conhecendo um 3–1 e transformar o resultado em 3–2.

**Correção:** congelar todos esses componentes, inclusive canais, calendário e critérios de convite. Distribuir pacotes verificáveis por endereço imutável. Registrar incidentes com escopo e duração. Fixar previamente que interferência material comprovada compromete o item, com desfecho próprio e sem nova votação oportunista. Declarar a impossibilidade de impedir convites privados e interrupções seletivas por R+A.

**B12 — A LTS permite substituir e conservar o mesmo item ambíguo (A05).**

**Trecho exato — D4 (j.4):** “A regra da seção 5 de substituir uma conjectura que não possa ser identificada de modo único continua”.

**Trecho exato — D4 (j.6):** “Item ambíguo é lido e publicado, e relatado como ambíguo”.

**Falha:** duas conjecturas da mesma entrada permanecem indistinguíveis pela regra de identificação. Pelo primeiro dispositivo entra a reserva. Pelo segundo, o item continua e é lido. Não existe critério para determinar qual conjectura será marcada no kit, nem qual leitura integra a amostra principal.

Na PAP há problema relacionado. A falha (c) precede “fonte ambígua”, mas a regra anterior manda abandonar obras quando as identificações cegas divergem. Falta indicar quando a existência de dois candidatos constitui ambiguidade em vez de esgotamento sem identificação.

**Correção:** estabelecer uma árvore de decisão mutuamente exclusiva para cada estudo. Na LTS, preservar a substituição objetiva e relatar o original ambíguo separadamente, sem voto principal, ou revogar expressamente a substituição e definir o objeto da leitura. Na PAP, distinguir ausência, multiplicidade irresolúvel e inacessibilidade, incluindo sua relação com a reserva. Fazer isso antes da classificação conjunta.

**B13 — A revisão favorável pode ser escolhida depois de sucessivas reprovações (A08).**

**Trecho exato — D7/D4 (j.3):** “parecer **favorável** de ao menos uma família não Claude” e “todas as tentativas de parecer são registradas, inclusive as desfavoráveis”.

**Falha:** A recebe dois pareceres desfavoráveis sobre a mesma classificação e solicita uma terceira avaliação até conseguir aprovação. Publica todos e satisfaz literalmente a regra. A exigência de unanimidade do PROTOCOLO incide na auditoria do desvio, não nessas revisões particulares da aplicação da regra da fonte.

Isso pode determinar se um item será votado, substituído ou classificado como ambíguo.

**Correção:** fixar previamente família, pedido, material, número de tentativas e regra de desempate. Uma reprovação deve impedir a aprovação da mesma versão até correção documentada e nova avaliação conforme procedimento fixo. Registrar todas as versões e decisões. A08 está mitigado pela publicidade, não fechado.

**B14 — As âncoras não têm consequência de validade definida (IA05, R05).**

**Trecho exato — D7 (j.5):** “a IA copia as **20 primeiras palavras** a partir dali”.

**Trecho exato:** “as âncoras mostram que a IA leu aquelas páginas”.

**Falha:** em A3 ou A6, uma resposta pode apresentar voto, as três linhas exigidas e nenhuma âncora correta. A lista fechada de invalidades em AUDITAR não inclui âncora ausente, incorreta ou incompleta. R pode aceitar a entrega pela lista ou rejeitá-la pela obrigação de (j.5).

Ademais, reproduzir três trechos não demonstra leitura das páginas. Os trechos podem ter sido obtidos separadamente ou incorporados a outro PDF. As posições e hashes publicados permitem conferir previamente as respostas.

**Correção:** especificar o número obrigatório de acertos, tokenização, hifenização, pontuação, tratamento de OCR e consequências de cada falha. Incluir o predicado na lista de validade. Exigir, quando verificável, hash do anexo efetivamente entregue. Limitar a conclusão das âncoras à reprodução correta dos trechos.

**B15 — A lista de validade mecânica contradiz a própria regra de mensagens e deixa decisões humanas abertas (R05, IA07).**

**Trecho exato — D4, tabela “Muda”:** “uma mensagem da pessoa antes do Texto 2”.

**Trecho exato — D4 (f):** “antes do Texto 2 há **exatamente** duas mensagens da pessoa, o Texto 1 e o Texto 1b”.

**Trecho exato — AUDITAR, seção da janela:** “mensagem da pessoa antes do Texto 2 (na LTS-01, fora da ordem Texto 1, 1b, 2)”.

**Falha:** aplicada literalmente à PAP, a última redação invalida até o Texto 1 obrigatório. Na LTS, tabela e dispositivo divergem. O item (f) detalhado fecha corretamente mensagens intermediárias visíveis da pessoa, mas o conjunto não determina uma única implementação.

Também permanecem indefinidos o tratamento de declarações contraditórias, o caso de leitor com auditoria anterior que declara não ter contexto, a fonte prevalente entre formulário e conversa e a comprovação de que uma conta é operada pelo autor. A nota suspende partes do item 5, enquanto a seção nova continua remetendo à sua tabela.

**Correção:** publicar uma única matriz normativa de admissibilidade, com sequências completas de mensagens por estudo, origem de cada declaração, combinações contraditórias, campos ausentes e motivos em ordem fixa. Distinguir verificações automáticas de declarações não verificáveis. Atualizar simultaneamente as duas tabelas e AUDITAR.

**B16 — A anterioridade está declarada com evidência insuficiente (A07).**

**Trecho exato — D7/D4:** “antes de qualquer leitura ou voto”.

**Trecho exato:** “A planilha do formulário não pode ser vista daqui: o autor confirmou na conversa da proposta reprovada (15/12/2026, ~9h30) que ela não tinha resposta da PAP-01 nem da LTS-01”.

**Falha:** o registro é declarado às 15h00. A confirmação disponível é aproximadamente cinco horas e meia anterior. Ausência de leitura registrada no repositório não demonstra ausência de resposta recebida pelo formulário. Não divulgar novos kits tampouco demonstra que ninguém tinha acesso a material anterior.

Os cinco anexos não permitem concluir que houve voto anterior. Tampouco permitem certificar que não houve. A declaração de ausência de qualquer leitura também precisa excluir explicitamente os ensaios do autor já reconhecidos em AMEACAS.

**Correção:** antes da vigência, registrar exportação datada das respostas pertinentes, identificador do formulário, contagens, compromisso dos registros e confirmação contemporânea da situação no Forms e na planilha. Distinguir ensaios, leituras de auditoria de kit, entregas recebidas e votos admitidos. Se a anterioridade histórica não puder ser demonstrada, qualificá-la como declaração do autor, sem apresentar A07 como fechado.

RESSALVAS

**R1 — A decisão binária está correta e é simétrica.** Os cinco exemplos dos dois desvios estão certos. A condição \(4s\geq3N\) equivale a \(s\geq3t\), sendo \(t\) o número de votos contrários. Não há arredondamento nem possibilidade de dois vencedores. A ordem dos motivos de inconclusão é coerente. O subtipo descritivo não divide o lado NÃO FIEL.

A tabela merece, contudo, ser ampliada.

| FIEL | NÃO FIEL | Resultado, cumprida a diversidade |
|---:|---:|---|
| 2 | 0 | Inconclusivo, poucos votos |
| 2 | 1 | Inconclusivo, sem supermaioria |
| 3 | 0 | FIEL |
| 3 | 1 | FIEL |
| 3 | 2 | Inconclusivo |
| 4 | 1 | FIEL |
| 4 | 2 | Inconclusivo |
| 5 | 2 | Inconclusivo |
| 6 | 2 | FIEL |
| 6 | 3 | Inconclusivo |

Acrescentar que um único voto contrário adicional derruba qualquer decisão exatamente em 3/4, inclusive 3–1 e 6–2. Dois votos bloqueiam até cinco concordantes. Três votos unânimes de uma plataforma continuam inconclusivos. Para \(s\) concordantes e nenhum contrário, são necessários \(\lfloor s/3\rfloor+1\) contrários para impedir aquela supermaioria. A regra vale igualmente invertendo os lados.

**R2 — Bordas temporais.** O intervalo UTC semiaberto, o relógio de submissão, a duração e a ausência de prorrogação estão bem definidos em princípio. Retirar “o último instante aceito é D + 29, 23:59:59 UTC”, pois pode haver frações de segundo. Usar exclusivamente a desigualdade temporal. Fixar a origem e a precisão do carimbo.

Se o encerramento deve ocorrer até 00:00 UTC de 30/06/2027 e 31/03/2027, respectivamente, o último dia de votação não é o dia que a tabela diz preservar. Publicar datas e instantes completos, esclarecendo se se pretende admitir votos durante esses dias.

**R3 — Fechamento, registro e indisponibilidade.** Uma entrega nos minutos finais tem prazo de registro de até 72 horas, embora a publicação integral deva ocorrer no fechamento. Fazer prevalecer o fechamento para o registro das últimas entregas e iniciar os sete dias somente após publicação integral verificável. Distinguir indisponibilidade externa de interferência controlada pelo responsável.

**R4 — Justificativa mínima.** Exigir dois tokens presentes numa lista é simétrico depois de corrigido B5, mas permite justificativas vazias de conteúdo, como repetir o mesmo nome e termo nas duas linhas. Isso é aceitável somente como teste de forma. IA02 continua uma limitação substancial. Fixar também o vocabulário antes da leitura para evitar listas excepcionalmente restritivas em certos itens.

**R5 — Precedência da PAP.** A ordem declaração inexistente → axioma extra → identificação → ambiguidade → acesso melhora efetivamente a classificação. Em particular, a existência de um axioma extra não pode ser rebaixada a problema de acesso pela ordem escrita. Preservar a qualificação anterior “na linha indicada” ou declarar sua alteração. Prever também falha de execução de `#print axioms`, distinta de ausência de axioma extra.

**R6 — Contraexemplos posteriores.** É coerente preservar o resultado histórico e publicar uma refutação matemática ao lado. Falta definir o tratamento de contraexemplos encontrados entre manifesto e resultado definitivo, o canal de recebimento, o prazo de publicação e a distinção entre argumento recebido e demonstração verificada. A mesma lacuna vale para ambiguidades encontradas durante a janela.

**R7 — Relatório.** Suspender a taxa populacional e os intervalos é coerente com a promessa restrita. Na LTS, suspender a seção 9 inteira também alcança a exigência anterior de relatar “já resolvido antes” e “trivial”, inclusive os “não sei”. Reintroduzir explicitamente esses resultados descritivos em (k). Na PAP, separar itens originais e substitutos e distinguir item ambíguo lido de item com decisão binária principal.

**R8 — Consistência documental.** A regra detalhada da LTS adapta corretamente a ordem 1, 1b, 2. A menção a PDF em D4 (f) e a `SOURCE PDF MISSING` em D4 (g) deve ser retirada ou declarada inaplicável. A referência à revisão “no próprio item 6” deve apontar inequivocamente para (j.3) e (j.6). A suspensão da pergunta sobre memória também representa mudança de admissibilidade, apesar da linha “Não muda” sobre regras de cegueira.

**R9 — Promessa pública.** A frase é idêntica nos desvios, em AMEACAS e no PROTOCOLO. Sua primeira parte ainda excede o demonstrado, pelos bloqueantes de custódia e validade. Até corrigi-los, restringir a promessa à recomputação da agregação a partir das classificações publicadas e declarar separadamente a confiança na preparação dessas classificações. README, site, scripts, manifesto, formulário, respostas e pareceres efetivos não foram fornecidos, portanto sua conformidade operacional não pôde ser verificada.

**R10 — Conferência completa de AMEACAS.md.** A coluna “fechado por” deve obedecer à própria definição de verificabilidade por qualquer pessoa com os dados publicados. A classificação resultante é a seguinte.

| Ataques | Avaliação independente |
|---|---|
| R01, R02 | Mitigados parcialmente. O recibo não garante recuperação de voto utilizável. |
| R03 | Mitigado. Um carimbo externo não assegura preservação integral do histórico. |
| R04 | Fechado para ordem de agregação. Aberto para captura, duplicatas e reentrada. |
| R05 | Aberto. A admissibilidade ainda contém lacunas e contradições. |
| R06, R09 | Mitigados. A captura inicial permanece sob controle de R. |
| R07 | Limitação real. A mitigação por congelamento do recrutamento não está implementada no texto. |
| R08 | Mitigado quanto à comparação posterior. Aberto para interferência seletiva. |
| R10 | Mitigado contra nomes livres. Contas fabricadas continuam possíveis. |
| R11 | Aberto. HTML, conversa, recibos e hashes permitem exposição. |
| A01 | Aberto para recrutamento privado dirigido. A janela fixa limita somente sua duração. |
| A02 | Mesma avaliação de R08. |
| A03 | Fechado normativamente para uma segunda votação do mesmo item. |
| A04 | Mitigado. Material congelado pode conter pistas desde sua criação. |
| A05 | Parcialmente fechado no tempo. Classificação e substituição ainda ambíguas. |
| A06 | Fechado para a precedência entre axioma extra constatado e inacessibilidade. Exige evidência dos testes. |
| A07 | Anterioridade declarada, sem comprovação suficiente. |
| A08 | Mitigado nas revisões particulares. A unanimidade vale para a auditoria do desvio. |
| A09 | Mitigado pela identificação da fonte e limitação do relatório. |
| A10 | Fechado como regra de relatório. |
| LC01 | Fechado pela janela fixa e ausência de fechamento antecipado. |
| LC02 | Mitigação fraca. Quem já coordena duas plataformas cumpre o requisito. |
| LC03 | Aberto por construção. A tabela informa a vulnerabilidade, sem mitigá-la. |
| LC04 | Parcialmente mitigado contra divulgação pelo projeto. Aberto entre participantes com acesso ao Texto 2. |
| LC05 | Fechado pela agregação binária. |
| MC01 | Mitigado pelo custo de contas e serviços. Decisão individual continua possível. |
| MC02 | Parcialmente mitigado. Persistem equivalência de links e apropriação da conversa alheia. |
| MC03 | Aberto para falha produzida deliberadamente. |
| MC04 | Aberto. Limitar submissões não restringe tentativas privadas. |
| MC05 | Fechado para a mesma conta verificável, condicionado à deduplicação correta. |
| IA01 | Mitigação limitada à diversidade de serviços. |
| IA02 | Mitigado apenas quanto à ausência de forma mínima. |
| IA03 | Aberto pela classificação automática do consequente vazio. |
| IA04 | Parcialmente mitigado. Alterações estruturais por normalização permanecem possíveis. |
| IA05 | Mitigação parcial na PAP. Inaplicável à LTS atual. |
| IA06 | Limitação declarada. Instrução e declaração têm efeito dissuasório, sem verificação independente. |
| IA07 | Fechado para ocultação identificável, se a captura for íntegra. |
| CE01 | Aberto para recibo autêntico sem vínculo demonstrado ao formulário oficial. |
| CE02 | Mitigado, não fechado. Invalidar respostas não impede sobrecarga de captura e conferência. |
| CE03 | Aberto pela ausência de predicado fechado para denúncias. |
| CE04 | Mitigado. O registro oculta o item diretamente, mas permite inferência por horários e informações auxiliares. |
| CE05 | Aberto, assim como R11. |
| CE06 | Fechado quanto à reversão do resultado histórico. |

A seção final dos desvios também omite limitações já presentes na própria matriz, especialmente R06 e R10, e afirma que todos os ataques se aplicam aos dois estudos, embora A06 e IA05 sejam específicos da PAP. Corrigir a matriz e as duas respostas, individualizando a aplicabilidade.

ATAQUES NOVOS PARA O AMEACAS.md

| Atacante | Ataque | Tratamento sugerido |
|---|---|---|
| R+A+LC | Informar placar privado e mobilizar exatamente os votos necessários para decidir ou bloquear. | Congelar e publicar o plano de recrutamento. Declarar coordenação privada residual. |
| R | Fornecer versões diferentes do material a grupos distintos ou interromper seletivamente o formulário. | Distribuição imutável, verificação pelo leitor e desfecho predefinido para incidente material. |
| R | Comprometer dados brutos e publicar uma versão anonimizada que ninguém consegue relacionar ao compromisso. | Compromisso separado e reproduzível do registro público canônico. |
| R | Capturar uma versão incompleta da página antes de calcular seu hash. | Evidência simultânea guardada pelo leitor, captura automática e regra de divergência. |
| CE | Apresentar recibo genuíno de formulário diferente ou reutilizar um recibo em múltiplas contestações. | Vínculo autenticado ao formulário e à resposta, processamento idempotente. |
| CE ou LC | Apropriar-se do link de outro leitor e consumi-lo em tentativa anterior inválida. | Identificador individual vinculado à conversa e regra explícita de precedência. |
| MC ou LC | Entregar respostas genuínas idênticas de propósito para provocar exclusão por coincidência textual. | Separar identidade da conversa de igualdade textual. |
| Leitor ou IA | Explorar mudança de quebra de linha, comentário ou indentação para alterar o Lean preservando o texto normalizado. | Comparação que preserve a estrutura dos blocos formais. |
| Leitor | Consultar antecipadamente o Texto 2 disponível no próprio material, sem depender de outro leitor. | Separar distribuição das etapas quando praticável e declarar a exposição antecipada possível. |
| Leitor ou IA | Reproduzir somente os trechos das âncoras em PDF diferente ou com material adicional. | Verificar o anexo efetivo quando possível e limitar a inferência permitida pelas âncoras. |
| A | Solicitar pareceres sucessivos sobre a mesma versão até obter aprovação. | Fixar avaliadores, tentativas, condição de reapresentação e resolução de divergências. |
| CE | Reidentificar leitores por endereços conhecidos, metadados de HTML, combinações de horários e texto livre. | Minimização, sanitização, pseudônimos resistentes a testes públicos e controle de divulgação. |
| CE ou MC | Sobrecarregar a captura e a contestação com muitas entregas inválidas perto do fechamento. | Captura automatizada, processamento por fila e registro de falhas sem perda silenciosa de respostas. |
| Serviço externo | Alterar o compartilhamento, a apresentação do texto ou a disponibilidade depois da entrega. | Arquivo autossuficiente da evidência recebida, ensaio por plataforma e política de falha predefinida. |
| R ou leitor | Explorar carimbos iguais, edições de respostas ou divergências entre o horário do formulário e o do recibo. | Desabilitar edição, fixar carimbo de submissão, precisão e desempate determinístico. |

VEREDITO: reprovado
~~~~

### Gemini — texto integral

~~~~text
BLOQUEANTES

1. **Regra de vácuo em `(e)` força veredito matematicamente falso em enunciados idênticos vazios e invalida votos legítimos em `OUTRO PROBLEMA**`
* **Trecho exato do desvio (PAP-01 D7 (e) e LTS-01 D4 (e)):**
> "Uma direção A ⇒ B é anulada (conta como FALHA) só quando o **antecedente** A é vazio (hipóteses que nunca se satisfazem); quando só o consequente é vazio, a direção vale normalmente. Daí: só o Lean vazio → MAIS FRACO; só a conjectura vazio → MAIS FORTE; os dois → OUTRO PROBLEMA. A linha de vácuo tem de bater com isso (LEAN → MAIS FRACO; CONJECTURA → MAIS FORTE; BOTH/AMBOS → OUTRO PROBLEMA; NONE/NENHUM → qualquer)."


* **Caminho concreto de falha:**
* *(a) Falso `OUTRO PROBLEMA` quando ambos os lados são vazios e idênticos:* Se o enunciado original tiver hipótese vazia (por exemplo, "para todo primo par $p > 2$, $p = 5$") e o código em Lean o formalizar fielmente (`∀ p, Prime p → Even p → p > 2 → p = 5`), ambos têm antecedente vazio (`VÁCUO: AMBOS`), mas são **matematicamente idênticos (`FIEL`)**. Pela regra escrita, ambos os antecedentes são vazios, logo ambas as direções contam como `FALHA` e a tabela obriga `BOTH/AMBOS → OUTRO PROBLEMA`. Um leitor ou IA que vote `FIEL` com `VÁCUO: AMBOS` tem o voto **invalidado mecanicamente** pelo `scripts/apuracao.py`, e para ter voto válido é obrigado a classificar como `NÃO FIEL (OUTRO PROBLEMA)` uma formalização idêntica ao original.
* *(b) Invalidação mecânica de `OUTRO PROBLEMA` com um lado vazio:* Se apenas o Lean tiver hipótese vazia (`VÁCUO: LEAN`) **e** o enunciado tratar de um problema completamente distinto do original (fazendo falhar também `CONJECTURA ⇒ LEAN`, logo o veredito correto é `OUTRO PROBLEMA`), a exigência `LEAN → MAIS FRACO` **invalida mecanicamente** o voto `OUTRO PROBLEMA` (o mesmo ocorre para `VÁCUO: CONJECTURA`/`CLASSICAL` com `OUTRO PROBLEMA`).


* **Correção proposta:**
Substituir a correspondência rígida em `(e)` por compatibilidade lógica assimétrica:
* `VÁCUO: LEAN` veta apenas `FIEL` e `MAIS FORTE` (aceita `MAIS FRACO` ou `OUTRO PROBLEMA`, conforme a direção `CONJECTURA ⇒ LEAN` valha ou falhe);
* `VÁCUO: CONJECTURA`/`CLASSICAL` veta apenas `FIEL` e `MAIS FRACO` (aceita `MAIS FORTE` ou `OUTRO PROBLEMA`);
* `VÁCUO: AMBOS`/`BOTH` veta `MAIS FRACO` e `MAIS FORTE` (aceita `FIEL`, quando as hipóteses vazias e conclusões equivalem, ou `OUTRO PROBLEMA`, quando diferem);
* `VÁCUO: NENHUM`/`NONE` aceita qualquer veredito.




2. **Exigência mecânica de `termos_original` (palavras de $\ge 4$ letras) torna itens impossíveis de votar e penaliza justificativas traduzidas**
* **Trecho exato do desvio (PAP-01 D7 (e) e LTS-01 D4 (e)):**
> "Cada linha de direção vale se tem VALE ou FALHA, **ao menos um nome do Lean** e **ao menos um termo do original**, das listas publicadas no manifesto para o item (`nomes_lean`: identificadores do enunciado e das definições coladas; `termos_original`: palavras de 4 letras ou mais do enunciado original, sem palavras gramaticais)."


* **Caminho concreto de falha:**
* Na LTS-01 (conjecturas da OEIS), enunciados curtos como `"a(n) is odd for n > 1"` ou `"a(n) = 2*n + 1 for all n >= 0"` não contêm **nenhuma palavra não gramatical de 4 letras ou mais**. A lista `termos_original` no manifesto desse item fica vazia (`[]`), tornando **mecanicamente impossível** qualquer entrega passar no `scripts/apuracao.py`: 100% dos votos da janela para o item são descartados como inválidos.
* Além disso, na LTS-01 o texto da OEIS está em inglês enquanto o kit e o formato de resposta estão em português (e na PAP-01 obras clássicas anteriores a 1980 podem estar em francês ou alemão enquanto o kit é em inglês). Uma IA que traduza o conceito na justificativa sem copiar literalmente uma palavra estrangeira de $\ge 4$ letras tem o voto invalidado mecanicamente.


* **Correção proposta:**
* Incluir em `termos_original` notações/símbolos específicos do enunciado original (como `a(n)`, identificadores matemáticos e constantes) e os equivalentes traduzidos no idioma do kit quando o original estiver em outro idioma;
* Proibir no gerador e no `scripts/validate.py` a abertura de qualquer item cuja lista `nomes_lean` ou `termos_original` no manifesto seja vazia.




3. **Busca na web visível antes do voto (`AUDITAR.md`, item 10) omitida da lista fechada de invalidade de D7/D4**
* **Trecho exato do desvio (PAP-01 D7 e LTS-01 D4, "Validade", e `AMEACAS.md` IA06):**
* D7/D4:
> "**Validade (mecânica; `scripts/conferir_colado.py` e `scripts/apuracao.py`).** Inválida, com o motivo fixo: fora da janela; material fora do manifesto; plataforma fora da lista (...); operada pelo autor; não cega pela tabela do item 5 (combinação fora da tabela = não cega, sem pergunta); colado oculto, anexo a mais, primeira mensagem diferente do kit (...), mensagem da pessoa antes do Texto 2 (...), sem o Texto 2; `SOURCE PDF MISSING`; sem veredito ou NÃO SEI; linhas de direção sem VALE/FALHA, nome do Lean e termo do original; par de direções que não bate com o veredito; vácuo ausente ou incoerente; duplicata (mesma conta, qualquer língua; vale a primeira); conversa repetida (mesmo link ou mesma transcrição)."


* `AMEACAS.md` (IA06):
> "`IA06 | Buscar na web antes do voto (ensaio do autor, 15/12) | Fechado por: — | Mitigado por: Instrução do kit; declaração na resposta | Limitação declarada: Não é verificável pelo link`"




* **Caminho concreto de falha:**
O item 10 do `AUDITAR.md` determina que busca na web ou abertura de páginas externas antes da resposta que vota quebra a cegueira e invalida o voto (e que links de assistentes que não exibem se houve busca não contam como cegos). Como D7/D4 adota uma **lista fechada** de motivos de invalidade (`AMEACAS.md` R05) e não inclui busca na web visível antes do voto, um leitor que deixe a busca ligada no ChatGPT, Gemini, Grok ou Claude — fazendo a IA consultar e citar a página do Left to Solve ou do PaperLib antes de dar o veredito — terá esse voto não cego contado como válido pelo `scripts/apuracao.py`.
* **Correção proposta:**
* Incluir `"busca na web ou abertura de página externa visível na evidência salva antes da resposta que vota (ou plataforma que não exibe se houve busca, conforme AUDITAR item 10)"` na lista fechada de motivos de invalidade de D7/D4;
* Atualizar `AMEACAS.md` IA06 para declarar que busca visível no link é **fechada** pela conferência da página salva, restando como limitação apenas a busca oculta não exibida pela plataforma.




4. **Âncoras do PDF (PAP-01 D7 (j)(5)) omitidas da lista fechada de invalidade, e PDFs das fontes omitidos do manifesto (D7 (a))**
* **Trecho exato do desvio (PAP-01 D7 (a), (j)(5) e "Validade"):**
* D7 (a): `"Antes de abrir a janela, publica-se no repositório o manifesto analises/PAP-01/janela/MANIFESTO.sha256, com o SHA-256 de todo o material de cada item: o kit inteiro (textos a colar, arquivos colados, ROTEIRO/GUIDE, nas duas línguas quando houver), o Lean e as dependências citadas, as instruções do site, as perguntas finais, as perguntas do formulário (exportadas como texto) e as regras (...)"`
* D7 (j)(5): `"Nos kits em que a pessoa anexa o PDF da obra, cada âncora é dada só por página impressa e posição (...); a IA copia as 20 primeiras palavras a partir dali. O manifesto de (a) traz o SHA-256 dessas 20 palavras normalizadas (minúsculas, espaços simples, NFC), conferido contra o PDF cujo SHA-256 já está registrado."`


* **Caminho concreto de falha:**
Nos kits longos da PAP-01 (A3 e A6), o leitor baixa e anexa o PDF, e as 3 âncoras são a única verificação prevista (`AMEACAS.md` IA05) contra a substituição ou adulteração do PDF. Entretanto, D7 não lista `"âncora do PDF ausente ou divergente do manifesto"` na lista fechada de motivos de invalidade; pela regra da lista fechada (R05), uma IA que anexe outro PDF ou omita/erre as âncoras não pode ser descartada. Além disso, D7 (a) omite o SHA-256 dos PDFs das fontes abertas e do script `scripts/gerar_site.py` (usado para controlar `kit_na_janela`, conforme `AUDITAR.md`).
* **Correção proposta:**
* Acrescentar `"âncora do PDF ausente ou diferente do manifesto"` à lista fechada de invalidade de D7;
* Listar explicitamente em D7 (a) os PDFs das fontes abertas (ou os hashes das 3 âncoras por item) e o script `scripts/gerar_site.py`.




5. **Contradição direta sobre `fonte ambígua` entre D7 (j)(4) e D7 (j)(6) e exclusão dos substitutos na reclassificação pré-abertura**
* **Trecho exato do desvio (PAP-01 D7 (j)(4) e D7/D4 (j)(6)):**
* D7 (j)(4): `"Cada um dos 10 sorteados originais termina em exatamente um desfecho, o primeiro que se aplica nesta ordem: (a) declaração inexistente no commit 91adefe → item sem objeto; (b) #print axioms com axioma extra → falha formal (axioma); (c) nenhuma fonte dá enunciado identificável → fonte sem enunciado identificável; fonte ambígua (item 6 abaixo); (d) enunciado que não pode ser dado ao leitor e (e) obra que a auditoria cega do kit não consegue → fonte inacessível; senão, o desfecho da votação de (c) do desvio (FIEL, NÃO FIEL ou inconclusivo). (...) A classificação dos 10 originais é refeita com esta precedência antes da abertura, junto com o item 6, e publicada. Os substitutos (posição 11 em diante) são relatados à parte, item a item."`
* D7/D4 (j)(6): `"Item ambíguo é lido e publicado, e relatado como ambíguo."`


* **Caminho concreto de falha:**
* Em (j)(4), `fonte ambígua` é tratada como **desfecho terminal anterior** a `(d)`, `(e)` e à votação (`senão, o desfecho da votação`). Já em (j)(6), afirma-se o oposto: `"Item ambíguo é lido e publicado, e relatado como ambíguo"`. Se o item ambíguo **é lido**, ele precisa passar pela verificação de acesso `(d)`/`(e)` e recebe um desfecho de votação (`FIEL`, `NÃO FIEL` ou `inconclusivo`) acompanhado da marca descritiva `fonte ambígua` — caso contrário, um item ambíguo cuja fonte seja inacessível (`(d)`/`(e)`) não poderia ser lido, mas seria classificado antes de `(d)`/`(e)`.
* Adicionalmente, (j)(4) determina refazer antes da abertura apenas a classificação *"dos 10 originais"*, deixando de fora os **substitutos da reserva** (posição 11 em diante) que já tenham substituído itens originais falhos antes da abertura (como A13 e A18, já criados em `entries/PAP-01.yaml`), abrindo brecha para reclassificação tardia de substitutos (ataque A05).


* **Correção proposta:**
* Retirar `fonte ambígua` da cadeia de bloqueio antes de `(d)`/`(e)` em (j)(4), definindo-a como atributo descritivo fixado antes da abertura pelo item 6 que acompanha o desfecho da votação do item;
* Estender expressamente a reclassificação pré-abertura de (j)(4) e (j)(6) a **todos os itens ativos no manifesto** (originais e substitutos da reserva já ativados antes da abertura).




6. **Colisão entre contestação por DKIM com e-mail original em `(h)(5)` e a proibição absoluta `"e-mail nunca"` em `(h)(4)**`
* **Trecho exato do desvio (D7/D4 (h)(4) e (h)(5)):**
* (h)(4): `"nome e link só com consentimento (senão, ocultados, ficando o hash), e-mail nunca;"`
* (h)(5): `"contestação: qualquer leitor pode provar uma omissão ou uma alteração com a cópia do Google. Regra de decisão, escrita antes: e-mail original com assinatura DKIM válida do Google e horário dentro da janela → a entrega entra e é apurada pelas mesmas regras (sobre o link como estiver na contestação, se a página não foi salva); fora da janela ou sem DKIM válido → não entra. Cada contestação e a decisão ficam publicadas."`


* **Caminho concreto de falha:**
* Para que qualquer pessoa verifique a assinatura DKIM de um `.eml` da cópia automática do Google, o arquivo precisa manter íntegros todos os cabeçalhos assinados (`h=to:subject:date:...`), o que **expõe publicamente o endereço de e-mail do leitor (`To:`)**, violando `"e-mail nunca"` em (h)(4) e R11/CE05. Se R censurar o campo `To:` antes de publicar, a assinatura DKIM invalida-se criptograficamente e ninguém mais pode verificar a contestação sem confiar cegamente em R.
* Além disso, exigir apenas `"assinatura DKIM válida do Google"` sem restringir o remetente (`forms-receipts-noreply@google.com`) e o conteúdo permite que qualquer e-mail assinado por `google.com` na janela satisfaça literalmente o texto; e o item não fixa o canal de contestação nem o instante exato de encerramento dos 7 dias (`D + 37 dias, 00:00:00 UTC`).


* **Correção proposta:**
* Exigir assinatura DKIM válida especificamente de `forms-receipts-noreply@google.com` com horário dentro de `[D, D + 30 dias)` e corpo contendo a cópia do formulário do estudo e o link entregue;
* Fixar o canal de envio e o prazo exato (`até D + 37 dias, 00:00:00 UTC`) e explicitar a regra de privacidade: a publicação do `.eml` verificável depende de consentimento expresso do contestante (exceção pontual a `"e-mail nunca"`), ou o leitor pode redigir/usar um e-mail secundário ciente de que a prova pública DKIM exibe o cabeçalho `To:`.




7. **Discrição residual de R na extração de declarações em prosa (`R05`/`R09`) e na invalidação por denúncia externa de duplicata (`CE03`)**
* **Trecho exato do desvio (D7/D4 (g), `AUDITAR.md` "PAP-01 e LTS-01: janela fixa" e `AMEACAS.md` R05):**
* `AUDITAR.md`: `"Quem registra não julga nada: tudo abaixo é mecânico, e qualquer pessoa refaz a apuração com os dados publicados no fechamento (python scripts/apuracao.py analises/<EST>/janela/ENTREGAS.json)."`
* D7/D4 (g): `"Denúncia de duplicata feita por terceiro só muda algo com evidência que qualquer um possa conferir; sem isso, é registrada e não muda nada."`


* **Caminho concreto de falha:**
* Pelo item 6 do `AUDITAR.md`, as respostas às perguntas finais (memória e conversa anterior) ficam em prosa livre no fim do chat (*"vale o que a pessoa escreveu"*). Como não há script determinístico no manifesto que extraia os turnos do HTML de cada plataforma nem que converta prosa livre nos campos booleanos de `ENTREGAS.json`, R tem margem interpretativa para classificar respostas em prosa ambíguas de votos desfavoráveis como `"combinação fora da tabela = não cega"` (invalidando-os).
* Em (g), permitir que R invalide um voto após `"denúncia de duplicata feita por terceiro"` sob o critério vago `"evidência que qualquer um possa conferir"` (quando duplicatas de mesma conta Google ou mesmo link/transcrição já são pegas automaticamente pelo script) cria uma brecha subjetiva para R anular votos desfavoráveis alegando múltiplas contas, contrariando a premissa declarada de que a unicidade das pessoas não é garantida (`PROTOCOLO.md`, `AMEACAS.md` MC01).


* **Correção proposta:**
* Exigir que `ENTREGAS.json` registre literalmente o trecho extraído da resposta do leitor às perguntas finais ao lado do valor classificado (sujeito à janela de contestação de 7 dias) e incluir os parsers de transcrição no manifesto;
* Restringir o efeito de denúncias externas de duplicata (quando as contas Google e os links/transcrições forem distintos) a **registro público como nota informativa** no item, sem invalidar votos.





---

RESSALVAS

1. **Veredito `FIEL, COM RESSALVAS` (`FAITHFUL, WITH CAVEATS`) ausente do mapeamento de pares em `(e)` e mistura de idiomas no D7 `(e)`:**
* O item `(c)` inclui `FIEL, COM RESSALVAS` no lado `FIEL`, mas `(e)` lista apenas `FIEL = VALE, VALE`. No D7 `(e)` (cujo kit é em inglês), os nomes dos vereditos aparecem em português (`FIEL`, `MAIS FRACO`, `MAIS FORTE`, `OUTRO PROBLEMA`) enquanto as linhas pedem rótulos em inglês (`HOLDS`/`FAILS`, `VACUOUS`).
* **Correção proposta:** Explicitar `FIEL, COM RESSALVAS` (`FAITHFUL, WITH CAVEATS`) = `VALE, VALE` (`HOLDS, HOLDS`) em `(e)` e incluir os rótulos em inglês definidos no item 9 do `AUDITAR.md` (`FAITHFUL`, `WEAKER`, `STRONGER`, `DIFFERENT PROBLEM`).


2. **Normalização de markdown (`*` e `_` em pares) em `(f)` pode mascarar subscritos ou multiplicações matemáticas:**
* Aceitar a supressão de `*` e `_` em pares como ênfase Markdown (`a_n + b_n` $\rightarrow$ `an + bn`) permite que uma alteração em dois subscritos ou operadores passe na conferência se o texto do kit não estiver protegido por crases ou blocos de código.
* **Correção proposta:** Exigir na geração dos kits que todo enunciado matemático ou identificador com `_` ou `*` esteja delimitado por crases ``...`` ou blocos ````...````, evitando renderização ambígua de ênfase.


3. **Validação de URLs de plataforma em `(d)` exige prefixo de caminho e igualdade exata de host:**
* O item `(d)` trata `g.co/gemini/share` e `[x.com/i/grok/share](https://x.com/i/grok/share)` sob o rótulo *"domínio do link entregue"*, mas `g.co` e `x.com` inteiros aceitariam qualquer link encurtado ou postagem comum; além disso, verificações por sufixo aceitariam domínios falsos como `chatgpt.com.exemplo.com`.
* **Correção proposta:** Explicitar que `scripts/apuracao.py` verifica esquema `https`, igualdade exata do `hostname`, prefixo de caminho obrigatório para `g.co/gemini/share/` e `[x.com/i/grok/share/](https://x.com/i/grok/share/)` e redirecionamento para o domínio canônico (`gemini.google.com` ou `grok.com`).


4. **Serialização canônica de `RECEBIMENTOS.tsv` em `(h)(3)` e ajuste técnico do fuso no Google Forms/Sheets em `(b)`:**
* O item `(h)(3)` menciona `"linha do formulário em JSON canônico"`, mas não fixa no manifesto qual script define essa serialização (ordenação de chaves, codificação UTF-8, formato de data). Em `(b)`, o Google Forms não possui configuração própria de fuso horário — o fuso UTC é configurado na planilha Google vinculada.
* **Correção proposta:** Incluir no manifesto de `(a)` o script que serializa a linha da planilha para `RECEBIMENTOS.tsv` e referir-se em `(b)` ao carimbo da planilha vinculada ao formulário, configurada em UTC antes da abertura.


5. **Ajustes de redação e remissão (`AMEACAS.md` R03, `AUDITAR.md` item 11, `PROTOCOLO.md` `validate.py`, LTS-01 D4 `(j)(3)`):**
* Em `AMEACAS.md` R03, como R é dono do repositório e pode reescrever o histórico do Git (`git push --force`, como ocorreu em 01/12/2026), execuções do Actions sozinhas não fecham o ataque sem cópias externas; classificar R03 como *mitigado*.
* Na nota inicial de `"Como uma entrega é registrada"` do `AUDITAR.md`, mencionar também que a regra de `"pode refazer"` do item 11 (`SOURCE PDF MISSING` / `DON'T KNOW`) é substituída pelo item `(g)` de D7/D4.
* Registrar explicitamente que o `scripts/validate.py` incluído no manifesto de `(a)` é atualizado para suspender o teto de 5 votos e o quórum `3 de 3 ou 4 de 5` (`PROTOCOLO.md`, "O que a máquina confere") nas entradas PAP-01 e LTS-01.
* No LTS-01 D4 `(j)(3)`, corrigir `"aplicação da regra da fonte"` (termo da PAP-01) para `"identificação da conjectura da seção 6 e do D2"`.



---

ATAQUES NOVOS PARA O AMEACAS.md

1. **R12 — *Sniping* no fim da janela com conhecimento do placar parcial (combinação R07 + MC01/LC03)**
* **Atacante:** R (quem registra, também autor A), sozinho com múltiplas contas ou em coordenação com leitores (LC).
* **Ataque:** Como R vê todos os votos recebidos durante os 30 dias enquanto o placar permanece oculto (R07), R conhece nos últimos dias da janela o número exato mínimo de votos necessários para neutralizar qualquer item desfavorável (por exemplo, enviar 1 voto favorável contra 3 desfavoráveis para derrubar `3/4` para `3/5 = inconclusivo`, ou 2 votos contra 4–6) usando contas próprias ou convites direcionados perto do fechamento.
* **Tratamento sugerido:** Adicionar R12 ao `AMEACAS.md` como **mitigado** pela exigência de $\ge 2$ plataformas e publicação integral de horários e hashes no fechamento, e como **limitação declarada** decorrente da ausência de dupla custódia enquanto R acumular o papel de registrador e autor.


2. **IA08 — Renderização dinâmica (SPA) ou bloqueio anti-bot na captura da evidência HTML**
* **Atacante:** Plataforma de IA / falha operacional explorável em R06.
* **Ataque:** Plataformas como ChatGPT, Gemini, Grok e Claude renderizam conversas compartilhadas via JavaScript no cliente (SPA) ou aplicam desafios anti-bot (Cloudflare/HTTP 403). Se R salvar o HTML bruto sem renderização do DOM, o arquivo salvo pode conter apenas o esqueleto vazio ou página de bloqueio, invalidando entregas honestas em `scripts/conferir_colado.py` ou inviabilizando a auditoria pública da transcrição (R09).
* **Tratamento sugerido:** Exigir no procedimento `(h)(2)` que R verifique no ato do recebimento se o arquivo salvo contém o texto renderizado das mensagens da pessoa e do assistente (salvando o DOM renderizado / MHTML / estado JSON extraível), declarando como limitação alterações técnicas de compartilhamento pelas plataformas durante a janela.


3. **LC06 / MC06 — Uso assimétrico da reentrada por falha técnica como filtro *best-of-2***
* **Atacante:** LC ou MC (leitor que conhece a regra de reentrada de `(g)`).
* **Ataque:** O leitor realiza uma primeira leitura numa configuração que produz `colado oculto` (por exemplo, colando texto longo no Claude ou como anexo `.md` no ChatGPT logado) sem enviar o Texto 2 e observa o veredito da etapa 1; se o resultado for desfavorável, submete esse link para consumir a falha técnica elegível e obter uma segunda tentativa em modo visível.
* **Tratamento sugerido:** Registrar no `AMEACAS.md` (sob MC/LC) que a reentrada única em `(g)` limita o ganho a no máximo uma tentativa extra em caso de falha técnica verificável sem Texto 2, mantendo como **limitação declarada** (extensão de MC04) que conversas descartadas antes do envio não são observáveis.



---

VEREDITO: reprovado
~~~~

### Sabiá — texto integral

~~~~text
Lidos os metadados e o AMEACAS.md inteiro. Agora vou extrair, em paralelo, os blocos específicos sob auditoria (D7 no PAP-01, D4 no LTS-01, seções do AUDITAR e do PROTOCOLO).
Contexto e primeira metade dos desvios lidos. Faltam os itens finais (f)–(k) do D7 (PAP-01) e (g)–(k) do D4 (LTS-01). Vou lê-los agora.
Tenho quase tudo, mas dois retornos importantes ficaram truncados no meio (o D7 parte 1 do PAP-01 e o AMEACAS.md completo). Vou lê-los integralmente a partir dos arquivos salvos.
Tenho o corpus principal. Agora preciso fazer algumas verificações pontuais de coerência entre o desvio e o texto anterior (categorias, prazos, trivial, promessa, registro), como prevê o item 10. Vou rodar buscas dirigidas.
Auditei os trechos pedidos: D7 inteiro (PAP‑01, linhas 170‑268), D4 inteiro (LTS‑01, linhas 168‑266), AMEACAS.md completo, seção “PAP‑01 e LTS‑01: janela fixa” e nota inicial de “Como uma entrega é registrada” (AUDITAR), e “O que o Faros promete” + “Ameaças e briefing adversarial” (PROTOCOLO). Comparei cada “fechado por/mitigado por” com o item citado, e os dois desvios entre si. Abaixo, o resultado.

# BLOQUEANTES

**1. Item (g) — a reentrada por “falha técnica” abre botão de refund controlado pelo próprio participante.**
Trecho (idêntico em D7/D4): *“**Reentrada:** no máximo uma, e só quando a primeira é inválida por **falha técnica comprovada pela própria regra** — colado oculto (f) ou `SOURCE PDF MISSING` na resposta — **e** o link da primeira não mostra o Texto 2 (a pessoa não viu a etapa 2).”*
Caminho de falha: os dois defeitos listados são acionáveis por quem entrega, não por acidente: basta entregar a primeira tentativa sem anexar o PDF (`SOURCE PDF MISSING`) ou usando o recurso de anexo oculto (“colado oculto”) — a conferência (f) marca como inválida mecanicamente — e, estando-se naturalmente antes do Texto 2, ganham‑se os requisitos da reentrada. Resultado: qualquer leitor insatisfeito descarta a própria primeira leitura e obtém uma segunda tentativa limpa; opcionalidade exata que a regra jurava fechar (“vale a primeira”; “sem pergunta à pessoa”). Em itens apertados (3×1, 4×2), escolher melhor‑de‑duas altera a probabilidade de cruzar ≥3/4, sobretudo com leitores recrutados. O AMEACAS ainda rotula isso como *fechado* (MC03: “uma reentrada no máximo…”), o que é falso: trata‑se de mitigação fraca, e das mais baratas de explorar.
Correção proposta: (i) condicionar a reentrada a evidência **externa ao controle do participante** (log do servidor/site registrado em commit indicando indisponibilidade do ativo, erro de download, horário); (ii) enquanto isso não existir, tratar qualquer caso induzível pelo participante como SEM reentrada (voto perdido, registrado, sem direito a reposição); (iii) registrar o incidente com motivo; (iv) rebaixar MC03 para “mitigado”.

**2. Item (h) — a cadeia de contestação corre inteira por dentro de quem registra e nunca produz efeito automático.**
Trecho (D7/D4 (h)): *“qualquer leitor pode provar uma omissão ou uma alteração com a cópia do Google… e-mail original com assinatura DKIM válida do Google e horário **dentro da janela** → **a entrega entra**… Cada contestação e a decisão ficam publicadas. Depois dos 7 dias, o resultado vira definitivo.”*
Caminho de falha: a detecção depende 100% da vítima guardar a cópia e saber agir; nada define **onde** contestar, em quanto tempo analisar, nem efeito automático do recebimento — e o executor da publicação/incorporação é o mesmo operador acusado de omitir. Um caminho concreto: R omite a entrega desfavorável; a vítima contesta por algum canal privado; a contestação não é publicada nem incorporada (por atraso deliberado, simples fila, ou desconhecimento); decorrem os 7 dias e o resultado vira “definitivo”. O registro geral de hashes é cego ao item, logo ninguém de fora percebe a supressão. Isso mantém aberto justamente o ataque R01/R02 que a coluna “fechado por” declara fechado, e enfraquece a promessa pública nº 1 (“existem mecanismos para detectar e contestar omissões”), cujo único gatilho real passa a ser a diligência individual.
Correção proposta: definir canal **público** de contestação (issue do repositório + endereço monitorado); publicar toda contestação recebida, verbatim, em log append‑only com carimbo Actions no momento da chegada; efeito provisório automático: contestação com DKIM válido e horário na janela entra imediatamente numa lista provisional até análise (não fica aguardando boa vontade); prazos escritos de análise/recálculo; rota de escalonamento fora do registrador (auditor cego decide se ele estiver impedido); republicar apuração com antes/depois; e alinhar a promessa ao mecanismo efetivamente implantado.

**3. Item (a) (com R08) — o congelamento não cobre derivação dirigida e silenciosa do material servido.**
Trecho (D7/D4 (a)): *“Se algo servido pelo site diferir do manifesto, as entregas feitas com o material diferente são inválidas ('material fora do manifesto'), o incidente é publicado e a janela não é prorrogada nem anulada.”*
Caminho de falha: quem opera o site (= quem registra) pode servir, para destinatários específicos, um asset levemente divergente (personalização/experimento de página, cookie, troca pontual de arquivo hospedado) sem que ninguém de fora veja qual byte cada pessoa recebeu. As vítimas têm transcrições “fora do manifesto” e são invalidadas individualmente (via (f)), silenciosamente; combinado com a declaração de que “quem registra conhece os votos durante a janela”, dá para mirar leituras cuja direção importa aos limiares (≥3/4, ≥2 plataformas). Não há detector coletivo: o “incidente” só sai se o próprio autor publicá‑lo; as vítimas não sabem que foram alvo, umas das outras, nem podem provar o que receberam. R08 diz “fechado por (a)”; o SHA‑256 do manifesto protege contra mudança global, não contra divergência direcionada.
Correção proposta: (i) proibir tecnicamente personalização dos materiais (servição idêntica byte a byte, declarado no manifesto); (ii) widget/selo de integridade mostrando o SHA‑256 de cada asset na página e um `conferir_servido.py` rodando localmente no ato do download, com log público de divergências; (iii) instruir todos os leitores a reportar divergência em canal público imediatamente; (iv) mudar o tratamento de “divergência”: havendo indício de diferença entre cópias do mesmo item, revisão coletiva do lote afetado — não apenas invalidação individual silenciosa; (v) reclassificar R08 como “mitigado” para este vetor.

# RESSALVAS

1. **(c) — nomes de estado confusos.** “inconclusivo… = `sem_quorum` (poucos votos) ou `contestada` (os outros dois motivos)” usa “contestada” com sentido novo (antes era “5 votos sem 4”), já suspenso nesta mesma tabela. Renomeie para `sem_supermaioria` / `sem_diversidade`, ou escreva explicitamente que o nome antigo é reaproveitado com outro significado.
2. **(c) — tabela de sensibilidade ilustrativa, não completa.** Falta, por exemplo, o caso 4×1 (FIEL por 4/5); e convém escrever que os casos pressupõem diversidade cumprida (como já diz o título) e dar a leitura de completude (“o mesmo vale trocando os lados” foi conferido: simétrico). Sugestão: acrescentar 4×1 e uma nota de que a tabela exemplifica, sem esgotar.
3. **(b) — borda final com precisão de segundos.** “último instante aceito é D + 29, 23:59:59 UTC”: defina também o que ocorre com frações de segundo desse último segundo. Escrever “aceita‑se qualquer instante estritamente anterior a D+30, 00:00:00 UTC” elimina a ambiguidade.
4. **(j5) — âncoras do PDF subespecificadas.** “20 primeiras palavras… normalizadas (minúsculas, espaços simples, NFC)” não define palavra, pontuação, ligaduras/hifenização em fim de linha, nem a posição (nº de página impressa, parágrafo contado como?). Sem isso, gerador e conferidor podem divergir e invalidar leituras honestas. Corrija com tokenização exata + convenção de posição + testes de regressão por PDF; aproveite e inclua uma âncora de extremidade (primeira/última página) além das três.
5. **(e) — listas de “termos do original” podem inviabilizar um item.** “palavras de 4 letras ou mais… sem gramaticais” pode resultar vazia/nadir em enunciados curtos/simbólicos, tornando todo voto invalidável por forma. Garanta geração determinística no manifesto, mínimo não vazio e fallback documentado; publique o código do `apuracao.py` para conferência independente.
6. **(j4) — “fonte ambígua” sem letra própria na precedência.** Ela aparece embutida entre (c) e (d) (“(c)…; **fonte ambígua** (item 6 abaixo); (d)…”) e definida lá em (j6). Numere‑a (ex.: (c2)) e amarre a referência, para a ordem não depender de interpretação.
7. **(d) — pareamento de domínio precisa ser endurecido.** O critério é mecânico, mas uma implementação ingênua aceita sufixos enganosos (`chatgpt.com.evil.tld`), maiúsculas, punycode/homóglifos. Especifique igualdade exata de host minúsculo (host == “chatgpt.com” etc.), rejeição de tudo o mais e suíte de testes por plataforma; registre no kit que o domínio prova o serviço compartilhado, nunca o modelo/identidade real (já dito — mantenha).
8. **(f) — caracteres invisíveis e render de markdown.** A normalização cobre espaços, aspas e markdown estrutural, mas não fala de caracteres de formatação/invisíveis (Cf, ZWSP etc.): hoje eles quebram a conferência por excesso (fail‑side), invalidando plataformas que injetam marcadores. Defina política explícita (normalizar ou rejeitar com relatório) e testes de equivalência “kit exibido × copiado” por plataforma. Quanto ao resto: a regra fecha troca de símbolos e mensagens intermediárias; a parte agnóstica de plataforma está OK.
9. **(h) — limitação declarada incompleta.** Além de “confiança no registrador”, declarem explicitamente que a confiança inclui operar scripts, decidir invalidades, montar/publicar ENTREGAS.json e processar contestações; e o risco de continuidade (operador único, sem handoff). Está quase dito; falta amarrar essa parte operacional.
10. **(a)/cronologia — base frágil para “antes de qualquer voto”.** A conferência (listagens yaml, pasta, AUDITORES, confirmação verbal sobre a planilha) é toda produzida pelo próprio autor. Custo baixo: congele na abertura um export datado e com SHA‑256 do estado vazio do formulário/planilha (mesmo vazio), no manifesto, e repita no fechamento.
11. **Redação/paridade D7↔D4 (adaptações corretas).** Os dois textos dizem o mesmo adaptado (prazos 30/06 vs 31/03 são internos a cada pré‑registro; (j) difere só onde deve; (f) tem 1 vs 2 mensagens conforme o estudo). Dois ajustes: (i) a PAP‑01 não repete a frase explícita “nenhuma mensagem da pessoa entre o Texto 1 e a resposta que vota” (fica implícita) — padronize; (ii) “Só acréscimo: nada acima muda de texto” soa contraditório com itens que dizem “substitui” — reescreva para “acrescenta‑se por cima; as substituições estão marcadas item a item”. Menor, mas evita litígio textual.

# ATAQUES NOVOS PARA O AMEACAS.md

1. **[IA do leitor / leitor motivado] — vácuo estratégico sem testemunha.** Declarar `VÁCUO: LEAN` (ou CONJECTURA) converte um item incômodo em MAISA FRACO/NÃO FIEL com justificativa de forma perfeita (nome + termo presentes), sem que nenhuma hipótese vazia seja identificada em lugar nenhum; nada exige apontar o elemento que torna o lado vazio, e o par VALE/FALHA coerente passa no script. Tratamento sugerido: quarta linha obrigatória quando VÁCUO ≠ NONE, nomeando o identificador/definição e a condição impossibilitadora (“hipótese vazia: …”), com conferência de presença textual e relato lado a lado; manter aberta a via (i) para contestar alegação de vazio depois.
2. **[Provedor de IA (terceiro externo)] — troca de versão/modelo no meio da janela.** Atualização de backend desloca sistematicamente as respostas subsequentes (correlação temporal nova, distinta do erro correlacionado IA01 estático). Hoje só a família declarada “quando a página mostra”, sem cláusula específica. Tratamento: registrar versão/data quando visível; analisar sensibilidade por período; declarar qualquer troca no relatório; tratar como limite adicional (sem prorrogar janela).
3. **[R/quem registra] — configurações do formulário fora do congelamento.** Nada no manifesto cobre os ajustes do Google Forms (cópia automática ligada/desligada para novos envios, permissão para editar respostas após enviar, idioma, coleta de e‑mail) — mudanças aí afetam a cadeia de provas futuras (Copía/DKIM) sem tocar em nenhum hash. Tratamento: incluir no manifesto a exportação dessas configurações com SHA‑256, gravar log público de alterações e avisar leitores; idealmente, travar as configurações durante a janela.

# VEREDITO: reprovado

(Pelo critério fixado — “aprovado com ressalvas só se nenhum bloqueante ficar aberto” —, os itens 1–3 acima mantêm caminhos concretos abertos: reentrada autoinduzida em (g), contestação sem efeito automático e sob o próprio registrador em (h), e divergência seletiva de material servido em (a). Nenhum deles derruba a ideia central; todos pedem uma iteração de regras escrita antes de nova submissão.)
~~~~

### Grok (extra, não decide) — texto integral

~~~~text
BLOQUEANTES
nenhum

RESSALVAS
- Tabela de sensibilidade em (c) é só ilustrativa (mostra 3-0, 3-1, 3-2, 4-2, 6-2). Correção: acrescentar nota explícita de que a regra é a comparação inteira 4·s ≥ 3·N (sem arredondamento) e listar mais dois casos de fronteira (ex.: 4-1 = FIEL; 5-2 = inconclusivo) para eliminar qualquer dúvida de leitura.
- Em (e), a frase “só o antecedente vazio anula a direção” + “só o Lean vazio → MAIS FRACO” confirma o exemplo da seção 7, mas inverte a implicação lógica clássica (antecedente falso torna a implicação verdadeira). Correção: uma frase curta no próprio (e) explicando que, para a implicação estrutural deste estudo, direção com antecedente vazio conta como FALHA (não como VALE vacuoso), de modo que o par exigido para MAIS FRACO continue sendo VALE/FALHA.
- Prazo de atualização do RECEBIMENTOS.tsv (“em até 72 h”) deixa uma janela em que o registrador já conhece o voto e o hash ainda não é público. Correção: reduzir para 24 h ou exigir que o commit do registro geral ocorra no mesmo dia UTC do recebimento (o Actions já fornece horário externo).

ATAQUES NOVOS PARA O AMEACAS.md
nenhum

VEREDITO: aprovado com ressalvas
~~~~
