"""Auditoria independente de RAM-11 T1 (pré-registro de 28/11/2026).

Uso:
  python3 auditoria.py grafo.tsv                 # sorteia 3 i com SystemRandom e roda
  python3 auditoria.py grafo.tsv 12 57 88        # roda os i informados (reprodução)

Saída: resultados.json no diretório atual.
"""
import sys, json, math, time, hashlib, random
from multiprocessing import Pool

RAIZ = "Mathlib.NumberTheory.LSeries.ZetaZeros"
SHA_ESPERADO = "2c32c038658e77c3eabfe48efae2c3cec2d6975277cb6806c59febc039fb4713"
SEMENTE_BASE = 20261128


# ---------------------------------------------------------------- dados
def sha256(caminho):
    h = hashlib.sha256()
    with open(caminho, "rb") as f:
        h.update(f.read())
    return h.hexdigest()


def carregar(caminho):
    pares = []
    with open(caminho, encoding="utf-8") as f:
        for linha in f:
            linha = linha.rstrip("\n")
            if linha:
                a, b = linha.split("\t")
                pares.append((a, b))
    nomes = sorted({x for p in pares for x in p})          # ordem lexicográfica de Python
    idx = {n: i for i, n in enumerate(nomes)}
    arestas = sorted((idx[a], idx[b]) for a, b in pares)    # lista ordenada crescente
    return nomes, idx, arestas


# ---------------------------------------------------------- estatísticas
def arvore_bfs(n, arestas, raiz):
    adj = [[] for _ in range(n)]
    for a, b in arestas:
        adj[a].append(b)
    for l in adj:
        l.sort()
    filhos = {raiz: []}
    visto = {raiz}
    nivel = [raiz]
    while nivel:
        prox = []
        for p in sorted(nivel):              # pais do nível em ordem crescente
            for c in adj[p]:                 # filhos em ordem crescente
                if c not in visto:           # primeiro pai que descobre fica com o filho
                    visto.add(c)
                    filhos[p].append(c)
                    filhos[c] = []
                    prox.append(c)
        nivel = prox
    return filhos, len(visto)


def strahler(filhos, raiz):
    ordem = {}
    pilha = [(raiz, False)]
    while pilha:
        v, feito = pilha.pop()
        if feito:
            cs = filhos[v]
            if not cs:
                ordem[v] = 1
            else:
                os_ = [ordem[c] for c in cs]
                mx = max(os_)
                ordem[v] = mx + 1 if os_.count(mx) >= 2 else mx
        else:
            pilha.append((v, True))
            for c in filhos[v]:
                pilha.append((c, False))
    return ordem


def rb_regressao(N):
    ks = list(range(1, len(N) + 1))
    if len(ks) < 2 or min(N) <= 0:
        return None
    ys = [math.log(x) for x in N]
    mk, my = sum(ks) / len(ks), sum(ys) / len(ys)
    b = sum((k - mk) * (y - my) for k, y in zip(ks, ys)) / sum((k - mk) ** 2 for k in ks)
    return math.exp(-b)


def estatisticas(n, arestas, raiz):
    filhos, fecho = arvore_bfs(n, arestas, raiz)
    ordem = strahler(filhos, raiz)
    omega = ordem[raiz]
    pai = {c: p for p, cs in filhos.items() for c in cs}
    seg = [0] * (omega + 1)   # N_k = número de segmentos (streams) de ordem k
    nos = [0] * (omega + 1)   # alternativa: número de nós de ordem k (só relatada)
    for v, k in ordem.items():
        nos[k] += 1
        if v == raiz or ordem[pai[v]] > k:
            seg[k] += 1
    return {
        "Omega": omega,
        "N_k": seg[1:],
        "R_b": rb_regressao(seg[1:]),
        "fecho": fecho,                     # nós alcançáveis da raiz, contando a raiz
        "fecho_sem_raiz": fecho - 1,
        "alt_N_k_por_nos": nos[1:],
        "alt_R_b_por_nos": rb_regressao(nos[1:]),
    }


# ------------------------------------------------------------ verificações
def aciclico(n, arestas):
    indeg = [0] * n
    adj = [[] for _ in range(n)]
    for a, b in arestas:
        adj[a].append(b)
        indeg[b] += 1
    fila = [v for v in range(n) if indeg[v] == 0]
    vistos = 0
    while fila:
        v = fila.pop()
        vistos += 1
        for w in adj[v]:
            indeg[w] -= 1
            if indeg[w] == 0:
                fila.append(w)
    return vistos == n


