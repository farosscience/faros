# Kit de leitura da LTS-01, item {{ITEM}} (fidelidade de enunciado)

Este arquivo é para quem aplica a leitura. **Não anexe este roteiro ao assistente.**

O que se lê: se o enunciado em Lean `{{LINK_LEAN}}` diz o que a conjectura da entrada
{{A_OEIS}} da OEIS pede (a linha indicada abaixo). Não é preciso rodar Lean nem código. Funciona
em qualquer assistente cujo link compartilhado mostre o texto colado como mensagem (hoje o Claude
transforma o texto colado num arquivo oculto no link, e aí a entrega não vale). Leva, pelo ensaio,
cerca de {{TEMPO_ESTIMADO}}.

Tipo de auditoria: `leitura_fidelidade` (PROTOCOLO, "Leituras de fidelidade"). O voto é o
veredito da etapa 1. Um voto sozinho não sobe nível. Pelo desvio D4 do pré-registro, as entregas
valem numa **janela fixa de 30 dias** com data publicada; todas as válidas da janela contam, e o item
só é decidido com ao menos 3 válidas, ao menos 3/4 de um lado (FIEL ou NÃO FIEL) e ao menos 2
plataformas diferentes nesse lado; senão fica inconclusivo. Uma entrega válida por conta Google por
item.

## Para o voto contar como cego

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
  veredito; desde 09/12/2026). A busca pode ser ligada na etapa 1b, que é a única com busca livre.

## Passos

1. **Etapa 1 (voto):** {{ANEXO_LEAN_OU_LINK}} Cole o conteúdo de `Texto-1-para-colar.txt`.
   Espere a resposta inteira (se parar no meio, mande "continue"). O veredito tem de aparecer
   antes do passo 2.
2. **Etapa 1b:** cole `Texto-1b-para-colar.txt` (pode ligar a busca na web agora).
3. **Etapa 2, na mesma conversa:** cole `Texto-2-para-colar.txt`.
4. **No fim:** responda na conversa às perguntas que a IA faz; **só compartilhe depois de responder
   a elas**. Então compartilhe a conversa, copie o link e cole no formulário da página do kit.
   Sem link que abra, a entrega não conta.

Com o "Copiar tudo" do site, a IA começa a resposta da etapa 1 com um bloco RECIBO. Deixe como
está. Antes de mandar o link, **abra-o numa aba anônima e confira que o texto colado aparece como a
sua primeira mensagem**: se o link esconder o texto colado, a entrega não vale (em qualquer
assistente). Nesse caso, e só se você ainda não colou o Texto 2, pode entregar mais uma vez, numa
conversa nova. Não mande outras mensagens entre o Texto 1, o Texto 1b e o Texto 2.

**Guarde a cópia das respostas que o formulário manda para o seu e-mail**: ela é a sua prova se a
entrega ficar de fora (há 7 dias para contestar depois do resultado provisório).

Quem aplica não ajuda no conteúdo: só no "onde clico".

**O voto é o VEREDITO da etapa 1.** Se o assistente mudar de ideia na etapa 1b ou na 2, isso fica
registrado, mas o voto é o da etapa 1. "Não sei" ou veredito sem as duas linhas de direção e a
linha de vácuo não é voto.

## Item

| | |
|---|---|
| Item | {{ITEM}} (id no Left to Solve: {{ID_LTS}}) |
| Conjectura | OEIS {{A_OEIS}}, {{LINK_OEIS}}; linha: {{LINHA}} |
| Versão que vale | a da data {{DATA_CORTE}} (histórico: {{LINK_OEIS}}/history) |
| Enunciado em Lean | {{LINK_LEAN}} |
| Texto votado | commit {{TEXTO_VOTADO}} |

Licenças: o `.lean` é Apache-2.0 (open-math-agents ou formal-conjectures, com NOTICE e autoria);
o trecho da OEIS (`{{ARQUIVO_OEIS}}`) é CC BY-SA 4.0, com a atribuição no cabeçalho dele (desvios D1 e D1a);
nenhum dos dois fica sob a CC BY 4.0 dos documentos do Faros.

## Registro (para quem registra)

`tipo: leitura_fidelidade`, afirmação {{ITEM}}, `texto_votado: {{TEXTO_VOTADO}}`, campo
`leitura` com `categoria` (fiel / mais_fraco / mais_forte / outro_problema / nao_sei), `trivial`
(sim / nao / nao_sei) e, da etapa 1b, `ja_resolvido` (sim / nao_achei / nao_sei) com
`fonte_ja_resolvido` e `data_fonte_ja_resolvido` quando for sim; no resumo, o sentido do resultado.
Pelo desvio D4: salvar a página do link no recebimento (SHA-256); a validade é mecânica, por
`scripts/conferir_colado.py` e `scripts/apuracao.py` (colado, plataforma, linhas de direção, vácuo,
duplicata e reentrada), sem pergunta à pessoa; nada do item é publicado antes do fim da janela
(AUDITAR, "PAP-01 e LTS-01: janela fixa").
