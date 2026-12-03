# Kit de auditoria da RAM-11, tentativa T3 (afirmação A4)

Este arquivo é para quem aplica a auditoria. **Não anexe este roteiro ao agente.**

O que se audita: a A4 da RAM-11 (diagnóstico de estabilização da T3, k\* = 5 × m, e resposta
"não"). É uma **recomputação por amostra**: o agente refaz o grafo real e até 3 cadeias sorteadas
por ele mesmo, sem ver nada do autor (etapa 1); depois recebe a tabela das 600 cadeias e o
resultado, recalcula o diagnóstico e a regra a partir da tabela e aponta exageros (etapa 2).
Funciona com GPT, Gemini ou Claude, desde que o assistente **execute código Python**. Não precisa
de internet.

Este kit vota na **A4** (T3). Os roteiros da T1/T2 no `AUDITAR.md` votam na A2; uma auditoria
feita com eles não vota na A4.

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
  do Faros. O formulário pergunta isso; se já havia conversa sobre o Faros e a memória ou o
  histórico estavam ligados, ou se não houver resposta, o voto não conta como cego.
- Nesta conversa, não fale do projeto antes de colar o Texto 1. Desligue a busca na web, se houver a opção; a execução
  de código precisa ficar **ligada**.
- O **número decisivo sai na etapa 1**: as cadeias sorteadas (o grafo real, calculado junto, serve de conferência), com todos os dígitos,
  **antes** de o agente ver qualquer resultado do autor. Não mande a etapa 2 antes de a etapa 1
  terminar. O que for completado depois de ver o resultado fica registrado, mas não vota.
- Não abra o repositório nem leia resultados de outras auditorias antes de terminar.
- **Se você já fez a auditoria da RAM-06** (regra de 02/12/2026): pode fazer esta e o voto conta.
  O que decide aqui são as cadeias que o seu assistente sorteia na hora, e essas você não viu. Os
  números do grafo real que você viu na RAM-06 (Ω, R_b, N_k, fecho, número de arestas) servem só
  de conferência. Diga no formulário que já fez a RAM-06 (há uma pergunta para isso). O inverso
  não vale: quem faz esta primeiro não vota depois na RAM-06, porque a etapa 2 daqui mostra
  números do resultado dela. **Quer fazer as duas e ainda não fez nenhuma? Faça a RAM-06
  primeiro.** Vai fazer só esta? Não abra o kit da
  RAM-06 antes de terminar.

Na etapa 1 o agente recebe os pré-registros **sem os números do autor**: os valores do grafo real
(Ω, R_b, m) e os resultados de tentativas anteriores foram retirados e marcados [RETIRADO: ...]
por `gerar_etapa1.py` (cada trecho tirado está listado no script). Nada do método foi retirado. Os
pré-registros integrais vão na etapa 2, e o agente confere que a diferença é só essa. Assim ele
calcula às cegas tanto o grafo real quanto as cadeias. (Até 02/12/2026 o kit entregava os
integrais na etapa 1; nenhuma auditoria da T3 tinha sido feita com essa versão.)

## Tempo (cerca de 20 minutos)

Estimativa feita só com registros de execuções anteriores, sem rodar nada para este kit:

