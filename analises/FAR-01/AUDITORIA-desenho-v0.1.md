# Revisão de desenho do pré-registro FAR-01 v0.1

- Data: 29/11/2026
- Auditor: agente sem contexto (Claude Opus 5.5, Anthropic), operado pelo autor
- Recebeu: só `PREREGISTRO.md` v0.1, sem acesso ao resto do repositório
- Forma: F1; momento: M1 (antes de qualquer extração)
- Veredito: aprovável com correções

Resumo dos achados (relatório integral guardado na conversa de trabalho do autor;
abaixo, reprodução fiel dos itens):

**Críticos**

1. O autor podia ser classificador: só um dos dois principais precisava não ser o
   autor, e o autor conhece a origem dos achados.
2. A correspondência achado → auditoria ficava num arquivo do repositório,
   acessível a classificadores-agentes.
3. O extrator não é cego, não estava definido quem ele é, e a granularidade dos
   achados era livre.
4. Parada opcional: "a pergunta segue aberta" permitia testar de novo com mais
   dados.

**Importantes**

5. Permutação não estratificada por pergunta; ponderação por achado favorece
   relatórios longos; auditorias sem achado não tratadas.
6. Regra de desempate entre tipos inoperável; faltava ordem de precedência.
7. Gravidade exigia contexto que o classificador cego não tem.
8. T7 misturava "outro" com "indeterminado"; faltava desempate de gravidade.
9. Kappa sem limiar nem consequência; bootstrap deveria ser por auditoria.
10. Teste de cegueira com acaso mal definido e sem consequência.
11. IC de Wilson ignora agrupamento; comparações múltiplas.
12. Codificação da forma sem regra para casos mistos; F4 heterogênea no teste.

**Menores**

13. Poder baixo não declarado.
14. Exemplos tirados de achados reais funcionavam como gabarito.
15. Revisões de desenho do próprio FAR-01 contam como auditoria?
16. Registrar hash do commit e rodada drand.
17. Achado rejeitado pelo autor continua contando?

Todos os itens foram incorporados na versão 0.2.
