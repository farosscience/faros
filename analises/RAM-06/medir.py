#!/usr/bin/env python3
"""RAM-06, tentativa T2: Horton–Strahler no grafo de imports do Mathlib contra nulos que preservam graus.

Implementa exatamente o método de PREREGISTRO.md (mesma pasta).

Uso:
    python medir.py CAMINHO_DO_MATHLIB4 [--nulos 100] [--trocas 10]

Saídas (na pasta deste script):
    grafo.tsv         arestas "A<TAB>B" (A importa B), ordenadas
    resultados.json   todas as estatísticas, os 100 nulos e a decisão
"""
from __future__ import annotations

import argparse
import hashlib
import heapq
import json
import math
import random
import re
import subprocess
import sys
import time
from collections import defaultdict, deque
from pathlib import Path

AQUI = Path(__file__).resolve().parent
RAIZ = "Mathlib.NumberTheory.LSeries.ZetaZeros"
SEMENTE = 20261128

RE_IMPORT = re.compile(r"^((?:public|meta)\s+)*import\s+(?:all\s+)?(.+)$")
RE_MODULO = re.compile(r"[A-Za-z_][\w'.]*")


# ---------------------------------------------------------------- grafo

def ler_cabecalho(caminho: Path) -> list[str]:
    """Devolve os módulos importados no cabeçalho do arquivo."""
    importados = []
    profundidade_comentario = 0
    for linha in caminho.read_text(encoding="utf-8").splitlines():
        s = linha.strip()
        if not profundidade_comentario and not s.startswith("/-"):
            s = s.split("--")[0].strip()  # comentário no fim da linha (ex.: "module -- shake: keep-all")
        if profundidade_comentario:
            profundidade_comentario += s.count("/-") - s.count("-/")
            continue
        if not s or s.startswith("--"):
            continue
        if s.startswith("/-"):
            profundidade_comentario = s.count("/-") - s.count("-/")
            continue
        if s in ("module", "prelude"):
            continue
        m = RE_IMPORT.match(s)
        if not m:
            break  # fim do cabeçalho
        resto = m.group(2).split("--")[0]
        importados.extend(RE_MODULO.findall(resto))
    return importados


def construir_grafo(mathlib: Path) -> tuple[list[str], set[tuple[str, str]], dict]:
    arquivos = sorted((mathlib / "Mathlib").rglob("*.lean"))
    nomes = [str(a.relative_to(mathlib).with_suffix("")).replace("/", ".") for a in arquivos]
    conjunto = set(nomes)
    arestas, lacos, externos = set(), 0, 0
    for arquivo, nome in zip(arquivos, nomes):
        for alvo in ler_cabecalho(arquivo):
            if alvo not in conjunto:
                externos += 1
                continue
            if alvo == nome:
                lacos += 1
                continue
            arestas.add((nome, alvo))
    info = {"arquivos": len(nomes), "arestas": len(arestas),
            "imports_externos_ignorados": externos, "lacos_descartados": lacos}
    return nomes, arestas, info


def ordem_topologica(nomes: list[str], arestas: set[tuple[str, str]]) -> dict[str, int]:
    """Kahn com desempate lexicográfico; dependências (alvos) vêm antes de quem importa."""
    importa = defaultdict(list)
    pendentes = {n: 0 for n in nomes}
    for a, b in arestas:          # a importa b: b precisa vir antes de a
        importa[b].append(a)
        pendentes[a] += 1
    fila = [n for n in nomes if pendentes[n] == 0]
    heapq.heapify(fila)
    posicao = {}
    while fila:
        n = heapq.heappop(fila)
        posicao[n] = len(posicao)
        for a in importa[n]:
            pendentes[a] -= 1
            if pendentes[a] == 0:
                heapq.heappush(fila, a)
    if len(posicao) != len(nomes):
        raise RuntimeError("o grafo de imports tem ciclo")
    return posicao


