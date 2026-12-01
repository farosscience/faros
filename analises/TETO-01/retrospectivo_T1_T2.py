# -*- coding: utf-8 -*-
"""
Testes retrospectivos dos Teoremas 1 e 2 (Relis Mortal) - Open-Meteo x Polymarket, mar-out/2026.
Reproduz os testes pré-registrados em 22/10/2026 (Teorema 2) e 23/10/2026 (Teorema 1).

Uso:  python retrospectivo_T1_T2.py
Requer só Python 3.8+ (biblioteca padrão) e internet. Leva ~3-6 minutos.
Saídas: resultados_retrospectivo.json e dados_retrospectivo.csv (na mesma pasta).

Previsão = média simples ECMWF (ecmwf_ifs025) + GFS (gfs_seamless) + ICON (icon_seamless),
previsão da véspera (Open-Meteo Previous Runs, temperature_2m_previous_day1), máxima diária
= maior valor horário no dia LOCAL. Resultado real = faixa vencedora da Polymarket (inteiro, °C).
Métrica principal: razão RMSE²/σ²_sys da média BRUTA (ddof 0). R² = 1 - razão.
IC 95%: bootstrap em blocos móveis de 7 dias. Classe: "R2 NEGATIVO" se IC inferior > 1,
"positivo" se IC superior < 1, senão "inconclusivo".

Teorema 1: P*(rho,beta) = integral_0^1 [Phi((1-f-beta)/rho) - Phi((-f-beta)/rho)] df, com rho = desvio do
erro (ddof 0) / 1 °C e beta = viés / 1 °C. Acerto = média arredondada (x,5 para cima) igual à faixa vencedora.
H1: P* dentro do IC 95% do acerto (sucesso: >= 7 de 9). H2: Spearman(acerto, P*) >= 0,7.
H3: acerto da previsão corrigida (viés dos 30 dias anteriores, mín. 8) não supera P*(rho_corr, 0) além do IC.
H4: onde a curtose em excesso do erro > 1, direção de (acerto - P*).
"""
import json, re, sys, csv, math, random, time, urllib.request, urllib.parse
from datetime import date, timedelta
from concurrent.futures import ThreadPoolExecutor

try:
    sys.stdout.reconfigure(encoding="utf-8")
except Exception:
    pass

END = date(2026, 10, 21)
CITIES = {  # nome: (lat, lon, fuso, início pré-registrado, slug Polymarket, grupo)
    "Singapura":        (1.3592, 103.9894, "Asia/Singapore",      date(2026, 3, 13), "singapore",    "T2"),
    "Kuala Lumpur":     (2.7456, 101.7099, "Asia/Kuala_Lumpur",   date(2026, 4, 3),  "kuala-lumpur", "T2"),
    "Cidade do Panamá": (8.9734, -79.5556, "America/Panama",      date(2026, 6, 1),  "panama-city",  "T2"),
    "Manila":           (14.5086, 121.0194, "Asia/Manila",        date(2026, 4, 15), "manila",       "T2"),
    "Cidade do México": (19.4363, -99.0721, "America/Mexico_City", date(2026, 6, 1), "mexico-city",  "T2"),
    "Beijing":          (40.0801, 116.5846, "Asia/Shanghai",      date(2026, 2, 1),  "beijing",      "contraste"),
    "Tóquio":           (35.5533, 139.7811, "Asia/Tokyo",         date(2026, 2, 1),  "tokyo",        "contraste"),
    "São Paulo":        (-23.4356, -46.4731, "America/Sao_Paulo", date(2026, 2, 1),  "sao-paulo",    "contraste"),
    "Madrid":           (40.4719, -3.5626, "Europe/Madrid",       date(2026, 2, 1),  "madrid",       "contraste"),
}
MODELS = ["ecmwf_ifs025", "gfs_seamless", "icon_seamless"]
MONTHS = ["january", "february", "march", "april", "may", "june", "july",
          "august", "september", "october", "november", "december"]
UA = {"User-Agent": "Mozilla/5.0 (retrospectivo_T2.py; pesquisa academica)"}


