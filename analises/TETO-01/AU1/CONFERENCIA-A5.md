# Conferência AU1 → A5 (transição do PROTOCOLO, afirmações provadas em Lean)

> **Superada em 01/12/2026 (revisão geral).** A cláusula de transição que esta conferência servia foi revogada: o texto da A5 foi escrito depois da AU1 e a partir dela, e uma leitura assim não pode votar na afirmação que ajudou a redigir. A AU1 não vota na A5. O arquivo fica como registro.

- **Data:** 01/12/2026.
- **Quem conferiu:** agente sem contexto prévio (Claude Opus 5.5, Anthropic; proveniência declarada), acionado pelo agente que separou a A5. Não sabia quem fez a separação nem a auditoria. É uma auditoria interna, não um voto.
- **O que conferiu:** se a descrição que a AU1 deu na etapa 1 (`etapa1_resposta.txt`), enunciado por enunciado, de `forma_geral_Δ_faixa` e `forma_geral_Δ` bate com o texto da A5 em `entries/TETO-01.yaml`, contra o arquivo `analises/TETO-01/lean/Faros/Teto01.lean` (commit 3c05c7a; mesmo SHA-256 do arquivo do kit, 815d4ab7…).
- **Resultado:** bate. A etapa 1 registra explicitamente: μ só `[SFinite μ]` (sem exigir probabilidade), independência como medida produto, faixa fixa `[nΔ, nΔ+Δ)` alinhada em 0, acerto por `⌊(v+e)/Δ⌋ = ⌊v/Δ⌋`, resultado `∫⁻ ofReal(max(0, 1 − |e|/Δ)) dμ` em ENNReal. As ressalvas da AU1 tratam de partes que ficaram fora da A5 (caso gaussiano, forma espectral, passagem para variáveis aleatórias e para E real, massa 1, comentários do .lean).
- **Limite declarado:** o texto da A5 foi escrito depois da AU1. A correspondência foi checada contra o Lean, não só contra a auditoria.
