# TUR-01: literatura (09/12/2026)

Ideia (claude/faros-ideias.md, seção TUR-01, 03/12/2026): fogo, fumaça e vórtices. Primeiro passo, **só leitura, sem medir nada**: o que se sabe sobre a transição de laminar a turbulento em plumas de fumaça e em redemoinhos de fogo (inclui o *blue whirl*) e sobre o jato do ósculo das esponjas-do-mar; se alguma das três portas (JHTDB, modelos 2D no Actions, vídeo de celular) tem um recorte pequeno ainda aberto; e se a escolha do método pesaria mais que a precisão da amostra (regra de 07/12/2026).

Revisão feita por um agente (Claude Opus 5.5) em 09/12/2026, com tempo máximo de 60 minutos para a sessão toda (13h19–14h19, horário de Brasília). **Nenhum dado foi baixado, nada foi medido nem simulado.** A TUR-01 não tem entrada em entries/ (é ideia, não pergunta aberta); este arquivo não muda nenhuma entrada.

## Como ler este arquivo

Cada fonte tem uma marca de como foi lida:

- **[lida, resumo]**: página aberta nesta sessão pela ferramenta de leitura, que devolve um resumo feito por outro modelo, não o texto integral. Em geral foi a página do resumo (abstract) ou a página do artigo em acesso aberto; o PDF integral não foi lido por ninguém.
- **[trecho]**: só um trecho devolvido pelo buscador (página não aberta).
- **[segunda mão]**: citada por outra fonte ou conhecida sem ter sido aberta nesta sessão.

Com 60 minutos para três assuntos, a busca foi curta (~20 consultas). Onde este arquivo diz "não achado", a confiança é baixa a média.

## Resposta curta

1. **Plumas de fumaça.** A transição laminar → turbulento de uma pluma de fonte localizada é estudada desde os anos 1960 (estabilidade linear, experimentos com fio aquecido e jatos com empuxo, simulação direta). Dois pontos: (a) a literatura clássica (Wakitani 1980) acha os modos helicoidais instáveis e o axissimétrico estável; trabalhos posteriores (Chakravarthy et al. 2015) acham que, perto da fonte, os dois tipos podem ser instáveis, e a transição completa é tridimensional [corrigido pela auditoria]; (b) **a altura da transição é sensível a perturbações externas** (correntes de ar, oscilações da fonte), o que fez trabalhos recentes usarem montagens fechadas e controladas. Num recipiente fechado e controlado, a sequência de bifurcações até o caos já foi mapeada por simulação (Lopez e Marques 2013). Não achei recorte pequeno aberto que caiba nos recursos do Faros.
2. **Redemoinhos de fogo e blue whirl.** O redemoinho de fogo (fire whirl) de laboratório é turbulento; o blue whirl (Xiao, Gollner e Oran 2016) é laminar, pequeno e quase sem fuligem. A passagem de um a outro é associada à quebra de vórtice (vortex breakdown), com uma razão entre circulação e empuxo (R) como critério proposto (Hariharan et al. 2020). O mecanismo é descrito pelos próprios autores como "consistente com", não demonstrado. É uma frente aberta, mas **exige laboratório de combustão** (combustível líquido em chamas, PIV, termometria); está fora dos recursos do Faros e, na avaliação de quem escreve (não há regra escrita do Faros sobre isso), não é algo para fazer em casa [precisado pela auditoria].
3. **Jato do ósculo das esponjas.** Há medidas de velocidade do jato e da área do ósculo (vários trabalhos do grupo de Riisgård e Larsen; Leys et al. 2011 in situ). O fluxo **dentro** da esponja é laminar (número de Reynolds muito baixo nos canais), e um trabalho observou com corante que a altura do jato cresce com a área do ósculo. **Não achei nenhum trabalho que meça onde o jato do ósculo deixa de ser liso** (confiança baixa a média: busca curta do autor e mais 5 buscas do auditor, que só acharam medidas de velocidade). É o recorte mais aberto dos três, mas medir exige esponjas vivas em aquário ou canal, com corante e câmera; não há dado público pronto para isso.
4. **Portas.** JHTDB: não tem pluma, jato nem redemoinho de fogo (só tem uma camada-limite em transição, que é outro escoamento) → não serve para esta pergunta (outras bases públicas não foram procuradas a fundo). Modelos 2D no Actions: a transição completa de uma pluma redonda é tridimensional; um modelo 2D ou axissimétrico mede o modelo, não a pluma → o método pesa mais que a amostra; uma replicação curta da primeira bifurcação de Lopez e Marques seria possível, mas é replicação, não pergunta nova. Vídeo de celular: como a altura da transição depende das perturbações do ambiente, o vídeo mediria a sala, não a pluma; sem uma regra de validação fixada antes, o método decide o resultado.
5. **Conclusão (seção 6):** para plumas e fire whirls, **beco sem saída** com os recursos do Faros (o que é controlável já está mapeado; o que está aberto pede laboratório). Para o jato do ósculo, **pergunta possível só como uma nova ideia separada**, que começaria por uma revisão de literatura própria (hidrodinâmica de esponjas e jatos em corrente cruzada a baixo Reynolds) e precisaria de esponjas vivas; não há recorte que se meça hoje com o que o Faros tem.

