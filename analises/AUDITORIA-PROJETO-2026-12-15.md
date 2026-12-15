# Auditorias do projeto inteiro por outras famílias de modelos (15/12/2026)

Registro integral, como devolvido, de três auditorias adversárias do repositório inteiro, feitas por modelos de
fora da família Claude, cada uma numa conversa da conta de quem colou. As três dão o mesmo veredito,
**"não divulgar ainda"**, e nenhuma achou fraude. Registradas em 15/12/2026, por volta das 9h40 (horário de
Brasília), no branch `proposta/desvio-registradores`.

| Auditor | Link da conversa | Veredito | SHA-256 do texto colado abaixo |
|---|---|---|---|
| Grok (xAI) | https://grok.com/share/bGVnYWN5LWNvcHk_567d31e8-fb55-4f0e-a6cc-7ba489f71e72 | não divulgar ainda (3 bloqueantes) | `8f9f16ea6decee63cdd747b2619983117f7de3ccd539e7501fadeaac8437d35c` |
| Sabiá (Maritaca AI) | https://chat.maritaca.ai/shared/cryFn1nEW6507znl | não divulgar ainda (nenhum bloqueante; R1–R10) | `a6cee792d7079477122d282ceb2201813944e92d117b61eb333877a49ae23d12` |
| GPT 6.3 Astra (OpenAI) | https://chatgpt.com/share/6b213355-5fd4-83e9-a106-3fe97b94e385 | não divulgar ainda (B1–B5) | `976a4eb4362dcf65855311924e9c1cc7936a281947458ec29d97018029d6a67c` |

Os textos foram colados pelo autor a partir das conversas. Os links não puderam ser abertos daqui (a página
compartilhada do ChatGPT não traz a conversa sem navegador); a conferência texto a texto contra os links fica
pendente e é anotada aqui quando feita. O hash é do arquivo colado, para que qualquer mudança posterior no texto
abaixo apareça.

## O que esta rodada mudou (acréscimo datado, 15/12/2026, ~9h40)

No mesmo branch, só a parte de integridade pedida pelo autor (o resto dos achados fica para conversas próprias):

- GPT B1: o voto AU6 da TETO-01 A5 deixa de contar (regra uniforme nova, AUDITAR, item 3a) e a A5 volta a V1;
- GPT B3 e R7: `scripts/validate.py` (identidade canônica, mantenedor nunca externo, mesmo texto votado,
  decisão no primeiro quórum válido, família não Claude entre os votos decisivos, registro público de entregas);
- GPT B2: conferência do texto colado por script e âncoras do PDF nos kits com PDF;
- pedido fixo da auditoria do desvio atualizado com esses pontos.

Detalhes e o que ficou aberto: commits do branch e `analises/DESVIO-2026-12-15-auditoria.md`.

---

## 1. Grok — texto integral

**BLOQUEANTES**

1. **Quem registra o voto decide sozinho se ele é válido/cego e pode enviesar o resultado.**  
   Arquivo/seção: `AUDITAR.md` (itens 2, 6 e 8 — “quem registra abre o link e confere”), `PROTOCOLO.md` (“Leituras de fidelidade” e regras de decisão).  
   Correção: tornar a validade o mais mecânica possível (presença de recibo, frases obrigatórias, hashes) e exigir segundo revisor independente ou período público de contestação antes do voto contar.

2. **A decisão de “sem enunciado identificável” (e portanto a substituição na amostra) é tomada por quem monta o kit, que tem acesso ao enunciado Lean, e a auditoria cega só julga a substituição depois, no kit que entra no lugar.**  
   Arquivo/seção: `analises/PAP-01/PREREGISTRO.md` §5 (regra da fonte e falha (c)), `substituicoes-registro.json`, `montagem-registros/`.  
   Correção: a identificação “NENHUM” tem de ser feita por agente/pessoa que nunca viu o Lean nem o docstring, com transcrição arquivada antes de qualquer acesso ao formal, e a substituição só entra na amostra depois de auditoria cega prévia do próprio ato de substituição.

3. **Uso sistêmico de Claude (Anthropic) para escrever pré-registros, montar kits, fazer identificações cegas e auditar o desenho, sem mitigação declarada e operacional que impeça viés sistemático.**  
   Arquivo/seção: `analises/PAP-01/montagem-registros/identificacao-cega-*.md` (“Quem monta os kits: Claude”), notas dos pré-registros, `README.md` (declaração genérica de modelos).  
   Correção: declarar o conflito de forma proeminente no site/README e exigir pelo menos uma revisão independente não-Claude (humana ou família de modelo diferente) de cada aplicação crítica da regra da fonte e de cada substituição, antes de travar o item.

**RESSALVAS**

- Pré-registros anteriores a 11/12/2026 (incluindo LTS-01 e PAP-01) ficam explicitamente fora da nova regra de ambiguidade/borda/precedência; o próprio protocolo declara que não há efeito retroativo (`PROTOCOLO.md`, “Pré-registros fixados a partir de 11/12/2026”).  
- A cegueira continua dependente de autodeclaração + link da conversa; memória/histórico do assistente não é independentemente verificável.  
- O desenho completo (sorteio de auditores por drand, commit-reveal, canários) ainda não está aplicado; o piloto usa auditores convidados pelo autor.  
- Intervalos de Clopper-Pearson da tabela estão corretos (k=0, m=10 → ~0–31 %), mas qualquer comunicação pública precisa repetir as ressalvas fortes de “o que o resultado NÃO diz”.  
- Trechos da OEIS são copiados quase inteiros (só `%H` omitido). Há marcação e atribuição; ainda assim, o volume ultrapassa o “citação curta” mais segura.  
- Autor e operadores se conhecem (declarado).  
- Em estudos antigos (TETO-01, RAM-*) houve regras escritas depois de leituras e depois revogadas; o padrão existe.

**As 3 coisas mais fortes do projeto**

