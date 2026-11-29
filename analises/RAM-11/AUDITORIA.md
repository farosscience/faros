# Auditoria AU1: RAM-11, tentativa T1

- Data: 28/11/2026
- Protocolo: faros-v0.1, **cega, mas operada pelo autor** (não conta para o quórum)
- Auditor: agente sem contexto (modelo declarado: Claude Opus 5.5, Anthropic)
- Veredito: **com ressalvas**

## Fase 1 (sem ver o código do autor)

Verificação de ciclo própria, sem ordem topológica: depois de trocar as arestas, rejeita se o novo destino alcança a nova origem, por busca direta.

- Grafo real: Ω = 7; N_k = 1.647, 372, 103, 26, 6, 2, 1; R_b = 3,5551; fecho = 3.420.
- Nulo i = 0, 10 × m: 161.995 trocas aceitas; Ω = 6; N_k = 573, 141, 45, 11, 3, 1; R_b = 3,5878; fecho = 1.560; retenção 0,71%.
- Nulo i = 50, 10 × m: 161.008 aceitas; Ω = 6; N_k = 1.542, 367, 106, 32, 5, 1; R_b = 4,2679; fecho = 3.836; retenção 0,69%.
- Ambiguidades: N_k conta segmentos (contando nós, o R_b real seria 3,789; só a contagem por segmentos reproduz RAM-06); o fecho inclui a raiz.

## Fase 2

- Os nulos i = 0 e i = 50 do `resultados.json` coincidem em tudo (Ω, N_k, R_b, fecho, aceitas, retenção).
- A função `cadeia` do autor produz a mesma lista final de arestas que a implementação do auditor, para i = 0 (partindo de A e também de B) e para i = 50.
- Real, intervalos e resposta conferem.
- Pearce-Kelly e o desfazer de trocas rejeitadas estão corretos; sem desvios do pré-registro.

## Ressalvas

1. O diagnóstico A/B não mede mistura: a ordem inicial não entra na cadeia.
2. Ω real na borda superior do intervalo, dentro só por empate.
3. Grupos de sementes com Ω = 7 em 20 contra 10 nulos (Fisher p = 0,049): variação de semente.
4. R_b depende de Ω; condicionado a Ω = 7, o real fica perto da mediana.
5. O fecho real fica perto do percentil 70 dos nulos; fora da regra de decisão.

Sobre a afirmação: "Ω e R_b ficam dentro dos intervalos (resposta: não)" está confirmada; "a mistura passou no diagnóstico" é tecnicamente verdadeira, mas não prova mistura.
