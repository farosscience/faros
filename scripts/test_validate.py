#!/usr/bin/env python3
"""Testes de regressão do validate.py (rodar: python scripts/test_validate.py).

Cobre a regra de V3: o 'enunciado_formal' do nível da entrada não pode valer como prova
de uma afirmação; a própria afirmação precisa apontar para o Lean ou para uma replicação.
"""
from __future__ import annotations

import copy
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as v  # noqa: E402

LEAN = "https://github.com/farosscience/faros/blob/0000000/x.lean"
REPL = "https://example.org/replicacao"


def base() -> dict:
    """TETO-01 real, com A2 (empírica) forçada a V3 e confirmada por um quórum fictício de 3."""
    with (v.ENTRADAS / "TETO-01.yaml").open(encoding="utf-8") as f:
        e = v.normalizar(yaml.load(f, Loader=v.LoaderSemDuplicatas))
    e = copy.deepcopy(e)
    e["enunciado_formal"] = LEAN  # Lean no nível da entrada
    e["auditorias"] = [
        {"id": f"AU{i}", "data": "2026-11-30", "auditor": "teste", "protocolo": "faros-v0.1",
         "cega": True, "operada_pelo_autor": False, "veredito": "confirma", "resumo": "teste"}
        for i in (1, 2, 3)
    ]
    a2 = next(a for a in e["afirmacoes"] if a["id"] == "A2")
    a2.update(nivel="V3", estado="confirmada", auditorias=["AU1", "AU2", "AU3"])
    return e


def erros_v3(e: dict) -> list[str]:
    return [m for m in v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"}) if "enunciado_formal" in m]


def main() -> int:
    falhas = []

    # a base (A2 em V3 com quórum e Lean só na entrada) não pode ter outro erro além da regra de V3
    outros = [m for m in v.checar_entrada("TETO-01", base(), {"TETO-01", "FAR-01"})
              if "enunciado_formal" not in m]
    if outros:
        falhas.append(f"base do teste tem outros erros: {outros}")

    e = base()
    if not any(m.startswith("A2:") for m in erros_v3(e)):
        falhas.append("enunciado_formal da entrada ainda satisfaz a V3 de uma afirmação empírica")

    e = base()
    next(a for a in e["afirmacoes"] if a["id"] == "A2")["replicacao"] = REPL
    if erros_v3(e):
        falhas.append(f"replicacao na afirmação deveria bastar para V3: {erros_v3(e)}")

    e = base()
    next(a for a in e["afirmacoes"] if a["id"] == "A2")["enunciado_formal"] = LEAN
    if erros_v3(e):
        falhas.append(f"enunciado_formal na afirmação deveria bastar para V3: {erros_v3(e)}")

    # leitura_formal: só vota em afirmação com enunciado_formal próprio; ali vale para V1
    def com_leitura(formal: bool) -> dict:
        e = base()
        e["auditorias"][0]["tipo"] = "leitura_formal"
        a2 = next(a for a in e["afirmacoes"] if a["id"] == "A2")
        a2.update(nivel="V1", estado="em_auditoria", auditorias=["AU1"])
        if formal:
            a2["enunciado_formal"] = LEAN
        return e
    todos = lambda e: v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"})
    if not any("leitura_formal" in m for m in todos(com_leitura(False))):
        falhas.append("leitura_formal aceita em afirmação sem enunciado_formal")
    if not any(m.startswith("A2: V1") for m in todos(com_leitura(False))):
        falhas.append("V1 empírica aceita só com leitura_formal")
    if any(m.startswith("A2:") for m in todos(com_leitura(True))):
        falhas.append(f"V1 formal com leitura_formal deveria passar: {todos(com_leitura(True))}")

    # o schema aceita o campo novo na afirmação e recusa valor que não é link
    schema = json.loads(v.SCHEMA.read_text(encoding="utf-8"))
    val = Draft202012Validator(schema, format_checker=FormatChecker())
    e = base()
    e["auditorias"] = []
    a2 = next(a for a in e["afirmacoes"] if a["id"] == "A2")
    a2.update(nivel="V0", estado="registrada", auditorias=[], enunciado_formal=LEAN)
    if list(val.iter_errors(e)):
        falhas.append("schema recusou 'enunciado_formal' válido na afirmação")
    a2["enunciado_formal"] = "Teto01.lean"
    if not list(val.iter_errors(e)):
        falhas.append("schema aceitou 'enunciado_formal' que não é link")
    a2["enunciado_formal"] = "https://github.com/farosscience/faros/blob/main/x.lean"
    if not list(val.iter_errors(e)):
        falhas.append("schema aceitou 'enunciado_formal' sem commit fixo")

    # anonimato só por pedido explícito, não pelo tamanho do texto (revisão geral 01/12/2026)
    longo = "Fulana de Tal da Silva Souza Pereira Lima Costa (amiga do autor)"
    if v.nome_auditor({"auditor": longo}) != "Fulana de Tal da Silva Souza Pereira Lima Costa":
        falhas.append("nome longo foi anonimizado sem pedido")
    if v.nome_auditor({"auditor": "Ana", "anonimo": True}) != v.ANONIMO:
        falhas.append("anonimo: true não anonimizou")

    # dado arquivado: licença aberta permitida passa; licença sem permissão falha
    e = base()
    e["dados"] = [{"nome": "x", "url": "https://example.org", "licenca": "Apache-2.0",
                   "hospedagem": "arquivado", "versao": None, "sha256": None}]
    if any("arquivado" in m for m in v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"})):
        falhas.append("Apache-2.0 arquivado deveria passar")
    e["dados"][0]["licenca"] = "LicenseRef-termos-do-servico"
    if not any("arquivado" in m for m in v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"})):
        falhas.append("termos de serviço arquivado deveria falhar")

    # auditoria com cega: false não vota (caso AU5 da RAM-06)
    e = base()
    e["auditorias"][2]["cega"] = False
    if not any(m.startswith("A2:") and "quórum" in m
               for m in v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"})):
        falhas.append("voto com cega: false ainda conta para o quórum")

    for f in falhas:
        print("FALHA", f)
    print("OK: testes do validate.py passaram." if not falhas else f"{len(falhas)} falha(s).")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