1. Sorteio por drand com verificação BLS completa (duas implementações + controle negativo de 1 bit), scripts e workflow hasheados antes da rodada, `GITHUB_SHA` e relays arquivados (`analises/*/sorteio/verificacao.txt`).  
2. Pré-registro detalhado da população (só metadados), regra da fonte com passos numerados, auditoria cega de desenho antes do sorteio e seção explícita “O que o resultado NÃO diz”.  
3. Nenhuma afirmação pública de que PaperLib, Left to Solve ou OEIS está “errado” antes de quórum; README e CATALOGO formulam só perguntas abertas.

**O que conferi e como**

- Li na íntegra `PROTOCOLO.md`, seções críticas de `AUDITAR.md` e `README.md`.  
- Li os `PREREGISTRO.md` de PAP-01 e LTS-01 (pergunta, sorteio, regra da fonte, desvios, o que se conclui).  
- Verifiquei os arquivos `sorteio/verificacao.txt` de ambos (BLS, hashes, timestamps, GITHUB_SHA).  
- Examinei `substituicoes-registro.json` (várias substituições em PAP-01 por “sem_enunciado”; LTS-01 vazia) e exemplos de `montagem-registros/`.  
- Inspecionei kits de exemplo (citação curta + aviso de fair use em PAP; trechos OEIS com marcação em LTS).  
- Confirmei declarações públicas no README e CATALOGO.  
- Verifiquei numericamente o limite superior de Clopper-Pearson para k=0, m=10.  
- Busquei padrões de desvio pós-resultado em TETO-01 e RAM-*.

BLOQUEANTES: 1 (validade do voto decidida por quem registra), 2 (substituição “sem enunciado” após ver o item), 3 (COI Claude sistêmico sem mitigação operacional)

VEREDITO: não divulgar ainda

---

## 2. Sabiá — texto integral

# Auditoria hostil — Faros (repo `faros-main`, 592 arquivos)

Li os documentos centrais, os dois pré-registros ativos, os artefatos dos dois sorteios, os roteiros/kits, o `validate.py`, gerei o site localmente e conferi contagens programaticamente. Achados abaixo. Antes de "BLOQUEANTES": não achei nada fraud-grade, mas também não recomendo soltar divulgação ampla com o pacote como está — os três candidatos mais fortes a bloqueante ficaram *abaixo da linha* e viraram ressalvas R1–R3 (que, juntas, dão um post ruim fácil).

## BLOQUEANTES

Nenhum. Nada que eu tenha conseguido demonstrar permite alterar um resultado às escondidas ou torna um resultado publicado indefensável. Os quase-bloqueantes estão em R1–R3.

## As oito perguntas obrigatórias

**1. Escolha pós-dados?** Sim, residualmente. A amostra em si está trancada (sorteio por drand com semente publicada, BLS verificado por duas implementações com controle negativo, hashes de população, reserva determinística). Mas: (a) *qual linha/texto original* é identificado **depois do sorteio** por quem monta — na LTS-01, quando `statements.json` não traz a fonte, a identificação sai do comentário do próprio `.lean` (desvio D2, com auditoria cega de conferência); (b) na PAP-01, a obra-clássica de A12 pode ser **trocada condicionalmente** (McCoy → Michler/Villamayor) se a primeira não for obtida até 31/12 (D5); (c) ambiguidades descobertas após o resultado continuam, para LTS-01/PAP-01, **sem regra escrita** — o próprio HISTORICO fecha com isso ("uma ambiguidade achada neles depois do resultado continua sem regra escrita no PROTOCOLO"). Não vi sinal de escolha dirigida por resultado; os controles são melhores que a média, mas o furo normativo é real.

**2. Desvios mudam o que o pré-registro dizia que não mudaria?** Sim, em parte. PAP-01 D2–D5 mudam o *instrumento* pós-sorteio (ampliação de trechos citáveis, ajustes de template, troca condicional de obra-fonte); LTS-01 D1/D1a/D2 mudam a composição/material do kit e a fonte de identificação; RAM-07 D1 mudou a ordem de x\* depois da execução (outra ordem daria outros nulos). Tudo datado, com auditoria cega e sem tocar população/sorteio/quórum/prazo — mas o efeito cumulativo é "flexibilidade documentada", que é justamente o que um crítico fotografa.

**3. Voto sem cegueira real / voto duplo / autor como externo?** Os três riscos existem, mitigados mas não eliminados: (i) votos limítrofes são decididos caso a caso pelo próprio projeto — o caso concreto é o AU6 da TETO-01, aceito por decisão registrada *depois*, com tensão declarada contra a regra de traduções ("a segunda leitura não é cega"); (ii) votar duas vezes é prevenido por auto-declaração (perguntas finais nº 4) e anonimato limita rastreio; o item 3 do AUDITAR permite refazer numa conversa nova sem exigir relato da tentativa que falhou; (iii) `operada_pelo_autor=True` exclui mecanicamente do quórum, mas o campo é lançado à mão. Quem decide validade = `scripts/validate.py` (campos objetivos) sobre o registro curado pelo projeto — enviesável em tese; empiricamente as decisões até hoje tenderam ao conservadorismo (AU5/RAM-06 e AU4/RAM-11 invalidados, RAM-06 não fechada), o que ajuda a defender, mas não constitui mecanismo.

**4. Frases sugerindo erro de terceiros antes de quórum?** Não encontrei nenhuma afirmando que PaperLib/Left to Solve erraram — o framing é interrogativo (perguntas, títulos, kits, site, catálogo). Risco residual é de manchete alheia: o dia em que saírem resultados precisa de linguagem calibrada (o comunicado previsto ao formal-papers, corretamente, só ocorre após quórum).

