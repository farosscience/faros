#!/usr/bin/env python3
"""Apuração mecânica das entregas da PAP-01 e da LTS-01 numa janela fixa (desvio PAP-01 D7 / LTS-01 D4).

Cada função implementa um item do desvio e não tem julgamento: recebe dados já publicados (manifesto, entregas,
transcrições) e devolve sempre o mesmo resultado. Qualquer pessoa refaz a apuração com:

    python scripts/apuracao.py analises/<EST>/janela/ENTREGAS.json

O formato do ENTREGAS.json está em `ler_entregas`. Nada aqui decide se a matemática está certa.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import sys
import unicodedata
from urllib.parse import urlsplit

try:  # usado como módulo (scripts.apuracao) ou como script
    from conferir_colado import conferir, resposta_que_vota, viu_etapa2
except ImportError:  # pragma: no cover
    from scripts.conferir_colado import conferir, resposta_que_vota, viu_etapa2

# ---------------------------------------------------------------- (b) janela fixa


def janela(abertura: str) -> tuple[dt.datetime, dt.datetime]:
    """Abertura AAAA-MM-DD → (início inclusivo, fim exclusivo), em UTC; o fim é 30 dias depois, 00:00:00 UTC."""
    d = dt.datetime.strptime(abertura, "%Y-%m-%d").replace(tzinfo=dt.timezone.utc)
    return d, d + dt.timedelta(days=30)


def carimbo_utc(carimbo: str) -> dt.datetime:
    """Carimbo do Google Forms em ISO 8601 com fuso (o formulário fica em UTC; outro fuso é convertido)."""
    c = dt.datetime.fromisoformat(carimbo.replace("Z", "+00:00"))
    if c.tzinfo is None:
        raise ValueError(f"carimbo sem fuso: {carimbo!r}")
    return c.astimezone(dt.timezone.utc)


def na_janela(carimbo: str, abertura: str) -> bool:
    ini, fim = janela(abertura)
    return ini <= carimbo_utc(carimbo) < fim


# ---------------------------------------------------------------- (d) plataforma observada

PLATAFORMAS = [  # (host, prefixo do caminho, plataforma); tabela fechada
    ("chatgpt.com", "/", "ChatGPT"), ("chat.openai.com", "/", "ChatGPT"),
    ("gemini.google.com", "/", "Gemini"), ("g.co", "/gemini/share/", "Gemini"),
    ("chat.maritaca.ai", "/", "Sabiá"),
    ("grok.com", "/", "Grok"), ("x.com", "/i/grok/share/", "Grok"),
    ("claude.ai", "/", "Claude"),
]


def plataforma(link: str) -> str | None:
    """Plataforma pelo domínio do link (https só); None = fora da lista. Subdomínios não contam."""
    try:
        u = urlsplit(link.strip())
    except ValueError:
        return None
    if u.scheme != "https" or u.username or u.password or u.port:
        return None
    host = (u.hostname or "").lower()
    for h, pref, nome in PLATAFORMAS:
        if host == h and u.path.startswith(pref):
            return nome
    return None


# ---------------------------------------------------------------- (e) justificativa mínima e vácuo

VEREDITOS = {  # rótulo do kit → (lado, subtipo)
    "FIEL": ("FIEL", "FIEL"), "FIEL, COM RESSALVAS": ("FIEL", "FIEL"),
    "MAIS FRACO": ("NAO_FIEL", "MAIS FRACO"), "MAIS FORTE": ("NAO_FIEL", "MAIS FORTE"),
    "OUTRO PROBLEMA": ("NAO_FIEL", "OUTRO PROBLEMA"),
    "FAITHFUL": ("FIEL", "FIEL"), "FAITHFUL, WITH CAVEATS": ("FIEL", "FIEL"),
    "WEAKER": ("NAO_FIEL", "MAIS FRACO"), "STRONGER": ("NAO_FIEL", "MAIS FORTE"),
    "DIFFERENT PROBLEM": ("NAO_FIEL", "OUTRO PROBLEMA"),
}
PADRAO_DIRECAO = {  # subtipo → (original ⇒ Lean, Lean ⇒ original)
    "FIEL": ("V", "V"), "MAIS FRACO": ("V", "F"), "MAIS FORTE": ("F", "V"), "OUTRO PROBLEMA": ("F", "F"),
}
VACUO_OK = {"NENHUM": None, "LEAN": "MAIS FRACO", "ORIGINAL": "MAIS FORTE", "AMBOS": "OUTRO PROBLEMA"}
VACUO_ROTULOS = {"NENHUM": "NENHUM", "NONE": "NENHUM", "LEAN": "LEAN", "CONJECTURA": "ORIGINAL",
                 "CLASSICAL": "ORIGINAL", "CLÁSSICO": "ORIGINAL", "CONJECTURE": "ORIGINAL", "AMBOS": "AMBOS", "BOTH": "AMBOS"}
VAL = {"VALE": "V", "HOLDS": "V", "FALHA": "F", "FAILS": "F"}

RE_VEREDITO = re.compile(r"^\s*(?:VEREDITO|VERDICT)\s*:\s*(.+?)\s*$", re.M)
RE_DIR1 = re.compile(r"^\s*(?:CONJECTURA|CONJECTURE|CLASSICAL|CL[AÁ]SSICO)\s*⇒\s*LEAN\s*:\s*(.*)$", re.M)
RE_DIR2 = re.compile(r"^\s*LEAN\s*⇒\s*(?:CONJECTURA|CONJECTURE|CLASSICAL|CL[AÁ]SSICO)\s*:\s*(.*)$", re.M)
RE_VACUO = re.compile(r"^\s*(?:V[AÁ]CUO|VACUOUS)\s*:\s*(.+?)\s*$", re.M)


def _palavras(texto: str) -> set[str]:
    t = unicodedata.normalize("NFC", texto).casefold()
    return set(re.findall(r"[\w'.]+", t))


def linha_direcao_ok(linha: str, nomes_lean: list[str], termos_original: list[str]) -> str | None:
    """'V' ou 'F' se a linha tem VALE/FALHA (HOLDS/FAILS), ≥1 nome do Lean e ≥1 termo do original; senão None."""
    m = re.match(r"\s*\**\s*(VALE|FALHA|HOLDS|FAILS)\b", linha, re.I)
    if not m:
        return None
    resto = unicodedata.normalize("NFC", linha).casefold()
    tem_nome = any(re.search(rf"(?<![\w.']){re.escape(n.casefold())}(?![\w'])", resto) for n in nomes_lean)
    tem_termo = any(re.search(rf"(?<!\w){re.escape(t.casefold())}(?!\w)", resto) for t in termos_original)
    return VAL[m.group(1).upper()] if (tem_nome and tem_termo) else None


def ler_voto(resposta: str, nomes_lean: list[str], termos_original: list[str]) -> tuple[dict | None, str]:
    """(voto, 'ok') ou (None, motivo). Voto = {lado, subtipo, rotulo, vacuo}. Motivos fixos: sem_veredito,
    nao_sei, veredito_desconhecido, sem_direcoes, justificativa_minima, direcoes_incoerentes, sem_vacuo,
    vacuo_desconhecido, vacuo_incoerente. A última linha de veredito vale."""
    vs = RE_VEREDITO.findall(resposta)
    if not vs:
        return None, "sem_veredito"
    rot = re.sub(r"[*`_<>]", "", vs[-1]).strip().upper()
    if rot in ("NÃO SEI", "NAO SEI", "DON'T KNOW", "DONT KNOW"):
        return None, "nao_sei"
    if rot not in VEREDITOS:
        return None, "veredito_desconhecido"
    lado, sub = VEREDITOS[rot]
    d1, d2 = RE_DIR1.findall(resposta), RE_DIR2.findall(resposta)
    if len(d1) != 1 or len(d2) != 1:
        return None, "sem_direcoes"
    a, b = linha_direcao_ok(d1[0], nomes_lean, termos_original), linha_direcao_ok(d2[0], nomes_lean, termos_original)
    if a is None or b is None:
        return None, "justificativa_minima"
    if (a, b) != PADRAO_DIRECAO[sub]:
        return None, "direcoes_incoerentes"
    vac = RE_VACUO.findall(resposta)
    if len(vac) != 1:
        return None, "sem_vacuo"
    v = VACUO_ROTULOS.get(re.sub(r"[*`_<>]", "", vac[0]).strip().upper())
    if v is None:
        return None, "vacuo_desconhecido"
    if VACUO_OK[v] is not None and VACUO_OK[v] != sub:
        return None, "vacuo_incoerente"
    return {"lado": lado, "subtipo": sub, "rotulo": rot, "vacuo": v}, "ok"


# ---------------------------------------------------------------- (c) decisão binária


def decidir(votos: list[dict]) -> dict:
    """votos: [{lado: FIEL|NAO_FIEL, subtipo, plataforma}] (só as válidas da janela, todas).
    Devolve {resultado: FIEL|NAO_FIEL|inconclusivo, motivo, n, fiel, nao_fiel, categoria_decidida}."""
    n = len(votos)
    cont = {"FIEL": [v for v in votos if v["lado"] == "FIEL"], "NAO_FIEL": [v for v in votos if v["lado"] == "NAO_FIEL"]}
    base = {"n": n, "fiel": len(cont["FIEL"]), "nao_fiel": len(cont["NAO_FIEL"]), "categoria_decidida": None}
    if n < 3:
        return {**base, "resultado": "inconclusivo", "motivo": "poucos votos"}
    super_ = [l for l in ("FIEL", "NAO_FIEL") if 4 * len(cont[l]) >= 3 * n]  # ≥ 3/4, sem arredondamento
    if not super_:
        return {**base, "resultado": "inconclusivo", "motivo": "sem supermaioria"}
    lado = super_[0]  # com n ≥ 3 só um lado pode ter ≥ 3/4
    if len({v["plataforma"] for v in cont[lado]}) < 2:
        return {**base, "resultado": "inconclusivo", "motivo": "sem diversidade"}
    cat = None
    if lado == "NAO_FIEL":
        nf = cont["NAO_FIEL"]
        cat = "nao_fiel_sem_subtipo"
        for s in ("MAIS FRACO", "MAIS FORTE", "OUTRO PROBLEMA"):
            if 4 * sum(v["subtipo"] == s for v in nf) >= 3 * len(nf):
                cat = s
    return {**base, "resultado": lado, "motivo": None, "categoria_decidida": cat}


def estado_da_afirmacao(dec: dict) -> str:
    if dec["resultado"] == "FIEL":
        return "confirmada"
    if dec["resultado"] == "NAO_FIEL":
        return "refutada"
    return "sem_quorum" if dec["motivo"] == "poucos votos" else "contestada"


# ---------------------------------------------------------------- (g) e (h): apuração de uma janela

FALHA_TECNICA = {"colado_oculto", "pdf_ausente"}


def avaliar_entrega(e: dict, item: dict, abertura: str) -> tuple[dict | None, str]:
    """Uma entrega isolada → (voto com plataforma, 'ok') ou (None, motivo). Não olha outras entregas."""
    if not na_janela(e["carimbo"], abertura):
        return None, "fora_da_janela"
    if e.get("codigo_kit") not in item["codigos_kit"]:
        return None, "material_fora_do_manifesto"
    plat = plataforma(e["link"])
    if plat is None:
        return None, "plataforma_fora_da_lista"
    if e.get("operada_pelo_autor"):
        return None, "operada_pelo_autor"
    if not e.get("cega", False):
        return None, "nao_cega"
    tr = e.get("transcricao")
    if not isinstance(tr, dict):
        return None, "sem_evidencia"
    ok, motivo = conferir(tr, item["texto1"], item["texto2"], pdf=item.get("pdf", False), texto1b=item.get("texto1b"))
    try:
        resp = resposta_que_vota(tr)
    except (StopIteration, IndexError, KeyError):
        resp = ""
    # kit com PDF: a IA respondeu só SOURCE PDF MISSING (o colado conferiu; a pessoa não seguiu para a etapa 2)
    if item.get("pdf") and "SOURCE PDF MISSING" in resp and motivo in ("ok", "sem_texto2", "texto2_diferente"):
        return None, "pdf_ausente"
    if not ok:
        return None, motivo
    voto, motivo = ler_voto(resp, item["nomes_lean"], item["termos_original"])
    if voto is None:
        return None, motivo
    return {**voto, "plataforma": plat}, "ok"


def _chaves_conversa(e: dict) -> tuple[str, str]:
    """(link normalizado, transcrição canônica) — a mesma conversa entregue de novo bate em uma das duas."""
    tr = e.get("transcricao")
    corpo = json.dumps(tr.get("mensagens"), ensure_ascii=False, sort_keys=True) if isinstance(tr, dict) else ""
    return e["link"].strip().rstrip("/"), corpo


def apurar_item(entregas: list[dict], item: dict, abertura: str) -> dict:
    """Todas as entregas de um item → {validas, invalidas, decisao}. Regras de (g), mecânicas, sem pergunta à
    pessoa: por pessoa (conta Google verificada, `pessoa`), em qualquer língua, conta a primeira pelo carimbo; uma
    só reentrada, e só se a primeira caiu por falha técnica da própria regra (colado oculto, PDF ausente) e o link
    dela não mostra o Texto 2; as seguintes são duplicatas. A mesma conversa (link ou transcrição) já entregue
    antes, por qualquer pessoa, é inválida e gasta a vez de quem a entregou."""
    validas, invalidas = [], []
    links, corpos = set(), set()
    tentativas: dict[str, int] = {}
    pode_reentrar: dict[str, bool] = {}
    for e in sorted(entregas, key=lambda x: (carimbo_utc(x["carimbo"]), x["id"])):
        p = e["pessoa"]
        n = tentativas.get(p, 0)
        if n >= 2 or (n == 1 and not pode_reentrar.get(p)):
            invalidas.append({"id": e["id"], "motivo": "duplicata"})
            continue
        tentativas[p] = n + 1
        pode_reentrar[p] = False
        link, corpo = _chaves_conversa(e)
        repetida = link in links or (corpo and corpo in corpos)
        links.add(link)
        if corpo:
            corpos.add(corpo)
        if repetida:
            invalidas.append({"id": e["id"], "motivo": "conversa_repetida"})
            continue
        voto, motivo = avaliar_entrega(e, item, abertura)
        if voto is None:
            invalidas.append({"id": e["id"], "motivo": motivo})
            tr = e["transcricao"] if isinstance(e.get("transcricao"), dict) else {"mensagens": []}
            pode_reentrar[p] = n == 0 and motivo in FALHA_TECNICA and not viu_etapa2(tr, item["texto2"])
            continue
        validas.append({"id": e["id"], "pessoa": p, **voto})
    return {"validas": validas, "invalidas": invalidas, "decisao": decidir(validas)}


# ---------------------------------------------------------------- (h) contestação


def contestacao_entra(copia: dict, abertura: str) -> bool:
    """Regra escrita antes: cópia do Google com assinatura DKIM válida (domínio google.com, conferida por quem
    quiser no e-mail original) e horário dentro da janela → a entrega entra. `copia` = {dkim_ok, dkim_dominio,
    carimbo}."""
    return (copia.get("dkim_ok") is True and str(copia.get("dkim_dominio", "")).lower() == "google.com"
            and na_janela(copia["carimbo"], abertura))


# ---------------------------------------------------------------- linha de comando


def ler_entregas(caminho: str) -> dict:
    """ENTREGAS.json = {abertura: AAAA-MM-DD, itens: {<id>: {codigos_kit, texto1, texto1b (LTS-01), texto2, pdf, nomes_lean,
    termos_original}}, entregas: [{id, item, pessoa, carimbo, link, codigo_kit, cega, operada_pelo_autor,
    transcricao}]}."""
    return json.loads(open(caminho, encoding="utf-8").read())


def main(argv: list[str]) -> int:
    if len(argv) < 2:
        print(__doc__)
        return 2
    d = ler_entregas(argv[1])
    for iid, item in sorted(d["itens"].items()):
        r = apurar_item([e for e in d["entregas"] if e["item"] == iid], item, d["abertura"])
        dec = r["decisao"]
        print(f"{iid}: {dec['resultado']}" + (f" ({dec['motivo']})" if dec["motivo"] else "")
              + f" — válidas {dec['n']} (FIEL {dec['fiel']}, NÃO FIEL {dec['nao_fiel']})"
              + (f"; subtipo {dec['categoria_decidida']}" if dec["categoria_decidida"] else "")
              + f"; inválidas {len(r['invalidas'])}")
        for inv in r["invalidas"]:
            print(f"    inválida {inv['id']}: {inv['motivo']}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
