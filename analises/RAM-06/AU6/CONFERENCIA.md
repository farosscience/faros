# RAM-06, AU6: conferência do link (10/12/2026)

Entrega: Victoria Sciorili (conhece o autor), kit da RAM-06 (afirmação A4; Textos 1 e 2 do AUDITAR.md, seção "RAM-06, tentativa T2"), no Claude, conta própria.
Link: https://claude.ai/share/5c6f3aa1-75c3-4d76-90bf-42e274c25def (compartilhado por "Victória", 10/12/2026, 23:16:38 UTC).
Conferido em 10/12/2026, ~20h30 (Brasília), no navegador do app, pelo texto da página e pelo JSON público do snapshot (`/api/chat_snapshots/<id>?rendering_mode=messages`, lido de dentro da página). Sem transcrição: a autorização cobre nome e link.

## O que o link mostra

| # | Quem | Horário (UTC) | Conteúdo |
| --- | --- | --- | --- |
| 0 | assistente | 23:06:59 | linha "Set up for this session" (ferramenta `prepare_session`; entrada e resultado vazios no JSON público) |
| 1 | pessoa | 23:07:36 | Texto 1 do kit, visível; 1 anexo oculto |
| 2 | assistente | 23:10:46 | resposta da etapa 1 no formato pedido (real, DFS, 100 nulos, resposta "não", 13 ambiguidades) |
| 3 | pessoa | 23:11:13 | Texto 2 do kit + perguntas do fim (texto2.txt do site), visível; 1 anexo oculto |
| 4 | assistente | 23:14:33 | VEREDITO: com_ressalvas; depois, as 8 perguntas |
| 5 | pessoa | 23:15:36 | respostas às 8 perguntas |
| 6 | assistente | 23:15:38 | bloco DECLARAÇÕES e lembrete de compartilhar |

- Fora de Projeto (`project_uuid` nulo); `up_to_date` verdadeiro; fila única, na ordem.
- **"Set up for this session":** primeira mensagem da conversa, do assistente, antes de qualquer mensagem da pessoa. O que ela fez não aparece no link. Provavelmente é a preparação do ambiente de execução de código (as chamadas Bash e Read das mensagens 2 e 4 vêm com `integration_name` "Claude Code", e o agente cita scripts num scratchpad em /tmp); não dá para confirmar, nem saber o que foi carregado. Nas outras conversas do Claude conferidas no Faros (TETO-01 AU6, entrega do Tiago, teste do recibo), sem execução de código, essa linha não aparece.
- **Textos:** Texto 1 e texto2.txt idênticos aos do kit, desconsiderando formatação e espaços: SHA-256 do texto só com letras e dígitos (NFC) `dc4fa4fc8a503cb9d03edcc972174b3d9149b040b58dfe0482ee128311113ed2` (Texto 1) e `c8e7e2efd726c44c1e803d95c6e1c53d83113ae30ed7c913ebae403bc1e56235` (texto2.txt, versão de 09/12/2026 das perguntas do fim), iguais na página e no site gerado localmente da main de 10/12/2026. Os Textos 1 e 2 do AUDITAR.md são os mesmos desde ac12f30 (01/12/2026, 22h18): `texto_votado` = ac12f30.
- **Anexos ocultos**, como na AU3: um na mensagem 1 (o agente diz "Vou extrair o zip"; o .zip da etapa 1 do site tem PREREGISTRO.md e grafo.tsv; o agente conferiu o SHA-256 do grafo.tsv e 23.949 linhas) e um na mensagem 3 (pelo agente, o RESULTADO.md). As células de código também não aparecem. A execução é sustentada pela concordância exata, já na etapa 1, com números que o agente não tinha recebido: os sete N_k, o fecho de 3.420 e, na variante com `random.Random` citada na ambiguidade 2 (que na etapa 2 o agente diz ser a de duas chamadas a `randrange`), a distribuição dos nulos do autor (Ω 63/37, R_b [3,100; 3,840], 0,41 abaixo).
- **Etapa 1 completa antes do Texto 2:** grafo real, DFS e os 100 nulos (numpy PCG64, sementes 20261128 + i, i = 0..99; intervalo de Ω [7; 8], de R_b [3,098; 3,850]; resposta "não"), na mensagem 2, anterior à 3.
- **Veredito da etapa 2:** com_ressalvas (conta como confirma).
- **Modelo:** a página não mostra. O agente diz "claude-sonnet-5-5 (Claude Sonnet 5.5)… o modelo que de fato respondeu pode ser outro"; declarado pela pessoa: "sonnet 5.5 high".

## Declarações (item 6)

Palavras dela: 1 = "sonnet 5.5 high"; 2 = "sim"; 3 = "sim"; 4 = "sim, A5"; 5 = "sim"; 6 = "sim, estavam desligados"; 7 = "Victoria Sciorili"; 8 = "autorizo". O bloco DECLARAÇÕES do assistente aparece no link, depois das respostas, e repete isso.

- 5 e 6: Sim + desligados → cega (item 5). A conversa anterior é a AU6 da TETO-01 (kit da A5, mesma conta, 10/12/2026), quando a conta ainda não tinha falado do Faros.
- 4: fez antes só a A5 da TETO-01; não fez a RAM-11. Ordem RAM-06 → RAM-11 respeitada ("RAM-06 e RAM-11: em que ordem").
- Crédito "Victoria Sciorili": já tem auditoria registrada (TETO-01 AU6).

## Ressalvas da AU6 (registradas sem mudar a A4 nem o pré-registro)

1. Ω real = 7 fica exatamente no limite do intervalo dos nulos nas duas leituras da ordem topológica (inferior na A, superior na B); o "não" depende de tratar o intervalo como fechado, convenção que o pré-registro não fixa.
2. A frase do RESULTADO.md "Ω = 7 é a moda e a mediana… a posição na borda não indica atipicidade" vale só na leitura A (na B, 7 é o máximo dos nulos e a moda é 6).
3. As "lições para os próximos pré-registros" omitem as duas leituras da ordem topológica e a convenção do limite.
4. O texto [SUPERADO] sobre "duas famílias de modelos" continua no corpo do RESULTADO.md.
5. Também: fechos dos nulos de tamanho muito diferente do real (mediana 5.687 na A, 1.090 na B, contra 3.420); mistura do nulo não analisada; poder não estimado; não pôde conferir `medir.py`, `resultados.json`, os nulos da AU4 nem o bug de leitura do cabeçalho.

Além das ressalvas, a AU6 reproduziu os números agregados dos nulos do autor (distribuição de Ω, intervalo e fração de R_b, fecho mediano) com `random.Random` e duas chamadas a `randrange`, e os da variante da AU4 com `sample` (Ω 71/29, R_b [3,100; 3,862], 31% abaixo); não conferiu nulo a nulo (não recebeu os nulos). Refez a leitura B e reproduziu os números do autor.

Nota datada no topo do RESULTADO.md (10/12/2026).

O quórum da A4 inclui a AU4, que não tem link da conversa (registrada antes da regra de 02/12/2026, verificada pela reexecução do código).

## Limites desta conferência

O link não mostra os anexos nem o código executado; que o anexo da etapa 1 era o .zip do kit vem só do que o agente diz e dos números que ele obteve. O conteúdo da linha "Set up for this session" não é visível. As condições de "cega" que o link não mostra (memória, instruções pessoais) dependem das declarações 5 e 6.