# ---------------------------------------------------------------- árvore e Strahler

def vizinhos(arestas) -> dict[str, list[str]]:
    v = defaultdict(list)
    for a, b in arestas:
        v[a].append(b)
    for lista in v.values():
        lista.sort()
    return v


def arvore_bfs(viz, raiz) -> dict[str, list[str]]:
    filhos = defaultdict(list)
    visto = {raiz}
    nivel = [raiz]
    while nivel:
        proximo = []
        for pai in sorted(nivel):           # pais em ordem lexicográfica
            for f in viz.get(pai, []):      # filhos em ordem lexicográfica
                if f not in visto:
                    visto.add(f)
                    filhos[pai].append(f)
                    proximo.append(f)
        nivel = proximo
    return filhos


def arvore_dfs(viz, raiz) -> dict[str, list[str]]:
    filhos = defaultdict(list)
    visto = {raiz}
    pilha = [(raiz, iter(viz.get(raiz, [])))]
    while pilha:
        pai, it = pilha[-1]
        for f in it:
            if f not in visto:
                visto.add(f)
                filhos[pai].append(f)
                pilha.append((f, iter(viz.get(f, []))))
                break
        else:
            pilha.pop()
    return filhos


def strahler(filhos, raiz) -> dict:
    ordem = {}
    pilha = [(raiz, False)]
    while pilha:
        no, pronto = pilha.pop()
        if pronto:
            fs = filhos.get(no, [])
            if not fs:
                ordem[no] = 1
            else:
                m = max(ordem[f] for f in fs)
                ordem[no] = m + 1 if sum(ordem[f] == m for f in fs) >= 2 else m
        else:
            pilha.append((no, True))
            pilha.extend((f, False) for f in filhos.get(no, []))
    omega = ordem[raiz]
    n_k = defaultdict(int)
    n_k[omega] += 1                          # a raiz
    for pai, fs in filhos.items():
        for f in fs:
            if ordem[pai] > ordem[f]:
                n_k[ordem[f]] += 1
    ks = list(range(1, omega + 1))
    contagens = [n_k.get(k, 0) for k in ks]
    rb = None
    if omega >= 2 and all(c > 0 for c in contagens):
        xs, ys = ks, [math.log(c) for c in contagens]
        mx, my = sum(xs) / len(xs), sum(ys) / len(ys)
        b = sum((x - mx) * (y - my) for x, y in zip(xs, ys)) / sum((x - mx) ** 2 for x in xs)
        rb = math.exp(-b)
    return {"omega": omega, "N_k": dict(zip(ks, contagens)), "R_b": rb,
            "tamanho_do_fecho": len(ordem), "R_b_pouco_informativo": omega < 3}


def medir(arestas, raiz, regra="bfs") -> dict:
    viz = vizinhos(arestas)
    filhos = arvore_bfs(viz, raiz) if regra == "bfs" else arvore_dfs(viz, raiz)
    return strahler(filhos, raiz)


# ---------------------------------------------------------------- nulo

def nulo(arestas: set, posicao: dict, semente: int, fator: int) -> tuple[set, dict]:
    rng = random.Random(semente)
    lista = sorted(arestas)
    conjunto = set(lista)
    aceitas = tentativas = 0
    for _ in range(fator * len(lista)):
        tentativas += 1
        i, j = rng.randrange(len(lista)), rng.randrange(len(lista))
        if i == j:
            continue
        (a, b), (c, d) = lista[i], lista[j]
        if a == d or c == b:
            continue
        if (a, d) in conjunto or (c, b) in conjunto:
            continue
        # a importa d e c importa b: d e b precisam vir antes na ordem topológica
        if not (posicao[d] < posicao[a] and posicao[b] < posicao[c]):
            continue
        conjunto.difference_update(((a, b), (c, d)))
        conjunto.update(((a, d), (c, b)))
        lista[i], lista[j] = (a, d), (c, b)
        aceitas += 1
    return conjunto, {"tentativas": tentativas, "aceitas": aceitas}


