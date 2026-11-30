"""RAM-07: agrega as partes, mede o real e aplica o teste do PREREGISTRO.md v0.2."""
import json, statistics, sys
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI)); sys.path.insert(0, str(AQUI.parent / "RAM-11"))
from medir import carregar  # noqa: E402
from metricas import medir  # noqa: E402
from rodar import N, N_EXTRA  # noqa: E402
M = ["M1", "M2", "M3", "M4", "M5", "M6"]

def main():
    res, xa = {}, set()
    for f in sorted((AQUI / "partes").glob("parte_*.json")):
        d = json.load(open(f)); xa.add(d["x_aceitas"])
        for r in d["resultados"]:
            res[(r["tipo"], r["i"])] = r
    faltam = [f"nulo:{i}" for i in range(N) if ("nulo", i) not in res] + \
             [f"extra:{i}" for i in range(N_EXTRA) if ("extra", i) not in res]
    if faltam:
        print("INCOMPLETO; reexecutar:", ",".join(faltam)); sys.exit(1)
    assert len(xa) == 1, "x* diferente entre partes"
    _, ar, _ = carregar(); n = 1 + max(max(e) for e in ar)
    real = medir(n, ar)
    nulos = [res[("nulo", i)] for i in range(N)]
    extras = [res[("extra", i)] for i in range(N_EXTRA)]
    out = {"real": real, "x_aceitas": xa.pop(), "N": N, "metricas": {}}
    ps = {}
    for k in M:
        if real[k] is None or any(r[k] is None for r in nulos):
            ps[k] = 1.0; out["metricas"][k] = {"nota": "variância zero"}; continue
        v = [r[k] for r in nulos]; s = sorted(v)
        le = 1 + sum(x <= real[k] for x in v); ge = 1 + sum(x >= real[k] for x in v)
        p = min(1.0, 2 * min(le, ge) / (N + 1)); ps[k] = p
        q = lambda f: s[round(f * (N - 1))]
        dp = statistics.pstdev(v)
        me = statistics.median(r[k] for r in extras)
        out["metricas"][k] = {"real": real[k], "mediana_nulos": statistics.median(v), "p2.5": q(0.025), "p97.5": q(0.975),
                              "n_le": le - 1, "n_ge": ge - 1, "p": p, "direcao": "acima" if ge < le else "abaixo",
                              "mediana_extra_10m": me, "deslocamento_em_dp": (abs(me - statistics.median(v)) / dp) if dp else 0.0}
    ordem = sorted(ps, key=ps.get); passa = {}
    for j, k in enumerate(ordem):
        lim = 0.05 / (len(M) - j)
        if ps[k] <= lim and all(passa.get(o, True) for o in ordem[:j]):
            passa[k] = True
        else:
            for o in ordem[j:]: passa[o] = False
            break
    for k in M:
        if k in out["metricas"]: out["metricas"][k]["passa_holm"] = passa.get(k, False)
    aceit = statistics.mean(r["aceitas"] / r["tentativas"] for r in nulos)
    duvidosa = aceit < 0.5 or any(out["metricas"][k].get("deslocamento_em_dp", 0) > 0.5 for k in M)
    algum = any(passa.get(k, False) for k in M)
    out.update(aceitacao_media=aceit, mistura_duvidosa=duvidosa,
               resposta="sim" if algum else ("inconclusivo" if duvidosa else "não para esta lista"))
    json.dump(out, open(AQUI / "resultados.json", "w"), indent=1)
    print(json.dumps({k: out[k] for k in ("resposta", "aceitacao_media", "mistura_duvidosa")}))

if __name__ == "__main__":
    main()
