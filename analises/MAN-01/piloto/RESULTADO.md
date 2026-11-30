# MAN-01, piloto: resultado

**Piloto inconclusivo: estes dados não servem para medir α nó a nó.** Dos 38 nós
reconstruídos na muda TF_05, 36 não têm solução (copa 20 de 22, raiz 15 de 15,
misto 1 de 1). Só 2 nós da copa têm α finito (6,87 e 6,41), ambos com algum
diâmetro abaixo de 1,0. Causa: na digitalização, o diâmetro do eixo filho no
ponto de inserção costuma ser igual ou maior que o do pai (25 nós só por um
filho, 10 por filho e continuação, 1 só pela continuação).

- Método: [PREREGISTRO.md](PREREGISTRO.md) (commit `169c07a`), código
  [alpha.py](alpha.py), saída [resultados.json](resultados.json).
- 81 eixos, 32 excluídos (24 porque o ponto mais próximo era o primeiro ponto
  de outro eixo, 8 porque era o último).

## Auditoria

Agente sem contexto (Claude Opus 5.5), operado pelo autor, leu só o
pré-registro e o CSV, implementou do zero e obteve os mesmos números. Apontou
ambiguidades do pré-registro, sem efeito na conclusão:

1. A busca do pai em "todos os outros eixos" faz eixos irmãos que nascem no
   mesmo ponto apontarem um para o outro; isso causa quase todas as 24
   exclusões. Restringir a eixos anteriores mudaria quais nós entram.
2. Índices k−1 e k+1 contados depois de remover as gemas (sem efeito aqui).
3. "Todos os diâmetros ≥ 1,0" inclui pai e continuação.
4. O grupo segue o tipo dos filhos; 6 nós "raiz" ficam no tronco.
5. Método dos quartis indefinido (irrelevante: todos +∞).
6. Unidade do diâmetro não declarada no arquivo.

Corrigir 1 depois de ver o resultado seria ajuste pós-hoc; se for feito, será
outro pré-registro. Mas a causa principal (filho ≥ pai na inserção) não depende
dele: o diâmetro na inserção parece registrar a base engrossada do ramo, não o
segmento. Medir α exige diâmetros tomados longe da junção, como no protocolo de
campo.
