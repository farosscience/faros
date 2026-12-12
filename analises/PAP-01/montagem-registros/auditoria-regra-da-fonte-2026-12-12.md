# PAP-01: auditoria cega da regra da fonte e da transcrição, 12/12/2026

Uma auditoria por item, cada uma por um agente novo, sem contexto, que não sabe quem montou o kit nem como. Duas fases, nesta
ordem: (1) refaz a identificação vendo **só** o nome (regra 0) e a obra, e grava a resposta antes de abrir qualquer outra
coisa; (2) recebe o REGRA-DA-FONTE.md, o enunciado clássico e o enunciado em Lean do kit (gerados localmente, como o gerador os
faria) e confere a ordem das candidatas, os pulos, o passo, a transcrição contra a imagem das páginas, os cortes, o limite de
palavras, a neutralidade da nota e a referência. Não julga a correspondência com o Lean.

**Isto não é a `auditoria_kit` do pré-registro.** O código de auditoria do kit muda quando entram os `trechos_extra`, que ainda
faltam em todos os itens; a auditoria com código (em `kits-auditoria/`) fica para depois. O que está aqui não depende dos
`trechos_extra` e vale como registro da regra da fonte (passo 2, iii: a auditoria refaz a identificação).

Observação comum a vários relatórios: o REGRA-DA-FONTE.md mostra "Edição: a do year. Original: (ver a afirmação)." quando os
campos opcionais `edicao` e `original` estão vazios (texto padrão do gerador, `gerar_kits.py`, linha 515). Fica anotado para o
gerador; não foi mudado aqui.

## PAP-01-A1

- FASE 1: enunciado próprio sem número, p. 17, depois da prova de (7) ("…we also see that B has an asymptotic value B*"), com M_n e B(n) da p. 16 e as hipóteses do Abstract. Afastados: (1) (sobre A(n)) e (7) (A = B sob elemento M-regular). Parou na obra (1).
- REGRA DA FONTE: candidata única, sem pulos; passo iii; (i) aceito sem conferir (nota fora do pacote); (ii) correto: os numerados são (1), (2) Conjecture, (4) Lemma, (5), (6) Remark, (7), (8), (9) Example, nenhum com o nome.
- IDENTIFICAÇÃO: coincide.
- TRANSCRIÇÃO: contra as imagens das pp. 16–17 (com recorte a 300 dpi), só diferenças de notação declaradas na nota (^, _, Ass_R; "≥" por "⩾"). 85 palavras. A frase final traz uma justificativa curta que faz parte da própria frase do enunciado na obra.
- CORTES: tiram só motivação e prova (inclusive (3), de onde vem B(n) ⊆ A(n+1)); nenhuma hipótese ou definição. "Asymptotic value" não é definido na obra; o sentido vem do (1) transcrito.
- NOTA: neutra.
- REFERÊNCIA: confere (PAMS 74 (1979), no. 1, 16–18; Abstract e notações na p. 16; enunciado na p. 17).
- PROBLEMAS QUE IMPEDEM O KIT: nenhum.
- OBSERVAÇÕES: "Edição: a do year. Original: (ver a afirmação)." no registro é texto padrão do gerador; vale corrigir.
- PARECER: conforme

## PAP-01-A3

- FASE 1: THÉORÈME (único), p. 138, com a condição (1). Parou na obra (1).
- REGRA DA FONTE: candidata única, sem pulos; passo iii; (ii) se sustenta (os outros enunciados são as afirmações 1–3 dentro da demonstração); (i) aceito sem conferir.
- IDENTIFICAÇÃO: coincide.
- TRANSCRIÇÃO: contra a imagem (300 dpi), o Théorème, a condição (1) e as definições transcritas estão idênticos. 150 palavras, no limite.
- CORTES: o 2º "[...]" tirava as definições de chemin, circuit e élémentaire, de que "hamiltonien" e "fortement connexe" dependem; ficava de fora, sem marca, a definição de 1-graphe.
- NOTA: neutra.
- REFERÊNCIA: confere.
- PROBLEMAS QUE IMPEDEM O KIT: faltam definições de que o enunciado depende (circuit, chemin, élémentaire, 1-graphe); com 150 palavras já usadas, incluí-las exige rever o limite.
- PARECER: não conforme
- CORREÇÃO (montagem, 12/12): transcrição refeita com todas essas definições (277 palavras). Passa de 150: pelo pré-registro (seção 3), o kit dá só a referência e precisa de fonte_aberta (https), que ainda falta. Pede nova auditoria.