**5. Licenças?** OEIS: os trechos completos (menos `%H`) ficam hospedados em `analises/LTS-01/oeis-trechos/` e vão aos kits sob CC BY-SA 4.0 com atribuição — compatível, **mas** conflitam com a licença-guarda-chuva do repo (LICENSE-docs: CC BY 4.0) e com a regra 5 do README (lista de licenças aceitas sem ShareAlike). Obras clássicas: microcitações com nota jurídica simplificada ("fair use"/art. 46, III), razoável mas enxuta. PaperLib/Mathlib: Apache-2.0 com NOTICE/atribuição, ok. Correção: cabeçalho de licença por arquivo e alinhamento da regra 5.

**6. Conflito de interesse Claude/Anthropic?** Declarado fragmentariamente (cada auditoria registra provedor/modelo; FAR-01 estuda a categoria F1 "agente sem contexto operado pelo autor"), com mitigações parciais (diversidade de famílias nos votos, sorteio, publicidade total). **Falta**: seção central de "Uso de IA e conflitos", plano de diversificação por etapa e declaração agregada — hoje o leitor tem que garimpar YAML por YAML para montar o quadro.

**7. Números publicados?** Reproduzi as contagens do site com `validate.votos_validos_da_entrada`: 10 votos cegos válidos, 3 perguntas, 8 fora dos kits abertos, mais recente 10/12 — bate. Níveis/datas do README/CATÁLOGO conferem (RAM-06 A4 V2; RAM-11 A2 V1; TETO-01 A5 V2/A6 V1; RAM-07 V0). Intervalos da RAM-06 (Ω ∈ [7;8], R_b ∈ [3,098;3,850]) consistentes, com a ressalva crítica da convenção do limite registrada. **Exceção**: o README diz "hoje, 12 de 13 entradas" — são 15 entradas (12 retroativas); número desatualizado, isca barata para críticos.

**8. Por onde atacariam primeiro?** Combinando: *"o clube de amigos define as regras de elegibilidade dos votos na hora, inclusive aceitando uma exceção que fechou a primeira V2"* (AU6/TETO-01 + `CONFERENCIA.md`) **+** *"o próprio protocolo admite que não há regra para as ambiguidades dos estudos em curso"* (fim do HISTORICO) **+** *"nem o número de entradas do README bate"* — três citações curtas do próprio repositório que sustentam a narrativa "processo sofisticado, governança improvisada". Nada disso é falso hoje; tudo é corrigível em dias.

## RESSALVAS (ordenadas por risco)

- **R1 — Lacuna normativa pós-resultado nos estudos em curso.** Onde: fim do `HISTORICO.md` + `PROTOCOLO.md` ("Pré-registros fixados a partir de 11/12/2026"). Fix: escrever agora, antes de qualquer resultado de LTS-01/PAP-01, a regra de precedência (intervalos aberto/fechado, Bonferroni vs 95%, quem arbitra, com auditoria cega obrigatória) e travá-la em commit.
- **R2 — Decisão ad hoc de elegibilidade de voto (AU6/TETO-01).** Onde: `analises/TETO-01/AU6/CONFERENCIA.md` ("decidiram que ela valeria qualquer que fosse o veredito; essa decisão não foi publicada antes"). Fix: criar um "registro de precedentes de elegibilidade" datado, com regra publicada *antes* de casos futuros.
- **R3 — Voto repetido/refazer até dar certo.** Onde: `AUDITAR.md` item 3 + perguntas finais nº 4/`site/perguntas-finais.txt`. Fix: exigir declaração de *todas* as tentativas anteriores (inclusive as que não contaram), qualquer que fosse o veredito, como condição de voto.
- **R4 — "Com ressalvas = confirma" + timing.** Onde: `PROTOCOLO.md` (regra entrou 8 min antes do 1º voto externo; 100% dos votos do piloto "com ressalvas"). Fix: relatório anual de taxa de ressalvas por família/modelo e discussão explícita do viés de aceitação.
- **R5 — Número público desatualizado.** Onde: `README.md` ("hoje, 12 de 13 entradas" → são 15). Fix: corrigir e adicionar checagem automática no CI comparando o texto com `entries/`.
- **R6 — Política de visibilidade de contagens inconsistente.** Onde: `gerar_site.py` (estudos de fidelidade escondem contagem; cartões como TETO-01-A6 exibem "2 de 3 votos cegos"). Fix: documentar o critério e uniformizar (esconder sempre ou explicar por que a revelação não infere divergência).
- **R7 — Licença ShareAlike não refletida nos metadados.** Onde: `LICENSE-docs` + `README.md` regra 5 + `analises/LTS-01/oeis-trechos/*`. Fix: cabeçalho por arquivo (CC BY-SA para trechos OEIS), ajustar regra 5, nota de licenciamento derivado no NOTICE.
- **R8 — COI/IA sem política central.** Onde: ausência — hoje só há campos por entrada. Fix: seção "Uso de IA, autonomia e conflitos" + meta de ≥50% de votos fora do círculo social do autor.
- **R9 — Descarte manual e desvios pós-sorteio que tocam o instrumento.** Onde: `analises/LTS-01/kits-ferramentas/LEIA-ME.md` ("quem monta vê o item antes de declarar falha"), PAP-01 D5 (troca de obra), RAM-07 D1 (ordem x\*). Fix: publicar impacto direcional estimado de cada desvio e congelar código do kit por hash anunciado antes da primeira leitura.
- **R10 — Templates com placeholder circulando no repo.** Onde: `analises/LTS-01/kits/*/ROTEIRO.md` e `Texto-*` com `⟦PENDENTE⟧` (hoje atrás de "kit em preparação"). Fix: marca-d'água "rascunho interno" ou gerar somente quando completo — evita screenshot ridículo.

## As 3 coisas mais fortes do projeto

1. **Sorteio criptograficamente auditável** — rodada drand com assinatura BLS verificada por duas bibliotecas independentes + controle negativo recusado, sementes e hashes de população publicados, `sortear.py` conferido byte a byte na geração dos kits, reserva determinística e substituições *append-only*. Isso é raro e genuinamente anticheery-picking.
2. **Máquina de proveniência obsessiva** — recibos com código de fim e âncoras, `texto_votado` preso a commit, tabela de hashes da história reescrita, devoluções datadas ([SUPERADO]), limites declarados do próprio recibo. Transparência radical, inclusive contra si mesmo.
3. **Governança conservadora demonstrável** — votos do próprio entorno invalidados quando impróprios, RAM-06 não-fechada apesar do quórum, cláusula de transição revogada, exigência de quórum 3/3. Até agora preferiram perder afirmações a ganhar confiança falsa.

