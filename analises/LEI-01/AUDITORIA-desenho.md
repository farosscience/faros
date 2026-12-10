# LEI-01: auditoria cega do desenho (rascunho v0.1)

Auditor: agente sem contexto, que não sabe quem escreveu nem como. Ele teve acesso ao rascunho, ao `sortear.py`, a um clone do c0utin/vigiadopovo e aos pré-registros da PAP-01 e da LTS-01. Pediu-se que procurasse:
- escolha deixada para depois do sorteio;
- definição de "confirmado" que dependa de julgamento jurídico;
- viés de população;
- erro no intervalo, recalculado em código.

Limite: 2 rodadas.

## Rodada 1 (10/12/2026): reprovado

### Bloqueantes

**B1. "Confirmado" usava critérios jurídicos, diferentes da regra que o programa aplicou.**

Pelo código do programa:
- `lei-revogada` = o campo `identificacao.situacao` da ficha do Senado é "R" (`estruturar_todas.py`; `Todas.lean`);
- `revogado`, `vetado` e `inconstitucional` = marcas no texto (`estruturar.py`: revogad/suprimid/excluíd, vetad, declarad… inconstitucion).

O rascunho pedia outras coisas: um ato revogador identificado, uma decisão de mérito do STF "nomeando" o dispositivo e o "alcance que exige interpretação". Além disso, deixava o leitor procurar decisões do STF por conta própria, o que é uma escolha discricionária depois do sorteio. A coluna `causa` nunca aponta para o STF.

*Corrigido:* o critério passou a ser a regra do programa (seções 6.1 e 6.2). Saíram o caminho pelo STF e a busca livre.

**B2. O gatilho de "vigente contestável" pegava palavras do corpo do texto**, por exemplo "recepção de mercadorias". Isso dava margem ao leitor e contradizia o "(não se prevê)" das tabelas.

*Corrigido:*
- os gatilhos valem só nas anotações do Senado presas ao dispositivo e nos campos da ficha;
- a lista ficou fechada;
- o texto diz a quais tipos se aplica (seção 6.4).

**B3. Leituras incompletas no prazo e atribuição de itens a leitores não tinham regra.**

*Corrigido:*
- uma leitura só, ou divergência sem terceira leitura, dá "sem acordo";
- a atribuição é fixa, por ordem de inscrição e ordem do sorteio;
- o kit é igual para quem desempata (seção 9).

**B4. Em `lei-revogada` não estava claro se o endereço do alvo precisa existir na lei revogada.** O programa não confere isso.

*Corrigido:* o texto agora diz que o endereço não precisa existir (seção 6.2).

### Ressalvas

**R1. "Fonte mudou" era assimétrico e dependia da diligência do leitor.** A data real de cada download também é desconhecida, porque `baixar_todas.py` retoma de onde parou.

*Aplicada:*
- a busca da versão fixada passou a ser obrigatória, com ordem fixa;
- a limitação foi declarada (seção 5).

A regra pedida pelo desenho ficou: um ato posterior visível na página de hoje torna o item indeterminado.

**R2. A regra de C4 não dizia o que conta como "nomear" uma norma.**

*Aplicada:* C4 tem agora uma ordem fixa (número, "desta Lei", nome do glossário, última norma nomeada no dispositivo).

**R3. As marcas de revogado e o lado de quem cita estavam incompletos.**

*Aplicada:*
- "suprimido" e "excluído" entraram nas marcas de revogado;
- C2 exclui também o dispositivo que cita declarado inconstitucional.

**R4. Nos tipos de numeração, não estava claro qual dispositivo a linha aponta.**

*Aplicada:* o `dispositivo` é o irmão em que a falha é anotada, a confirmar pelo autor do Vigia do Povo (seção 6.3).

**R5. Faltavam kits-modelo e a família do modelo de IA de cada leitor.**

*Aplicada:*
- os kits-modelo por tipo passaram a ser exigidos antes de (b);
- o modelo de IA de cada leitura é registrado;
- os pares de mesma família são relatados à parte.

**R6. O prazo da lista do autor do Vigia do Povo era inconsistente, e o resultado por origem não era relatado.**

*Aplicada:*
- o prazo da lista ficou unificado: antes do commit de (d);
- o resultado por origem é relatado à parte (núcleo, Senado, CESP).

**R7. A margem antes da rodada e a leitura do limite do intervalo pediam ajuste.**

*Aplicada:*
- a margem é de 48 h antes da rodada (mínimo absoluto de 24 h);
- o texto explica que o limite de ~88% é bilateral.

**R8. Os extremos da sensibilidade e a concordância não tinham intervalo nem denominador definidos.**

*Aplicada:* os extremos têm intervalo de Clopper-Pearson e denominador definidos.

**R9. Uma frase atribuía ao README o que é do programa.**

*Aplicada:* "o programa só verifica".

### Conferências do auditor (todas bateram)

**Arquivo e commits:**
- os commits e os hashes (SHA-256 e blob);
- 4.968 linhas;
- o README desatualizado em 3c2f9288 e o README de 7f358e3b igual ao de HEAD.

**Contagens:**
- `sortear.py`: hash `73c7c86a…`, 4.958 ids, hash da lista `9d898d18…`;
- as 9 duplicatas;
- as contagens brutas e distintas por tipo;
- as esperanças em 30 e 45;
- os prefixos: 4.828, 127 e 3.

**Fontes:**
- `todas-resumo.txt`;
- `fontes.lock.json`: 15 normas, ALESP `7535f4cb…`.