## 1. Plumas de fumaça: transição de laminar a turbulento

### Lopez e Marques 2013, *Instability of plumes driven by localized heating*, J. Fluid Mech. 736, 616–640 — [lida, resumo] (resumo da APS DFD 2012, de Marques, Lopez e Do, e página da Cambridge) e [trecho]; os números de Ra abaixo vêm do resumo de 2012, não foram vistos no artigo da JFM

- Simulação de uma fonte de calor localizada no fundo de um cilindro fechado com paredes a temperatura fixa. Os autores escolheram essa montagem porque, segundo eles, experimentos relataram que a transição é sensível a perturbações externas.
- Sequência descrita (resumo da APS DFD 2012): pluma estacionária e axissimétrica; bifurcação de Hopf supercrítica em Ra ≈ 3,8 × 10⁷ para uma pluma axissimétrica "pulsante" (anel de vórtice emitido periodicamente); instabilidade tridimensional por volta de Ra ≈ 5,4 × 10⁷; caos acima de Ra ≈ 10⁸, por quebra de toro. Esses números valem para aquela montagem fechada (razão de aspecto e condições de parede deles), não para uma pluma livre.
- Continuação com estratificação estável (Lopez e Marques, APS DFD 2014 e International Symposium on Stratified Flows) [trecho]: no subespaço axissimétrico a primeira instabilidade é a pulsante; para Grashof menor, aparece espontaneamente uma pluma com rotação (swirling plume).

### Ward 2022, *Unifying laminar and turbulent dynamics of plumes*, tese, Universidade de Leeds (White Rose eTheses 32244) — [lida, resumo]

- Pluma pura de fonte pontual em ambiente sem estratificação; equações com um só parâmetro adimensional (Prandtl); simulação direta mais análise de escala.
- Acha a "altura até a instabilidade" z\* para Pr = 1; a região de transição tem extensão não nula (origem virtual diferente de z\*). Para Pr entre 0,1 e 2,0, z\* cresce de forma sublinear com Pr, com fórmula ajustada (a fórmula não está no resumo; não lida).
- Com estratificação linear, a altura máxima de subida é não monotônica no número de Reynolds, com máximo perto de Re ≈ 1500.
- Mostra que uma unificação laminar–turbulenta da pluma ainda era objeto de tese em 2022: a pergunta geral não está fechada, mas é trabalho de simulação direta pesada (fora do Actions; ver seção 4).

### Chakravarthy, Lesshafft e Huerre 2015, *Local linear stability of laminar axisymmetric plumes*, J. Fluid Mech. — [trecho]

- O trecho devolvido resume a literatura anterior: perturbações axissimétricas (m = 0) estáveis e helicoidais instáveis na pluma redonda (Wakitani 1980, análise espacial com Pr = 0,7 e 2), como nos jatos sem empuxo (Batchelor e Gill 1962). O próprio trabalho acha que, perto da fonte, modos axissimétricos e helicoidais podem ser instáveis (sentido temporal) numa faixa grande de parâmetros. Autoria e ano tirados do endereço do PDF (LadHyX, "chakravarthy-2015"); não conferidos na página.

### Mollendorf e Gebhart 1973, J. Fluid Mech. 61, 367 (estabilidade de jato redondo laminar com e sem empuxo, e pluma pontual) — [trecho]

