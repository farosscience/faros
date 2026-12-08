# Kit de leitura da LTS-01, item {{ITEM}} (fidelidade de enunciado)

Este arquivo é para quem aplica a leitura. **Não anexe este roteiro ao assistente.**

O que se lê: se o enunciado em Lean `{{LINK_LEAN}}` diz o que a conjectura da entrada
{{A_OEIS}} da OEIS pede (a linha indicada abaixo). Não é preciso rodar Lean nem código. Funciona
com GPT, Gemini ou Claude. Leva, pelo ensaio, cerca de {{TEMPO_ESTIMADO}}.

Tipo de auditoria: `leitura_fidelidade` (PROTOCOLO, "Leituras de fidelidade"). O voto é o
veredito da etapa 1. Um voto sozinho não sobe nível: o item só é decidido com 3 de 3 votos cegos
concordantes (ou 4 de 5).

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
  prova, nem resultados de outras leituras.** A etapa 1 só usa a entrada da OEIS (e o histórico
  dela) e o arquivo Lean.
- Busca na web: na etapa 1, só para abrir os dois links dados, sem navegar a partir deles. Se o
  assistente não abre links, você abre a entrada da OEIS (na versão da data de corte) e cola na
  conversa **a entrada inteira**, não um trecho escolhido; quem registra anota que foi colada. Prefira
  anexar a cópia do `.lean` a mandar o link do repositório. A busca livre é só na etapa 1b.

## Passos

1. **Etapa 1 (voto):** {{ANEXO_LEAN_OU_LINK}} Cole o conteúdo de `Texto-1-para-colar.txt`.
   Espere a resposta inteira (se parar no meio, mande "continue"). O veredito tem de aparecer
   antes do passo 2.
2. **Etapa 1b:** cole `Texto-1b-para-colar.txt` (pode ligar a busca na web agora).
3. **Etapa 2, na mesma conversa:** cole `Texto-2-para-colar.txt`.
4. **No fim:** compartilhe a conversa, copie o link e preencha o formulário da página do kit.
   Sem link que abra, a entrega não conta.

Quem aplica não ajuda no conteúdo: só no "onde clico".

**O voto é o VEREDITO da etapa 1.** Se o assistente mudar de ideia na etapa 1b ou na 2, isso fica
registrado, mas o voto é o da etapa 1. "Não sei" ou veredito sem a justificação pedida não é voto
(entra outro leitor).

## Item

| | |
|---|---|
| Item | {{ITEM}} (id no Left to Solve: {{ID_LTS}}) |
| Conjectura | OEIS {{A_OEIS}}, {{LINK_OEIS}}; linha: {{LINHA}} |
| Versão que vale | a da data {{DATA_CORTE}} (histórico: {{LINK_OEIS}}/history) |
| Enunciado em Lean | {{LINK_LEAN}} |
| Texto votado | commit {{TEXTO_VOTADO}} |

Licenças: o `.lean` é Apache-2.0 (open-math-agents ou formal-conjectures, com NOTICE e autoria);
o texto da OEIS é CC BY-SA 4.0 e não é copiado neste kit.

## Registro (para quem registra)

`tipo: leitura_fidelidade`, afirmação {{ITEM}}, `texto_votado: {{TEXTO_VOTADO}}`, campo
`leitura` com `categoria` (fiel / mais_fraco / mais_forte / outro_problema / nao_sei), `trivial`
(sim / nao / nao_sei) e, da etapa 1b, `ja_resolvido` (sim / nao_achei / nao_sei) com
`fonte_ja_resolvido` e `data_fonte_ja_resolvido` quando for sim; no resumo, a resposta da etapa 2
a um refuta anterior e o sentido do resultado. Conferir no link: só as mensagens do kit, na ordem;
veredito e correspondência termo a termo antes do Texto 1b; nenhuma página do Left to Solve
aberta antes do Texto 2. Anotar as perguntas 9 e 10.
