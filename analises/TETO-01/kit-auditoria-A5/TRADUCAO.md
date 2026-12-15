# Versão em inglês do kit: A5 da TETO-01

Feita em 09/12/2026, pela regra do PROTOCOLO, "Traduções dos textos de um kit". O voto feito com esta versão tem `texto_votado` = o commit desta versão vigente quando a pessoa copiou o texto e conta para a mesma afirmação que um voto feito com a versão em português (AUDITAR, item 9). Se um original abaixo mudar, esta versão não vale até ser refeita e checada de novo; `scripts/test_site_kits.py` confere os SHA-256.

## Originais (português) e textos comuns
```
815d4ab7a3a5ce98ca0e2a2e25f6a4a2cc5dc2d0ce35c74c0b1ce1be01faa6b9  analises/TETO-01/kit-auditoria-A5/TETO01-A5-1-Teto01.lean.txt
ace0ce9994c988565a792053f19bb07eb6a156e13c8ae54a5db7b51117472d0b  analises/TETO-01/kit-auditoria-A5/TETO01-A5-2-afirmacao-A5.txt
6f18e90004af696b2519fa003965eca3a42bf673e3d3acfa740a080ea541e296  analises/TETO-01/kit-auditoria-A5/TETO01-A5-Texto-1-para-colar.txt
c09a8fe87764e60f878111f153e9564887bfe2a0f4a991f36d516883c943b562  analises/TETO-01/kit-auditoria-A5/TETO01-A5-Texto-2-para-colar.txt
0fdcfb9fb2dd33f2fd0f0437a679704fa45dc72b0d7c2a1a3ff27cb7efd6b038  site/perguntas-finais.txt
```

O `.lean` não é traduzido: a versão em inglês usa o mesmo arquivo (TETO01-A5-1-Teto01.lean.txt), com os comentários em português.

## Traduções (inglês)
```
6a0e7a012651e39295db4e55423da0b37653695af7532e3e3721fe5e45502d3a  analises/TETO-01/kit-auditoria-A5/TETO01-A5-2-afirmacao-A5.en.txt
e69138f90d45bc1e31656991607d663549d1312950a87522456ac6e84da50091  analises/TETO-01/kit-auditoria-A5/TETO01-A5-Texto-1-para-colar.en.txt
42dd0398f0e26258ce13c88a79518a54c67b414ce5b8efc79f2a671a0942735d  analises/TETO-01/kit-auditoria-A5/TETO01-A5-Texto-2-para-colar.en.txt
60dc01102b8d368300678897dadcb37dd1ebbbb9a886fb948a2776d7b4b3359f  analises/TETO-01/kit-auditoria-A5/ROTEIRO.en.md
10dfeca97af0d47890982efeab6e88dabff0c19c0a085df51937d335da8710bd  site/perguntas-finais.en.txt
```

O aviso do "Copiar tudo" em inglês (com o pedido de recibo, bloco RECEIPT) é gerado por `scripts/gerar_site.py` (`AVISO_COLADO_EN` e `aviso_recibo`) e foi checado junto. `ROTEIRO.en.md` não vai para a IA (só não pode contradizer o `ROTEIRO.md`, que prevalece).

## Adaptações declaradas

