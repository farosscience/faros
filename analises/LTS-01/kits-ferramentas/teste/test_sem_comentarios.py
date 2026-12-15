#!/usr/bin/env python3
"""Desvio D3, item j, da LTS-01 (15/12/2026, ~10h; auditoria GPT R4): o .lean da etapa 1 vai sem comentários, com o
código igual; o arquivo inteiro vai na etapa 2. Testa gerar_kits.sem_comentarios em casos inventados e nos .lean dos
kits do repositório (os comentários que o GPT apontou: interpretação, equivalência, controles, IA que formalizou).

Uso: python3 -I test_sem_comentarios.py
"""
from __future__ import annotations

import importlib.util
import re
import sys
from pathlib import Path

FERR = Path(__file__).resolve().parent.parent
spec = importlib.util.spec_from_file_location("gerar_kits", FERR / "gerar_kits.py")
gk = importlib.util.module_from_spec(spec)
sys.modules["gerar_kits"] = gk
spec.loader.exec_module(gk)

falhas: list[str] = []


def ok(cond: bool, nome: str) -> None:
    print(("ok    " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def codigo(t: str) -> str:
    """Só os tokens de código, para comparar antes/depois sem espaços."""
    return re.sub(r"\s+", "", t)


ex = '''import Mathlib

/-!
# Título
Formalization: AI-generated with Claude Code (model x).
Formalization notes:
* This reading reproduces the entry's data.
* Controls proved in the proof file: a(1..5).
/- comentário aninhado -/ ainda comentário
-/

/-- docstring: equivalent to the source. -/
def a (n : ℕ) : ℕ := n + 1 -- comentário de linha
def s : String := "texto com -- e /- dentro -/ da string"
def c : Char := '-'
theorem main : a 1 = 2 := by rfl
'''
r = gk.sem_comentarios(ex)
ok("Formalization" not in r and "Controls" not in r and "reproduces" not in r and "equivalent" not in r
   and "aninhado" not in r and "comentário de linha" not in r, "tira docstring, /-! -/, aninhado e --")
ok('"texto com -- e /- dentro -/ da string"' in r and "'-'" in r, "strings e caracteres literais ficam")
ok("def a (n : ℕ) : ℕ := n + 1" in r and "theorem main : a 1 = 2 := by rfl" in r and r.startswith("import Mathlib"),
   "o código fica igual")
ok("\n\n\n" not in r, "sem linhas vazias em sequência")
try:
    gk.sem_comentarios("def x := 1 /- sem fim")
    ok(False, "comentário de bloco sem fechamento é recusado")
except gk.Recusa:
    ok(True, "comentário de bloco sem fechamento é recusado")

# os .lean dos kits do repositório: nada de comentário depois; código igual ao de antes sem os comentários
kits = sorted((FERR.parent / "kits").glob("LTS-01-A*/LTS-01-A*.lean.txt"))
kits = [k for k in kits if not k.name.endswith("-completo.lean.txt")]
ok(len(kits) >= 1, f"há .lean nos kits ({len(kits)})")
for k in kits:
    t = k.read_text(encoding="utf-8")
    corpo = t.split("\n\n", 1)[1] if t.startswith("--") else t
    r = gk.sem_comentarios(corpo)
    sinais = re.findall(r"(?i)claude|anthropic|gpt|openai|gemini|formalization|reproduces|equivalent|controls? proved", r)
    ok(not sinais and "--" not in r.replace("'-'", "") and "/-" not in r, f"{k.parent.name}: etapa 1 sem comentários {sinais[:2]}")
    ok(codigo(gk.sem_comentarios(r)) == codigo(r), f"{k.parent.name}: idempotente")

print(f"\n{len(falhas)} falha(s).")
sys.exit(1 if falhas else 0)
