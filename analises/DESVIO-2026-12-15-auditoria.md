# Auditoria final do desvio dos registradores (PAP-01, desvio D6; LTS-01, desvio D3)

Pedido fixo, escrito em 15/12/2026 antes de qualquer auditoria do desvio e antes de qualquer voto na PAP-01 e na LTS-01. Não muda depois de enviado ao primeiro auditor; uma correção do desvio pede uma rodada nova, com este mesmo pedido e os anexos novos.

## Acréscimo de 15/12/2026, ~9h40 (antes de qualquer envio registrado: a tabela de resultados está vazia)

Depois das auditorias do projeto inteiro (`analises/AUDITORIA-PROJETO-2026-12-15.md`), o desvio ganhou o item (i), de integridade, nos dois pré-registros (GPT B2, B3 e R7), e o AUDITAR ganhou o item 3a e a seção "Integridade das entregas". Este pedido passa a cobrir também esses pontos: o anexo 3 entra, o texto a colar ganha o ponto 8, e o commit auditado passa a ser o que traz o acréscimo (abaixo). A regra de quem audita e do que acontece com o veredito não muda.

## Acréscimo de 15/12/2026, ~10h20 (antes de qualquer envio registrado: a tabela de resultados está vazia)

O desvio ganhou o item (j) nos dois pré-registros (fluxo de entrega pela 1ª mensagem, âncoras do PDF da A3 e da A6,
plano de análise da PAP-01 com os 10 originais, fonte ambígua, ambiguidade depois do resultado, identificações NENHUM,
comentários do `.lean` fora da etapa 1 na LTS-01, licença e uso de IA), e o PROTOCOLO ganhou a seção "Uso de IA e
conflitos", que o item (j) cita. Este pedido passa a cobrir também esses pontos: o anexo 4 entra, o texto a colar ganha o
ponto 9, e o commit auditado passa a ser o que traz o item (j) (abaixo). A regra de quem audita e do que acontece com o
veredito não muda.

## Acréscimo de 15/12/2026, ~10h45 (antes de qualquer envio registrado: a tabela de resultados está vazia)

O desvio ganhou o item (k) nos dois pré-registros (ensaio do autor de 15/12/2026, ~10h25: no Claude o texto colado vira
anexo oculto no link compartilhado; regra explícita de que, enquanto isso valer, entrega no Claude não conta; frase dos
assistentes e busca desligada antes de colar no site, no GUIDE e nos ROTEIROs), e o AUDITAR, item 3, cita o ensaio. Este
pedido passa a cobrir também o item (k): o texto a colar ganha o ponto 10, e o commit auditado passa a ser o que traz o
item (k) (abaixo). Os anexos são os mesmos quatro arquivos, nesse commit. A regra de quem audita e do que acontece com o
veredito não muda.

## Regra fixada agora

- **Quem audita:** três modelos de outra família, um de cada: GPT (ChatGPT), Gemini e Sabiá (Maritaca). Cada um numa conversa nova, sem memória ligada, sem instruções personalizadas, sem nenhuma conversa anterior sobre o Faros. Quem cola não acrescenta nada ao pedido.
- **Todos aprovam** ("aprovado" ou "aprovado com ressalvas", sem bloqueante aberto) → o branch `proposta/desvio-registradores` entra na main (merge), com as ressalvas aplicadas ou registradas como ficaram.
- **Algum reprova** (ou aponta bloqueante) → o branch **não entra**; os kits da PAP-01 ficam **sem divulgação** (nenhum convite, post ou pedido de leitura) e se decide de novo, numa conversa nova, o que fazer. Uma versão corrigida do desvio passa por uma rodada nova com os três.
- Nenhum voto da PAP-01 ou da LTS-01 é pedido enquanto isso não se resolve.

## O que anexar (e nada mais)

Os arquivos do branch, no commit indicado em "Commit auditado" abaixo:

1. `analises/PAP-01/PREREGISTRO.md` (o desvio é o D6, no fim, em "Desvios registrados");
2. `analises/LTS-01/PREREGISTRO.md` (o desvio é o D3, no fim);
3. `AUDITAR.md` (desde o acréscimo de 15/12/2026; só o item 3a e as seções "PAP-01 e LTS-01: registro por hash e publicação ao fechar" e "Integridade das entregas", que o item (i) do desvio cita).

4. `PROTOCOLO.md` (desde o acréscimo de 15/12/2026, ~10h20; só a seção "Uso de IA e conflitos", que o item (j) cita).

Não se anexam o código, os testes, a varredura nem a conversa que escreveu o desvio: o pedido é só sobre o texto do desvio. O auditor não sabe quem escreveu nem como.

## Commit auditado

`4081e8b079f468418a95686c3cfc2f5c0a7d581b` (branch `proposta/desvio-registradores`), com os itens (i), (j) e (k) de 15/12/2026 e a seção "Uso de IA e conflitos" do PROTOCOLO. [SUPERADO: `93a823ec87b2961dc9a901700552cf8bb669498e`, com os itens (i) e (j); `7144be59f5cc42912d99c6024696714447776776`, com o item (i) e o ajuste da A6 em AUDITAR; `ac7dfd0f3b31f0e608a2aedee77c64babe309dd6`, primeira versão com o item (i); `89b84177fd6dbc2e83317582ce69933bf5920f4b`, antes do item (i).] Os anexos são os dois arquivos nesse commit:

- https://github.com/farosscience/faros/blob/89b84177fd6dbc2e83317582ce69933bf5920f4b/analises/PAP-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/89b84177fd6dbc2e83317582ce69933bf5920f4b/analises/LTS-01/PREREGISTRO.md

Links no commit novo (valem estes):

- https://github.com/farosscience/faros/blob/4081e8b079f468418a95686c3cfc2f5c0a7d581b/analises/PAP-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/4081e8b079f468418a95686c3cfc2f5c0a7d581b/analises/LTS-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/4081e8b079f468418a95686c3cfc2f5c0a7d581b/AUDITAR.md
- https://github.com/farosscience/faros/blob/4081e8b079f468418a95686c3cfc2f5c0a7d581b/PROTOCOLO.md

[SUPERADOS: os mesmos arquivos em `93a823e`:]

- https://github.com/farosscience/faros/blob/93a823ec87b2961dc9a901700552cf8bb669498e/analises/PAP-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/93a823ec87b2961dc9a901700552cf8bb669498e/analises/LTS-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/93a823ec87b2961dc9a901700552cf8bb669498e/AUDITAR.md
- https://github.com/farosscience/faros/blob/93a823ec87b2961dc9a901700552cf8bb669498e/PROTOCOLO.md

[SUPERADOS: os mesmos arquivos em `7144be5`.]

Anexar o arquivo baixado (não o link), para o auditor não navegar pelo repositório.

## Texto a colar (igual para os três)

