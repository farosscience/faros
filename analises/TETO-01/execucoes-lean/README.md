# Trechos arquivados dos logs do Lean da TETO-01

Os logs do GitHub Actions expiram (90 dias, por padrão). Esta pasta guarda, de cada execução citada como evidência, o cabeçalho (commit, conclusão, passos) e as linhas que importam: o commit verificado, as versões do Lean e da Mathlib, os `#print axioms` e a conferência `esperado/n/ok`. O resto do log foi omitido. Os trechos foram extraídos com `gh run view <id> --log` em 07/12/2026.

| Execução | Commit | Uso |
|---|---|---|
| [47906672986](47906672986.txt) (#14) | `d4ada26` (main) | compilação no commit do `enunciado_formal` da A5 desde 07/12/2026 |
| [46549155094](46549155094.txt) | `3c05c7a` (fora da main desde a reescrita de 01/12/2026) | compilação do `enunciado_formal` da A5 até 07/12/2026 [SUPERADO] |
| [46792659095](46792659095.txt) | `8300dd2` (main) | primeira execução na main reescrita, com a mesma árvore `analises/TETO-01/lean` |

Nas três, `Teto01.lean` é o mesmo blob (`1231ee27`) e o resultado é `esperado=13 n=13 ok=13`.
