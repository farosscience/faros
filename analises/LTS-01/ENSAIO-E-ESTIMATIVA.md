# LTS-01: ensaio do kit de fidelidade e estimativa de leituras e de tempo

Escrito em 07/12/2026, antes do sorteio. Nenhum item real da população foi usado.

## Ensaio (agente operado pelo autor; não vota)

- **Material inventado** (em `ensaio-fidelidade/`): uma "entrada" fictícia A900001, a(n) = n² + n + 1, com a conjectura "for n ≥ 1, if 3 divides a(n) then n ≡ 1 (mod 3)", e um `.lean` que enuncia `∀ n : ℕ, 3 ∣ a n ↔ n % 3 = 1`. O erro plantado é que o Lean é **mais forte**: "se e só se" no lugar de "se", e n = 0 incluído. A entrada não existe na OEIS; o número foi escolhido para não coincidir com nenhum item.
- **Quem leu:** um agente sem contexto (Claude Opus 5.5), com o Texto 1 do kit-modelo preenchido para o exemplo, sem busca e sem rodar código.
- **Resultado:** veredito **MAIS FORTE**, com o ponto exato (↔ contra "se"; n = 0) e um contraexemplo estrutural (trocar a sequência por b(n) = 1); "trivial" = SIM (três restos módulo 3). Tempo do agente: ~50 s.
- **O que o ensaio mostrou no texto:** a regra 3 (implicação estrutural), sozinha, deixava dúvida entre "vale para qualquer sequência" e "argumento curto que só usa as definições": para esta sequência, a recíproca sai direto da definição, e um leitor poderia dizer FIEL. O próprio pré-registro (seção 7) tem o exemplo que decide ("um 'se' da conjectura escrito como 'se e só se'" é mais forte); **o Texto 1 passou a trazer os exemplos inventados da seção 7**, sem regra nova. Também: rótulo "COM RESSALVAS" padronizado; o caso de colar a entrada (inteira, não um trecho).
- **Limites do ensaio:** um item só, inventado, fácil e com erro de uma categoria só; leitor é um agente, não uma pessoa leiga com um assistente; não houve etapa 1b nem 2. Não mede a sensibilidade dos leitores (o pré-registro já declara a falta de itens de controle).

## Quantas leituras

O pré-registro fixa n = 10, quórum 3 de 3 (ou 4 de 5 com divergência), no máximo 5 votos por item, prazo 31/03/2027.

- **Mínimo:** 30 votos válidos (10 itens × 3, todos unânimes).
- **Máximo de votos válidos:** 50 (todos os itens com divergência).
- **Leituras que não viram voto** (sem link, memória ligada com conversa anterior, "não sei", sem a correspondência termo a termo) pedem um leitor substituto. Com d = fração de itens com divergência e q = fração de leituras perdidas, o número esperado de leituras é (30 + 20·d) / (1 − q):

| d \ q | 0 | 0,15 | 0,30 |
|---|---|---|---|
| 0 | 30 | 35 | 43 |
| 0,2 | 34 | 40 | 49 |
| 0,5 | 40 | 47 | 57 |
| 1 | 50 | 59 | 71 |

- **Planejar ~40 leituras** (d ≈ 0,2, q ≈ 0,15), com teto prático de ~60. Os valores de d e q são hipóteses, não medidas: nas auditorias do piloto, algumas entregas não votaram (por exemplo a AU2 da TETO-01, por memória ligada), mas não há base para uma taxa.
- **Leitores distintos:** cada leitor vota no máximo uma vez por item, então cada item precisa de 3 a 5 pessoas diferentes. Com ~40 leituras e cada pessoa lendo ~4 itens, ~10 leitores; com o grupo atual de auditores externos (menos de 10), cada um teria de ler vários itens, e a correlação entre itens fica declarada (pré-registro, seção 8).

## Quanto tempo cada leitura leva (estimativa, não medida com pessoas)

| Parte | Tempo |
|---|---|
| Preparar (conta, memória se for o caso, anexar, colar o Texto 1) | 3–5 min |
| Etapa 1: resposta do assistente | 1–3 min |
| Etapa 1: ler e conferir se veio a correspondência termo a termo e as duas linhas finais | 10–15 min |
| Etapa 1b (busca livre de "já resolvido antes") | 5–10 min |
| Etapa 2 e entrega (compartilhar, formulário) | 5–10 min |
| **Total por leitura** | **~25–45 min**, ~30 min típico |

Se o assistente não abre links e a pessoa tem de colar a entrada da OEIS, somar ~5 min. Para o projeto: ~40 leituras × ~30 min ≈ **20 horas de leitores**, mais ~10 min de conferência e registro por entrega (≈ 7 horas do lado do Faros). Até 31/03/2027 (~16 semanas a partir do sorteio), ~2 a 3 leituras por semana bastam se começarem logo depois do kit.

Medir de verdade: no primeiro kit real, anotar o tempo declarado por quem lê (pode entrar como pergunta opcional no formulário).
