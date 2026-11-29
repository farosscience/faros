#!/usr/bin/env python3
"""RAM-11, tentativa T1: Mathlib contra nulos acíclicos que preservam graus, sem ordem topológica fixa.

Implementa PREREGISTRO.md (mesma pasta). Uso:
    python medir.py [--processos 2]
Saída: resultados.json nesta pasta.
"""
from __future__ import annotations

import argparse
import hashlib
import heapq
import json
import math
import sys
import time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from scipy.stats import ks_2samp

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
from nulo_livre import aciclico, cadeia  # noqa: E402

GRAFO = AQUI.parent / "RAM-06" / "grafo.tsv"
SHA = "2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713"
RAIZ = "Mathlib.NumberTheory.LSeries.ZetaZeros"
SEMENTE = 20261128
N_NULOS = 100


def carregar():
    bruto = GRAFO.read_bytes()
    assert hashlib.sha256(bruto).hexdigest() == SHA, "SHA-256 do grafo não confere"
    pares = [tuple(l.split("\t")) for l in bruto.decode("utf-8").splitlines() if l]
    nomes = sorted({x for p in pares for x in p})
    ix = {v: i for i, v in enumerate(nomes)}
    arestas = sorted((ix[a], ix[b]) for a, b in pares)
    return nomes, arestas, ix[RAIZ]


def ordem_A(n, arestas):
    """Kahn com as dependências saindo primeiro, desempate pelo menor número."""
    pend = [0] * n
    quem = [[] for _ in range(n)]
    for a, b in arestas:
        pend[a] += 1
        quem[b].append(a)
    h = [v for v in range(n) if pend[v] == 0]
    heapq.heapify(h)
    seq = []
    while h:
        v = heapq.heappop(h)
        seq.append(v)
        for a in quem[v]:
            pend[a] -= 1
            if pend[a] == 0:
                heapq.heappush(h, a)
    return seq


def ordem_B(n, arestas):
    """Kahn no grafo direto (quem ninguém importa sai primeiro), menor número, depois invertida."""
    entrada = [0] * n
    importa = [[] for _ in range(n)]
    for a, b in arestas:
        entrada[b] += 1
        importa[a].append(b)
    h = [v for v in range(n) if entrada[v] == 0]
    heapq.heapify(h)
    seq = []
    while h:
        v = heapq.heappop(h)
        seq.append(v)
        for b in importa[v]:
            entrada[b] -= 1
            if entrada[b] == 0:
                heapq.heappush(h, b)
    seq.reverse()
    return seq


def medir(n, arestas, raiz):
    viz = [[] for _ in range(n)]
    for a, b in arestas:
        viz[a].append(b)
    for v in viz:
        v.sort()
    filhos = [[] for _ in range(n)]
    pai = {raiz: None}
    nivel, ordem_visita = [raiz], [raiz]
    while nivel:
        prox = []
        for p in sorted(nivel):
            for f in viz[p]:
                if f not in pai:
                    pai[f] = p
                    filhos[p].append(f)
                    prox.append(f)
        ordem_visita.extend(prox)
        nivel = prox
    ordem = {}
    for v in reversed(ordem_visita):
        fs = filhos[v]
        if not fs:
            ordem[v] = 1
        else:
            m = max(ordem[f] for f in fs)
            ordem[v] = m + 1 if sum(ordem[f] == m for f in fs) >= 2 else m
    omega = ordem[raiz]
    cont = Counter(ordem[v] for v, p in pai.items() if p is None or ordem[p] > ordem[v])
    nk = [cont[k] for k in range(1, omega + 1)]
    xs = list(range(1, omega + 1))
    ys = [math.log(c) for c in nk]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
    return {"omega": omega, "N_k": nk, "R_b": math.exp(-b), "fecho": len(pai)}


# estado global de cada processo
G = {}


def iniciar(n, arestas, raiz, oa, ob):
    G.update(n=n, arestas=arestas, raiz=raiz, A=oa, B=ob)


