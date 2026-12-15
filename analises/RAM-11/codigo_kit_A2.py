#!/usr/bin/env python3
"""Código do kit dos votos antigos da RAM-11 A2 (AUDITAR, "Integridade das entregas", item 5; 15/12/2026, ~10h15).

Os votos AU3 (texto_votado d2081d9) e AU5 (55db464) são anteriores ao bloco RECIBO (09/12/2026) e ao site: não há
recibo a conferir. O código é calculado do conteúdo que a pessoa colou e anexou na etapa 1, como estava no commit do
texto_votado, pela mesma conta do recibo (scripts/gerar_site.py, recibo): SHA-256 do Texto 1 (o bloco de código da
"Etapa 1" na seção "RAM-11, tentativas T1 e T2" do AUDITAR.md) e de cada arquivo anexado, com o nome
(b"\\0" + nome + b"\\0" + conteúdo), sem a quebra de linha final; os 8 primeiros dígitos hex.

Uso: python3 analises/RAM-11/codigo_kit_A2.py [commit ...]   (padrão: d2081d9 55db464 HEAD)
"""
from __future__ import annotations

import hashlib
import re
import subprocess
import sys

ANEXOS = ("analises/RAM-11/PREREGISTRO.md", "analises/RAM-06/grafo.tsv")


def show(commit: str, caminho: str) -> str:
    return subprocess.run(["git", "show", f"{commit}:{caminho}"], capture_output=True, text=True, check=True).stdout


def codigo(commit: str) -> str:
    sec = show(commit, "AUDITAR.md")
    sec = sec[sec.index("## RAM-11, tentativas T1"):]
    bloco = sec[sec.index("**Etapa 1.**"):sec.index("**Etapa 2.**")]
    texto1 = re.search(r"```[a-z]*\n(.*?)\n```", bloco, re.S).group(1)
    h = hashlib.sha256(texto1.encode("utf-8"))
    for c in ANEXOS:
        h.update(b"\0" + c.rsplit("/", 1)[1].encode("utf-8") + b"\0" + show(commit, c).rstrip("\n").encode("utf-8"))
    return "FAROS-RAM-11-A2-" + h.hexdigest()[:8]


if __name__ == "__main__":
    for c in sys.argv[1:] or ["d2081d9", "55db464", "HEAD"]:
        print(c, codigo(c))
