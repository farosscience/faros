# Ensaio da entrada nova do site (08/12/2026)

Ensaio de usabilidade, **não vota**. Dois agentes sem contexto do projeto (Claude Opus 5.5, rodados
como subagentes pelo autor): um no papel de quem chega ao site, outro no papel do assistente da pessoa,
numa "conversa nova". O site usado foi o gerado localmente pelo `scripts/gerar_site.py` do commit
072bf2d (idêntico ao publicado). O caminho foi o do kit de leitura **TETO-01 A5**.

## Caminho e tempo

| Passo | O que aconteceu | Tempo |
|---|---|---|
| Página inicial → página do kit → "Copiar tudo" | o visitante entendeu o projeto, escolheu a A5 (primeiro botão em destaque), gravou o que o botão copia: 22.682 caracteres, igual ao aviso da página ("23 mil") | ~1,6 min de agente; estimativa dele para uma pessoa: **~6 min (4 a 10)**, mais 1–3 min se tiver de desligar a memória |
| Etapa 1 (o texto colado) | o assistente leu o Texto 1 e o `.lean` colado e deu **VEREDITO: confirma** antes do Texto 2, com a correspondência trecho a trecho | ~1,4 min de agente |
| Etapa 2 (Texto 2 da página, com as perguntas no fim) | manteve o veredito; acrescentou um limite que o trecho da evidência não lista (faixa n fixa) e ressalvas de redação; **só depois** fez as 8 perguntas de declaração, numa mensagem | ~0,7 min de agente |
| Respostas | devolveu o bloco "DECLARAÇÕES: 1 = …; 8 = …" copiando as respostas sem completar, e lembrou de compartilhar a conversa já com as respostas | segundos |
| Link final | **não simulado**: um subagente não gera link compartilhado. | — |

O voto continuou sendo o da etapa 1; as perguntas não vieram antes dele. O assistente anotou, por
conta própria, quando uma resposta fugia das opções (por exemplo "Não sei" onde as opções eram
Sim / Não), sem mudá-la.

## Onde o visitante travou ou hesitou (e o que mudou antes do push)

1. A primeira frase do "Faros em 1 minuto" não diz o que é o Faros. → Linha curta antes dela: "Um catálogo aberto de perguntas científicas e das afirmações que tentam respondê-las."
2. O destaque da LTS-01 não tem botão e o visitante não sabia se podia abrir o pré-registro. → O texto diz que os kits saem depois do sorteio e que as leituras logo abaixo são do mesmo tipo; o link diz "pode abrir: foi escrito antes e não tem resultado".
3. A5 e A6 tinham o mesmo título. → Subtítulo no cartão: "forma geral, a mais curta" e "caso gaussiano".
4. "Copiar tudo" não se chamava "etapa 1", e o Texto 1 só aparecia na alternativa. → Passos renomeados "Etapa 1: copie tudo…" e "Etapa 2: depois, copie o Texto 2"; o aviso de tamanho diz "o Texto 1 e, colados no fim, [arquivos]. O Texto 2 vem depois".
5. "conta qualquer auditoria" (verbo logo depois de "conta" de usuário) foi lido duas vezes. → "vale qualquer auditoria" no site e nas perguntas finais.

Ficaram como estão (anotados): o bloco "Para o voto contar como cego" é longo; "tempo estimado: não medido" nos kits de leitura; "0 de 14 resolvidas" desanima; o site não diz onde desligar busca e execução de código; três nomes para o mesmo papel (juízes, votos cegos, auditores); "registrada, não vota" na lista de quem auditou assusta quem vai começar.

## Limites do ensaio

Feito por agentes, não por pessoas; o tempo de uma pessoa é estimado, não medido. Não houve colagem
real no ChatGPT, no Claude ou no Gemini (o tamanho do texto colado foi testado à parte, em
`TESTE-CONVERSA-PREENCHIDA.md`, só pelo endereço), nem celular de verdade (a página foi conferida em
largura de celular no navegador). O link compartilhado não foi gerado.