```
Você vai auditar, como revisor independente e adversário, UMA mudança de regras ("desvio") feita
em dois pré-registros de estudos que ainda não receberam nenhum voto. Quatro arquivos estão anexos.
Audite SÓ o desvio: o D6 no fim do primeiro arquivo (PAP-01) e o D3 no fim do segundo (LTS-01),
inclusive os itens (i), (j) e (k) de cada um, e, no terceiro arquivo (AUDITAR.md), só o item 3a e as seções
"PAP-01 e LTS-01: registro por hash e publicação ao fechar" e "Integridade das entregas"; no quarto
(PROTOCOLO.md), só a seção "Uso de IA e conflitos".
O resto dos arquivos serve só de contexto para entender o que o desvio muda; não audite o resto.

Contexto mínimo: cada estudo sorteia itens (um enunciado matemático e a versão formal dele em Lean)
e pede a leitores independentes, cada um com um assistente de IA, um voto sobre se a versão formal
é fiel ao enunciado. Os votos chegam por formulário e são registrados por uma pessoa do projeto.
O desvio troca as regras de validade, ordem, quórum e publicação desses votos.

Tente quebrar o desvio. Para cada ponto abaixo, procure um caminho concreto pelo qual alguém
(quem registra, o autor do estudo, um leitor, um grupo de leitores combinados, um agente de IA)
consiga mudar o resultado de um item, ou pelo qual a regra trate dois lados de forma desigual:

1. MANIPULAÇÃO: sobra alguma decisão de julgamento para quem registra (validar, invalidar, escolher
   a ordem, atrasar, escolher o que publicar)? Dá para fabricar, repetir, atrasar ou descartar
   entregas para empurrar o resultado? A lista de validade é mesmo mecânica e completa?
2. SIMETRIA: a exigência de justificativa é a mesma para todas as categorias (FIEL, MAIS FRACO,
   MAIS FORTE, OUTRO PROBLEMA)? Alguma categoria fica mais fácil ou mais difícil de cumprir, de
   invalidar ou de decidir?
3. ORDEM: contar os primeiros votos válidos pelo carimbo de recebimento, com inválidas que não ocupam
   vaga, fecha mesmo os caminhos de influência pela ordem de chegada? Empates, carimbos manipuláveis,
   entregas depois da janela, prazo.
4. CEGUEIRA DA COLETA: publicar só o SHA-256 de cada entrega até o item fechar impede que leitores
   seguintes, ou o público, saibam como o item está indo? O hash pode vazar o conteúdo ou ser
   adivinhado? A contagem de recebimentos vaza algo? O que quem registra ainda sabe, e isso importa?
5. EX FALSO / VÁCUO: a regra de que uma implicação que só vale por hipóteses vazias ou por um
   enunciado falso não conta, com a categoria OUTRO PROBLEMA e a marca "trivial", é clara, aplicável
   por um leitor e coerente com as definições das categorias? Cria brecha nova?
6. QUÓRUM POR CATEGORIA: "3 de 3 ou 4 de 5 na mesma categoria, senão contestado ou sem quórum"
   é coerente com o resto do pré-registro (estatística, relatório, nível de evidência)?
7. COERÊNCIA: os dois desvios dizem a mesma coisa, adaptada? O item "o que não muda" é verdadeiro
   (o desvio muda algo que diz não mudar)? Há contradição com o texto anterior que o desvio não
   resolve explicitamente? O desvio foi feito antes de qualquer voto, como declara?

8. INTEGRIDADE (item (i) e AUDITAR): o registro público encadeado de todas as entregas, o identificador
   persistente com o nome normalizado, o mantenedor nunca externo, o texto colado conferido no link por
   script, as 3 âncoras do PDF, o mesmo código de kit entre os votos, a decisão no primeiro quórum e a
   exigência de um voto de família não Claude entre os decisivos fecham mesmo: votar duas vezes com nomes
   ou contas diferentes, esconder ou atrasar uma entrega, trocar o texto colado ou o PDF, misturar versões
   do kit, e um quórum só de modelos da mesma família? As limitações declaradas estão completas e certas?
   Alguma dessas regras cria um caminho novo de manipulação ou trata categorias de forma desigual?

9. ITEM (j) (acréscimo): a primeira mensagem igual ao kit fecha mesmo a troca do texto colado e o acréscimo de
   instruções? O plano de análise da PAP-01 (10 originais como amostra principal; desfechos "fonte sem enunciado
   identificável", "fonte inacessível" e "fonte ambígua"; substitutos à parte) e a regra de fonte ambígua e de
   ambiguidade depois do resultado tratam os lados de forma igual, ou abrem um caminho para tirar da taxa um item
   incômodo? Na LTS-01, tirar todos os comentários do .lean na etapa 1 muda o que o leitor julga de um jeito que
   favoreça alguma categoria? A regra "regra da fonte, substituições e desvios só valem com revisão de ao menos uma
   família não Claude" (anexo 4) é aplicável e suficiente?

10. ITEM (k) (acréscimo): a regra "enquanto o link compartilhado do Claude esconder o texto colado, entrega feita no
   Claude não conta" decorre mesmo da regra do texto colado conferível, sem tratar famílias de modelo de forma desigual
   além do que o link permite conferir? A condição para ela deixar de valer (novo ensaio registrado, com data) é
   verificável e fecha o caminho de aceitar uma entrega no Claude sem esse ensaio? Restringir os assistentes a ChatGPT,
   Gemini, Sabiá e Grok muda a composição de famílias dos votos de um jeito que favoreça alguma categoria?

Responda exatamente neste formato:

BLOQUEANTES
(cada um: o trecho exato do desvio, o caminho concreto de falha, e a correção proposta;
 escreva "nenhum" se não houver)

RESSALVAS
(problemas menores ou de redação, com a correção proposta; "nenhuma" se não houver)

VEREDITO: <aprovado | aprovado com ressalvas | reprovado>
(aprovado com ressalvas só se nenhum bloqueante ficar aberto)
```

## Resultados (preencher ao receber, com o relatório integral, como devolvido)

| Auditor | Modelo e data | Link da conversa | Veredito |
|---|---|---|---|
| GPT | | | |
| Gemini | | | |
| Sabiá | | | |

Decisão pela regra acima: (preencher)

## Rodada 1: reprovada (registrada em 15/12/2026, ~15h00 em Brasília, no branch `proposta/desvio-v2`)

Três textos colados pelo autor em 15/12/2026, sobre o commit `4081e8b` do branch `proposta/desvio-registradores`, pelo
pedido fixo acima. **Os três reprovam.** Pela regra fixada, o branch `proposta/desvio-registradores` **não entra na main**
e fica como histórico (último commit `68362799b4e63f3e97f76cae550de83690fd2845`); os kits da PAP-01 e da LTS-01 seguem
sem divulgação. A versão corrigida é o desvio consolidado do branch `proposta/desvio-v2` (PAP-01 D7, LTS-01 D4), que
passa por uma rodada nova com os três.

| Auditor | Link da conversa | Veredito | SHA-256 do texto colado abaixo (arquivo como recebido) |
|---|---|---|---|
| GPT (OpenAI) | https://chatgpt.com/share/6b218847-15ac-83e9-a8b7-64f53695ef44 | reprovado (B1–B16; R1–R9) | `5004a2b02eb2403d41b39abe8035853cf17a60282e53ad298529d4de99f08721` |
| Gemini (Google) | https://gemini.google.com/share/d/1mVpXnJk2nABiRfKJB20GKmqPabUpq1tX?usp=sharing | reprovado (5 bloqueantes; 4 ressalvas) | `c7c0167098bd7e1a044fd36fc76ce1c6b8fca15325576cb0789afc0816620b45` |
| Sabiá (Maritaca AI) | https://chat.maritaca.ai/shared/TYaqbSp5-O8dKQHC | reprovado (2 bloqueantes; 5 ressalvas) | `2e2446068e364b21bcafcb2528cb88ecec3594c9aa0cfa8308c037904c77bfd7` |

**Atribuição confirmada pelo autor** (acréscimo de 15/12/2026, ~15h30): o texto com B1–B16 é do GPT; o de 5
bloqueantes, que começa com "Regra de Ex Falso", é do Gemini; o de 2 bloqueantes, que começa com "Recepção sob controle
de uma só pessoa", é do Sabiá. (Na primeira versão deste registro, ~15h00, a atribuição Gemini/Sabiá tinha sido feita
pelo estilo e marcada "a confirmar"; coincide com a confirmação.) Links informados pelo autor às 15h35 do mesmo dia (na tabela acima; antes disso o registro dizia "não guardados").
Conferência contra as conversas (15/12/2026, ~15h40): a leitura automática daqui não trouxe o conteúdo das páginas (elas
só mostram a conversa com JavaScript); o autor copiou de novo os três textos diretamente das conversas dos links, às 15h37,
e as três cópias são **idênticas byte a byte** aos textos registrados abaixo (mesmo SHA-256). Limite: a cópia nova também
foi feita pelo autor; ninguém de fora abriu os links ainda.

**Conferência pelo navegador (15/12/2026, ~15h40; Claude, no navegador do app do autor, sem login nos três serviços).**
Cada link foi aberto; do texto da página tirou-se a resposta do modelo (do primeiro "BLOQUEANTES" da resposta até
"VEREDITO: reprovado") e comparou-se com o texto registrado abaixo depois da mesma normalização nos dois lados: só se
tiram espaços e quebras de linha, `*`, crases, `#` de título e marcadores de lista no começo da linha (`-`, `•` e, no
Sabiá, a numeração `1)`/`1.`, que a página mostra fora do texto). Nenhum outro caractere é tocado.

| Auditor | Resultado | SHA-256 do texto normalizado (página = registro) |
|---|---|---|
| GPT | **abre e bate** (18.897 caracteres normalizados, idênticos) | `41c20b1b1748063286e3f2dc3567adf7e6157ac696e14b22602f0748ddfe3460` |
| Gemini | **não abre**: duas tentativas com o link exato; as duas redirecionam para `https://gemini.google.com/app` ("Olá, eu sou o Gemini. Por onde começamos?", botão "Fazer login"), sem a conversa. Não conferido. | — |
| Sabiá | **abre e bate** (6.831 caracteres normalizados, idênticos) | `30084b3ea47338a37980bb1db42b5e91ec2697cb19d69afa34fe67ce61ba82cd` |

O texto registrado não mudou. O do Gemini continua conferido só pela cópia que o autor tirou da conversa (acima). Motivo, informado pelo autor às 15h42: a conversa do
Gemini foi feita na conta institucional da UNIFESP (Google Workspace), e o link compartilhado dessas contas só abre para
quem está logado no mesmo domínio. É o mesmo limite já visto na TETO-01 (entrega da manhã de 10/12/2026, conta
institucional, link que não abre fora da instituição).

