# RAM-01: a tese do Treegraph já responde a pergunta para Wytham?

Feito em 07/12/2026 (~21h05–21h35), depois da etapa 0 (`ETAPA0.md`). **Sem α, sem pré-registro,
sem mudar o estado da entrada.** Só leitura de literatura.

**Fonte:** W. Yang, tese de doutorado, UCL, 2024, acesso aberto,
https://discovery.ucl.ac.uk/id/eprint/10204226 (PDF de 59.964.428 bytes, SHA-256
`a4ba646464bc4d495a0bd81267ebc7c96252f60331c7101ffff516fc19fc4f27`, 241 páginas). Lida no
GitHub Actions, porque o contêiner da conversa não alcança o UCL Discovery:
`.github/workflows/ram01-tese.yml` + `analises/RAM-01/tese/tabelas.py` (pdftotext -layout do
capítulo 5 e OCR das páginas das tabelas). Execução 47950408353 (job 147086727073), verde; a
47950294817 falhou com HTTP 520 do UCL e o script passou a repetir o download. O PDF não vai para
o repositório. Os logs expiram em ~90 dias: os números estão copiados abaixo.

Paginação abaixo: número impresso na página da tese; a página do PDF é a impressa + 30. O script imprimiu as páginas do PDF 55–191 (a detecção do início do capítulo 5 errou), o que trouxe junto a tabela 2.2.

## 1. O que a tese mede, e como (seções 5.2.1 e 5.2.2, pp. 134–136)

- **Modelo de árvore:** Treegraph (o método da autora). Raios e comprimentos de cada segmento
  vêm da reconstrução do Treegraph; a tese não descreve, nessas seções, uma janela de medição do
  diâmetro além do próprio ajuste do Treegraph.
- **Razão de áreas** (eq. 5.22), em cada bifurcação: Σᵢ r_filhoᵢ² / r_pai². Valor 1 = preservação
  de área, isto é, a regra de Leonardo com α = 2 **fixado**. α não é estimado.
- **Expoente do raio do WBE** (eq. 5.16–5.19, seguindo Bentley et al. 2013): para cada par
  filho–pai, β = r_filho/r_pai, n = N_filhos/N_pai e a = −ln β / ln n; previsão do WBE a = 1/2.
  Também b (comprimento) e θ (taxa metabólica estimada).
- **Recorte:** só bifurcações cujo galho pai tem diâmetro > 10 cm (filhos podem ter menos), para
  evitar erros de segmentação (seção 4.4.4). No total, **56.296 bifurcações** nas 603 árvores dos
  três locais (p. 136; a tese diz "furcation nodes" ali e "branch segments" em outros lugares, e uma furcação pode ter mais de dois filhos). **O número de nós por grupo local-espécie não é dado.**
