# Varredura: os bloqueantes B1, B2 e B3 da ABC-01 valem para a PAP-01 e a LTS-01?

**Estado:** só relatório, escrito em 14/12/2026, perto das 23h40 em Brasília (15/12/2026 em UTC). **Nada foi corrigido.** Qualquer correção na PAP-01 ou na LTS-01 será um desvio datado, decidido depois, pelas regras de cada pré-registro.

**Origem:** a auditoria final da ABC-01 v0.5 pelo Gemini (`analises/ABC-01/AUDITORIA-desenho.md`, "Auditoria final da v0.5") deu 5 bloqueantes. Três tratam de regras de validação e de quórum que a PAP-01 e a LTS-01 também têm:
- **B1:** a validade de um voto depende do juízo de quem registra, e a sequência "3, depois até 5" pela ordem de chegada deixa esse juízo decidir quais votos ocupam vaga;
- **B2:** o crivo matemático não é o mesmo para os dois lados, e não está definido quando os votos são publicados nem até quando uma validação pode ser revista;
- **B3:** MAIS FORTE, MAIS FRACO e OUTRO PROBLEMA somados como votos concordantes.

**Textos lidos** (branch `proposta/abc01-v0.3`, que tem a `main` até `b852da9`): `analises/PAP-01/PREREGISTRO.md`, `analises/LTS-01/PREREGISTRO.md`, `PROTOCOLO.md` ("Regras de decisão" e "Leituras de fidelidade") e `AUDITAR.md` ("Como uma entrega é registrada"). Não foram lidos kits, entregas nem votos.

## Resumo

| Bloqueante | PAP-01 | LTS-01 |
|---|---|---|
| B1: validação por quem registra, com ordem de chegada | **sim** | **sim** |
| B2: crivo assimétrico; publicação e revisão sem tempo definido | **sim** | **sim** |
| B3: categorias diferentes somadas como concordantes | **sim** | **sim** |

As três respostas são iguais porque a PAP-01 adota as definições e as regras de voto da LTS-01 (PAP-01, seções 7 e 8) e as duas remetem às mesmas regras do PROTOCOLO ("Leituras de fidelidade" vale para as duas).

## B1: validação por quem registra, com ordem de chegada

**Sim, nas duas, na forma geral.** O mecanismo exato da ABC-01 v0.5 (dois registradores, voto que não ocupa vaga se eles discordarem) não existe nelas. Mas o problema de fundo existe: uma única instância decide se um voto vale, por juízo, e o voto anulado não ocupa vaga, numa sequência pela ordem de chegada.

Onde:
- **LTS-01, seção 8, "Voto":** "confirma … só conta se trouxer a correspondência termo a termo"; "refuta … só conta se apontar o ponto exato que os outros possam ver"; "voto sem a justificação exigida não são votos e levam a um leitor substituto". Decidir se a justificação existe e basta é juízo.
- **PAP-01, seção 8, "Voto":** as mesmas regras ("só conta com a correspondência termo a termo"; "só conta apontando o ponto exato"; "levam a um leitor substituto").
- **LTS-01, seção 8, "Quórum", e PAP-01, seção 8, "Quórum":** 3 de 3; com discordância, 4 de 5; no máximo 5 votos por item. Com o PROTOCOLO ("Regras de decisão": "3 de 3 iguais → decidida"; "Qualquer divergência → mais 2 auditores"), a sequência é pela ordem em que os votos válidos chegam.
- **Quem valida:** o AUDITAR ("Como uma entrega é registrada", itens 1 a 3) diz o que "quem registra" confere pelo link, mas nenhum dos dois pré-registros nem o AUDITAR diz quem é essa pessoa, quantas são, ou como se resolve uma dúvida. O PROTOCOLO ("Leituras de fidelidade", parte "Não confere") deixa com "quem revisa o pull request" conferir "se o confirma traz a correspondência termo a termo e o refuta aponta um ponto exato".
- **O que isso permite:** quem registra pode anular os primeiros votos de um lado por "justificação insuficiente", enquanto os do outro lado ocupam as 3 primeiras vagas, sem regra fixa e sem segundo juízo.

## B2: crivo assimétrico; publicação e revisão sem tempo definido

**Sim, nas duas**, nas três partes.

1. **Crivo diferente para cada lado.**
   - LTS-01 e PAP-01, seção 8, "Voto": o confirma é conferido pela presença da correspondência termo a termo; o refuta, pela presença de um "ponto exato". Nenhum dos dois textos manda conferir se o argumento do confirma está certo, nem se o ponto do refuta está certo.
   - PROTOCOLO, "Regras de decisão": "Um voto contra só conta se trouxer um erro reproduzível" vale só para o voto contra. É uma exigência a mais para um lado, sem equivalente para o outro.
   - Não há regra que derrube um confirma por um ponto exato válido de outro voto, nem um refuta por uma correspondência termo a termo de outro voto.
2. **Publicação durante a coleta.**
   - Os votos são registrados e publicados à medida que chegam (entrada no catálogo, `AUDITORES.md`, site). Nenhum dos dois pré-registros diz que os votos de um item ficam fechados até o fim da coleta.
   - LTS-01, seção 8, e PAP-01, seção 8: "Depois de um refuta válido, as leituras seguintes do item recebem o ponto apontado na etapa 2". O ponto chega depois do voto, na etapa 2, e não muda o voto; mas confirma que o conteúdo dos votos anteriores circula enquanto a coleta continua.
   - As condições de leitura cega (PROTOCOLO; AUDITAR, item 5) não dizem, para a PAP-01 e a LTS-01, se quem leu votos já publicados do mesmo item conta como cego.
3. **Revisão sem tempo definido.** Nenhum dos dois diz até quando a validade de um voto pode ser revista, nem se um item já decidido reabre quando aparece um ponto novo. O PROTOCOLO ("borda, precedência e ambiguidade", item c) trata de ambiguidade nas regras, não de revisão da validade de um voto.

## B3: categorias diferentes somadas como concordantes

**Sim, nas duas.**

Onde:
- **LTS-01, seção 8, "Voto":** "refuta = mais fraco, mais forte ou outro problema"; **"Quórum":** "3 de 3 votos cegos concordantes"; e "Entre os votos refuta de um item decidido como não fiel, a categoria é relatada como foi dada, sem quórum próprio".
- **PAP-01, seção 8, "Voto" e "Quórum":** as mesmas regras.
- **PROTOCOLO, "Leituras de fidelidade", "Registro":** a afirmação refutada fica "com a categoria dada em cada voto (sem quórum próprio para a categoria)".
- **O que isso permite:** um item é decidido como não fiel com, por exemplo, um MAIS FORTE, um MAIS FRACO e um OUTRO PROBLEMA, que dizem coisas incompatíveis entre si.
- **O que o relatório já faz:** a LTS-01 e a PAP-01 relatam a categoria de cada voto e não afirmam uma categoria decidida. O que se decide por quórum é "não fiel"; a direção não é decidida. Isso reduz o dano na leitura do resultado, mas não muda que votos incompatíveis contam juntos para a decisão.

## O que não foi varrido

- B4 (data de corte e conflito dos registradores e das auditorias de kit) e B5 ("trivial" na etapa 1) não foram pedidos nesta varredura. Registro, sem análise: as duas perguntam "trivial" na etapa 1 (LTS-01, seções 6 e 7; PAP-01, seção 8, `trivial` anotado e não relatado).
- Nada aqui diz se algum voto já registrado na PAP-01 ou na LTS-01 foi afetado. A varredura é só sobre as regras escritas.