Os textos vão abaixo inteiros, sem alteração, entre as linhas `~~~~` (que não fazem parte deles). O hash é do arquivo
como recebido.

### GPT — texto integral

~~~~text
BLOQUEANTES

**B1 — O registro encadeado não garante a ordem nem a completude das entregas.**

- **Trecho exato:** D6/D3 (i), “as linhas do kit no registro e os `recebimentos` do item são os mesmos, nos dois sentidos”. AUDITAR, Integridade, “O arquivo só aceita acréscimo: mudar uma linha antiga quebra a cadeia e o validador recusa.”
- **Caminho de falha:** chegam, nesta ordem, FIEL, FIEL, MAIS FORTE, FIEL, MAIS FRACO. O resultado seria contestado. Quem registra retém a terceira entrega e registra as três FIEL primeiro, produzindo confirmação. Pode omitir a entrega dos dois registros simultaneamente. Pode também recalcular toda a cadeia posterior a uma alteração, se não houver compromisso anterior preservado independentemente. As 72 horas permitem conhecer entregas posteriores antes de publicar as anteriores. A limitação declarada reconhece a omissão e o controle da planilha, mas superestima o que a cadeia prova.
- **Correção proposta:** ingresso automático, com recibo enviado diretamente ao participante, identificador único, carimbo independente e compromisso público imediatamente verificável. Fixar externamente os estados sucessivos da cadeia. Conciliar os recebimentos antes do fechamento definitivo, com prazo para contestar omissões.

**B2 — A validade continua dependendo de decisões humanas, sem revisão eficaz antes do fechamento.**

- **Trecho exato:** D6/D3 (b), “Uma entrega é voto válido se, e só se, cada item abaixo vale”; “a conferência é feita por `scripts/validate.py` sobre os campos registrados”; (f), “Item decidido não reabre.”
- **Caminho de falha:** quem registra recebe uma terceira confirmação ou refutação decisiva. Pode declarar que o link não abriu, que encontrou sinal de busca, que a justificativa estava ausente ou que uma declaração era contraditória. Pode conferir um link imediatamente e outro depois de ficar indisponível. O script recebe campos preenchidos por essa pessoa. Quando os textos finalmente ficam públicos, a decisão já é irreversível. A mesma possibilidade existe para um agente de IA responsável pelo registro.
- **Correção proposta:** preservar automaticamente a conversa no recebimento, especificar tentativas e prazos de acesso, publicar os dados necessários à reprodução da validação e exigir conferência independente das exclusões. Instituir fechamento provisório e prazo para corrigir erros objetivos de registro, preservando a proibição de veto matemático.

**B3 — Uma entrega inválida pode impedir um voto válido e a regra de repetição é contraditória.**

- **Trecho exato:** D6/D3 (b) 6, “vale a primeira recebida; as seguintes são inválidas”; (d), “Entregas inválidas não ocupam vaga, não contam e não influenciam nada”; (k) 2, “pode refazer em outro assistente, nas condições de AUDITAR, item 3a.”
- **Caminho de falha:** uma pessoa entrega um link oculto antes de ver a etapa 2 e depois entrega uma conversa verificável. O item 3a permite refazer, mas (b) 6 invalida a segunda entrega. Uma entrega inválida em nome de terceiro também pode bloquear esse terceiro. No sentido inverso, permitir tentativas ilimitadas antes da etapa 2 deixa o leitor experimentar vários modelos e entregar apenas o veredito desejado. Basta abandonar as respostas desfavoráveis antes da etapa 2.
- **Correção proposta:** distinguir tentativa, entrega e voto. Registrar o início da tentativa antes da resposta, vincular a pessoa ao item e fixar quais falhas técnicas permitem repetição. Proibir a escolha entre respostas já obtidas. Aplicar a regra por item, independentemente de língua, versão, conta ou assistente. Uniformizar também a pergunta complementar do 3a com a proibição de perguntar em (b) 3.

**B4 — Identidade e independência insuficientes permitem fabricar um quórum.**

- **Trecho exato:** D6/D3 (i) 9, “a mesma pessoa é reconhecida também pelo nome normalizado”; “o mantenedor (autor do Faros) nunca é externo”.
- **Caminho de falha:** uma pessoa usa três nomes e contas, produz três conversas concordantes e decide o item. O mantenedor pode fazer o mesmo por intermediários. Não há exigência explícita de unicidade da conversa ou de vínculo verificável entre participante e conversa. Dois homônimos reais também podem ser tratados como uma pessoa. As limitações reconhecem parte desses riscos, mas eles alcançam diretamente o quórum mínimo.
- **Correção proposta:** autenticar participantes previamente, com verificação independente de unicidade, preservar identificadores públicos pseudônimos, rejeitar reutilização da mesma conversa e estabelecer procedimento para homônimos. Selecionar ou distribuir leitores independentemente do autor e declarar vínculos e coordenação.

**B5 — A ordem de chegada continua sendo um instrumento de seleção do resultado.**

- **Trecho exato:** D6/D3 (d), “Contam os primeiros votos **válidos** pelo carimbo de recebimento”; “empate exato, pela ordem do SHA-256 da entrega”.
- **Caminho de falha:** com três FIEL e dois MAIS FORTE, a ordem FIEL–FIEL–FIEL decide FIEL. A ordem FIEL–MAIS FORTE–FIEL–MAIS FORTE–FIEL produz contestado. Três leitores combinados podem entregar primeiro. Quem conhece os votos pode acelerar convites ou retardar interessados. Em empate, um participante que consiga variar o texto ou o link pode procurar um hash mais favorável. Não há regra suficiente para carimbos idênticos com hashes idênticos.
- **Correção proposta:** pré-alocar aleatoriamente leitores e suplentes, fixar a ordem antes das respostas e estabelecer prazos individuais. Se a coleta continuar aberta, sortear a ordem após um período fixo de recebimento, com aleatoriedade futura verificável. Fixar também a precisão do carimbo, o instante final, o fuso e o tratamento de entregas tardias e duplicadas.

**B6 — O compromisso publicado pode proteger apenas o endereço da conversa.**

- **Trecho exato:** D6/D3 (e), “O texto da entrega começa pelo link da conversa, o que impede adivinhar o hash”; (j) 1, “a entrega é o link da conversa compartilhada”.
- **Caminho de falha:** se a entrega contém apenas o link, seu SHA-256 compromete o endereço. Uma conversa posteriormente indisponível, uma transcrição incorreta ou uma alteração do conteúdo acessível por esse endereço não são detectadas pelo hash do endereço. O hash da transcrição mencionado em AUDITAR pode ser produzido posteriormente por quem registra. Além disso, uma issue pública contendo a entrega expõe diretamente o link durante a coleta.
- **Correção proposta:** capturar e comprometer no recebimento o conteúdo integral da conversa, anexos, declarações e metadados relevantes, com serialização definida e segredo aleatório individual revelado no fechamento. Proibir entregas por issues públicas durante a coleta cega. Preservar cópia independente para reprodução.

**B7 — A igualdade da primeira mensagem permite alterações matemáticas e acréscimos de instruções.**

- **Trecho exato:** D6/D3 (j) 1, “a **primeira mensagem da pessoa no link é igual ao texto do kit**”; “só letras e dígitos, em NFC; nada antes nem depois”.
- **Caminho de falha:** `n < 10`, `n > 10` e `n ≤ 10` têm a mesma sequência de letras e dígitos. O mesmo ocorre com `x = y` e `x ≠ y`, ou `P ∧ Q` e `P ∨ Q`. É possível alterar o enunciado e preservar a comparação e o código copiado do kit. Também é possível mudar comentários, delimitadores e separação de palavras. A primeira mensagem correta ainda admite instruções posteriores antes de uma resposta decisiva, se a sequência completa não for exigida.
- **Correção proposta:** comparação integral do texto, preservando operadores, pontuação e espaços semanticamente relevantes, com normalização mínima especificada. Exigir que a primeira resposta completa à primeira mensagem seja a que vota, sem intervenção intermediária. Conferir o nome do PDF como metadado separado. Declarar expressamente o risco residual de instruções privadas e respostas regeneradas.

**B8 — As três âncoras não autenticam o PDF apresentado ao modelo.**

