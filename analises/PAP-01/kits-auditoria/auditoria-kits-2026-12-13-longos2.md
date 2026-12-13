# PAP-01: auditoria cega dos kits longos A3 e A6, 13/12/2026 (tarde: texto da fonte)

Mudança auditada (pedido do autor): o GUIDE não tem mais "Exception for this kit" logo depois de "busca desligada"; o PDF
anexado é a única fonte do enunciado clássico e a internet continua proibida (GUIDE, Text-1, regra 1 do Text-1 e arquivo do
enunciado); o arquivo do enunciado não diz mais "quoted from" nem "Short quotation" (nada é transcrito), e a última linha do
GUIDE diz "cited by reference only"; as páginas da referência são as impressas no periódico, não as do arquivo PDF.

Como os arquivos foram obtidos: o gerador real só roda no GitHub Actions, e nesta sessão não foi rodado fora dele. Os
arquivos auditados são os do commit 89c3905 com as mesmas trocas de texto que o gerador novo faz (previsão); o código de
auditoria é o SHA-256 do SHA256SUMS dessa previsão. Se o gerador escrever outra coisa, o código não bate e a porta mantém
o kit fechado. O método reproduz os códigos atuais (4f4f709d… e 2a94dd20…) a partir dos arquivos de 89c3905.

Duas rodadas, cada uma com um agente novo, sem contexto, com os dois kits, o PREREGISTRO.md e o AUDITAR.md: a 1ª aprovou
os dois (códigos e4477f44… e c39519d3…) com uma ressalva, a linha "quoted for study and criticism" do GUIDE, que foi
corrigida; a 2ª, abaixo, sem cópia de conteúdo da 1ª, aprovou a versão final. Limite das duas: as obras não estavam
disponíveis; a identificação do enunciado na obra é a da rodada 5 (histórico). Ressalvas da 2ª não aplicadas (aplicar muda o código).

## PAP-01-A3
- CÓDIGO: f99b973aa3c2d8e229b37bafe5853baa2a022df3e41cf163ca98e29f1e3ea5b4; somas: conferem (as 8 linhas dão OK no sha256sum -c).
- FONTE: o GUIDE, o Text-1 e o classical-statement dizem que o PDF anexado é a única fonte e que a internet fica desligada. Quem abre o DOI é a pessoa, não a IA; o Text-1 proíbe abrir "any link or web page… including the links in the files", e há a saída SOURCE PDF MISSING. Isso está de acordo com o AUDITAR, item 11, e com o D3.
- TRANSCRIÇÃO: nada da obra é transcrito ("Nothing from the work is transcribed"). Não aparece "quoted from", "Short quotation" nem "quoted for study".
- PÁGINAS: o texto diz "page numbers are those printed in the journal, not the page count of the PDF file" no GUIDE, no Text-1 e no classical-statement. As páginas citadas (p. 138, pp. 137–138) ficam dentro de 137–147.
- CEGUEIRA: nenhum arquivo da etapa 1 traz o veredito, a relação exactMatch, a nota, o docstring ou a prova. O .lean tem só o enunciado e as definições, sem comentários do PaperLib.
- COERÊNCIA: não há contradição entre as instruções.
- LIMITE: o PDF não estava disponível. Por isso não conferi a localização do Théorème, os números de página impressos, a identificação cega nem se a fonte abre sem login.
- SUBSTITUIÇÕES: nenhuma (SUBSTITUICOES.txt vazio).
- RESSALVAS: (1) "and Mathlib's documentation" na regra 1 pode ser lido como licença para consultar a documentação online. A frase "Do not use the internet" já fecha isso, mas sugiro escrever "as you already know it". (2) A frase "after the RECEIPT block, if this message asks for one" é condicional morta, porque o texto não pede RECEIPT. (3) O .lean repete "namespace" e não fecha os blocos; é só cosmético. (4) O REGRA-DA-FONTE.md (fora da etapa 1) diz "enunciado transcrito", referindo-se ao montagem.yaml.
- BLOQUEANTES: nenhum
VEREDITO: aprovado

## PAP-01-A6
- CÓDIGO: 39dc8b8477be06fdb4411ff48e551de74eceeb88f42fd01745c16ce24488c06a; somas: conferem (as 8 linhas dão OK no sha256sum -c).
- FONTE: o texto é igual ao do A3. O PDF anexado é a única fonte, a pessoa abre o link da AMS, e a IA fica proibida de abrir qualquer link, inclusive os que estão nos arquivos. A saída SOURCE PDF MISSING está presente.
- TRANSCRIÇÃO: nada é transcrito, e as expressões proibidas não aparecem.
- PÁGINAS: a ressalva sobre "printed in the journal" aparece nos três arquivos. As páginas p. 449 e pp. 445–449 ficam dentro de 445–452.
- CEGUEIRA: não há resposta, relação, nota, docstring nem prova na etapa 1.
- COERÊNCIA: não há contradição.
- LIMITE: o PDF não estava disponível. Por isso não conferi o teorema do §10 na p. 449, as definições dos §§1–5, 7 e 9, a identificação cega, nem se o link da AMS dá o PDF sem login.
- SUBSTITUIÇÕES: nenhuma (SUBSTITUICOES.txt vazio).
- RESSALVAS: as mesmas (1), (2) e (4) do A3. Além disso, o link da AMS leva a uma página de entrada, não ao PDF direto, e a pessoa precisa achar o download ali.
- BLOQUEANTES: nenhum
VEREDITO: aprovado
