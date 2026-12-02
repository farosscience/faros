"""Gera as versões dos pré-registros entregues na etapa 1 do kit da T3 da RAM-11.

Os pré-registros integrais (arquivos 6 e 7 do kit, cópias byte a byte dos registros
congelados) citam números do autor: Ω e R_b do grafo real, m, e resultados de tentativas
anteriores (T1, T2, RAM-07). Na etapa 1 o auditor calcula esses números às cegas, então
eles são retirados aqui. Cada trecho retirado é substituído por uma marca [RETIRADO: ...]
que diz o que saiu. Nada é acrescentado ao método. Os integrais vão na etapa 2.

Cada trecho original precisa aparecer exatamente uma vez; se o integral mudar, o script
falha em vez de gerar uma versão errada. Uso, dentro desta pasta:

    python gerar_etapa1.py
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent

CABECALHO = (
    "> **Versão da etapa 1 do kit de auditoria (gerada por `gerar_etapa1.py`).** Este é o "
    "pré-registro {qual} com trechos retirados: os números do autor que você vai calcular "
    "às cegas (Ω e R_b do grafo real, o número de arestas m) e os números e respostas de "
    "tentativas anteriores. Ficam os motivos do método (por exemplo, por que o diagnóstico da T1 "
    "não servia), os tempos de execução e o histórico de revisão do desenho. Cada trecho retirado está marcado como [RETIRADO: ...]. Nada foi "
    "acrescentado ao método; {extra}o texto integral é entregue na etapa 2. Onde aparece "
    "Ω_real ou R_b_real, leia: o valor que você calcula no grafo real.\n\n"
)

T3 = {
    "origem": "RAM11-T3-6-PREREGISTRO-T3-integral.md",
    "destino": "RAM11-T3-1-PREREGISTRO-T3-etapa1.md",
    "qual": "da T3",
    "extra": "os links do GitHub Actions foram atualizados para o endereço atual do repositório; ",
    "trocas": [
        (
            "- **T1 da RAM-11:** resposta \"não\"; Ω = 7 dentro de [5, 7] só por empate com o limite "
            "(70% dos nulos abaixo, nenhum acima); R_b dentro de [3,14; 4,50].\n"
            "- **T2 da RAM-11:** seis KS com p de 0,078 a 0,804; o p mais baixo foi o do fecho entre "
            "10 × m e 20 × m (0,078). Partidas S3A e S3B de fecho mediano 5.695 e 1.080.\n"
            "- **RAM-07 (mesma cadeia, mesmo grafo, outras partidas e outras métricas):** entre 5 × m "
            "e 10 × m, as medianas das seis métricas se deslocaram na mesma direção (M3, dependências "
            "transitivas médias, parente do fecho, a 0,46 desvio-padrão, perto do limite de 0,5 "
            "daquele diagnóstico). É indício prévio de deriva em 5 × m.\n",
            "- [RETIRADO: três itens com os resultados já publicados da T1 e da T2 da RAM-11 e da "
            "RAM-07 (respostas, intervalos, valores de p, medianas e um indício de deriva em 5 × m).]\n",
        ),
        ("m = 23.949 arestas.", "m = número de arestas [RETIRADO: o valor]."),
        (
            " (na T2, medianas de 5.695 e 1.080, contra 2.899,5 dos nulos da T1)",
            " [RETIRADO: as medianas de fecho dessas partidas na T2 e a dos nulos da T1]",
        ),
        (
            "na tabela 2 × 2 de nulos com Ω ≥ 7 contra Ω < 7. É a fração que decide a regra "
            "(Ω real = 7 está no limite superior);",
            "na tabela 2 × 2 de nulos com Ω ≥ Ω_real contra Ω < Ω_real [RETIRADO: o valor de "
            "Ω_real]. É a fração que decide a regra [RETIRADO: onde Ω_real fica em relação ao "
            "intervalo];",
        ),
        (
            "se Ω = 7 ou R_b = 3,555 do Mathlib cair fora",
            "se Ω_real ou R_b_real do Mathlib [RETIRADO: os dois valores] cair fora",
        ),
        ("O Fisher em Ω ≥ 7 só detecta", "O Fisher em Ω ≥ Ω_real só detecta"),
        (
            "https://github.com/zuimleo/faros/actions/runs/46220391684",
            "https://github.com/farosscience/faros/actions/runs/46220391684",
        ),
        (
            "https://github.com/zuimleo/faros/actions/runs/46506665821",
            "https://github.com/farosscience/faros/actions/runs/46506665821",
        ),
    ],
}

T1 = {
    "origem": "RAM11-T3-7-PREREGISTRO-T1-integral.md",
    "destino": "RAM11-T3-2-PREREGISTRO-T1-etapa1.md",
    "qual": "da T1",
    "extra": "",
    "trocas": [
        (
            "aceitação (67%), fração de arestas originais que sobram (0,6%),",
            "aceitação [RETIRADO: o valor], fração de arestas originais que sobram "
            "[RETIRADO: o valor],",
        ),
        (
            "Os valores do Mathlib real já são conhecidos de RAM-06 (Ω = 7, R_b = 3,555).",
            "Os valores do Mathlib real já são conhecidos de RAM-06 [RETIRADO: Ω_real e R_b_real].",
        ),
        (", 23.949 arestas)", ") [RETIRADO: o número de arestas]"),
        (
            " Em RAM-06 essas duas ordens fixas davam distribuições nulas opostas.",
            " [RETIRADO: o que essas duas ordens fixas davam em RAM-06]",
        ),
    ],
}


def gerar(spec):
    texto = (AQUI / spec["origem"]).read_text(encoding="utf-8")
    for velho, novo in spec["trocas"]:
        n = texto.count(velho)
        if n != 1:
            sys.exit(f"{spec['origem']}: trecho aparece {n} vezes (esperado 1): {velho[:60]!r}")
        texto = texto.replace(velho, novo)
    cab = CABECALHO.format(qual=spec["qual"], extra=spec["extra"])
    (AQUI / spec["destino"]).write_text(cab + texto, encoding="utf-8")
    return texto


if __name__ == "__main__":
    import re

    saidas = [gerar(T3), gerar(T1)]
    # Conferência: nenhum dos números do autor sobra na versão da etapa 1.
    proibidos = ["3,555", "3.555", "23.949", "23949", "Ω = 7", "Ω ≥ 7", "[5, 7]", "zuimleo"]
    for spec, texto in zip([T3, T1], saidas):
        for p in proibidos:
            if p in texto:
                sys.exit(f"{spec['destino']}: ainda contém {p!r}")
    print("ok")
