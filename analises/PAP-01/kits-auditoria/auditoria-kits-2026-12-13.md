# PAP-01: auditoria cega dos kits, 12–13/12/2026 (rodada 4)

Um auditor por kit, agente novo, sem contexto, que não sabe quem montou o kit nem como. Pacotes remontados a partir do repositório (commit 8e4e1aa), porque os da rodada 3 não existiam mais. Fase 1, gravada antes de abrir o kit: só o nome (regra 0) e as obras, das quais refaz a identificação. Nas obras com substituição, faz também uma segunda identificação, independente, para o item que saiu. Fase 2: recebe o kit como está no repositório, gerado pela execução 49034742369 (o código de auditoria é o SHA-256 do SHA256SUMS do kit), o `montagem.yaml` do item (e o do item que saiu, se houver), a seção do ITENS.md e cópias dos `.lean` citados (formal-papers em 91adefe). Usa a Mathlib em fc4f59e para conferir nomes, mas não julga a correspondência com o Lean e não usa a web.

As obras não estão no repositório (Lei 9.610, art. 46, III). Os SHA-256 conferem com os registrados nas rodadas anteriores:

| Obra | SHA-256 |
|---|---|
| Meyniel 1973 (PDF) | 3fa485bd…7dd06 |
| Ritt e Raudenbush 1939 (PDF) | f0d6aee0…4a719 |
| Borel 1909 (PDF) | 6369ba54…88736 |
| Weyl 1916 (PDF) | 474d27a0…1fe |
| Pillai 1940 (PDF) | 68ee0830…63c2a |
| Erdős e Kac 1940, p. 742 (PNG) | 7050e832…792ae0 |
| Gruenberg 1957 (PDF) | 240bc1c0…9a018b |

Erdős e Kac 1940, pp. 738–741 (PNG; as rodadas anteriores não registraram os SHA-256 destas quatro): 9d498432…0bae, 78de11ef…c1b6, 8cf8f8b4…e61b e 0da13c55…20b2. Os relatórios dos auditores estão copiados abaixo sem mudança de conteúdo.