- **Resumo por grupo:** o texto (p. 135) descreve só o resumo por árvore ("median value across
  all nodes within a tree, with 95% confidence interval (CI) provided"). Como o grupo
  local-espécie é agregado não é dito; as legendas ("Branch-level") e as figuras 5.8 e 5.10
  ("Data represent branch segments") sugerem nós agrupados (inferência). **A tese não
  diz como o intervalo é calculado** (nada de bootstrap nem de reamostragem por árvore no texto
  lido); RMSE e RMSE% contra a previsão (eq. 5.23–5.24).
- **Árvores de Wytham na tese (tabela 2.2, p. 36):** 554 árvores em 1 ha: *Acer
  pseudoplatanus* 360, *Fraxinus excelsior* 50, *Corylus avellana* 34, *Quercus robur* 24,
  *Crataegus monogyna* 17 (a tabela 2.2 escreve "Crateriphytum m."; a tabela 5.2 diz *Crataegus
  monogyna*), *Acer campestre* 2 (DAP médio 7,60 ± 0,71 cm), Unknown 67. Contagens de árvores,
  não de bifurcações com pai > 10 cm. O capítulo 3 fala em 559 árvores no mesmo 1 ha.

## 2. Valores de Wytham (WW)

**Tabela 5.3** (p. 153): razão de áreas mediana, pai > 10 cm.

| Grupo | Espécie | Mediana | "IC 95%" | RMSE | RMSE % |
|---|---|---:|---|---:|---:|
| WW-F. e. | *Fraxinus excelsior* | 1,27 | 0,38–3,13 | 0,79 | 78 |
| WW-Q. r. | *Quercus robur* | 1,26 | 0,26–4,13 | 1,09 | 109 |
| WW-C. a. | *Corylus avellana* | 1,25 | 0,23–3,16 | 0,95 | 94 |
| WW-Unknown | sem espécie | 1,16 | 0,19–3,56 | 0,84 | 84 |
| WW-A. p. | *Acer pseudoplatanus* | 1,16 | 0,29–3,07 | 0,83 | 82 |
| WW-C. m. | *Crataegus monogyna* | 1,14 | 0,13–3,97 | 1,31 | 130 |
| WW-A. c. | *Acer campestre* | 0,76 | 0,14–3,11 | 1,14 | 114 |

**Tabela 5.2** (p. 147): expoentes por par filho–pai, pai > 10 cm (só as colunas de a e θ; b
está no log).

| Grupo | a mediana | a "IC 95%" | a RMSE (%) | b mediana | θ mediana | θ "IC 95%" |
|---|---:|---|---:|---:|---:|---|
| WW-A. c. | 1,13 | [−0,71; 1,94] | 0,95 (189) | 0,44 | 0,20 | [−0,77; 0,6] |
| WW-A. p. | 0,44 | [−0,12; 1,68] | 0,48 (96) | 0,15 | 0,55 | [−0,71; 2,0] |
| WW-C. a. | 0,44 | [−0,09; 1,71] | 0,49 (98) | 0,05 | 0,61 | [−0,74; 2,07] |
| WW-C. m. | 0,46 | [−0,2; 1,62] | 0,51 (102) | 0,10 | 0,57 | [−0,66; 2,21] |
| WW-F. e. | 0,39 | [−0,12; 1,61] | 0,44 (88) | 0,14 | 0,64 | [−0,69; 2,11] |
| WW-Q. r. | 0,41 | [−0,17; 1,61] | 0,46 (91) | 0,15 | 0,65 | [−0,61; 2,09] |
| WW-Unknown | 0,46 | [−0,17; 1,76] | 0,54 (107) | 0,21 | 0,45 | [−0,71; 1,94] |

**Leitura da autora** (seção 5.3.3, pp. 150–151): medianas da razão de áreas perto de 1 e
intervalos de a que não excluem 1/2 = "apoio estatístico" à preservação de área por espécie;
"twelve groups have medians > 1" (pela própria tabela 5.3 são 11 acima de 1, 5 abaixo e
CAX-T. b. M. igual a 1,00); Wytham com dispersão maior que os outros locais; intervalos
largos indicam que redes reais se afastam do ideal.

**Observação nossa (não está na tese, não verificada):** os "IC 95%" de Wytham vão de ~0,1–0,4 a
~3–4 na razão de áreas e de ~−0,2 a ~1,7 em a. Essa largura é a esperada para o intervalo
central de 95% dos valores dos nós, não para o intervalo de confiança de uma mediana com
milhares de nós. Dois indícios no próprio texto: o RMSE (eq. 5.23, sobre os valores
observados) é ~0,8–1,3, da ordem da largura dos intervalos; e WW-A. c., com só 2 árvores, tem a
mediano 1,13 e intervalo [−0,71; 1,94], o que não sai de medianas por árvore. Se for isso, "não excluem 1/2" quer dizer que 1/2 cabe na distribuição dos nós,
não que a mediana é compatível com 1/2. Não dá para decidir sem o código ou os dados da autora.

## 3. Comparação com a pergunta da RAM-01

Pergunta (entries/RAM-01.yaml): *qual é o expoente α da regra de Leonardo, por espécie, em
Wytham, com a janela de medição do diâmetro e o tratamento das bifurcações sem solução fixados
antes de olhar os dados?* Critério: protocolo pré-registrado, α mediano por espécie com IC por
bootstrap sobre árvores, recomputação V2.

**Resposta: em parte, e pequena.** A tese responde uma pergunta vizinha: *a razão de áreas com
α = 2 fica perto de 1 por espécie em Wytham, nos galhos com pai > 10 cm, medidos pelo
Treegraph?* (medianas 1,14–1,27 nas cinco espécies com mais árvores; 0,76 no bordo-campestre, com 2 árvores; n de nós por espécie não publicado).
O que falta para responder a RAM-01:

1. **α não é estimado.** A razão de áreas testa α = 2 fixo; ela não dá α. Num nó em que todos
   os filhos são mais finos que o pai, f(α) = Σ(r_filho/r_pai)^α decresce com α; então razão > 1
   em α = 2 quer dizer que o α do nó é **maior que 2** (ex.: dois filhos com 0,8 do raio do pai
   dão razão 1,28 e α ≈ 3,1). Num nó com um filho mais grosso que o pai, a razão passa de 1 e
   nenhum α resolve. Medianas de 1,14–1,27 dizem, portanto, que mais da metade dos nós de cada
   espécie tem α > 2 ou não tem solução: indício independente (outro algoritmo, pai > 10 cm)
   contra a A2 da RAM-01 (α ≈ 2) e no mesmo sentido da AU1 (α de 2,5 a 4). O valor de α não se
   tira da mediana das razões (conversão não feita). [Corrigido depois do auditor cego: a
   primeira versão dizia "α < 2", com o sentido invertido.] O
   expoente a do WBE é por par filho–pai e mistura assimetria; 1/a só seria α num ramo simétrico.
2. **n por espécie ausente:** só o total (56.296 bifurcações nos 17 grupos e três locais).
3. **Intervalo sem método descrito** e, pela largura, provavelmente a dispersão dos nós (ver a
   observação acima), não IC por bootstrap sobre árvores. As bifurcações da mesma árvore não são
   independentes; a tese não trata isso no texto lido.
4. **Protocolo de medida diferente do que a pergunta fixa:** sem janela de medição declarada
   (o raio é o do ajuste do Treegraph); tratamento das bifurcações em que um filho sai mais
   grosso que o pai não declarado como regra, mas eles entram na conta: a tese diz que há
   "negative values in node-level exponents" (p. 135; com β > 1, a = −ln β / ln n é negativo) e
   os limites inferiores de a na tabela 5.2 são negativos.
5. **Domínio:** só pai > 10 cm; a RAM-01 não restringe o diâmetro (fica para o protocolo).
6. **Método sem validação em Wytham:** o Treegraph foi validado em 8 árvores de rua de Milton
   Keynes (RMSE de diâmetro 2,99 cm; ver ETAPA0.md, seção 2). Mesma nuvem e mesma questão de
   validade que a etapa 0 levantou.
7. **Grupos fracos:** WW-A. c. tem 2 árvores com DAP médio 7,6 cm (há nós, porque a tabela dá
   valores, mas provavelmente poucos); *C. monogyna* tem 17 árvores com DAP médio 9,97 cm (também
   provavelmente poucos nós com pai > 10 cm); WW-Unknown não é espécie.
8. **Conjunto de árvores:** 554 em 1 ha (tese; 559 no cap. 3) contra 835 em 1,4 ha (trees_summary.csv); as
   contagens por espécie também diferem (ex.: bordo-sicômoro 360 contra 541). Pareamento não
   feito.

## 4. Proposta

**Não propor "respondida pela literatura".** Diferente da A2 da RAM-10 (onde a forma escrita da
pergunta já estava respondida), aqui a tese não estima α, não dá n por espécie nem um intervalo
com método conhecido. A entrada continua **aberta**; nada foi mudado nela.

Proposta, para quando o Leo decidir (não feita aqui; precisa de auditor cego antes):

- Acrescentar a tese como **fonte** da RAM-01 (e da RAM-02), com a citação e a nota "testa
  α = 2 pela razão de áreas, pai > 10 cm, Treegraph; não estima α; n por espécie e método do
  intervalo não publicados; medianas > 1 indicam α > 2 na maioria dos nós, contra a A2".
- Se a RAM-01/02 for ao pré-registro: (i) a comparação com a tabela 5.3 vira **uma previsão
  declarada** no domínio pai > 10 cm (razão de áreas mediana por espécie, com o método do
  Faros), e não um resultado novo; (ii) a contribuição própria fica no que a tese não cobre:
  α estimado, IC por bootstrap sobre árvores, n por espécie, sensibilidade à janela (RAM-02).
- Pesa a favor de **não** seguir agora: no domínio > 10 cm a tese já cobre o teste de α = 2, e o
  ganho do Faros ali é pequeno (ressalva (v) da etapa 0). Decisão do Leo.

## 5. Auditor cego

Agente sem contexto (não sabia quem fez nem como), com o log do job 147086727073, o repositório
e a web. Não conseguiu baixar o PDF (403 no proxy): SHA-256, tamanho e páginas conferidos só
contra o log. **Veredito: aprovado com ressalvas, uma bloqueante (corrigida).**

Conferiu sem erro numérico: as 7 linhas WW das tabelas 5.2 e 5.3 em todas as colunas citadas
(o OCR bate com o pdftotext), a tabela 2.2 (2/360/34/17/50/24/67 = 554; DAP 7,60 ± 0,71 cm;
"Crateriphytum m.", e a tabela 4.1 da tese usa *Crataegus monogyna*), 56.296 nós e o recorte
(p. 136), 603 = 554 + 4 + 45, as equações 5.16–5.19, 5.22–5.24, as páginas e as duas execuções
(47950408353 verde no commit 5d5e523; 47950294817 com HTTP 520 no c99f3e3). Não achou na tese
método do intervalo nem n por grupo. Concordou com "em parte, e pequena" e com não propor
"respondida pela literatura".

Ressalvas, todas aplicadas acima: (1, bloqueante) o item 1 invertia o sentido: razão > 1 em
α = 2 implica α > 2, não α < 2; (2) "indefinido" estava errado, e a tese mostra que os nós com
filho mais grosso entram (expoentes negativos); (3) "mediana sobre os nós" do grupo é inferência,
o texto só descreve o resumo por árvore; (4) dois indícios a mais para a observação sobre os
intervalos (RMSE e WW-A. c.); (5) "nenhum nó" em WW-A. c. contradiz a tabela, e "n razoável"
contradiz o n não publicado; (6) a autora diz 12 grupos > 1, a tabela mostra 11; (7) "furcation
nodes"/"branch segments" e as 559 árvores do cap. 3; (8) a página do PDF prometida e não dada.
Não conferido por ninguém: figuras 5.9 e 5.10, código e dados da autora.

## 6. Decisão (07/12/2026, ~21h45)

- A tese entrou como **fonte** de `entries/RAM-01.yaml` e `entries/RAM-02.yaml`, com nota datada do
  que cobre e do que não cobre (seção 4). Estado das entradas e nível das afirmações sem mudança.
- **RAM-01/02 sem pré-registro por ora** (decisão do autor): nos galhos com pai > 10 cm a tese já
  cobre o teste de α = 2, e o ganho do Faros ali seria pequeno. Retomar só com um critério que
  acrescente algo ao que a tese faz, por exemplo galhos finos (pai < 10 cm) ou α estimado com
  validação do método de medida (a regra da etapa 0 ou referência externa).
- Auditor cego da nota (07/12/2026): aprovado com ressalvas, duas bloqueantes, corrigidas: (B1) "mais da
  metade dos nós" era apresentado como fato; a agregação do grupo é inferência, e com n par a mediana só
  garante "pelo menos metade"; (B2) na RAM-02 a nota de estado dizia que a tese responde em parte, mas
  ela não varia a janela: virou "fonte de contexto". Aplicadas também: conjunto de árvores diferente
  (554 contra 835) na lista do que não cobre, e "conferida pela extração do PDF no Actions". Números
  conferidos contra o log do job 147086727073 (ainda disponível); estado e níveis sem mudança.
