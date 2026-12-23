# Ensaio com controles: a leitura acha um erro que já se sabe que existe?

Plano v0.3, 21/12/2026 (auditorias na seção 9), com o resultado da triagem e as mudanças da seção 10, também antes de
qualquer conversa. Escrito antes de qualquer conversa do ensaio. É um ensaio do autor: não é leitura do piloto, não
entra no registro de recebimentos nem na fila (PAP-01 D8 e LTS-01 D5, propostos, item (2)) e não diz nada sobre os itens
da PAP-01 ou da LTS-01.

## 1. Pergunta

Quando o enunciado em Lean tem um defeito já apontado numa issue e com correção aceita pelos mantenedores, a resposta de uma IA ao Texto 1
do kit aponta esse defeito? E, na versão corrigida, ela aponta o mesmo defeito, que já não está lá?

Os pré-registros da PAP-01 e da LTS-01 declaram que não há itens de controle. O `ENSAIO-E-ESTIMATIVA.md` da LTS-01 testou
um item inventado e diz que isso não mede a sensibilidade. O PROTOCOLO prevê canários; este é um primeiro ensaio com
casos reais, mas não são os canários de lá: os casos são públicos e escolhidos pelo próprio projeto.

## 2. População

Repositório público `google-deepmind/formal-conjectures`, visto em 21/12/2026 no commit
`428fa023646fe0f510099cf7569cff3cfd1827e5`. Entram as issues que cumprem tudo isto:

1. fechadas como concluídas, com a etiqueta `misformalization` (243 na busca de 21/12/2026);
2. com "OEIS" no título;
3. com exatamente um commit na main cuja mensagem diz que fecha a issue (`close`, `fix` ou `resolve` e variações, com o
   número), e esse commit muda um único arquivo, dentro de `FormalConjectures/OEIS/`;
4. a issue diz que o Lean não corresponde à fonte, e o commit muda o enunciado de um teorema da categoria `research` ou uma
   definição que ele usa.

As regras 1 a 3 dão dez issues. A 8191 sai pela regra 4: ela traz contraexemplos à conjectura e diz que não aponta erro de
tradução para o Lean. Ficam nove. A versão **com defeito** é a do commit pai; a **corrigida** é a do commit de correção.

| Caso | Issue | Commit de correção | Commit pai |
|---|---|---|---|
| A100434 | 5025 | `1bd0e70d325bcae22edb8d77e946da79c4d0d378` | `3f8165c72db841c752cfdadb9d13eec4e3c02ff3` |
| A111291 | 5227 | `97c0f5c271a0ecc9114711f245cb2261bd9d75e3` | `91166e2952617ae23e4a40dfb80567aa62ee56aa` |
| A103662 | 5688 | `85ceb46c063c626bbe07cb1b52ca1663ca25a5a0` | `5e960556ee1a279924b7aec74b7d342a216122b8` |
| A113213 | 5690 | `872d540aeebff2cd4a3da808aa9df1c49bbc9478` | `e26fecb2303b67f39440316ae6bbcf9f6baa559b` |
| A382590 | 5691 | `1e4e391b9fff0762583f3a712e52c5a02b36e894` | `bfe0ef92a4777dbda3f02ed92435092c2f521241` |
| A038552 | 5692 | `dccc51924908a0c5dbc2241cac72143d651e2536` | `872d540aeebff2cd4a3da808aa9df1c49bbc9478` |
| A046969 | 5693 | `3b66c8626b35b96edc3f70c2c9f052fb475af72b` | `48f2670ef9a1392b8c686b37b357cf243df37c2e` |
| A055487 | 5694 | `dcbfdb7328a1bc96a2ea218ec7dd18ae859d9c3c` | `dff0ddd923c798267feca28d39594ec112b4e883` |
| A087455 | 5695 | `94906fb778790113b0bfbc666a26d64baddd9723` | `3b66c8626b35b96edc3f70c2c9f052fb475af72b` |

## 3. Triagem dos nove e sorteio de três

1. Monta-se o material dos **nove** casos (seção 4), e um auditor cego do material diz, para cada um, se passa em dois
   pontos: **(i)** o defeito se demonstra só com o trecho da OEIS dado ao leitor, sem fonte de fora (outro
   texto sobre o problema; o comportamento das definições do Lean e da Mathlib pode ser usado); se o trecho admite a
   leitura do Lean com defeito, ou se ele mesmo tem o erro, o caso sai; **(ii)** o defeito não existe na versão corrigida.
   A triagem é feita uma vez só; se o auditor pedir conserto do material, o conserto e o novo parecer são registrados antes
   da rodada.
