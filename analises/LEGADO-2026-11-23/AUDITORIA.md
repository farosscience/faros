# Auditoria independente de 23/11/2026 (legado)

Cópia da seção "Auditoria independente (23/11/2026)" do documento de trabalho do Projeto
Ramificação, exportada em 01/12/2026 porque o documento original não é público. Texto
copiado sem mudanças, exceto uma menção ao autor pelo nome, trocada por "o autor". É a auditoria `AU1`
(protocolo `legado`) das entradas RAM-01, RAM-02, RAM-04, RAM-05 e RAM-06: feita por um agente
sem contexto operado pelo próprio autor, antes do protocolo Faros. Não sobe nível nem decide
estado. Algumas conclusões abaixo foram revistas depois (por exemplo, a frase sobre a
previsão do Teórico "confirmada no Mathlib" foi restrita na RAM-10 em 01/12/2026, e a RAM-07
achou 6 métricas em que o Mathlib difere do nulo).

---

Regra da frota, pedida pelo autor: todo resultado passa por um auditor que não sabe nada do
projeto, recebe só as afirmações e os arquivos, e reproduz tudo com código próprio. Nesta
rodada, **nenhum dos três resultados sobreviveu como foi escrito.** Os números se reproduzem;
as interpretações não.

| Afirmação | Veredito do auditor | Por quê |
| --- | --- | --- |
| Mathlib: ramificação especial e reuso 3× maior que o acaso | **Não se sustenta** | Um modelo nulo justo, que preserva também quantas vezes cada arquivo é importado, dá exatamente a mesma estrutura (ordem 7, razão 3,42). O "α do fecho" mede sobreposição, não conservação, e muda com a regra de construção da árvore (5,1 a 7,2). Havia ainda exclusão silenciosa de nós com α > 50 |
| Árvores: regra de Leonardo com α ≈ 2 | **Não se sustenta** | Contando as bifurcações descartadas (filho mais grosso que o pai), as medianas sobem para 2,6–3,7. Medindo o diâmetro junto da bifurcação, 2,9–4,2. A faixa 3,1–3,9 do raio da nuvem é sobretudo viés da janela de medição |
| Árvores: seiva vence vento | **Com ressalvas fortes** | Vale no agregado, mas são efetivamente 5 árvores por espécie, com 2 de 5 contrárias ou empatadas. No carvalho o momento vence. Os dois preditores são quase colineares, então o teste não separa as hipóteses |
| Vento: bordos expostos contra abrigados, inconclusivo | **Com ressalvas** | Os números conferem. Mas o descarte de bifurcações difere entre grupos (23% contra 13%); incluídas, aparece diferença. A tendência do R² muda de sinal se calculada por árvore. E o teste confunde vento com tamanho e luz, e usa o braço da gravidade, não o do vento. Diferenças em α maiores que ~0,35 podem ser descartadas |

**O que sobrou de sólido**

- A forma de árvore e as leis de Horton aparecem em quase qualquer estrutura hierárquica, inclusive aleatória. A previsão do Teórico (hipótese do "nulo estatístico") se confirmou no Mathlib.
- Medir a regra de Leonardo com escaneamento a laser é difícil: o resultado depende de como se mede o diâmetro e do que se faz com as bifurcações impossíveis. Qualquer trabalho sério precisa declarar essas escolhas antes de olhar os dados.

**Próximos passos revisados**

- [ ] Pré-registrar, antes de rodar: janela de medição do diâmetro, tratamento das bifurcações sem solução e modelo nulo.
- [ ] Refazer o raio pela nuvem com janela mais apertada, que o auditor mostrou não ter viés.
- [ ] Provas: só vale continuar se houver uma métrica que um nulo preservando os graus não reproduza.