## O que conferi e como

Rodar: `python scripts/validate.py` (passa, com avisos esperados), `test_validate.py` (passa), `test_site_kits.py` (0 falhas), `test_site_seguranca.py` (parcial: sandbox sem `git`), `gerar_site.py _site` + parse do HTML (home, cartões, páginas de kit), contagens de votos/níveis refeitas por código contra os YAMLs. Leitura: README/PROTOCOLO/AUDITAR/HISTORICO/CATALOGO/AUDITORES/RETIRADAS, pré-registros PAP-01 e LTS-01 (com seções de desvios), ITENS.md, LEIA-ME do gerador, ARTefatos de sorteio (`verificacao.txt`, `sorteio.txt`, SHA256SUMS), 3 CONFERENCIA.md, AUDITORIA-desenho FAR-01, ensaios de fidelidade, perguntas finais, LICENSE/LICENSE-docs/NOTICEs. Limitações do meu ambiente: sem Node (não consegui reexecutar a suíte oficial do sorteio; confiei nos artefatos assinados arquivados) e sem `git` binário. Os sorteios eu não refiz do zero; validei a cadeia de evidências registrada.

Não há bloqueante permanente aqui. Mas como auditor hostil: não ampliaria a divulgação até fechar R1–R3 e corrigir R5 — é cerca de uma semana de trabalho e desarma exatamente os ataques mais previsíveis.

BLOQUEANTES: nenhum
VEREDITO: não divulgar ainda

---

## 3. GPT 6.3 Astra — texto integral

# Auditoria externa adversarial — Faros

**Data da auditoria:** 15/12/2026  
**Objeto:** repositório integral `faros-main.zip`, com 592 arquivos.  
**Critério:** considerei bloqueante aquilo que permite alterar materialmente um resultado ou torna uma conclusão científica indefensável.

**Encontrei cinco bloqueantes.** Dois deles já atingem resultados do piloto. Os demais comprometem a possibilidade de apresentar os resultados futuros da PAP-01 e da LTS-01 como suficientemente independentes e representativos.

Não encontrei evidência de fraude deliberada. Encontrei mecanismos pelos quais seria possível produzir um resultado enviesado sem contrariar necessariamente o que o sistema automatizado aceita.

---

# BLOQUEANTES

## B1. O autor pode decidir a validade de um voto que determina o quórum

**Arquivos:** `AUDITAR.md`, itens 3, 5 e 6; `entries/TETO-01.yaml`, AU6; `analises/TETO-01/AU6/`; `PROTOCOLO.md`, seção Traduções.

Este é o problema mais grave porque **já aconteceu uma situação concreta em que a decisão do autor determinou o resultado**.

Na TETO-01, afirmação A5:

1. Uma auditora realizou as duas etapas no Gemini e recebeu um veredito de confirmação.
2. O link dessa conversa não pôde ser verificado externamente.
3. A mesma pessoa repetiu o procedimento no Claude, depois de já conhecer a etapa 2.
4. Declarou que não havia realizado auditoria anterior.
5. O autor sabia da tentativa anterior, mas decidiu não pedir esclarecimento à auditora.
6. O segundo voto foi aceito e completou o quórum necessário para V2.

O próprio registro reconhece que o autor era a única testemunha de parte desses acontecimentos e que a decisão de aceitar a segunda tentativa não havia sido publicada previamente.

Há uma justificativa plausível para aceitar a repetição, prevista no item 3 do AUDITAR. Entretanto, existe uma tensão com a regra de traduções, que considera uma segunda leitura da mesma afirmação não cega.

O problema central é a possibilidade de a parte interessada interpretar essa tensão depois de conhecer os vereditos.

**Impacto:** retirando a AU6, a A5 passa de três para dois votos válidos e perde a sustentação para V2.

**Correção:** submeter a AU6 a uma decisão externa independente, suspender provisoriamente o V2 da A5 e estabelecer uma regra prospectiva e uniforme para repetições, contradições e entregas inválidas.

---

## B2. O recibo permite aceitar uma etapa 1 deliberadamente alterada

**Arquivos:** `AUDITAR.md`, itens 7, 8 e 11; `scripts/gerar_site.py`, funções `recibo()` e `aviso_recibo()`; registros AU5, AU6 e AU7 da TETO-01.

O recibo verifica o código da versão, o código final e algumas linhas do arquivo Lean.

Entretanto, o assistente não recalcula o hash do conteúdo recebido. Ele reproduz códigos fornecidos pelo próprio material.

Assim, uma entrega pode apresentar um recibo correto mesmo que:

- O Texto 1 tenha sido alterado.
- A afirmação matemática tenha sido modificada.
- O enunciado clássico tenha sido substituído.
- Instruções adicionais tenham influenciado o veredito.
- O PDF anexado seja diferente da obra indicada.

O próprio AUDITAR reconhece expressamente essa limitação. O item 8 ainda dispensa a declaração escrita de que o conteúdo foi colado sem alterações, anteriormente exigida pelo item 7.

Na PAP-01, A3 e A6, o problema aumenta porque o item 11 permite conferir a presença do PDF somente pelo nome quando seu conteúdo não está visível.

**Impacto:** um voto pode satisfazer as condições documentais de cegueira sem que o material efetivamente julgado corresponda ao material oficial.

Isso também atinge a confiança nas leituras já registradas da TETO-01.

**Correção:** exigir que todo o material decisivo da etapa 1 seja verificável por terceiros e manter entregas com conteúdo oculto apenas como evidência complementar, fora do quórum principal.

---

