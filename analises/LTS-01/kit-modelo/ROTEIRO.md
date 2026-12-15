# Kit de leitura da LTS-01, item {{ITEM}} (fidelidade de enunciado)

Este arquivo é para quem aplica a leitura. **Não anexe este roteiro ao assistente.**

O que se lê: se o enunciado em Lean `{{LINK_LEAN}}` diz o que a conjectura da entrada
{{A_OEIS}} da OEIS pede (a linha indicada abaixo). Não é preciso rodar Lean nem código. Funciona
com GPT, Gemini ou Claude. Leva, pelo ensaio, cerca de {{TEMPO_ESTIMADO}}.

Leitura aberta (pré-registro da LTS-01, desvio D5): **não há voto, quórum nem veredito**. A
leitura e cada divergência que ela apontar são publicadas como enviadas, no fechamento da janela,
com o nome só se a pessoa autorizar. Não achar divergência não quer dizer que o enunciado é fiel.

## Condições da leitura (o que não for cumprido vira uma marca, não exclusão)

- Use a **sua própria conta** (não a do autor), numa **conversa nova, não temporária** (sem o
  link da conversa compartilhada a entrega não conta).
- **Memória:** se esta conta já conversou com este assistente sobre o Faros (conta qualquer
  auditoria anterior do Faros, ou ter falado do projeto ou do autor), desligue a memória e o
  histórico de chats antes de começar, sem apagar conversas, e religue depois. Se é a primeira
  vez, pode deixar como está. Em todo caso: fora de Projetos do assistente e sem instruções
  personalizadas sobre o Faros. O formulário pergunta isso (perguntas 9 e 10; AUDITAR, item 5).
- Nesta conversa, não fale do projeto antes de colar o Texto 1.
- **Não abra, antes de terminar a etapa 1, nem a página do problema no Left to Solve, nem a
  prova, nem resultados de outras leituras.** A etapa 1 só usa a entrada da OEIS (o trecho colado
  no kit) e o arquivo Lean.
- **A entrada da OEIS já vem colada** (desde 14/12/2026, desvios D1 e D1a do pré-registro): o
  "Copiar tudo" do site leva o Texto 1, a entrada da OEIS na versão da data de corte (inteira, sem
  alteração, menos as linhas %H de links; a conjectura testada cercada por duas linhas "[Marcação do
  kit: ...]", que não são da OEIS; e as linhas %N, %O, %S e %C das sequências que ela cita) e o
  `.lean`, nessa ordem. Você não precisa abrir a OEIS. Fora do site, anexe `{{ARQUIVO_OEIS}}` e a
  cópia do `.lean`. Só se a IA disser que falta uma definição, cole o que ela pedir da OEIS na versão
  da data de corte (o link e o histórico estão abaixo); quem registra anota isso.
- **Busca na internet e execução de código: desligadas até a etapa 1 terminar** (a resposta com o
  lista de divergências; desde 09/12/2026). A busca pode ser ligada na etapa 1b, que é a única com busca livre.

## Passos

1. **Etapa 1 (leitura):** {{ANEXO_LEAN_OU_LINK}} Cole o conteúdo de `Texto-1-para-colar.txt`.
   Espere a resposta inteira (se parar no meio, mande "continue"). A lista de divergências (ou a
   linha NENHUMA DIVERGÊNCIA ENCONTRADA) e a linha FIM DA LEITURA têm de aparecer antes do passo 2.
2. **Etapa 1b:** cole `Texto-1b-para-colar.txt` (pode ligar a busca na web agora).
3. **Etapa 2, na mesma conversa:** cole `Texto-2-para-colar.txt`.
4. **No fim:** responda na conversa às perguntas que a IA faz; **só compartilhe depois de responder
   a elas**. Então compartilhe a conversa, copie o link e cole no formulário da página do kit.
   Sem link que abra, a entrega não conta.

Com o "Copiar tudo" do site, a IA começa a resposta da etapa 1 com um bloco RECIBO (códigos e
algumas linhas do arquivo colado). Deixe como está: em alguns assistentes o texto colado não aparece
no link, e é o recibo que mostra que ele chegou inteiro (AUDITAR, item 8).

Quem aplica não ajuda no conteúdo: só no "onde clico".

**Não há voto.** O que a etapa 1 aponta fica registrado como veio; divergências novas da etapa 1b
ou da 2 ficam registradas também, marcadas como achadas depois. Nenhuma leitura é descartada:
problemas (texto colado que não aparece no link, busca na web, ter visto o Texto 2 antes) viram
marcas públicas.

## Item

| | |
|---|---|
| Item | {{ITEM}} (id no Left to Solve: {{ID_LTS}}) |
| Conjectura | OEIS {{A_OEIS}}, {{LINK_OEIS}}; linha: {{LINHA}} |
| Versão que vale | a da data {{DATA_CORTE}} (histórico: {{LINK_OEIS}}/history) |
| Enunciado em Lean | {{LINK_LEAN}} |
| Texto lido | commit {{TEXTO_VOTADO}} |

Licenças: o `.lean` é Apache-2.0 (open-math-agents ou formal-conjectures, com NOTICE e autoria);
o trecho da OEIS (`{{ARQUIVO_OEIS}}`) é CC BY-SA 4.0, com a atribuição no cabeçalho dele (desvios D1 e D1a);
nenhum dos dois fica sob a CC BY 4.0 dos documentos do Faros.

## Registro (para quem registra)

Leituras abertas (desvio D5; AUDITAR, "Leituras abertas"): linha no registro de recebimentos em até
72 h (número, hora UTC, SHA-256 da evidência salva, sem item nem conteúdo); no fechamento, cada
divergência do bloco DIVERGÊNCIAS entra em `analises/LEITURAS-ABERTAS/divergencias.yaml` como foi
enviada; `trivial` e, da etapa 1b, `ja_resolvido` ficam como respostas descritivas da leitura. Marcas
pela lista fixa do desvio (colado não visível, texto diferente do kit, busca visível, Texto 2 visto
antes, memória ou Projeto, link que não abre, fora da janela, entrega repetida). Não se registra
`leitura_fidelidade` na entrada LTS-01.
