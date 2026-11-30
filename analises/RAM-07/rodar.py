"""RAM-07: roda uma parte dos nulos (esquema paralelo de Besag-Clifford).
Uso: python rodar.py --parte P --partes K [--processos 4]"""
import argparse, json, sys, time
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
AQUI = Path(__file__).resolve().parent
sys.path.insert(0, str(AQUI))
sys.path.insert(0, str(AQUI.parent / "RAM-11"))
from medir import carregar, ordem_A  # noqa: E402  (RAM-11)
from nulo_livre import cadeia  # noqa: E402  (RAM-11)
from metricas import medir as medir_metricas  # noqa: E402

SEMENTE_X = 20301127
SEMENTE_NULO = 20301128
SEMENTE_EXTRA = 20311128
N, N_EXTRA = 1000, 50

def xestrela():
    _, arestas, _ = carregar()
    n = 1 + max(max(a, b) for a, b in arestas)
    m = len(arestas)
    x, aceitas = cadeia(n, arestas, ordem_A(n, arestas), SEMENTE_X, 5 * m)
    return n, m, sorted(x), aceitas

def tarefa(args):
    tipo, i, n, m, x = args
    semente = (SEMENTE_NULO if tipo == "nulo" else SEMENTE_EXTRA) + i
    t = 5 * m if tipo == "nulo" else 10 * m
    t0 = time.time()
    g, aceitas = cadeia(n, x, ordem_A(n, x), semente, t)
    r = medir_metricas(n, g)
    r.update(tipo=tipo, i=i, semente=semente, tentativas=t, aceitas=aceitas, segundos=round(time.time() - t0, 1))
    return r

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--parte", type=int, required=True)
    ap.add_argument("--partes", type=int, required=True)
    ap.add_argument("--processos", type=int, default=4)
    ap.add_argument("--so", type=str, default="", help="lista 'tipo:i,...' para reexecutar sementes")
    a = ap.parse_args()
    n, m, x, ax = xestrela()
    todas = [("nulo", i) for i in range(N)] + [("extra", i) for i in range(N_EXTRA)]
    if a.so:
        minhas = [(t, int(i)) for t, i in (s.split(":") for s in a.so.split(","))]
    else:
        minhas = [t for k, t in enumerate(todas) if k % a.partes == a.parte]
    with ProcessPoolExecutor(a.processos) as ex:
        res = list(ex.map(tarefa, [(t, i, n, m, x) for t, i in minhas]))
    nome = f"parte_{a.parte:02d}.json" if not a.so else f"parte_reexec_{int(time.time())}.json"
    json.dump({"x_aceitas": ax, "resultados": res}, open(AQUI / "partes" / nome, "w"))

if __name__ == "__main__":
    (AQUI / "partes").mkdir(exist_ok=True)
    main()
