"""Nulo sem ordem topológica fixa: trocas de arestas que preservam graus e aciclicidade.

A aciclicidade é mantida com uma ordem topológica dinâmica (algoritmo de Pearce e Kelly, 2006):
a ordem muda junto com o grafo, então nenhuma ordem fica fixa ao longo da cadeia.

Convenção: aresta (a, b) = "a importa b", logo b precisa vir antes de a na ordem.
"""
from __future__ import annotations

import random


class OrdemDinamica:
    def __init__(self, n: int, arestas: list[tuple[int, int]], ordem_inicial: list[int]):
        # depende[b] = quem importa b (b antes deles); importa[a] = quem a importa
        self.antes_de = [set() for _ in range(n)]   # sucessores na ordem: b -> {a}
        self.depois_de = [set() for _ in range(n)]  # predecessores: a -> {b}
        for a, b in arestas:
            self.antes_de[b].add(a)
            self.depois_de[a].add(b)
        self.pos = [0] * n
        for i, v in enumerate(ordem_inicial):
            self.pos[v] = i
        assert all(self.pos[b] < self.pos[a] for a, b in arestas), "ordem inicial inválida"

    def remover(self, a: int, b: int) -> None:
        self.antes_de[b].discard(a)
        self.depois_de[a].discard(b)

    def inserir(self, a: int, b: int) -> bool:
        """Insere 'a importa b' (b antes de a). Devolve False, sem inserir, se criaria ciclo."""
        u, v = b, a                       # aresta de ordem u -> v: precisa pos[u] < pos[v]
        pos = self.pos
        if pos[u] < pos[v]:
            self.antes_de[u].add(v)
            self.depois_de[v].add(u)
            return True
        lb, ub = pos[v], pos[u]
        # busca para frente a partir de v, só dentro de [lb, ub]
        frente, pilha, visto = [], [v], {v}
        while pilha:
            x = pilha.pop()
            frente.append(x)
            for y in self.antes_de[x]:
                py = pos[y]
                if py == ub:              # alcançou u: ciclo
                    return False
                if py < ub and y not in visto:
                    visto.add(y)
                    pilha.append(y)
        # busca para trás a partir de u, só dentro de [lb, ub]
        tras, pilha, visto_t = [], [u], {u}
        while pilha:
            x = pilha.pop()
            tras.append(x)
            for y in self.depois_de[x]:
                if pos[y] > lb and y not in visto_t:
                    visto_t.add(y)
                    pilha.append(y)
        # reordena: primeiro os de trás, depois os da frente, reaproveitando as posições
        tras.sort(key=pos.__getitem__)
        frente.sort(key=pos.__getitem__)
        lugares = sorted(pos[x] for x in tras + frente)
        for x, p in zip(tras + frente, lugares):
            pos[x] = p
        self.antes_de[u].add(v)
        self.depois_de[v].add(u)
        return True


def cadeia(n, arestas_iniciais, ordem_inicial, semente, tentativas):
    """Uma cadeia de trocas. Devolve (arestas finais, aceitas)."""
    rng = random.Random(semente)
    lista = list(arestas_iniciais)
    conj = set(lista)
    od = OrdemDinamica(n, lista, ordem_inicial)
    m = len(lista)
    aceitas = 0
    for _ in range(tentativas):
        i, j = rng.sample(range(m), 2)
        (a, b), (c, d) = lista[i], lista[j]
        if a == c or b == d or a == d or c == b:
            continue
        if (a, d) in conj or (c, b) in conj:
            continue
        od.remover(a, b)
        od.remover(c, d)
        if od.inserir(a, d):
            if od.inserir(c, b):
                conj.difference_update(((a, b), (c, d)))
                conj.update(((a, d), (c, b)))
                lista[i], lista[j] = (a, d), (c, b)
                aceitas += 1
                continue
            od.remover(a, d)
        # desfaz: o grafo volta ao estado anterior, que é acíclico, então as inserções sempre passam
        assert od.inserir(a, b) and od.inserir(c, d)
    return lista, aceitas


def aciclico(n, arestas) -> bool:
    entrada = [0] * n
    filhos = [[] for _ in range(n)]
    for a, b in arestas:          # b antes de a
        filhos[b].append(a)
        entrada[a] += 1
    fila = [v for v in range(n) if entrada[v] == 0]
    vistos = 0
    while fila:
        v = fila.pop()
        vistos += 1
        for w in filhos[v]:
            entrada[w] -= 1
            if entrada[w] == 0:
                fila.append(w)
    return vistos == n


def cadeia_com_pontos(n, arestas_iniciais, ordem_inicial, semente, pontos):
    """Mesma cadeia de `cadeia`, devolvendo o grafo em cada ponto de `pontos` (número de tentativas)."""
    rng = random.Random(semente)
    lista = list(arestas_iniciais)
    conj = set(lista)
    od = OrdemDinamica(n, lista, ordem_inicial)
    m = len(lista)
    aceitas = 0
    feitos = 0
    saida = []
    for alvo in sorted(pontos):
        while feitos < alvo:
            feitos += 1
            i, j = rng.sample(range(m), 2)
            (a, b), (c, d) = lista[i], lista[j]
            if a == c or b == d or a == d or c == b:
                continue
            if (a, d) in conj or (c, b) in conj:
                continue
            od.remover(a, b)
            od.remover(c, d)
            if od.inserir(a, d):
                if od.inserir(c, b):
                    conj.difference_update(((a, b), (c, d)))
                    conj.update(((a, d), (c, b)))
                    lista[i], lista[j] = (a, d), (c, b)
                    aceitas += 1
                    continue
                od.remover(a, d)
            assert od.inserir(a, b) and od.inserir(c, d)
        saida.append((alvo, list(lista), aceitas))
    return saida