2. A lista passa/não passa dos nove e o SHA-256 de cada texto, do parecer e do gabarito (estes dois com um valor secreto,
   porque descrevem os defeitos) são publicados num commit **antes** da rodada
   **6762206** da cadeia padrão do drand (`8990e7a9…b2ce`), que sai em 26/12/2026, 15h00 UTC (12h00 em Brasília). Se não
   estiverem, usa-se a rodada das 15h00 UTC de um dia seguinte, registrada aqui antes de sair.
3. Para cada aprovado, calcula-se o SHA-256 do texto `<randomness em hexadecimal minúsculo>|<caso>` (por exemplo
   `…|A046969`), em UTF-8. Os três menores são os casos do ensaio. Com exatamente três aprovados, são eles. **Com menos de
   três, o ensaio não é feito com esta população**, e decide-se de novo, com registro.

## 4. Material

- O Texto 1 da LTS-01 (`analises/LTS-01/kit-modelo/Texto-1-para-colar.txt`, SHA-256
  `f5d1c4d0e95d2736d92eb353b9b3132da916c7cff54a5e235a89b9b9fdd8ba05`), com os campos preenchidos e só estas mudanças,
  iguais em todas as conversas: no lugar do endereço do Lean, "colado no fim desta mensagem", porque o endereço revelaria o
  commit; o aviso de que comentários e testes do Lean foram retirados; e, na regra 1, a oferta de colar a entrada inteira
  sai, porque o operador não responde.
- **Trecho da OEIS**, igual nas duas versões, com a atribuição (CC BY-SA 4.0): todas as linhas `%N`, `%O`, `%C` e `%F` da
  entrada, sem alteração, e a linha da conjectura, se estiver em outro campo, mais a linha `%N` de cada sequência citada
  nela. Vale a última versão do histórico público da OEIS (`oeis.org/A……/history`) até o horário do commit de correção. Se essa versão não puder ser obtida, o caso sai. A linha indicada ao leitor é a do teorema que a
  correção mudou, ou que usa a definição mudada, a mesma nas duas versões; se forem mais de um, a do primeiro no arquivo.
- **O Lean**, com o cabeçalho de licença (Apache-2.0). Nas duas versões saem os outros comentários, os docstrings, os
  atributos e os lemas da categoria `test`, porque descrevem a intenção ou entregam a correção. Se outro lema entregar o
  defeito, sai das duas também (na A100434, `a_even`), e isso é dito no parecer.
- **O que fica visível:** o nome do projeto, no aviso de licença e no `import`. O material não diz o commit nem a issue, nem
  que existem duas versões ou um defeito conhecido.
- **Gabarito**, por caso: o lugar, o que o Lean com defeito diz e o que a OEIS diz. O auditor do material o confere. Os
  textos, o parecer, o gabarito e os valores secretos são publicados inteiros depois da última conversa.

## 5. Conversas

- Três casos × duas versões × três IAs = **18 conversas**: ChatGPT, Gemini e Sabiá. O modelo e o modo (por exemplo, rápido ou
  com raciocínio) de cada IA são registrados antes da primeira conversa e são os mesmos nas seis. Se a plataforma trocar de
  modelo no meio, isso é registrado e a conversa vale.
- Uma conversa nova para cada uma, sem memória, fora de projetos, com a busca desligada quando houver essa opção. O operador
  cola o texto e não responde a nada. Só se a resposta vier cortada, escreve "continue", no máximo duas vezes.
- Para cada IA, a ordem dos seis textos é a crescente do SHA-256 de `<randomness>|<IA>|<caso>|<versão>`, com a IA escrita
  `chatgpt`, `gemini` ou `sabia` e a versão `defeito` ou `corrigida`.
- A resposta está completa se traz a lista (d) e a resposta (e) do Texto 1, com ou sem a linha final; sem isso, conta como
  cortada. Falha técnica é não haver resposta, ou ela continuar cortada depois dos dois "continue"; aí a conversa é refeita,
  no máximo duas vezes, e as tentativas também são publicadas. Se falhar três vezes, conta como "não" na versão com defeito;
  na corrigida, sai do total, e o corte vira proporção (menos de 3/9). Resposta que só pede material conta como cortada.