## PAP-01-A4

- FASE 1: Theorem 1 (§2, pp. 88–89), com as definições de TP e STP do §1, p. 88. Parou na obra (1).
- REGRA DA FONTE: obra = candidata 1, sem pulos; passo iii; (i) aceito sem conferir (nota fora do pacote); (ii) se sustenta (só há Theorems 1 e 2, nenhum traz o nome).
- IDENTIFICAÇÃO: coincide (Theorem 1).
- TRANSCRIÇÃO: sem diferença de palavra, símbolo, sinal ou índice contra a imagem das pp. 88–89; só forma (índices com "_", avisado na nota; chamada de rodapé "(2)" depois de "A ∈ TP" omitida; quebra de linha antes de "(1)").
- CORTES: o primeiro "[...]" tira a definição de SP_k, que o Theorem 1 não usa; o segundo tira o resto do §1 e o "2." da seção. Estão as definições de P_k, TP e STP; "minor" é termo padrão. Sem prova; 117 palavras.
- NOTA: neutra.
- REFERÊNCIA: confere (autor, título, 1952, pp. 88–92, Theorem 1 nas pp. 88–89, §1 na p. 88); o volume 2 não aparece nas páginas, mas é coerente (nota 3: "this Journal, p. 93").
- PROBLEMAS QUE IMPEDEM O KIT: nenhum.
- OBSERVAÇÕES: o kit não opina sobre a correspondência; a forma "sequencial" e a desigualdade de um lado (0 ≦ b_ij − a_ij) ficam para o leitor confrontar com o Lean. O registro mostra "Edição: a do year. Original: (ver a afirmação)." — texto padrão do gerador para campos opcionais vazios; vale corrigir.
- PARECER: conforme

## PAP-01-A5

- FASE 1: Theorem 1, p. 150, com a convenção do §1; "congruent" só remete a N, 7 e à nota ‡. Sem o resto da obra não dá para conferir se há versão mais forte adiante, as restrições depois do enunciado, nem a definição de "congruent" (em outra obra).
- REGRA DA FONTE: candidata única, sem pulos; passo iii; (i) aceito sem conferir; (ii) confere na p. 150, mas o registro afirmava "busca no texto e leitura dos enunciados" da obra toda, quando só a p. 150 estava disponível: deve dizer isso.
- IDENTIFICAÇÃO: coincide (Theorem 1).
- TRANSCRIÇÃO: bate palavra por palavra (§1, Theorem 1, nota ‡); só perdeu itálicos. Trechos não contíguos sem "[...]" entre eles.
- CORTES: nenhum corte tira hipótese; mas falta a definição de "congruent", termo da conclusão: a página só remete a N, 7 e P, 3, e a nota ‡ ("homeomorphic") pode induzir leitura topológica. Sem ela o leitor não sabe o que a conclusão afirma e não pode compará-la com Nonempty (G₁ ≃g G₂).
- NOTA: neutra e factual; diz que a definição não foi citada. 111 palavras, sem prova.
- REFERÊNCIA: autor, título, p. 150 conferem; volume 54 e 1932 não aparecem na imagem. Texto padrão "a do year".
- PROBLEMAS QUE IMPEDEM O KIT: 1. falta a definição de "congruent" (citar a de N §7 ou P §3 com referência completa, ou registrar a limitação e o que ela impede).
- OBSERVAÇÕES: corrigir o registro do passo (ii); marcar os saltos com "[...]".
- PARECER: não conforme
- CORREÇÃO (montagem, 12/12): saltos marcados com "[...]"; o "por que não os passos anteriores" agora diz que o passo (ii) só foi visto na p. 150. Pendente: a definição de "congruent" (Whitney, "Non-separable and planar graphs", §7, ou o resumo P, §3), que não está entre as obras recebidas.

## PAP-01-A6

