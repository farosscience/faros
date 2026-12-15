#!/usr/bin/env python3
"""Confere uma entrega contra o kit (auditoria GPT de 15/12/2026, B2; AUDITAR, "Integridade das entregas").

Uso:
    python scripts/conferir_colado.py <kit> <transcricao.txt> [en]

<transcricao.txt> é o texto da conversa compartilhada, como o link o mostra (texto da página ou o JSON público da
conversa convertido em texto), salvo por quem registra. O script diz, sem juízo de ninguém:

  1. COLADO: se o texto inteiro do "Copiar tudo" do kit (aviso, Texto 1, arquivos e linha final), na versão do
     commit em que o script roda, aparece na transcrição. A comparação ignora formatação: só letras e dígitos,
     em NFC (a prática do AUDITAR, item 2). Se o assistente esconde o colado (anexo oculto), a conferência falha
     e o voto não conta: esconder o colado deixa de ser compensado pelo recibo.
  2. ÂNCORAS (só kits com o PDF da fonte): se a resposta traz as 3 linhas 'ÂNCORA n = ...' (ou 'ANCHOR n = ...')
     e as 8 primeiras palavras de cada uma têm o SHA-256 que o kit publicou.

Imprime o SHA-256 do arquivo da transcrição e sai com 0 só se tudo confere. Rode no commit do texto_votado.
"""
from __future__ import annotations

import hashlib
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gerar_site as g  # noqa: E402


def so_letras_digitos(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFC", texto) if c.isalnum())


def ancoras_na_resposta(transcricao: str) -> dict[int, str]:
    """Última ocorrência de cada 'ÂNCORA n = ...' / 'ANCHOR n = ...' (a resposta vem depois do colado, que só
    traz as linhas com '(página impressa ...)')."""
    achadas = {}
    for m in re.finditer(r"(?:ÂNCORA|ANCORA|ANCHOR)\s*([123])\s*=\s*(.+)", transcricao, flags=re.I):
        resto = m.group(2).strip()
        if resto.startswith("("):
            continue  # é o pedido do aviso, não a resposta
        achadas[int(m.group(1))] = resto
    return achadas


def conferir(kid: str, transcricao: str, lang: str = "pt") -> dict:
    cfg = g.carregar_cfg()
    k = next((x for x in cfg["kits"] if x["id"] == kid), None)
    if k is None:
        raise SystemExit(f"{kid}: kit não encontrado")
    esperado = so_letras_digitos(g.texto_tudo(k, lang))
    res = {"colado": bool(esperado) and esperado in so_letras_digitos(transcricao), "ancoras": None,
           "codigo": g.recibo(k, lang)["codigo"]}
    if k.get("fonte_pdf"):
        anc = (k["fonte_pdf"] or {}).get("ancoras") or []
        resp = ancoras_na_resposta(transcricao)
        res["ancoras"] = len(anc) == 3 and all(
            hashlib.sha256(g.normalizar_ancora(resp.get(i, "")).encode("utf-8")).hexdigest() == a["sha256_seguinte"]
            for i, a in enumerate(anc, 1))
    return res


def main() -> int:
    if len(sys.argv) < 3:
        print(__doc__)
        return 2
    kid, arq = sys.argv[1], Path(sys.argv[2])
    lang = sys.argv[3] if len(sys.argv) > 3 else "pt"
    dados = arq.read_bytes()
    r = conferir(kid, dados.decode("utf-8"), lang)
    print(f"SHA-256 da transcrição = {hashlib.sha256(dados).hexdigest()}")
    print(f"código do kit (neste commit) = {r['codigo']}")
    print(f"colado_conferido = {'true' if r['colado'] else 'false'}")
    if r["ancoras"] is not None:
        print(f"ancoras_pdf = {'true' if r['ancoras'] else 'false'}")
    return 0 if r["colado"] and r["ancoras"] is not False else 1


if __name__ == "__main__":
    sys.exit(main())
