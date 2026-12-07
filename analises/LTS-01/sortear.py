#!/usr/bin/env python3
"""LTS-01: população e sorteio da amostra (pré-registro em PREREGISTRO.md).

Pré-registro: analises/LTS-01/PREREGISTRO.md (v0.2). A aleatoriedade do drand só vale
com a assinatura BLS da rodada verificada antes (seção 5 do pré-registro).

Uso:
  python3 -I sortear.py contar  <checkout do open-math-agents no commit fixado>
  python3 -I sortear.py sortear <checkout> <aleatoriedade do drand, hex>

`contar` só imprime o tamanho da população e o SHA-256 da lista ordenada de ids
(nenhum id e nenhum enunciado). `sortear` imprime os 10 ids sorteados e os
40 seguintes (reserva, na ordem; se acabar, roda-se de novo com RESERVA maior).
O script nunca imprime texto de enunciado.

Sem dependências fora da biblioteca padrão. Não usa o módulo random: a ordem
de cada id é SHA-256(semente || id), o que não depende da versão do Python.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

COMMIT = "b4fa88609e4964ef0a5aeeb5a498ae13f400e347"
SHA256_ARQUIVOS = {
    "content/open_review.json": "e364454cfd3d53854ad28e7324ab1eba87d61d7939d34035942c9e4125353558",
    "data/statements.json": "714bb9a797e639886f23dd30ec1e3345156d2d5cf7399957ca98e4b3590f2481",
    "data/catalog.json": "c7302b2a3c6110f884b380a4d9b26743a9e88dd47e6b8e3829fd575f4083e015",
}
SEMENTE_PUBLICADA = "1608ed72a2db2c8fccb1275ea2ed9239"
FONTE = re.compile(r"^(oeis-|OeisA)")  # critério 2: fonte OEIS, pelo id (critério 3: sem variantes)
MAX_CARACTERES_LEAN = 600              # critério 4: tamanho do campo lean, em caracteres Unicode
N = 10
RESERVA = 40


def sha256(caminho: Path) -> str:
    return hashlib.sha256(caminho.read_bytes()).hexdigest()


def populacao(raiz: Path) -> list[str]:
    for rel, esperado in SHA256_ARQUIVOS.items():
        obtido = sha256(raiz / rel)
        if obtido != esperado:
            sys.exit(f"{rel}: SHA-256 {obtido} difere do pré-registrado {esperado}")
    revisao = json.loads((raiz / "content/open_review.json").read_text())
    enunciados = json.loads((raiz / "data/statements.json").read_text())
    catalogo = {p["id"]: p for p in json.loads((raiz / "data/catalog.json").read_text())["problems"]}

    pop = []
    for pid in revisao["confirmed"]:               # critério 1: "confirmed" no commit fixado
        if pid in revisao.get("flagged", {}) or pid in revisao.get("known", {}):
            continue                               # não acontece no commit fixado; regra por segurança
        if not FONTE.match(pid):
            continue
        if ".variants." in pid:
            continue                               # variante: por definição não é a conjectura original
        lean = (enunciados.get(pid) or {}).get("lean") or (catalogo.get(pid) or {}).get("lean")
        if not isinstance(lean, str) or not lean.strip():
            continue                               # sem enunciado Lean nos metadados: fora
        if len(lean) > MAX_CARACTERES_LEAN:
            continue
        pop.append(pid)
    return sorted(pop)


def main() -> None:
    if len(sys.argv) < 3 or sys.argv[1] not in ("contar", "sortear"):
        sys.exit(__doc__)
    pop = populacao(Path(sys.argv[2]))
    lista = "\n".join(pop).encode()
    print(f"commit: {COMMIT}")
    print(f"populacao: {len(pop)}")
    print(f"sha256_lista_ordenada: {hashlib.sha256(lista).hexdigest()}")
    if sys.argv[1] == "contar":
        return
    if len(sys.argv) != 4 or not re.fullmatch(r"[0-9a-f]{64}", sys.argv[3]):
        sys.exit("sortear exige a aleatoriedade do drand (64 caracteres hex), com a assinatura BLS já verificada")
    semente = hashlib.sha256((SEMENTE_PUBLICADA + sys.argv[3]).encode()).hexdigest()
    print(f"semente: {semente}")
    ordem = sorted(pop, key=lambda pid: hashlib.sha256((semente + pid).encode()).hexdigest())
    for i, pid in enumerate(ordem[: N + RESERVA], 1):
        print(f"{i}\t{'amostra' if i <= N else 'reserva'}\t{pid}")


if __name__ == "__main__":
    main()
