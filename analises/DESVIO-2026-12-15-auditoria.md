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
