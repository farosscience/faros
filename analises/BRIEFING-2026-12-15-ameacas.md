# Briefing adversarial de ameaças (GPT, 15/12/2026)

Briefing feito por um modelo GPT (OpenAI), a pedido do autor, **antes** de escrever o desvio consolidado (PAP-01 D7,
LTS-01 D4), sobre um rascunho de desenho descrito pelo autor na conversa (janela fixa de 30 dias, decisão binária,
dupla custódia). É a primeira aplicação da regra do PROTOCOLO "Ameaças e briefing adversarial". Colado pelo autor em
15/12/2026 e registrado por volta das 14h55 (horário de Brasília). Link da conversa: não informado (pendente).

SHA-256 do texto como recebido: `cec7ec0a357eeff8c3f26dedddb72a86d3e7a12dd895d5140dc4c68c6b95787b`. O texto vai abaixo inteiro, sem alteração, entre as linhas
`~~~~` (que não fazem parte dele). As duas URLs citadas pelo briefing não foram conferidas daqui.

~~~~markdown
## Parecer preliminar — modelo de ameaças

**Eu ainda não aprovaria a proposta como protocolo resistente à manipulação.** Aprovaria como procedimento de ciência aberta com confiança residual explicitamente delimitada.

A janela fixa resolve muito bem a dependência da ordem de chegada. O ponto mais vulnerável continua sendo a **completude do registro**. Um hash demonstra a integridade de algo registrado, mas não demonstra que tudo o que chegou foi registrado.

### 1. Atacantes e ataques residuais

🟢 Fechável com baixo custo · 🟡 Mitigável · 🔴 Limitação estrutural

| Atacante | Ataque concreto | Tratamento |
|---|---|---|
| **Registrador** | Omitir uma entrega desfavorável antes de gerar seu hash. | 🟡 Recebimento independente por uma segunda pessoa e prazo de contestação. |
| | Apagar a resposta original e ajustar a planilha antes da conferência. | 🟡 Cópia independente desde o recebimento. Conferência exclusivamente final é insuficiente. |
| | Reescrever retroativamente o registro de hashes. | 🟢 Publicações periódicas com data verificável e cópias externas. |
| | Aplicar seletivamente critérios de invalidação. | 🟢 Critérios exaustivos, evidências publicadas e revisão independente. |
| | Informar resultados parciais ao autor ou a aliados. | 🔴 Quem recebe os votos consegue conhecê-los. Declarar essa confiança. |
| **Autor** | Recrutar leitores favoráveis depois de conhecer o placar parcial. | 🟡 Separar autor e recebimento, congelar previamente a política de recrutamento. |
| | Alterar o enunciado, código Lean ou instruções durante a janela. | 🟢 Congelar e publicar hashes de todos os materiais antes da abertura. |
| | Repetir a votação de itens derrotados até conseguir aprovação. | 🟢 Histórico permanente e regra prévia para novas versões. |
| | Inserir pistas ou instruções nos materiais que induzam a IA à resposta desejada. | 🟡 Padronizar materiais e inspecionar comentários, nomes e metadados. |
| **Leitores combinados** | Coordenar votos e usar duas plataformas diferentes para satisfazer a diversidade. | 🔴 Diversidade de plataformas não comprova independência. |
| | Compartilhar a etapa 2 com participantes que ainda estão na etapa 1. | 🔴 Cegueira efetiva não é verificável remotamente. |
| | Mobilizar votos suficientes apenas para impedir uma decisão. | 🔴 Consequência da votação aberta com supermaioria. |
| **Um leitor com várias contas** | Produzir sozinho três leituras aparentemente independentes, usando dois serviços de IA. | 🔴 Sem verificação de identidade, uma pessoa por voto é uma declaração. |
| | Simular falha técnica para repetir uma leitura desfavorável. | 🟡 Registrar todas as tentativas e controlar a liberação da etapa 2. |
| | Gerar várias conversas e entregar somente a mais conveniente. | 🔴 Não existe observabilidade das conversas descartadas. |
| **IA do leitor** | Reproduzir o mesmo erro matemático de outras IAs, mesmo de fornecedores diferentes. | 🔴 Erros correlacionados. |
| | Inferir a intenção do autor, reconhecer o problema ou seguir sugestões indevidas presentes no material. | 🟡 Instruções padronizadas, sessões novas e materiais neutros. |
| | Apresentar uma justificativa convincente para uma conclusão falsa. | 🟡 Exigir justificativa verificável e publicar os argumentos divergentes. |
| **Crítico externo** | Apresentar um recibo adulterado e alegar supressão de voto. | 🟡 Conferir evidência original e cópia independente. |
| | Inundar o formulário com entregas inválidas. | 🟡 Autenticação, limites e tratamento padronizado. |
| | Explorar dados pessoais presentes nas conversas publicadas, inclusive inválidas. | 🟢 Prever consentimento, minimização e regras de ocultação de dados. |

O conluio entre autor, registrador e conferente permanece uma limitação estrutural.

### 2. Quatro problemas que merecem atenção especial

**A. A segunda pessoa chega tarde demais.**