- O arquivo da afirmação diz que o texto é a tradução do texto registrado em português no catálogo, e a notação diz que os comentários do arquivo estão em português.
- Rótulos do formato de resposta em inglês (VERDICT; confirms, refutes, with_caveats, inconclusive; RECEIPT; DECLARATIONS; nos kits da LTS-01, FAITHFUL, WEAKER, STRONGER, DIFFERENT PROBLEM, DON'T KNOW, ALREADY SOLVED).
- Na notação: o glossário dos nomes em português do `.lean` (faixa = bin, acerto = hit, forma geral = general form, gaussiano = Gaussian, desloca = shift) e, na A6, que no `.lean` só aparecem os originais "valor real" e "erro".
- Nomes das opções de memória como aparecem na interface em inglês do Claude e do ChatGPT.
- Marcas do "Copiar tudo" em inglês (START OF FILE, END OF FILE, END OF PASTED TEXT (end code: …)).

## Checagem de fidelidade

1. **Tradução de volta (09/12/2026):** um agente sem contexto (Claude, operado pelo autor, sem ver os originais nem saber do projeto) traduziu de volta para o português os textos em inglês dos três kits, as perguntas finais e o aviso do "Copiar tudo". Ele apontou só escolhas de palavra (bin = faixa, hit = acerto, entry = verbete ou entrada, mark down = descontar), nenhuma diferença de sentido.
   Pedido feito a ele (na íntegra): "Tarefa de tradução. Na pasta /home/claude/bt/ há 11 arquivos de texto em inglês (*.en.txt e 00-aviso-copiar-tudo.en.txt). Traduza cada um para o português do Brasil, de forma fiel e literal no sentido (sem melhorar, resumir, completar ou explicar), mantendo exatamente: símbolos matemáticos, nomes Lean e de arquivos, marcações como {CAMPO}, a estrutura de linhas e listas, e as palavras em MAIÚSCULAS dos formatos de resposta (traduza-as também, mas preserve a posição). Não abra nenhum outro arquivo ou pasta além de /home/claude/bt/ e não use a internet. Grave cada tradução em /home/claude/bt/volta/<nome-original-sem-.en.txt>.pt.txt (crie a pasta). No fim, responda só com a lista dos arquivos gravados e, se houver, trechos em que o inglês era ambíguo (uma linha cada)."
2. **Comparação por auditor cego (09/12/2026):** original, tradução e tradução de volta, trecho a trecho, mais a regra e o texto do site.

   - **Rodada 1: reprovado**, 3 bloqueantes, corrigidos: (1) na notação da A5, "não aparecem no Lean" tinha virado "not in the Lean statements" (mais estreito): agora ao pé da letra; (2) o aviso "kit só em português" aparecia na página inicial em inglês perto da A5/A6: agora só junto dos kits avançados, que continuam só em português; (3) "5 votos em 3 perguntas" não fechava com os contadores visíveis: a linha diz quantos estão em afirmações sem kit aberto (os 2 da RAM-11 A2). Nenhuma diferença de sentido nos Textos 1, 1b e 2, nas perguntas finais nem no aviso do "Copiar tudo" (símbolos, fórmulas, nomes Lean e número de linhas conferidos por script).
   - **Rodada 2: aprovado com ressalvas**, com 2 condições, cumpridas: (1) a regra do "defeito achado depois" deixava contar um confirma dado sobre um texto que diz menos: agora o voto só continua se o defeito está fora do que a etapa pede ou se o voto vale para o original por implicação (refuta sobre texto que diz menos, confirma sobre texto que diz mais), e nunca nas leituras de fidelidade; (2) o "Copiar tudo" da A5 em inglês do pacote do auditor estava desatualizado: o do site é gerado na hora e traz o arquivo da afirmação atual, com código novo (conferido por `scripts/test_site_kits.py`).
   - Ressalvas aplicadas: glossário e nota "valor real"/"erro" declarados; "commit vigente quando a pessoa copiou" também aqui e nos ROTEIROs; rótulos da LTS-01 no AUDITAR, item 9; frase contra votar de novo na outra língua nas páginas e nos ROTEIROs; redação "desses votos". Ficaram: o aviso do "Copiar tudo" em inglês vive no `gerar_site.py`, fora da lista de SHA-256 (o teste confere que ele não tem português, não que acompanha o aviso em português); na A6, o parágrafo "já fez a A5?" aparece duas vezes na página (também na versão em português); nos kits da LTS-01 preenchidos em inglês, os valores dos campos (inclusive a data, sem ambiguidade: ISO ou "5 Nov 2026") não estão cobertos por esta aprovação.

## Acréscimo de 15/12/2026, ~10h05 (pergunta de declaração 4)

A pergunta 4 de `site/perguntas-finais.txt` e `.en.txt` passou a pedir, explícita, a declaração de TODAS as tentativas
anteriores com o mesmo kit, inclusive as que não contaram (AUDITAR, item 3a; auditoria Sabiá, R3). As perguntas finais vão
no texto da etapa 2 e não entram no código do kit. Checagem da tradução da pergunta nova, pelo mesmo método de 09/12/2026:
(1) tradução de volta por um agente sem contexto (Claude, sem ver o original); (2) comparação por um auditor cego
(Claude): "aprovado com ressalvas", com uma ressalva, a de que "neste item" admitia duas leituras, e a tradução fixava
"tentativas com este kit"; corrigido nos dois textos ("com este mesmo kit (este item)" / "with this same kit (this
item)"), no sentido que o auditor deu como correto. As duas checagens são da família Claude (limitação). Hashes novos:
```
711449d0c34dc01475421a3efd8a520c24854a8e57c17cdbcac7eb90b379a3e5  site/perguntas-finais.txt
773e0e37154631c1d6bad852ec5bbaf301e5236a3864bd38c58b40eb1aee0299  site/perguntas-finais.en.txt
```
[SUPERADO nas listas acima: `0fdcfb9f…` (pt) e `10dfeca9…` (en), versões de antes de 15/12/2026.]

## Acréscimo de 15/12/2026, ~10h40 (quais assistentes usar; busca desligada antes de colar)

Depois do ensaio do autor de 15/12/2026, ~10h25 (PAP-01, D6, item (k); LTS-01, D3, item (k)), o site, os ROTEIROs (A5 e
A6, pt e en; LTS-01, kit-modelo) e o GUIDE da PAP-01 passaram a dizer "Use ChatGPT, Gemini, Sabiá ou Grok. No Claude, o
texto colado vira um arquivo oculto no link compartilhado e o voto não pode ser conferido." / "Use ChatGPT, Gemini, Sabiá
or Grok. In Claude, the pasted text becomes a hidden file in the shared link, and the vote cannot be checked.", e
reforçam "Desligue a busca na web antes de colar (o texto)." / "Turn web search off before you paste (the text)." Também
mudaram, nos mesmos textos: "Funciona sem internet e sem rodar Lean nem código." / "It works without internet and without
running Lean or code."; "Desligue também ferramentas e execução de código, se houver essas opções." / "Also turn off tools
and code execution, if there are those options."; "Uma entrega com o texto oculto no link não conta." / "A submission
whose text is hidden in the link does not count."; "Qualquer um deles vale." / "Any of them counts.". Nada disso está no
texto colado dos kits nem entra em código de kit. Checagem pelo mesmo método de 09/12/2026: (1) tradução de volta das 8
frases inglesas por um agente sem contexto (Claude, sem ver o original): sem diferença de sentido; (2) comparação por um
auditor cego (Claude): "aprovado com ressalvas", sem bloqueantes; duas ressalvas só de naturalidade ("if those options
exist"; "Any of those models is fine"), não aplicadas: a primeira é texto antigo, a segunda tem no original a mesma
leitura dupla ("deles"). As duas checagens são da família Claude (limitação). O GUIDE da PAP-01 só tem versão em inglês
(texto votado); a frase dele é a mesma frase inglesa conferida acima.