- Empuxo térmico desestabiliza o jato; o comprimento laminar com transição natural foi medido. Na comparação com experimentos, a transição não ocorreu num valor bem definido da razão de amplitudes: outro sinal de que a altura da transição depende do nível de perturbação, não só dos parâmetros da pluma.

### Forstrom e Sparrow 1967 (pluma acima de fio horizontal aquecido) — [trecho]

- Medidas de temperatura laminar só foram possíveis com um recinto isolante; a pluma laminar oscilava devagar; surtos turbulentos apareciam mais alto e com mais aquecimento. Mesmo recado: sem isolar o ambiente, não há pluma laminar limpa para medir.

### Teoria clássica da pluma turbulenta — [segunda mão] e [trecho]

- Morton, Taylor e Turner 1956 (modelo de entranhamento) e Batchelor 1954: [segunda mão]. Hunt e van den Bremer 2011, *Classical plume theory: 1937–2010 and beyond*, IMA J. Appl. Math. 76, 424–448: [trecho] (revisão; trata da pluma turbulenta, não da transição).
- Para fonte pontual laminar, as soluções de semelhança de Fujii 1963 e Gebhart et al. (livro de 1988): [segunda mão] (citados nas listas de referências achadas).

### Material de divulgação e didático — [trecho], não usado como evidência

- Relatórios de disciplina de visualização de escoamentos (Universidade do Colorado, flowvis.org) e o modelo de exemplo do COMSOL (incenso, transição a 40–50 cm na simulação deles, com flutuações aleatórias impostas na fonte para "parecer real"). Confirmam que a pluma de incenso é demonstração clássica e que a transição depende das perturbações impostas. Não são literatura revisada.

## 2. Redemoinhos de fogo e blue whirl

### Xiao, Gollner e Oran 2016, *From fire whirls to blue whirls and combustion with reduced pollution*, PNAS 113(34), 9457–9462, doi 10.1073/pnas.1605860113 — [lida, resumo] (texto em acesso aberto no PMC5003231, por resumo)

- Montagem: bandeja de aço de 40 cm com água, dois meios-cilindros de quartzo (30 cm de diâmetro, 60 cm de altura) deslocados para deixar fendas de entrada tangencial de ar; n-heptano na água, alimentado a ~1,1 mL/min.
- Sequência: fogo em poça (~25 cm) → fire whirl amarelo (> 60 cm) → blue whirl (~4–8 cm). Os autores dizem que poça e fire whirl são turbulentos e que o blue whirl não mostra sinal visível nem sonoro de turbulência.
- Mecanismo proposto como analogia qualitativa: fire whirl parecido com o modo espiral da quebra de vórtice; a base do blue whirl, com o modo de bolha. Os próprios autores tratam isso como ponto de partida, não como explicação demonstrada. Perguntas abertas que eles citam: por que não tinha sido visto antes, o que controla a formação, uso para energia, escala maior.
- (A data de 4/8/2016 da ideia é a da publicação online; volume de 23/8/2016, segundo o eScholarship.)

### Tohidi, Gollner e Xiao 2018, *Fire Whirls*, Annu. Rev. Fluid Mech. 50, 187–213, doi 10.1146/annurev-fluid-122316-045209 — [trecho]

- Revisão do campo. Pelos trechos (página da revista e comunicados da UMD): formação dominada por vento e geometria; o mecanismo que faz a altura da chama e a taxa de queima crescerem ainda é debatido; as condições de formação na natureza não estão bem entendidas. Não aberta no texto integral.

### Hariharan, Hu, Gollner e Oran 2020, *Effects of circulation and buoyancy on the transition from a fire whirl to a blue whirl*, Phys. Rev. Fluids 5, 103201, doi 10.1103/PhysRevFluids.5.103201 — [lida, resumo] (página do eScholarship)

- Fire whirl: turbulento, cilíndrico, amarelo (com fuligem). Blue whirl: laminar, azul, cone invertido.
- Define circulação adimensional Γf e taxa de liberação de calor adimensional Qf a partir da largura e da altura da chama, e a razão R = Γf/Qf (análoga ao número de swirl). Fire whirl: R < 1 (domina o empuxo); blue whirl: R > 1 (domina a circulação). Os autores dizem que isso é "consistente" com a quebra de vórtice fazer parte da transição; apresentam R como base para prever quando o blue whirl se forma.
- (Uma página do grupo de Berkeley diz "Physics of Fluids"; o eScholarship e o DOI dizem Physical Review Fluids. Vale o DOI.)

