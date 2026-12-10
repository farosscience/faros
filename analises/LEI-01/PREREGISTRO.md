# LEI-01: pré-registro, RASCUNHO v0.1 (para revisão)

**Estado:** rascunho escrito em 10/12/2026, no branch `proposta/lei01-v0.1`. **Não aprovado (a auditoria cega reprovou nas 2 rodadas; as correções da 2ª não foram reauditadas), não congelado, nada sorteado.** A semente e a rodada do drand deste texto são **provisórias**. Nenhum workflow foi criado ou disparado. Nada foi comunicado ao projeto Vigia do Povo. Este texto só vale depois dos passos (a) e (b) da seção 12.

**O que quem escreveu viu da população:** o cabeçalho, as contagens por tipo e por prefixo, as 9 linhas duplicadas (seção 4) e, para entender o formato, as linhas 2, 3, 4, 5, 6, 9, 11, 13, 15, 16, 17, 18, 19, 21, 29, 33, 46, 214 e 252 de `todas.tsv`. Nenhuma linha foi conferida na fonte oficial. Ver linhas não muda o sorteio, que depende de uma aleatoriedade futura (seção 7). As linhas vistas foram usadas só para escrever as regras da seção 6.

O estudo será publicado seja qual for o resultado, inclusive os itens que ficarem sem leitura.

## 1. Pergunta

O projeto Vigia do Povo (github.com/c0utin/vigiadopovo, licença MIT, copyright "Vigia do Povo contributors") aplicou funções verificadas em Lean a 29.163 leis, leis complementares e decretos-leis federais e listou 4.967 falhas estruturais em `direito/resultados/todas.tsv`. O README dele diz que as falhas "foram conferidas por amostra no texto oficial, não uma a uma". Ele não publica uma taxa.

**O que se mede:** a proporção de achados que se **reproduzem** na fonte oficial fixada, isto é, a fidelidade da extração e da regra aplicada. **Não** se mede a proporção de falhas jurídicas reais.

Revogação tácita, não recepção sem decisão do STF e um "vigente" do Senado contestável são **indeterminado-jurídico**. Ficam fora do escopo: são contados e reportados à parte, nunca como confirmados nem como não confirmados. A análise jurídica é feita à parte pelo autor do Vigia do Povo e por um jurista. Ela não faz parte da LEI-01 e não muda a classificação de nenhum item.

O Lean garante que as funções fazem o que dizem sobre os dados que recebem. Ele não garante que os dados tirados do texto oficial estão certos: o próprio README diz que a extração não é provada ("Não provado: a extração"). A LEI-01 mede exatamente esse pedaço.

## 2. O que foi lido (fontes primárias, commits fixados)

Repositório `c0utin/vigiadopovo`, clonado em 10/12/2026.

- **População:** `direito/resultados/todas.tsv`.
  - O último commit que mudou o arquivo é `3c2f9288a8b5c08071a746c572c35148fbe57339` (09/12/2026, 19:06:05 UTC). A mensagem desse commit diz "Results regenerated from today's Senado texts".
  - O arquivo é idêntico em `ed5a304c6bfd161d169979f0685e1ddc1591a7ec` (HEAD em 10/12).
  - SHA-256 do arquivo: `92a31af0ceed9ec45341b27f7a2de03448d93fc55bce0098de56da35e2280e8d`.
  - Hash do blob no git: `139baf2bcdee6dae0da12176c2a7f9d518a15859`. O identificador no Software Heritage é, portanto, `swh:1:cnt:139baf2bcdee6dae0da12176c2a7f9d518a15859`.
  - Tamanho: 4.968 linhas (cabeçalho mais 4.967). Colunas: `tipo, norma, dispositivo, detalhe, redacao, causa`.
- **`direito/README.md`:** a versão que descreve o arquivo é a do commit `7f358e3be76c4da26e3239bd6b883a5e11f1683e`, 1 s depois de 3c2f9288, igual à de HEAD. A versão dentro do próprio 3c2f9288 está desatualizada (diz 4.966 falhas, 4.473 de remissão, 214 normas sem texto e 20.021 não verificáveis). **As regras citadas neste pré-registro são as do README em 7f358e3b.**
- **`direito/fontes.json` e `direito/fontes.lock.json` em 3c2f9288:** as 15 normas do núcleo e a fonte de cada uma.
  - CF, ADCT, LC95, CC, CPC, CP, CPP, CLT, CTN, CDC, ECA, L8112, LE e LRF vêm de uma publicação fixada do Senado (`legis.senado.leg.br/norma/<código>/publicacao/<id>`), com SHA-256 no lock.
  - CESP vem da ALESP (`https://www.al.sp.gov.br/repositorio/legislacao/constituicao/1989/constituicao-0-05.10.1989.html`), com SHA-256 `7535f4cb…9ad1` no lock.
- **`direito/scripts/baixar_todas.py` e `direito/resultados/todas-resumo.txt`:** as demais normas vêm do Senado, uma por uma.
  - O texto baixado é a compilação vigente (tipos `ATMVA`/`ATMVACD`). Sem ela, vale o texto publicado (`PUB`, `REP`). A ficha vem da API de dados abertos.
  - Endereço e SHA-256 de cada texto vão para `direito/todas.lock.json`, que **não está no git**.
  - O resumo: "29163 leis, 513472 dispositivos, 55591 remissões verificadas, 20031 não verificáveis, 4967 falhas".
