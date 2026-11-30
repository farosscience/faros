"""Piloto MAN-01: alfa por no na muda TF_05 (segue PREREGISTRO.md)."""
import csv, json, math, statistics, sys

def ler(caminho):
    eixos, atual = [], None
    for r in csv.DictReader(open(caminho, encoding="utf-8")):
        if r["code1"] == "apbud":
            continue
        if r["Topo"].startswith("*^") or atual is None:
            atual = {"tipo": r["code1"], "pts": []}
            eixos.append(atual)
        atual["pts"].append((float(r["X"]), float(r["Y"]), float(r["Z"]), float(r["diameter"])))
    return [e for e in eixos if e["pts"]]

def alfa(dp, filhos):
    if any(f >= dp for f in filhos):
        return math.inf
    g = lambda a: sum((f / dp) ** a for f in filhos) - 1
    lo, hi = 0.1, 10.0
    while g(hi) > 0:
        hi *= 2
    if g(lo) < 0:
        return lo  # nao ocorre com 2+ filhos menores que o pai e soma>1 em a=0.1
    for _ in range(200):
        m = (lo + hi) / 2
        lo, hi = (m, hi) if g(m) > 0 else (lo, m)
    return (lo + hi) / 2

def resumo(v):
    if not v:
        return {"n": 0}
    s = sorted(v)
    q = lambda p: s[min(len(s) - 1, int(p * (len(s) - 1) + 0.5))]
    return {"n": len(s), "mediana": statistics.median(s), "q1": q(0.25), "q3": q(0.75),
            "sem_solucao": sum(math.isinf(x) for x in s) / len(s)}

def main(caminho):
    eixos = ler(caminho)
    nos, excluidos = {}, []
    for i, e in enumerate(eixos[1:], 1):
        p0 = e["pts"][0]
        best = None
        for j, o in enumerate(eixos):
            if j == i:
                continue
            for k, p in enumerate(o["pts"]):
                d = math.dist(p0[:3], p[:3])
                if best is None or d < best[0]:
                    best = (d, j, k)
        d, j, k = best
        if d > 5 or k == 0 or k == len(eixos[j]["pts"]) - 1:
            excluidos.append({"eixo": i, "dist": round(d, 2), "k": k})
            continue
        nos.setdefault((j, k), []).append(i)
    saida = []
    for (j, k), filhos in nos.items():
        pai = eixos[j]["pts"]
        dp, dcont = pai[k - 1][3], pai[k + 1][3]
        ds = [dcont] + [eixos[f]["pts"][0][3] for f in filhos]
        tipos = {eixos[f]["tipo"] for f in filhos}
        grupo = "raiz" if tipos == {"rt"} else "copa" if tipos <= {"br", "mainst"} else "misto"
        saida.append({"pai_eixo": j, "k": k, "grupo": grupo, "d_pai": dp, "d_filhos": ds,
                      "alfa": alfa(dp, ds), "todos_ge_1": min([dp] + ds) >= 1.0})
    res = {"eixos": len(eixos), "excluidos": excluidos, "nos": saida, "resumo": {}}
    for g in ("copa", "raiz", "misto"):
        v = [n["alfa"] for n in saida if n["grupo"] == g]
        v1 = [n["alfa"] for n in saida if n["grupo"] == g and n["todos_ge_1"]]
        res["resumo"][g] = {"todos": resumo(v), "diametros_ge_1": resumo(v1)}
    json.dump(res, open("resultados.json", "w"), indent=1, default=str)
    print(json.dumps({"eixos": len(eixos), "excluidos": len(excluidos), "nos": len(saida), "resumo": res["resumo"]}, indent=1, default=str))

if __name__ == "__main__":
    main(sys.argv[1] if len(sys.argv) > 1 else "TF_05_Adjusted.csv")
