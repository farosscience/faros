#!/usr/bin/env python3
"""RAM-11 T3: junta as partes, aplica o diagnóstico de estabilização e a regra de decisão pré-registrados
e grava resultados_estabilizacao.json. Roda mesmo com partes faltando: nesse caso registra 'interrompido'."""
import json, math, os
from pathlib import Path
from statistics import median
from scipy.stats import fisher_exact, ks_2samp

AQUI = Path(__file__).resolve().parent
N = 200
PONTOS = ("5m", "10m", "20m")
REAL = {"omega": 7, "R_b": 3.5550829449345085}

todas = [c for p in sorted(AQUI.glob("parte_*.json")) for c in json.loads(p.read_text(encoding="utf-8"))]
grupo = lambda nome: sorted((c for c in todas if c["conjunto"] == nome), key=lambda c: c["i"])
L, XA, XB = grupo("L"), grupo("XA"), grupo("XB")
contagens = {"L": len(L), "XA": len(XA), "XB": len(XB)}
completo = all(v == N for v in contagens.values()) and all(
    [c["i"] for c in g] == list(range(N)) for g in (L, XA, XB))

col = lambda cs, pt, e: [c["pontos"][pt][e] for c in cs]


def pct(v, p):
    x = sorted(v); h = (len(x) - 1) * p; lo, hi = math.floor(h), math.ceil(h)
    return x[lo] + (x[hi] - x[lo]) * (h - lo)


def ks(a, apt, b, bpt, ests=("R_b", "fecho")):
    return {e: ks_2samp(col(a, apt, e), col(b, bpt, e)).pvalue for e in ests}


def fisher_omega7(a, apt, b, bpt):
    """Fisher exato bilateral na tabela 2 x 2 de nulos com Ω >= 7 contra Ω < 7."""
    x, y = col(a, apt, "omega"), col(b, bpt, "omega")
    s, t = sum(v >= 7 for v in x), sum(v >= 7 for v in y)
    return fisher_exact([[s, len(x) - s], [t, len(y) - t]]).pvalue


def regra(cs, pt):
    out = {}
    for e in ("omega", "R_b"):
        v = col(cs, pt, e); lo, hi = pct(v, 0.0125), pct(v, 0.9875)
        out[e] = {"intervalo_97_5": [lo, hi], "fora": not (lo <= REAL[e] <= hi),
                  "abaixo": sum(x < REAL[e] for x in v) / len(v), "igual": sum(x == REAL[e] for x in v) / len(v),
                  "acima": sum(x > REAL[e] for x in v) / len(v)}
    out["resposta"] = "sim, difere" if out["omega"]["fora"] or out["R_b"]["fora"] else "não"
    return out


res = {"contagens": contagens, "completo": completo, "commit": os.environ.get("GITHUB_SHA")}
if not completo:
    res["conclusao"] = "interrompido: partes faltando; nenhuma conclusão"
else:
    diag = {}
    for pt in PONTOS:
        testes = {}
        for nome, a, b, bpt in (("XA_vs_L40", XA, L, "40m"), ("XB_vs_L40", XB, L, "40m"), ("XA_vs_XB", XA, XB, pt),
                                ("L0a99_vs_L100a199_40", L[:100], L[100:], "40m")):
            testes[nome] = ks(a, pt, b, bpt)
            testes[nome]["omega_ge_7_fisher"] = fisher_omega7(a, pt, b, bpt)
        diag[pt] = {"testes": testes, "passa": all(p >= 0.01 for d in testes.values() for p in d.values())}
    k_estrela = None
    for idx, pt in enumerate(PONTOS):
        if all(diag[q]["passa"] for q in PONTOS[idx:]):
            k_estrela = pt
            break
    res["diagnostico"] = diag
    res["k_estrela"] = k_estrela
    res["relato_T1_10m"] = ("apoio: 10 x m está no ou depois de k*" if k_estrela in ("5m", "10m")
                            else "10 x m está antes de k*" if k_estrela == "20m"
                            else "sem k*")
    if k_estrela is None:
        res["resposta_T3"] = "inconclusivo: o diagnóstico não indicou estabilização até 20 x m"
    else:
        res["regra_RAM06_L40_primeiros_100"] = regra(L[:100], "40m")
        res["resposta_T3"] = res["regra_RAM06_L40_primeiros_100"]["resposta"]
    res["relato_sem_efeito"] = {
        "omega_mesmos_testes": {pt: {"XA_vs_L40": ks(XA, pt, L, "40m", ("omega",))["omega"],
                                     "XB_vs_L40": ks(XB, pt, L, "40m", ("omega",))["omega"],
                                     "XA_vs_XB": ks(XA, pt, XB, pt, ("omega",))["omega"],
                                     "L0a99_vs_L100a199_40": ks(L[:100], pt, L[100:], "40m", ("omega",))["omega"]}
                                for pt in PONTOS},
        "L_k_vs_L40_mesmas_cadeias": {pt: ks(L, pt, L, "40m", ("R_b", "fecho", "omega")) for pt in PONTOS},
        "regra_RAM06_L40_todas_200": regra(L, "40m"),
        "trocas_aceitas_medianas": {g: {pt: median(col(cs, pt, "aceitas")) for pt in cs[0]["pontos"]}
                                    for g, cs in (("L", L), ("XA", XA), ("XB", XB))},
        "regra_RAM06_L10_primeiros_100": regra(L[:100], "10m"),
        "partida_fecho_mediano": {g: median(c["partida_stats"]["fecho"] for c in cs) for g, cs in (("XA", XA), ("XB", XB))},
        "partida_R_b_mediano": {g: median(c["partida_stats"]["R_b"] for c in cs) for g, cs in (("XA", XA), ("XB", XB))},
        "medianas": {g: {pt: {"R_b": median(col(cs, pt, "R_b")), "fecho": median(col(cs, pt, "fecho")),
                              "retencao": median(col(cs, pt, "retencao"))} for pt in cs[0]["pontos"]}
                     for g, cs in (("L", L), ("XA", XA), ("XB", XB))},
    }
(AQUI / "resultados_estabilizacao.json").write_text(
    json.dumps({"resumo": res, "cadeias": todas}, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
