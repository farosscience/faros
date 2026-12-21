# Ensaio com controles: a leitura acha um erro que já se sabe que existe?

Plano v0.3, 21/12/2026 (auditorias na seção 9). Escrito antes de qualquer conversa do ensaio. É um ensaio do autor: não é leitura do piloto, não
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