- **O que o kernel cobre (README em 7f358e3b, "O que é provado e o que não é"):**
  - **Remissão (4.470 linhas).** Só os achados de remissão (`lei-revogada`, `revogado`, `inexistente`, `vetado`, `inconstitucional`: 2.568 + 1.352 + 475 + 72 + 3 = 4.470 linhas) estão nos 146 lotes de 200 leis provados pelo kernel por `decide`. Esses lotes são gerados fora do git. Uma ponte provada (`lote_ponte`) liga os lotes à função que o programa usa (`verificarRemissaoTodas`). Cada lote é condicionado a `conferirLote`, conferido em tempo de execução.
  - **Numeração (497 linhas).** Os 4 tipos de numeração (`lacuna` 209, `repeticao` 146, `unico-com-outros` 74, `fora-de-ordem` 68) são produzidos por funções provadas (`lacunas`, `foraDeOrdem` e as falhas de irmãos), rodadas em tempo de execução por `lake exe todas`. Eles **não estão nesses lotes**: "A numeração das leis fora do núcleo não está nos lotes". O programa só verifica a numeração nas normas com compilação atualizada.
  - **Extração.** Em nenhum caso o kernel cobre a extração.
  - **O que o README diz da conferência.** O README diz duas coisas. Sobre o corpus do núcleo (82 falhas): "Cada falha do corpus foi conferida no texto". Sobre todas as leis federais: "As falhas foram conferidas por amostra no texto oficial, não uma a uma".
- Lidos também: o README da raiz (o que o site é) e `LICENSE.md` (MIT).

## 3. Licenças

- `todas.tsv` e o README do Vigia do Povo estão sob a licença MIT ("Copyright (c) 2026 Vigia do Povo contributors"). O kit pode copiar a linha sorteada e o trecho do README com a regra do tipo, sempre com o aviso MIT e o link fixado no commit. Essas cópias **não ficam sob a CC BY 4.0** dos documentos do Faros.
- Textos de leis e de constituições não são protegidos por direito autoral (Lei 9.610/1998, art. 8º, IV). O leitor pode transcrever o dispositivo no registro da leitura.

## 4. População e unidade de amostragem

**Unidade:** a linha de `todas.tsv` no commit 3c2f9288. Cada linha é identificada pelo número da linha no arquivo (2 a 4968, escrito `L0002`…`L4968`). O SHA-256 da linha (sem a quebra de linha) serve só como conferência.

**Duplicatas: colapsadas, N = 4.958.** Há 9 linhas idênticas, byte a byte, a uma linha anterior:

| linha repetida | igual à linha | tipo |
|---|---|---|
| 16 | 15 | inconstitucional (CESP, art. 58) |
| 345 | 344 | repeticao (DEL-200-1967) |
| 347 | 346 | repeticao (DEL-200-1967) |
| 736 | 735 | repeticao (LCP-123-2006) |
| 832 | 831 | repeticao (LEI-1002-1949) |
| 2699 | 2698 | revogado (LEI-14284-2021) |
| 2891 | 2890 | fora-de-ordem (LEI-1505-1951) |
| 2893 | 2892 | repeticao (LEI-1505-1951) |
| 4530 | 4529 | repeticao (LEI-8958-1994) |

A população é a das 4.958 linhas distintas, cada uma identificada pela primeira ocorrência. As 9 repetidas não são sorteáveis.

**Por que colapsar:**
1. Duas linhas idênticas são a mesma afirmação, e a leitura de uma é a leitura da outra.
2. Contar as duas daria probabilidade dobrada a 9 achados.
3. Um item sorteado duas vezes seria lido duas vezes, sem informação nova.
4. A pergunta é sobre achados distintos.

**Ressalva:** pode ser que uma linha repetida corresponda a duas ocorrências reais com o mesmo texto (por exemplo, um inciso I que aparece três vezes). Por isso, quando uma linha colapsada for sorteada, o leitor registra também quantas ocorrências a fonte mostra, e isso é relatado à parte. A classificação segue a seção 6: basta a fonte mostrar o fato uma vez.

**O relatório dá os dois denominadores:**
- 4.958 achados distintos (o da estimativa);
- 4.967 linhas (o do README).

**Conferência:** `sortear.py contar` dá 4.958 ids, e a lista ordenada (um id por linha, sem quebra final) tem SHA-256 `9d898d1850911d9e8357fc868e4d5f3bcb40e07ed49c8d6504068e80a9917395`.

**Por tipo e por origem, depois de colapsar.** A esperança de itens é para uma amostra aleatória simples de 30 (piloto) e de 45 (piloto mais reservas):

| tipo | linhas distintas | esperado em 30 | esperado em 45 |
|---|---:|---:|---:|
| `lei-revogada` | 2.568 | 15,54 | 23,31 |
| `revogado` | 1.351 | 8,17 | 12,26 |
| `inexistente` | 475 | 2,87 | 4,31 |
| `lacuna` | 209 | 1,26 | 1,90 |
| `repeticao` | 140 | 0,85 | 1,27 |
| `unico-com-outros` | 74 | 0,45 | 0,67 |
| `vetado` | 72 | 0,44 | 0,65 |
| `fora-de-ordem` | 67 | 0,41 | 0,61 |
| `inconstitucional` | 2 | 0,01 | 0,02 |

Pela origem do texto (prefixo da coluna `norma`, conferido em `fontes.json`):
- 4.828 linhas distintas de leis, decretos-leis e leis complementares (`LEI-`, `DEL-`, `LCP-`), cuja fonte é o Senado, norma a norma;
- 127 linhas das 14 normas federais do núcleo, cuja fonte é a publicação do Senado fixada no `fontes.lock.json`;
- 3 linhas da CESP, cuja fonte é a ALESP.