### Hariharan et al. 2019, *The blue whirl: Boundary layer effects, temperature and OH\* measurements*, Combust. Flame 203, 352–361 — [trecho]; Hariharan et al. 2019, *Thermal structure of the blue whirl*, Proc. Combust. Inst. 37, 4285–4293 — [trecho]; Hu et al. 2019, *Conditions for formation of the blue whirl*, Combust. Flame — [trecho]

- Pelos trechos: o blue whirl também se forma sobre placa metálica plana (não precisa de água); a camada-limite radial na base importa; boa parte da combustão ocorre no anel azul brilhante; pico de temperatura perto de 2000 K (tese de mestrado de Hariharan, UMD). A tese de doutorado (2020) descreve uma estrutura de chama tripla ancorada no anel.

### Chung, Zhang, Kaplan e Oran 2020, Science Advances (12/08/2020); arXiv:1909.12347 — [trecho] (comunicados da UMD, da NSF e da Texas A&M; página ar5iv)

- Simulação tridimensional: o blue whirl seria composto por uma chama de difusão e chamas pré-misturadas rica e pobre, que se encontram numa chama tripla (o anel azul); a estrutura emerge da quebra de vórtice (modo de bolha no centro). Título exato e números de página não conferidos.

### Coenen, Kolb, Sánchez e Williams, *Observed dependence of characteristics of liquid-pool fires on swirl magnitude*, arXiv:2202.06567 — [lida, resumo]

- Doze aletas verticais em volta de poças de heptano e etanol, nove ângulos. Swirl moderado suprime a instabilidade de pulsação (puffing) e dá um fire whirl alto e estável, mais alto com mais swirl; mais swirl → quebra de vórtice com zona de recirculação em bolha (exceto na maior poça de heptano); no swirl mais alto, a chama de borda se descola e forma um blue whirl, que muitas vezes vagueia sobre o líquido. Data e revista não conferidas (a página aberta não as mostrou).

### Hartl e Smits 2016, *Scaling of a small scale burner fire whirl*, Combust. Flame 163, 202–208 — [trecho]

- Fire whirl de queimador medido com PIV estéreo: a altura adimensional do redemoinho depende só da circulação adimensional (independente da taxa de liberação de calor, no trecho de uma conferência dos mesmos autores).

### O que fica aberto, pelas próprias fontes

- O mecanismo da transição fire whirl → blue whirl (quebra de vórtice "consistente", não demonstrada); se dá para formar o blue whirl direto, sem passar pelo fire whirl (pergunta dita por Chung no comunicado de 2020); blue whirl em outras escalas. Todas são perguntas de laboratório de combustão ou de simulação reativa tridimensional.

## 3. Jato do ósculo das esponjas-do-mar

### Goldstein, Riisgård e Larsen 2019, *Exhalant jet speed of single-osculum explants of the demosponge Halichondria panicea and basic properties of the sponge-pump*, J. Exp. Mar. Biol. Ecol. 511, 82–90, doi 10.1016/j.jembe.2018.11.009 (volume, páginas e DOI pela auditoria) — [trecho] (resumo nas páginas da DTU e da SDU e destaques na ScienceDirect)

- 27 explantes de um só ósculo (volume 14 a 1977 mm³): área do ósculo (OSA), velocidade do jato (U0) e taxa de filtração (F = OSA × U0). U0 cresce com a área do ósculo como lei de potência de expoente 0,45, o mesmo expoente que aparece nos dados da literatura de outras esponjas leuconoides, com máximos de U0 = 6 a 8 cm/s; os destaques dizem que o tamanho do módulo tende a um limite [precisado pela auditoria]. Contração reduz área e velocidade.
- **Divergência a revisar** (achada pela auditoria): Morganti et al. 2021 (Front. Mar. Sci. 8:583188), in situ com 20 espécies, acham U0 *decrescendo* com a área do ósculo, o oposto dos explantes. [segunda mão para o autor; aberto pelo auditor]
- Um trecho no ResearchGate (atribuição à página desse artigo; texto completo não disponível lá) diz que os números de Reynolds calculados ficam abaixo do valor crítico e que o fluxo é considerado laminar em todo o sistema aquífero. [trecho; não conferido no artigo]

