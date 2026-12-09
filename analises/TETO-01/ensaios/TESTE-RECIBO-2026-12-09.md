# Teste do recibo do "Copiar tudo" (09/12/2026; não vota)

Teste do autor, com conta logada, no navegador do app do Claude, para a correção do "Copiar tudo"
(AUDITAR, item 8). Kit TETO-01-A5; só a etapa 1. A colagem foi feita à mão (Ctrl+V) pela pessoa,
porque uma colagem simulada por script não reproduz a conversão do colado em anexo. O texto colado
é o que o site passou a gerar neste commit (aviso com o pedido de RECIBO + Texto 1 sem mudança +
arquivos + linha final com o código de fim). **Não é auditoria, não entra em `AUDITORES.md`, não
conta como voto**; os vereditos não são repetidos aqui.

Valores esperados (`python scripts/gerar_site.py --recibo TETO-01-A5`): código
`FAROS-TETO-01-A5-686f6948`; código de fim `e69d6b`; 366 linhas; linhas seguintes às âncoras:
`have key := floor_div_eq_zero_iff hΔ`, `rw [add_div, mul_div_assoc, div_self hΔ.ne', mul_one]`,
`((unifΔFaixa Δ n).prod μ) {p : ℝ × ℝ | ⌊(p.1 + p.2) / Δ⌋ = ⌊p.1 / Δ⌋}`.

| Assistente | Link | O colado no link | RECIBO |
|---|---|---|---|
| Claude (Opus 5.5, Médio) | https://claude.ai/share/006663e8-f102-49fe-949b-fa9ee178493d | oculto: no JSON público, 1ª mensagem com texto vazio e 1 arquivo; `viewer_can_access_files: false` | no começo da resposta; tudo idêntico (no JSON; a página mostra o apóstrofo como tipográfico) |
| ChatGPT (GPT-6) | https://chatgpt.com/share/6b196f47-a2cc-83e9-8d79-4e34be1831c2 | oculto: virou o anexo "Markdown colado.md", só o nome aparece | no começo da resposta; tudo idêntico (bloco de código com indentação diferente) |
| Sabiá (Maritaca) | https://chat.maritaca.ai/shared/5crjFHBpYNfD0NUq | oculto: anexo "mensagem_1.txt", só o nome aparece | antes da linha VEREDITO, depois de um parágrafo curto; código, fim e as 3 linhas idênticos; contagem "366 estritamente entre as duas marcas". Disse não ter achado a 1ª âncora "com essa forma exata" (citou-a com `1` no lugar de `Δ`), mas copiou a linha certa |

**Novidade:** com conta logada, o ChatGPT também transformou o colado em anexo oculto. Até aqui a
nota era de que no ChatGPT o texto aparecia (AU3 da TETO-01, anexos pelo .zip, e testes sem login).
Por isso o item 8 do AUDITAR vale para qualquer assistente.

**Ensaio com agente (Claude, sem contexto, não vota; 09/12/2026):** a primeira versão pedia 3 linhas
por número. O agente acertou, mas lendo com numeração de linhas que um chat não tem, e avisou que
contar 366 linhas e achar a linha 317 é frágil (pode contar a mensagem inteira em vez do arquivo).
Por isso as linhas passaram a ser pedidas por âncora: a IA acha uma linha citada no aviso e copia a
seguinte, sem contar. A contagem total ficou, só anotada. Âncoras e respostas são únicas no
colado e não são comentários, para o recibo não destacar frases de quem fez o arquivo. O agente
não viu nada no aviso que sugerisse o veredito. Lendo a página como leigo, entendeu que só deve
compartilhar depois de responder às perguntas da IA; travaria em como desligar memória e busca.

**Notas do Sabiá (para quem conferir entregas nele):** o modo "Alto" leu o anexo com ferramentas
(~5 min) e escreveu, antes do RECIBO, que conferiu uma "conversa irmã" da mesma conta ("apenas
resíduos do mesmo material"). Ou seja, ele pode consultar outras conversas da conta. Isso não muda
o recibo, mas pesa na cegueira: numa entrega no Sabiá, as declarações 5 e 6 (conversa anterior
sobre o Faros e memória) precisam ser lidas com cuidado, e uma menção a outra conversa no link é
anotada no registro.

**Depois do teste:** por ressalva do auditor cego, as âncoras deixaram de incluir cabeçalhos
(`theorem`, `lemma`, `def`) e linhas `#print`. Na A5, a 3ª âncora do teste era o cabeçalho do
teorema central. As âncoras publicadas são outras (ver `--recibo`). O mecanismo é o mesmo, mas
a versão publicada não foi testada de novo nos três assistentes.
