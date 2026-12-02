#!/usr/bin/env python3
"""RAM-11 T3: exporta os parte_*.json (600 cadeias) para uma tabela CSV, usada no kit de auditoria.

Uma linha por cadeia e ponto. Ponto "partida" = estatísticas do grafo de partida (em L, o original).
Não calcula nada: só copia os campos gravados pelo Actions. Uso: python exportar_tabela.py SAIDA.csv
"""
import csv, json, sys
from pathlib import Path

AQUI = Path(__file__).resolve().parent
ORDEM = {"L": 0, "XA": 1, "XB": 2}
todas = [c for p in sorted(AQUI.glob("parte_*.json")) for c in json.loads(p.read_text(encoding="utf-8"))]
todas.sort(key=lambda c: (ORDEM[c["conjunto"]], c["i"]))
assert len(todas) == 600

with open(sys.argv[1], "w", newline="", encoding="utf-8") as f:
    w = csv.writer(f, lineterminator="\n")
    w.writerow(["conjunto", "i", "semente_cadeia", "ponto", "tentativas", "aceitas",
                "omega", "R_b", "fecho", "retencao", "N_k"])
    for c in todas:
        p = c["partida_stats"]
        w.writerow([c["conjunto"], c["i"], c["semente"], "partida", 0, "", p["omega"], repr(p["R_b"]),
                    p["fecho"], "", " ".join(map(str, p["N_k"]))])
        for nome, r in c["pontos"].items():
            w.writerow([c["conjunto"], c["i"], c["semente"], nome, r["tentativas"], r["aceitas"], r["omega"],
                        repr(r["R_b"]), r["fecho"], repr(r["retencao"]), " ".join(map(str, r["N_k"]))])