### Kumala, Riisgård e Canfield 2017, *Osculum dynamics and filtration activity in small single-osculum explants of the demosponge Halichondria panicea*, Mar. Ecol. Prog. Ser. 572, 117–128, doi 10.3354/meps12155 — [trecho]

- Explantes pequenos (~18 mm³): sem bombeamento com o ósculo fechado; velocidade do jato constante, v = 2,3 ± 0,13 cm/s (IC 95%). Num trecho do texto: com corante, observaram que a altura do jato aumenta com a área do ósculo. Não diz (no trecho) onde o jato deixa de ser liso.

### Kealy et al. 2019, *Hydrodynamic characteristics of aquiferous modules in the demosponge Halichondria panicea*, Mar. Biol. Res. 15 — [trecho]

- Compara explantes de um ósculo e módulos de esponjas com vários ósculos (módulo identificado pelo ósculo por onde sai o corante); taxa de filtração linear no volume.

### Leys, Yahel, Reidenbach, Tunnicliffe, Shavit e Reiswig 2011, *The sponge pump: the role of current induced flow in the design of the sponge body plan*, PLoS ONE 6, e27787 — [lida, resumo] (PMC3236749, primeiros ~100 mil de ~136 mil caracteres, por resumo)

- Esponja de vidro *Aphrocallistes vastus*, recife a 150 m, in situ e em canal. A velocidade de saída no ósculo se correlaciona com a corrente ambiente (r > 0,75).
- Ósculo médio no recife ~7 cm (n = 600); em tanque, 4–5 cm. Velocidades de saída in situ: 0,7 ± 0,8 cm/s num ósculo grande, 8,7 ± 6,6 cm/s num ósculo virado para a corrente, 2,8 ± 1,4 cm/s num levantamento de nove esponjas.
- O artigo **não** dá número de Reynolds do ósculo nem diz se o jato é laminar ou turbulento (só diz que os Reynolds dos canais internos são muito menores que 1).

### Asadzadeh et al. 2020, *Hydrodynamics of sponge pumps and evolution of the sponge body plan*, eLife 9, e61012 — [trecho]

- Modelo da bomba da esponja (câmaras de coanócitos, resistência dos canais de 2 a 50 Pa em leuconoides). Trata do fluxo interno, não do jato.

### Falcucci et al. 2021, Nature (*Euplectella aspergillum*, doi 10.1038/s41586-021-04381-7), e a resposta de Leys et al. 2022, Nature — [trecho]

- Simulação do escoamento externo em volta do esqueleto da esponja-de-vênus com Re do ósculo de 5 a 5000 (definido com a velocidade da corrente ambiente e o diâmetro do ósculo, segundo a Physics/APS); a resposta de Leys et al. diz que modelos de fluxo pela esponja têm de considerar o tecido. Mostra que o escoamento no ósculo de uma esponja em corrente é tratado como problema de corrente cruzada, não de jato livre.

### Conta de ordem de grandeza (minha, não de fonte; não conferida por segundo leitor antes da auditoria)

- Re = U·d/ν com ν entre 1,0 e 1,3 × 10⁻⁶ m²/s (a 150 m a água é fria, ν ≈ 1,3–1,4 × 10⁻⁶):
  - explante de *Halichondria* com U0 ≈ 2–8 cm/s e diâmetro de ósculo de 1–2 mm → Re ≈ 15–160. O diâmetro não foi lido em fonte (inferido da barra de 0,5 mm da figura de Kumala et al. e da faixa de volumes); estimativa fraca: nos explantes de ~18 mm³ o diâmetro e o Re provavelmente são menores;
  - esponja de vidro (Leys et al. 2011), ósculo de ~7 cm e 0,7–3 cm/s → Re ≈ 400–2100 conforme ν; o 0,7 cm/s é de um ósculo de 9,6 cm (Re ≈ 520–670); o ósculo de 6,4 cm virado para a corrente, a 8,7 cm/s, dá Re ≈ 4000–5600 [corrigido pela auditoria; a 1ª versão dava 400–1500 e "mais ainda"].