O Google Forms permite excluir respostas individuais, e o formulário e a planilha são arquivos separados. O próprio Google também alerta que recibos podem não ser entregues. [Ajuda do Editores de arquivos Google](https://support.google.com/docs/answer/2917686?hl=pt-BR\&utm_source=chatgpt.com)

Se a segunda pessoa recebe duas fontes já manipuladas, pode confirmar perfeitamente uma falsidade.

**B. Domínio não identifica família de modelo.**

O domínio identifica o serviço de compartilhamento. Um serviço pode oferecer vários modelos, e serviços diferentes podem disponibilizar o mesmo modelo.

Chamaria o requisito de **diversidade de plataformas observadas**. Se quiser manter família de modelo, trate-a como informação declarada, com evidência quando disponível.

**C. O link não é uma evidência permanente.**

No ChatGPT, por exemplo, é possível atualizar o conteúdo compartilhado mantendo o mesmo URL, ou excluir o link. [OpenAI Help Center](https://help.openai.com/pt-br/articles/7925741-sharing-conversations-and-scheduled-tasks-in-chatgpt?utm_source=chatgpt.com)

É necessário preservar uma cópia da evidência no recebimento. Caso contrário, um participante pode provocar a invalidação posterior do próprio voto.

**D. O quórum é extremamente sensível.**

Supondo satisfeita a diversidade exigida:

| Fiel | Não fiel | Resultado |
|---:|---:|---|
| 3 | 0 | Fiel |
| 3 | 1 | Fiel |
| 3 | 2 | Inconclusivo |
| 4 | 1 | Fiel |
| 4 | 2 | Inconclusivo |
| 6 | 2 | Fiel |

Dois leitores coordenados conseguem bloquear quatro votos concordantes. Três identidades controladas pela mesma pessoa conseguem aprovar um item sem outros participantes.

Isso precisa aparecer expressamente nas limitações.

### 3. O que eu cobraria na próxima auditoria

- **Objeto congelado.** Versão do enunciado, formalização, dependências Lean, instruções, formulário e regras.
- **Fronteiras temporais.** Fuso, instante inicial inclusivo, final exclusivo, relógio oficial e indisponibilidade do serviço.
- **Duplicatas.** Qual entrega prevalece, como tratar votos contraditórios e como impedir que terceiros invalidem um leitor por falsa duplicação.
- **Reentrada.** Definição objetiva de falha técnica e evidência de que a etapa 2 ainda não foi acessada.
- **Hashes reproduzíveis.** Algoritmo, campos incluídos, serialização, valor aleatório secreto por entrega revelado no fechamento e prazo máximo para registro.
- **Resultado inconclusivo.** Falta de quórum, diversidade insuficiente ou ausência de supermaioria. Sem arredondamento percentual.
- **Contestação.** Resultado provisório, prazo para reclamações, responsável pela decisão e histórico de correções.
- **Conflitos de interesse.** Quem pode votar, registrar, conferir e resolver disputas.
- **Ausência do conferente.** O que acontece se o único voluntário independente desistir.
- **Contraexemplo matemático.** O que acontece quando três leitores aprovam e um quarto apresenta um contraexemplo válido que demonstra a não fidelidade.

Este último é especialmente importante para ciência aberta. **Uma votação pode medir concordância e ainda estar matematicamente errada.** Eu manteria o resultado histórico da votação e registraria separadamente qualquer refutação demonstrada.

### 4. Desenho mais simples que eu adotaria

Para o tamanho do projeto, consideraria substituir o registro público contínuo de hashes por **dupla custódia das entregas**.

1. Publicar previamente os materiais congelados, as regras e a janela de 30 dias.
2. Cada participante enviar a mesma entrega por e-mail, simultaneamente, ao registrador e ao conferente independente, em caixas postais administradas separadamente.
3. Ambos preservarem as mensagens originais. Nenhum placar parcial público.
4. No fechamento, cada um produzir independentemente sua lista de entregas recebidas.
5. Reconciliar as listas e publicar os registros, evidências permitidas, invalidações e apuração reproduzível.
6. Abrir sete dias de contestação antes da homologação.

Pode-se manter o Forms como interface de coleta e usar o encaminhamento do recibo ao conferente como segunda via, embora isso dependa da colaboração do participante.

Esse desenho oferece proteção comparável contra a manipulação unilateral do registrador, desde que exista um conferente realmente independente. Perde a comprovação pública progressiva de existência das entregas que um registro de hashes bem implementado oferece.

**Se não houver uma terceira pessoa humana disponível**, o autor e seu assistente de IA não constituem duas custódias independentes. Nesse cenário, eu manteria os hashes públicos e assumiria explicitamente a confiança residual no registrador.

### Veredito

Manteria a janela fixa, a decisão binária, os subtipos descritivos e a contagem integral. Mudaria prioritariamente a custódia das entregas e a definição de diversidade.

A garantia defensável para esse projeto é:

> Qualquer interessado pode reproduzir a apuração das entregas publicadas, e existem mecanismos para detectar e contestar omissões ou alterações. A independência dos leitores, a unicidade das pessoas, a cegueira efetiva e a correção matemática do resultado não são garantidas pelo protocolo.

Essa é uma promessa modesta, útil e auditável.
~~~~

## Como o desvio usou o briefing

Mantido: janela fixa, decisão binária, subtipos descritivos, contagem integral, diversidade como **plataforma
observada** (não família), cópia da evidência no recebimento, contestação de 7 dias, contraexemplo ao lado sem
reverter, a garantia modesta (frase final), a tabela de sensibilidade. **Não adotado:** a dupla custódia com um
conferente independente, porque o projeto não tem uma terceira pessoa disponível; vale o que o próprio briefing diz
para esse caso (hashes públicos e confiança residual declarada), mais a cópia automática do Google para o leitor.
Detalhe em `AMEACAS.md`.