- Na T3 ([execução 46797056909](https://github.com/farosscience/faros/actions/runs/46797056909)),
  cada cadeia de L até 40 × m levou de 60 a 170 s (mediana 119 s; campo `segundos` dos
  `parte_L_*.json`), de 1,5 a 4,3 s por m de tentativas. Mas ali a verificação de ciclo é a
  ordem dinâmica de Pearce e Kelly.
- O agente usa uma busca simples, de 7 a 21 vezes mais lenta. Na AU5 da T1 (Claude, busca
  simples, mesma cadeia), 5 × m levou de 158 a 163 s por cadeia
  ([`../AU5/resultados.json`](../AU5/resultados.json)).
- Por isso a tarefa é: grafo real (segundos) + até **3 cadeias de L até 5 × m**, cerca de 3 min
  cada no Claude; o dobro disso, em um ambiente mais lento, ainda cabe em 20 min. As cadeias são
  sorteadas pelo agente com `random.SystemRandom`. Se o tempo acabar, ele informa só as que
  terminaram, sem estimar o resto.
- Ensaio do auditor cego que revisou este kit (Claude, busca simples, cadeia L i = 94): 124 s
  até 5 × m, com todos os números idênticos aos do autor.
- Os 20 minutos incluem o tempo de o agente escrever e corrigir o código. Os limites de execução
  do GPT e do Gemini não foram medidos para este kit. Se o assistente tiver limite de tempo por
  execução, o Texto 1 pede que rode em blocos e grave o estado entre eles; em ambientes que não
  guardam arquivos entre execuções (o que já aconteceu com o Gemini), pode sair só 1 cadeia, ou
  nenhuma. Se o agente parar no meio, mande só "continue".
- **Quantas cadeias bastam:** o voto vale com **pelo menos 1 cadeia completa** até 5 × m na etapa
  1 (registra-se quantas foram). Sem nenhuma cadeia completa, a etapa 1 não tem número decisivo:
  a auditoria fica registrada, mas não vota.

## Passos

1. **Etapa 1:** anexe `RAM11-T3-1-PREREGISTRO-T3-etapa1.md`, `RAM11-T3-2-PREREGISTRO-T1-etapa1.md` e
   `grafo.tsv`, e cole o conteúdo de `RAM11-T3-Texto-1-para-colar.txt`. Espere a resposta
   inteira, com o sorteio e as cadeias.
2. **Etapa 2, na mesma conversa:** anexe `RAM11-T3-4-tabela-T3.csv`,
   `RAM11-T3-5-RESULTADO-T3.md`, `RAM11-T3-6-PREREGISTRO-T3-integral.md` e
   `RAM11-T3-7-PREREGISTRO-T1-integral.md`, e cole o conteúdo de `RAM11-T3-Texto-2-para-colar.txt`.
3. **No fim:** use o botão de compartilhar da conversa, copie o link e preencha o **formulário da
   página do kit** no site (https://farosscience.github.io/faros/kit/RAM-11-A4/; não precisa de
   conta). Sem link que abra, a entrega não conta (ver "Como uma entrega é registrada" no
   AUDITAR.md). Peça ao agente os arquivos `auditoria.py` e `resultados.json`; se não aparecerem
   na conversa compartilhada, mande o conteúdo deles por uma issue (precisa de conta no GitHub),
   citando o link da conversa (o primeiro campo do formulário só aceita o link). O formulário pede
   o modelo e o modo que aparecem na tela, se rodou na sua conta numa conversa nova, se já tinha conversado sobre o Faros com o assistente
   (e, se sim, se a memória e o histórico de chats estavam desligados), se você conhece o autor, como quer ser creditado e se já tinha feito outra auditoria da RAM-06 ou da
   RAM-11. Quem preferir pode, em vez do formulário,
   [abrir uma issue](https://github.com/farosscience/faros/issues/new) com as mesmas informações.

Quem aplica não ajuda no conteúdo: só no "onde clico".

**O voto é o VEREDITO da etapa 2**, calculado a partir dos números da etapa 1 (dados às cegas) e
do recálculo feito com a tabela. Se as cadeias da etapa 1 não baterem com a tabela, isso decide
contra a A4, por mais que o resto confira, **a menos que** a diferença venha de uma ambiguidade
que o agente já tinha declarado na etapa 1 (campo AMBIGUIDADES) e desapareça ao trocar só essa
leitura; nesse caso a cadeia refeita (à parte, mantendo a original) precisa bater em todos os
campos, e a diferença fica registrada como achado sobre o texto, não como refutação.

## Arquivos

| Nº | Arquivo | Etapa | Origem |
|---|---|---|---|
| 1 | `RAM11-T3-1-PREREGISTRO-T3-etapa1.md` | 1 | gerado do arquivo 6 por `gerar_etapa1.py`: trechos com números do autor retirados e marcados; links do Actions atualizados |
| 2 | `RAM11-T3-2-PREREGISTRO-T1-etapa1.md` | 1 | gerado do arquivo 7 por `gerar_etapa1.py`, do mesmo jeito |
| 3 | `grafo.tsv` | 1 | **não copiado para o kit** (1,9 MB): use `analises/RAM-06/grafo.tsv` com o mesmo nome |
| 4 | `RAM11-T3-4-tabela-T3.csv` | 2 | gerado dos `parte_*.json` da execução 46797056909 (commit `a26cb9b`) por `../estabilizacao/exportar_tabela.py`, sem cálculo |
| 5 | `RAM11-T3-5-RESULTADO-T3.md` | 2 | cópia de `analises/RAM-11/estabilizacao/RESULTADO.md` (02/12/2026) |
| 6 | `RAM11-T3-6-PREREGISTRO-T3-integral.md` | 2 | cópia byte a byte de `analises/RAM-11/estabilizacao/PREREGISTRO.md` (registrado no commit `7d34dcf`; registro congelado, mantém os links antigos `zuimleo/faros`, que redirecionam) |
| 7 | `RAM11-T3-7-PREREGISTRO-T1-integral.md` | 2 | cópia byte a byte de `analises/RAM-11/PREREGISTRO.md` (o "../PREREGISTRO.md" citado no arquivo 6) |
| — | `gerar_etapa1.py` | — | gera 1 e 2 a partir de 6 e 7; não vai para o agente |
| — | `RAM11-T3-Texto-1-para-colar.txt` / `-2-` | 1 / 2 | instruções das duas etapas |

SHA-256 de todos em `SHA256SUMS` (o do grafo é
`2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713`). Para conferir, dentro desta
pasta, no repositório: `sha256sum -c SHA256SUMS` (a linha do grafo aponta para
`../../RAM-06/grafo.tsv`; quem recebeu só os arquivos confere o grafo pelo hash acima). Se algum arquivo de origem mudar, refaça o kit antes de mandar.

Ao registrar a auditoria: `tipo: recomputacao`, ligada à **A4**, com `texto_votado` = o commit em
que esta versão do kit entrou no repositório (02/12/2026; ver `HISTORICO.md`, "Kit da T3 refeito") (afirmação auditada no `RAM11-T3-Texto-2-para-colar.txt`,
indicado no resumo); `cega: true` só se rodou na conta do próprio auditor, em conversa nova, sem contexto
do Faros no assistente (primeira conversa sobre o Faros naquela conta, ou memória e histórico
de chats desligados, como declarado no formulário), com as cadeias da etapa 1 entregues antes da etapa 2.
