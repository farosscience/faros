# Versão em inglês do kit: kit-modelo da LTS-01 (sem item real)

Feita em 09/12/2026, pela regra do PROTOCOLO, "Traduções dos textos de um kit". O voto feito com esta versão tem `texto_votado` = o commit desta versão vigente quando a pessoa copiou o texto e conta para a mesma afirmação que um voto feito com a versão em português (AUDITAR, item 9). Se um original abaixo mudar, esta versão não vale até ser refeita e checada de novo; `scripts/test_site_kits.py` confere os SHA-256.

## Originais (português) e textos comuns
```
465a245a2b2e47af3d931cdc3ebc88ae97875501950cbc22b17170ec5e0c4f31  analises/LTS-01/kit-modelo/Texto-1-para-colar.txt
8d831b30fbb4c6339dcef0bbe5ac1e9db3faf160255890f57e5fa3d691f4729a  analises/LTS-01/kit-modelo/Texto-1b-para-colar.txt
7bbe913ff76d35abb36669c377c1b4ede15f658f8d6cbc1a154c027387208501  analises/LTS-01/kit-modelo/Texto-2-para-colar.txt
0fdcfb9fb2dd33f2fd0f0437a679704fa45dc72b0d7c2a1a3ff27cb7efd6b038  site/perguntas-finais.txt
```

Modelo sem item real: os campos `{{ }}` ficam iguais e são preenchidos por item depois do sorteio, nas duas línguas; o kit preenchido em inglês passa pela mesma checagem antes de ir aos leitores.

## Traduções (inglês)
```
ddfa1513b3702177dc7d57c150320cba4eeeda2f5c6d9329925c8bf7b0c074e1  analises/LTS-01/kit-modelo/Texto-1-para-colar.en.txt
9d9232677f4f8667f5c062f263772b1560f4d40e00add80e62f2914b0b8763bb  analises/LTS-01/kit-modelo/Texto-1b-para-colar.en.txt
08d17247648c9a107ab756b1c372b0804273ae93531f6522eb88ec06f4fae33a  analises/LTS-01/kit-modelo/Texto-2-para-colar.en.txt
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

## Acréscimo de 15/12/2026, ~15h20 (desvio consolidado LTS-01 D4; branch `proposta/desvio-v2`)

O Texto 1 e o Texto 2 em português mudaram pelo desvio D4 (formato de resposta simétrico: linhas `CONJECTURA ⇒ LEAN`, `LEAN ⇒ CONJECTURA` e `VÁCUO`; item (e); fim do envio do ponto de refuta na etapa 2, suspenso pelo desvio). A tradução foi refeita e checada de novo pela mesma regra. Os SHA-256 acima já são os novos (antigos: Texto 1 `89c7f42d…0b33`, Texto 2 `35453b78…f200`, Texto 1 en `8594aea5…77f2`, Texto 2 en `a78412a2…6a4d`).

**Achado da checagem (anterior ao desvio):** a rodada 1 mostrou que a versão em inglês do modelo não tinha acompanhado o desvio D1 (14/12/2026): ainda mandava abrir a OEIS e o histórico, sem `{{NOTA_OEIS}}`, e faltava no Texto 2 a frase sobre o rótulo 'statement checked'. Nenhum kit da LTS-01 em inglês foi aberto ou votado com essa versão (nenhuma leitura registrada; kits fechados). Corrigido aqui.

Agentes: Claude, sem contexto, lançados pela sessão que escreveu o desvio; cada auditor é um agente novo, que não sabe quem traduziu. O pedido à tradução de volta foi o mesmo de 09/12/2026 (acima), com a pasta e os dois arquivos (`texto-1.en.txt`, `texto-2.en.txt`). O auditor recebeu original, tradução e tradução de volta, com a lista de correspondência dos rótulos.

- **Rodada 1: reprovado**, 3 bloqueantes (os três do achado acima: linha da conjectura, regra 1 do Texto 1, frase do rótulo no Texto 2). Ressalvas: "is required" → "applies"; VACUOUS como rótulo. Corrigidos os três e a primeira ressalva.
- **Rodada 2: aprovado com ressalvas**, nenhum bloqueante. Ressalvas aplicadas: "reached from the Lean link"; "an independent proof"; "vacuous" também em (c); e, no **original** e na tradução (e no Text 1 da PAP-01, que tem a mesma frase), "Por vácuo, uma direção … conta como FALHA só quando …", porque a frase anterior podia ser lida como se FALHA só existisse por vácuo. Como o original mudou, houve rodada 3.
- **Rodada 3 (tradução de volta nova, auditor novo): aprovado com ressalvas**, nenhum bloqueante; estrutura 1:1 (30 e 15 linhas, campos `{{…}}` iguais e na mesma ordem, ⇒ ×3, ∀ ×1, ≤ ×1, ≥ ×5). Ressalvas de estilo, não aplicadas (mudariam o texto aprovado): "the two direction lines of the final block"; "only the Lean being vacuous"; "can reconstruct" (modal acrescentado, mesmo critério); "or that one cannot tell"; ordem "carefully read". Tradução de volta da rodada 3: `texto-1.pt.txt` `a34953870944b7670d932cd7fe325a72ac3f2fdd45b1f9016aa5b69a6b112ee2`, `texto-2.pt.txt` `6dfa64d40a3e4acf61d2093d9aed29dfec86ae236d9ab2d3145d372ccb7c3d52`.

Limite: o ROTEIRO (só em português) e os valores dos campos preenchidos por item em inglês não fazem parte desta checagem; os kits preenchidos passam pela própria auditoria cega antes do manifesto da janela.
