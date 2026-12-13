# PAP-01: correções de kits a partir de ensaios do autor (13/12/2026, ~15h50–16h50)

O autor rodou os 8 kits abertos (A1, A3, A4, A6, A8, A9, A13, A18) no ChatGPT e no Sabiá. **São ensaios do autor, não votos:** nada disso entra em `entries/` nem conta como leitura. Os ensaios só serviram para achar defeitos de kit; nenhum veredito dos ensaios foi passado aos agentes abaixo.

Segundo o autor, A3, A4, A6, A8, A9 e A18 se comportaram bem (as divergências entre IAs vieram de profundidade de leitura, não do kit). Os achados que pediram ação estão abaixo.

## 1. A1: afirmação (1) do Abstract fora do enunciado

A transcrição incluía, do Abstract, "We shall prove: (1) For n sufficiently large, A(n) is independent of n.", que é o teorema principal de Brodmann sobre A(n) = Ass(M/I^nM), e não o enunciado do item (B(n), partes graduadas). Nada a marcava como contexto. Nos ensaios, uma IA a tratou como auxiliar e a outra como parte do teorema: mesma matemática, vereditos diferentes por causa do kit. (A auditoria cega da rodada 5 já tinha apontado isso como ressalva 2.)

**Primeira tentativa (reprovada):** cortar "We shall prove: (1) …" com "[...]" e trocar "proof sentences" por "sentences" na nota (código previsto 0c16d252…). Auditor cego novo, com a obra: **reprovado**. Sem o (1), "asymptotic value" fica sem o sentido que a obra lhe dá (o (1) é o único lugar que o fixa; na p. 17, "the asymptotic value A* of A" remete a ele), e um leitor pode ler o valor assintótico de uma sequência crescente como a união, sem estabilizar. Também apontou "B(n) ⊆ A(n + 1)" e "B(n) is increasing for large n" na frase do item. Relatório em `auditoria-a1-2026-12-13-rodada1-reprovada.md` (nesta pasta).

**Segunda tentativa (a outra opção pedida pelo autor: marcar, sem interpretar, o que é enunciado do item e o que é contexto):** o (1) volta, e o arquivo ganha três linhas do kit, fora da citação, que só põem no texto as partes que a referência já nomeia:
- `[Kit marker: context, from the Abstract (p. 16).]`
- `[Kit marker: context, notations before (3) (p. 16).]`
- `[Kit marker: statement of the item, the unnumbered sentence after (7) (p. 17).]`

A nota de notação diz que as linhas "[Kit marker:" são do kit e não fazem parte da citação, e passa a dizer "The source's own sentences" (ressalva 1 da rodada 5). Só o arquivo `PAP-01-A1-classical-statement.txt` muda no kit (a fórmula do gerador foi conferida: reproduz byte a byte o arquivo antigo a partir do `montagem.yaml` antigo). 116 palavras, contando as marcações.

- Código antigo: ed31aa48dfcb96dbfeb26ac026b0aed23827a7452d75415dfca66749fbddb2ea (seção movida para `auditoria-kits-historico.md`).
- Código previsto: 5c354f5d15135ac3ce524b021bb5740053bbdfd1f567bd570184c99a67ef247d. Se o gerador escrever outra coisa, a porta mantém o kit fechado.
- **Auditoria cega (agente novo, com a obra): aprovado**, sem bloqueantes, em `kits-auditoria/auditoria-kits-2026-12-13-a1.md`. A identificação dele na fase 1 coincide (frase sem número depois de (7), p. 17). Ressalvas: "B(n) is increasing for large n" é afirmação da obra dentro da própria frase citada (não pede outro corte); "asymptotic value" só tem sentido pelo (1), que está citado como contexto; DOI não conferido (sem internet).
- Conferido aqui: a porta (`kits_comum.pendencia_auditoria`) aceita a seção com o código previsto e recusa com outro código; com o kit previsto no lugar, `gerar_site.py`, `test_site_kits.py` e `test_site_seguranca.py` passam (simulação desfeita antes do commit).

## 2. A13: qual enunciado a regra da fonte manda transcrever

A obra traz o THEOREM geral da p. 739 (função aditiva f qualquer) e, à parte, o caso de ν(m) na introdução (p. 738), chamado de caso f(p) = 1 no §6 (p. 742). O kit usa o da p. 739.

Pergunta a um auditor cego novo (agente sem contexto). Recebeu só a "Regra da fonte" do PREREGISTRO (seção 5, passos 0–6), o nome pela regra 0 ("Classical Erdős–Kac central limit"), o fato de que a nota de anotação não localiza número nem página (necessário para o passo 2(i)) e as imagens das pp. 738–742. SHA-256 das imagens iguais aos de `identificacao-cega-2026-12-12-rodada2.md` e `-rodada3.md`. Não soube de ensaios nem de vereditos.

