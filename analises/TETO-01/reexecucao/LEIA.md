# TETO-01: reexecução do script retrospectivo

Em 30/11/2026, `retrospectivo_T1_T2.py` foi rodado de novo nas máquinas do GitHub
(workflow `teto01.yml`, run 46543387779), baixando outra vez os dados públicos do
Open-Meteo e da Polymarket.

- `dados_retrospectivo.csv`: **idêntico byte a byte** ao arquivo gerado pelo autor em
  26/10/2026 (SHA-256 começando por `3cb61f1f0858003f`; 1.770 linhas de dados).
- `resultados_retrospectivo.json`: idêntico ao do autor em todos os campos, exceto
  `gerado_em`.
- Saída: H1 7 de 9 compatíveis; Spearman acerto × P* = 0,967; Singapura e Kuala Lumpur
  com R² negativo (IC da razão acima de 1); Spearman σ_sys × razão = −0,967; tetos
  batidos em Tóquio, São Paulo e Madrid; curtose de Madrid 6,76.

Isto mostra que o resultado é reprodutível com os dados públicos e o mesmo código.
**Não é auditoria independente:** é o mesmo programa. A verificação independente (outra
implementação, a partir do pré-registro) continua pendente.