## B3. O quórum pode ser fabricado ou manipulado por seleção de votos

**Arquivos:** `scripts/validate.py`, linhas 112–136, 222–248 e 292–306; `PROTOCOLO.md`, seções Regras de decisão e O que a máquina confere; `AUDITAR.md`.

Realizei testes adversariais sobre o validador utilizando entradas sintéticas em memória, sem alterar os registros originais.

| Teste realizado | Resultado do validador |
|---|---|
| Três variantes de um mesmo nome, com três confirmações | Aceitou V2 |
| Nome público do mantenedor declarado como auditor externo | Aceitou |
| Três votos associados a versões diferentes de `texto_votado` | Aceitou |
| Quatro votos unânimes | Aceitou como decisão |
| Pergunta de fidelidade com apenas um item artificial e relatório agregado fictício | Aceitou como resolvida |
| Três confirmações seguidas de duas refutações | Calculou contestada |

O último caso evidencia outro problema. Pelo protocolo, três confirmações iniciais encerrariam a votação. O algoritmo considera o conjunto final de votos e não verifica se a votação deveria ter sido encerrada anteriormente.

Também não existe um registro público obrigatório de todas as entregas recebidas, inclusive as recusadas, com ordem cronológica verificável.

O autor ou responsável pelo registro pode, portanto, selecionar quais entregas incorporar e em que ordem, antes que o público consiga reconstruir a votação.

O PROTOCOLO reconhece boa parte das limitações de identidade e revisão manual. O reconhecimento é positivo, mas não impede materialmente a manipulação.

**Correção:** implementar identificadores persistentes de leitores, registro cronológico de todas as entregas e recusas, encerramento automático no primeiro quórum válido e revisão independente das decisões de admissibilidade.

---

## B4. A PAP-01 não sustenta uma estimativa representativa dos 7.345 teoremas

**Arquivos:** `analises/PAP-01/PREREGISTRO.md`, seções 4, 5, 9 e 10; `kits/ITENS.md`; `montagem.yaml`; `substituicoes-registro.json`.

O sorteio é aleatório. A amostra que sobrevive à montagem depende de condições adicionais.

Reconstruí a sequência de substituições.

| Item retirado | Substituto | Motivo |
|---|---|---|
| A2 | A11 | Fonte sem enunciado identificável |
| A7 | A12 | Fonte sem enunciado identificável |
| A10 | A13 | Divergência na identificação |
| A5 | A14 | Fonte sem acesso adequado |
| A11 | A15 | Fonte sem enunciado identificável |
| A14 | A16 | Fonte sem enunciado identificável |
| A15 | A17 | Fonte sem enunciado identificável |
| A16 | A18 | Fonte sem enunciado identificável |

Consequentemente:

- **40% dos dez itens originalmente sorteados foram retirados.**
- Oito dos primeiros 18 itens examinados foram descartados.
- Somente seis dos dez itens originais permanecem.
- A12 e A17 ainda estão em preparação.

Não encontrei quebra da ordem da reserva.

O problema é estatístico e conceitual. A dificuldade de encontrar um enunciado clássico correspondente pode estar diretamente relacionada ao fenômeno investigado.

Um teorema cujo nome não permite identificar a fonte clássica pode ser justamente um caso importante para avaliar a qualidade das anotações `exactMatch`.

A exclusão desses casos pode enviesar a taxa estimada de não fidelidade. Os intervalos previstos na seção 9 não corrigem esse mecanismo de seleção.

O pré-registro reconhece parte desse viés, mas mantém conclusões quantitativas sobre a população original.

**Correção:** preservar os dez sorteados originais como amostra principal, registrar impossibilidade de identificação como desfecho próprio e apresentar os substitutos separadamente, sem extrapolar automaticamente seus resultados aos 7.345 itens.

---

## B5. A regra da fonte permite atribuir ao PaperLib uma promessa diferente da que ele efetivamente fez

**Arquivos:** `analises/PAP-01/PREREGISTRO.md`, seções 5 e 9; `kits/PAP-01-A13/REGRA-DA-FONTE.md`; `montagem-registros/correcoes-2026-12-13-ensaios.md`, seção 2; kit A13.

A A13 é o exemplo mais perigoso do repositório.

A identificação do teorema de Erdős–Kac apresenta duas possibilidades documentadas:

- O teorema geral da página 739, sobre funções aditivas.
- O caso particular da página 738, sobre o número de fatores primos distintos.

As duas identificações cegas iniciais escolheram o teorema geral.

Entretanto, uma auditoria posterior do próprio Faros concluiu que o critério de escolha era **ambíguo**.

Há ainda uma inconsistência importante. O arquivo `REGRA-DA-FONTE.md` afirma que prevalece o principal, enquanto a auditoria posterior observa que essa preferência está escrita para o passo 2(ii), e o item foi identificado pelo passo 2(iii).

O agravante aparece no material da etapa 2. A anotação do PaperLib especifica:

> Proves the classical Erdos-Kac central limit theorem for omega(n)

O arquivo Lean também utiliza `cardDistinctFactors`.

Portanto, existe uma diferença material entre verificar a correspondência com o teorema geral escolhido pelo Faros e verificar a correspondência com o resultado particular indicado pela anotação.

Mesmo que três leitores concluam que o Lean é mais restrito que o teorema geral, isso não demonstraria, isoladamente, que o PaperLib errou ao classificar o resultado particular.

Não estou emitindo um voto sobre a A13. Estou identificando uma falha na interpretação possível do resultado.

**Correção:** manter a comparação pré-registrada, classificar a ambiguidade como limitação do item e impedir que uma divergência dependente da escolha da fonte seja contabilizada automaticamente como erro do rótulo `exactMatch`.

---

# RESSALVAS

## R1. Os desvios modificam efetivamente o desenho experimental

Os desvios estão registrados, mas alguns alteram condições relevantes.

