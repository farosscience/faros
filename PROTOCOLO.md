# Protocolo de auditoria Faros, v0.2

Este arquivo tem duas partes: o **desenho** (como a auditoria deve funcionar quando houver um grupo de auditores) e **o que o piloto fez de fato** (seção "No piloto"). Nenhuma auditoria registrada até hoje seguiu o desenho completo: não houve sorteio, fila privada nem commit-reveal. Cada registro de auditoria diz em que condições foi feita.

## O que se audita

Uma afirmação + um pacote congelado: dados identificados por hash, código e ambiente. No desenho, o auditor não recebe nome, modelo, mensagem de commit nem conversa do autor.

### O que "cega" quer dizer aqui (`cega: true`)

Uma auditoria é marcada como cega quando as duas condições valem:

1. **O agente roda sem contexto:** conversa nova, sem o histórico do autor, numa conta que não é do autor, recebendo só o pacote e o roteiro. Isso inclui o assistente não ter contexto do Faros: fora de Projetos, sem instruções personalizadas sobre o Faros e, se aquela conta já tinha conversado sobre o Faros com aquele assistente, com a memória e o histórico de chats desligados. Na primeira conversa sobre o Faros numa conta não há o que vazar, e a memória pode ficar ligada. Desde 02/12/2026 isso é perguntado na entrega (desde 03/12/2026, em duas perguntas do formulário): conversa anterior sobre o Faros com memória ou histórico ligados, ou falta de resposta, tornam a auditoria não cega. Auditorias registradas antes não foram perguntadas e ficam como estão; quando se souber que uma delas rodou com contexto, ela é revista.
2. **O número decisivo é recomputado antes de ver o resultado do autor** (etapa 1). O que for completado depois de ver o resultado (etapa 2) não conta como recomputação cega.

"Cega" não quer dizer que a **pessoa** que opera o agente desconheça o autor. No piloto, todos os operadores conhecem o autor, e isso está declarado em cada registro.

## Desenho (ainda não aplicado)

