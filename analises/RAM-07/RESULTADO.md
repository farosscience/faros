# RAM-07, tentativa T1: resultado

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
**raso e largo** (metade da profundidade, quase quatro vezes a largura), cada
arquivo depende transitivamente de **metade** dos arquivos, há **cinco vezes
menos** imports redundantes no total, mas **quatro vezes mais** laços curtos
a → b → c com a → c.

## Execução e diagnósticos

- [PREREGISTRO.md](PREREGISTRO.md) v0.2 (commit `c361fc6`), código
  [metricas.py](metricas.py), [rodar.py](rodar.py), [agregar.py](agregar.py);
  workflow `ram07.yml`, rodada https://github.com/zuimleo/faros/actions/runs/46506665821
  (20 máquinas, cerca de 8 minutos). Saída: [resultados.json](resultados.json) e `partes/`.
- Cadeia até x*: 77.918 trocas aceitas em 5 × m tentativas.
- Aceitação média dos nulos: 69,3% (mínimo pré-registrado: 50%).
- Diagnóstico de mistura: deslocamento da mediana dos 50 nulos de 10 × m, em
  desvios-padrão dos 1000: M1 0,24; M2 0,15; M3 0,46; M4 0,31; M5 0,32; M6 0,22.
  Todos abaixo do limite de 0,5, então a mistura não é declarada duvidosa.
  **M3 ficou perto do limite.** Como as distâncias entre o real e os nulos são
  de dezenas de desvios-padrão, isso não afeta a resposta.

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
- A mistura em 10 × m segue sem verificação externa (RAM-11, A3); um nulo mal
  misturado ficaria mais parecido com o real, o que tornaria o teste conservador.