- Ou seja: jatos de Reynolds baixo a alto, conforme a esponja; os maiores já na faixa em que se esperaria jato turbulento. Que essa seja a faixa em que jatos redondos livres ganham instabilidade e comprimento laminar finito é conhecimento geral, sem fonte lida aqui. A corrente ambiente pesa: Leys et al. 2011 acham a saída correlacionada com a corrente, mas dizem que não há correlação quando a corrente fica abaixo de 5 cm/s (achado do auditor), o que favorece um recorte em água parada ou com corrente fraca [precisado pela auditoria; a 1ª versão dizia, sem fonte, que a corrente costuma ser mais forte e turbulenta que o jato].

### Literatura que faltou ler — [segunda mão]

- Vogel 1977 (PNAS, fluxo induzido pela corrente em esponjas vivas), Reiswig 1975 (canais e ósculos), Ludeman, Reidenbach e Leys 2017 (J. Exp. Biol. 220, 995–1007, custo de filtração e resposta à corrente), Riisgård e Larsen 2022 (revisão da bomba da esponja). Citados nas fontes acima; não abertos. Abertos só pelo auditor, sem medir onde o jato deixa de ser liso: Morganti et al. 2021 (frente de corante in situ), Goldstein et al. 2024, Mar. Biol. 171:216 (*Urna* sp., perfil parabólico por partículas), McMurray et al. 2014, Aquat. Biol. 23:1–13 (velocidade no ósculo). Literatura de jato em corrente cruzada a baixo Reynolds: não buscada.

## 4. As três portas

Para cada porta: existe um recorte pequeno ainda aberto? A escolha do método pesaria mais que a precisão da amostra (regra de 07/12/2026)?

### 4.1 Johns Hopkins Turbulence Database (JHTDB) — [lida, resumo] (página inicial, 08/12/2026, cópia guardada da ferramenta) e [trecho] (páginas dos conjuntos)

- Conjuntos listados: turbulência isotrópica (várias resoluções, até 32.768³), MHD, canal (Reτ 1000 e 5200), turbulência homogênea movida a empuxo, camada-limite em transição (DNS de Lee e Zaki: transição *bypass* sobre placa plana com bordo elíptico), camada-limite atmosférica estável (LES), parques eólicos (LES), turbulência estratificada com rotação. Dados sob ODC-By (atribuição).
- **Não há pluma, jato redondo, redemoinho de fogo nem escoamento reativo.** O único conjunto "em transição" é uma camada-limite junto à parede, transição por perturbações de corrente livre: outro mecanismo e um dos casos mais estudados (Zaki 2013 e seguintes).
- Outras bases públicas de escoamentos não foram procuradas a fundo; uma busca rápida do auditor também não achou conjunto público de pluma em transição (confiança baixa nos dois sentidos).
- Recorte aberto pequeno para a TUR-01: **não**. Usar a JHTDB trocaria a pergunta por outra (transição em camada-limite ou estatística de turbulência desenvolvida), já muito explorada.
- Método contra amostra: a JHTDB resolve a parte "método da simulação" (é DNS bem documentada), mas a pergunta da TUR-01 não está nos dados. Porta fechada para esta ideia.

### 4.2 Turbulência 2D ou modelos simplificados no GitHub Actions — avaliação própria, com base na seção 1

- A transição completa de uma pluma redonda é tridimensional (seção 1); na montagem fechada de Lopez e Marques a primeira bifurcação é axissimétrica, mas a seguinte já é tridimensional. Um modelo 2D plano descreve uma pluma plana (outro objeto), e a turbulência 2D tem dinâmica própria (cascata inversa de energia) [segunda mão: conhecimento geral, não lido nesta sessão]. Avaliação própria, não fato de fonte: um modelo axissimétrico alcançaria no máximo a primeira bifurcação daquela montagem [precisado pela auditoria].
- O que um modelo pequeno no Actions mediria: o resultado do modelo (resolução, domínio, condição de contorno, perturbação imposta), não a natureza. **A escolha do método pesa mais que a precisão da amostra** (não há amostra: há uma simulação por escolha de parâmetros). A versão bem controlada (cilindro fechado) já foi mapeada por Lopez e Marques 2013 com códigos espectrais; a versão livre com unificação laminar–turbulenta, por Ward 2022 com DNS. Refazer isso no Actions seria uma replicação de menor resolução, e a comparação com eles dependeria do código escolhido.
- Recorte aberto pequeno: **não achado**. Um recorte possível seria "reproduzir o Ra da primeira bifurcação de Lopez e Marques 2013 num código aberto"; isso é replicação numérica, não pergunta nova, e o custo de uma simulação axissimétrica resolvida até Ra ~ 10⁷–10⁸ no Actions não foi estimado.

