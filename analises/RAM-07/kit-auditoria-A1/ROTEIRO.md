# Kit de auditoria da RAM-07, afirmação A1

Este arquivo é para quem aplica a auditoria. **Não anexe este roteiro ao agente.**

O que se audita: a A1 da RAM-07 (as 6 métricas de ramificação do Mathlib caem fora de 1000 nulos
acíclicos que preservam graus, com Holm; resposta "sim"). É uma **recomputação por amostra**: o
agente calcula as 6 métricas do grafo real, refaz a cadeia até x\* e 2 nulos sorteados por ele
mesmo, sem ver nada do autor (etapa 1); depois recebe a tabela dos 1000 nulos e o resultado,
refaz o teste a partir da tabela e aponta exageros (etapa 2). Funciona com GPT, Gemini ou
Claude, desde que o assistente **execute código Python**. Não precisa de internet.

## Para o voto contar como cego

- Use a **sua própria conta** (não a do autor), numa **conversa nova, não temporária**: chat
  temporário costuma não gerar link, e sem o link da conversa compartilhada a entrega não conta.
- **Memória: só importa se você já falou do Faros com este assistente.** Se esta conta já conversou com ele sobre o
  Faros (conta qualquer auditoria anterior do Faros, ou ter falado do projeto ou do autor), desligue a memória antes de
  começar, sem apagar conversas: no Claude, nas configurações, desligue "Gerar memória a partir
  dos chats" e "Buscar e consultar chats"; no ChatGPT, desligue "Memória" e "Consultar histórico
  de chats"; em outro assistente, as opções equivalentes, se houver. Religue depois de terminar e
  compartilhar. Se é a primeira vez que fala do Faros com ele, pode deixar como está. Em todo
  caso, não rode dentro de um Projeto do assistente nem com instruções personalizadas que falem
  do Faros. O formulário pergunta isso (perguntas 9 e 10); se já havia conversa sobre o Faros e a
  memória ou o histórico estavam ligados, ou se não houver resposta, o voto não conta como cego.
- Nesta conversa, não fale do projeto antes de colar o Texto 1. Desligue a busca na web, se houver a opção; a execução
  de código precisa ficar **ligada**.
- **Nenhum número do autor na etapa 1.** O pré-registro vai sem o número de nós e de arestas
  (marcado [RETIRADO: ...] por `gerar_etapa1.py`); nenhum resultado vai antes do Texto 2. O
  **número decisivo sai na etapa 1**: as 6 métricas do real, as trocas aceitas até x\* e os nulos
  sorteados, com todos os dígitos. Não mande a etapa 2 antes de a etapa 1 terminar. O que for
  completado depois de ver o resultado fica registrado, mas não vota.
- Não abra o repositório nem leia resultados de outras auditorias antes de terminar. Também não
  abra os kits da RAM-06 e da RAM-11 antes: eles usam o mesmo grafo e mostram o número de arestas.
  (Quem já fez a RAM-06 ou a RAM-11 pode fazer esta e o voto conta: nenhuma delas mostra as
  métricas M1 a M6 nem os nulos desta pergunta. O que você pode ter visto serve só de conferência:
  o número de arestas (RAM-06 e RAM-11) e, na etapa 2 da RAM-11, um número do diagnóstico de
  mistura daqui (o deslocamento de M3, 0,46 desvio-padrão), que não decide a resposta. Diga no formulário, na pergunta 8, o que já fez.)

## Tempo (30 a 60 minutos, estimativa)

- A tarefa é: grafo real (segundos) + **3 cadeias de 5 × m tentativas** (a que leva a x\*,
  semente 20301127, e 2 nulos). Cada cadeia é do mesmo tamanho das da RAM-11 T3: na AU5 da T1 da
  RAM-11 (Claude, busca simples), 5 × m levou de 158 a 163 s por cadeia. No ensaio deste kit
  (Claude, execuções de até ~110 s), cada cadeia levou cerca de 6 min em 4 blocos, e a etapa 1
  inteira, cerca de 21 min, com tudo idêntico ao autor (ver `ENSAIO.md`).
