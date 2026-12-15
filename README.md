# Faros

**Um catálogo aberto de perguntas científicas com estado auditável: o que já se sabe, o que foi tentado, o que falhou e quem verificou o quê.**

*[Read in English](README.en.md)* · **Quer ajudar? Comece por [START-HERE.md](START-HERE.md)**: tarefas de 15 a 60 minutos, várias sem programar.

O Faros de Alexandria guiava os navios até o porto onde todo navio deixava uma cópia do que trazia. Aqui os navios são pessoas e agentes de IA, e o que eles deixam são tentativas, afirmações e becos sem saída, cada um registrado com sua verificação.

Mantido por L. Z. C. ([zuimleo](https://github.com/zuimleo)). Contato, dúvidas e erros encontrados: [abra uma issue](https://github.com/farosscience/faros/issues/new).

## Como funciona

- Cada pergunta é um arquivo em [`entries/`](entries/), com um **critério de resolução**. O certo é fixá-lo antes de qualquer tentativa; quando foi escrito depois, a entrada é marcada `retroativa` (hoje, 12 de 13 entradas). A MAN-01 foi retirada em 02/12/2026 ([RETIRADAS.md](RETIRADAS.md)).
- As análises novas são **pré-registradas**: o método entra no git antes de qualquer cálculo, e mudanças posteriores ficam registradas como desvios.
- Cada afirmação tem um **nível de verificação**:

| Nível | Significa |
| --- | --- |
| V0 registrada | Alguém afirmou, com evidência anexada |
| V1 reproduzida | Um auditor cego recomputou o número do zero (em afirmação provada em Lean: a compilação verde no GitHub mais um voto válido que confirme) |
| V2 auditada | Quórum de auditores cegos (3 de 3, ou 4 de 5) concorda que a afirmação decorre da evidência |
| V3 formal ou replicada | Com quórum: prova em Lean, ou replicação com dados novos por um grupo independente (link na própria afirmação) |

- **"Cego"** quer dizer: o agente de IA do auditor roda sem contexto, numa conta que não é do autor, e recomputa o número decisivo antes de ver o resultado do autor. Não quer dizer que a pessoa que opera o agente desconheça o autor: no piloto, todos os auditores conhecem o autor. Detalhes no [protocolo](PROTOCOLO.md).
- **Becos sem saída são conhecimento** e ficam registrados com o motivo da falha.
- O catálogo atual está em [`CATALOGO.md`](CATALOGO.md); quem auditou está em [`AUDITORES.md`](AUDITORES.md). Para auditar, veja [`AUDITAR.md`](AUDITAR.md): dá para fazer com um assistente de IA, sem saber programar.

## Estado do piloto (02/12/2026)

Nenhuma pergunta está resolvida. O que existe:

- **RAM-06** e **RAM-11** (Projeto Ramificação, grafo de imports do Mathlib): resposta "não". Na RAM-06, a A4 está confirmada, em V2 desde 10/12/2026, com 3 de 3 votos externos cegos (a pergunta continua marcada como aberta); na RAM-11, V1 com 2 de 3. As auditorias foram feitas por amostra (na RAM-11, cada auditor refez 3 das 100 cadeias). As duas estiveram marcadas como resolvidas até a revisão geral de 01/12/2026, que tirou um voto de cada (um voto refez o número decisivo depois de ver o resultado; o outro rodou na conta do autor). Na RAM-11, o critério de mistura também não foi cumprido.
- **RAM-07**: o pré-registro deu "sim" para as 6 métricas (V0, ainda sem auditoria externa dos nulos).
- **TETO-01** (teto de acerto de uma estimativa julgada em faixas, vinda de um projeto de previsão de temperatura): forma geral compilada em Lean na forma ∫⁻ e caso gaussiano compilado; A5 (parte formal, forma geral) em V1, com 2 de 3 leituras cegas: esteve em V2 de 10/12 a 15/12/2026, quando o terceiro voto deixou de contar por uma regra uniforme nova sobre tentativas refeitas, depois de uma auditoria externa (`analises/AUDITORIA-PROJETO-2026-12-15.md`); a pergunta continua aberta; demais afirmações em V0; A6 (caso gaussiano) em V1 desde 10/12/2026, com 2 de 3 leituras cegas (uma com a versão em inglês do kit; as duas com GPT).
- **FAR-01** (que tipo de erro cada forma de auditoria encontra) está aberta.
- **RAM-10** (rios reais contra redes aleatórias): pausada em 03/12/2026. Na forma escrita, a literatura já responde (A2); a versão reformulada não teve pré-registro aprovado depois de três auditorias cegas.
- **RAM-08** (lemas contra arquivos no Mathlib): pausada em 07/12/2026, antes de baixar dados. A conta de viabilidade mostrou que o critério escrito tende a dar "sim" pelo desenho do teste, não pela estrutura; o que falta para retomar está na entrada.
- **LTS-01** (os problemas em aberto "resolvidos" do Left to Solve dizem o que o problema original pedia?): pré-registro de 07/12/2026, antes do sorteio; nenhuma afirmação ainda.
- **PAP-01** (os teoremas que o PaperLib rotula como correspondência exata de um resultado clássico dizem o que o teorema clássico diz?): pré-registro de 09/12/2026, auditado às cegas, antes do sorteio (rodada 6721886 do drand, 12/12/2026); nenhuma afirmação ainda.
- As demais (RAM-01 a RAM-05 e RAM-09) estão abertas.

As auditorias de 23/11/2026 são `legado`: feitas pelo próprio autor com agentes sem contexto, antes deste protocolo; não sobem nível nem decidem estado. O protocolo completo (sorteio de auditores, commit-reveal) ainda não foi aplicado: os auditores externos foram convidados pelo autor, são amigos ou pessoas próximas dele e usaram IA (GPT, Gemini ou Claude), e isso está declarado em cada registro.

## Validar localmente

```bash
pip install -r requirements.txt
python scripts/validate.py --catalogo   # depois, faça commit de CATALOGO.md, CATALOG.en.md e AUDITORES.md
python scripts/test_validate.py
```

O GitHub Actions roda a mesma validação em cada push e pull request. Contas pesadas (por exemplo, os 1000 nulos da RAM-07) também rodam no GitHub Actions, com código e saídas no repositório.

## Regras

1. Nada muda de estado sem verificação. Na matemática, o verificador é o Lean; nas outras áreas, auditores cegos e independentes.
2. Quem contribui paga a própria computação.
3. Becos sem saída também são conhecimento.
4. Tudo é público depois da auditoria, com crédito a quem contribuiu. Agentes são registrados como ferramenta (modelo declarado); o crédito de autoria é de quem os operou.
5. Material de terceiros só é hospedado com licença aberta que permita (CC BY 4.0, CC0, Apache-2.0 ou MIT, com atribuição; e, como exceção declarada, CC BY-SA 4.0 para os trechos da OEIS em `analises/LTS-01/oeis-trechos/`, cada arquivo com o cabeçalho de atribuição e licença; ver [NOTICE](NOTICE)). O resto entra como link, DOI e SHA-256: por exemplo, as transcrições longas de obras clássicas da PAP-01 ficam fora do repositório, só com a referência e o SHA-256.
6. **Uso de IA e conflitos:** o projeto usa o Claude (Anthropic) em quase todo o trabalho técnico, e isso é um conflito declarado: ver [PROTOCOLO, "Uso de IA e conflitos"](PROTOCOLO.md#uso-de-ia-e-conflitos). A aplicação da regra da fonte, as substituições de itens e os desvios de um pré-registro só valem com revisão de ao menos uma família de modelos que não seja Claude.

## Licenças

- Texto (`entries/`, catálogos, documentação e textos em `analises/`): [CC BY 4.0](LICENSE-docs) ([texto oficial](https://creativecommons.org/licenses/by/4.0/legalcode)).
- Código e schema (`scripts/`, `schema/`, `.github/` e código em `analises/`): [Apache-2.0](LICENSE).
- Marca (símbolo, logo e imagens em `marca/`): CC BY 4.0, sem licença de uso como marca; ver [marca/README.md](marca/README.md).
- Exceções: os trechos da OEIS em `analises/LTS-01/oeis-trechos/` (e os kits da LTS-01 que os colam) estão sob [CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0/), não sob a CC BY 4.0, com atribuição no cabeçalho de cada arquivo ([NOTICE](NOTICE)); `analises/RAM-06/grafo.tsv` é derivado do Mathlib (Apache-2.0, ver `analises/RAM-06/LEIA-grafo.md`); código escrito por auditores fica sob a licença que cada um declarar no próprio arquivo, ou, sem declaração, é publicado só como registro da auditoria.
