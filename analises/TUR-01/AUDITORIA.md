# TUR-01: auditoria cega de LITERATURA.md (09/12/2026)

Auditor: agente (Claude Opus 5.5) sem contexto do projeto, que leu só LITERATURA.md (primeira versão), sem saber quem a escreveu nem como, com 15 minutos. Abriu as fontes por conta própria.

**Veredito: aprovado com ressalvas.** Dois bloqueantes (fato errado ou exagerado, sem mudar a conclusão da seção 6), ambos corrigidos; ressalvas aplicadas, marcadas "[... pela auditoria]" em LITERATURA.md. Os números de linha abaixo referem-se à primeira versão. Relatório integral, como devolvido:

## BLOQUEANTES

**B1. Linha 19 (ponto firme "a"), repetido nas linhas 22 e 150.** O texto diz que "os modos helicoidais (não axissimétricos) são os instáveis numa pluma redonda livre" e chama isso de ponto firme. A linha 42 do próprio arquivo contradiz isso: Chakravarthy et al. 2015 acharam que, perto da fonte, modos axissimétricos e helicoidais podem ser instáveis (no sentido temporal) numa faixa grande de parâmetros. Em Lopez e Marques a primeira instabilidade também é axissimétrica (a pluma pulsante).
- Correção proposta: "a literatura clássica (Wakitani 1980) acha os modos helicoidais instáveis e o axissimétrico estável. Trabalhos posteriores (Chakravarthy et al. 2015) acham que, perto da fonte, os dois tipos podem ser instáveis. A transição completa é tridimensional."
- O argumento da 4.2 continua de pé, porque o caos é 3D. Mas a frase da linha 150, "um modelo axissimétrico só alcança a primeira bifurcação", deve ficar como avaliação própria, não como fato.

**B2. Linha 131, conta do número de Reynolds da esponja de vidro.** Com ν = 1×10⁻⁶ m²/s, d = 7 cm e U = 0,7–3 cm/s, Re ≈ 490–2100, não 400–1500. A faixa 400–1500 só sai com ν = 1,3×10⁻⁶ m²/s (377–1615). A conta da Halichondria confere: Re ≈ 20–160 (15–123 com ν = 1,3×10⁻⁶).
- O texto também atribui as velocidades ao ósculo médio de 7 cm. Em Leys et al., porém, o valor de 0,7 cm/s é de um ósculo de 9,6 cm (Re ≈ 520–670). O de 8,7 cm/s é de um ósculo de 6,4 cm, o que dá Re ≈ 4300–5600. O texto só diz "mais ainda" para esse caso, quando na verdade ele já está na faixa de jato turbulento.
- A 150 m a água é fria (ν ≈ 1,3–1,4×10⁻⁶).
- Correção proposta: "Re ≈ 400–2100 conforme ν, e ~4000–5600 no ósculo virado para a corrente".

## RESSALVAS menores

1. Linha 131: corrente ambiente "mais forte e turbulenta que o próprio jato" é generalização sem fonte; a frase sobre "a faixa em que jatos redondos livres passam a ter instabilidade e comprimento laminar finito" também não tem fonte. Leys et al. 2011 dizem que não há correlação com a corrente quando ela fica abaixo de 5 cm/s, o que enfraquece "no mar ela domina" e favorece o recorte em água parada ou com corrente fraca.
2. Linha 131: diâmetro do ósculo de 1–2 mm nos explantes foi inferido de uma barra de escala; para explantes de ~18 mm³ provavelmente é menor, e o Re também. Deixar como estimativa fraca.
3. Linha 102: Goldstein et al. 2019 sem referência completa: J. Exp. Mar. Biol. Ecol. 511, 82–90, doi 10.1016/j.jembe.2018.11.009. O resumo dá U0 ~ OSA^0,45 para os próprios explantes e diz que o mesmo expoente aparece nos dados da literatura; o texto atribuía o expoente só à comparação, e "até um limite" é interpretação.
4. Morganti et al. 2021 (Front. Mar. Sci. 8:583188), citado só de segunda mão: in situ, 20 espécies, U0 diminui com a área do ósculo, o oposto de Goldstein nos explantes. Registrar como divergência.
5. Linha 193: "já respondida ... com quebra de vórtice associada", mas a seção 2 trata o mecanismo como "consistente" e o põe entre o que está aberto. Proposta: "com associação proposta à quebra de vórtice".
6. Linhas 20 e 192: "fora das regras de segurança do Faros" não diz qual regra. Citar a regra ou dizer que é avaliação própria.
7. Linhas 152 e 192: a replicação axissimétrica da primeira bifurcação de Lopez e Marques foi descartada por não ser pergunta nova, não por ser impossível, e o custo não foi estimado. A seção 6 deveria dizer isso explicitamente; para o Faros, uma replicação curta pode ser tarefa legítima.
8. Seção 4.1: só a JHTDB foi avaliada. Busca rápida do auditor também não achou conjunto público de pluma em transição; confiança baixa nos dois lados. Deixar escrito.
9. Linha 27: o resumo da APS DFD 2012, fonte dos números de Ra, é de Marques, Lopez e Do. Os números conferem, mas não foram vistos no artigo da JFM.
10. Linha 109: Kumala et al. 2017: o resumo confirma 2,3 ± 0,13 cm/s e o DOI; o corante e a altura do jato não aparecem no resumo; a marca [trecho] está correta, mas continua sem conferência.

## Sobre as conclusões

- Seguem das fontes no geral.
- O "não achado" sobre a transição do jato do ósculo se sustenta: 5 buscas, só trabalhos que medem velocidade (Morganti et al. 2021, frente de corante in situ; Goldstein et al. 2024, Mar. Biol. 171:216, *Urna* sp., partículas e perfil parabólico; McMurray et al. 2014, Aquat. Biol. 23:1–13, velocidade no ósculo). A confiança pode subir para baixa a média.
- Nenhuma porta foi fechada sem razão; a ressalva 7 é o único ponto em que o texto fecha uma porta pelo critério sem dizer isso.

## O que o auditor conferiu

- WebFetch em 8 fontes: Xiao et al. 2016 (PMC5003231: montagem, alturas, regimes, analogia qualitativa, perguntas abertas — confere); Hariharan et al. 2020 (eScholarship 7973z8p1: R = Γf/Qf, "consistent with" — confere); Leys et al. 2011 (PMC3236749: ósculos, velocidades, r > 0,75, sem Re do ósculo — confere; o artigo traz DP 1,3 na Tabela 3, contra 1,4 no texto dele); Kumala et al. 2017 (página e DOI — confere); Goldstein et al. 2019 (DTU Orbit — ver ressalva 3); resumo APS DFD 2012 de Lopez e Marques (Ra conferem; a página da Cambridge não abriu); JHTDB (página inicial e de citação, ODC-By — confere); Ward 2022 (confere).
- Conta do Reynolds em python3 (ν = 1,0 e 1,3 × 10⁻⁶ m²/s).
- 5 buscas sobre o jato do ósculo e dados públicos de pluma; abriu Goldstein et al. 2024, Morganti et al. 2021 e McMurray et al. 2014.
- Não abriu: Tohidi et al. 2018, Chung et al. 2020, Coenen et al., Chakravarthy et al. 2015.

## Como as ressalvas foram aplicadas

Todas, inclusive as menores (1–10), com marcas no texto. Ressalva 10: sem conferência nova (continua [trecho]).