- **Trecho exato:** D6 (i) 11, “as 3 âncoras do PDF [...] conferem”; (j) 2, “o SHA-256 das 8 palavras seguintes, normalizadas”.
- **Caminho de falha:** um leitor preserva os três trechos e altera uma hipótese do teorema em outra passagem. Pode também manter as páginas visíveis e alterar a camada textual utilizada pelo assistente. As âncoras passam. Mesmo a página efetivamente consultada não é demonstrada pela reprodução das oito palavras. AUDITAR reconhece a substituição parcial, mas a consequência é permitir votos sobre objetos diferentes.
- **Correção proposta:** verificar o SHA-256 dos bytes efetivamente anexados contra o PDF fixado, por um fluxo que vincule o arquivo à conversa. Se isso for impossível, oferecer o texto necessário em formato integralmente conferível ou separar essas leituras da análise confirmatória. Manter as âncoras como controle complementar.

**B9 — O código por língua não fixa uma versão comum de todo o procedimento.**

- **Trecho exato:** D6/D3 (i) 12, “o mesmo código de kit (um por língua) que os outros votos válidos do item”; D6 (j) 1, “As perguntas finais ficam no texto da etapa 2 e não entram no código do kit”.
- **Caminho de falha:** uma versão portuguesa anterior e uma inglesa posterior podem coexistir, cada qual com um único código. Ainda é possível mudar declarações que determinam a validade sem mudar o código. Se chegam duas versões conflitantes na mesma língua, a regra circular de igualdade entre votos válidos não determina, por si, qual conjunto preservar.
- **Correção proposta:** publicar antes da abertura um manifesto único por item, com todos os códigos autorizados por língua, equivalência revisada, versão das perguntas finais, anexos e regras de validação. Conferir cada entrega contra esse manifesto.

**B10 — A regra de vácuo é incompatível com a tabela de categorias.**

- **Trecho exato:** D6/D3 (a), “OUTRO PROBLEMA = as duas falham (diferença concreta)”; (g), “Uma implicação que só vale porque um dos enunciados tem hipóteses que nunca se satisfazem, ou porque um deles é falso, não conta como implicação. Nesse caso a categoria é OUTRO PROBLEMA”.
- **Caminho de falha:** considere dois enunciados estruturalmente idênticos e falsos. Cada um implica o outro por identidade, independentemente da falsidade. Considere agora dois enunciados com a mesma hipótese impossível e a mesma conclusão. A correspondência estrutural continua existindo. Um leitor pode marcar FIEL e outro OUTRO PROBLEMA. Além disso, se apenas uma direção for descartada por vácuo e a outra sobreviver, (a) exige MAIS FRACO ou MAIS FORTE, enquanto (g) exige OUTRO PROBLEMA. Isso pode invalidar mecanicamente uma justificativa correta. Na LTS, uma conjectura falsa pode justamente ser objeto de refutação legítima.
- **Correção proposta:** definir a implicação estrutural independentemente do valor de verdade. Exigir evidência específica da vacuidade e distinguir vacuidade introduzida pela formalização de vacuidade compartilhada. Fixar uma tabela completa para as duas direções, inclusive quando apenas uma depende de vácuo. Se OUTRO PROBLEMA tiver precedência especial, adaptar expressamente (a) e (b) 7.

**B11 — O quórum por categoria cria assimetria no desfecho binário e seleção na taxa.**

- **Trecho exato:** D6/D3 (c), “Categorias diferentes nunca se somam”; “Contestado entra na conta do relatório junto com sem quórum (fora de m).”
- **Caminho de falha:** cinco leitores rejeitam a fidelidade, dois por MAIS FRACO, dois por MAIS FORTE e um por OUTRO PROBLEMA. O item desaparece de `m`. Cinco leitores favoráveis, divididos entre FIEL e FIEL, COM RESSALVAS, confirmam o item. Mesmo quatro rejeições contra uma confirmação podem desaparecer por divergência sobre o subtipo. Um grupo pode bloquear uma refutação escolhendo subtipos diferentes. A regra é simétrica entre as quatro categorias, mas assimétrica entre os dois lados da taxa publicada.
- **Correção proposta:** separar o quórum binário de fidelidade do quórum para diagnosticar a categoria, permitindo “não fiel, categoria contestada”. Se a concordância exata for o próprio objeto do estudo, reformular a estimativa principal e publicar também os resultados binários, inclusive os excluídos, sem interpretar `k/m` como taxa geral de erro. Manter V0 sem decisão e V2 somente com o quórum pertinente.

**B12 — A condição de família e o fechamento têm comandos incompatíveis.**

- **Trecho exato:** D6/D3 (i), “sem isso o item segue aberto (até o 5º voto válido e, depois, até o prazo)”; AUDITAR, registro por hash, “o item fecha quando os 3 primeiros válidos estão na mesma categoria, quando há 5 válidos, ou no prazo”.
- **Caminho de falha:** se o Claude voltar a ser admitido, três FIEL Claude fecham o item segundo AUDITAR, mas não segundo (i). Quatro FIEL Claude e um MAIS FORTE de outra família atingem o quórum numérico sem satisfazer o requisito familiar. O quinto voto ora fecha, ora mantém aberto um item que não pode receber novo voto decisivo. Já três FIEL do mesmo modelo não Claude decidem normalmente, inclusive hoje.
- **Correção proposta:** estabelecer uma única tabela de estados para cada janela, incluindo ausência da família exigida, fechamento e publicação. Se a intenção é evitar erro comum de família, exigir ao menos duas famílias distintas entre os concordantes. A condição atual protege exclusivamente contra unanimidade Claude e fica redundante enquanto (k) vigorar.

**B13 — O plano da PAP-01 classifica incorretamente as falhas de substituição.**

- **Trecho exato:** D6 (j) 3, “**fonte inacessível** (falhas (b) e (d): obra não obtida ou sem fonte que o leitor possa abrir)”.
- **Caminho de falha:** na seção 5, (b) significa presença de axioma adicional, (d) significa impossibilidade de fornecer o enunciado e (e) significa impossibilidade de o auditor obter a obra. A falha (a), declaração inexistente, também ficou sem desfecho. Assim, a lista que promete exatamente um resultado por original não é completa. Um item com problema formal pode ser publicado como dificuldade de acesso à fonte.
- **Correção proposta:** mapear explicitamente (a) a (e), separar problemas formais de problemas de acesso e fixar precedência quando coexistirem. Conferir novamente a classificação dos dez originais antes da abertura. A separação dos substitutos e os limites sobre dez originais devem ser preservados.

**B14 — A ambiguidade pode excluir seletivamente itens e há uma lacuna entre o primeiro voto e o resultado.**

- **Trecho exato:** D6 (j) 4 e D3 (j) 3, “registrada no repositório antes do primeiro voto do item”; “fora da taxa (fora de m)”; D6 (j) 5 e D3 (j) 4, “Nada reverte”.
- **Caminho de falha:** o autor conhece o Lean, as fontes e eventualmente resultados de ensaios antes do primeiro voto oficial. Pode registrar uma ambiguidade plausível em um caso desfavorável e deixar de procurar a mesma ambiguidade em outro. Mesmo que todas as leituras posteriores concordem independentemente da escolha, o item fica fora da taxa. Se a ambiguidade surge após o primeiro voto e antes do resultado, nenhum dos dois comandos temporais resolve expressamente o caso. Na LTS, permanece ainda a regra anterior da seção 5 de substituir uma conjectura que não possa ser identificada de modo único.
- **Correção proposta:** congelar simultaneamente a classificação de todos os itens antes da abertura da coleta, com avaliação independente e critérios documentados. Definir a distinção entre falha de identificação, ambiguidade e dificuldade interpretativa. Qualquer descoberta posterior ao congelamento deve receber o mesmo tratamento, independentemente do resultado. Publicar análise de sensibilidade incluindo os ambíguos e esclarecer expressamente a substituição na LTS.

**B15 — A revisão não Claude pode ser meramente formal e não tem efeito decisório definido.**

- **Trecho exato:** PROTOCOLO, Uso de IA e conflitos, “só valem depois de revisados por ao menos uma família de modelos que não seja Claude **(ou por uma pessoa sem IA)**”; D6 (j) 8 e D3 (j) 6, “só valem com revisão de ao menos uma família não Claude”.
- **Caminho de falha:** uma revisão desfavorável pode ser registrada e satisfazer literalmente a exigência de revisão. O operador pode solicitar várias avaliações e apresentar só a favorável. A alternativa de pessoa sem IA aparece em um documento e é omitida nos outros. Na PAP, a exigência de impedir a abertura do kit não resolve diretamente os originais excluídos que nunca terão kit aberto. O caso A2 é especialmente sensível porque a preparação não foi inteiramente cega.
- **Correção proposta:** exigir parecer favorável explícito ou procedimento predeterminado de solução de divergências. Registrar todas as tentativas e pareceres, com material revisado identificado por hash, inclusive exclusões, substituições sem kit e acréscimos posteriores. Uniformizar a alternativa humana. Preservar para o próprio desvio a aprovação unânime já exigida.

