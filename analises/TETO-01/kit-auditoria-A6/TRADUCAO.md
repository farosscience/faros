# Versão em inglês do kit: A6 da TETO-01

Feita em 09/12/2026, pela regra do PROTOCOLO, "Traduções dos textos de um kit". O voto feito com esta versão tem `texto_votado` = o commit desta versão vigente quando a pessoa copiou o texto e conta para a mesma afirmação que um voto feito com a versão em português (AUDITAR, item 9). Se um original abaixo mudar, esta versão não vale até ser refeita e checada de novo; `scripts/test_site_kits.py` confere os SHA-256.

## Originais (português) e textos comuns
```
3b5d0471a2697bc713af24b091a752c0cc1be1f8061dfdee21e77fc8cf9d8815  analises/TETO-01/kit-auditoria-A6/TETO01-A6-1-Teto01.lean.txt
9453c85cf71840fe7d5bca7a0b10abbad7d7c073236d40cadf4435325c289069  analises/TETO-01/kit-auditoria-A6/TETO01-A6-2-afirmacao-A6.txt
0796421688848f37da180c307553a8ce4399a3dc6422e1fd323ef95ae38ecb13  analises/TETO-01/kit-auditoria-A6/TETO01-A6-Texto-1-para-colar.txt
f433d3ccc82e1112bdad7219fb5406d200e5b869fa530e66bc95154c44e553a5  analises/TETO-01/kit-auditoria-A6/TETO01-A6-Texto-2-para-colar.txt
0fdcfb9fb2dd33f2fd0f0437a679704fa45dc72b0d7c2a1a3ff27cb7efd6b038  site/perguntas-finais.txt
```

O `.lean` não é traduzido: a versão em inglês usa o mesmo arquivo (TETO01-A6-1-Teto01.lean.txt), com os comentários em português.

## Traduções (inglês)
```
911ca652d2cad1d71411372cc66ec04a516bf89194ae11268dfc51e4c008ea67  analises/TETO-01/kit-auditoria-A6/TETO01-A6-2-afirmacao-A6.en.txt
16f5cdbaa7e59e3d399f67ec12e3d49e6b5e1e28c1893c6e41bfbce4e5e28cd0  analises/TETO-01/kit-auditoria-A6/TETO01-A6-Texto-1-para-colar.en.txt
b1c63d0d580694969200ec8c42d04bef00d3fb8a9529ead19293edd3f44d9231  analises/TETO-01/kit-auditoria-A6/TETO01-A6-Texto-2-para-colar.en.txt
ef80262f1e09ba2c1ab3ae8f0796e1d15556cf25eb77da379c5dd15b020fca01  analises/TETO-01/kit-auditoria-A6/ROTEIRO.en.md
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

Mesma mudança e mesma checagem de tradução registradas em `../kit-auditoria-A5/TRADUCAO.md`, acréscimo de 15/12/2026,
~10h40 (ROTEIRO.md e ROTEIRO.en.md desta pasta: a frase dos assistentes e o reforço da busca desligada antes de colar).
