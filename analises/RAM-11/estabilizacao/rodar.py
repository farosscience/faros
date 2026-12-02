#!/usr/bin/env python3
"""RAM-11 T3 (diagnóstico de estabilização): roda uma parte de um conjunto de cadeias e grava os pontos em JSON.

Conjuntos (ver PREREGISTRO.md):
  L  = 200 cadeias partindo do grafo original, pontos em 5, 10, 20 e 40 x m
  XA = 200 cadeias partindo de nulos de ordem fixa A de RAM-06, pontos em 5, 10 e 20 x m
  XB = 200 cadeias partindo de nulos de ordem fixa B de RAM-06, pontos em 5, 10 e 20 x m

Uso: python rodar.py --conjunto L --parte 0 --partes 8 --processos 4
"""
import argparse, importlib.util, json, sys, time
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from medir import carregar, ordem_A, medir  # noqa: E402
from nulo_livre import aciclico, cadeia_com_pontos  # noqa: E402

N_CADEIAS = 200
# conjunto: (base da semente da cadeia, pontos em múltiplos de m, base da semente do grafo de partida ou None)
CONJ = {"L": (20401201, (5, 10, 20, 40), None),
        "XA": (20421201, (5, 10, 20), 20411201),
        "XB": (20441201, (5, 10, 20), 20431201)}
RAM06 = AQUI.parent.parent / "RAM-06"
G = {}


def _carregar_modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def iniciar():
    nomes, arestas, raiz = carregar()
    G.update(n=len(nomes), nomes=nomes, arestas=arestas, raiz=raiz, ordem=ordem_A(len(nomes), arestas))
    r6 = _carregar_modulo("ram06_medir", RAM06 / "medir.py")
    r6b = _carregar_modulo("ram06_kahn_b", RAM06 / "sensibilidade" / "medir_kahn_B.py")
    arestas_nomes = {(nomes[a], nomes[b]) for a, b in arestas}
    G.update(r6=r6, arestas_nomes=arestas_nomes,
             pos_A=r6.ordem_topologica(nomes, arestas_nomes), pos_B=r6b.ordem_topologica(nomes, arestas_nomes))


def inicio(conjunto, i):
    """Grafo e ordem de partida: o original (L) ou um nulo de ordem fixa A/B de RAM-06 com 10 x m (XA, XB)."""
    _, _, base_inicio = CONJ[conjunto]
    if base_inicio is None:
        return G["arestas"], G["ordem"]
    pos = G["pos_" + conjunto[1]]
    g, _ = G["r6"].nulo(G["arestas_nomes"], pos, base_inicio + i, 10)
    ix = {v: k for k, v in enumerate(G["nomes"])}
    arestas = sorted((ix[a], ix[b]) for a, b in g)
    ordem = [ix[v] for v in sorted(pos, key=pos.get)]
    return arestas, ordem


def uma(args):
    conjunto, i = args
    base, mult, _ = CONJ[conjunto]
    n = G["n"]
    t = time.time()
    arestas, ordem = inicio(conjunto, i)
    m = len(arestas)
    partida = set(arestas)
    pts = cadeia_com_pontos(n, arestas, ordem, base + i, [k * m for k in mult])
    out = {"conjunto": conjunto, "i": i, "semente": base + i, "partida_stats": medir(n, arestas, G["raiz"]), "pontos": {}}
    for (alvo, lista, aceitas), k in zip(pts, mult):
        r = medir(n, lista, G["raiz"])
        r.update(aceitas=aceitas, tentativas=alvo, retencao=len(set(lista) & partida) / m)
        out["pontos"][f"{k}m"] = r
    assert aciclico(n, pts[-1][1])
    graus = lambda ls: (Counter(a for a, _ in ls), Counter(b for _, b in ls))
    assert all(graus(lista) == graus(G["arestas"]) for _, lista, _ in pts), "graus não preservados"
    out["segundos"] = round(time.time() - t, 1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--conjunto", required=True, choices=list(CONJ))
    ap.add_argument("--parte", type=int, required=True)
    ap.add_argument("--partes", type=int, default=8)
    ap.add_argument("--processos", type=int, default=4)
    a = ap.parse_args()
    idx = [i for i in range(N_CADEIAS) if i % a.partes == a.parte]
    with ProcessPoolExecutor(a.processos, initializer=iniciar) as ex:
        res = list(ex.map(uma, [(a.conjunto, i) for i in idx]))
    destino = AQUI / f"parte_{a.conjunto}_{a.parte}.json"
    destino.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    print(f"{len(res)} cadeias -> {destino.name}")


if __name__ == "__main__":
    main()
