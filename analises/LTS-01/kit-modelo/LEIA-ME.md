# LTS-01: modelo de kit de leitura de fidelidade (sem item real)

Modelo escrito em 07/12/2026, **antes do sorteio**. Não contém nenhum item da população: os campos
entre `{{ }}` são preenchidos por item depois do sorteio (pré-registro v0.3, seção 11, item 5), e
cada kit preenchido passa por auditoria cega antes de ir aos leitores (identificação da
conjectura, substituições, etapa 1 sem vazamento da revisão do Left to Solve, inclusive se o
comentário do `.lean` cita a revisão ou a prova).

Arquivos:

- `ROTEIRO.md`: para quem aplica a leitura (não vai ao assistente).
- `Texto-1-para-colar.txt`: etapa 1, o voto (fidelidade e "trivial").
- `Texto-1b-para-colar.txt`: etapa 1b, "já resolvido antes", depois do voto. O pré-registro põe
  esta pergunta numa etapa à parte, depois do voto e antes da etapa 2; por isso é uma mensagem
  separada, para que a busca livre só comece com o veredito já dado.
- `Texto-2-para-colar.txt`: etapa 2, a revisão do Left to Solve e a prova.

Campos a preencher por item:

| Campo | O que é |
|---|---|
| `{{ITEM}}` | id da afirmação na entrada LTS-01 (A1 a A10, ou o da reserva) |
| `{{ID_LTS}}` | id do problema no Left to Solve (por exemplo `oeis-…`) |
| `{{A_OEIS}}` | número A da OEIS (seis dígitos) |
| `{{LINK_OEIS}}` | `https://oeis.org/A……` |
| `{{LINHA}}` | a linha identificada da entrada (como achá-la: autor, data, primeiras palavras), sem copiar o texto inteiro |
| `{{DATA_CORTE}}` | data do pull request da prova; se a entrada mudou depois, vale a versão desta data (`https://oeis.org/A……/history`) |
| `{{LINK_LEAN}}` | link para o `.lean` no commit fixado (`statements/<id>.lean` em b4fa886, ou o arquivo do formal-conjectures em 9097e2f para os `OeisA`) |
| `{{ARQUIVO_OEIS}}`, `{{NOTA_OEIS}}` | desde 14/12/2026 (desvio D1 do pré-registro): nome do arquivo do kit com o trecho da entrada da OEIS (CC BY-SA 4.0, com atribuição no cabeçalho) e a frase do Texto 1 que diz que ele vai colado antes do `.lean` |
| `{{ARQUIVO_LEAN}}` | nome da cópia anexada, se houver (Apache-2.0, com NOTICE; atribuição CC BY-SA 4.0 se o comentário citar a OEIS) |
| `{{LINK_PAGINA_LTS}}`, `{{NOTA_REVISAO}}`, `{{ROUTINE}}`, `{{LINK_PROVA}}`, `{{LINK_PR}}`, `{{SENTIDO}}` | só no Texto 2 |
| `{{PONTOS_REFUTA}}` | só no Texto 2, quando já houver um refuta válido no item: o ponto apontado, para resposta |
| `{{TEXTO_VOTADO}}` | commit em que está o texto da afirmação entregue |

## No site (desde 08/12/2026)

Cada kit preenchido entra em `site/kits.yaml` com id `LTS-01-A<n>`, `colar_tudo: true` e
`etapa1b: {texto: {arquivo: .../Texto-1b-para-colar.txt}}`; a página inicial passa a listar os
itens no destaque da LTS-01. Com `colar_tudo`, o botão "Copiar tudo" junta um aviso, o Texto 1
sem mudança e a cópia do `.lean` (o `{{ARQUIVO_LEAN}}`, que então precisa existir no kit e estar
em `etapa1.arquivos`), para a pessoa não baixar nem anexar nada; nesse caso o `{{NOTA_ANEXO}}`
diz que o arquivo vai colado no fim da mensagem. O gerador acrescenta ao fim do Texto 2 as
perguntas de declaração (`site/perguntas-finais.txt`), depois do voto (Texto 1) e do Texto 1b.
Desde 09/12/2026 o aviso do "Copiar tudo" pede à IA um bloco RECIBO no começo da resposta (código
do kit, código de fim, número de linhas e 3 linhas do `.lean`; AUDITAR, item 8), e o "Antes de
começar" dos kits com `etapa1b` manda desligar a busca e a execução de código só até a etapa 1
terminar. Os valores esperados do recibo: `python scripts/gerar_site.py --recibo LTS-01-A<n>`.
A auditoria cega de cada kit confere também o texto que o "Copiar tudo" gera, inclusive que a cópia
colada do `.lean` leva a atribuição e a licença exigidas nas seções 3 e 6 do pré-registro (Apache-2.0
com NOTICE; CC BY-SA 4.0 se o comentário citar a OEIS), por exemplo num cabeçalho da própria cópia.

## Trecho da OEIS colado (desde 14/12/2026, desvio D1)

O kit traz `LTS-01-A<n>-OEIS-A……txt`: a linha `%N`, a linha da conjectura e só as linhas que ela cita para
definir termos, sem alteração, na versão da data de corte, com cabeçalho de atribuição (The OEIS Foundation
Inc., autores, número A, link, versão, CC BY-SA 4.0). No "Copiar tudo" ele vem depois do Texto 1 e antes do
`.lean`. A pessoa não abre a OEIS; a busca fica desligada até o fim da etapa 1. Os textos em inglês do modelo
ainda não têm essa mudança (precisam da checagem de tradução do PROTOCOLO antes de ir aos leitores).

## Versão em inglês (desde 09/12/2026)

`Texto-1-para-colar.en.txt`, `Texto-1b-para-colar.en.txt` e `Texto-2-para-colar.en.txt` são a versão em inglês do modelo, checada pela regra do PROTOCOLO, "Traduções dos textos de um kit" (tradução de volta sem contexto e comparação por auditor cego; registro em `TRADUCAO.md`). Os campos `{{ }}` são os mesmos. Cada kit preenchido em inglês entra no `site/kits.yaml` no bloco `en` do kit (`etapa1`, `etapa1b`, `etapa2`, `roteiro`), passa pela mesma checagem antes de ir aos leitores e ganha recibo próprio (`python scripts/gerar_site.py --recibo LTS-01-A<n> en`). O `.lean` não é traduzido.

## Gerador (desde 09/12/2026)

O preenchimento por item e as entradas no site são feitos por `analises/LTS-01/kits-ferramentas/gerar_kits.py`
(workflow "LTS-01 kits (gerador)"), a partir do sorteio arquivado e de `analises/LTS-01/montagem.yaml`: os kits
vão para `analises/LTS-01/kits/LTS-01-A<n>/` e para `site/kits-lts01.yaml` (não para o `site/kits.yaml`). A
linha da entrada da OEIS, a data de corte e a auditoria cega de cada kit continuam com quem monta; ver o LEIA-ME
do gerador.
