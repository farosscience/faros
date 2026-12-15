#!/usr/bin/env python3
"""Conferência do texto colado numa entrega da PAP-01 ou da LTS-01 (desvio PAP-01 D7 / LTS-01 D4, item (f)).

Entrada: a transcrição da página do link salva no recebimento (JSON), no formato
    {"mensagens": [{"autor": "pessoa" | "assistente", "texto": "...", "anexos": [{"nome": "...", "oculto": bool}]}]}
e os textos do kit (Texto 1 e Texto 2, como o "Copiar tudo" os entrega).

Regra (igual para qualquer plataforma):
  - a 1ª mensagem da pessoa é igual ao Texto 1 do kit, PRESERVANDO todos os símbolos e a pontuação; a normalização
    mexe só em espaços e quebras de linha, aspas tipográficas e markdown (aceita-se também o texto do kit como o
    markdown dele seria exibido, nunca um símbolo solto removido);
  - exatamente uma mensagem da pessoa antes do Texto 2 (na LTS-01, que tem a etapa 1b, exatamente o Texto 1 e o
    Texto 1b, nessa ordem), e a mensagem seguinte da pessoa é o Texto 2 do kit;
  - nenhum anexo oculto em nenhuma mensagem da pessoa; no kit com PDF, a 1ª mensagem pode ter um anexo visível (o PDF);
  - o voto é a resposta do assistente que vem logo depois da 1ª mensagem da pessoa.

Uso: python scripts/conferir_colado.py transcricao.json texto1.txt texto2.txt [--pdf]
Sai com 0 se confere; imprime o motivo e sai com 1 se não. Também imprime o SHA-256 da 1ª mensagem normalizada.
"""
from __future__ import annotations

import hashlib
import json
import re
import sys
import unicodedata

ASPAS = str.maketrans({"“": '"', "”": '"', "„": '"', "«": '"', "»": '"',
                       "‘": "'", "’": "'", "‚": "'"})
ESPACOS = re.compile(r"[\s  -​  　﻿]+")


def normalizar(texto: str) -> str:
    """NFC; aspas tipográficas viram retas; toda sequência de espaços e quebras vira um espaço; pontas aparadas.
    Nenhum outro caractere é tocado (operadores, parênteses, pontuação ficam)."""
    t = unicodedata.normalize("NFC", texto).translate(ASPAS)
    return ESPACOS.sub(" ", t).strip()


CERCA = re.compile(r"^\s*(```|~~~)[^\n`]*$")


def exibir_markdown(texto: str) -> str:
    """Como o markdown do PRÓPRIO texto do kit seria exibido: tira linhas de cerca de código, '#' de título no começo
    da linha, '**'/'__' e '*'/'_' de ênfase e crases, só quando em pares que fecham na mesma linha e fora de cercas.
    Um símbolo solto (por exemplo '*' de multiplicação sem par) fica."""
    saida, em_codigo = [], False
    for linha in texto.split("\n"):
        if CERCA.match(linha):
            em_codigo = not em_codigo
            continue
        if not em_codigo:
            linha = re.sub(r"^\s{0,3}#{1,6}\s+", "", linha)
            linha = re.sub(r"\*\*(\S(?:.*?\S)?)\*\*", r"\1", linha)
            linha = re.sub(r"__(\S(?:.*?\S)?)__", r"\1", linha)
            linha = re.sub(r"(?<![\w*])\*(\S(?:.*?\S)?)\*(?![\w*])", r"\1", linha)
            linha = re.sub(r"(?<!\w)_(\S(?:.*?\S)?)_(?!\w)", r"\1", linha)
            linha = re.sub(r"`([^`\n]+)`", r"\1", linha)
        saida.append(linha)
    return "\n".join(saida)


def igual_ao_kit(mensagem: str, kit: str) -> bool:
    m = normalizar(mensagem)
    return m in (normalizar(kit), normalizar(exibir_markdown(kit)))


def conferir(transcricao: dict, texto1: str, texto2: str, pdf: bool = False, texto1b: str | None = None) -> tuple[bool, str]:
    """(True, 'ok') ou (False, motivo). Motivos fixos: sem_mensagens, autor_invalido, colado_oculto, anexo_a_mais,
    texto1_diferente, sem_texto2, mensagem_antes_do_texto2, texto2_diferente, sem_resposta."""
    msgs = transcricao.get("mensagens")
    if not isinstance(msgs, list) or not msgs:
        return False, "sem_mensagens"
    if any(not isinstance(m, dict) or m.get("autor") not in ("pessoa", "assistente") for m in msgs):
        return False, "autor_invalido"
    pessoa = [i for i, m in enumerate(msgs) if m["autor"] == "pessoa"]
    if not pessoa:
        return False, "sem_mensagens"
    for i in pessoa:
        if any(a.get("oculto", True) for a in (msgs[i].get("anexos") or [])):
            return False, "colado_oculto"
    p1 = msgs[pessoa[0]]
    anexos1 = p1.get("anexos") or []
    if len(anexos1) > (1 if pdf else 0) or any(len(msgs[i].get("anexos") or []) for i in pessoa[1:]):
        return False, "anexo_a_mais"
    if not igual_ao_kit(p1.get("texto", ""), texto1):
        return False, "texto1_diferente"
    seq = [texto1b, texto2] if texto1b is not None else [texto2]  # LTS-01: Texto 1b entre o 1 e o 2 (desvio D4 (f))
    if len(pessoa) < 1 + len(seq):
        return False, "sem_texto2"
    for j, esperado in enumerate(seq, start=1):
        if not igual_ao_kit(msgs[pessoa[j]].get("texto", ""), esperado):
            # a mensagem da pessoa nessa posição não é a do kit: houve outra mensagem antes (ou o texto mudou)
            if any(igual_ao_kit(msgs[i].get("texto", ""), esperado) for i in pessoa[j + 1:]):
                return False, "mensagem_antes_do_texto2"
            return False, "texto2_diferente"
    resp = msgs[pessoa[0] + 1] if pessoa[0] + 1 < len(msgs) else None
    if resp is None or resp["autor"] != "assistente" or pessoa[0] + 1 >= pessoa[1]:
        return False, "sem_resposta"
    return True, "ok"


def resposta_que_vota(transcricao: dict) -> str:
    """Texto da resposta do assistente logo depois da 1ª mensagem da pessoa (o voto)."""
    msgs = transcricao["mensagens"]
    i = next(i for i, m in enumerate(msgs) if m["autor"] == "pessoa")
    return msgs[i + 1]["texto"]


def viu_etapa2(transcricao: dict, texto2: str) -> bool:
    """A pessoa mandou o Texto 2 nessa conversa (usado pela regra de reentrada, item (g))."""
    return any(m.get("autor") == "pessoa" and igual_ao_kit(m.get("texto", ""), texto2)
               for m in transcricao.get("mensagens") or [])


def main(argv: list[str]) -> int:
    if len(argv) < 4:
        print(__doc__)
        return 2
    tr = json.loads(open(argv[1], encoding="utf-8").read())
    t1 = open(argv[2], encoding="utf-8").read()
    t2 = open(argv[3], encoding="utf-8").read()
    ok, motivo = conferir(tr, t1, t2, pdf="--pdf" in argv)
    primeira = next((m.get("texto", "") for m in tr.get("mensagens") or [] if m.get("autor") == "pessoa"), "")
    print("sha256 da 1ª mensagem normalizada:", hashlib.sha256(normalizar(primeira).encode("utf-8")).hexdigest())
    print("confere" if ok else f"NÃO confere: {motivo}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