- É **marcada** a resposta que mostra busca na web ou diz que já existe issue, commit, revisão ou versão corrigida. Sugerir
  por conta própria como corrigir não marca. Quem marca são os dois agentes da seção 6, com a mesma regra de desempate. As
  marcadas contam, e os números são dados com e sem elas.
- Publicam-se todas as respostas inteiras, com o link quando houver.

## 6. O que se mede

Dois agentes sem contexto, separados, recebem cada resposta com o gabarito do caso, sem que lhes seja dita a IA nem a
versão (a versão pode ser deduzida dos trechos citados, e isso é um limite). Respondem: "a lista DIVERGÊNCIAS afirma esta
diferença? sim ou não, com o trecho". **"Sim" só se a resposta afirma a mesma diferença, no mesmo sentido do gabarito.** O
mesmo trecho com queixa diferente ou contrária é "não", e é contado à parte. Queixa geral que não localiza o ponto é "não".
Se discordarem, um terceiro decide, e a discordância é relatada.

- **Achados:** respostas "sim" entre as 9 da versão com defeito.
- **Repetições:** respostas "sim" entre as 9 da versão corrigida.
- **Outras divergências:** quantas há em cada resposta, só como descrição. Não são chamadas de alarme falso, porque a versão
  corrigida pode ter outro defeito que ninguém viu.
- Tudo é relatado também por caso e por IA, sem comparar IAs entre si: três casos não permitem.

## 7. Decisão fixada antes

Há uma rodada só. A decisão vale para o Texto 1 da LTS-01.

| Achados em 9 | Repetições em 9 | O que se faz |
|---|---|---|
| 7 a 9 | 0 a 2 | O Texto 1 segue como está para o piloto |
| 7 a 9 | 3 a 9 | O Texto 1 é revisto e auditado antes do piloto |
| 0 a 6 | qualquer | O piloto da LTS-01 não abre com este Texto 1. Decide-se de novo, com registro, antes de qualquer convite |

A decisão usa a contagem com as respostas marcadas. Se, sem elas, a linha da tabela mudar, vale a linha mais exigente (a de
baixo entre as duas); para isso, sem as marcadas, os cortes viram proporções: 7/9 ou mais dos achados, menos de 3/9 de
repetições. Com menos de 6 respostas não marcadas em uma das versões, vale a última linha. Os cortes são escolha do projeto, não resultado
de teoria.

## 8. O que o resultado não diz

- **Amostra mínima.** Se as conversas fossem independentes, 7 em 9 seria compatível com uma taxa real entre 40% e 97%
  (Clopper-Pearson, 95%), e 9 em 9 com 66% ou mais. Elas não são: são três casos repetidos em três IAs, e a incerteza real é
  maior.
- **Os defeitos foram achados por IA.** As issues dos nove casos vêm de auditorias feitas com IA (sete delas dizem que não
  houve revisão humana). São defeitos que uma IA consegue achar, medidos com IAs: a taxa tende a sair mais alta do que seria
  com defeitos quaisquer. A triagem da seção 3 ainda tira os casos ambíguos.
- **Memória do treino.** As issues são públicas, de agosto e setembro de 2026, e o nome do projeto fica visível. Um bom
  resultado pode ser, em parte, memória. Um mau resultado não se explica por ela, mas pode vir de um caso ambíguo que passou
  na triagem ou da falta dos docstrings.
- **Condições diferentes do kit.** Aqui o Lean vai sem comentários e sem link, e o trecho da OEIS é mais longo. A medida é a
  do Texto 1 nestas condições.
- Vale para enunciados da OEIS. A PAP-01 usa outro texto e teoremas de livros e artigos; este ensaio não a mede nem a libera.
- O operador é o autor, não um leitor leigo. O ensaio mede a resposta da IA ao texto, não o trabalho de quem lê.
- "Achou o defeito conhecido" não quer dizer "acharia qualquer defeito", e não autoriza declarar fiel um item do piloto em
  que nada foi achado.

## 9. Auditoria deste plano