**B16 — A exclusão do Claude excede a regra de verificabilidade e sua revogação não está operacionalizada.**

- **Trecho exato:** D6/D3 (k) 2, “entrega feita no Claude não conta”; “verificado por um novo ensaio registrado, com data, antes de a primeira entrega no Claude ser aceita”.
- **Caminho de falha:** uma conversa Claude que exponha integralmente um kit curto pode satisfazer (j) e ser recusada por (k). Inversamente, um ensaio bem-sucedido com um kit curto não demonstra que outros kits, contas ou interfaces mostrarão o texto. O registro datado não recebe formato obrigatório, critério de sucesso, responsável independente nem vínculo explícito com a validação de cada entrega. A exigência adicional de ensaio também não é aplicada simetricamente aos demais assistentes. Um único teste com PAP-A8 não estabelece a condição universal.
- **Correção proposta:** determinar a elegibilidade pela visibilidade efetiva de cada conversa, para todos os assistentes. Se houver suspensão preventiva por plataforma, aplicar a mesma política a todas, com ensaio público reproduzível, link, data verificável, versão, kit, critérios e condição automática de reativação. A aprovação do ensaio nunca deve dispensar a conferência individual. Esclarecer se os quatro nomes são recomendações ou lista fechada.

RESSALVAS

**R1 — A simetria de justificativa é formal.** D6/D3 (a) exige duas linhas de todos, o que melhora a regra anterior. Contudo, FIEL exige dois argumentos positivos, as categorias intermediárias exigem um argumento e uma diferença, e OUTRO PROBLEMA exige duas diferenças que podem decorrer do mesmo fato. Uma resposta como “VALE, por definição” evidencia a dificuldade de verificar mecanicamente a existência de argumento. Especificar campos mínimos e exemplos-limite para todos, separando conformidade formal de qualidade matemática.

**R2 — A coleta tem cegueira parcial.** Com link imprevisível e privado, o SHA-256 não permite simplesmente experimentar quatro categorias e descobrir o voto. A afirmação “impede adivinhar o hash” é excessiva se o link for conhecido ou compartilhado. Carimbos, kit, quantidade de entradas e permanência do item aberto permitem inferências. Três recebimentos sem fechamento podem sugerir divergência, invalidação ou atraso. Quem registra continua conhecendo o conteúdo. Declarar essas limitações e, se possível, publicar compromissos em lotes sem identificação pública imediata do item.

**R3 — A publicação integral exige compatibilização com autorização.** A promessa de publicar todas as entregas, inclusive inválidas, pode conflitar com a ausência de autorização para publicar nomes e links nas declarações referenciadas por (b). Fixar previamente consentimento, anonimização, tratamento de dados incidentais e forma de verificar o compromisso quando houver conteúdo que não possa ser divulgado.

**R4 — O tratamento estatístico precisa de ajustes complementares.** Os limites `k/10` a `(k + u)/10` da PAP são adequados como extremos descritivos quando `u = 10 − m` e se considera possível atribuir fidelidade aos não decididos. Não são intervalos de confiança. Definir `m = 0`, distinguir os casos sem objeto identificável e evitar interpretar Clopper–Pearson sobre os decididos como garantia de cobertura para a população inteira sob exclusão seletiva e leitores correlacionados. Na LTS, explicitar a inclusão das fontes ambíguas nos extremos de sensibilidade e no encerramento do estudo.

**R5 — A retirada dos comentários na LTS é defensável, com efeito potencial nos dois sentidos.** Ela reduz indução por alegações de equivalência e autoria, mas também retira explicações legítimas de convenções e índices. Pode aumentar votos de divergência ou NÃO SEI. Não há evidência suficiente para atribuir um favorecimento líquido a uma categoria. Verificar preservação dos tokens e da estrutura Lean, inclusive comentários aninhados, literais e separadores. Relatar sistematicamente quantas leituras mudariam após a etapa 2, sem alterar o voto.

**R6 — O mesmo vale para a composição dos assistentes.** Restringir os modelos altera a população efetiva de leitores assistidos e pode alterar padrões de erro, especialmente quando parte das formalizações foi produzida por Claude. Os anexos não demonstram qual categoria seria favorecida. Publicar distribuição por família, versão, idioma, recusas e categoria, com análise de sensibilidade por família. Esclarecer a compatibilidade com “usam o assistente que quiserem”, no PROTOCOLO.

**R7 — “O que não muda” precisa ser consolidado.** Os dois desvios têm núcleo equivalente e adaptações pertinentes. Os prazos e limiares numéricos são preservados. O material da LTS muda por exceção expressa em (j) 2. Na PAP, mudam o cartão, as âncoras, o fluxo e o papel analítico dos substitutos. A suspensão da comunicação de refutações também altera o conteúdo da etapa 2. Substituir a declaração ampla de invariância por uma lista consolidada das alterações e respectivas precedências.

**R8 — A marca de vácuo deve permanecer separada da pergunta descritiva.** A LTS faz essa distinção expressamente. Na PAP, a seção 8 anterior diz que `trivial` pode ser anotado, mas não é relatado, enquanto (g) exige relato por voto. Explicitar que `trivial_vacuo` é um campo independente e obrigatório quando aplicável.

**R9 — A anterioridade aos votos é declarada, mas não comprovada independentemente.** Os quatro anexos são coerentes quanto à cronologia de 15/12/2026. O ensaio do autor às 10h25 é expressamente excluído da contagem e antecede (k). Não encontrei evidência de voto oficial anterior. Contudo, os arquivos de entradas, a planilha, o registro encadeado, os históricos e os scripts citados não foram anexados. Não pude confirmar independentemente a inexistência de recebimentos nem a implementação das regras. Preservar evidência externa datada do estado inicial e distinguir ausência de votos oficiais de ausência de exposição a respostas experimentais.

VEREDITO: reprovado
~~~~

### Gemini — texto integral

~~~~text
BLOQUEANTES

1. **Regra de Ex Falso / Vácuo classifica refutações fiéis como `OUTRO PROBLEMA` e contraria a implicação estrutural**
* **Trecho exato:**
* LTS-01, D3, item `(g)`: *"Uma implicação que só vale porque um dos enunciados tem hipóteses que nunca se satisfazem, ou porque um deles é falso, não conta como implicação. Nesse caso a categoria é OUTRO PROBLEMA, e o voto leva a marca **trivial** (no registro, `trivial_vacuo: true`; no kit, a linha `VÁCUO: SIM`). O exemplo da seção 7 'um caso degenerado que torna o Lean vazio' em MAIS FRACO passa para OUTRO PROBLEMA com essa marca."*


* PAP-01, D6, item `(g)`: *"Uma implicação que só vale porque um dos enunciados tem hipóteses que nunca se satisfazem, ou porque um deles é falso, não conta como implicação. Nesse caso a categoria é OUTRO PROBLEMA, e o voto leva a marca **trivial** (no registro, `trivial_vacuo: true`; no kit, a linha `VACUOUS: YES`). O exemplo da seção 7 'hipótese que torna o Lean vazio' em MAIS FRACO passa para OUTRO PROBLEMA com essa marca."*




* **Caminho concreto de falha:**
* *Falsidade do enunciado (`"ou porque um deles é falso"`):* Ambos os pré-registros incluem conjecturas/teoremas refutados (seção 7: *"as categorias de fidelidade valem para o enunciado, seja qual for o sentido do resultado (prova ou refutação)"*) e definem fidelidade por **implicação estrutural** (sem depender de o enunciado ser verdadeiro ou falso). Se uma conjectura falsa $C$ for formalizada de modo exatamente fiel em Lean ($L$, também falso), a cláusula *"ou porque um deles é falso, não conta como implicação"* instrui o leitor ou a IA a rejeitar a implicação e votar `OUTRO PROBLEMA` com `VÁCUO: SIM`, contaminando a taxa $k/m$ ao contar formalizações fiéis de enunciados refutados como erro de formalização. Além disso, exige que o leitor julgue na Etapa 1 se um enunciado é falso sem acesso à prova ou refutação.


* *Vácuo unilateral reclassificado para `OUTRO PROBLEMA`:* Quando apenas o Lean $L$ tem hipóteses vazias (ex.: `False → Q`) e o enunciado original $C$ não é vazio (`Q`), a implicação estrutural $C \Rightarrow L$ **vale** (de `Q` segue `False → Q` sem usar a falsidade de `Q`), enquanto $L \Rightarrow C$ **falha**. Pela definição estrutural da seção 7, isso é `MAIS FRACO` (como constava originalmente), não `OUTRO PROBLEMA`. Forçar `OUTRO PROBLEMA` obriga o leitor a preencher `CONJECTURA ⇒ LEAN: FALHA` (matematicamente falso) e faz com que qualquer voto coerente que marque `MAIS FRACO` com `VÁCUO: SIM` seja mecanicamente invalidado pelo item `(b)7`.