**Viés e limites da população, ditos antes do sorteio:**
- **Um tipo pesa mais.** `lei-revogada` é 52% da população e `revogado` 27%. A taxa geral é quase toda dessas duas regras. Com 30 itens, espera-se menos de 1 item de cada um dos 5 tipos menores.
- **Rodada única.** A população é a de uma rodada do programa (3c2f9288), feita com os textos do Senado de 09/12/2026. Não diz nada sobre outras rodadas.
- **Achados agrupados por norma.** Os achados se concentram em normas (1.588 normas vigentes). O sorteio é de linhas, então normas com muitos achados pesam mais, como na população. Isso é o desejado para estimar a taxa por achado.
- **Lista do autor.** A lista de achados que o autor do Vigia do Povo já conferiu (seção 8) pode estar mais limpa que o resto, se ele corrigiu o programa depois de conferir. Por isso ela é relatada à parte.

## 5. Fonte de conferência e data de referência

**Data de referência:** 09/12/2026, a data do commit 3c2f9288. Um ato publicado depois de 09/12/2026 conta como "posterior".

**Limitação declarada:** a limitação vale para o texto e para a ficha (o `.json`, de onde vem a `situacao`). `baixar_todas.py` retoma de onde parou e não baixa de novo o que já está em disco. Por isso a data real em que cada texto foi baixado não é conhecida. A mensagem do commit diz que os resultados foram refeitos "from today's Senado texts", mas isso não prova a data de cada arquivo.

**Endereço por origem.**
- **`LEI-`, `DEL-`, `LCP-` (Senado).**
  - Texto: a página da norma no Senado (`legis.senado.leg.br/norma/<código>`). Vale a compilação vigente; sem ela, o texto publicado, na mesma ordem de `baixar_todas.py`.
  - Ficha: a ficha da mesma norma na API de dados abertos (`legis.senado.leg.br/dadosabertos/legislacao/<código>`), campo `identificacao.situacao`, que é o dado que o programa usa.
  - Se `todas.lock.json` de 09/12 for publicado antes de (b) (seção 13, ponto 2), o endereço de cada texto passa a ser o do lock.
- **Normas do núcleo** (CF, ADCT, LC95, CC, CPC, CP, CPP, CLT, CTN, CDC, ECA, L8112, LE, LRF) e **CESP:** o endereço do `fontes.lock.json` em 3c2f9288.
- **Norma citada (o alvo de uma remissão):** a mesma regra, conforme o prefixo dela.

**Qual versão vale (fixado; o leitor não escolhe).** Para cada endereço usado, o leitor procura **sempre** as duas versões abaixo e registra o resultado da procura, mesmo quando a página de hoje concorda com o achado. Vale a primeira que existir:
1. **Versão fixada.** Uma destas:
   - para o núcleo, a CESP ou um texto com lock, o arquivo de hoje com o mesmo SHA-256 do lock;
   - senão, a cópia do Wayback Machine com data entre 10/11/2026 e 09/12/2026, a mais próxima de 09/12. A busca é feita nas duas URLs: a da norma (`/norma/<código>`) e a da publicação baixada pelo programa (`/norma/<código>/publicacao/<id>`), e também na da ficha.
   - Uma cópia só vale se a página de hoje não mostra, num ponto que decide o achado, um ato publicado entre a data da cópia e 09/12/2026. Se mostra, passa-se ao item 2.
2. **Página de hoje.** Se ela mostrar, num ponto que decide o achado, um ato publicado depois de 09/12/2026 (anotação de redação, revogação, veto ou situação, com a data do ato), o item é **"indeterminado: fonte mudou"**. Esse item não é substituído e não conta como não confirmado. Sem ato posterior, vale a página de hoje, com a nota "sem versão fixada".

**O que o leitor registra de cada página usada:**
- a URL;
- a data e a hora do acesso (com fuso);
- a cópia: um link do Wayback Machine feito na hora ("Save Page Now") ou um PDF entregue junto;
- o resultado da procura da versão fixada;
- o trecho exato que sustenta cada parte da classificação.

## 6. Classificação (o que é confirmado, não confirmado e indeterminado)

### 6.1 Regra geral

**O critério é a regra do programa.** Um item é confirmado quando a fonte fixada mostra os dados que a regra do programa usa, nos termos desta seção. A regra é a do README em 7f358e3b e de `direito/lean/Direito/Todas.lean`, `direito/scripts/estruturar.py` e `estruturar_todas.py` em 3c2f9288. O leitor não julga efeito jurídico e não procura fontes além das da seção 5. Decisões do STF, atos revogadores e anotações da fonte só são registrados como descritores secundários, salvo os gatilhos fechados da seção 6.4.

- **Confirmado:** a fonte mostra tudo o que a linha afirma: o tipo, pela regra do tipo (6.2 e 6.3), a `norma`, o `dispositivo` e todo o conteúdo do campo `detalhe`, nos termos de cada tipo. Para `lei-revogada`, veja a exceção do endereço do alvo em 6.2.
- **Não confirmado:** alguma dessas partes não confere.
  - Se parte confere e parte não, a nota é **"parcial"**, dizendo qual parte falhou.
  - Se a fonte mostra outro tipo de falha, a nota é "tipo". Exemplo: o alvo existe com marca de revogado, mas a linha diz `inexistente`.
- **Indeterminado:** só pelas causas fechadas da seção 6.4.

**Normalização na comparação de trechos.** Contam como iguais:
- diferenças de espaços e quebras de linha;
- aspas tipográficas ou retas;
- `º`/`o`/`°` em ordinais;
- maiúsculas e minúsculas.