def get_json(url, tries=4):
    for k in range(tries):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=40) as r:
                return json.loads(r.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            if e.code == 429:
                time.sleep(3 + 2 * k)
                continue
            if k == tries - 1:
                raise
            time.sleep(1.5)
        except Exception:
            if k == tries - 1:
                raise
            time.sleep(1.5)


# ---------------------------------------------------------------- previsões
def forecasts(lat, lon, tz):
    q = urllib.parse.urlencode({
        "latitude": lat, "longitude": lon, "hourly": "temperature_2m_previous_day1",
        "models": ",".join(MODELS), "start_date": "2026-02-01", "end_date": END.isoformat(),
        "timezone": tz})
    j = get_json("https://previous-runs-api.open-meteo.com/v1/forecast?" + q)
    h = j["hourly"]
    by = {}
    for i, t in enumerate(h["time"]):
        d = t[:10]
        by.setdefault(d, [[], [], []])
        for m, model in enumerate(MODELS):
            v = h["temperature_2m_previous_day1_" + model][i]
            if v is not None:
                by[d][m].append(v)
    out = {}
    for d, arrs in by.items():
        out[d] = [max(a) if len(a) >= 20 else None for a in arrs]
    return out, (j.get("latitude"), j.get("longitude"))


# ---------------------------------------------------------------- resultados
def winner_for(slug, d):
    base = f"highest-temperature-in-{slug}-on-{MONTHS[d.month - 1]}-{d.day}"
    for s in (f"{base}-{d.year}", base):
        ev = get_json("https://gamma-api.polymarket.com/events?slug=" + s)
        if ev:
            e = ev[0]
            if not e.get("closed"):
                return None
            for mk in e.get("markets", []):
                try:
                    pr = json.loads(mk.get("outcomePrices", "[]"))
                    if pr and float(pr[0]) > 0.99:
                        return mk.get("groupItemTitle")
                except Exception:
                    pass
            return None
    return None


def winners(slug, start):
    days = []
    d = start
    while d <= END:
        days.append(d)
        d += timedelta(days=1)
    with ThreadPoolExecutor(max_workers=6) as ex:
        res = list(ex.map(lambda x: (x.isoformat(), winner_for(slug, x)), days))
    return [(d, w) for d, w in res if w]


# ---------------------------------------------------------------- estatística
def mean(a):
    return sum(a) / len(a)


def stats(rows):
    e = [r["f"] - r["y"] for r in rows]
    y = [r["y"] for r in rows]
    my = mean(y)
    rmse = math.sqrt(mean([x * x for x in e]))
    s = math.sqrt(mean([(v - my) ** 2 for v in y]))  # ddof 0
    return {"n": len(e), "vies": mean(e), "rmse": rmse, "sigma": s, "razao": rmse ** 2 / s ** 2}


def block_bootstrap(rows, B=4000, L=7, seed=2026):
    rnd = random.Random(seed)
    n = len(rows)
    out = []
    for _ in range(B):
        sample = []
        while len(sample) < n:
            st = rnd.randrange(0, n - L + 1)
            sample.extend(rows[st:st + L])
        out.append(stats(sample[:n])["razao"])
    out.sort()
    return out[int(0.025 * B)], out[int(0.975 * B)]


def spearman(a, b):
    def rank(v):
        order = sorted(range(len(v)), key=lambda i: v[i])
        r = [0] * len(v)
        for k, i in enumerate(order):
            r[i] = k + 1
        return r
    ra, rb = rank(a), rank(b)
    n = len(a)
    d2 = sum((x - y) ** 2 for x, y in zip(ra, rb))
    return 1 - 6 * d2 / (n * (n * n - 1))


def phi(x):
    return 0.5 * (1 + math.erf(x / math.sqrt(2)))


def pstar(rho, beta, steps=4000):
    # integral por Simpson em f de 0 a 1
    h = 1.0 / steps
    tot = 0.0
    for i in range(steps + 1):
        f = i * h
        v = phi((1 - f - beta) / rho) - phi((-f - beta) / rho)
        w = 1 if i in (0, steps) else (4 if i % 2 else 2)
        tot += w * v
    return tot * h / 3


def round_half_up(x):
    return math.floor(x + 0.5)


def block_bootstrap_mean(vals, B=4000, L=7, seed=2027):
    rnd = random.Random(seed)
    n = len(vals)
    out = []
    for _ in range(B):
        sample = []
        while len(sample) < n:
            st = rnd.randrange(0, n - L + 1)
            sample.extend(vals[st:st + L])
        out.append(sum(sample[:n]) / n)
    out.sort()
    return out[int(0.025 * B)], out[int(0.975 * B)]


def err_stats(e):
    m = mean(e)
    var = mean([(x - m) ** 2 for x in e])
    m4 = mean([(x - m) ** 4 for x in e])
    return m, math.sqrt(var), m4 / var ** 2 - 3  # viés, desvio (ddof 0), curtose em excesso


CENS = re.compile(r"or (higher|above|below|lower)", re.I)


def analyse(city, fc, wins, start):
    rows, cens_rows, miss = [], [], 0
    for d, w in wins:
        if d < start.isoformat() or d > END.isoformat():
            continue
        m = re.search(r"-?\d+", w)
        if not m:
            continue
        y = int(m.group())
        mods = fc.get(d, [None, None, None])
        if any(v is None for v in mods):
            miss += 1
            continue
        row = {"d": d, "y": y, "f": mean(mods), "m": mods, "cens": bool(CENS.search(w)), "label": w}
        (cens_rows if row["cens"] else rows).append(row)
    rows.sort(key=lambda r: r["d"])
    st = stats(rows)
    lo, hi = block_bootstrap(rows)
    classe = "R2 NEGATIVO" if lo > 1 else ("positivo" if hi < 1 else "inconclusivo")
    sens = stats(rows + cens_rows)["razao"]
    per_model = [stats([{"y": r["y"], "f": r["m"][q]} for r in rows]) for q in range(3)]
    subsets = {1: [[0], [1], [2]], 2: [[0, 1], [0, 2], [1, 2]], 3: [[0, 1, 2]]}
    curve = [mean([stats([{"y": r["y"], "f": mean([r["m"][q] for q in s])} for r in rows])["rmse"]
                   for s in subsets[k]]) for k in (1, 2, 3)]
    wf = []
    for r in rows:
        t = date.fromisoformat(r["d"])
        prev = [p for p in rows if t - timedelta(days=30) <= date.fromisoformat(p["d"]) < t]
        if len(prev) >= 8:
            b = mean([p["f"] - p["y"] for p in prev])
            wf.append({"y": r["y"], "f": r["f"] - b})
    swf = stats(wf)
    # ---- Teorema 1
    e_raw = [r["f"] - r["y"] for r in rows]
    b, sd, kurt = err_stats(e_raw)
    P = pstar(sd, b)
    hits = [1.0 if round_half_up(r["f"]) == r["y"] else 0.0 for r in rows]
    hlo, hhi = block_bootstrap_mean(hits)
    acerto = mean(hits)
    classe1 = "compatível" if hlo <= P <= hhi else ("observado acima" if P < hlo else "observado abaixo")
    e_wf = [w["f"] - w["y"] for w in wf]
    _, sd_wf, _ = err_stats(e_wf)
    P0_wf = pstar(sd_wf, 0.0)
    hits_wf = [1.0 if round_half_up(w["f"]) == w["y"] else 0.0 for w in wf]
    wlo, whi = block_bootstrap_mean(hits_wf)
    t1 = {"vies": round(b, 3), "desvio_erro": round(sd, 3), "curtose_excesso": round(kurt, 2),
          "Pstar": round(P, 3), "acerto": round(acerto, 3), "IC95": [round(hlo, 3), round(hhi, 3)], "classe": classe1,
          "corrigido_n": len(wf), "corrigido_acerto": round(mean(hits_wf), 3), "corrigido_IC95": [round(wlo, 3), round(whi, 3)],
          "corrigido_Pstar_sem_vies": round(P0_wf, 3), "H3_teto_batido": wlo > P0_wf}
    return {
        "periodo": f"{rows[0]['d']} a {rows[-1]['d']}", "n": st["n"], "censurados": len(cens_rows),
        "sem_modelo": miss, "vies": round(st["vies"], 2), "rmse": round(st["rmse"], 2),
        "sigma_sys": round(st["sigma"], 2), "razao": round(st["razao"], 3), "R2": round(1 - st["razao"], 3),
        "IC95": [round(lo, 2), round(hi, 2)], "classe": classe, "razao_com_censurados": round(sens, 3),
        "por_modelo_vies_rmse_razao": {MODELS[q]: [round(p["vies"], 2), round(p["rmse"], 2), round(p["razao"], 2)]
                                       for q, p in enumerate(per_model)},
        "curva_rmse_1_2_3_modelos": [round(c, 3) for c in curve],
        "walk_forward_n_rmse_razao": [swf["n"], round(swf["rmse"], 2), round(swf["razao"], 3)],
        "teorema1": t1,
    }, rows + cens_rows


def main():
    t0 = time.time()
    results, all_rows = {}, []
    for city, (lat, lon, tz, start, slug, grp) in CITIES.items():
        print(f"[{time.time() - t0:5.0f}s] {city}: previsões...", flush=True)
        fc, grid = forecasts(lat, lon, tz)
        print(f"[{time.time() - t0:5.0f}s] {city}: resultados da Polymarket...", flush=True)
        wins = winners(slug, start)
        res, rows = analyse(city, fc, wins, start)
        res["grupo"], res["ponto_de_grade"] = grp, grid
        results[city] = res
        for r in rows:
            all_rows.append([city, r["d"], r["label"], r["y"], int(r["cens"]),
                             *[round(v, 1) for v in r["m"]], round(r["f"], 3)])
    names = list(results)
    rho = spearman([results[c]["sigma_sys"] for c in names], [results[c]["razao"] for c in names])
    out = {"gerado_em": time.strftime("%Y-%m-%d %H:%M"), "spearman_sigma_razao": round(rho, 3), "cidades": results}
    with open("resultados_retrospectivo.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    with open("dados_retrospectivo.csv", "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f)
        w.writerow(["cidade", "data", "faixa_vencedora", "y", "censurado", "ecmwf", "gfs", "icon", "media"])
        w.writerows(all_rows)
    print("\nCidade             n    σ_sys  razão   IC 95%          classe        WF     c/censurados")
    for c in names:
        r = results[c]
        print(f"{c:17s} {r['n']:4d}  {r['sigma_sys']:5.2f}  {r['razao']:5.3f}  "
              f"[{r['IC95'][0]:.2f}, {r['IC95'][1]:.2f}]  {r['classe']:12s}  "
              f"{r['walk_forward_n_rmse_razao'][2]:.3f}  {r['razao_com_censurados']:.3f}")
    print(f"\nSpearman σ_sys × razão: {rho:.3f}")
    print("\n=== TEOREMA 1 ===")
    print("Cidade             P*     acerto  IC 95%          classe            corrigido  P*(sem viés)  teto batido?")
    for c in names:
        t = results[c]["teorema1"]
        print(f"{c:17s} {t['Pstar']:.3f}  {t['acerto']:.3f}  [{t['IC95'][0]:.3f}, {t['IC95'][1]:.3f}]  {t['classe']:16s}  "
              f"{t['corrigido_acerto']:.3f}      {t['corrigido_Pstar_sem_vies']:.3f}         {'SIM' if t['H3_teto_batido'] else 'não'}")
    comp = sum(results[c]["teorema1"]["classe"] == "compatível" for c in names)
    rho1 = spearman([results[c]["teorema1"]["acerto"] for c in names], [results[c]["teorema1"]["Pstar"] for c in names])
    batidos = [c for c in names if results[c]["teorema1"]["H3_teto_batido"]]
    h4 = [(c, results[c]["teorema1"]["curtose_excesso"], round(results[c]["teorema1"]["acerto"] - results[c]["teorema1"]["Pstar"], 3))
          for c in names if results[c]["teorema1"]["curtose_excesso"] > 1]
    print(f"H1: {comp} de {len(names)} compatíveis | H2: Spearman acerto × P* = {rho1:.3f} | H3 tetos batidos: {batidos}")
    print(f"H4 (curtose > 1; acerto − P*): {h4}")
    out["teorema1_resumo"] = {"H1_compativeis": comp, "H2_spearman": round(rho1, 3), "H3_batidos": batidos, "H4": h4}
    with open("resultados_retrospectivo.json", "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=1)
    print("Arquivos salvos: resultados_retrospectivo.json e dados_retrospectivo.csv")


if __name__ == "__main__":
    main()
