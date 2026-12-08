# LTS-01: auditoria cega da emenda `leitura_fidelidade`

Agente sem contexto (Claude Opus 5.5), operado pelo autor; não vota. Recebeu o diff da emenda (PROTOCOLO, schema, validate.py, testes, kit-modelo), o pré-registro v0.3, a AUDITORIA-desenho, o PROTOCOLO e o AUDITAR, com a ordem de não abrir a rede nem nenhum texto de enunciado. Escreveu testes próprios para tentar quebrar o validador.

## Rodada 1 (07/12/2026): aprovado com ressalvas, sem bloqueante

Conferiu que as regras "valendo desde já" da seção 8 (só vota em afirmação de fidelidade; um voto não sobe nível; V2 só com quórum; nunca V3) estão no validador e seguram (V1 recusado com 0, 1, 3 e 5 votos; V2 recusado com 2 votos, 3 a 2, refutada e 0 votos; V3 recusado com 5 que confirmam), que as 14 entradas continuam válidas e que nada pré-registrado mudou (população, sorteio, n, substituições, etapas, categorias, agregação, conclusões). O kit-modelo não tem item real.

Ressalvas e o que foi feito:
- R1 prazo livre e votos depois dele contando: **feito** (prazo da LTS-01 fixado em 31/03/2027 no validador; voto depois do prazo recusado).
- R2 "contestada" listada como decidida, contra o "sem quórum" do pré-registro; dois estados para o mesmo caso; pergunta podia ficar contestada ou parcial: **feito** (contestada conta como sem quórum, m só com confirmadas e refutadas; `sem_quorum` recusado com qualquer decisão calculada; pergunta só aberta ou resolvida).
- R3 colar trecho escolhido da OEIS: **feito** (entrada inteira, anotada no registro).
- R4 link do Lean dentro do repositório deles: **feito** (preferir cópia anexada; não navegar a partir do link; a auditoria do kit confere se o comentário do `.lean` cita a revisão).
- R5 mesmo leitor votando várias vezes no mesmo item: **feito** (um voto por leitor por afirmação).
- R6 entrada mista: **feito** (as duas regras valem).
- R7 data da fonte de "já resolvido": **feito** (campo obrigatório); resposta a refuta, sentido do resultado e conferência da fonte ficam no resumo e na lista do que a máquina não confere.
- R8 `relatorio_agregado` com SHA de 7: **feito** (40); `leitura_fidelidade` legada: **feito** (só faros-v0.1); 4 de 4 e repositório do `formal`: declarados, não mudados.
- R9 texto da etapa 1 no PROTOCOLO mais curto que a seção 6: **feito**.

Também aplicado, por causa do ensaio (ENSAIO-E-ESTIMATIVA.md): o Texto 1 traz os exemplos inventados da seção 7 do pré-registro.

## Rodada 2 (07/12/2026): aprovado, sem bloqueantes

Refez os testes; os casos das ressalvas são recusados. Confirmou que nenhuma correção muda o pré-registrado e que os exemplos do Texto 1 são os da seção 7, com a mesma classificação. Duas ressalvas menores, aplicadas no texto do PROTOCOLO: o voto depois do prazo fica fora da lista `auditorias` da afirmação (o validador recusa a entrada se ele estiver ligado); a regra de um voto por leitor compara o campo `auditor`, e variantes do mesmo nome ficam com quem revisa.

Não conferido: rede, `.lean` reais, textos da OEIS ou do Left to Solve, site.