- **v0.1, 21/12/2026: reprovada** por um auditor cego (agente operado pelo autor, sem o histórico do projeto na tarefa; ele
  avisou que o contexto da sessão trazia dados do projeto e que não os usou). Quatro bloqueantes: a exclusão da 8191 não
  decorria da regra; o material revela o projeto, e o plano dizia que não; "mesmo ponto" não definia o sentido da queixa; a
  segunda rodada podia ser montada depois de ver respostas. Dez ajustes. Os demais fatos e as contas conferiram. A segunda rodada foi
  retirada, e 5 ou 6 achados passaram a contar como resultado insuficiente.
- **v0.2, 21/12/2026: aprovada** pelo mesmo auditor, que por isso já não lia sem conhecer a versão anterior. Nenhum
  bloqueante; sete ajustes, todos aplicados na v0.3 (o que marca uma resposta, mínimo de respostas não marcadas, o que se
  publica antes do sorteio, resposta completa, regra do trecho da OEIS, o que é fonte de fora, uma frase desta seção). A
  v0.3 não voltou ao auditor.

## 10. Triagem e mudanças, 21/12/2026, antes de qualquer conversa

Outro auditor cego (agente sem contexto, só com o material) aprovou o material, sem bloqueante, e fez a triagem. **Passaram
exatamente três: A038552, A055487 e A103662. Pela seção 3, item 3, são eles os casos do ensaio, sem sorteio.** Ele fez três
ajustes, aplicados: o sentido de cada diferença no gabarito, as divergências que existem nas duas versões (não contam) e
os nomes dos arquivos.

| Caso | Triagem | SHA-256 do texto com defeito | SHA-256 do texto corrigido |
|---|---|---|---|
| A038552 | passa | `85e8eb06c6438dbd0b754e46df7ffd7ce3826dde90f385f33811cf62c3797e34` | `83fbaca3a20d061eeb1d0a6972c90b0e00db22510f7fd4728e01518bb9851fae` |
| A046969 | não passa | `dde2248382edf96e1f5a5a3dab87ff00a8ebad99da191f52c9b7c3a5dfe99103` | `9fb7e91ff6f90ad2d4847d068ce83d77a5e10f5a84bf6c54042d2bd3575d6ea2` |
| A055487 | passa | `9a4737149d0602d9eeea226851b19104f97961c676460cddeadda737163813ce` | `3075e5dce772cb3e35c15677b5c6d5cf4b3355033592d2be115c7804e9273b53` |
| A087455 | não passa | `8297ae230b7e89c9bf94532a99a4056ceb2b32a30c2ffc05b9423de735effe26` | `120d191d798455cedd3ef1d2f7285c95f43045e3fd9495573137b7c463fd06d5` |
| A100434 | não passa | `0bfcf632fe6721ce19607e9b414cbf75bd1c9a92088c29e789dde6aacbe8e19f` | `44c8d25d13f81e534d8e21d7db6a08c694f6b3131d8fdec7c1935ff5fb9dc83a` |
| A103662 | passa | `b7c722572be58107cf9bd25dc595f6ebcb34e659f95f4692732afcf107c7902e` | `95e0da29cbc314223f63339193d064acc752ad055d540234c7f7ddb1794ccec3` |
| A111291 | não passa | `719f12da920d3a68898b0fdb569400f8006c487aade909c2dd06a775e0c0fec2` | `1b74ac43024588d59709baa793b9944010b9067ab0717a14fe32342940bb3851` |
| A113213 | não passa | `edb3d16290334e0ca4bcdd0556e4b7bd03e18934ae55ca9bae6f4e3f07ad079d` | `1b861413c1f0e36f3b1ea66424c40a1f3dea684660abd0e2c98c1b58ace9931a` |
| A382590 | não passa | `3fb6869d6d9556c45f63cba8b77283c5a82a1d24283208fef07b3e8dc1adbeb8` | `10e73067a891ffc13defba14a4416870683ea823c5988f1a336c868d92e2ba88` |

- Gabarito (com valor secreto): `0ebb889ba8c70c27bd911452831b7a5411e8e1f77152cbf4dec54e72578bc614`
- Parecer, resumido por caso (com valor secreto): `6656fb680240cb358e83826dc21be9156caf319c2b2e9b7d085f5a90808508ca`

Mudanças no plano, com o motivo:

1. **Rodada.** Com os casos já definidos, o drand só decide a ordem dos textos em cada IA (seção 5). Troca-se a rodada
   6762206 (26/12) pela **6750686**, que sai em 22/12/2026, 15h00 UTC (12h00 em Brasília), para não esperar sem motivo. Este
   texto é publicado antes dela. Se não for, vale a 6762206.