- FASE 1: Theorem do §10, p. 449, com as definições dos §§5, 7 e 9. Parou na obra (1).
- REGRA DA FONTE: candidata única, sem pulos; passo iii; (ii) se sustenta; (i) aceito sem conferir.
- IDENTIFICAÇÃO: coincide.
- TRANSCRIÇÃO: Theorem, §5 e §4 idênticos à imagem; no §7 faltava, sem "[...]", a frase "A finite system of elements is a basis for itself."
- CORTES: faltavam definições necessárias: §9 (difference polynomial, transformada de uma forma, anel de formas), §1 (difference ring, difference field, transform), §3 (difference ideal).
- NOTA: neutra.
- REFERÊNCIA: confere (TAMS 46 (1939), 445–452).
- PROBLEMAS QUE IMPEDEM O KIT: 1. corte não marcado no §7; 2. faltam as definições do §9 e do §1 (e convém o §3).
- PARECER: não conforme
- CORREÇÃO (montagem, 12/12): frase do §7 reposta; §§1, 3, 4 (com "Henceforth… ideal will mean difference ideal"), 5, 7 e 9 transcritos (463 palavras). Passa de 150: o kit dá só a referência e precisa de fonte_aberta (https), que ainda falta. Pede nova auditoria.

## PAP-01-A8

- FASE 1: (1) Singer–Wermer 1955: NENHUM (Theorem 1 e Corollary 1.1 têm outra hipótese; Putnam, no "Added in proof", é de outro autor). (2) Kleinecke 1957: enunciado (1), p. 535 (não o (2), forma algébrica geral). Parou aí.
- REGRA DA FONTE: obra = segunda candidata; o pulo da primeira (sem_enunciado) se sustenta, conferido nas imagens; passo iii; (ii) se sustenta; (i) aceito sem conferir; a terceira candidata (Sakai 1960) não foi necessária.
- IDENTIFICAÇÃO: coincide (pulo e enunciado).
- TRANSCRIÇÃO: idêntica palavra por palavra à imagem da p. 535; só tipografia (itálico, expoentes e "n→∞" lineares, como diz a nota). "Quasi-nilpotent" é definido no próprio enunciado. 44 palavras, sem prova.
- NOTA: neutra.
- REFERÊNCIA: autor, título, pp. 535–536 e "(1), p. 535" conferem; volume 8 e ano 1957 não aparecem impressos nas duas páginas (datas de recebimento 1955/1956 compatíveis).
- PROBLEMAS QUE IMPEDEM O KIT: nenhum.
- OBSERVAÇÕES: o kit não opina; o Lean do kit não mostra as declarações de variável do tipo A (normada, completa, C*?), que o leitor precisa para comparar com "Banach algebra" (cabe nos trechos_extra); no Lean a hipótese é ⁅⁅x, y⁆, y⁆ = 0 (comutador comuta com o segundo argumento) e na obra Q comuta com A (o primeiro) — registrado como informação, sem julgar; texto padrão "Edição: a do year" no registro.
- PARECER: conforme

## PAP-01-A10

- FASE 1: NENHUM. Nenhum enunciado próprio junta índice finito e quociente solúvel; só se parecem a condição (3) com a observação das pp. 33–34 (solubilidade e finitude são root properties, cada uma), o Lemma 1.5 (𝒫 geral) e a frase da p. 38 sobre extensões finitas de residualmente finitos.
- REGRA DA FONTE: candidata única; (ii) procede; (i) aceito sem conferir; (iii) a identificação refeita não confirma a da montagem.
- IDENTIFICAÇÃO: diverge (montagem: Lemma 1.5 com ressalva; auditoria: NENHUM). Pela regra, a obra não serve.
- TRANSCRIÇÃO: conferia com as imagens das pp. 29 e 33 (só "†", itálicos, "homo-morphism" e ⩾/≥); 125 palavras.
- CORTES: o trecho não mostra que 𝒫 = "finito e solúvel" satisfaz (3).
- PROBLEMAS QUE IMPEDEM O KIT: a divergência de identificação.
- PARECER: não conforme
- CONSEQUÊNCIA (montagem, 12/12): Gruenberg 1957 pulada (sem_enunciado); sem outra candidata nem recurso do passo 4, falha (c) e descarte do item; entra o próximo da ordem do sorteio.