Qualquer outra diferença é diferença.

**Notação.** O kit traz um glossário:
- dos endereços: `art.`, `par.`, `par.unico`, `inc.`, `ali.`, `item.`, `grp.`;
- da notação do `detalhe`: `[n]` é o número n; `[n, k]` é n com o k-ésimo sufixo de letra, por exemplo `[46, 1]` é XLVI-A;
- dos nomes de normas que valem como nomeação: a tabela `NOMES` de `estruturar.py` em 3c2f9288, como "Código Civil" e "Constituição Federal";
- da tabela `EPOCAS` (regra de época, C4).

O autor do Vigia do Povo confere o glossário antes de (b) (seção 13, ponto 3). O glossário entra no kit sem mudança.

**Marcas no texto (as do programa, `estruturar.py`).** A marca é a anotação junto ao rótulo do dispositivo, normalmente entre parênteses:
- **revogado:** começa por "revogad", "suprimid" ou "excluíd/excluid";
- **vetado:** começa por "vetad";
- **declarado inconstitucional:** começa por "declarad… inconstitucion".

### 6.2 Tipos de remissão (`lei-revogada`, `revogado`, `inexistente`, `vetado`, `inconstitucional`)

O `detalhe` traz o alvo (norma e endereço) e, entre « », o trecho citado. Valem para os cinco tipos as condições do lado de quem cita:

- **C1.** A norma da coluna `norma` existe na fonte, e o campo `situacao` da ficha dela não é "R". Para o núcleo e a CESP, a norma consta do `fontes.json`.
- **C2.** O `dispositivo` existe no texto da norma, sem nenhuma das marcas de 6.1.
- **C3.** O trecho entre « » aparece nesse dispositivo, com a normalização de 6.1.
- **C4.** O `detalhe` aponta a norma e o endereço que a oração do dispositivo cita. O trecho entre « » é o endereço; a norma é lida na própria oração, assim:
  1. Se, logo depois do trecho, vem uma norma nomeada, a norma é essa. Entre o trecho e o nome só podem aparecer outros rótulos e conectivos, como em "art. 6º, caput, da Lei nº 5.107". O nome pode ser tipo e número (com ou sem ano; com ano, confere-se tipo, número e ano; sem ano, tipo e número) ou um nome do glossário.
  2. Se, logo depois do trecho, vem "desta Lei", "deste Código", "desta Constituição" ou forma parecida, a norma é a própria norma que cita.
  3. Se não vem nome nenhum depois do trecho, a norma é a própria norma que cita.
  4. **Regra de época** (tabela `EPOCAS` de `estruturar.py` em 3c2f9288, copiada no glossário). Um código ou constituição citado pelo nome é o que valia no ano em que o texto foi escrito. Esse ano é o da norma que deu a redação ao dispositivo, se o texto a anota; senão, o ano da própria norma. Exemplos: "Código Civil" escrito de 1917 a 2002 = LEI-3071-1916; "Código de Processo Civil" de 1974 a 2015 = LEI-5869-1973; de 1940 a 1973 = DEL-1608-1939.
  5. O endereço do `detalhe` tem de ser o que o trecho diz, lido pelo glossário.

  Se a oração não se encaixa em 1 a 3, o item é "indeterminado: referência ambígua". Exemplo: depois do trecho vem "da referida lei" ou "do mesmo Código". O kit pede que o leitor transcreva a oração inteira.
- **C6. Dispositivo que revoga ou altera.** O README diz que remissões em dispositivos que revogam ou alteram outros não são verificadas. O item é **"não confirmado: regra"** quando o dispositivo que cita, ou o caput ou pai de que ele depende, contém uma fórmula de revogação ou alteração da lista `OPERATIVA` de `estruturar.py`: "revoga-se", "revogam-se", "fica(m) revogado(s)", "revoga", "passa(m) a vigorar", "passa(m) a ter a seguinte", "dê-se … redação", "acrescente-se", "suprima-se", "renumere-se", "fica(m) acrescido/suprimido/alterado/renumerado". O caso é relatado como descritor, e a análise de sensibilidade o conta também como confirmado. **Ponto em aberto para o autor do Vigia do Povo** (seção 13, ponto 10).
- **C5.** Lado do alvo, por tipo. Registra-se como descritor a situação da norma-alvo (vigente, com compilação ou não):

| tipo | confirmado | não confirmado |
|---|---|---|
| `lei-revogada` | o campo `situacao` da ficha do Senado da norma-alvo é "R" (revogada). **O endereço do alvo não precisa existir** na norma revogada: a regra do programa não o confere. | `situacao` diferente de "R" |
| `revogado` | o dispositivo do endereço existe no texto da norma-alvo com marca de revogado | o dispositivo existe sem essa marca; ou não existe (nota "tipo") |
| `vetado` | o dispositivo do endereço existe no texto da norma-alvo com marca de vetado | o dispositivo existe sem essa marca; ou não existe (nota "tipo") |
| `inexistente` | não há no texto da norma-alvo dispositivo com esse endereço. Contam como existentes os que têm marca e os acréscimos com letra. | há dispositivo com esse endereço |
| `inconstitucional` | o dispositivo do endereço existe no texto da norma-alvo com marca de declarado inconstitucional | o dispositivo existe sem essa marca; ou não existe (nota "tipo") |

### 6.3 Tipos de numeração (`lacuna`, `repeticao`, `unico-com-outros`, `fora-de-ordem`)