**Kernel:** todas as afirmações batem com o README em 7f358e3b.

**drand:** a rodada 6747806 corresponde a 21/12/2026, 15h00 UTC.

**Intervalo:** os 12 intervalos de Clopper-Pearson batem, recalculados com scipy.

## Rodada 2 (10/12/2026): reprovado

Auditor novo, sem contexto, que não viu a rodada 1. Ele recebeu o texto já com as correções da rodada 1.

### Bloqueantes

**B1. A regra de C4 para achar a norma-alvo contrariava o código.**

O código (`remissoes`, `CAUDA`, `EXTERNA`) toma como alvo a norma nomeada **depois** do trecho. Se o trecho não traz nome e há uma norma nomeada antes, o código descarta a remissão.

O auditor contou só o formato, sem ler as linhas: 2.283 das 4.958 linhas (46%) cairiam em "não confirmado" ou "ambígua" por causa do próprio protocolo.

*Aplicado depois da rodada 2:* C4 foi reescrito pela regra do código. Vale a norma nomeada logo depois do trecho, ou "desta Lei", ou, sem nada depois, a própria norma.

**B2. Faltava a regra de época dos códigos (`EPOCAS`, ano da redação).**

São 237 linhas `lei-revogada` com alvo LEI-3071-1916, LEI-5869-1973 ou DEL-1608-1939.

*Aplicado:* a regra de época entrou em C4 e no glossário.

**B3. Faltava regra para remissões em cláusulas que revogam ou alteram.**

O README diz que elas não são verificadas. Mesmo assim, 624 falhas são "cláusulas de revogação que citam o que revogam". A decisão ficava para depois de ver os itens.

*Aplicado:*
- C6: esses itens são "não confirmado: regra", com a lista fechada de fórmulas `OPERATIVA`;
- a análise de sensibilidade traz a outra escolha;
- o ponto vai ao autor do Vigia do Povo (seção 13, ponto 10).

**B4. Não havia critério fechado para invalidar uma leitura.**

*Aplicado:*
- lista fechada de causas;
- verificação por quem não viu a classificação;
- a leitura inválida é refeita;
- todas as invalidações são relatadas.

### Ressalvas

**R1. A ficha também pode ser antiga, e a busca no Wayback precisa olhar mais de uma URL.**

*Aplicada:*
- a ficha também pode ser antiga;
- a busca no Wayback olha a URL da norma, a da publicação e a da ficha.

**R2. Uma cópia do Wayback pode ser anterior a um ato publicado antes de 09/12.**

*Aplicada:* a cópia não vale se houver ato entre a data dela e 09/12.

**R3. Os campos da ficha não estavam nomeados, e "eficácia" pegava casos com decisão do STF.**

*Aplicada:*
- só o campo `identificacao.situacao` da ficha conta;
- "eficácia suspensa (ADI …)" não é gatilho.

**R4. Não estava dito como contam os dispositivos revogados e vetados na numeração.**

*Aplicada:* eles contam como presentes, porque o código não filtra por situação.

**R5. "Itens decididos com a ajuda da `causa`" contradizia a seção 6.5.**

*Aplicada:* o item foi removido.

**R6. A situação da norma-alvo não era registrada.**

*Aplicada:* ela passou a ser registrada como descritor.

**R7. Não havia limite de leituras por pessoa.**

*Aplicada:* no máximo 5 leituras do piloto por pessoa.

### Conferências do auditor (todas bateram)

**Arquivo e população:**
- os hashes;
- N = 4.958 e o hash da lista;
- as 9 duplicatas;
- nenhuma duplicata nos quatro primeiros campos entre as linhas distintas;
- 1.588 normas;
- as contagens por tipo e por origem;
- as esperanças.

**Intervalo:** os 12 intervalos de Clopper-Pearson e os limites unilaterais (0,9050 e 0,8843).

**drand:** a rodada 6747806 corresponde a 21/12/2026, 15h00 UTC, distinta da LTS-01 (14/12) e da PAP-01 (12/12).

**Fontes e regras:**
- o README em 3c2f9288 e em 7f358e3b;
- `fontes.json` e `fontes.lock.json`;
- as afirmações sobre o kernel;
- a regra de `lei-revogada` (`situacao` "R", sem conferir o endereço);
- as marcas de `estruturar.py`.

## Situação final: entregue sem aprovação

O limite era de 2 rodadas, e a 2ª reprovou. As correções da rodada 2 foram aplicadas no texto, mas **nenhum auditor as conferiu**.

Defeitos que restam ou podem restar:

1. **C4 reescrito (seção 6.2) sem conferência.** A nova redação de C4, a regra de época e C6 não foram auditadas. É preciso conferir, de preferência contra o código e com um ensaio em linhas fora da amostra, que C4 reproduz o código nos casos comuns e não cria "ambígua" demais.
2. **C6 depende do autor do Vigia do Povo.** Contar como "não confirmado: regra" as remissões em cláusulas que revogam é uma proposta. Se ele disser que a regra declarada é outra, C6 muda antes de (b).
3. **Atribuição e invalidação de leituras não testadas.** As regras (seção 9) nunca foram usadas.
4. **Faltam peças para o congelamento.** Ainda não existem os kits-modelo por tipo, o glossário conferido nem o `sorteio_drand.py` e o workflow da LEI-01.
5. **Pontos ainda abertos para o autor do Vigia do Povo.** Os 10 pontos da seção 13.

Uma 3ª rodada de auditoria cega, depois das respostas dele e antes de (b), é condição para congelar (seção 12, item a).
