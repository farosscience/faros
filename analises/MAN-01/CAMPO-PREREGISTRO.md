# MAN-01: pré-registro do protocolo de campo

Versão 0.2, 30/11/2026. Escrito antes de qualquer medida.

A versão 0.1 passou por uma revisão de desenho cega (agente sem contexto,
operado pelo autor; relatório em `AUDITORIA-campo-v0.1.md`). Todas as correções
foram aceitas. Mudanças depois deste commit entram como desvios registrados, com
data e motivo.

Base: a revisão de literatura (`REVISAO.md`) não achou α medido para as espécies
do manguezal da Baixada Santista.

## Perguntas

- **P2 (principal, só *Rhizophora mangle*).** Na mesma árvore, o α dos rizóforos
  difere do α da copa? É a comparação mais limpa: mesma árvore, mesma espécie,
  mesmo lugar.
- **P1 (principal).** O α de galhos de *R. mangle*, *Avicennia schaueriana* e
  *Laguncularia racemosa* difere do α de árvores de terra firme medidas com o
  mesmo protocolo, pela mesma equipe?

As quatro comparações (P2 e as três de P1) formam uma única família para
correção de multiplicidade.

## Definições

- **Bifurcação (nó):** ponto em que um segmento (pai) se divide em dois ou mais
  segmentos (filhos). Na copa, o pai fica do lado do tronco. No rizóforo, o pai é
  o segmento mais próximo do tronco, e os filhos seguem em direção ao solo.
- **Diâmetro:** circunferência medida com fita métrica flexível, em milímetros,
  dividida por π.
- **α do nó:** a solução α > 0 de d_pai^α = Σ d_filho^α. Se todos os filhos são
  mais finos que o pai, a solução existe e é única (a soma das razões elevadas a
  α decresce estritamente). É calculada por bissecção, começando em [0,1; 10] e
  dobrando o limite superior até haver troca de sinal, sem teto.
- **Nó sem solução:** algum filho tem diâmetro maior ou igual ao do pai. Entra na
  análise com α = +∞ (não é descartado). Empates exatos de circunferência são
  contados e relatados.

## Onde e o quê

- **Mangue:** um bosque de manguezal da Baixada Santista com as três espécies,
  acessível a pé na maré baixa.
- **Terra firme:** árvores nativas de terra firme a no máximo 10 km do bosque.
- **Antes da primeira medida,** fica commitado em `CAMPO-LOCAL.md`: coordenadas
  do bosque e da área de terra firme; ponto de origem e direção de cada transecto
  (paralelo à margem no mangue); número da rodada drand cuja semente sorteia as
  escolhas abaixo.
- **Espécies de terra firme:** num primeiro passe, sem medir nós, contam-se os
  indivíduos de cada espécie nativa nos primeiros 50 m do transecto de terra firme
  que tenham pelo menos 3 nós elegíveis. As 3 espécies com mais indivíduos são as
  escolhidas (empate: sorteio). A contagem e a escolha são registradas antes da
  primeira medida de terra firme.

## Amostragem

- **Pontos:** a cada 10 m ao longo do transecto. Em cada ponto, mede-se a árvore
  viva mais próxima, dentro de 5 m, que seja da espécie-alvo e elegível. Se não
  houver, ou se a árvore já foi medida, o ponto é pulado e anotado. O transecto
  avança até completar a meta ou até 1 km (o que vier primeiro).
- **Árvore elegível:** pelo menos 3 nós elegíveis. Em *R. mangle*, pelo menos 3
  na copa **e** 3 nos rizóforos.
- **Meta:** 15 árvores de cada espécie de mangue e 15 de terra firme (5 por
  espécie). Em *R. mangle*, copa e rizóforos das mesmas 15 árvores.
- **Nós elegíveis:** todos os segmentos do nó têm pelo menos 2 cm de diâmetro,
  ficam até 2,0 m de altura (alcance de pé, sem subir e sem escada), estão vivos
  e inteiros, sem quebra, cancro ou poda. Nós com 3 ou mais filhos entram.
  Nós em que segmentos se fundem (anastomose) são excluídos.
- **Quais nós, na copa:** os até 8 nós elegíveis mais próximos do tronco em
  ordem topológica (primeiro os nós do tronco, depois os dos galhos que saem
  dele, nível a nível; dentro do nível, do mais baixo para o mais alto).
- **Quais nós, no rizóforo:** os rizóforos que saem do tronco são numerados no
  sentido horário a partir do norte; um é sorteado (semente do `CAMPO-LOCAL.md`).
  Medem-se até 8 nós elegíveis em ordem topológica a partir do tronco. Se o
  sorteado tiver menos de 3, sorteia-se outro. Segmentos enterrados não são
  medidos; um nó com filho enterrado é excluído.
- **Exclusões:** decididas e anotadas em campo, antes de qualquer cálculo de α.
  Relata-se, por grupo, quantos nós foram rejeitados por cada critério.
- **Parada:** o tamanho da amostra é fixo. Não há análise de α antes de a coleta
  terminar.

## Como medir

1. Medir cada segmento a 1,0 diâmetro de distância da junção (permitido de 0,5 a
   2,0 diâmetros). A distância usada é anotada e aparece na foto.
