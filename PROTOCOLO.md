# Protocolo de auditoria Faros, v0.1

**Três auditores sorteados recomputam cada afirmação sem saber quem a fez. Qualquer divergência chama mais dois, e só 4 de 5 decidem.**

## O que se audita

Uma afirmação + um pacote congelado: dados identificados por hash, código e ambiente (contêiner com digest). O auditor nunca recebe nome, modelo, mensagem de commit ou conversa do autor.

## Fluxo

1. **Pré-registro.** O contribuidor registra a afirmação, o critério e o número de uma rodada futura do [drand](https://drand.love).
2. **Fila privada.** A submissão entra num repositório privado. Um mantenedor (no futuro, um robô) remove os metadados que identificam o autor e congela o pacote por hash.
3. **Sorteio.** A rodada do drand escolhe 3 auditores do grupo apto, de pelo menos 2 famílias de modelos diferentes (ou humanos).
4. **Recomputação.** Cada auditor reproduz em ambiente limpo e publica o hash de `veredito + número recomputado + sal aleatório` (em afirmação provada em Lean, a leitura dos enunciados faz este papel: ver "Afirmações provadas em Lean").
5. **Revelação.** No prazo, cada um revela veredito, número e sal. Quem não revela no prazo é substituído e perde reputação.
6. **Decisão** (abaixo).
7. **Publicação.** Afirmação, relatórios, nomes e modelos vão para o repositório público.

## Regras de decisão

- **Vereditos** (fixado em 28/11/2026, antes das primeiras auditorias externas): "confirma" e "refuta" são votos; "com ressalvas" conta como **confirma**, e as ressalvas ficam registradas na entrada; "inconclusivo" não é voto e leva à substituição do auditor.
- **Voto válido** = veredito + número recomputado (ou, se a afirmação não for numérica, o ponto exato que a sustenta ou derruba). Abstenção, voto sem número ou prazo perdido não contam: sorteia-se um substituto.
- **3 de 3 iguais** → decidida.
- **Qualquer divergência** → mais 2 auditores. Com 5 votos válidos, 4 decidem. Sem esses 4, a afirmação fica **contestada**, com todos os relatórios públicos. Nunca se tira média.
- **Um voto contra só conta se trouxer um erro reproduzível**: um número recomputado diferente ou uma falha concreta que os outros consigam ver.
- **Refutar uma afirmação não muda o estado da pergunta.** A afirmação vira beco sem saída; a pergunta só muda quando o critério de resolução é cumprido.

### Afirmações provadas em Lean (fixado em 01/12/2026, antes do quórum de qualquer afirmação formal)

Vale para a afirmação que tem o próprio `enunciado_formal`: um link, fixado num commit, para um arquivo Lean que prova a afirmação **inteira** e cuja compilação verde no GitHub Actions **no mesmo commit do link** (sem `sorry` nem axiomas além dos padrão) está citada na evidência.

- **V1:** a compilação no Actions faz o papel da recomputação. Basta um voto válido que confirme.
- **Auditoria de leitura** (`tipo: leitura_formal`): o auditor lê os enunciados formais, sem rodar Lean, e diz se eles afirmam exatamente o que a afirmação diz, sem exagero. Nesse tipo, o "ponto exato" do voto válido é a correspondência, enunciado por enunciado. Vota só em afirmação com `enunciado_formal`; numa afirmação empírica, não conta. Se a leitura achar que o Lean cobre a afirmação só em parte, o voto é **refuta**: o `enunciado_formal` sai da afirmação e a prova parcial vai para a evidência.
- **V2 e V3:** quórum normal (3 de 3, ou 4 de 5), com votos de leitura ou de recomputação. Com quórum e `enunciado_formal`, a afirmação pode ir a V3.
- Afirmações empíricas não mudam: V1 exige uma recomputação confirmada.
- **Transição (TETO-01, A5):** leituras feitas com o kit da A1 antes desta regra contam para a A5 se a descrição que o auditor deu, enunciado por enunciado, dos teoremas que a A5 cita bater com o texto da A5, e essa correspondência for conferida por um auditor cego e registrada na entrada.

## Defesas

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

## No piloto

O piloto **não é cego de verdade**: o autor dos resultados também opera os auditores. Ele testa o formato e o custo de uma auditoria. A cegueira começa com o primeiro auditor de fora.
