# RAM-07, tentativa T1: resultado

> **Nota de 03/12/2026 (antes de qualquer auditoria externa; 0 votos).** Um ensaio cego do kit de
> auditoria (agente sem contexto, operado pelo autor, não vota) refez o teste a partir dos nulos
> sem achar erro numérico, mas apontou três problemas de texto, corrigidos aqui sem apagar o
> original (trechos marcados [CORRIGIDO]): (1) "pelo menos 9 desvios-padrão" arredondava para cima:
> M6 fica a 8,99; (2) "quatro vezes mais" laços arredondava para baixo o valor 4,4 (1.175/266), e
> as razões em palavras valem contra este nulo em 5 × m e mudam com a deriva; (3) a afirmação A1
> (entries/RAM-07.yaml) não citava M6, que também passa: a assortatividade do Mathlib é cerca de
> duas vezes mais negativa que a mediana dos nulos. Além disso, a lista de arestas de x\* é
> ordenada antes de servir de partida para cada nulo (`sorted(x)` em `rodar.py`), detalhe que
> estava só no código; agora está registrado como desvio no fim do PREREGISTRO.md. Nada disso
> muda os números nem a resposta.

**Resposta pelo critério pré-registrado: sim.** As 6 métricas da lista caem
fora da distribuição de 1000 nulos e passam na correção de Holm (todas com o
menor p possível, 2/1001 ≈ 0,002: nenhum nulo empatou com o real ou passou dele).
Afirmação em V0 até as auditorias externas.

| Métrica | Mathlib | Mediana dos nulos | Faixa de 95% dos nulos | Mathlib está |
| --- | --- | --- | --- | --- |
| M1, profundidade | 179 | 565,5 | 485 a 651 | abaixo |
| M2, largura máxima | 193 | 50 | 41 a 66 | acima |
| M3, dependências transitivas médias | 1.072,9 | 2.174,9 | 2.108 a 2.243 | abaixo |
| M4, fração de imports redundantes | 0,080 | 0,404 | 0,394 a 0,413 | abaixo |
| M5, laços para a frente | 1.175 | 266 | 225 a 305 | acima |
| M6, assortatividade | −0,039 | −0,020 | −0,024 a −0,016 | abaixo |

Em palavras: comparado a grafos aleatórios com os mesmos graus, o Mathlib é
**raso e largo** (cerca de um terço da profundidade, quase quatro vezes a
largura), cada arquivo depende transitivamente de cerca de **metade** dos
arquivos que dependeria nos nulos (1.073 contra 2.175, de 8.742), há **cinco
vezes menos** imports redundantes no total, mas **quatro vezes mais** [CORRIGIDO em 03/12/2026: 4,4 vezes, 1.175 contra 266] laços
curtos a → b → c com a → c. [CORRIGIDO em 03/12/2026: faltava M6. As arestas ligam
mais do que nos nulos arquivos que importam muito a arquivos pouco importados, e o inverso:
a assortatividade, −0,039 (correlação fraca em valor absoluto, mas fora de todos os nulos), é cerca de duas vezes mais negativa que a mediana dos nulos,
−0,019. Todas essas comparações valem contra este nulo, em 5 × m tentativas; com mais
trocas (os 50 nulos de 10 × m, abaixo) as razões mudam um pouco.] Isso é afirmação em V0: ainda sem recomputação
externa dos nulos.

## Execução e diagnósticos

- [PREREGISTRO.md](PREREGISTRO.md) v0.2 (commit `c361fc6`), código
  [metricas.py](metricas.py), [rodar.py](rodar.py), [agregar.py](agregar.py);
  workflow `ram07.yml`, rodada https://github.com/farosscience/faros/actions/runs/46506665821
  (20 máquinas, cerca de 8 minutos). Saída: [resultados.json](resultados.json) e `partes/`.
- Cadeia até x*: 77.918 trocas aceitas em 5 × m tentativas.
- Aceitação média dos nulos: 69,3% (mínimo pré-registrado: 50%).
- Diagnóstico de mistura: deslocamento da mediana dos 50 nulos de 10 × m, em
  desvios-padrão dos 1000: M1 0,24; M2 0,15; M3 0,46; M4 0,31; M5 0,32; M6 0,22.
  Todos abaixo do limite de 0,5, então a mistura não é declarada duvidosa.
  **M3 ficou perto do limite.** Os 50 nulos de 10 × m deslocam as seis medianas
  na mesma direção (todas para baixo), o que indica deriva; em M1, M3, M4 e M6 o
  deslocamento vai na direção do valor real. Como o real fica a pelo menos 9
  desvios-padrão dos nulos (M1 9,3; M2 21,9; M3 32; M4 69; M5 45; M6 9,0) [CORRIGIDO em 03/12/2026: a quase 9 ou mais; M6 fica a 8,99, arredondado acima para 9,0], isso
  não muda a resposta. (Corrigido na revisão geral de 01/12/2026: o texto
  anterior falava em "dezenas" de desvios-padrão para todas.)

## Antes de rodar (transparência)

Dois testes de funcionamento, sem olhar valores: (1) as métricas do grafo real
foram calculadas uma vez só para medir tempo (0,5 s); os valores não foram
exibidos; (2) uma cadeia curta (semente 999, 2.000 tentativas, fora das sementes
do protocolo) mediu velocidade e aceitação; as métricas foram calculadas e não
exibidas. As métricas também foram conferidas à mão num grafo de 4 nós.

## Auditoria

Agente sem contexto (Claude Opus 5.5), operado pelo autor, leu só o
pré-registro e o grafo, implementou do zero e obteve os 6 valores reais
idênticos (M3 = 1072,902082; M4 = 0,079711, 1.909 arestas; M6 = −0,039153).
Notou que M2 muda muito com a outra leitura de "nível" (1.577 se contado a
partir das fontes); a leitura usada é a escrita no pré-registro. Os nulos ainda
não foram recomputados por ninguém de fora.

## Ressalvas e hipóteses (não verificadas)

- O nulo é um parâmetro de comparação fraco: grafos aleatórios com esses graus
  formam cadeias longas. "Passar" diz que o Mathlib difere deste nulo, não por
  quê.
- **Hipótese:** a fração baixa de imports redundantes (M4) pode vir de
  ferramentas e convenções do Mathlib para limpar imports. Não foi verificado.
- **Hipótese:** o excesso de laços curtos (M5) junto com poucos redundantes no
  total sugere que a redundância que existe é local (atalhos de um passo), não de
  longo alcance. Não foi testado.
- A mistura em 10 × m segue sem verificação externa (RAM-11, A3). O diagnóstico
  acima sugere que mais mistura aproxima os nulos do real em 4 das 6 métricas, ou
  seja, o teste **não** é necessariamente conservador. O que sustenta o p é o
  esquema de Besag–Clifford do pré-registro (cadeias que partem do mesmo x*),
  válido mesmo sem mistura completa; o tamanho do efeito depende da mistura.
- M3 é a métrica "confirmatória informada" do pré-registro (escolhida já
  sabendo de RAM-06/RAM-11) e deve ser lida com esse peso menor.
- `n_le` e `n_ge` em resultados.json são contagens sem o +1 do pré-registro; o
  p já inclui o +1.