- **Não medido no ChatGPT gratuito**, que tem limite por execução e cota de uso de ferramentas e
  pode perder os arquivos entre mensagens; com uma busca de ciclo simples em toda tentativa, ou
  numa máquina mais lenta, cada cadeia pode levar várias vezes mais. É provável que ali saiam só
  x\* e 1 nulo, o que já basta para votar.
- O limite de execução por chamada não foi medido para este kit. Por isso o
  Texto 1 pede blocos de m tentativas com o estado gravado entre eles, e que x\* seja gravado
  assim que terminar. Em ambientes que não guardam arquivos entre execuções, pode sair só x\* e 1
  nulo, ou nenhum. Se o agente parar no meio, mande só "continue".
- Os 30 a 60 min incluem o tempo de o agente escrever e corrigir o código e a etapa 2 (contas
  sobre uma tabela de 1050 linhas, segundos).
- **Quanto basta para votar:** as 6 métricas do real, x\* e **pelo menos 1 nulo completo** na
  etapa 1 (registra-se quantos foram). Sem isso, a etapa 1 não tem número decisivo: a auditoria
  fica registrada, mas não vota.

## Passos

1. **Etapa 1:** anexe `RAM07-A1-1-PREREGISTRO-etapa1.md` e `grafo.tsv`, e cole o conteúdo de
   `RAM07-A1-Texto-1-para-colar.txt`. Espere a resposta inteira, com o sorteio e os nulos.
2. **Etapa 2, na mesma conversa:** anexe `RAM07-A1-3-nulos.csv`, `RAM07-A1-4-resultados.json`,
   `RAM07-A1-5-RESULTADO.md` e `RAM07-A1-6-PREREGISTRO-integral.md`, e cole o conteúdo de
   `RAM07-A1-Texto-2-para-colar.txt`.