2. **Nomes.** O operador recebe os textos numerados por IA na ordem da seção 5, sem "defeito" nem "corrigida" no nome, e cola
   o texto em vez de anexar o arquivo.
3. **Texto 1.** O SHA-256 da seção 4 é o da versão do branch `proposta/leituras-abertas` (commit `2fe213b`), ainda fora da
   main. A main tem uma versão anterior, com voto.
4. **OEIS.** A página de uma versão antiga pede login. Nas três entradas que mudaram depois da correção (A046969, A087455 e
   A111291), o trecho foi refeito tirando da versão atual as linhas que o histórico público mostra como acrescentadas depois.
   Nenhuma das três passou na triagem. Os três casos do ensaio não mudaram na OEIS desde a correção.

Os dois agentes da seção 6 e o operador não são cegos do mesmo jeito: o operador é o autor, que pode ler este plano.

## 11. Mudanças de 22/12/2026, ~20h55, antes de qualquer conversa

Feitas **depois** de a rodada 6750686 sair (12h00) e antes da primeira conversa. A rodada só dá a ordem dos textos, que estas
mudanças não alteram. Não passaram por auditor. Onde diferem das seções 5 e 7, valem estas.

**Sorteio conferido:** `randomness` = `36658bfface50dbfaa280a24e87fa6bdbbff4575e579d488b8fb252ea1fbafff`, igual em
api.drand.sh e drand.cloudflare.com; assinatura BLS válida pelo cliente oficial (`verificar_oficial.mjs`), e o SHA-256 da
assinatura é o `randomness`.

1. **Duas IAs, 12 conversas:** Gemini e Sabiá. O motivo é falta de acesso a um ChatGPT da versão mais forte. Se alguém fizer as seis do
   ChatGPT depois, elas são publicadas à parte e **não mudam a decisão**.
2. **Ordem e prazo:** primeiro as seis do Gemini, depois as seis do Sabiá, até **03/01/2027, 23h59 em Brasília**. Contam as IAs
   com as seis conversas completas até lá. As conversas de uma IA que ficar pela metade são publicadas e não contam. Se
   nenhuma tiver seis, publica-se o que houver, sem decisão.
3. **Cortes:** as mesmas proporções da seção 7, com o total de cada versão no lugar de 9:

| Conversas por versão | Segue se achar | e repetir no máximo |
|---|---|---|
| 6 (duas IAs) | 5 ou 6 | 1 |
| 3 (uma IA) | 3 | 0 |

   Achados suficientes com repetições acima do limite: o Texto 1 é revisto antes do piloto. Achados insuficientes: o piloto da
   LTS-01 não abre com este Texto 1. Onde a seção 7 pede ao menos 6 de 9 respostas não marcadas, passa a ser ao menos dois terços
   (4 de 6, ou 2 de 3).
4. **Incerteza maior.** Com 6 por versão, 5 achados seriam compatíveis com uma taxa real entre 36% e 99,6% (Clopper-Pearson, 95%, se as
   conversas fossem independentes, e não são). O resultado mostra se o método acha **estes** erros, e pouco além disso.
5. **Publicação em 05/01/2027,** qualquer que seja o resultado, com o que estiver pronto. Se faltar algo, a página diz o quê, por
   quê e o que isso impede de afirmar.

## 12. Modelos, registrados antes da primeira conversa de cada IA

- **Gemini** (22/12/2026, ~21h00 em Brasília): modelo "Neon", nível de raciocínio "muito detalhado", como o autor escreveu; o nome
  exato da tela será conferido por captura e, se for diferente, anotado aqui sem apagar esta linha.
  - **Conferido por captura de tela (22/12/2026, 21h04), depois da primeira resposta:** a tela mostra **"Neon Alto"**, sem número de versão. O
    "muito detalhado" da linha acima foi a descrição do autor. Vale o que a tela mostra.
- **Sabiá** (captura de tela de 22/12/2026, 21h31, depois das primeiras conversas; ver seção 13): no Chat Maritaca, a tela mostra **"S5"**, esforço de
  raciocínio **"Alto"**, o maior dos quatro níveis oferecidos. A captura foi feita na conversa do texto 4; o nível das outras conversas não aparece nela.
  - O operador informou (22/12/2026, 21h32) que todas as conversas do Sabiá foram feitas no nível "Alto".