def um_nulo(i):
    n, arestas = G["n"], G["arestas"]
    inicio = "A" if i < N_NULOS // 2 else "B"
    t = time.time()
    fin, aceitas = cadeia(n, arestas, G[inicio], SEMENTE + i, 10 * len(arestas))
    assert aciclico(n, fin)
    s0, e0, s1, e1 = [0] * n, [0] * n, [0] * n, [0] * n
    for a, b in arestas:
        s0[a] += 1
        e0[b] += 1
    for a, b in fin:
        s1[a] += 1
        e1[b] += 1
    assert s0 == s1 and e0 == e1, "graus não preservados"
    r = medir(n, fin, G["raiz"])
    r.update(i=i, semente=SEMENTE + i, inicio=inicio, aceitas=aceitas,
             tentativas=10 * len(arestas), retencao=len(set(fin) & set(arestas)) / len(arestas),
             segundos=round(time.time() - t, 1))
    return r


def percentil(v, p):
    x = sorted(v)
    h = (len(x) - 1) * p
    lo, hi = math.floor(h), math.ceil(h)
    return x[lo] + (x[hi] - x[lo]) * (h - lo)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--processos", type=int, default=2)
    args = ap.parse_args()
    t0 = time.time()
    nomes, arestas, raiz = carregar()
    n = len(nomes)
    oa, ob = ordem_A(n, arestas), ordem_B(n, arestas)
    real = medir(n, arestas, raiz)
    print("real:", real, flush=True)
    nulos = []
    with ProcessPoolExecutor(args.processos, initializer=iniciar, initargs=(n, arestas, raiz, oa, ob)) as ex:
        for r in ex.map(um_nulo, range(N_NULOS)):
            nulos.append(r)
            if len(nulos) % 10 == 0:
                print(f"nulos {len(nulos)}/{N_NULOS} ({time.time() - t0:.0f} s)", flush=True)

    ga = [r for r in nulos if r["inicio"] == "A"]
    gb = [r for r in nulos if r["inicio"] == "B"]
    ks = {est: ks_2samp([r[est] for r in ga], [r[est] for r in gb]).pvalue for est in ("R_b", "fecho")}
    mistura_ok = all(p >= 0.01 for p in ks.values())

    decisao, fora = {}, False
    for est in ("omega", "R_b"):
        vals = [r[est] for r in nulos]
        lo, hi = percentil(vals, 0.0125), percentil(vals, 0.9875)
        v = real[est]
        f = not (lo <= v <= hi)
        fora |= f
        decisao[est] = {"real": v, "intervalo_97_5": [lo, hi], "fora": f,
                        "abaixo": sum(x < v for x in vals) / len(vals),
                        "iguais": sum(x == v for x in vals) / len(vals),
                        "acima": sum(x > v for x in vals) / len(vals)}
    resposta = "inconclusivo (mistura insuficiente)" if not mistura_ok else ("sim, difere" if fora else "não")
    res = {
        "entrada": "RAM-11", "tentativa": "T1", "grafo_sha256": SHA, "raiz": RAIZ,
        "real": real, "nulos": nulos,
        "diagnostico_mistura": {"ks_p_R_b": ks["R_b"], "ks_p_fecho": ks["fecho"], "passou": mistura_ok,
                                "aceitacao_media": sum(r["aceitas"] / r["tentativas"] for r in nulos) / len(nulos),
                                "retencao_media": sum(r["retencao"] for r in nulos) / len(nulos)},
        "por_inicio": {g: {"omega": dict(Counter(r["omega"] for r in grp)),
                           "R_b_mediana": percentil([r["R_b"] for r in grp], 0.5),
                           "fecho_mediana": percentil([r["fecho"] for r in grp], 0.5)}
                       for g, grp in (("A", ga), ("B", gb))},
        "decisao_por_estatistica": decisao, "resposta": resposta,
        "segundos": round(time.time() - t0, 1),
    }
    (AQUI / "resultados.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: res[k] for k in ("diagnostico_mistura", "por_inicio", "decisao_por_estatistica", "resposta", "segundos")},
                     ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