def graus(n, arestas):
    out_, in_ = [0] * n, [0] * n
    for a, b in arestas:
        out_[a] += 1
        in_[b] += 1
    return out_, in_


# ------------------------------------------------------------ modelo nulo
def alcanca(succ, origem, alvo):
    """Busca simples: existe caminho origem -> alvo no grafo atual?"""
    if origem == alvo:
        return True
    visto = {origem}
    pilha = [origem]
    while pilha:
        v = pilha.pop()
        for w in succ[v]:
            if w == alvo:
                return True
            if w not in visto:
                visto.add(w)
                pilha.append(w)
    return False


def cadeia(args):
    i, n, arestas0, raiz, checkpoints = args
    rng = random.Random(SEMENTE_BASE + i)
    lista = list(arestas0)
    m = len(lista)
    existe = set(lista)
    succ = [set() for _ in range(n)]
    for a, b in lista:
        succ[a].add(b)
    aceitas = 0
    rej = {"mesmo_no": 0, "aresta_existe": 0, "ciclo": 0}
    saida = {"i": i, "semente": SEMENTE_BASE + i, "m": m, "checkpoints": {}}
    t0 = time.time()
    total = max(checkpoints)
    for t in range(1, total + 1):
        x, y = rng.sample(range(m), 2)
        a, b = lista[x]
        c, d = lista[y]
        if a == c or b == d or a == d or c == b:
            rej["mesmo_no"] += 1
        elif (a, d) in existe or (c, b) in existe:
            rej["aresta_existe"] += 1
        else:
            # aplica a troca
            succ[a].discard(b); succ[c].discard(d)
            succ[a].add(d); succ[c].add(b)
            # um ciclo novo precisa usar (a,d) ou (c,b):
            # usa (a,d) <=> d alcança a; usa (c,b) <=> b alcança c (no grafo novo)
            if alcanca(succ, d, a) or alcanca(succ, b, c):
                succ[a].discard(d); succ[c].discard(b)
                succ[a].add(b); succ[c].add(d)
                rej["ciclo"] += 1
            else:
                existe.discard((a, b)); existe.discard((c, d))
                existe.add((a, d)); existe.add((c, b))
                lista[x] = (a, d)
                lista[y] = (c, b)
                aceitas += 1
        if t in checkpoints:
            est = estatisticas(n, lista, raiz)
            orig = set(arestas0)
            est.update({
                "tentativas": t,
                "aceitas": aceitas,
                "aceitacao": aceitas / t,
                "rejeicoes": dict(rej),
                "fracao_arestas_originais": sum(1 for e in lista if e in orig) / m,
                "aciclico": aciclico(n, lista),
                "graus_preservados": graus(n, lista) == graus(n, arestas0),
                "segundos": round(time.time() - t0, 1),
            })
            saida["checkpoints"][f"{t // m}xm"] = est
            print(f"i={i} {t // m}xm: {est['Omega']} {est['R_b']:.4f} {est['fecho']} "
                  f"aceitas={aceitas} ({est['segundos']}s)", flush=True)
    return saida


def main():
    caminho = sys.argv[1]
    sha = sha256(caminho)
    nomes, idx, arestas = carregar(caminho)
    n, m = len(nomes), len(arestas)
    raiz = idx[RAIZ]
    if len(sys.argv) > 2:
        sorteio = [int(x) for x in sys.argv[2:]]
        fonte = "informado na linha de comando"
    else:
        sorteio = random.SystemRandom().sample(range(100), 3)
        fonte = "random.SystemRandom().sample(range(100), 3)"
    print("sorteio:", sorteio, flush=True)
    real = estatisticas(n, arestas, raiz)
    print("real:", real, flush=True)
    res = {
        "sha256": sha, "sha256_confere": sha == SHA_ESPERADO,
        "nos": n, "arestas": m, "original_aciclico": aciclico(n, arestas),
        "raiz": RAIZ, "real": real,
        "sorteio": sorteio, "sorteio_fonte": fonte,
        "cadeias": [],
    }
    json.dump(res, open("resultados.json", "w"), indent=2, ensure_ascii=False)
    checkpoints = {5 * m, 10 * m}
    with Pool(2) as pool:
        for saida in pool.imap_unordered(cadeia, [(i, n, arestas, raiz, checkpoints) for i in sorteio]):
            res["cadeias"].append(saida)
            res["cadeias"].sort(key=lambda s: s["i"])
            json.dump(res, open("resultados.json", "w"), indent=2, ensure_ascii=False)
    print("ok")


if __name__ == "__main__":
    main()
