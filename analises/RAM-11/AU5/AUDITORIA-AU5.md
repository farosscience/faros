# RAM-11, auditoria AU5 (externa, por amostra)

- Data: 30/11/2026
- Auditor: Pedro Lenhaioli (amigo do autor; nome publicado com autorização), na própria conta Claude
- Modelo: Claude Opus 5.5 (modo "Médio", visível na tela do auditor)
- Conversa: https://claude.ai/share/8f49bf63-2e17-4547-adff-71405aea6855 (os anexos ficam ocultos no link)
- Pacote: o mesmo de AU3 e AU4 (versão de 29/11 dos arquivos RAM11-1 a RAM11-5, antes das correções de redação pedidas pela AU4)
- Arquivos do auditor: [auditoria.py](auditoria.py), [resultados.json](resultados.json), [recalc.py](recalc.py), recebidos em 30/11. O autor rodou `recalc.py` sobre `nulos_T1.csv` e reproduziu todos os números da etapa 2.
- Veredito: **com_ressalvas** (conta como confirma pela regra do PROTOCOLO)

## Etapa 1 (sem ver o resultado do autor)

- SHA-256 do grafo confere; 8.742 nós, 23.949 arestas, acíclico.
- Real: Ω = 7; N_k = [1647, 372, 103, 26, 6, 2, 1]; R_b = 3,5551; fecho = 3.420 (com a raiz).
- Sorteio com SystemRandom: i = 28, 73, 15.
- Verificação de ciclo por busca direta, implementada do zero.

| i | 5 × m: Ω, R_b, fecho, aceitas | 10 × m: Ω, R_b, fecho, aceitas |
| --- | --- | --- |
| 15 | 7; 3,214821476749378; 2.428; 78.024 | 7; 3,504665152249366; 3.814; 161.703 |
| 28 | 7; 3,7334797385639327; 5.140; 77.937 | 7; 3,3774694197882402; 2.983; 161.093 |
| 73 | 7; 3,5479107283012543; 3.814; 77.463 | 7; 3,6942623985365146; 5.002; 159.858 |

O autor conferiu estes 24 valores contra `nulos_T1.csv`: todos idênticos.

O auditor também achou, sozinho, que a ordem topológica inicial não afeta a
cadeia (o beco sem saída B1, já registrado pela AU1).

## Etapa 2 (comparação)

- 24 de 24 valores idênticos ao CSV, com todos os dígitos.
- Recalculou a decisão: Ω em [5, 7], R_b em [3,1381; 4,4973]; real dentro dos dois; resposta "não". A decisão também é "não" em 5 × m.
- Conferiu os números secundários da T1 (fecho, aceitação, R_b condicionado a Ω, Fisher, KS A/B).

## Achados

1. **Manchete da T2 forte demais** ("10 × m são suficientes"). Já corrigida depois da AU4; o auditor recebeu a versão anterior. Achado repetido de forma independente.
2. **Cruzamento das medianas não é evidência forte de convergência.** Mostra que as cadeias saíram dos extremos; com fecho de 350 a 5.002, o cruzamento é compatível com ruído. O R_b na partida de S3A e S3B não é relatado. Aceito; redação corrigida.
3. **"Auditoria cega" operada pelo autor não é independente.** Já declarado ("não conta para o quórum"); o rótulo foi mantido por ser o termo do protocolo.
4. **Ω quase garantido pelo desenho.** O real fica no máximo dos nulos e entra só por empate com o limite. Aceito; levado ao resumo da T1.
5. **A T2 não pôde ser verificada:** os arquivos `parte_*.json` não estavam no pacote. Por isso esta auditoria (e as AU3 e AU4, que receberam o mesmo pacote) não conta como recomputação da afirmação A3.
6. **Nulo não demonstrado uniforme sobre todos os DAGs com esses graus.** A cadeia converge para a uniforme sobre a componente alcançável a partir do grafo original; não se provou que as trocas conectam todos os DAGs. Aceito como ressalva.
7. **Evidência nova a favor da mistura:** entre 5 × m e 10 × m da mesma cadeia, a correlação entre as 100 cadeias é quase nula (R_b −0,03; fecho 0,11; Ω 0,09). O autor recomputou: −0,026; 0,110; 0,085.

## Reexecução pelo autor (30/11/2026)

O autor rodou o `auditoria.py` do auditor (`python3 auditoria.py grafo.tsv 28 73 15`)
num ambiente separado. O `resultados.json` gerado é idêntico ao do auditor em
todos os campos numéricos; só diferem os tempos de execução e o campo
`sorteio_fonte` ("informado na linha de comando"). O código do auditor
reproduz as próprias cadeias.