### 4.3 Vídeo de celular de uma pluma de fumaça — avaliação própria, com base na seção 1

- A literatura diz que a altura da transição é sensível a perturbações externas (Lopez e Marques 2013; Forstrom e Sparrow 1967; Mollendorf e Gebhart 1973). Numa sala comum, a altura em que a fumaça de incenso deixa de ser lisa é decidida pelas correntes de ar, pela respiração de quem filma, pela variação da brasa e pela distância de paredes; cada vídeo é uma realização desse ambiente.
- Escolhas de método que movem o resultado: o que conta como "deixou de ser liso" (limiar visual, primeiro enrolamento, perda de coerência), iluminação e contraste, quadros por segundo e exposição, enquadramento e paralaxe da régua, potência da fonte (o incenso não tem potência conhecida nem constante). Pelo que a literatura mostra, essas escolhas e o ambiente pesam mais que a precisão de qualquer média de vídeos. Pela regra de 07/12, a pergunta só seria defensável com uma regra fixada antes para validar o método (por exemplo, recinto fechado e um caso de referência conhecido); nenhuma referência externa para incenso em sala foi achada.
- Recorte aberto pequeno: **não achado** para a pluma. O que um vídeo de celular mediria bem é algo já conhecido (largura da pluma laminar, frequência de pulsação), ou seja, uma demonstração, não uma pergunta do Faros.
- Para o **jato do ósculo**, o vídeo (com corante, em aquário) seria a porta natural, e não achei quem tenha medido a altura da transição do jato. Mas o mesmo problema volta: no aquário a corrente ambiente é escolhida pelo experimentador, e no mar ela pesa (Leys et al. 2011: a saída no ósculo acompanha a corrente, mas não abaixo de ~5 cm/s, segundo o auditor) [precisado pela auditoria]. Além disso, exige esponjas vivas.

## 5. Fontes

Lista das fontes citadas, com a marca de leitura.

| Fonte | Marca |
|---|---|
| Xiao, Gollner e Oran 2016, PNAS 113:9457, doi 10.1073/pnas.1605860113 (PMC5003231) | [lida, resumo] |
| Hariharan, Hu, Gollner e Oran 2020, Phys. Rev. Fluids 5:103201 (eScholarship 7973z8p1) | [lida, resumo] |
| Coenen, Kolb, Sánchez e Williams, arXiv:2202.06567 | [lida, resumo] |
| Ward 2022, tese, Univ. de Leeds (White Rose eTheses 32244) | [lida, resumo] |
| Leys et al. 2011, PLoS ONE 6:e27787 (PMC3236749) | [lida, resumo] |
| JHTDB, página inicial (turbulence.idies.jhu.edu/home) | [lida, resumo] |
| Lopez e Marques 2013, J. Fluid Mech. 736:616 (resumo APS DFD 2012 e página da Cambridge) | [lida, resumo] do resumo; artigo [trecho] |
| Tohidi, Gollner e Xiao 2018, Annu. Rev. Fluid Mech. 50:187 | [trecho] |
| Hariharan et al. 2019, Combust. Flame 203:352; Hariharan et al. 2019, Proc. Combust. Inst. 37:4285; Hu et al. 2019, Combust. Flame | [trecho] |
| Chung, Zhang, Kaplan e Oran 2020, Science Advances; arXiv:1909.12347 | [trecho] |
| Hartl e Smits 2016, Combust. Flame 163:202 | [trecho] |
| Chakravarthy, Lesshafft e Huerre 2015, J. Fluid Mech. | [trecho] |
| Mollendorf e Gebhart 1973, J. Fluid Mech. 61:367 | [trecho] |
| Forstrom e Sparrow 1967 | [trecho] |
| Hunt e van den Bremer 2011, IMA J. Appl. Math. 76:424 | [trecho] |
| Goldstein, Riisgård e Larsen 2019, J. Exp. Mar. Biol. Ecol. | [trecho] |
| Kumala, Riisgård e Canfield 2017, Mar. Ecol. Prog. Ser. 572:117 | [trecho] |
| Kealy et al. 2019, Mar. Biol. Res. 15 | [trecho] |
| Asadzadeh et al. 2020, eLife 9:e61012 | [trecho] |
| Falcucci et al. 2021, Nature; Leys et al. 2022, Nature | [trecho] |
| JHTDB, conjunto transition_bl (README; Zaki 2013) | [trecho] |
| Morton, Taylor e Turner 1956; Batchelor 1954; Fujii 1963; Gebhart et al. 1988; Wakitani 1980; Batchelor e Gill 1962; Vogel 1977; Reiswig 1975; Ludeman et al. 2017; Riisgård e Larsen 2022 | [segunda mão] |