**Fonte e grupo de irmãos.**
- A fonte é o texto da `norma`, na compilação vigente.
- Irmãos são os dispositivos do mesmo nível sob o mesmo pai, na ordem do texto.
- O `dispositivo` da linha é o irmão em que a falha é anotada. O pai do grupo é o endereço sem o último componente. Exemplo: `art.114/inc.IX` está no grupo dos incisos do art. 114. Esse ponto também passa pela confirmação do autor do Vigia do Povo (seção 13, ponto 3).
- Não contam como irmãos os dispositivos de outra norma reproduzidos entre aspas numa cláusula de alteração.
- Contam como presentes os dispositivos com marca de 6.1 que o texto mostra com o rótulo. As funções de grupos e irmãos do programa não filtram por situação.

**Regra aplicada** (README, "Regras usadas", Numeração):
- irmãos começam em 1 e andam de um em um;
- acréscimos levam letra;
- parágrafo único não convive com parágrafos numerados;
- alíneas podem pular k, w e y;
- dois parágrafos únicos no mesmo grupo são `repeticao`;
- um grupo que começa em `1-A` sem o `1` é `lacuna`.

**Confirmado, por tipo:**
- **`lacuna`:** a sequência de rótulos do grupo mostra exatamente o salto descrito. `inc [7] → [9]` quer dizer que o inciso VII é seguido do IX, sem VIII. `par começa em [2]` quer dizer que o primeiro parágrafo numerado é o § 2º, sem § 1º.
- **`repeticao`:** o rótulo descrito aparece ao menos duas vezes no grupo.
- **`unico-com-outros`:** há "parágrafo único" e parágrafos numerados sob o mesmo pai.
- **`fora-de-ordem`:** o rótulo citado primeiro aparece no texto antes do segundo.

**Não confirmado:** a sequência na fonte é diferente da descrita, ou o `dispositivo` não está no grupo descrito. Se só parte confere, a nota é "parcial".

### 6.4 Indeterminados (lista fechada; não entram na taxa; não são substituídos)

**Jurídico.** Os gatilhos são só textuais e só nas **anotações da fonte oficial**, nunca no corpo do dispositivo. Contam como anotação:
- a nota entre parênteses presa ao rótulo do dispositivo que cita ou do dispositivo-alvo;
- o campo `identificacao.situacao` da ficha do Senado da norma que cita ou da norma-alvo, que é o único campo da ficha que o programa usa. Outros campos da ficha não contam.

O item é **indeterminado-jurídico** quando uma anotação dessas contém uma destas palavras:
- "tácit" (revogação tácita);
- "recepç" ou "recepcion" (não recepção), salvo se a mesma anotação cita uma decisão do STF por número (ADI, ADC, ADPF ou ADO);
- "eficácia", "exaurid" ou "caduc" (um "vigente" contestável), salvo se a mesma anotação cita uma decisão do STF por número. "Eficácia suspensa (ADI …)" não é gatilho.

Vale para todos os tipos de remissão. Nos tipos de numeração, vale só se a anotação estiver presa ao `dispositivo` da linha.

O leitor transcreve a anotação. Ele **não** levanta dúvida jurídica por conta própria: sem gatilho, vale o que a fonte mostra. A busca é feita palavra a palavra nas anotações registradas, não no corpo do texto, para não pegar "recepção de mercadorias" e coisas parecidas.

**Fonte mudou.** Seção 5.

**Fonte inacessível.** Nem a versão fixada nem a página de hoje puderam ser obtidas depois de:
- duas tentativas na página oficial, em dias diferentes;
- a busca no Wayback Machine (seção 5);
- a busca no LexML (`lexml.gov.br`).

As tentativas são registradas.

**Referência ambígua.** Condição C4.

### 6.5 Ordem de leitura

**Etapa 1.** O leitor recebe `tipo`, `norma`, `dispositivo` e `detalhe`, a regra do tipo e o glossário. Registra o que a fonte diz e classifica. A classificação principal fica fechada aqui.

**Etapa 2.** Depois de registrada a etapa 1, o leitor vê `redacao` e `causa` e confere as duas na fonte:
- `redacao`: a norma que deu a redação ao dispositivo que cita;
- `causa`: a norma que mudou o alvo.

Essa conferência é **secundária**: é relatada à parte, como concordância, e não muda a classificação principal.

## 7. Sorteio

As ferramentas são as da PAP-01 e da LTS-01. A adaptação do `sorteio_drand.py` e do workflow fica para antes de (b) (seção 12).

**Script e semente.**
- Script: `analises/LEI-01/sortear.py`. Só usa a biblioteca padrão, sem o módulo `random`.
- O script recusa o arquivo se o SHA-256 não for `92a31af0…e8d`, se o cabeçalho ou o formato de alguma linha mudar, ou se a população não der 4.958.
- SHA-256 do script na v0.1: `73c7c86a250a61b9a79ff14f51ad3c358020d3f126f4a17a024189f8f5bb9b4f` (**provisório**: o script leva a semente, e o hash final é fixado em (b)).
- Semente publicada: `9b70b2b5e46da4e80f80a02373225655` (**provisória**). A semente é publicada em (b), dentro do script congelado, e repetida em (d).

**Aleatoriedade externa.**
- Vem do `randomness` de uma rodada da cadeia padrão do drand: League of Entropy, chain hash `8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce`, período 30 s, gênese 1595431050.
- **Rodada proposta (PROVISÓRIA): 6747806**, que corresponde a 21/12/2026, 15h00 UTC. O valor final é fixado em (b). Precisa estar **pelo menos 48 h depois** da criação da execução do Actions do commit de (d) na main. O mínimo pedido é 24 h; 48 h dão margem, como na PAP-01.
- Se (d) não sair a tempo, vale nova versão e nova rodada.
- A rodada não pode ser a da LTS-01 (6727646) nem a da PAP-01 (6721886).