def graus(arestas):
    saida, entrada = defaultdict(int), defaultdict(int)
    for a, b in arestas:
        saida[a] += 1
        entrada[b] += 1
    return saida, entrada


def percentil(valores, p):
    v = sorted(valores)
    pos = (len(v) - 1) * p / 100
    lo, hi = math.floor(pos), math.ceil(pos)
    return v[lo] + (v[hi] - v[lo]) * (pos - lo)


# ---------------------------------------------------------------- principal

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("mathlib", type=Path)
    ap.add_argument("--nulos", type=int, default=100)
    ap.add_argument("--trocas", type=int, default=10)
    args = ap.parse_args()
    inicio = time.time()

    commit = subprocess.run(["git", "-C", str(args.mathlib), "rev-parse", "HEAD"],
                            capture_output=True, text=True).stdout.strip()
    nomes, arestas, info = construir_grafo(args.mathlib)
    if RAIZ not in set(nomes):
        print(f"raiz {RAIZ} não encontrada", file=sys.stderr)
        return 1
    posicao = ordem_topologica(nomes, arestas)

    texto = "".join(f"{a}\t{b}\n" for a, b in sorted(arestas))
    (AQUI / "grafo.tsv").write_text(texto, encoding="utf-8")
    sha = hashlib.sha256(texto.encode()).hexdigest()

    real = medir(arestas, RAIZ, "bfs")
    real_dfs = medir(arestas, RAIZ, "dfs")
    print(f"Mathlib: {info['arquivos']} arquivos, {info['arestas']} arestas; "
          f"BFS Ω={real['omega']} R_b={real['R_b']:.3f} fecho={real['tamanho_do_fecho']}")

    saida0, entrada0 = graus(arestas)
    nulos = []
    for i in range(args.nulos):
        g, troca = nulo(arestas, posicao, SEMENTE + i, args.trocas)
        s, e = graus(g)
        assert s == saida0 and e == entrada0, "graus não preservados"
        m = medir(g, RAIZ, "bfs")
        m.update(troca)
        nulos.append(m)
        if (i + 1) % 10 == 0:
            print(f"  nulos {i + 1}/{args.nulos} ({time.time() - inicio:.0f} s)")

    decisao = {}
    fora = False
    for est in ("omega", "R_b"):
        vals = [n[est] for n in nulos if n[est] is not None]
        lo, hi = percentil(vals, 1.25), percentil(vals, 98.75)
        v = real[est]
        f = not (lo <= v <= hi)
        fora |= f
        decisao[est] = {"real": v, "intervalo_97_5": [lo, hi], "fora": f,
                        "fracao_nulos_abaixo": sum(x < v for x in vals) / len(vals),
                        "fracao_nulos_iguais": sum(x == v for x in vals) / len(vals),
                        "mediana_nulos": percentil(vals, 50), "n_validos": len(vals)}
    resultado = {
        "entrada": "RAM-06", "tentativa": "T2",
        "mathlib_commit": commit, "raiz": RAIZ, "grafo": info,
        "grafo_tsv_sha256": sha,
        "parametros": {"nulos": args.nulos, "fator_de_trocas": args.trocas, "semente": SEMENTE},
        "real_bfs": real, "real_dfs_sensibilidade": real_dfs,
        "nulos": nulos, "decisao_por_estatistica": decisao,
        "resposta": "sim, difere" if fora else "não",
        "segundos": round(time.time() - inicio, 1),
    }
    (AQUI / "resultados.json").write_text(json.dumps(resultado, ensure_ascii=False, indent=1), encoding="utf-8")
    print(json.dumps({k: resultado[k] for k in ("resposta", "decisao_por_estatistica", "segundos")},
                     ensure_ascii=False, indent=1))
    return 0


if __name__ == "__main__":
    sys.exit(main())
