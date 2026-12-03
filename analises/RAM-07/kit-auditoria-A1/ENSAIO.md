# Ensaio da etapa 1 (03/12/2026, não vota)

Feito antes de publicar o kit, por um auditor cego: agente sem contexto (Claude Opus 5.5,
Anthropic), operado pelo autor, que recebeu só `RAM07-A1-1-PREREGISTRO-etapa1.md`, `grafo.tsv` e
o Texto 1 (com a única diferença de um resto de comando de shell, `$(cat abaixo)`, colado por
engano no começo da mensagem do ensaio; não está no kit). Execuções de no máximo ~110 s cada,
para imitar o limite de um assistente de chat. **Não é auditoria e não vota** (operada pelo
autor, mesma família de modelo).

- Implementou tudo do zero, sem ver nada do autor. Sorteio com `SystemRandom`: i = 345 e 613.
- 17 execuções de Python; cerca de 21 minutos do primeiro comando à resposta (x\* 343 s em 4
  blocos; nulo 345, 369 s; nulo 613, 358 s; o resto é escrever e conferir código).
- Real: 8.742 nós, m = 23.949; M1 a M6 iguais aos do autor. M6 diferiu só no último dígito de
  ponto flutuante (o agente deu o valor exato arredondado, −0,03915316510609723; o autor,
  float, −0,03915316510609724). Depois disso o Texto 1 passou a pedir M3, M4 e M6 em float, e o
  Texto 2 diz que diferença só no último dígito conta como igual.
- x\*: 77.918 trocas aceitas, igual ao `x_aceitas` do autor.
- Nulos 345 e 613: M1 a M6 e aceitas idênticos, com todos os dígitos, às linhas do
  `RAM07-A1-3-nulos.csv` (conferido pelo autor depois da resposta).
- Pontos que o agente achou confusos: a ordenação de x\* só está no Texto 1, não no
  pré-registro (o Texto 2 pede que se avalie isso); "todos os dígitos" em float (corrigido como
  acima); ambiente que perde arquivos entre mensagens perde o estado gravado; com uma busca de
  ciclo ingênua, sem o atalho pela ordem topológica, a cadeia pode ficar várias vezes mais lenta.

## Etapa 2 e revisão do kit (mesmo agente, depois da etapa 1)

- Etapa 2: refez o teste do zero a partir do CSV; diferença máxima para os números do autor, 0.
  Veredito do ensaio: com_ressalvas (não vota). Apontou, sem erro numérico: a A1 omite M6; as
  comparações em palavras valem contra este nulo e mudam com a deriva; M3 é confirmatória
  informada; "pelo menos 9 desvios-padrão" (M6 fica em 8,99) e "quatro vezes mais" (4,4) no
  RESULTADO. Esses textos do autor **não foram mexidos** antes das auditorias externas (ficam como
  pendência no estado do projeto); o Texto 2 passou a perguntar por eles (item 7).
- Revisão do kit: aprovou com ressalvas, nada bloqueante. Corrigido: a página do site ainda
  mostrava o Texto 1 antigo (site regenerado); tolerância de ponto flutuante no ROTEIRO; tempo
  medido no ensaio e aviso de que o ChatGPT gratuito pode só fazer parte (x\* e 1 nulo bastam).

## Depois do ensaio (03/12/2026)

Como a RAM-07 ainda tinha 0 votos, os achados do ensaio foram corrigidos antes de qualquer
auditoria externa: a A1 passou a citar M6 e o alcance das comparações; o RESULTADO ganhou uma nota
datada no topo e marcas [CORRIGIDO] (texto original mantido); a ordem da lista de x\* virou o
desvio D1 no fim do pré-registro. Os arquivos 1, 5 e 6 do kit e os Textos 1 e 2 foram refeitos;
o Texto 2 agora pede que o auditor confira as correções, em vez de procurar os erros já
corrigidos. Os números não mudaram.
