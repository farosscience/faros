#!/usr/bin/env python3
"""Confere uma entrega contra o kit (auditoria GPT de 15/12/2026, B2; AUDITAR, "Integridade das entregas", item 3).

Uso:
    python scripts/conferir_colado.py <kit> <transcricao> [en]

<transcricao> é a conversa compartilhada, mensagem por mensagem, na ordem do link, salva por quem registra em um
destes dois formatos (sem juízo de ninguém sobre o conteúdo):

  - texto: cada mensagem começa por uma linha só com "=== PESSOA ===" ou "=== ASSISTENTE ===" (o resto da
    mensagem vem nas linhas seguintes, como o link a mostra);
  - JSON: uma lista de mensagens [{"autor": "pessoa" | "assistente", "texto": "..."}] (aceita também
    "role": "user" | "assistant" e "content"), por exemplo convertida do JSON público da conversa.

O script diz:

  1. COLADO (acréscimo de 15/12/2026, ~10h; fluxo "cole na caixa de mensagem, não anexe arquivo"): se a PRIMEIRA
     mensagem da pessoa é igual ao texto do kit, na versão do commit em que o script roda. Kit com "Copiar tudo":
     o texto inteiro do "Copiar tudo" (aviso, Texto 1, arquivos e linha final); kit sem "Copiar tudo" (kits que
     rodam código com arquivos de dados anexados): o Texto 1. Igual quer dizer igual depois de tirar a
     formatação: só letras e dígitos, em NFC (a prática do AUDITAR, item 2). Nada antes nem depois conta como
     igual: texto acrescentado (uma instrução a mais), texto faltando ou colado oculto (anexo que o link não mostra)
     dão "não confere" e o voto não conta. Exceção única: no kit com o PDF da fonte, linhas da 1ª mensagem que são
     só o nome de um arquivo .pdf (o anexo, como a página o mostra) são retiradas antes da comparação, no máximo uma.
  2. ÂNCORAS (só kits com o PDF da fonte): se a primeira resposta do assistente traz as 3 linhas 'ÂNCORA n = ...'
     (ou 'ANCHOR n = ...') e as 8 primeiras palavras de cada uma têm o SHA-256 que o kit publicou.

Imprime o SHA-256 do arquivo da transcrição, o diagnóstico e sai com 0 só se tudo confere. Rode no commit do
texto_votado.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import gerar_site as g  # noqa: E402

MARCA_MSG = re.compile(r"^===\s*(PESSOA|ASSISTENTE)\s*===\s*$", re.M)
LINHA_PDF = re.compile(r"^\s*[^\n/\\]{1,200}\.pdf\s*$", re.I)


def so_letras_digitos(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFC", texto) if c.isalnum())


def mensagens(transcricao: str) -> list[tuple[str, str]]:
    """[(autor, texto)] na ordem do link; autor = 'pessoa' ou 'assistente'. Formato desconhecido: lista vazia."""
    t = transcricao.lstrip("﻿")
    if t.lstrip().startswith("["):
        try:
            dados = json.loads(t)
        except ValueError:
            return []
        out = []
        for m in dados if isinstance(dados, list) else []:
            if not isinstance(m, dict):
                return []
            autor = str(m.get("autor") or m.get("role") or "").lower()
            autor = {"user": "pessoa", "assistant": "assistente"}.get(autor, autor)
            texto = m.get("texto", m.get("content", ""))
            if autor not in ("pessoa", "assistente") or not isinstance(texto, str):
                return []
            out.append((autor, texto))
        return out
    partes = MARCA_MSG.split(t)
    if len(partes) < 3:
        return []
    return [(partes[i].lower(), partes[i + 1].strip("\n")) for i in range(1, len(partes) - 1, 2)]


def ancoras_na_resposta(resposta: str) -> dict[int, str]:
    """Última ocorrência de cada 'ÂNCORA n = ...' / 'ANCHOR n = ...' na resposta (linhas que começam por '(' são o
    pedido do kit, não a resposta)."""
    achadas = {}
    for m in re.finditer(r"(?:ÂNCORA|ANCORA|ANCHOR)\s*([123])\s*=\s*(.+)", resposta, flags=re.I):
        resto = m.group(2).strip()
        if resto.startswith("("):
            continue
        achadas[int(m.group(1))] = resto
    return achadas


def esperado_do_kit(k: dict, lang: str) -> str:
    return g.texto_tudo(k, lang) if k.get("colar_tudo") else g.ler_texto(g.kl(k, lang)["etapa1"]["texto"])


def conferir(kid: str, transcricao: str, lang: str = "pt") -> dict:
    cfg = g.carregar_cfg()
    k = next((x for x in cfg["kits"] if x["id"] == kid), None)
    if k is None:
        raise SystemExit(f"{kid}: kit não encontrado")
    msgs = mensagens(transcricao)
    res = {"colado": False, "ancoras": None, "codigo": g.recibo(k, lang)["codigo"], "diagnostico": "",
           "pdf_retirado": 0}
    if not msgs:
        res["diagnostico"] = "transcrição sem mensagens marcadas (=== PESSOA === / === ASSISTENTE === ou JSON)"
    elif msgs[0][0] != "pessoa":
        res["diagnostico"] = "a primeira mensagem do link não é da pessoa"
    else:
        primeira = msgs[0][1]
        if k.get("fonte_pdf"):
            linhas = primeira.split("\n")
            pdfs = [i for i, l in enumerate(linhas) if LINHA_PDF.match(l)]
            if len(pdfs) <= 1:
                res["pdf_retirado"] = len(pdfs)
                primeira = "\n".join(l for i, l in enumerate(linhas) if i not in pdfs)
        esp, got = so_letras_digitos(esperado_do_kit(k, lang)), so_letras_digitos(primeira)
        if esp and got == esp:
            res["colado"], res["diagnostico"] = True, "1ª mensagem igual ao kit"
        elif esp and esp in got:
            res["diagnostico"] = f"1ª mensagem contém o kit com acréscimo ({len(got) - len(esp)} letras/dígitos a mais)"
        elif not got:
            res["diagnostico"] = "1ª mensagem vazia no link (colado oculto ou só anexo)"
        else:
            res["diagnostico"] = "1ª mensagem diferente do kit (alterada, incompleta ou de outra versão)"
    if k.get("fonte_pdf"):
        anc = (k["fonte_pdf"] or {}).get("ancoras") or []
        resposta = next((t for a, t in msgs[1:] if a == "assistente"), "") if msgs else ""
        resp = ancoras_na_resposta(resposta)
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
    print(f"colado_conferido = {'true' if r['colado'] else 'false'} ({r['diagnostico']})")
    if r["ancoras"] is not None:
        print(f"ancoras_pdf = {'true' if r['ancoras'] else 'false'}")
    return 0 if r["colado"] and r["ancoras"] is not False else 1


if __name__ == "__main__":
    sys.exit(main())