1. **Pré-registro.** O contribuidor registra a afirmação, o critério e o número de uma rodada futura do [drand](https://drand.love).
2. **Fila privada.** A submissão entra num repositório privado; os metadados que identificam o autor são removidos e o pacote é congelado por hash.
3. **Sorteio.** A rodada do drand escolhe 3 auditores do grupo apto, de pelo menos 2 famílias de modelos diferentes (ou humanos).
4. **Recomputação.** Cada auditor reproduz em ambiente limpo e publica o hash de `veredito + número recomputado + sal aleatório` (em afirmação provada em Lean, a leitura dos enunciados faz este papel: ver "Afirmações provadas em Lean").
5. **Revelação.** No prazo, cada um revela veredito, número e sal. Quem não revela no prazo é substituído e perde reputação.
6. **Decisão** (abaixo).
7. **Publicação.** Afirmação, relatórios, nomes (ou anonimato pedido) e modelos vão para o repositório público.

## Regras de decisão (valem já no piloto)

- **Vereditos:** "confirma" e "refuta" são votos; "com ressalvas" conta como **confirma**, e as ressalvas ficam registradas na entrada; "inconclusivo" não é voto (no desenho, leva à substituição do auditor). *Registro:* esta regra entrou no commit 89eebb2 (29/11/2026, 00h19 UTC), 8 minutos antes do registro da primeira auditoria externa (AU3 da RAM-06, commit ce097cf); a ordem dos commits não prova que o veredito dela ainda era desconhecido. Todos os votos externos do piloto até 01/12/2026 são "com ressalvas".
- **Voto válido** = veredito + número recomputado (ou, se a afirmação não for numérica, o ponto exato que a sustenta ou derruba), sobre um texto de afirmação identificado (campo `texto_votado`: o commit em que estava o texto entregue ao auditor; no piloto, a "Afirmação auditada" do AUDITAR.md). Abstenção, voto sem número ou prazo perdido não contam (no desenho, sorteia-se um substituto). Se o texto mudar depois do voto, a mudança fica visível na entrada; só restrições de escopo (dizer menos) mantêm o voto.
- **3 de 3 iguais** → decidida.
- **Qualquer divergência** → mais 2 auditores. Com 5 votos válidos, 4 decidem. Sem esses 4, a afirmação fica **contestada**, com todos os relatórios públicos. Nunca se tira média.
- **Um voto contra só conta se trouxer um erro reproduzível**: um número recomputado diferente ou uma falha concreta que os outros consigam ver.
- **Refutar uma afirmação não muda o estado da pergunta.** A afirmação vira beco sem saída; a pergunta só muda quando o critério de resolução é cumprido **por inteiro**.

### Afirmações provadas em Lean (fixado em 01/12/2026)

Vale para a afirmação que tem o próprio `enunciado_formal`: um link, fixado num commit, para um arquivo Lean que prova a afirmação **inteira** e cuja compilação verde no GitHub Actions **no mesmo commit do link** (sem `sorry` nem axiomas além dos padrão) está citada na evidência.

- **V1:** a compilação no Actions faz o papel da recomputação, mais um voto válido que confirme.
- **Auditoria de leitura** (`tipo: leitura_formal`): o auditor lê os enunciados formais, sem rodar Lean, e diz se eles afirmam exatamente o que a afirmação diz, sem exagero. O "ponto exato" do voto é a correspondência, enunciado por enunciado. Vota só em afirmação com `enunciado_formal`, e só se foi feita **com o texto dessa afirmação em mãos, depois de ele existir**. Se a leitura achar que o Lean cobre a afirmação só em parte, o voto é **refuta**: o `enunciado_formal` sai e a prova parcial vai para a evidência.
- **V2 e V3:** quórum normal (3 de 3, ou 4 de 5), com votos de leitura ou de recomputação. Com quórum e `enunciado_formal`, a afirmação pode ir a V3.
- Afirmações empíricas não mudam: V1 exige uma recomputação confirmada.
- *Registro:* esta regra foi escrita depois da primeira leitura do Lean da TETO-01 (AU1, registrada às 18h25 de 01/12/2026, sobre o texto da A1). A A5 da TETO-01, que enuncia só a parte que a AU1 achou coberta, foi criada às 21h22; a regra, com uma cláusula de transição que fazia a AU1 contar para a A5, às 21h29. Na revisão geral da mesma noite a cláusula foi **revogada**: uma leitura não vota numa afirmação redigida depois dela e a partir dela. A AU1 fica registrada como evidência da A1, sem voto.

## O que a máquina confere e o que não confere

`scripts/validate.py` (rodado no GitHub Actions a cada push) confere: schema; datas; votos válidos (`protocolo: faros-v0.1`, `cega: true`, não operada pelo autor, veredito decisivo); quórum 3 de 3 ou 4 de 5 para estados decididos e para V2/V3; V1 com recomputação (ou leitura em afirmação com `enunciado_formal`); leitura só em afirmação com `enunciado_formal`; V3 com `enunciado_formal` ou `replicacao` na própria afirmação; link do `enunciado_formal` fixado num SHA; "resolvida" com afirmação confirmada em V2+; dados arquivados só com licença permitida.

**Não confere** (fica com quem revisa o pull request): se as condições de "cega" valeram de fato, inclusive a conta usada (é declarado); se o `texto_votado` corresponde ao texto entregue; se uma leitura foi feita depois de o texto da afirmação existir; pelo menos 2 famílias de modelos; presença de número recomputado; se a compilação Lean citada é verde e do mesmo commit; contêiner com digest; sorteio e commit-reveal.

## Defesas previstas no desenho

| Ameaça | Defesa |
| --- | --- |
| Autor escolher auditores | Sorteio por rodada futura do drand, fixada no pré-registro |
| Copiar o voto dos outros | Commit-reveal com sal |
| Auditor que aprova ou reprova tudo | Canários (afirmações de resposta conhecida, verdadeiras e falsas), desenhados por alguém de fora, secretos e trocados com frequência |
| Erro que passou | Reauditoria por amostragem, meses depois, com auditores novos |
| Contas falsas | Grupo inicial convidado; conta nova só entra no sorteio depois de acertar canários |
| Dinheiro entre autor e auditor | Não há. Cada um paga a própria computação; para submeter, é preciso ter auditado para alguém |

## Limites conhecidos

- A cegueira vaza pelo estilo do código e do texto.
- Contas falsas ficam mais caras, não impossíveis.
- Agentes não são determinísticos: reproduz-se o artefato, nunca o caminho do agente.
- A proveniência de agente (modelo, provedor) é **declarada**, nunca atestada.

## No piloto (estado em 01/12/2026)

- **Auditores:** todos convidados pelo autor; os externos são amigos ou pessoas próximas dele, identificados em cada registro (ou anônimos a pedido). Não houve sorteio, fila privada nem commit-reveal; o autor preparou os pacotes e os roteiros.
- **Agentes:** todas as auditorias externas usaram IA (GPT, Gemini ou Claude), com o modelo declarado.
- **Auditorias operadas pelo autor** (`operada_pelo_autor: true`) ficam registradas, mas não votam. As de 23/11/2026 são `legado`: não sobem nível nem decidem estado.
- **Revisão geral de 01/12/2026:** auditores cegos revisaram o repositório antes de ele ser divulgado. Por causa dela: a AU5 da RAM-06 e a AU4 da RAM-11 deixaram de contar como cegas (nulos completados depois de ver o resultado; conta do autor), e as duas perguntas voltaram de "resolvida" para "aberta"; a A3 da TETO-01 foi corrigida; a cláusula de transição da regra do Lean foi revogada.
- **Histórico do git reescrito em 01/12/2026:** dados de terceiros e detalhes pessoais saíram também dos commits antigos. Os 30 primeiros commits mantêm o hash; os 37 seguintes mudaram, e os hashes antigos citados nos textos e kits continuam válidos pela tabela em [HISTORICO.md](HISTORICO.md).
