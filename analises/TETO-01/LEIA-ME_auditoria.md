# Projeto Celsius — mapa para auditoria

Este arquivo liga cada teste ao seu pré-registro e às evidências. Montado em 30/11/2026.

## 1. Teste retrospectivo do Teorema 2 (falha de agregação)
- **Fontes usadas:** modelos ECMWF (ecmwf_ifs025), GFS (gfs_seamless) e ICON (icon_seamless),
  via Open-Meteo Previous Runs (previsão da véspera). Resultado real: faixa vencedora da Polymarket.
- **Pré-registro:** `Pre-registro_Teorema2_2026-10-22.pdf`, **última seção**, intitulada
  "TESTE RETROSPECTIVO DO TEOREMA 2 (Open-Meteo × Polymarket, mar–out/2026)", com a frase
  "Registrado em 22/10/2026, antes de calcular qualquer erro ou σ_sys com estes dados".
  Ela descreve as fontes acima, as cidades e os períodos, as exclusões, a métrica, o critério
  de classificação e as previsões (ordem por Spearman; contraste < 0,3).
  Carimbo de data: e-mail de 22/10/2026, 18h13, com a planilha `relis_mortal_planilha…` anexada;
  o PDF desta pasta foi exportado dessa planilha (metadado de criação: 22/10/2026, 18h10).
  O e-mail não é público; o PDF publicado não é o anexo em si.
- **Atenção:** a parte de cima do mesmo PDF é outro pré-registro: o da **coleta prospectiva**
  (Weather.com + Google + Meteoblue), que ainda não começou. Não confundir os dois.
- **Resultados:** aba `Resultados_retrospectivo` de `celsius_resultados_retrospectivos_2026-10.xlsx` (extraída da planilha original v13)
  (23/10/2026) e `reexecucao/resultados_retrospectivo.json` (reprodução de 26/10/2026, regerada no GitHub Actions em 30/11/2026).

## 2. Teste retrospectivo do Teorema 1 (teto de discretização)
- **Mesmos dados** do teste acima (`reexecucao/dados_retrospectivo.csv`). O e-mail do pré-registro do Teorema 1 saiu em 23/10/2026 às 12h21 (horário de Brasília) e declara no próprio texto: "no teste do Teorema 2 (22–23/10) foram calculados o viés e o RMSE de cada cidade com estes mesmos dados. Nenhuma taxa de acerto de faixa foi calculada." Ou seja, os parâmetros de P* (viés e desvio do erro por cidade) já eram conhecidos quando H1–H4 foram escritas; as taxas de acerto, segundo o autor, não. Até o PDF do e-mail entrar, isso não é verificável a partir do repositório.
- **Pré-registro:** enviado por e-mail em 23/10/2026, antes da análise.
  **ESTE ARQUIVO AINDA NÃO ESTÁ NA PASTA.** Falta exportar esse e-mail como PDF, com o
  cabeçalho mostrando data, hora, remetente e destinatário, e salvar aqui como
  `Pre-registro_Teorema1_2026-10-23.pdf`.
- **Resultados:** aba `Resultados_T1` da planilha v13 (datada de 23/10/2026; inclui H1–H4,
  as tabelas e as convenções de arredondamento e de janela) e a chave `teorema1_resumo`
  em `resultados_retrospectivo.json`.

## 3. Reprodução independente
- `retrospectivo_T1_T2.py` baixa tudo de novo e refaz os dois testes. Rodado em 26/10/2026
  num computador diferente do da análise original: mesmas classificações nas 9 cidades,
  nos dois teoremas.
- Diferenças mínimas na reprodução: o Open-Meteo revisou valores arquivados de 6 dias de
  Madrid, e um dia a mais de São Paulo (19/10) entrou na conta. As hipóteses e os critérios
  estão no cabeçalho do script e nas funções `analyse()` e `main()`.

## 4. Pontos fracos conhecidos (declarados)
- Os números de σ_sys do pré-registro do T2 são aproximados (ERA5, calculados em outra
  conversa e não verificados); as razões esperadas foram corrigidas em 22/10, antes do teste.
- No T1, os resultados de H3 dependem de convenções (arredondamento x,5 para cima; janela
  de correção incluindo t−30). Madrid bate o teto em qualquer convenção; São Paulo e Tóquio
  ficam na borda.
- A originalidade da matemática de base foi descartada em 23/11/2026 (ver `FICHA.md`, beco sem saída B1 da entrada).

## 5. SHA-256 dos arquivos (30/11/2026)
```
2a4ba62f6fb642e8c0952140019288988a69ae5cc6ba59650ec6b71224c7db75  Pre-registro_Teorema2_2026-10-22.pdf
3cb61f1f0858003fd7b7df056e9938871f7bb88ce4e154ab6f2a92856671c0e5  reexecucao/dados_retrospectivo.csv
fd86125d995c6df10d935cf37778bd9e1e2dd128895053a7cd352d2c6fb2bc7e  relis_mortal_planilha_v13_T2.xlsx (original completo, guardado pelo autor fora do repositório)
17bc52fd81fa7987891fe3d932c1ad548a7001f35e36f0d4bc6b8847d3605ed4  celsius_resultados_retrospectivos_2026-10.xlsx (publicado; só as abas de resultados)
c20aed779d1fa41daf46720a701c49a074b73f58d051eba1258b5c233c6586a4  resultados_retrospectivo.json (versão de 26/10/2026, fora do repositório)
f327bb18c702dd3a4d886e162fd2546e02d5df5fed1725e51bb054f36211ea87  reexecucao/resultados_retrospectivo.json (regerado no Actions em 30/11/2026; só o campo gerado_em muda)
8a4a7991a38a81587e621be8e2a9afb69dae07c84ddc9bf9c1d53cc4fe0d1344  retrospectivo_T1_T2.py
2f3c28c601e4ab5907fdedbeea895f2a8c05fb28bb8674d0f0b7c336b8bc420b  teto_discretizacao_atualizado_v3.docx (fica com o autor, fora do repositório)
```