* **Correção proposta:** Remover `"ou porque um deles é falso"` do item `(g)` (restringindo a regra apenas a hipóteses vazias/contraditórias que tornam um dos enunciados vacuamente verdadeiro) e alinhar a classificação à implicação estrutural: se apenas o Lean é vazio e o original não é, a categoria é `MAIS FRACO` (`CONJECTURA ⇒ LEAN: VALE`, `LEAN ⇒ CONJECTURA: FALHA`, `VÁCUO: SIM`); se apenas o original é vazio e o Lean não é, a categoria é `MAIS FORTE`; `OUTRO PROBLEMA` aplica-se apenas quando ambos são vazios sem equivalência ou quando nenhuma implicação estrutural vale. Ajustar o item `(b)7` para aceitar `VÁCUO: SIM` com `MAIS FRACO`, `MAIS FORTE` ou `OUTRO PROBLEMA` conforme a direção do vácuo.


2. **Assimetria estrutural no quórum por categoria (`(c)`) subestima sistematicamente itens não fiéis no estimador $k/m$**
* **Trecho exato:**
* LTS-01, D3, item `(c)` e PAP-01, D6, item `(c)`: *"Decisão só com 3 de 3 ou 4 de 5 votos válidos na mesma categoria. Categorias: FIEL, MAIS FRACO, MAIS FORTE, OUTRO PROBLEMA. Os 3 primeiros votos válidos na mesma categoria decidem; se não, os 5 primeiros com 4 na mesma categoria decidem; 5 válidos sem 4 iguais = **contestado**; prazo sem decisão = **sem quórum**. Categorias diferentes nunca se somam. FIEL decidida = item confirmado; outra categoria decidida = item refutado, com essa categoria (`categoria_decidida`). Contestado entra na conta do relatório junto com sem quórum (fora de m)."*




* **Caminho concreto de falha:** A pergunta principal dos estudos (seção 1) e o estimador estatístico (seção 9, $k$ itens decididos como não fiéis entre $m$ decididos) são binários (`FIEL` vs. `NÃO FIEL`). No entanto, `(c)` agrupa `FIEL` e `FIEL, COM RESSALVAS` numa única categoria (`FIEL`), enquanto divide `NÃO FIEL` em 3 categorias mutuamente exclusivas (`MAIS FRACO`, `MAIS FORTE`, `OUTRO PROBLEMA`) que nunca se somam. Leitores sem especialização e agentes de IA frequentemente divergem sobre o subtipo de erro (por exemplo, invertendo a direção da implicação entre `MAIS FRACO` e `MAIS FORTE`, ou divergindo entre `MAIS FRACO` e `OUTRO PROBLEMA`). Se 3 de 3 ou 5 de 5 leitores concordarem integralmente que o Lean **não é fiel** (ex.: 2 `MAIS FRACO`, 2 `MAIS FORTE`, 1 `OUTRO PROBLEMA`, e 0 `FIEL`), o item é declarado `contestado` e excluído de $k$ e de $m$, enquanto qualquer concordância de 3/3 em `FIEL` (mesmo misturando `FIEL` e `FIEL, COM RESSALVAS`) é contada em $m - k$. Isso introduz um viés sistemático para baixo na taxa $k/m$.


* **Correção proposta:** Definir o quórum de decisão (3 de 3 ou 4 de 5) no nível binário **fiel** (`FIEL`, incluindo `FIEL, COM RESSALVAS`) vs. **não fiel** (soma de `MAIS FRACO`, `MAIS FORTE` e `OUTRO PROBLEMA`) para decidir o estado do item (`confirmado` vs. `refutado`, entrando em $m$ e $k$). Quando o item for decidido como `refutado`, registrar `categoria_decidida` específica apenas se uma das três subcategorias atingir 3 de 3 ou 4 de 5; caso contrário, registrar `categoria_decidida: nao_fiel_sem_consenso_subcategoria` e publicar as categorias individuais lado a lado.


3. **Vazamento do estado da coleta pela contagem de `recebimentos` em aberto (`(e)`) e fechamento imediato sem janela mínima (`(d)`)**
* **Trecho exato:**
* LTS-01, D3, item `(e)` e PAP-01, D6, item `(e)`: *"Ao receber uma entrega (válida ou não), publica-se na afirmação só o SHA-256 do texto da entrega e o carimbo (`recebimentos`), em até 72 horas. (...) Nada mais do item é publicado enquanto ele está aberto: nem voto, nem categoria, nem validade, nem motivo. (...) O site continua sem mostrar contagem."*


* LTS-01, D3, item `(d)` e PAP-01, D6, item `(d)`: *"Decidem os 3 primeiros válidos na mesma categoria"* / *"Votos válidos recebidos depois da janela que decidiu ficam registrados e não contam."*




* **Caminho concreto de falha:**
* *Vazamento pela contagem pública de `recebimentos`:* Embora o site oculte a contagem, publicar cada hash e carimbo na lista `recebimentos` da entrada no repositório enquanto o item está aberto revela a qualquer leitor subsequente (ou agente que consulte o repositório) quantas entregas já foram recebidas. Se um item exibe 3 ou 4 `recebimentos` publicados há mais de 72 horas e permanece aberto, os leitores seguintes inferem imediatamente que não houve unanimidade (3 de 3) nos primeiros votos — quebrando a cegueira e alertando os leitores #4 e #5 a procurar divergências que não buscariam num item comum.


* *Corrida para fechamento prematuro:* Como não há janela mínima de coleta e o item fecha irrevogavelmente (`(f)`) assim que chega o 3º voto válido concordante, um grupo coordenado (ou alguém criando 3 identidades/contas distintas, limitação declarada do identificador `P0000`) pode submeter 3 votos em minutos logo após a abertura do kit e encerrar o item antes que leitores independentes participem.




* **Correção proposta:** (1) Não publicar a lista de `recebimentos` separada por item aberto (registrar apenas num manifesto agregado global do projeto sem associar ao identificador do item antes do fechamento, ou publicar os hashes individuais por item somente no fechamento junto com os textos); e (2) estabelecer uma janela mínima de coleta (por exemplo, 7 dias após a abertura do kit) antes de encerrar um item por quórum de 3 de 3, mantendo a ordem cronológica dos carimbos para definir quais votos válidos ocupam as vagas 1 a 3.


4. **`scripts/conferir_colado.py` descarta símbolos matemáticos e operadores lógicos (`(i)11`, `(j)1` e AUDITAR)**
* **Trecho exato:**
* LTS-01, D3, item `(j)1` e PAP-01, D6, item `(j)1`: *"a **primeira mensagem da pessoa no link é igual ao texto do kit** ('Copiar tudo'), conferida por `scripts/conferir_colado.py` (só letras e dígitos, em NFC; nada antes nem depois; a única linha que sai da comparação é o nome do PDF anexado, no kit com PDF);"*


* AUDITAR.md, "Integridade das entregas", item 3: *"o script compara só letras e dígitos, em NFC, e imprime o SHA-256 dela."*




* **Caminho concreto de falha:** Ao comparar apenas letras e dígitos (`só letras e dígitos`), o script ignora **todos os operadores matemáticos, lógicos e relacionais** (`=`, `≠`, `<`, `>`, `≤`, `≥`, `¬`, `∧`, `∨`, `→`, `↔`, `∀`, `∃`, `+`, `-`, `*`, `/`, parênteses). Um leitor mal-intencionado (ou um erro de edição antes de enviar) pode alterar o código Lean ou o enunciado colado — trocando `=` por `≠`, `<` por `>`, `→` por `↔`, ou removendo `¬` — fazendo a IA auditar um enunciado adulterado e inverter o voto, enquanto `conferir_colado.py` aprova a entrega como `colado_conferido: true` porque letras e dígitos permaneceram intactos. Além disso, o script confere apenas a primeira mensagem da pessoa, sem verificar mecanicamente que não foram enviadas outras mensagens da pessoa antes do Texto 2.


