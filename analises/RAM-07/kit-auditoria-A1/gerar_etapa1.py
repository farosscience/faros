"""Gera a versão do pré-registro entregue na etapa 1 do kit de auditoria da A1 da RAM-07.

O pré-registro integral (arquivo 6 do kit, cópia byte a byte de analises/RAM-07/PREREGISTRO.md)
cita o número de nós e de arestas do grafo, que o auditor calcula às cegas na etapa 1. Esses
números são retirados aqui e marcados [RETIRADO: ...]. Nada é acrescentado ao método. O
integral vai na etapa 2.

Cada trecho original precisa aparecer exatamente uma vez; se o integral mudar, o script falha
em vez de gerar uma versão errada. Uso, dentro desta pasta:

    python gerar_etapa1.py
"""
import sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ORIGEM = "RAM07-A1-6-PREREGISTRO-integral.md"
DESTINO = "RAM07-A1-1-PREREGISTRO-etapa1.md"

CABECALHO = (
    "> **Versão da etapa 1 do kit de auditoria (gerada por `gerar_etapa1.py`).** Este é o "
    "pré-registro da RAM-07 com um trecho retirado: o número de nós e de arestas do grafo, que "
    "você vai calcular. Está marcado como [RETIRADO: ...]. Nada foi acrescentado ao método; o "
    "texto integral é entregue na etapa 2. Os arquivos citados com caminho (`../RAM-06/...`, "
    "`../RAM-11/nulo_livre.py`, `AUDITORIA-desenho-v0.1.md`) não fazem parte do kit: as "
    "instruções que vêm com este arquivo dizem o que fazer no lugar deles.\n\n"
)

TROCAS = [
    ("(8.742 nós, 23.949 arestas, acíclico)", "([RETIRADO: número de nós e de arestas], acíclico)"),
]

# Nenhum resultado do autor pode sobrar na versão da etapa 1 (valores das métricas, contagens,
# aceitação). Os números do método (sementes, N, limiares) ficam.
PROIBIDOS = ["8.742", "8742", "23.949", "23949", "179", "193", "1072", "1.072", "0,0797", "1175",
             "1.175", "77918", "77.918", "69,3", "565", "2174", "2.174", "0,404", "zuimleo"]


def main():
    texto = (AQUI / ORIGEM).read_text(encoding="utf-8")
    for velho, novo in TROCAS:
        n = texto.count(velho)
        if n != 1:
            sys.exit(f"{ORIGEM}: trecho aparece {n} vezes (esperado 1): {velho!r}")
        texto = texto.replace(velho, novo)
    for p in PROIBIDOS:
        if p in texto:
            sys.exit(f"{DESTINO}: ainda contém {p!r}")
    (AQUI / DESTINO).write_text(CABECALHO + texto, encoding="utf-8")
    print("ok")


if __name__ == "__main__":
    main()
