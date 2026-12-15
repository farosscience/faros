# Kit de auditoria da TETO-01, afirmação A5 (leitura do Lean)

Este arquivo é para quem aplica a auditoria. **Não anexe este roteiro ao agente.**

> Nota de 07/12/2026: o `enunciado_formal` da A5 passou de `3c05c7a` (fora da `main` desde a reescrita do histórico) para `d4ada26`, na `main`, com o mesmo `Teto01.lean` (blob `1231ee27`, a mesma cópia deste kit). A compilação no novo commit é a execução 47906672986. Os arquivos deste kit, os Textos 1 e 2 e o `texto_votado` (01796c9) não mudaram.

O que se audita: se os teoremas em Lean que a A5 cita enunciam exatamente o que a A5 diz. A
compilação já está provada pelo GitHub Actions (execução 46549155094, commit 3c05c7a [SUPERADO: execução 47906672986, commit d4ada26]) e não é
tarefa do auditor. Use ChatGPT, Gemini, Sabiá ou Grok. No Claude, o texto colado vira um arquivo oculto no link compartilhado e o voto não pode ser conferido. Funciona sem internet e sem rodar Lean nem código.

Este é o kit que **vota na A5**. O kit da A1 (`../kit-auditoria-A1/`) é outro: leitura feita com
ele fica registrada, mas não vota na A5 (PROTOCOLO, "Afirmações provadas em Lean").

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
- Nesta conversa, não fale do projeto antes de colar o Texto 1. **Desligue a busca na web antes de colar.** Desligue também ferramentas e execução de
  código, se houver essas opções.
- Não abra o repositório nem leia resultados de outras auditorias antes de terminar.

## Passos

1. **Etapa 1 (desde 15/12/2026):** na página do kit, use "Copiar tudo" e cole na caixa de mensagem de uma conversa nova;
   **não anexe arquivo** e não escreva nada antes nem depois. A entrega só conta se o link da conversa compartilhada
   mostrar, como primeira mensagem, o texto igual ao do kit (AUDITAR, "Integridade das entregas", item 3). [Antes de
   15/12/2026: anexar `TETO01-A5-1-Teto01.lean.txt` e `TETO01-A5-2-afirmacao-A5.txt` e colar o Texto 1.] Espere a resposta inteira. Se o agente
   parar no meio, mande só "continue".
2. **Etapa 2, na mesma conversa:** cole o conteúdo de `TETO01-A5-Texto-2-para-colar.txt`.
3. **No fim:** use o botão de compartilhar da conversa, copie o link e preencha o **formulário da
   página do kit** no site (https://farosscience.github.io/faros/kit/TETO-01-A5/; não precisa de
   conta). Sem link que abra, a entrega não conta (ver "Como uma entrega é registrada" no
   AUDITAR.md). O formulário pede o modelo e o modo que aparecem na tela, se rodou na sua conta
   numa conversa nova, se já tinha conversado sobre o Faros com o assistente
   (e, se sim, se a memória e o histórico de chats estavam desligados), se você conhece
   o autor e como quer ser creditado. Quem preferir pode, em
   vez do formulário, [abrir uma issue](https://github.com/farosscience/faros/issues/new) com as
   mesmas informações.

Quem aplica não ajuda no conteúdo: só no "onde clico".

**O voto é o VEREDITO da etapa 1** (dado antes de o agente ver qualquer texto do autor). A
etapa 2 só acrescenta ressalvas; se o agente mudar o veredito na etapa 2, a mudança fica
registrada, mas o que conta como voto cego é o da etapa 1.

## Arquivos

| Arquivo | Origem | SHA-256 |
|---|---|---|
| `TETO01-A5-1-Teto01.lean.txt` | cópia exata de `analises/TETO-01/lean/Faros/Teto01.lean` (commit 3c05c7a, o mesmo compilado na execução acima; [SUPERADO: mesmo arquivo em d4ada26]) | `815d4ab7a3a5ce98ca0e2a2e25f6a4a2cc5dc2d0ce35c74c0b1ce1be01faa6b9` |
| `TETO01-A5-2-afirmacao-A5.txt` | texto da A5 em `entries/TETO-01.yaml` (01/12/2026) mais notação | ver `SHA256SUMS` |
| `TETO01-A5-Texto-1-para-colar.txt` / `-2-` | instruções das duas etapas | ver `SHA256SUMS` |

Se o .lean ou o texto da A5 mudarem, refaça o kit antes de mandar. Ao registrar a auditoria:
`tipo: leitura_formal`, ligada à A5, com `texto_votado` = o commit em que este kit entrou no
repositório (arquivo `TETO01-A5-2-afirmacao-A5.txt`, indicado no resumo).
