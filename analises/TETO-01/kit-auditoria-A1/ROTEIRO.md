# Kit de auditoria da TETO-01, afirmação A1 (parte em Lean)

Este arquivo é para quem aplica a auditoria. **Não anexe este roteiro ao agente.**

O que se audita: a leitura dos enunciados. A compilação já está provada pelo GitHub Actions
(execução 46549155094, commit 3c05c7a) e não é tarefa do auditor. Funciona com GPT, Gemini
ou Claude, sem internet e sem rodar Lean nem código.

## Passos

1. **Conversa nova**, num chat temporário ou anônimo (sem memória nem personalização), para o
   agente não herdar contexto. Desligue busca na web, ferramentas e execução de código, se
   o chat tiver essas opções.
2. **Etapa 1:** anexe `TETO01-1-Teto01.lean.txt` e `TETO01-2-afirmacao-A1.txt` e cole o
   conteúdo de `TETO01-Texto-1-para-colar.txt`. Espere a resposta inteira.
3. **Etapa 2, na mesma conversa:** anexe `TETO01-3-FICHA-verificacao-formal.md` e cole o
   conteúdo de `TETO01-Texto-2-para-colar.txt`.
4. **No fim:** mande ao autor as duas respostas copiadas (ou prints; chat temporário em geral
   não gera link), o nome do modelo e do modo que aparecem na tela, e se quer ser creditado
   com nome ou anônimo.

Quem aplica não ajuda no conteúdo: só no "onde clico".

## Arquivos

| Arquivo | Origem | SHA-256 |
|---|---|---|
| `TETO01-1-Teto01.lean.txt` | cópia exata de `analises/TETO-01/lean/Faros/Teto01.lean` (blob `1231ee2`, o mesmo compilado na execução acima) | `815d4ab7a3a5ce98ca0e2a2e25f6a4a2cc5dc2d0ce35c74c0b1ce1be01faa6b9` |
| `TETO01-2-afirmacao-A1.txt` | texto da A1 em `entries/TETO-01.yaml` mais a notação da FICHA | — |
| `TETO01-3-FICHA-verificacao-formal.md` | seção "Verificação formal em Lean" de `FICHA.md` (linhas 54–101) | — |

Se a FICHA ou o .lean mudarem, refaça as cópias antes de mandar o kit.
