# Catálogo Faros

Gerado por `scripts/validate.py --catalogo`. Não edite à mão.

A coluna **Precisa de auditor** lista as afirmações que já têm votos válidos mas
ainda não chegaram a uma decisão (regra 3 de 3, ou 4 de 5). Para auditar, veja
[AUDITAR.md](AUDITAR.md). Quem já auditou está em [AUDITORES.md](AUDITORES.md).

| id | Pergunta | Estado | Afirmações (nível máximo) | Precisa de auditor | Becos sem saída | Retroativa |
| --- | --- | --- | --- | --- | --- | --- |
| [FAR-01](entries/FAR-01.yaml) | Que tipo de erro cada forma de auditoria encontra? | aberta | 1 (V0) | — | 0 | sim |
| [LTS-01](entries/LTS-01.yaml) | Os problemas em aberto "resolvidos" do Left to Solve dizem o que o problema original pedia? | aberta | 0 (—) | — | 0 | não |
| [PAP-01](entries/PAP-01.yaml) | Os teoremas que o PaperLib rotula como exactMatch de um resultado clássico dizem o que o teorema clássico diz? | aberta | 0 (—) | — | 0 | não |
| [RAM-01](entries/RAM-01.yaml) | Expoente da regra de Leonardo em Wytham Woods | aberta | 3 (V0) | — | 1 | sim |
| [RAM-02](entries/RAM-02.yaml) | Sensibilidade de α à janela de medição do diâmetro | aberta | 2 (V0) | — | 0 | sim |
| [RAM-03](entries/RAM-03.yaml) | O TreeQSM impõe a regra de Leonardo? | aberta | 2 (V0) | — | 0 | sim |
| [RAM-04](entries/RAM-04.yaml) | Seiva ou vento explicam a espessura dos galhos? | aberta | 1 (V0) | — | 0 | sim |
| [RAM-05](entries/RAM-05.yaml) | Árvores de borda e de interior têm α diferente? | aberta | 1 (V0) | — | 1 | sim |
| [RAM-06](entries/RAM-06.yaml) | Leis de Horton no grafo de imports do Mathlib | aberta | 4 (V1) | A4 (2 de 3 votos) | 2 | sim |
| [RAM-07](entries/RAM-07.yaml) | Alguma métrica de ramificação sobrevive ao modelo nulo? | aberta | 1 (V0) | — | 1 | sim |
| [RAM-08](entries/RAM-08.yaml) | Lemas contra arquivos no Mathlib | pausada | 0 (—) | — | 1 | sim |
| [RAM-09](entries/RAM-09.yaml) | Alguém já mediu ramificação em provas formais? | aberta | 1 (V0) | — | 0 | sim |
| [RAM-10](entries/RAM-10.yaml) | Rios reais contra redes aleatórias | pausada | 2 (V0) | — | 1 | sim |
| [RAM-11](entries/RAM-11.yaml) | O resultado de RAM-06 sobrevive a um nulo sem ordem topológica fixa? | aberta | 4 (V1) | A2 (2 de 3 votos) | 1 | não |
| [TETO-01](entries/TETO-01.yaml) | Teto de acerto de uma estimativa contínua julgada em faixas | aberta | 6 (V1) | A5 (2 de 3 votos), A6 (1 de 3 votos) | 1 | sim |