| Estudo | Desvio | Avaliação |
|---|---|---|
| PAP D1 | Espelho do catálogo | Preserva o desenho |
| PAP D2 | Definições de bibliotecas adicionais | Amplia o material permitido na etapa 1 |
| PAP D3 | Fontes abertas para A3 e A6 | Compatível com a regra original |
| PAP D4 | Correção da apresentação das referências | Editorial |
| PAP D5 | Prazo específico para obtenção do livro da A12 | Introduz um limite depois de conhecido o item |
| LTS D1 | Reprodução de texto da OEIS | Contraria a proibição original de reprodução |
| LTS D1a | Entrada inteira, exceto links, e sequências relacionadas | Altera o contexto disponível ao leitor |
| LTS D2 | Data alternativa e identificação pelo comentário Lean | Modifica a operacionalização da fonte original |

O D5 da PAP merece atenção. O prazo de 31/12/2026 foi criado especificamente para a A12 depois do sorteio. Existe a salvaguarda de anular o salto caso o auditor obtenha a obra, mas falta uma regra uniforme para todos os casos equivalentes.

Na LTS, a alteração de maior importância é utilizar o comentário do próprio arquivo formalizado para identificar a conjectura original quando falta o texto-fonte nos metadados.

Isso introduz uma dependência circular parcial na identificação do objeto auditado.

**Recomendação:** publicar uma tabela consolidada de desvios, distinguindo aqueles que alteram apresentação, elegibilidade, material disponível e interpretação científica.

## R2. Houve alterações de kits depois de o autor conhecer respostas experimentais

**Arquivo:** `analises/PAP-01/montagem-registros/correcoes-2026-12-13-ensaios.md`.

O autor experimentou oito kits no ChatGPT e no Sabiá.

No A1, identificou que uma passagem do artigo produzia interpretações diferentes e modificou a apresentação da transcrição.

A correção passou por nova auditoria cega, inclusive com uma primeira proposta rejeitada. Isso é uma mitigação relevante.

Contudo, dizer que uma alteração ocorreu antes de qualquer leitura registrada não equivale a dizer que ocorreu antes de qualquer resultado conhecido.

A distinção deve aparecer explicitamente nos relatórios.

## R3. A proteção contra ambiguidades não se aplica aos dois estudos em andamento

**Arquivo:** `PROTOCOLO.md`, seção Pré-registros fixados a partir de 11/12/2026.

A regra que impede resolver ambiguidades depois de conhecido o resultado é metodologicamente boa.

Entretanto, o próprio protocolo exclui expressamente a PAP-01 e a LTS-01 de sua aplicação obrigatória, inclusive quanto a desvios posteriores.

Isso é especialmente relevante para a A13. A decisão conservadora adotada ali é uma escolha registrada do responsável, sem a mesma garantia normativa dos estudos futuros.

## R4. A etapa 1 da LTS pode conter informações que influenciam o julgamento

**Arquivos:** `analises/LTS-01/kits/*/*.lean.txt` e `oeis-trechos/`.

Nos arquivos Lean examinados, encontrei comentários que apresentam:

- Justificativas da interpretação matemática adotada.
- Afirmações de equivalência.
- Controles já demonstrados na prova.
- Identificação do modelo de IA que produziu a formalização.

Na A1, por exemplo, o próprio comentário explica por que a interpretação escolhida reproduz os dados da sequência.

Na A7, a entrada OEIS A225660 contém uma demonstração de um teorema auxiliar antes da conjectura marcada. O teorema auxiliar é diferente da conjectura testada, mas fornece contexto matemático adicional.

Isso pode influenciar tanto a fidelidade quanto a avaliação de trivialidade.

Os dez kits da LTS continuam em preparação, portanto ainda há oportunidade de corrigir esse ponto.

## R5. O site exagera algumas garantias do projeto

**Arquivos:** `scripts/gerar_site.py`, especialmente linhas 510–518 e 760–768; `README.md`; `README.en.md`.

Encontrei as seguintes inconsistências no site gerado localmente:

| Informação pública | Situação encontrada |
|---|---|
| Cada pergunta possui critério escrito antes | 12 das 15 entradas são retroativas |
| Os dez teoremas sorteados da PAP | Quatro dos dez originais foram substituídos |
| README informa 12 de 13 entradas retroativas | Atualmente são 12 de 15 |
| PAP ainda não possui afirmações | Existem oito afirmações registradas |
| Quórum exige três pessoas concordantes | Depois de divergência, são necessários quatro de cinco |

Há também uma inconsistência interna na `nota_de_estado` da RAM-06, que conserva a narrativa de dois votos e posteriormente registra o terceiro.

Esses problemas são facilmente verificáveis por um crítico externo.

### O projeto acusa terceiros antecipadamente?

**Não encontrei uma acusação categórica de erro contra um item específico da PAP-01 ou da LTS-01 nas páginas públicas e nos textos de votação examinados.**

Encontrei, porém, formulações que podem induzir essa leitura:

- O uso de aspas em problemas “resolvidos” no título da LTS.
- O exemplo público de alguém ter provado uma versão mais fácil do que anunciou.
- A expressão segundo a qual o nome promete outra coisa.
- O tratamento de divergência como erro do rótulo `exactMatch` sem separar ambiguidades bibliográficas.

O site deve evitar antecipar a direção do erro possível e apresentar igualmente as possibilidades de equivalência, fortalecimento, enfraquecimento e insuficiência de informação.

## R6. Licenças e reprodução de conteúdo de terceiros

**Arquivos:** `README.md`, `LICENSE-docs`, pré-registros, `analises/PAP-01/montagem.yaml` e `analises/LTS-01/oeis-trechos/`.

### PaperLib

Os arquivos Lean examinados apresentam atribuição, licença Apache-2.0, identificação do commit e indicação das alterações realizadas.

Não encontrei, nesses materiais, uma incompatibilidade evidente com a licença declarada.

### OEIS

A LTS já mantém no repositório onze arquivos de conteúdo da OEIS, incluindo uma sequência relacionada.