**Validação.**
- Só vale a amostra feita com a **assinatura BLS da rodada verificada por duas implementações publicadas** (py_ecc e drand-client oficial).
- A verificação inclui um controle negativo: as duas implementações recusam a assinatura com um bit trocado.
- A execução é no GitHub Actions, na main, por um workflow sem entradas, com o hash fixado em (b).
- Rodada, assinatura, `randomness` e saída ficam arquivados no repositório.
- Não há alternativa sem drand. Quicknet só com desvio datado e auditoria cega, se a cadeia padrão deixar de existir.

**Ordem dos ids.**
- Semente final = SHA-256 do texto `semente_publicada + randomness`.
- A ordem de cada id é SHA-256(semente final + id).
- Os **30 primeiros** formam o **PILOTO**. Os 15 seguintes são as **reservas fixas**, na ordem.

**Reserva.** Uma reserva só substitui um **descarte anterior a qualquer leitura**, e só por esta causa fechada: a linha sorteada não está no arquivo fixado, ou está fora do formato. O script já recusa as duas coisas, então não se espera nenhum descarte.
- **Um indeterminado nunca é substituído.**
- Um item que nenhum leitor leu no prazo fica "sem leitura" e também não é substituído.
- A reserva é usada na ordem. Todo descarte é registrado com o motivo, antes de qualquer leitura daquele item.

**Taxas por tipo: só descritivas.** Com 30 itens não há conclusão por tipo (esperança na tabela da seção 4).

## 8. A lista do autor do Vigia do Povo

**Entrega.**
- O autor do Vigia do Povo entrega a lista dos achados que já conferiu à mão **no passo (c), antes do commit de (d)**, portanto antes da rodada do drand.
- Formato: um arquivo TSV com o número da linha em `todas.tsv` (commit 3c2f9288) e, se ele quiser, o resultado da conferência dele (confere / não confere / não lembro).
- O SHA-256 do arquivo é publicado no repositório do Faros num commit carimbado pelo Actions, anterior ao de (d) ou o próprio de (d).
- **Lista entregue depois disso não é aceita.**

**Uso.**
- Os itens da lista que forem sorteados **entram na estimativa principal normalmente**.
- Eles são **também** relatados à parte: quantos foram sorteados, a classificação de cada um e, se ele deu resultado, a concordância com a conferência dele.
- A lista só é aberta depois do sorteio, e os leitores não a veem.

**O autor do Vigia do Povo não lê nenhum item e não opina sobre a classificação dos itens sorteados.**

## 9. Leitores e kit

**Formato do kit.** É o modelo dos kits do Faros: uma pessoa com um assistente de IA, numa conversa compartilhada com link público, com RECIBO do "Copiar tudo" e as declarações no fim da conversa (AUDITAR, itens 5, 6 e 8). O kit é em português.

**Diferença dos kits de leitura em Lean.** Aqui a leitura **exige** abrir as fontes oficiais. A busca e a navegação ficam ligadas, mas a pessoa e o assistente não podem abrir:
- o site e o repositório do Vigia do Povo (a regra do tipo e o glossário já vêm no kit);
- outras leituras da LEI-01;
- a lista da seção 8.

**Registro da leitura.** A conversa compartilhada precisa mostrar o trecho de cada fonte usada. O que a seção 5 manda registrar vai num bloco final:
- URLs;
- data e hora;
- links das cópias;
- classificação;
- nota.

**Duas leituras independentes por item.** São feitas por pessoas diferentes, em conversas diferentes, sem acesso uma à outra.
- **Concordância** é na classe principal: confirmado, não confirmado ou indeterminado.
- **Divergência:** uma terceira leitura independente decide pela maioria das três.
- **Três classes diferentes:** o item fica "sem acordo", relatado à parte, e entra na análise de sensibilidade.
- **Subtipo de indeterminado:** o da maioria. Sem maioria, o da terceira leitura.
- **Leituras incompletas no prazo:**
  - item com uma leitura só: "sem acordo";
  - divergência sem terceira leitura: "sem acordo";
  - item sem nenhuma leitura: "sem leitura".

  Os dois ficam fora da taxa e entram na análise de sensibilidade.

**Atribuição dos itens aos leitores (fixa).**
- Cada leitor que chega, na ordem de inscrição, recebe o primeiro item, na ordem do sorteio, que ainda precisa de leitura e que ele não leu.
- Primeiro, todos os itens recebem a 1ª leitura. Depois, a 2ª. As terceiras vêm por último, na ordem do sorteio.
- O kit é o mesmo para a 1ª, a 2ª e a 3ª leitura. O leitor não sabe se está desempatando.
- Ninguém escolhe item.
- Quem atribui registra a ordem de inscrição e a atribuição num arquivo só de acréscimo.

**Independência.**
- O relatório traz o modelo de IA de cada leitura.
- Duas leituras de um item feitas com o mesmo assistente (mesma família de modelo) são relatadas como menos independentes.
- A concordância é dada também separando os pares de mesma família e de famílias diferentes.

**Leitura inválida (lista fechada).** Uma leitura é inválida se:
- não tem link público que abra;
- não tem RECIBO do kit que confira;
- não tem, para cada parte da classificação, o trecho, a URL, a data e a cópia;
- a conversa mostra acesso ao site ou ao repositório do Vigia do Povo, a outra leitura da LEI-01 ou à lista da seção 8;
- as declarações do fim dizem que a leitura não foi cega pelas regras do Faros.

