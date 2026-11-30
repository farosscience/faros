"""Seis métricas de RAM-07 (PREREGISTRO.md v0.2). Aresta (a, b) = a importa b."""
import math

def ordem_topo(n, arestas):
    """Ordem em que cada nó vem depois de tudo que ele importa (Kahn)."""
    pend = [0] * n
    quem = [[] for _ in range(n)]
    for a, b in arestas:
        pend[a] += 1
        quem[b].append(a)
    fila = [v for v in range(n) if pend[v] == 0]
    seq = []
    while fila:
        v = fila.pop()
        seq.append(v)
        for a in quem[v]:
            pend[a] -= 1
            if pend[a] == 0:
                fila.append(a)
    assert len(seq) == n, "grafo com ciclo"
    return seq

def medir(n, arestas):
    filhos = [[] for _ in range(n)]
    pais_bits = [0] * n
    grau_out = [0] * n
    grau_in = [0] * n
    for a, b in arestas:
        filhos[a].append(b)
        pais_bits[b] |= 1 << a
        grau_out[a] += 1
        grau_in[b] += 1
    filhos_bits = [sum(1 << b for b in f) for f in filhos]
    seq = ordem_topo(n, arestas)  # importados antes de quem importa
    nivel = [0] * n
    desc = [0] * n  # alcançáveis, sem o próprio nó
    for v in seq:
        d = 0
        for c in filhos[v]:
            d |= desc[c] | (1 << c)
            if nivel[c] + 1 > nivel[v]:
                nivel[v] = nivel[c] + 1
        desc[v] = d
    m1 = max(nivel)
    cont = {}
    for x in nivel:
        cont[x] = cont.get(x, 0) + 1
    m2 = max(cont.values())
    m3 = sum(bin(d).count("1") for d in desc) / n
    redund = 0
    for a in range(n):
        u = 0
        for c in filhos[a]:
            u |= desc[c]
        if u:
            redund += bin(u & filhos_bits[a]).count("1")
    m4 = redund / len(arestas)
    m5 = sum(bin(filhos_bits[a] & pais_bits[c]).count("1") for a, c in arestas)
    xs = [grau_out[a] for a, _ in arestas]
    ys = [grau_in[b] for _, b in arestas]
    mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
    sxy = sum((x - mx) * (y - my) for x, y in zip(xs, ys))
    sxx = sum((x - mx) ** 2 for x in xs)
    syy = sum((y - my) ** 2 for y in ys)
    m6 = sxy / math.sqrt(sxx * syy) if sxx > 0 and syy > 0 else None
    return {"M1": m1, "M2": m2, "M3": m3, "M4": m4, "M5": m5, "M6": m6}