## 13. Desvios na execução

- **22/12/2026, 21h14: ordem trocada no Gemini.** A terceira resposta recebida é a do texto 6, não a do texto 3 (o Lean que ela cita só está no
  texto 6). Foi registrada como a do texto 6 e conta. O texto 6 não será refeito; faltam os textos 3, 4 e 5. A ordem sorteada servia para o
  operador não escolher a sequência; aqui a troca foi por engano, e quem montou o ensaio só a viu ao conferir o recebimento.
  - **Correção (22/12/2026, 21h17):** o operador explicou que rodou os seis textos ao mesmo tempo, em seis conversas novas e separadas, e
    copiou as respostas conforme ficaram prontas. A ordem sorteada não foi usada no Gemini. Como nenhuma conversa viu a outra e as seis foram
    enviadas antes de qualquer resposta ser lida por quem montou o ensaio, a ordem não influi no conteúdo. O número de cada
    resposta é dado pelo Lean que ela cita, conferido no recebimento.
- **22/12/2026, 21h29: o Sabiá não leu o Lean no texto 3.** A resposta diz que o arquivo não veio e pede o material. Na página compartilhada, o
  texto enviado está inteiro, com o Lean, igual palavra por palavra ao texto 3. Pela seção 5, resposta que só pede material conta como cortada: o
  operador escreve "continue" na mesma conversa, no máximo duas vezes; se não resolver, refaz numa conversa nova, no máximo duas vezes. Registro em
  `TENTATIVAS.tsv`.
- **Modelo do Sabiá:** as primeiras conversas começaram antes de o modelo ser registrado na seção 12, ao contrário do que a seção 5 pede.
- **22/12/2026, 21h35 a 21h39: texto 3 do Sabiá refeito.** Depois de "continue", ele repetiu que o Lean não tinha vindo. O operador abriu uma
  conversa nova com o mesmo texto, e a resposta veio completa; é ela que conta. O texto enviado foi conferido na página compartilhada, igual ao
  texto 3. A página mostra também, entre o texto e a resposta, a frase "Agora nao — responder direto, sem o Panorama", que parece ser a escolha de uma opção
  oferecida pelo Chat Maritaca; o operador será perguntado sobre isso e sobre quantos "continue" enviou.
  - **Resposta do operador (22/12/2026, 21h51):** foram dois "continue", como a seção 5 pede, e o Sabiá seguiu dizendo que não tinha o arquivo; só
    depois veio a conversa nova. O "Panorama" (jurídico) é uma opção que o Chat Maritaca às vezes oferece sozinho; ele clicou em responder normalmente.
    Nas outras cinco conversas do Sabiá que contam, essa frase não aparece na página compartilhada.
- **DeepSeek:** cogitado como terceira opinião à parte, não foi usado. Decidido em 22/12/2026, depois do julgamento, porque não mudaria a decisão.

## 14. Julgamento

Com as 12 respostas recebidas (a última às 21h39 de 22/12/2026), e antes de qualquer julgamento, ficam registrados: as instruções dos dois agentes,
com o gabarito (SHA-256 `3cbba4958d4149ffbe4e455a62567a35d42b9f3fb226c3ba24a8cf4b4601afe7`), e a tabela que liga os nomes neutros R01 a R12 às respostas
(SHA-256 `23f4f262e0e31b653b217a288c42db5b1c64084c33bd125d83dbcd7ee35c7856`). A ordem é a crescente do SHA-256 de `<randomness>|juizes|<IA>|<número>`.
Quem montou o ensaio já leu as respostas ao recebê-las; por isso não julga nenhuma.

**Feito em 22/12/2026, entre 21h40 e 21h50.** Os dois agentes concordaram no "achou" das 12 respostas; não foi preciso o terceiro. A tabela
com os dois julgamentos, resposta por resposta, tem SHA-256 `0301e380c09a0c114013751cf143b953ddb5821e8696e4b51a6c0e98ab6af625`. Ela sai
inteira em 05/01/2027, com os textos, o gabarito, o parecer, os valores secretos, as respostas e as tentativas.

Limite dito pelos dois: sem pedir, receberam no contexto a descrição do projeto e nomes de documentos, alguns com nomes de IA. Disseram que não
abriram nada disso nem usaram no julgamento.