A reprodução integral não é automaticamente incompatível com a CC BY-SA 4.0. O problema é assegurar que a atribuição, a licença e as modificações permaneçam identificáveis em todas as cópias distribuídas.

Os arquivos brutos em `oeis-trechos/` não trazem individualmente o cabeçalho completo que o gerador acrescenta aos kits finais. O README geral também não apresenta uma exceção suficientemente explícita para esses materiais.

### Artigos científicos

Este é o ponto mais vulnerável.

Embora os kits A3 e A6 forneçam somente a referência e solicitem o PDF ao participante, o próprio repositório público mantém as transcrições extensas no `montagem.yaml`.

Recalculei a contagem utilizando a regra do gerador.

| Item | Palavras informadas no D3 | Palavras no arquivo atual |
|---|---:|---:|
| A3 | 277 | 278 |
| A6 | 463 | 594 |

Assim, a proteção aplicada ao kit não impede a distribuição das transcrições pelo repositório.

O limite de 150 palavras é uma convenção interna do projeto. Não constitui, por si só, garantia de autorização jurídica.

**Recomendação:** retirar as transcrições longas do material público, preservar referências e hashes, esclarecer as exceções de licença no README e revisar as atribuições dos arquivos brutos da OEIS.

Esta é uma avaliação de conformidade documental baseada exclusivamente no anexo. Não determinei juridicamente a ocorrência de infração autoral.

## R7. Dependência de Claude e independência das auditorias

**Arquivos:** `analises/LTS-01/AUDITORIA-desenho.md`, registros de montagem da PAP, `kits-ferramentas/LEIA-ME.md`, `PROTOCOLO.md` e `AUDITORES.md`.

A utilização de Claude está declarada em diversos documentos.

Encontrei instruções explícitas para realizar a montagem em uma conversa nova com Claude, registros de identificação realizados com Claude e auditorias de desenho conduzidas por agentes operados pelo autor.

Também encontrei referências a Claude ou Anthropic em cinco dos dez arquivos Lean sorteados da LTS.

Existe, portanto, um risco de correlação entre:

- A IA que participou da formalização original.
- A IA utilizada para preparar o material.
- A IA utilizada para auditar o material.
- A IA eventualmente utilizada pelo leitor externo.

Uma conversa nova reduz o compartilhamento de contexto, mas não elimina os vieses comuns de uma mesma família de modelos.

O projeto reconhece parcialmente esse problema. Entretanto, a diversidade de famílias é recomendada no piloto e não constitui requisito efetivamente aplicado pelo validador.

Não encontrei evidência documental de vínculo financeiro com a Anthropic.

**Recomendação:** declarar a concentração de modelos na apresentação pública e exigir participação de pelo menos duas famílias independentes nos quóruns destinados a sustentar resultados científicos.

## R8. Os intervalos estão numericamente corretos, mas algumas interpretações são excessivas

**Arquivos:** pré-registros PAP-01 e LTS-01, seção 9.

Recalculei independentemente os intervalos bilaterais de Clopper–Pearson de 95%.

| Não fiéis | Itens decididos | Intervalo recalculado |
|---:|---:|---:|
| 0 | 10 | 0%–30,85% |
| 1 | 10 | 0,25%–44,50% |
| 2 | 10 | 2,52%–55,61% |
| 3 | 10 | 6,67%–65,25% |
| 5 | 10 | 18,71%–81,29% |
| 0 | 8 | 0%–36,94% |

As tabelas dos pré-registros estão corretas como aproximações.

Contudo:

- O limite inferior de 6,67% não sustenta literalmente “ao menos 7%”.
- O limite inferior de 18,71% não sustenta literalmente “ao menos 19%”.
- O intervalo entre os decididos não corrige automaticamente a ausência de quórum seletiva.
- As substituições por inacessibilidade ou identificação da fonte introduzem outro mecanismo de seleção.
- Leitores repetidos e modelos semelhantes podem gerar erros correlacionados.
- Não existem controles destinados a estimar a sensibilidade e a especificidade dos leitores.

Os resultados medirão diretamente a frequência de classificações produzidas pelo procedimento Faros. A interpretação como taxa verdadeira de erros exige hipóteses adicionais.

## R9. A proteção contra divulgação antecipada de votos é parcial

**Arquivos:** `scripts/gerar_site.py`, funções `montar()`, `decididos_fid()` e `pontos_refuta()`.

O site esconde a contagem individual de votos nas leituras de fidelidade, o que é positivo.

Entretanto:

- Os votos registrados podem continuar acessíveis no repositório.
- A etapa 2 é liberada por confirmação do próprio usuário.
- A ordenação interna dos kits considera o número de votos.
- Os pontos de refutação são acrescentados fora do código de auditoria do kit.
- A seleção de kits abertos não verifica diretamente o prazo de votação.

O último ponto pode manter disponível um kit sem quórum depois do encerramento previsto, embora o validador recuse votos posteriores ao prazo.

Não existe um mecanismo efetivo de compromisso e revelação no piloto.

## R10. Estudos antigos e consistência das conclusões

### RAM-06

Recalculei os intervalos a partir dos cem nulos arquivados.

| Estatística | Recalculado |
|---|---:|
| Ω | [7, 8] |
| Rᵦ | [3,10026; 3,84018] |
| Nulos com Ω igual a 7 | 63% |

Os números conferem.

A fragilidade está na passagem do resultado para a conclusão. O critério original menciona 95%, o pré-registro utiliza 97,5% e o resultado depende da inclusão da borda.

A decisão de manter a pergunta aberta foi correta.

A afirmação A4 deve continuar explicitamente limitada à convenção adotada, especialmente porque os três votos válidos foram confirmações **com ressalvas**.

### RAM-11

Recalculei os intervalos dos cem nulos em 10 × m.

| Estatística | Recalculado |
|---|---:|
| Ω | [5, 7] |
| Rᵦ | [3,13808; 4,49733] |

Os valores conferem. A limitação relacionada à mistura das cadeias continua relevante.

