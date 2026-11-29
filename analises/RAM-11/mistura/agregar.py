#!/usr/bin/env python3
"""RAM-11 T2: junta as partes, aplica o critério de mistura pré-registrado e grava resultados_mistura.json.
Roda mesmo com partes faltando: nesse caso registra o resultado como interrompido."""
import json, math
from pathlib import Path
from statistics import median
from scipy.stats import ks_2samp

AQUI = Path(__file__).resolve().parent
todas = [c for p in sorted(AQUI.glob("parte_*.json")) for c in json.loads(p.read_text(encoding="utf-8"))]
grupo = lambda f: sorted((c for c in todas if f(c)), key=lambda c: c["i"])
S1, S2 = grupo(lambda c: c["conjunto"] == "S1"), grupo(lambda c: c["conjunto"] == "S2")
S3A, S3B = grupo(lambda c: c.get("partida") == "S3A"), grupo(lambda c: c.get("partida") == "S3B")
contagens = {"S1": len(S1), "S2": len(S2), "S3A": len(S3A), "S3B": len(S3B)}
completo = contagens == {"S1": 100, "S2": 100, "S3A": 50, "S3B": 50}

col = lambda cs, pt, e: [c["pontos"][pt][e] for c in cs]
def pct(v, p):
    x = sorted(v); h = (len(x) - 1) * p; lo, hi = math.floor(h), math.ceil(h)
    return x[lo] + (x[hi] - x[lo]) * (h - lo)
def ks(a, apt, b, bpt, ests):
    return {e: ks_2samp(col(a, apt, e), col(b, bpt, e)).pvalue for e in ests}

res = {"contagens": contagens, "completo": completo}
if not completo:
    res["conclusao_T1"] = "interrompido: partes faltando; nenhuma conclusão sobre a mistura"
else:
    t1 = {r["i"]: r for r in json.loads((AQUI.parent / "resultados.json").read_text(encoding="utf-8"))["nulos"]}
    res["integridade_S1_10m_igual_T1"] = all(
        c["pontos"]["10m"]["omega"] == t1[c["i"]]["omega"] and c["pontos"]["10m"]["fecho"] == t1[c["i"]]["fecho"]
        and abs(c["pontos"]["10m"]["R_b"] - t1[c["i"]]["R_b"]) < 1e-12 for c in S1)
    crit = {"S1_10m_vs_S2_20m": ks(S1, "10m", S2, "20m", ("R_b", "fecho")),
            "S1_10m_vs_S3A_10m": ks(S1, "10m", S3A, "10m", ("R_b", "fecho")),
            "S1_10m_vs_S3B_10m": ks(S1, "10m", S3B, "10m", ("R_b", "fecho"))}
    passou = all(p >= 0.01 for d in crit.values() for p in d.values())
    res.update({
        "criterio_principal_ks": crit,
        "mistura_10m_suficiente": passou,
        "conclusao_T1": ("integridade falhou: S1 em 10m não reproduz a T1" if not res["integridade_S1_10m_igual_T1"]
                         else "não refutada pelo teste de mistura" if passou else "inconclusiva (mistura insuficiente em 10m)"),
        "relato_sem_efeito": {
            "omega_S1_10m_vs_S2_20m": ks(S1, "10m", S2, "20m", ("omega",))["omega"],
            "omega_S1_10m_vs_S3A_10m": ks(S1, "10m", S3A, "10m", ("omega",))["omega"],
            "omega_S1_10m_vs_S3B_10m": ks(S1, "10m", S3B, "10m", ("omega",))["omega"],
            "S3A_vs_S3B_10m": ks(S3A, "10m", S3B, "10m", ("R_b", "fecho", "omega")),
            "S1_5m_vs_S2_20m": ks(S1, "5m", S2, "20m", ("R_b", "fecho", "omega")),
        },
        "partidas_S3_fecho_mediano": {"S3A": median(c["partida_stats"]["fecho"] for c in S3A),
                                      "S3B": median(c["partida_stats"]["fecho"] for c in S3B)},
        "medianas_10m": {g: {"R_b": median(col(cs, "10m", "R_b")), "fecho": median(col(cs, "10m", "fecho"))}
                         for g, cs in (("S1", S1), ("S3A", S3A), ("S3B", S3B))},
        "evolucao_S2": {pt: {"R_b_mediana": median(col(S2, pt, "R_b")), "fecho_mediana": median(col(S2, pt, "fecho")),
                             "retencao_mediana": median(col(S2, pt, "retencao"))} for pt in ("1m", "2m", "5m", "10m", "20m")},
    })
    real = {"omega": 7, "R_b": 3.5550829449345085}
    sens = {}
    for e in ("omega", "R_b"):
        v = col(S2, "20m", e); lo, hi = pct(v, 0.0125), pct(v, 0.9875)
        sens[e] = {"intervalo_97_5": [lo, hi], "fora": not (lo <= real[e] <= hi),
                   "abaixo": sum(x < real[e] for x in v) / len(v), "acima": sum(x > real[e] for x in v) / len(v)}
    res["sensibilidade_regra_RAM06_em_S2_20m"] = sens
(AQUI / "resultados_mistura.json").write_text(json.dumps({"resumo": res, "cadeias": todas}, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