A verificação é feita por quem não viu a classificação da leitura. Ela confere a lista acima numa cópia da conversa sem o bloco final de classificação, e o resultado é registrado antes de a classificação ser aberta.

Uma leitura inválida é refeita por outro leitor, pela regra de atribuição. Todas as invalidações são relatadas, com o motivo.

**Limite por leitor.** Cada pessoa faz no máximo 5 leituras do piloto. Quem chega depois do limite espera.

**Quem não lê:** o autor do Faros, o autor do Vigia do Povo e agentes operados por eles.

**Prazo das leituras: 31/03/2027 (provisório).**

**Modelo de kit por tipo.** Antes de (b) existe um kit-modelo de cada tipo, com o trecho do README da regra, o glossário e o formulário de registro. Os modelos fazem parte do que é congelado.

**Auditoria do kit.** Cada kit passa por auditoria cega antes de abrir. A auditoria confere:
- que a etapa 1 não mostra `redacao` nem `causa`;
- o glossário;
- os links das fontes;
- o RECIBO.

## 10. Estatística e o que se conclui

**Estimativa principal.**
- Seja c o número de confirmados e n o de não confirmados entre os 30.
- Taxa de confirmação = c / (c + n), com intervalo de **Clopper-Pearson de 95%** para o m = c + n real.

**Indeterminados.**
- São relatados à parte, por subtipo.
- Análise de sensibilidade nos dois extremos, sobre 30, cada uma com o seu intervalo de Clopper-Pearson de 95%:
  - (c + I)/30, com todos os indeterminados, "sem acordo" e "sem leitura" (I) contados como confirmados;
  - c/30, com todos eles contados como não confirmados.
- Essa análise é só de sensibilidade. Ela não muda o que o pré-registro chama de indeterminado.

**Relatórios descritivos.** Não há teste de hipótese.
- taxas por tipo (só descritivas);
- taxa de concordância entre a 1ª e a 2ª leitura na classe principal, com o intervalo de Clopper-Pearson. O denominador são os itens com as duas leituras completas;
- resultado por origem (Senado, núcleo e CESP). O README diz que as 82 falhas do núcleo foram conferidas uma a uma; elas não são as mesmas 127 linhas do núcleo em `todas.tsv`;
- concordância de `redacao` e `causa` (seção 6.5);
- itens da lista da seção 8;
- linhas colapsadas sorteadas e o número de ocorrências;
- tempo por leitura declarado.

**Largura do intervalo de 95% (Clopper-Pearson).** Calculada em código (`scipy.stats.beta`) para m itens decididos e proporção observada p (k = p·m):

| m | p | k | intervalo de 95% | largura |
|---:|---:|---:|---|---:|
| 30 | 0,5 | 15 | 31,3% a 68,7% | 37,4 pp |
| 30 | 0,8 | 24 | 61,4% a 92,3% | 30,9 pp |
| 30 | 0,9 | 27 | 73,5% a 97,9% | 24,4 pp |
| 30 | 1,0 | 30 | 88,4% a 100% | 11,6 pp |
| 60 | 0,5 | 30 | 36,8% a 63,2% | 26,4 pp |
| 60 | 0,8 | 48 | 67,7% a 89,2% | 21,5 pp |
| 60 | 0,9 | 54 | 79,5% a 96,2% | 16,7 pp |
| 60 | 1,0 | 60 | 94,0% a 100% | 6,0 pp |
| 100 | 0,5 | 50 | 39,8% a 60,2% | 20,3 pp |
| 100 | 0,8 | 80 | 70,8% a 87,3% | 16,5 pp |
| 100 | 0,9 | 90 | 82,4% a 95,1% | 12,7 pp |
| 100 | 1,0 | 100 | 96,4% a 100% | 3,6 pp |

**Leitura da tabela.**
- Com 30 itens, mesmo 30 de 30 confirmados dá um intervalo bilateral de 95% que começa em ~88% (equivale a um limite unilateral de 97,5%; o limite unilateral de 95% seria ~90,5%).
- Com 27 de 30, a faixa vai de ~74% a ~98%.
- O piloto serve para ter uma primeira estimativa honesta, medir a frequência de indeterminados, o tempo por leitura e a concordância entre leitores, e decidir se vale um estudo maior.
- **O piloto não é ampliado depois de visto.** Um estudo maior seria outro pré-registro, com nova rodada.
- **População finita.** O intervalo de Clopper-Pearson trata a amostra como binomial. Com 30 de 4.958 sem reposição, isso é um pouco conservador.

## 11. O que o resultado NÃO diz

- Nada sobre importância jurídica: um achado confirmado pode não ter efeito nenhum, e um achado com efeito não é "mais confirmado".
- Nada sobre falsos negativos, isto é, falhas que existem e o programa não listou.
- Nada sobre o que ficou fora da execução:
  - as 213 normas sem texto no Senado;
  - as 20.031 remissões não verificáveis (a normas fora do conjunto);
  - a numeração das normas sem compilação atualizada;
  - as remissões em dispositivos que revogam ou alteram outros.
- Nada sobre os indeterminados-jurídicos, que ficam para a análise jurídica à parte.
- Nada sobre outras rodadas do programa nem sobre o site do Vigia do Povo depois de 3c2f9288.
- Nada por tipo (seção 4).
- "Confirmado" quer dizer que a fonte fixada mostra o que a linha diz. Não quer dizer que a fonte oficial esteja certa: o Senado pode marcar errado uma revogação.
- Não há itens de controle: a sensibilidade dos leitores para achar um erro não é medida.

## 12. Ordem obrigatória, versões e desvios

