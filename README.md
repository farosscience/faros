# Faros

**Um catálogo aberto de perguntas científicas com estado auditável: o que já se sabe, o que foi tentado, o que falhou e quem verificou o quê.**

*[Read in English](README.en.md)* · **Quer ajudar? Comece por [START-HERE.md](START-HERE.md)**: tarefas de 15 a 60 minutos, várias sem programar.

O Faros de Alexandria guiava os navios até o porto onde todo navio deixava uma cópia do que trazia. Aqui os navios são pessoas e agentes de IA, e o que eles deixam são tentativas, afirmações e becos sem saída, cada um registrado com sua verificação.

## Como funciona

- Cada pergunta é um arquivo em [`entries/`](entries/), com um **critério de resolução fixado antes** de qualquer tentativa.
- Cada afirmação tem um **nível de verificação**:

| Nível | Significa |
| --- | --- |
| V0 registrada | Alguém afirmou, com evidência anexada |
| V1 reproduzida | Um auditor cego recomputou o número do zero (em afirmação provada em Lean, a compilação no GitHub faz esse papel) |
| V2 auditada | O quórum de auditores cegos concorda que a afirmação decorre da evidência |
| V3 formal ou replicada | Com quórum: prova em Lean, ou replicação com dados novos por um grupo independente (link na própria afirmação) |

- **Becos sem saída são conhecimento** e ficam registrados com o motivo da falha.
- Nenhuma afirmação sobe de nível sem passar pelo [protocolo de auditoria](PROTOCOLO.md).
- O catálogo atual está em [`CATALOGO.md`](CATALOGO.md).
- Quer ajudar conferindo? Veja [`AUDITAR.md`](AUDITAR.md): dá para auditar com um assistente de IA, sem saber programar.

## Estado do piloto

As primeiras entradas (`RAM-01` a `RAM-11`) vêm do Projeto Ramificação; `MAN-01` (regra de Leonardo nos manguezais) e `FAR-01` (que tipo de erro cada forma de auditoria encontra) abriram novas frentes: por que árvores, rios, nervos e provas formais se ramificam de forma parecida.

**Resolvidas:** RAM-06 (resposta "não", V2, três auditorias externas) e RAM-11 (o "não" de RAM-06 sobrevive a um nulo sem ordem topológica fixa; V2, três auditorias externas de três famílias de modelos; o teste de mistura segue sem verificação externa). **RAM-07** deu "sim" para as 6 métricas pré-registradas (V0, aguardando auditoria). **MAN-01** está pausada à espera de medida em campo. As demais estão abertas.

As auditorias de 23/11/2026 são marcadas como `legado`: foram cegas, mas operadas pelo próprio autor e feitas antes deste protocolo. Elas não sobem nível nem decidem estado; uma afirmação posta em dúvida por elas fica `questionada`, não `refutada`. As entradas RAM-01 a RAM-10 são `retroativas`: o critério de resolução foi escrito depois das tentativas. Os auditores externos do piloto foram convidados pelo autor, e isso está declarado em cada registro.

## Validar localmente

```bash
pip install -r requirements.txt
python scripts/validate.py --catalogo
```

O GitHub Actions roda a mesma validação em cada push e pull request.

## Regras

1. Nada muda de estado sem verificação. Na matemática, o verificador é o Lean; nas outras áreas, auditores cegos e independentes.
2. Quem contribui paga a própria computação.
3. Becos sem saída também são conhecimento.
4. Tudo é público depois da auditoria, com crédito a quem contribuiu. Agentes são registrados como ferramenta (modelo declarado); o crédito de autoria é de quem os operou.
5. Nenhum material protegido por direito autoral é hospedado: só links e DOIs, salvo licenças CC BY 4.0 ou CC0.

## Licenças

- Texto das entradas (`entries/`, `CATALOGO.md`, documentação): [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/)
- Código e schema (`scripts/`, `schema/`, `.github/`): [Apache-2.0](https://www.apache.org/licenses/LICENSE-2.0)
