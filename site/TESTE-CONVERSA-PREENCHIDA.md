# Teste: abrir uma conversa já preenchida por endereço (08/12/2026)

Pergunta: dá para o site ter um botão que abre o ChatGPT ou o Claude com o Texto 1 (e o `.lean`) já
na caixa, por `chatgpt.com/?q=…` ou `claude.ai/new?q=…`, com textos do tamanho dos kits de leitura?

Feito no navegador do app do Claude (desktop), em 08/12/2026, ~13h30–13h45 (horário de Brasília).
O navegador **não estava conectado** a nenhuma conta do ChatGPT nem do Claude.

Tamanhos ("Copiar tudo", texto e endereço codificado com encodeURIComponent):

| Kit | Caracteres do texto | Tamanho do parâmetro `q` |
|---|---|---|
| TETO-01 A5 | ~22–24 mil | ~42 mil |
| TETO-01 A6 | ~35–38 mil | ~67 mil |

Resultados:

| Destino | Tamanho de `q` | O que aconteceu |
|---|---|---|
| chatgpt.com/?q= | texto curto | a mensagem foi **enviada sozinha**, sem a pessoa apertar enviar, numa conversa sem login |
| chatgpt.com/?q= | ~42 mil (A5 completo) | enviada sozinha e inteira (o texto e o `.lean` chegaram completos); o modelo começou a responder; conversa sem login |
| chatgpt.com/?q= | ~67 mil (A6 completo) | **HTTP 414** (endereço longo demais); nada abriu |
| claude.ai/new?q= | ~15 mil, ~32 mil, ~44 mil | o servidor aceitou e mandou para a tela de login (sem conta conectada); depois do login o texto não volta |
| claude.ai/new?q= | ~67 mil (A6 completo) | **HTTP 414** |

Conclusão: **não é confiável; o site fica só com o "Copiar tudo".**

- O limite fica entre ~44 mil e ~67 mil caracteres no endereço nos dois serviços: o kit da A6 não cabe,
  e os kits da LTS-01 (com `.lean` curto) caberiam, mas o da A6 já mostra que o tamanho varia por kit.
- No ChatGPT o `?q=` envia a mensagem na hora. Sem login, a conversa fica fora de qualquer conta e não
  gera link compartilhado, e sem link a entrega não conta. Com login, a mensagem iria sem a pessoa
  ver antes o que está mandando.
- No Claude, com o navegador sem login, não deu para ver se o texto chega à caixa depois de entrar na
  conta, nem se é enviado sozinho. Não testado com conta conectada.
- Não testado em celular nem em outros navegadores.

O site não oferece esses botões e não promete esse caminho. Se alguém quiser retomar: testar com
conta conectada nos dois serviços, no PC e no celular, e só para kits com endereço abaixo de ~40 mil.

As conversas de teste do ChatGPT ficaram numa sessão sem login (não estão em conta nenhuma).