* **Correção proposta:** Alterar `scripts/conferir_colado.py` para normalizar apenas espaços em branco, quebras de linha, marcadores básicos de formatação Markdown (```, `*`, `#`) e aspas tipográficas (`“` `”` `‘` `’` → `"` `'`), **preservando todos os símbolos matemáticos, operadores lógicos e pontuação** em NFC, e exigir na transcrição estruturada que exista exatamente uma mensagem da pessoa antes do Texto 2.


5. **Contradição entre o item 3a do AUDITAR ("quem registra pergunta por todas as tentativas anteriores") e a proibição de contato durante a coleta (`(b)3` e AUDITAR)**
* **Trecho exato:**
* LTS-01, D3, item `(b)3` e PAP-01, D6, item `(b)3`: *"declarações de cegueira que dão 'cega' pela tabela do AUDITAR, itens 5 e 6; qualquer combinação fora da tabela é inválida, **sem pergunta à pessoa**;"*


* LTS-01, D3, item `(i)` e PAP-01, D6, item `(i)`: *"Uma entrega refeita depois de a pessoa ter visto a etapa 2 de qualquer tentativa anterior do mesmo kit é inválida (AUDITAR, item 3a)."*


* AUDITAR.md, item 3a: *"quando houver qualquer sinal de tentativa anterior (resposta, fato informado por quem acompanhou, entrega anterior no `ENTREGAS.tsv`), quem registra pergunta por todas as tentativas anteriores, inclusive as que não contaram, e anota a resposta; sem resposta, a entrega não conta."*




* **Caminho concreto de falha:** O desvio proíbe perguntar ao leitor durante a coleta (`"sem pergunta à pessoa"`, substituindo a consulta por invalidação mecânica imediata) justamente para evitar discricionariedade de quem registra, atrasos indefinidos e vazamento de que a entrega foi sinalizada. Porém, ao incorporar o item 3a do AUDITAR sem adaptá-lo na seção `"PAP-01 e LTS-01: registro por hash e publicação ao fechar"`, o desvio mantém uma regra que: (i) exige que quem registra decida subjetivamente o que constitui `"qualquer sinal de tentativa anterior"`, (ii) obriga quem registra a contatar o leitor enquanto o item está aberto, e (iii) entra em conflito direto com a invalidação mecânica sem consulta do item `(b)3`.


* **Correção proposta:** Explicitar na seção `"PAP-01 e LTS-01: registro por hash e publicação ao fechar"` do AUDITAR e nos itens `(b)3`/`(i)` de D3 e D6 que, nesses dois estudos, a regra de `"sem pergunta à pessoa"` aplica-se também ao item 3a: se a pergunta de declaração 4 indicar tentativa anterior com abertura da etapa 2 (ou se constar entrega anterior da mesma pessoa no `ENTREGAS.tsv` ou em registro conhecido), a entrega é mecanicamente inválida sem consulta; se a pergunta 4 não foi respondida, já é inválida pelo item `(j)1`.



---

RESSALVAS

1. **Declaração incompleta em `(h) O que não muda` na PAP-01 (`D6(h)` vs. `D6(j)(2)`, `D6(j)(3)` e `D6(i)`)**
* Na LTS-01 (`D3(j)(2)`), a remoção dos comentários é declarada como exceção explícita ao item `(h)` (`"kits ... não mudam"`), mas na PAP-01 (`D6(h)`) afirma-se sem ressalvas que não mudam `"itens, kits (o material lido: Lean, enunciado clássico, regra da fonte e regras de montagem; muda só o formato de resposta do Texto 1)"` nem `"quórum numérico"`, embora `D6(j)(2)` adicione as 3 âncoras do PDF aos kits A3 e A6 (alterando os hashes dos kits e a tarefa da etapa 1), `D6(j)(3)` altere o plano de análise (excluindo os substitutos da amostra principal $n=10$ e da extrapolação para os 7.345), e `D3(i)`/`D6(i)` acrescentem a exigência qualitativa de ao menos um voto não Claude para que o quórum decida.


* **Correção proposta:** Incluir em `D6(h)` (e na menção ao quórum de `D3(h)`) a ressalva explícita das alterações introduzidas em `(i)` e em `(j)(2)`–`(j)(3)`.


2. **Regra específica contra o Claude em `(k)2`–`(k)3` cria assimetria formal em relação a ChatGPT e Sabiá e carece de trava mecânica**
* Embora `(k)2` declare que a regra vale para *"qualquer assistente cujo link esconda o colado"*, o próprio `AUDITAR.md` (item 8 e "Integridade das entregas", item 3) registra que **ChatGPT (logado)** e **Sabiá** também transformaram textos longos colados em anexos ocultos em ensaios de 09/12/2026, ao passo que o ensaio de `(k)1` testou apenas um kit curto (`PAP-01-A8`). Ainda assim, `(k)2`–`(k)3` excluem nominalmente apenas o Claude e exigem um novo ensaio registrado pelo autor antes de aceitar qualquer entrega no Claude, sem exigir ensaio equivalente para ChatGPT/Sabiá e sem que `scripts/validate.py` bloqueie mecanicamente um voto `Claude` sem ensaio. Além disso, orientar `"Use ChatGPT, Gemini, Sabiá ou Grok"` sem alertar que textos muito longos no ChatGPT ou Sabiá podem virar anexo oculto pode levar leitores a entregas invalidadas.


* **Correção proposta:** Tornar `(k)2` estritamente agnóstico ao provedor: qualquer entrega cujo link compartilhado exiba a primeira mensagem visível e passe em `scripts/conferir_colado.py` é válida, e qualquer entrega cujo link oculte o texto colado (no Claude, ChatGPT, Sabiá ou outro) é mecanicamente inválida, dispensando a exigência assimétrica de ensaio prévio do autor. No aviso ao leitor (`(k)3`), manter a orientação prática de evitar o Claude e instruir a conferir no link compartilhado se o texto colado ficou visível.


3. **Exigência de "ao menos um voto de família não Claude" (`(i)`) ainda permite quórum 100% homogêneo de outra família**
* Exigir apenas que haja *"ao menos um de família não Claude"* entre os votos decisivos impede um quórum 100% Claude, mas permite que 3 votos da **mesma** família não Claude decidam um item (por exemplo, 3/3 Gemini auditando a PAP-01, cujas formalizações vêm do `formal-papers` do Google DeepMind, ou 3/3 Sabiá, modelo menor que pode ter menor acurácia em Lean 4). Além disso, caso `(k)` deixe de valer e 5 votos válidos todos Claude sejam recebidos, o item ficará travado sem decidir até o prazo (`sem_quorum`) mesmo com 5/5 votos concordantes.


* **Correção proposta:** Exigir que os votos decisivos de um quórum pertençam a **pelo menos duas famílias distintas de modelos** (ou leitura humana sem IA + uma família), com conferência em `scripts/validate.py`.


4. **Critério objetivo de justificativa (`(a)` e `(b)7`), parser de comentários Lean 4 (`D3(j)2`), precisão de carimbo/prazo (`(d)`), arquivamento do link e gatilho de `fonte ambígua**`
* *Suficiência da justificativa:* `(b)7` exige `"justificativa presente no formato de (a) e coerente com o veredito"`, mas não fixa critério objetivo mínimo para o texto após `VALE`/`FALHA` (se basta texto não vazio, `"VALE: ok"` passa; se exige avaliação de mérito do argumento, reintroduz julgamento subjetivo de quem registra). Definir um requisito objetivo mínimo (ex.: citação de identificador/termo do Lean e do enunciado original em cada direção).


* *Comentários em Lean 4 (`D3(j)2`):* Explicitar que `sem_comentarios` trata comentários de bloco aninhados (`/- ... /- ... -/ ... -/`) e ignora `--` ou `/-` dentro de literais de string para não corromper código Lean válido.


* *Precisão de carimbo e borda de prazo (`(d)`):* Explicitar que a comparação de carimbos `"com fuso"` converte ambos para o instante UTC antes de ordenar ou desempatar por SHA-256, e fixar o instante exato de encerramento do prazo (`23:59:59 UTC` da data limite, pelo carimbo de recebimento, cumprindo a regra de borda do `PROTOCOLO`).


* *Arquivamento do link e gatilho de `fonte ambígua`:* Em `AUDITAR` ("Integridade das entregas"), exigir que quem registra salve também o arquivo bruto (HTML/JSON) obtido do link no ato da conferência (com SHA-256), garantindo auditabilidade mesmo se o leitor apagar a conversa após o fechamento; em `D3(j)3` e `D6(j)4`, trocar `"antes do primeiro voto do item"` por `"antes do primeiro recebimento do item"`, impedindo que `"fonte ambígua"` seja declarada após a chegada de uma entrega ainda não validada; e incluir a revisão não Claude (`PROTOCOLO`, "Uso de IA e conflitos") como campo estruturado conferido por `scripts/validate.py` e `scripts/gerar_site.py`.





---

VEREDITO: reprovado
~~~~

### Sabiá — texto integral

~~~~text
BLOQUEANTES

1) Recepção sob controle de uma só pessoa — "descarte/atraso/fabricação" sobrevive à cadeia.
Trecho: D6 (i), item 10, e AUDITAR, "Integridade das entregas", item 1: "as linhas de um kit no registro e os `recebimentos` do item têm de ser os mesmos, nos dois sentidos (**nada recebido fica escondido**; nada registrado fica sem destino ao fechar)" — contra a própria limitação declarada: "uma entrega que quem registra nunca lança em `ENTREGAS.tsv` não é detectável pela cadeia (a cadeia só prova que o que foi lançado não mudou)".
Caminho concreto: quem recebe pode simplesmente **descartar** uma entrega divergente (nunca lançá-la em `ENTREGAS.tsv`, nunca publicar o hash/carimbo) e, com isso, alterar o conjunto que decide o quórum (3 de 3, 4 de 5); pode **atrasar** lançamento/publicação além das 72 horas sem deixar rastro verificável, consumindo o calendário do prazo; pode **transcrever/conferir** segundo a própria conveniência, porque `conferir_colado.py` roda sobre a transcrição salva por ele e nenhuma máquina abre o link; e pode **fabricar** entradas usando nomes livres (o dedup só pega variações do mesmo nome/`P0000`). Os scripts citados protegem apenas o que já foi lançado — a completude e a fidelidade da entrada continuam humanas, e a frase "nada recebido fica escondido" vende um fechamento que não existe.
Correção proposta: tirar a confiança da soleira do humano: ingestão automatizada do formulário/issue direto para o repositório, com recibo enviado ao entregador citando número/linha/SHA; conciliação periódica planilha↔`ENTREGAS.tsv`↔`recebimentos` por uma **segunda pessoa** que não registra; alarme automático para hash não publicado em 72 h; amostragem independente de links por terceiro; e reescrita honesta da limitação ("a cadeia prova imutabilidade do lançado; a completude da recepção é garantida por processo e auditoria, não pela cadeia") — tratando isto como controle obrigatório, não como nota.