A auditagem de três cadeias por leitor constitui uma verificação parcial da implementação e não uma reprodução independente de toda a distribuição.

### RAM-07

Examinei os mil nulos principais arquivados.

As seis métricas reais publicadas estão fora dos respectivos extremos empíricos dos nulos. A conclusão numérica é compatível com o procedimento informado e com a correção de Holm.

A manutenção em V0, sem auditoria externa concluída, é adequada.

### TETO-01

A separação entre a integral formalizada em Lean, sua interpretação probabilística e as afirmações empíricas é uma das decisões metodológicas mais cuidadosas do projeto.

O problema identificado na A5 está na admissibilidade do terceiro voto. Não encontrei, nesta auditoria, fundamento para declarar falsa a demonstração Lean.

---

# O que eu atacaria primeiro em um post público

Usaria três fatos documentados pelo próprio Faros.

### 1. O terceiro voto da primeira afirmação V2

> A primeira afirmação V2 do Faros depende de uma auditora que já havia realizado as duas etapas, repetiu a avaliação em outra IA e teve o voto aceito por decisão do próprio autor, que reconhece ser a única testemunha de parte do processo.

É a crítica mais difícil de responder porque envolve um resultado efetivamente divulgado.

### 2. A composição real da amostra da PAP

> O Faros anuncia dez teoremas sorteados, mas retirou quatro dos dez originais e precisou examinar dezoito para compor a amostra atual. Sete exclusões decorreram de dificuldades para identificar o próprio enunciado que pretendia comparar.

A crítica atinge diretamente a validade da extrapolação estatística.

### 3. O recibo apresentado como garantia de cegueira

> O mecanismo de verificação aceita textos ocultos e o próprio protocolo admite que alterações deliberadas na pergunta podem passar despercebidas.

Esse argumento compromete a confiança na independência do procedimento, mesmo sem apresentar uma denúncia de fraude.

**Eu não começaria atacando o drand, os cálculos estatísticos ou as provas Lean.** O material disponível oferece defesas consideravelmente melhores nesses pontos.

---

# As três coisas mais fortes do projeto

## 1. O sorteio possui uma arquitetura de reprodutibilidade sólida

Sementes públicas, algoritmos determinísticos, commits fixados, hashes, múltiplos servidores do drand, registros de verificação BLS, controles negativos e reservas ordenadas reduzem substancialmente a liberdade de escolha manual da ordem sorteada.

## 2. O histórico preserva decisões desfavoráveis ao próprio autor

O Faros registra votos invalidados, resultados reabertos, auditorias reprovadas, tentativas malsucedidas e ambiguidades metodológicas.

A manutenção da RAM-06 aberta, mesmo depois de alcançar V2 em uma afirmação, é um exemplo particularmente importante.

## 3. A distinção entre validade formal e correspondência semântica é bem construída

O projeto reconhece que:

- Uma prova Lean correta pode formalizar outro enunciado.
- Uma formalização mais forte pode resolver o problema original.
- Uma divergência de enunciado não implica necessariamente erro matemático.
- A aprovação de uma afirmação não resolve automaticamente a pergunta científica.

Essa distinção sustenta o mérito científico da proposta.

---

# O que conferi e como

Realizei inspeção documental, leitura de código, execução de testes e recálculos independentes.

| Verificação | Resultado |
|---|---|
| Inventário do repositório | 592 arquivos |
| Validação das entradas | 15 entradas válidas |
| Testes oficiais do validador | Aprovados |
| Testes dos kits do site | Aprovados |
| Testes de segurança do site | Aprovados após indexação local dos 592 arquivos |
| Geração local do site | Concluída |
| Integridade dos arquivos dos 20 kits PAP/LTS | 160 hashes conferidos |
| Arquivos disponíveis dos dois sorteios | 24 hashes conferidos |
| Concordância das respostas dos quatro servidores drand | Confirmada nos dois sorteios |
| SHA-256 das assinaturas e sementes finais | Conferidos |
| Ordem relativa dos 50 identificadores publicados por estudo | Conferida |
| Horários das rodadas | Conferidos |
| Ordem das substituições PAP | Conferida |
| Intervalos Clopper–Pearson | Recalculados |
| Resultados arquivados RAM-06, RAM-07 e RAM-11 | Recalculados nos aspectos descritos |
| Testes adversariais do quórum | Falhas demonstradas |

### Limitações desta auditoria

Segui a instrução de utilizar exclusivamente o repositório fornecido.

O ZIP não contém o histórico Git original, os 120 arquivos primários do catálogo utilizado na PAP nem os três arquivos primários da população LTS. Assim, não foi possível comprovar independentemente a anterioridade dos pré-registros ou reconstruir integralmente as populações sorteadas.

A dependência `py_ecc` não estava disponível no ambiente, impedindo a reexecução criptográfica das assinaturas BLS e dos testes de geração de kits que dependem dela. Conferi os registros arquivados e os cálculos SHA-256 disponíveis.

Também não recompilei as provas Lean, não consultei conversas externas nem confrontei as transcrições com artigos ausentes do anexo.

Esses limites impedem uma certificação integral da cadeia de evidência.

---

# Conclusão

O Faros possui mérito como iniciativa experimental de ciência aberta. O repositório demonstra preocupação incomum com rastreabilidade e correção de erros.

Ainda assim, a transparência com que uma fragilidade é documentada não elimina seu efeito sobre a validade do resultado.

A divulgação institucional como projeto piloto em desenvolvimento é defensável, desde que as limitações sejam apresentadas claramente. A divulgação de resultados como evidência científica independente sobre a qualidade de projetos de terceiros ainda não está suficientemente sustentada.

**BLOQUEANTES: B1 — admissibilidade de votos pelo autor; B2 — integridade insuficiente da etapa cega; B3 — manipulação do quórum; B4 — representatividade da amostra PAP; B5 — atribuição indevida de divergências ao PaperLib.**  
VEREDITO: não divulgar ainda
