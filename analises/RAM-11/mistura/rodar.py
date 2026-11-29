#!/usr/bin/env python3
"""RAM-11 T2: roda uma parte de um conjunto de cadeias (S1 ou S2) e grava os pontos em JSON.

Uso: python rodar.py --conjunto S1 --parte 0 --partes 4 --processos 4
"""
import argparse, importlib.util, json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI.parent))
from medir import carregar, ordem_A, medir  # noqa: E402
from nulo_livre import aciclico, cadeia_com_pontos  # noqa: E402

CONJ = {"S1": (20261128, (5, 10)), "S2": (20271128, (1, 2, 5, 10, 20)), "S3": (20291128, (10,))}
SEMENTE_INICIO_S3 = 20281128
RAM06 = AQUI.parent.parent / "RAM-06"


def _carregar_modulo(nome, caminho):
    spec = importlib.util.spec_from_file_location(nome, caminho)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
G = {}


def iniciar():
    nomes, arestas, raiz = carregar()
    G.update(n=len(nomes), nomes=nomes, arestas=arestas, raiz=raiz, ordem=ordem_A(len(nomes), arestas))
    r6 = _carregar_modulo("ram06_medir", RAM06 / "medir.py")
    r6b = _carregar_modulo("ram06_kahn_b", RAM06 / "sensibilidade" / "medir_kahn_B.py")
    arestas_nomes = {(nomes[a], nomes[b]) for a, b in arestas}
    G.update(r6=r6, arestas_nomes=arestas_nomes,
             pos_A=r6.ordem_topologica(nomes, arestas_nomes), pos_B=r6b.ordem_topologica(nomes, arestas_nomes))


def inicio(conjunto, i):
    """Grafo e ordem de partida da cadeia: o original (S1, S2) ou um nulo de ordem fixa de RAM-06 (S3)."""
    if conjunto != "S3":
        return G["arestas"], G["ordem"], "original"
    tipo = "A" if i < 50 else "B"
    pos = G["pos_" + tipo]
    g, _ = G["r6"].nulo(G["arestas_nomes"], pos, SEMENTE_INICIO_S3 + i, 10)
    ix = {v: k for k, v in enumerate(G["nomes"])}
    arestas = sorted((ix[a], ix[b]) for a, b in g)
    ordem = [ix[v] for v in sorted(pos, key=pos.get)]
    return arestas, ordem, "S3" + tipo


def uma(args):
    conjunto, i = args
    base, mult = CONJ[conjunto]
    n = G["n"]
    t = time.time()
    arestas, ordem, tipo = inicio(conjunto, i)
    m = len(arestas)
    partida = set(arestas)
    pts = cadeia_com_pontos(n, arestas, ordem, base + i, [k * m for k in mult])
    out = {"conjunto": conjunto, "i": i, "semente": base + i, "partida": tipo,
           "partida_stats": medir(n, arestas, G["raiz"]), "pontos": {}}
    for (alvo, lista, aceitas), k in zip(pts, mult):
        r = medir(n, lista, G["raiz"])
        r.update(aceitas=aceitas, tentativas=alvo, retencao=len(set(lista) & partida) / m)
        out["pontos"][f"{k}m"] = r
    assert aciclico(n, pts[-1][1])
    out["segundos"] = round(time.time() - t, 1)
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--conjunto", required=True, choices=["S1", "S2", "S3"])
    ap.add_argument("--parte", type=int, required=True)
    ap.add_argument("--partes", type=int, default=4)
    ap.add_argument("--processos", type=int, default=4)
    a = ap.parse_args()
    idx = [i for i in range(100) if i % a.partes == a.parte]
    with ProcessPoolExecutor(a.processos, initializer=iniciar) as ex:
        res = list(ex.map(uma, [(a.conjunto, i) for i in idx]))
    destino = AQUI / f"parte_{a.conjunto}_{a.parte}.json"
    destino.write_text(json.dumps(res, ensure_ascii=False), encoding="utf-8")
    print(f"{len(res)} cadeias -> {destino.name}")


if __name__ == "__main__":
    main()
