# PAP-01, item da posição 2: identificação cega (regra da fonte, passo 2, iii)

Item: `PaperLib.LinearAlgebra.Matrix.MagicMatrix::IsNatMagic.exists_eq_sum_permMatrix`. Nome pela regra 0: "Integer Birkhoff–von Neumann".
Obra candidata única (passo 1; o recurso do passo 4 não tem livro anterior a 1980 no módulo, segundo o ITENS.md do gerador):
`10.2140/pjm.1967.21.343`, R. Sinkhorn e P. Knopp, "Concerning nonnegative matrices and doubly stochastic matrices",
Pacific J. Math. 21(2), 1967, 343–348 (acesso aberto em msp.org).

## Como a obra foi obtida (12/12/2026)

PDF aberto `https://msp.org/pjm/1967/21-2/pjm-v21-n2-p14-s.pdf`, aberto pelo navegador do app; texto tirado da camada OCR do
PDF (904.079 bytes). A nota da anotação do PaperLib para o registro não localiza número nem página na obra (passo i não se aplica).
A obra traz três enunciados próprios: THEOREM (p. 344), LEMMA 1 e LEMMA 2 (p. 345). Nenhum traz "Birkhoff", "von Neumann" ou
"integer" (passo ii não se aplica). O teorema de G. Birkhoff (forma real, fecho convexo) só aparece citado no texto da p. 345.

## Identificação cega (passo iii)

Agente novo, sem contexto, que recebeu **só** o nome e o texto da obra (o texto completo dos enunciados; provas abreviadas
com "[...]"), sem o Lean, o docstring, a anotação ou a prova, com a regra de que citação de outro autor não conta. Resposta:
**IDENTIFICAÇÃO: NENHUM** — nenhum enunciado da obra traz o nome; o conteúdo também não corresponde (nada diz que uma matriz de
inteiros não negativos com somas de linha e coluna iguais é soma de matrizes de permutação); a menção a Birkhoff é à versão
real, citada como ferramenta.

Limites declarados: (1) o texto dado ao agente veio do OCR e teve as provas abreviadas por quem monta o kit; (2) houve um
identificador só; pela regra (passo 2, iii) a auditoria cega refaz a identificação por conta própria, com a obra original:
aqui, a auditoria cega do kit do item que entrar no lugar (A11) julga esta substituição (seção 5, item 6).
Outros dois agentes, que iam ler a obra direto na web, ficaram esperando permissão de WebFetch e não contam.

## Consequência

Obra pulada com motivo `sem_enunciado`; sem outra candidata, falha (c), descarte antes de qualquer leitura (nenhum kit da
PAP-01 está aberto; entries/PAP-01.yaml sem leituras).

## Para a auditoria cega do kit do A11 (acréscimo de 12/12/2026, ressalva do auditor cego desta sessão)

- A auditoria do kit PAP-01-A11 **refaz a identificação com o PDF original** (não com o texto acima, que veio do OCR e teve as
  provas abreviadas por quem já tinha visto o Lean) e julga a substituição do item da posição 2.
- Se ela achar na obra um enunciado que seja o "Integer Birkhoff–von Neumann", a identificação diverge e, pelo passo 2 (iii),
  a obra continua sem servir: o descarte fica. Ela só o derruba por erro de processo (obra errada, candidata esquecida,
  recurso do passo 4 mal aplicado). Nesse caso o kit do A11 não abre, e a volta do item da posição 2 exige desvio datado com
  auditoria cega, porque o registro de substituições só cresce (kits_comum.py); isso fica dito aqui antes de qualquer leitura.
- Auditor cego desta sessão (12/12/2026): conferiu no catálogo que a única obra `proves` anterior a 1980 é esta, que os dois
  livros do módulo são de 1997 (sem candidata no passo 4), e abriu a obra pelo WebFetch: só THEOREM, LEMMA 1 e LEMMA 2; o
  Birkhoff que aparece é a forma real, citada. Julgou o descarte defensável.
