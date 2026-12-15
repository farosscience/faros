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
| GPT | | | | |
| Gemini | | | | |
| Sabiá | | | | |

Decisão pela regra acima: (preencher)

Links dos anexos no commit auditado (baixar e anexar o arquivo; não colar o link):

- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/analises/PAP-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/analises/LTS-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/AMEACAS.md
- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/AUDITAR.md
- https://github.com/farosscience/faros/blob/0050bfe1e3ce31f6dfa186f99ed6f37befdf4d76/PROTOCOLO.md
