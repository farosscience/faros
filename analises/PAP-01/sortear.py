#!/usr/bin/env python3
"""PAP-01: população e sorteio da amostra (pré-registro em PREREGISTRO.md).

População definida só por metadados do catálogo não oficial do PaperLib
(JosiahPark/paper-lib-entire-catalog, commit 34060a3, que descreve
google-deepmind/formal-papers no commit 91adefe). Nenhum enunciado é lido:
só os arquivos fields/<Campo>/data/{named_results.csv.gz, results.jsonl.gz,
works.csv, megatheorems.csv}.

Uso:
  python3 -I sortear.py contar  <checkout do catálogo no commit fixado>
  python3 -I sortear.py sortear <checkout> <aleatoriedade do drand, 64 hex>

`contar` imprime só o tamanho da população e o SHA-256 da lista ordenada de
ids (nenhum id, nenhum título, nenhum enunciado). `sortear` imprime os 10 ids
sorteados e os 40 seguintes (reserva, na ordem). Só biblioteca padrão; não usa
o módulo random: a ordem de cada id é SHA-256(semente || id).
"""
import csv
import gzip
import hashlib
import io
import json
import re
import sys
from pathlib import Path

COMMIT_CATALOGO = "34060a3040eb41b76d30f5290d466fb0accf1d4e"
COMMIT_FORMAL_PAPERS = "91adefe6461210c45db016e24d90cbff62062886"
ARQUIVOS = ("named_results.csv.gz", "results.jsonl.gz", "works.csv", "megatheorems.csv")
# SHA-256 do manifesto: linhas "<sha256>  fields/<Campo>/data/<arquivo>", ordenadas, uma por linha,
# sem quebra de linha final, para os 4 arquivos de cada um dos 30 campos.
SHA256_MANIFESTO = "62c61b2dee01b2a45df5646866a9e115e74abcf9bcd48ca04facaa22b93f099e"
N_CAMPOS = 30
SEMENTE_PUBLICADA = "bb1b8fe603d8a677e279cafca23c6487"
ANO_LIMITE = 1980          # critério 5: fonte que prova o resultado publicada antes de 1980
TITULO = re.compile(r"\btheorem\b", re.IGNORECASE)   # critério 6: o nome tem a palavra "theorem"
TIPOS_NAO_TEOREMA = {"definition", "structure", "class", "inductive", "conjecture", "example",
                     "exposition", "authority", "algorithm"}
N = 10
RESERVA = 40


def manifesto(raiz: Path) -> tuple[str, list[Path]]:
    campos = sorted(p for p in (raiz / "fields").iterdir() if (p / "data").is_dir())
    if len(campos) != N_CAMPOS:
        sys.exit(f"esperados {N_CAMPOS} campos, achados {len(campos)}")
    linhas = []
    for c in campos:
        for a in ARQUIVOS:
            p = c / "data" / a
            linhas.append(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  fields/{c.name}/data/{a}")
    return hashlib.sha256("\n".join(sorted(linhas)).encode()).hexdigest(), campos


def populacao(raiz: Path) -> list[str]:
    obtido, campos = manifesto(raiz)
    if obtido != SHA256_MANIFESTO:
        sys.exit(f"manifesto dos arquivos: SHA-256 {obtido} difere do pré-registrado {SHA256_MANIFESTO}")
    pop = set()
    for c in campos:
        d = c / "data"
        obras = {w["id"]: w for w in csv.DictReader(io.open(d / "works.csv", encoding="utf-8"))}
        nomeados = list(csv.DictReader(gzip.open(d / "named_results.csv.gz", "rt", encoding="utf-8")))
        # critério 3: módulo sem megateorema e sem resultado marcado como dependente de megateorema
        modulos_ruins = {r["module"] for r in nomeados
                         if r["stated_not_proved"] != "0" or r["depends_on_megatheorem"] != "0"}
        modulos_ruins |= {m["module"] for m in csv.DictReader(io.open(d / "megatheorems.csv", encoding="utf-8"))}
        registros = {}
        for linha in gzip.open(d / "results.jsonl.gz", "rt", encoding="utf-8"):
            r = json.loads(linha)
            registros.setdefault(r["module"], []).append(r)
        for r in nomeados:
            # critérios 1 e 2: teorema público com nome no docstring, provado, não dependente
            if r["kind"] != "theorem" or r["stated_not_proved"] != "0" or r["depends_on_megatheorem"] != "0":
                continue
            if r["module"] in modulos_ruins:
                continue
            if not TITULO.search(r["title"]):
                continue
            dec = r["declaration"]
            # critério 4: registro de literatura do mesmo módulo, com a declaração, relação exactMatch
            # e tipo que não é definição/conjectura/exemplo
            exatos = [g for g in registros.get(r["module"], [])
                      if g.get("relation") == "exactMatch" and g.get("kind") not in TIPOS_NAO_TEOREMA
                      and any(x == dec or x.endswith("." + dec) for x in g.get("declarations", []))]
            # critério 5: o registro cita, com papel "proves", uma obra identificada com ano < 1980
            if not any(w.get("role") == "proves" and w.get("id") in obras
                       and obras[w["id"]]["year"].isdigit() and int(obras[w["id"]]["year"]) < ANO_LIMITE
                       for g in exatos for w in g.get("works", [])):
                continue
            pop.add(f"{r['module']}::{dec}")
    return sorted(pop)


def main() -> None:
    if len(sys.argv) < 3 or sys.argv[1] not in ("contar", "sortear"):
        sys.exit(__doc__)
    pop = populacao(Path(sys.argv[2]))
    lista = "\n".join(pop).encode()
    print(f"commit_catalogo: {COMMIT_CATALOGO}")
    print(f"populacao: {len(pop)}")
    print(f"sha256_lista_ordenada: {hashlib.sha256(lista).hexdigest()}")
    if sys.argv[1] == "contar":
        return
    if len(sys.argv) != 4 or not re.fullmatch(r"[0-9a-f]{64}", sys.argv[3]):
        sys.exit("sortear exige a aleatoriedade do drand (64 caracteres hex), com a assinatura BLS já verificada")
    semente = hashlib.sha256((SEMENTE_PUBLICADA + sys.argv[3]).encode()).hexdigest()
    print(f"semente: {semente}")
    ordem = sorted(pop, key=lambda i: hashlib.sha256((semente + i).encode()).hexdigest())
    for i, item in enumerate(ordem[: N + RESERVA], 1):
        print(f"{i}\t{'amostra' if i <= N else 'reserva'}\t{item}")


if __name__ == "__main__":
    main()