2. Se não houver ponto regular nessa faixa, o nó é excluído e o motivo, anotado.
3. Fotografar cada nó com a fita no lugar e um cartão com o código do nó.
4. **Medidores:** os dois membros da dupla alternam árvores (ímpar, par) em todos
   os grupos, de modo que cada um mede metade de cada grupo.
5. **Repetição:** em 1 de cada 5 árvores (a 5ª, a 10ª e a 15ª de cada grupo), a
   segunda pessoa mede de novo todos os nós, sem ver os valores da primeira.
6. **Controle de qualidade:** depois da primeira árvore repetida, calcula-se o
   ICC das circunferências entre medidores (não o α). Se o ICC for menor que 0,95,
   a técnica é revista e as medidas daquela árvore são refeitas, antes de
   continuar.

Planilha (uma linha por segmento): data, hora, local, grupo (espécie e copa ou
rizóforo), árvore, nó, ordem topológica, segmento (pai, f1, f2…), circunferência
em mm, distância de medida em diâmetros, quem mediu, repetição (sim/não), foto,
observação. Coordenadas de cada árvore.

## Análise

- **α por árvore:** mediana dos α dos seus nós, contando os sem solução como +∞.
  Se metade ou mais dos nós de uma árvore não tem solução, o α da árvore é +∞.
- **α do grupo:** mediana dos α por árvore.
- **Intervalos:** bootstrap BCa de árvores (10.000 reamostragens), estratificado
  por espécie na terra firme. Diferenças entre grupos: reamostra-se cada grupo
  separadamente; em P2, reamostram-se as árvores com o par (copa, rizóforo).
- **Decisão "difere":** se o IC de 98,75% da diferença exclui 0 (Bonferroni para
  4 comparações).
- **Decisão "não difere em mais de 0,3":** se o IC de 97,5% da diferença fica
  inteiro entre −0,3 e +0,3 (equivalência por dois testes unilaterais, com a
  mesma correção). Margem de 0,3: cerca de metade da largura da faixa de 1,8 a
  2,3 citada por Eloy (2011) para muitas espécies.
- **Senão:** "inconclusivo". Nunca "é igual".
- **Poder (declarado antes):** uma simulação grosseira da revisão de desenho
  (α de 2,5; desvio de 0,2 entre árvores e 0,5 entre nós; erro de fita de 3 mm)
  sugere diferença mínima detectável de cerca de 0,5 e chance de cerca de 7% de
  declarar equivalência quando a diferença verdadeira é 0. **Portanto, um
  resultado "inconclusivo" é o mais provável se a diferença for pequena.** Antes
  de ir a campo, `poder.py` roda essa simulação com os parâmetros deste
  documento e checa a cobertura dos IC BCa. Se a cobertura de 98,75% ficar abaixo
  de 95%, troca-se BCa por teste de permutação, com registro de desvio.
- **Sensibilidade:** (a) excluindo os nós sem solução; (b) só nós com 2 filhos.
- **Erro de medida:** com as repetições, estimam-se o ICC e o desvio do erro de
  circunferência. Por simulação (somando esse erro aos diâmetros, 1.000 vezes),
  relata-se quanto o α de cada grupo varia só por erro de medida.
- **Secundário, sem teste:** α pela posição topológica do nó; proporção de nós
  sem solução por grupo, com IC.

Todo o código vai para `analises/MAN-01/` e é recomputado por auditoria no
protocolo Faros antes de qualquer afirmação subir de nível.

## Segurança e permissões

- Antes de ir: confirmar com a UNIFESP e com o órgão responsável pela área se é
  APP ou unidade de conservação, e se a medida não destrutiva exige autorização
  (por exemplo, SISBIO em unidade de conservação federal).
- Não ir a campo com previsão de tempestade ou raios, ou se a maré baixa do dia
  não deixar pelo menos 2 horas de trabalho. Retorno até 1 hora antes da preamar,
  pela tábua de marés registrada.
- Sempre em dupla. Uma pessoa em terra sabe o local e o horário de retorno.
  Celular carregado.
- Botas, luvas (cortes de ostra), kit de primeiros socorros, vacina antitetânica
  em dia. Lavar as mãos antes de comer: o estuário pode ter contaminação.
- Ninguém sobe em árvores nem usa escada.

## Limites conhecidos de antemão

- Só se medem nós baixos (até 2,0 m) e grossos (≥ 2 cm). O α da copa alta e dos
  galhos finos fica de fora, e a comparação vale só nessa faixa. O corte de 2 cm
  pode selecionar nós de forma diferente em rizóforos finos.
- As espécies de terra firme diferem das de mangue em tudo, não só no ambiente.
  Uma diferença em P1 não isola o efeito da lama ou da maré.
- Um único bosque: o resultado vale para ele.
- Quem mede conhece a hipótese. A distância fixa, a foto e a decisão de exclusão
  antes do cálculo reduzem, sem eliminar, esse viés.
- Fita mede circunferência; segmentos achatados superestimam o diâmetro efetivo.
- Com 15 árvores por grupo, só diferenças de cerca de 0,5 ou mais devem ser
  detectáveis.