2) Portão "família não Claude" fecha menos do que promete e é manipulável.
Trecho: fecho de (i), igual em D6 e D3: "Em (c), um quórum só decide se, entre os votos decisivos (os da categoria vencedora), houver ao menos um de família não Claude; sem isso o item segue aberto (até o 5º voto válido e, depois, até o prazo)".
Caminho concreto: (a) quóruns inteiros de uma **mesma** família não-Claude (3×Gemini, 4–5×ChatGPT/Grok/Sabiá) decidem normalmente — a justificativa declarada ("uma mesma família de modelos pode errar do mesmo jeito", somada às formalizações escritas com Claude) só é atendida contra o caso Claude, deixando abertas monoculturas GPT/Gemini/Sabiá/Grok, inclusive por blocos coordenados ou simples default de ferramenta; (b) como a família é **autodeclarada**, marcar "Claude" segura um item indesejado até virar "sem quórum", e marcar qualquer outra coisa atravessa o portão — nenhum dado objetivo amarra a etiqueta à conversa real; (c) "votos decisivos" fica indefinido quando a espera se estende (quais votos contam se os 3 primeiros da categoria eram todos Claude?), abrindo arbítrio de quem aplica; (d) combinado com (k) (site recomenda "ChatGPT, Gemini, Sabiá ou Grok"), o portão praticamente deixa de ser testado e vira decorativo, enquanto seu propósito original — quebrar a correlação autor/formalização↔verificador — se dissolve sem registro.
Correção proposta: exigir **duas famílias distintas** entre os votos decisivos (mantendo ≥1 não Claude) e escrever a definição operacional de "decisivo" quando a janela é ampliada (subconjunto exato que conta); gravar junto um indicador observável do assistente (provedor/domínio/interface visível no link) com flag de inconsistência; tratar falsa declaração como vetor ativo (suspeita ⇒ aditivo datado e revisão por segundo auditor); e revisar periodicamente os ensaios de interface para confirmar que a razão do portão permanece válida.

RESSALVAS

1) "Pode refazer" × "vale a primeira recebida".
Trecho: (k) 2: "A pessoa que entregar no Claude é avisada e **pode refazer** em outro assistente, nas condições de AUDITAR, item 3a" contra (b) 6: "uma entrega por pessoa em cada item: **vale a primeira recebida; as seguintes são inválidas**". As condições de 3a (não ter visto a etapa 2) não resolvem a regra da primeira entrega. Falha concreta: aplicadores divergem entre conceder segunda tentativa ampla (tratamento desigual entre ferramentas, com possibilidade de descartar de propósito uma primeira entrega) e negar refazimentos legítimos (PDF faltante, colado oculto). Correção: micro-política única — tentativa comprovadamente incapaz de contar (colado oculto, `SOURCE PDF MISSING`, falha técnica registrada) consome no máximo uma reentrada, vedada a quem viu a etapa 2, tudo registrado; duplicata real segue inválida; harmonizar todas as frases "pode refazer" (AUDITAR 3, 8, 11 e (k)).

2) Âncoras do PDF dão margem a inferência.
Trecho: (i) 11 e (j) 2: "cada trecho-âncora (início mais as 8 palavras) tem menos de 15 palavras; **o kit mostra só o início**"; "o kit publica só o SHA-256 das 8 palavras normalizadas". A limitação atual só diz que "um PDF diferente que contenha os mesmos trechos nas mesmas páginas passaria". Falha concreta: exibir o começo encolhe o espaço de candidatos, e o SHA publicado permite **testar localmente** milhares de continuações candidatas (modelos de linguagem propõem variantes rápido) até acertar; com os trechos certos, monta-se o PDF forjado que passa o resto. Correção: ampliar os trechos (≥15–20 palavras) e não exibir o início (só página/posição) ou publicar hash de trecho mais longo; atualizar a limitação incluindo esse vetor de inferência.

3) Espelhamento e coerências residuais entre D6 e D3.
(a) D3 (g) traz a desambiguação "Essa marca não é a pergunta descritiva TRIVIAL da seção 7 (...), que continua como está, com a linha `TRIVIAL:` no fim do Texto 1", e **D6 (g) omite** — em PAP-01, onde "trivial pode ser anotado, mas não é relatado" (§8), há conflito aparente com a marca `trivial_vacuo` relatada. (b) D3 (j) 2 declara exceção ao (h) ("Este item muda o material lido na etapa 1 e por isso é exceção declarada ao (h)"), mas D6 (h) ("muda só o formato de resposta do Texto 1") não enumera seus equivalentes (retirada de frase dos kits em (j) 1; suspensão do envio do ponto de refuta em (e)). (c) D3 (j) tem o ponteiro "O mesmo acréscimo, adaptado, é o item (j) do desvio D6"; D6 (j) não devolve o ponteiro. (d) O antigo "leitor substituto" (§8) para "Não sei"/justificação ausente ficou sem disposição expressa sob a lista (b). Falha: aplicadores divergem sobre o que relatar, o que conta como "não muda" e como repor leituras. Correção: espelhar os complementos, acrescentar uma tabela numerada listando peças substituídas/suspensas (incluindo (e), (j) e o material da LTS), dispor expressamente sobre reposição, e dar ao kit uma linha curta de como justificar o caso VÁZIO/trivial.

4) PROTOCOLO "Uso de IA e conflitos": referência e guarda automática.
Trecho: "(Regras de decisão, Integridade, **(b)**)" — a referência correta é o item **(i)** de Integridade — e "Sem ela, o kit do item não abre e **o desvio não entra**". Falha: a exigência de revisão não Claude é cumprida por disciplina social no lado "desvio entra", sem trava em `validate.py`; revisões encadeadas podem se concentrar num único provedor não Claude. Correção: corrigir a remissão; codificar a pré-condição nos validadores (recusar abrir kit/promover desvio sem registro de revisão vinculado, com modelo/data/link); alternar provedores distintos nas revisões sucessivas da mesma cadeia, mantendo o padrão atual (GPT, Gemini, Sabiá).

5) Contagem e explicação do hash.
Trecho: (e): "O texto da entrega começa pelo link da conversa, **o que impede adivinhar o hash**" e "O site continua sem mostrar contagem". Mas a lista publicada de `recebimentos` revela quantas entregas chegaram e o ritmo; e o conteúdo já está protegido pela resistência à pré-imagem do SHA-256, não pelo prefixo. Impacto pequeno (informação estratégica leve), sem efeito direto de resultado. Correção: ajustar as duas frases ao motivo real ("o hash preserva o sigilo do conteúdo; nada do teor é publicado até fechar") e, se desejarem paridade estrita, sonegar totais até o fechamento.

VEREDITO: reprovado
~~~~

**Decisão pela regra (rodada 1):** algum reprova → o branch não entra; os kits ficam sem divulgação; decidiu-se, numa
conversa nova em 15/12/2026, substituir a proposta por um desvio consolidado (branch `proposta/desvio-v2`), escrito
depois de um briefing de ameaças de outra família (`analises/BRIEFING-2026-12-15-ameacas.md`) e respondendo ao
`AMEACAS.md`. A rodada 2 usa o pedido fixo de `analises/DESVIO-v2-auditoria.md`.
