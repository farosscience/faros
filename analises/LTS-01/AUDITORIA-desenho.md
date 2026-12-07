# LTS-01: auditorias cegas do desenho

Agentes sem contexto (Claude Opus 5.5), operados pelo autor; não votam. Recebem o pré-registro, o script, a entrada, o PROTOCOLO, o AUDITAR e um checkout parcial do open-math-agents no commit fixado, com a ordem de não ler nenhum texto de enunciado e de não rodar o modo `sortear`.

## Rodada 1 (07/12/2026, sobre a v0.1, não publicada): reprovado

Fatos e contas conferidos sem divergência (SHA-256 dos três JSON, contagem e hash da população, 3.099/2.167/4.569 sem sobreposição, `routine`, 2.734 OEIS, 329 sem `lean`, 59 acima de 600, 40.338 arquivos em statements/, status_overrides, licenças, rodada do drand, Clopper-Pearson). O auditor declarou que não comparou o campo `lean` com os arquivos `statements/<id>.lean` (checkout sem os blobs).

**Bloqueantes e o que foi feito na v0.2:**
- B1. A alternativa "sem drand, só a semente publicada" deixava o autor escolher entre duas amostras. **Feito:** alternativa removida; só vale amostra com assinatura BLS verificada; rodada fixa da quicknet só se a cadeia padrão deixar de existir.
- B2. A página do problema no Left to Solve, posta na etapa 1, mostra a revisão deles. **Feito:** a página vai para a etapa 2; na etapa 1 só a entrada da OEIS e o histórico dela.
- B3. `leitura_formal` com `enunciado_formal` não cabe numa afirmação de fidelidade, e o `validate.py` daria V1 com um voto e permitiria V3. **Feito:** o pré-registro fixa um tipo próprio (`leitura_fidelidade`), sem V1 por um voto, nível máximo V2; a emenda do PROTOCOLO, do schema e do `validate.py` é condição para o sorteio, com auditoria cega própria.

**Ressalvas e o que foi feito:**
1. Carimbo externo antes da rodada: **feito** (execução do Actions criada antes de 14/12, 15h UTC, ou rodada nova por desvio).
2. "Não fiel" não é "resolução falsa": **feito** (sentido do resultado na etapa 2; relatado à parte).
3. Qual conjectura da entrada: **feito** (identificada pelo texto de fonte do Left to Solve, conferida na auditoria do kit; sem correspondência única é falha objetiva).
4. `OeisA` e variantes: **feito** (commit do formal-conjectures declarado; regra de substituição ajustada; 1 variante excluída; população 2.345, hash novo).
5. Categorias sobrepostas: **feito** (decide-se pela implicação; "outro problema" só sem implicação).
6. Votos assimétricos: **feito** (confirma exige correspondência termo a termo; leituras seguintes respondem a um refuta válido).
7. Casos de borda: **feito** (leitor substituto, máximo de 5 votos, prazo 31/03/2027, "sem quórum", limites com os itens sem quórum, leitores por item relatados). **Não feito:** limitar 1 ou 2 itens por leitor; com o número atual de auditores do projeto isso tornaria o estudo inviável. A correlação fica declarada e o relatório traz os vereditos por leitor.
8. Agregação das perguntas secundárias, data de corte no PR e fontes derivadas: **feito**.
9. Lote de 05/12 sub-representado: **feito** (§4 e §10).
10. `flagged` inclui "vacuous or trivial": **feito**.
11. §9 dizia mais do que o dado permite: **feito** (tirada a frase sobre a afirmação de um contribuidor; m real).
12. §10: **feito**.
13. Licenças e SHA-256 no YAML: **feito**.
14. `.lean` copiados em pasta à parte sob Apache-2.0: **feito**.
15. Fuso da issue, número do site não conferido, publicação seja qual for o resultado: **feito** (o número do site saiu).

## Rodada 2 (07/12/2026, sobre a v0.2): aprovado com ressalvas, sem bloqueante

Refez todos os fatos e contas sem divergência (SHA-256, 2.345 e o hash, contagens de revisão, recorte OEIS, datas e `routine` da população, 40.337 `.lean` mais um README em statements/, rodadas do drand, Clopper-Pearson) e conferiu que os 15 "feito" da rodada 1 estão no texto. Não comparou o campo `lean` com os arquivos (checkout sem os blobs) nem conferiu online os hashes das cadeias do drand.

**Ressalvas e o que foi feito na v0.3** (nenhuma muda a população nem o hash):
- R1. "Implica" entre enunciados verdadeiros vale de modo trivial: **feito** (implicação estrutural, só pelas definições; na prática, correspondência termo a termo).
- R2. Perguntas secundárias sem etapa: **feito** ("trivial" na etapa 1, só pelo enunciado; "já resolvido antes" numa etapa 1b com busca livre, sem a página do Left to Solve; fonte conferida por auditor cego, não pelo autor).
- R3. Substituição decidida por quem já viu o item: **feito** (a auditoria cega do kit julga cada substituição; relatório lista sorteados e substituídos; reserva de 40 e regra para além dela; falha objetiva nova: sem prova aceita em `proofs/` no commit fixado).
- R4. Item refutado não é beco sem saída; regra de estado da pergunta: **feito** (na seção 8 e na emenda da seção 11.3).
- R5. Resposta ao ponto de um refuta: **feito** (registrada, não muda o voto).
- R6. Comentário dos `.lean` pode citar texto da OEIS: **feito** (link fixado; cópia só com a atribuição CC BY-SA).
- R7. Sem itens de controle; leitores sabem que tudo foi dado como conferido; substituições e itens sem quórum: **feito** (seção 10).
- R8. Logs do Actions expiram; script sem hash fixado: **feito** (rodada, assinatura, `randomness` e saída arquivados no repositório; SHA-256 do sortear.py no pré-registro).
- Detalhes: pisos "com o m real", numeração dos critérios no script, caracteres Unicode, mediana e percentil 90 da população: **feitos**. Itens de controle (canários) **não foram acrescentados**: exigiriam mais leituras do que o projeto tem hoje; a limitação está declarada.
