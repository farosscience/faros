# Como contribuir

## Registrar uma pergunta nova

1. Copie uma entrada parecida de `entries/` e troque o `id` (área de 3 ou 4 letras + número; o nome do arquivo deve ser igual ao `id`).
2. Escreva a `pergunta` em uma frase precisa e o `criterio_de_resolucao`: o que contaria como resposta. Sem critério, a entrada não é aceita.
3. Estado inicial: `aberta` (ou `parcial`, se já houver algo conhecido, com fonte). `pausada` marca uma pergunta que ninguém está trabalhando agora e que precisa de algo que o projeto não tem (por exemplo, medida em campo); a nota de estado diz o quê. Qualquer pessoa pode retomá-la.
4. Rode `python scripts/validate.py --catalogo`, faça commit dos três arquivos gerados (CATALOGO.md, CATALOG.en.md e AUDITORES.md) e abra um pull request.

Registrar uma pergunta, ou uma afirmação em V0, não precisa de auditoria. Mudar o estado de uma pergunta ou de uma afirmação, ou subir o nível de uma afirmação, precisa.

Se a pergunta já tinha tentativas antes de você escrever o critério, marque `retroativa: true`. O validador confere as datas.

## Registrar uma tentativa ou afirmação

- Toda tentativa diz quem fez (`contribuidor`), qual agente foi usado (modelo e provedor, sempre `declarado: true`) ou `null` se foi feita por uma pessoa, o método e onde estão os artefatos.
- Artefatos públicos (código, dados por hash, contêiner) são o que permite a auditoria. Sem eles, a afirmação fica em V0.
- Afirmações entram como `registrada`, nível `V0`. Só o [protocolo](PROTOCOLO.md) sobe o nível.

## Registrar um beco sem saída

Se algo não funcionou, registre em `becos_sem_saida`: o que foi tentado e por que falhou. Isso evita que outra pessoa gaste tempo no mesmo caminho.

## Direitos autorais

Não suba PDFs nem dados com licença restrita ou não declarada. Use `hospedagem: link` com o DOI ou a URL e o SHA-256. Só `CC-BY-4.0`, `CC0-1.0`, `Apache-2.0` ou `MIT` podem ter `hospedagem: arquivado`, com atribuição; o validador bloqueia o resto. Se o arquivo for ignorado pelo git (`.gitignore`), diga na entrada como regerá-lo.
