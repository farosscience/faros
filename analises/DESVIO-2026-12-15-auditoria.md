# Auditoria final do desvio dos registradores (PAP-01, desvio D6; LTS-01, desvio D3)

Pedido fixo, escrito em 15/12/2026 antes de qualquer auditoria do desvio e antes de qualquer voto na PAP-01 e na LTS-01. Não muda depois de enviado ao primeiro auditor; uma correção do desvio pede uma rodada nova, com este mesmo pedido e os anexos novos.

## Regra fixada agora

- **Quem audita:** três modelos de outra família, um de cada: GPT (ChatGPT), Gemini e Sabiá (Maritaca). Cada um numa conversa nova, sem memória ligada, sem instruções personalizadas, sem nenhuma conversa anterior sobre o Faros. Quem cola não acrescenta nada ao pedido.
- **Todos aprovam** ("aprovado" ou "aprovado com ressalvas", sem bloqueante aberto) → o branch `proposta/desvio-registradores` entra na main (merge), com as ressalvas aplicadas ou registradas como ficaram.
- **Algum reprova** (ou aponta bloqueante) → o branch **não entra**; os kits da PAP-01 ficam **sem divulgação** (nenhum convite, post ou pedido de leitura) e se decide de novo, numa conversa nova, o que fazer. Uma versão corrigida do desvio passa por uma rodada nova com os três.
- Nenhum voto da PAP-01 ou da LTS-01 é pedido enquanto isso não se resolve.

## O que anexar (e nada mais)

Os dois pré-registros do branch, no commit indicado em "Commit auditado" abaixo:

1. `analises/PAP-01/PREREGISTRO.md` (o desvio é o D6, no fim, em "Desvios registrados");
2. `analises/LTS-01/PREREGISTRO.md` (o desvio é o D3, no fim).

Não se anexam o código, os testes, a varredura nem a conversa que escreveu o desvio: o pedido é só sobre o texto do desvio. O auditor não sabe quem escreveu nem como.

## Commit auditado

`89b84177fd6dbc2e83317582ce69933bf5920f4b` (branch `proposta/desvio-registradores`). Os anexos são os dois arquivos nesse commit:

- https://github.com/farosscience/faros/blob/89b84177fd6dbc2e83317582ce69933bf5920f4b/analises/PAP-01/PREREGISTRO.md
- https://github.com/farosscience/faros/blob/89b84177fd6dbc2e83317582ce69933bf5920f4b/analises/LTS-01/PREREGISTRO.md

Anexar o arquivo baixado (não o link), para o auditor não navegar pelo repositório.

## Texto a colar (igual para os três)

```
Você vai auditar, como revisor independente e adversário, UMA mudança de regras ("desvio") feita
em dois pré-registros de estudos que ainda não receberam nenhum voto. Os dois arquivos estão anexos.
Audite SÓ o desvio: o D6 no fim do primeiro arquivo (PAP-01) e o D3 no fim do segundo (LTS-01).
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