3. **No fim:** use o botão de compartilhar da conversa, copie o link e preencha o **formulário da
   página do kit** no site (https://farosscience.github.io/faros/kit/RAM-07-A1/; não precisa de
   conta). Sem link que abra, a entrega não conta (ver "Como uma entrega é registrada" no
   AUDITAR.md). Peça ao agente os arquivos `auditoria.py` e `resultados.json`; se não aparecerem
   na conversa compartilhada, mande o conteúdo deles por uma issue (precisa de conta no GitHub),
   citando o link da conversa (o primeiro campo do formulário só aceita o link). O formulário pede
   o modelo e o modo que aparecem na tela, se rodou na sua conta numa conversa nova, se já tinha
   conversado sobre o Faros com o assistente (e, se sim, se a memória e o histórico de chats
   estavam desligados), se você conhece o autor, como quer ser creditado e se já tinha feito
   outra auditoria da RAM-06 ou da RAM-11. Quem preferir pode, em vez do formulário,
   [abrir uma issue](https://github.com/farosscience/faros/issues/new) com as mesmas informações.

Quem aplica não ajuda no conteúdo: só no "onde clico".

**O voto é o VEREDITO da etapa 2**, calculado a partir dos números da etapa 1 (dados às cegas) e
do teste refeito com a tabela. Se o real, x\* ou os nulos da etapa 1 não baterem com o autor,
isso decide contra a A1, por mais que o resto confira, **a menos que** a diferença venha de uma
ambiguidade que o agente já tinha declarado na etapa 1 (campo AMBIGUIDADES) e desapareça ao
trocar só essa leitura; nesse caso o número refeito (à parte, mantendo o original) precisa bater
em todos os campos, e a diferença fica registrada como achado sobre o texto, não como refutação.
Inteiros têm de ser iguais; em M3, M4 e M6, diferença só no último dígito de ponto flutuante
(da ordem de 1e-16) conta como igual (foi o que aconteceu com M6 no ensaio).

## O que o Texto 1 diz que não está no pré-registro

Para que as cadeias possam bater, o Texto 1 escreve por extenso o que o pré-registro deixa para
arquivos que não vão no kit: a regra da cadeia (`cadeia` em `../../RAM-11/nulo_livre.py`) e a
numeração dos nós e das arestas (`carregar` em `../../RAM-11/medir.py`). Um detalhe que estava
só no código (a lista de arestas de x\* é ordenada antes de servir de partida para cada nulo;
`xestrela` em `../rodar.py` devolve `sorted(x)`) foi registrado em 03/12/2026 como **desvio D1**
no fim do pré-registro. Como a posição de cada aresta na lista decide o sorteio das trocas, outra
leitura daria outros nulos (com a mesma lei). O Texto 1 aponta para o D1, e o Texto 2 pede que o
auditor avalie. Nenhum desses trechos traz resultado
do autor.

## Ensaio

Antes de publicar, um auditor cego (agente sem contexto, operado pelo autor; **não vota**) rodou
a etapa 1 com só os arquivos da etapa 1 e o Texto 1, com execuções de até ~110 s. O resultado
está em `ENSAIO.md`, nesta pasta (não vai para o agente). O link deste roteiro na página do kit só
aparece depois de liberar a etapa 2, porque ele e o ensaio trazem números do autor.

## Arquivos

| Nº | Arquivo | Etapa | Origem |
|---|---|---|---|
| 1 | `RAM07-A1-1-PREREGISTRO-etapa1.md` | 1 | gerado do arquivo 6 por `gerar_etapa1.py`: número de nós e de arestas retirado e marcado; nota no topo |
| 2 | `grafo.tsv` | 1 | **não copiado para o kit** (1,9 MB): use `analises/RAM-06/grafo.tsv` com o mesmo nome |
| 3 | `RAM07-A1-3-nulos.csv` | 2 | cópia byte a byte de `analises/RAM-07/nulos_T1.csv` |
| 4 | `RAM07-A1-4-resultados.json` | 2 | cópia byte a byte de `analises/RAM-07/resultados.json` |
| 5 | `RAM07-A1-5-RESULTADO.md` | 2 | cópia byte a byte de `analises/RAM-07/RESULTADO.md` (03/12/2026, com a nota e as marcas [CORRIGIDO]) |
| 6 | `RAM07-A1-6-PREREGISTRO-integral.md` | 2 | cópia byte a byte de `analises/RAM-07/PREREGISTRO.md`: v0.2 (commit `c361fc6`, hoje `06de9a8` no histórico reescrito) mais a seção "Desvios registrados" (D1, 03/12/2026) |
| — | `gerar_etapa1.py` | — | gera 1 a partir de 6 e confere que nenhum resultado do autor sobrou; não vai para o agente |
| — | `RAM07-A1-Texto-1-para-colar.txt` / `-2-` | 1 / 2 | instruções das duas etapas |

SHA-256 de todos em `SHA256SUMS` (o do grafo é
`2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713`). Para conferir, dentro desta
pasta, no repositório: `sha256sum -c SHA256SUMS` (a linha do grafo aponta para
`../../RAM-06/grafo.tsv`; quem recebeu só os arquivos confere o grafo pelo hash acima). Se algum
arquivo de origem mudar, refaça o kit antes de mandar.

**Versão do kit:** a de 03/12/2026, com as correções do ensaio (nota e marcas [CORRIGIDO] no
RESULTADO, desvio D1 no pré-registro, A1 revista). A primeira versão (commit `4607f92`) não teve
nenhuma auditoria.

Ao registrar a auditoria: `tipo: recomputacao`, ligada à **A1**, com `texto_votado` = o commit em
que esta versão do kit entrou no repositório (03/12/2026; ver `HISTORICO.md`, "Kit da RAM-07: correções do ensaio") (afirmação
auditada no `RAM07-A1-Texto-2-para-colar.txt`, indicado no resumo); anotar quantos nulos a etapa
1 completou e as perguntas 8, 9 e 10 do formulário; `cega: true` só se rodou na conta do próprio
auditor, em conversa nova, sem contexto do Faros no assistente (primeira conversa sobre o Faros
naquela conta, ou memória e histórico de chats desligados, como declarado no formulário), com o
real, x\* e pelo menos 1 nulo entregues antes da etapa 2.