## 6. Conclusão

- **Plumas de fumaça e fire whirls (inclui o blue whirl): beco sem saída com os recursos do Faros.** O que é controlável (pluma em recinto fechado; estabilidade linear) já está mapeado na literatura; o que está aberto (mecanismo da transição fire whirl → blue whirl, unificação laminar–turbulenta da pluma livre) pede laboratório de combustão ou simulação direta tridimensional, fora do Actions (e, na avaliação de quem escreve, não é coisa para fazer em casa). Nenhuma das três portas dá um recorte pequeno **aberto**: a JHTDB não tem o escoamento; o modelo 2D mede o modelo; o vídeo de celular mede a sala. Exceção declarada: uma replicação axissimétrica curta da primeira bifurcação de Lopez e Marques 2013 no Actions é possível em princípio (custo não estimado); foi deixada de lado por ser replicação, não pergunta nova, e não por ser impossível. Se o Faros quiser uma tarefa de verificação numérica, é a candidata.
- **Já respondida pela literatura**, no sentido estreito: a sequência de bifurcações de uma pluma de fonte localizada num cilindro fechado e controlado (Lopez e Marques 2013), e a descrição do blue whirl como laminar, com associação **proposta** à quebra de vórtice (Xiao et al. 2016; Hariharan et al. 2020; Chung et al. 2020) [precisado pela auditoria].
- **Jato do ósculo: pergunta possível, mas não agora e não pelas portas avaliadas.** Recorte candidato: "a que altura (em diâmetros do ósculo) o jato de saída de uma esponja deixa de ser liso, em água parada e com corrente fraca controlada, e como isso varia com o número de Reynolds do jato". Não achei quem tenha medido (confiança baixa a média, depois das buscas do auditor). Antes, conciliar a divergência entre explantes e medidas in situ sobre U0 e a área do ósculo (Goldstein et al. 2019 × Morganti et al. 2021). Antes de virar ideia formal: (1) revisão de literatura própria (hidrodinâmica de esponjas, inclusive Vogel 1977, Reiswig 1975, Ludeman et al. 2017, Riisgård e Larsen 2022; jatos em corrente cruzada a baixo Reynolds); (2) acesso a esponjas vivas e a um aquário ou canal com corrente controlada, corante e câmera; (3) pela regra de 07/12, uma regra fixada antes para definir "deixou de ser liso" e validá-la num jato artificial de Reynolds conhecido. Hoje não há dado público que permita medir isso sem laboratório.
- Nada aqui muda entradas ou níveis. Sugestão de registro no faros-ideias.md: TUR-01 (plumas e fire whirls) como beco sem saída por recursos, com o que seria preciso para retomar; o jato do ósculo como ideia separada, à espera da revisão de literatura própria e de acesso a esponjas vivas.

## Auditoria cega

Auditor cego (agente sem contexto, só este arquivo, 09/12/2026): **aprovado com ressalvas**, com dois bloqueantes, ambos corrigidos (B1: os modos helicoidais eram dados como "ponto firme", contra a própria fonte Chakravarthy et al. 2015 e a pluma pulsante de Lopez e Marques; B2: a conta de Reynolds da esponja de vidro estava subestimada e misturava ósculos). Abriu 8 fontes (Xiao et al. 2016, Hariharan et al. 2020, Leys et al. 2011, Kumala et al. 2017, Goldstein et al. 2019, resumo de Lopez e Marques, JHTDB, Ward 2022) e achou os números e as marcas de leitura conferindo; refez a conta em python3; fez 5 buscas sobre o jato do ósculo sem achar medida da transição. Não abriu Tohidi et al. 2018, Chung et al. 2020, Coenen et al. nem Chakravarthy et al. 2015. As ressalvas aplicadas estão marcadas "[... pela auditoria]". Relatório integral em AUDITORIA.md.
