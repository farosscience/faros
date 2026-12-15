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

## Respostas

(nenhuma ainda)
