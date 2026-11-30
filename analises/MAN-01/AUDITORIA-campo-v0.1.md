# Revisão de desenho do protocolo de campo MAN-01 v0.1

- Data: 30/11/2026
- Auditor: agente sem contexto (Claude Opus 5.5, Anthropic), operado pelo autor
- Recebeu: só `CAMPO-PREREGISTRO.md` v0.1
- Forma: F1; momento: M1 (antes de qualquer medida)
- Veredito: aprovável com correções

Achados (resumo fiel):

**Críticos**

1. Nós sem solução excluídos do α: na prática são α = +∞; excluí-los puxa α para baixo, de forma diferente entre grupos (só o erro de fita de 3 mm levou a mediana simulada de 2,57 para 2,41).
2. Sem poder: com 15 contra 15 árvores e IC de 98,3%, meia-largura do IC em torno de 0,3 a 0,45; chance de "difere" de 0,34 (Δ = 0,3), 0,77 (Δ = 0,5), 0,99 (Δ = 0,8); com Δ = 0, chance de declarar "não difere em mais de 0,3" de só 0,07. A margem de 0,3 não era justificada.

**Importantes**

3. Bissecção em [0,1; 10] pode não conter a raiz (ex.: razões 0,99 e 0,8).
4. Graus de liberdade abertos: espécies de terra firme, origem e direção do transecto, árvore repetida para dois pontos, distância máxima, elegibilidade da copa e do rizóforo em *R. mangle*.
5. "Mais baixo, subindo" não serve para rizóforos; qual rizóforo medir; anastomoses; segmentos enterrados.
6. Ponto de medida subjetivo; quem mede conhece a hipótese; medidores não balanceados entre grupos.
7. Bootstrap percentil da mediana com n = 15 cobre mal; terra firme sem estratificar por espécie.
8. Multiplicidade sem P2; IC da equivalência indefinido.

**Menores**

9. Erro de medida sem ICC nem critério de aceitação.
10. Corte de 2 cm seleciona nós de forma diferente em rizóforos.
11. Empates de circunferência com resolução de 1 mm.
12. Segurança: falta critério de não ir a campo, horário-limite de retorno pela maré, comunicação, primeiros socorros, contaminação; 2,5 m pode exigir escada.
13. Faixa de Eloy não verificada pelo auditor (fora do escopo; a citação foi conferida na auditoria da revisão de literatura).

Todos os itens foram incorporados na versão 0.2. O item 2 foi tratado declarando
o poder antes da coleta e tornando P2 (dentro da árvore) a comparação principal;
o tamanho da amostra foi mantido.