**Resposta: AMBÍGUO.** Resumo do relatório:
- (i) não se aplica (a nota não localiza nada).
- (ii) não se aplica: os únicos enunciados numerados são os Lemmas 1–5, sem o nome; o THEOREM e o resultado sobre ν(m) não têm número nem nome. A cláusula "havendo principal e corolários com o mesmo nome, o principal" fica dentro do (ii) e só vale quando o (ii) se aplica.
- (iii) aplica-se, mas o texto do (iii) não traz critério entre o teorema principal e um caso particular enunciado à parte; o nome casa igualmente com os dois ("Classical" não aponta para nenhum). Falta na regra uma frase equivalente a "havendo principal e caso particular que casem com o nome, o principal" (ou o contrário). O que a regra tem é só o mecanismo: duas identificações independentes que precisam concordar.

**Decisão (regra de 11/12: ambiguidade achada depois do resultado não se decide para resolver a pergunta):** ambiguidade registrada; o kit do A13 fica como está (código a8e2f36b… não muda). Observação: pelo mecanismo do (iii), a identificação cega da montagem (12/12) e a da auditoria cega do kit (rodada 5) concordaram na p. 739; esta pergunta nova não é uma terceira identificação do (iii), e sim uma leitura da regra.

Pendência para a rodada seguinte de desenho (não para a PAP-01 em curso): se o Faros quiser, um desvio datado que acrescente ao passo 2(iii) o critério "principal vs. caso particular", valendo só para estudos novos.

## 3. Varredura cega dos 8 kits abertos

Um agente cego novo recebeu só os arquivos `*-classical-statement.txt` dos 8 kits (e, para A3 e A6, cujo arquivo só traz a referência, a transcrição registrada no `montagem.yaml`) e o nome de cada item pela regra 0. Pergunta: (i) afirmação além do enunciado do item, sem marcação (padrão do A1); (ii) indício, no próprio texto, de que a obra traz à parte um enunciado mais próximo do nome (padrão do A13). Só apontar.

Achados (cada um vira item da próxima rodada, com a mesma regra do item 2: decide a regra, não o resultado):
- **A1 (i):** a afirmação (1) (tratada acima, com marcação) e, dentro da própria frase do item, "Using B(n) ⊆ A(n + 1) and the fact that B(n) is increasing for large n". Esta segunda parte é a frase do item como a obra a escreve; cortar o meio da frase mudaria a citação. Fica para a auditoria cega do A1 e para a próxima rodada.
- **A4 (ii):** o nome diz "sequential (rectangular form)", e a transcrição só tem a forma com ε. O texto não indica que a obra tenha uma versão sequencial à parte (a auditoria da rodada 5 já registrou: a forma ε implica a sequencial). Conferir na obra se há enunciado sequencial/retangular à parte.
- **A6 (i):** nas partes de definição (§§5, 7, 9), três frases afirmativas: "There exist perfect ideals in ℜ … The intersection of all such perfect ideals is a perfect ideal which contains σ", "A finite system of elements is a basis for itself", "The totality of forms with coefficients in 𝒥 is a difference ring". Kit longo: o leitor lê na obra (PDF), não na transcrição; avaliar se o arquivo do kit precisa dizer quais trechos são o enunciado.
- **A13 (i):** "Obviously f(m) = Σ_{p|m} f(p)." antes do THEOREM, sem marcação. É consequência das hipóteses, dentro do §1 que o kit cita.
- **A18 (ii):** "La probabilité pour qu'un nombre soit absolument normal est encore égale à l'unité": o "encore" indica que a obra afirmou antes, à parte, o caso de "normal" (base 10). Conferir na obra (Borel 1909, §§12–13) se esse enunciado anterior é o mais próximo do nome "Émile Borel's normal number" pela regra.
- Sem achado: A3, A8, A9.

## 4. Etapa 2: o "exactMatch" não é evidência independente

Num ensaio, o ChatGPT chamou o `exactMatch` da anotação do PaperLib de "evidência independente que reforça" a leitura. É o contrário: a anotação é a afirmação que a PAP-01 testa.

**Não feito agora (pendência do próximo lote de correções):** o `Text-2-to-paste.txt` de cada kit está no `SHA256SUMS`, portanto no código de auditoria. Acrescentar a frase muda o código dos 8 kits abertos e pede nova auditoria de todos. Frase proposta para o item 1 do Text-2 (modelo `kit-modelo/Text-2-to-paste.txt`): "This annotation is the claim being tested here, not independent evidence: a relation such as exactMatch is PaperLib's own statement that the Lean matches the classical theorem."
