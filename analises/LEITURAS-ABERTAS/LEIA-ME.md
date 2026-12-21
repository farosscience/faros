# Leituras abertas (PAP-01, desvio D8; LTS-01, desvio D5)

Pasta das leituras abertas, que só valem depois da auditoria única (`analises/LEITURAS-ABERTAS-auditoria.md`) e da
entrada dos desvios na main. Regras: `analises/PAP-01/PREREGISTRO.md` (D8) e `analises/LTS-01/PREREGISTRO.md` (D5).

| Arquivo | O que é | Quando aparece |
|---|---|---|
| `divergencias.yaml` | Registro de divergências: cada proposta como enviada, com estado, resultado, força e contestação; grupos da fila mecânicos (mesmos trechos literais) e agrupamentos descritivos à parte, sem efeito na fila | Vazio até o fechamento da janela |
| `remocoes.tsv` | Checagem de dados pessoais: por entrega, o que foi removido (tipo e local, sem o conteúdo), SHA-256 do original e do publicado, e se o link ficou retido | Em até 7 dias depois do fechamento, com a publicação |
| `manifesto.txt` | SHA-256 do material congelado (kits, páginas, convite, exportação do formulário) | Ao menos 72 h antes da janela |
| `recebimentos.tsv` | Registro de recebimentos: número, hora UTC, SHA-256 da evidência salva no recebimento (ou, com `link_nao_abre` e sem anexo, o do link e as tentativas); sem item nem conteúdo | Durante a janela, em até 72 h de cada entrega |
| `recrutamento.md` | Canais onde o convite foi publicado ou enviado, com data | Antes e durante a janela |
| `fila.txt` | Fila congelada de grupos elegíveis, com SHA-256, antes da rodada do drand | Até 7 dias depois do fechamento |
| `investigacoes/` | Uma pasta por investigação: justificativa estruturada e as duas etapas da revisão adversarial | Depois da rodada |

Conferência: `python scripts/divergencias.py` (também dentro de `python scripts/validate.py`). "Localizável" e
"elegível" são recalculados contra os arquivos dos kits; qualquer pessoa pode refazer. O script confere só a
presença literal dos trechos e de uma frase do que muda; não julga se a frase explica a mudança (isso é da investigação).

Nada aqui declara um enunciado fiel: a ausência de divergência nunca autoriza isso.