**Ordem obrigatória:**
- **(a)** Aprovação do desenho pelo autor do Vigia do Povo e pelo autor do Faros, com os pontos da seção 13 resolvidos. Antes de (b), também:
  - `sorteio_drand.py` e workflow da LEI-01, adaptados dos da PAP-01, com testes;
  - kits-modelo por tipo (seção 9);
  - auditoria cega da versão final.
- **(b)** Congelamento do pré-registro com SHA-256 do arquivo, do `sortear.py`, do `sorteio_drand.py` e do workflow, e com a semente e a rodada finais.
- **(c)** Cópia da população no Software Heritage (salvar `github.com/c0utin/vigiadopovo` e conferir que `swh:1:cnt:139baf2bcdee6dae0da12176c2a7f9d518a15859` abre) e a lista da seção 8 com o hash publicado.
- **(d)** Publicação da semente e da rodada na main do Faros, com a execução do Actions criada **pelo menos 48 h antes** da rodada (mínimo absoluto: 24 h).
- **(e)** Sorteio, pelo workflow, na main, depois da rodada.

**Qualquer mudança depois de (b) gera nova versão e nova rodada.**

Depois do sorteio, uma mudança entra numa seção "Desvios registrados", datada, sem apagar o texto original.

**Se o repositório do Vigia do Povo sumir ou mudar:** vale qualquer cópia de `todas.tsv` com o SHA-256 `92a31af0…e8d`, como a do Software Heritage.

## 13. O que o autor do Vigia do Povo revisa e aprova

Em linguagem simples, os pontos que estão em aberto e precisam de resposta antes do congelamento:

1. **Linhas repetidas.** Há 9 linhas idênticas a outra (lista na seção 4). A proposta é contar cada uma uma vez só, com 4.958 achados. Se alguma delas for de fato duas ocorrências diferentes no texto, diga quais.
2. **Os textos que o programa usou em 09/12.** O arquivo `todas.lock.json` (endereço e SHA-256 do texto de cada lei baixado do Senado) não está no git. Se você publicar a versão que gerou o 3c2f9288, a conferência compara exatamente o mesmo texto. Sem ele, usa-se a página de hoje do Senado e as cópias do Wayback Machine.
3. **Como ler o campo `detalhe` e a numeração.** O que é preciso confirmar:
   - o glossário: `[46, 1]` = XLVI-A; o que é `grp.`; como se escreve item;
   - nas linhas de numeração, o `dispositivo` é o irmão em que a falha aparece (por exemplo, `art.114/inc.IX` no grupo dos incisos do art. 114)?
   - a leitura do código: dispositivos revogados e vetados contam na numeração, e texto de outra lei entre aspas fica de fora?
4. **"Lei revogada por inteiro" e "vigente".** Pelo código, o programa usa o campo `situacao` da ficha do Senado: "R" quer dizer revogada, e qualquer outro valor quer dizer vigente. As marcas de revogado, vetado e declarado inconstitucional vêm do texto. A conferência usa exatamente esses dados (seção 6). Confirme que é isso.
5. **Sua lista.** A lista dos achados que você já conferiu (número da linha e, se quiser, o que concluiu) tem de chegar antes da publicação da rodada do drand (passo d). Depois, não vale. Os itens dela entram na conta normalmente e também aparecem à parte.
6. **Sem opinião nos sorteados.** Você não lê nem comenta a classificação dos itens sorteados até o relatório sair. A análise jurídica, sua e do jurista, é feita à parte e não muda a contagem.
7. **O que é "indeterminado jurídico".** São os casos em que a própria anotação do Senado (ou da ALESP) junto ao dispositivo, ou a ficha da norma, fala em revogação tácita, em não recepção sem citar decisão do STF, ou em eficácia exaurida ou caducidade (seção 6.4). Nesses casos o item não conta nem a favor nem contra. Diga se falta algum caso ou se algum não deveria estar. Fora desses gatilhos, o leitor segue o que a fonte mostra e não faz análise jurídica.
8. **Tamanho e prazo.** Piloto de 30 achados (mais 15 reservas que provavelmente não serão usadas), com prazo de leitura até 31/03/2027. Com 30, a taxa sai com uma margem larga (seção 10).
9. **Publicação.** O resultado sai seja qual for, no repositório do Faros, com a licença MIT do Vigia do Povo citada. Diga como quer ser citado e se quer comentar o relatório antes de sair (o comentário sai junto, sem mudar números).
10. **Remissões dentro de cláusulas que revogam ou alteram.** O README diz que essas remissões não são verificadas. Mas diz também que 624 falhas de remissão "são cláusulas de revogação que citam o que revogam", por exemplo os incisos de um "Ficam revogados:". A proposta é contar esses achados como "não confirmado: regra", porque contrariam a regra declarada (seção 6.2, C6), e mostrar à parte o resultado contando-os como confirmados. Diga se concorda ou se a regra declarada é outra.

## 14. Versões, auditoria e hashes

- **v0.1** (10/12/2026, rascunho, branch `proposta/lei01-v0.1`). Semente, rodada e hash do `sortear.py` provisórios.
- **Auditoria cega do desenho, 2 rodadas** (`AUDITORIA-desenho.md`):
  - rodada 1 reprovou com 4 bloqueantes, corrigidos;
  - rodada 2, com auditor novo, reprovou com 4 bloqueantes, corrigidos depois sem nova conferência.
- **Não aprovado.** Os defeitos que restam estão listados no fim de `AUDITORIA-desenho.md`. Uma 3ª rodada, depois das respostas da seção 13, é condição para (b).
