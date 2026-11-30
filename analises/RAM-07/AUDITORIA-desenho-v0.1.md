# Revisão de desenho do pré-registro RAM-07 v0.1

- Data: 30/11/2026. Agente sem contexto (Claude Opus 5.5, Anthropic), operado pelo autor; leu só o pré-registro.
- Veredito: executável, sem falha crítica; corrigir 1 a 5 antes de rodar.

1. (Importante) Sem tempo máximo nem regra para jobs que falham; N final em aberto.
2. (Importante) Nulos partindo do real não são trocáveis com ele; o p por postos pode ficar subestimado por um fator de cerca de 2 (Besag–Clifford).
3. (Importante) N = 400 deixa o primeiro limiar de Holm na beira: um único nulo empatado ou além já faz falhar; M1 e M2 são inteiros pequenos e empatam fácil.
4. (Importante) M3 não é cega: o fecho a partir de uma raiz já era conhecido.
5. (Importante) Sem critério de validade da cadeia (aceitação mínima, diagnóstico de mistura).
6. (Menor) Custo: M3 e M4 só são viáveis com bitsets.
7. (Menor) Definições: representação dependia de RAM-11; triplas de M5; variância zero em M6.
8. (Menor) Com mistura fraca, "não" é pouco informativo.

Todos incorporados na v0.2: tempo máximo de 24 h e reexecução de sementes;
esquema paralelo de Besag–Clifford; N = 1000; M3 declarada informada; aceitação
mínima e diagnóstico de mistura com consequência fixada; bitsets; definições.
