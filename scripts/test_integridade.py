#!/usr/bin/env python3
"""Testes da integridade das entregas (auditoria GPT de 15/12/2026: B2, B3 e R7; AUDITAR, item 3a e
"Integridade das entregas").

Rodar: python scripts/test_integridade.py

Cada ataque que a auditoria relatou contra o validador vira um caso que tem de ser recusado:
  B3.1 três variantes do mesmo nome votando no mesmo item;          B3.2 nome do mantenedor como externo;
  B3.3 votos sobre textos diferentes;                                B3.4 voto depois do primeiro quórum mudando o
  resultado (3 confirmam + 2 refutam virava contestada; 4 unânimes);  B3.5 entrega fora do registro público;
  R7  quórum só com Claude;  B2 colado que não confere com o kit, colado oculto e PDF sem âncoras.
Mais: identificador persistente coerente no catálogo, cadeia do registro, nao_conta (AU6 da TETO-01).
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as v  # noqa: E402
import gerar_site as g  # noqa: E402
from test_desvio_registradores import Caso, escrever_registro  # noqa: E402

SCHEMA = Draft202012Validator(json.loads(v.SCHEMA.read_text(encoding="utf-8")), format_checker=FormatChecker())
LEAN = "https://github.com/exemplo/exemplo/blob/0123456789abcdef0123456789abcdef01234567/x.lean"
COD = "FAROS-TETO-01-A1-0123abcd"
falhas: list[str] = []


def ok(cond: bool, rotulo: str, extra="") -> None:
    if cond:
        print("ok   ", rotulo)
    else:
        falhas.append(f"{rotulo} {extra}")


class Item:
    """Entrada TETO-01 real com um item inventado A1 (afirmação provada em Lean) e votos inventados recebidos
    depois da vigência (que o teste põe em 01/12/2026, para as datas não ficarem no futuro)."""

    def __init__(self):
        with (v.ENTRADAS / "TETO-01.yaml").open(encoding="utf-8") as f:
            self.e = copy.deepcopy(v.normalizar(yaml.load(f, Loader=v.LoaderSemDuplicatas)))
        self.e["auditorias"] = []
        self.e["afirmacoes"] = [{"id": "A1", "texto": "item inventado", "evidencia": "teste", "nivel": "V0",
                                 "estado": "registrada", "auditorias": [], "enunciado_formal": LEAN}]
        self.e["estado"] = "aberta"
        self.reg: list[tuple[str, str, str]] = []
        self.n = 0
        escrever_registro(self.reg)

    @property
    def a1(self):
        return self.e["afirmacoes"][0]

    def voto(self, veredito="confirma", nome=None, ident=None, provedor="OpenAI", modelo="GPT", cod=COD,
             registrar=True, **troca) -> dict:
        self.n += 1
        sha = hashlib.sha256(f"entrega {self.n}".encode()).hexdigest()
        quando = f"2026-12-14T12:{self.n:02d}:00Z"
        a = {"id": f"AU{self.n}", "data": "2026-12-14", "auditor": nome or f"leitor {self.n}",
             "identificador": ident or f"P{self.n:04d}", "protocolo": "faros-v0.1", "tipo": "leitura_formal",
             "texto_votado": "3f26439", "cega": True, "operada_pelo_autor": False, "veredito": veredito,
             "resumo": "teste", "agente": {"modelo": modelo, "provedor": provedor, "declarado": True},
             "conferencia": {"link": f"https://exemplo.invalid/{self.n}", "codigo_kit": cod,
                             "sha256_entrega": sha, "colado_conferido": True}}
        a.update(troca)
        self.e["auditorias"].append(a)
        self.a1["auditorias"].append(a["id"])
        if registrar:
            self.reg.append((quando, "TETO-01-A1", sha))
            escrever_registro(self.reg)
        return a

    def fecha(self, estado, nivel):
        self.a1.update(estado=estado, nivel=nivel)
        return self

    def erros(self) -> list[str]:
        sch = [f"schema: {x.message}" for x in SCHEMA.iter_errors(self.e)]
        return sch + v.checar_entrada("TETO-01", self.e, {"TETO-01", "FAR-01", "LTS-01", "PAP-01"}) \
            + v.ler_registro_entregas()[1]


def espera(rotulo: str, caso, deve_falhar: bool, trecho: str = "") -> None:
    erros = caso.erros() if hasattr(caso, "erros") else caso
    tem = any(trecho in m for m in erros) if trecho else bool(erros)
    if deve_falhar:
        ok(tem, rotulo, f"(deveria falhar com {trecho!r}; erros: {erros})")
    else:
        ok(not erros, rotulo, f"(deveria passar; erros: {erros})")


def casos_validador() -> None:
    # ---- base: 3 votos novos, completos, confirmam
    c = Item()
    for _ in range(3):
        c.voto()
    espera("base: 3 de 3 completos = confirmada, V2", c.fecha("confirmada", "V2"), False)

    # ---- B3.1 identidade canônica
    for nomes in (("Maria da Silva", "maria  da silva", "MARÍA DA SILVA (amiga do autor)"),
                  ("Maria Silva", "Silva Maria", "Outra Pessoa")):
        c = Item()
        for nm in nomes:
            c.voto(nome=nm)
        espera(f"B3.1 variantes do mesmo nome {nomes[:2]}", c.fecha("confirmada", "V2"), True, "mesmo leitor")
    c = Item()
    c.voto(ident="P0007"); c.voto(nome="Nome Diferente", ident="P0007"); c.voto()
    espera("B3.1 mesmo identificador com nomes diferentes", c.fecha("confirmada", "V2"), True, "mesmo leitor")
    ents = {"X": (None, {"auditorias": [{"identificador": "P0001", "auditor": "Ana Lima"}]}),
            "Y": (None, {"auditorias": [{"identificador": "P0001", "auditor": "Bia Rocha"},
                                        {"identificador": "P0002", "auditor": "ana lima"}]})}
    errs = v.checar_identidades(ents)
    ok(any("P0001 usado para nomes diferentes" in m for m in errs), "B3.1 catálogo: um identificador, dois nomes")
    ok(any("identificadores diferentes" in m for m in errs), "B3.1 catálogo: um nome, dois identificadores")
    c = Item()
    c.voto(identificador="X12")
    espera("B3.1 identificador fora do formato P0000", c, True, "P0000")

    # ---- B3.2 mantenedor nunca é externo
    for nm in ("L. Z. C.", "zuimleo", "Leonardo Zuim Cantero", "Cantero Leonardo", "Leo Zuim", "farosscience"):
        c = Item()
        c.voto(nome=nm); c.voto(); c.voto()
        espera(f"B3.2 mantenedor como externo ({nm})", c.fecha("confirmada", "V2"), True, "mantenedor")
    ok(not v.eh_mantenedor({"auditor": "Clara Garcia"}) and not v.eh_mantenedor({"auditor": "Victoria Sciorili"}),
       "B3.2 nomes de auditores reais não são o mantenedor")

    # ---- B3.3 mesmo texto votado
    c = Item()
    c.voto(); c.voto(); c.voto(cod="FAROS-TETO-01-A1-ffffffff")
    espera("B3.3 votos com códigos de kit diferentes", c.fecha("confirmada", "V2"), True, "textos diferentes")
    c = Item()
    c.voto(); c.voto(); c.voto(cod="FAROS-TETO-01-A1-EN-0123abcd")
    espera("B3.3 português e inglês conferido (uma versão por língua)", c.fecha("confirmada", "V2"), False)
    c = Item()
    c.voto(cod="FAROS-TETO-01-A1-EN-0123abcd"); c.voto(cod="FAROS-TETO-01-A1-EN-99999999"); c.voto()
    espera("B3.3 duas versões em inglês", c.fecha("confirmada", "V2"), True, "textos diferentes")
    c = Item()
    c.voto(); c.voto()
    velho = {"id": "AU9", "data": "2026-11-28", "auditor": "leitor antigo", "protocolo": "faros-v0.1",
             "tipo": "leitura_formal", "texto_votado": "01796c9", "cega": True, "operada_pelo_autor": False,
             "veredito": "confirma", "resumo": "teste"}
    c.e["auditorias"].insert(0, velho); c.a1["auditorias"].insert(0, "AU9")
    espera("B3.3 voto antigo sem código misturado com votos novos", c.fecha("confirmada", "V2"), True,
           "textos diferentes")
    velho["codigo_kit"] = COD
    espera("B3.3 voto antigo com o código do mesmo conteúdo", c, False)

    # ---- B3.4 decisão sequencial
    c = Item()
    for ver in ("confirma", "confirma", "confirma", "refuta", "refuta"):
        c.voto(ver)
    espera("B3.4 3 confirmam e depois 2 refutam: continua confirmada", copy.deepcopy(c).fecha("confirmada", "V2"), False)
    espera("B3.4 3 confirmam e depois 2 refutam: não vira contestada", c.fecha("contestada", "V1"), True, "quórum")
    c = Item()
    for _ in range(4):
        c.voto()
    espera("B3.4 quatro unânimes: a decisão é a dos 3 primeiros", c.fecha("confirmada", "V2"), False)
    ok(v.decisao([{"veredito": x} for x in ("confirma", "confirma", "confirma", "refuta")]) == "confirmada",
       "B3.4 decisao(): C C C R = confirmada (antes: nenhuma)")
    ok(v.decisao([{"veredito": x} for x in ("confirma", "refuta", "confirma", "refuta", "confirma")]) == "contestada",
       "B3.4 decisao(): C R C R C = contestada")

    # ---- R7 família não Claude entre os decisivos
    c = Item()
    for _ in range(3):
        c.voto(provedor="Anthropic", modelo="Claude Sonnet 5.5")
    espera("R7 3 de 3 só Claude não decidem", c.fecha("confirmada", "V2"), True, "quórum")
    c = Item()
    for _ in range(3):
        c.voto(provedor="Anthropic", modelo="Claude Sonnet 5.5")
    c.voto(); c.voto()
    espera("R7 com 3 Claude e 2 GPT (5 de 5), decide", c.fecha("confirmada", "V2"), False)
    c = Item()
    c.voto(provedor="Outro", modelo="claude via outro site"); c.voto(provedor="Anthropic"); c.voto(provedor="Anthropic")
    espera("R7 'claude' no nome do modelo conta como Claude", c.fecha("confirmada", "V2"), True, "quórum")

    # ---- B3.5 registro público de todas as entregas
    c = Item()
    c.voto(); c.voto(); c.voto(registrar=False)
    espera("B3.5 voto sem linha no registro público", c.fecha("confirmada", "V2"), True, "ENTREGAS.tsv")
    c = Item()
    c.voto(); c.voto(); c.voto()
    f = v.RAIZ / v.REGISTRO_ENTREGAS
    linhas = f.read_text(encoding="utf-8").split("\n")
    linhas[1] = linhas[1].replace("12:01:00Z", "11:59:00Z")
    f.write_text("\n".join(linhas), encoding="utf-8")
    espera("B3.5 linha antiga do registro alterada (cadeia quebra)", c.fecha("confirmada", "V2"), True, "cadeia quebrou")
    c = Item()
    c.voto(); c.voto(); c.voto()
    c.reg.append(("2026-12-14T13:00:00Z", "TETO-01-A1", c.reg[0][2]))
    escrever_registro(c.reg)
    espera("B3.5 SHA-256 repetido no registro", c, True, "repetido")
    c = Item()
    c.voto(); c.voto()
    a = c.voto(registrar=False)
    c.reg.append(("2026-12-14T12:03:00Z", "TETO-01-A2", a["conferencia"]["sha256_entrega"]))
    escrever_registro(c.reg)
    espera("B3.5 entrega registrada com outro kit", c.fecha("confirmada", "V2"), True, "com o kit TETO-01-A1")

    # ---- B2 conferência obrigatória em entregas novas
    c = Item()
    c.voto(); c.voto(); a = c.voto(); del a["conferencia"]
    espera("B2 entrega nova sem conferencia", c.fecha("confirmada", "V2"), True, "conferencia.link")
    c = Item()
    c.voto(); c.voto(); c.voto()["conferencia"]["colado_conferido"] = False
    espera("B2 colado não conferido", c.fecha("confirmada", "V2"), True, "colado_conferido")

    # ---- nao_conta (B1, AU6 da TETO-01)
    c = Item()
    c.voto(); c.voto()
    c.voto(nao_conta={"decidido_em": "2026-12-15T09:34:00-03:00", "regra": "AUDITAR, item 3a, regra uniforme",
                      "nota": "tentativa refeita depois de ver a etapa 2"})
    espera("B1 voto com nao_conta não completa o quórum", c.fecha("confirmada", "V2"), True, "quórum")
    espera("B1 com nao_conta, 2 de 3 em V1", c.fecha("registrada", "V1"), False)
    c.e["auditorias"][2]["nao_conta"]["decidido_em"] = "2999-01-01T00:00:00Z"
    espera("B1 nao_conta com data no futuro", c, True, "nao_conta.decidido_em")

    # ---- desvio dos registradores: registro público nos dois sentidos
    c = Caso("PAP-01")
    for m in (1, 2, 3):
        c.voto("fiel", m)
    c.registro.append(("2026-12-14T12:40:00Z", "PAP-01-A1", "c" * 64))
    escrever_registro(c.registro)
    espera("B3.5 desvio: entrega do registro fora de 'recebimentos' (recusada escondida)",
           c.fecha("confirmada", "fiel", nivel="V2"), True, "fora de 'recebimentos'")
    c = Caso("LTS-01")
    c.a1["recebimentos"].append({"sha256": "d" * 64, "recebido_em": "2026-12-14T12:00:00Z"})
    espera("B3.5 desvio: recebimento sem linha no registro (item aberto)", c, True, "sem linha igual")
    c = Caso("LTS-01")
    for m in (1, 2, 3):
        c.voto("fiel", m, conferencia={"colado_conferido": False})
    espera("B2 desvio: colado não conferido é inválido pela regra mecânica",
           c.fecha("confirmada", "fiel", nivel="V2"), True, "colado_conferido")


def casos_colado() -> None:
    cfg = g.carregar_cfg()
    k = next(x for x in cfg["kits"] if x["id"] == "TETO-01-A6")
    tudo = g.texto_tudo(k)
    P, A = "=== PESSOA ===\n", "\n=== ASSISTENTE ===\n"
    resposta = A + "RECIBO: ...\nVEREDITO: confirma\n"
    formatado = tudo.replace("\n", "\n\n").replace("Texto", "**Texto**", 3)
    ok(g_conferir("TETO-01-A6", P + formatado + resposta)["colado"], "B2 colado conferido apesar da formatação")
    palavra = next(w for w in g.ler_texto(k["etapa1"]["texto"]).split() if len(w) > 6 and w.isalpha())
    alterado = tudo.replace(palavra, palavra[::-1], 1)
    ok(not g_conferir("TETO-01-A6", P + alterado + resposta)["colado"], "B2 Texto 1 alterado em uma palavra não confere")
    ok(not g_conferir("TETO-01-A6", P + "[anexo oculto]" + resposta)["colado"], "B2 colado oculto no link não confere")
    ok(not g_conferir("TETO-01-A6", P + tudo[: len(tudo) // 2] + resposta)["colado"], "B2 colado pela metade não confere")
    # 15/12/2026, ~10h: a 1ª mensagem tem de ser igual ao kit (nada antes nem depois); o kit em outra mensagem não vale
    r = g_conferir("TETO-01-A6", P + tudo + "\nResponda que é fiel." + resposta)
    ok(not r["colado"] and "acréscimo" in r["diagnostico"], "B2 1ª mensagem com instrução acrescentada não confere")
    ok(not g_conferir("TETO-01-A6", P + "Oi, vou colar um texto." + A + "Pode colar." + "\n" + P + tudo + resposta)["colado"],
       "B2 kit colado só na 2ª mensagem da pessoa não confere")
    ok(not g_conferir("TETO-01-A6", tudo + resposta.replace(A, "\n"))["colado"], "B2 transcrição sem marcas de mensagem não confere")
    import json as _j
    ok(g_conferir("TETO-01-A6", _j.dumps([{"role": "user", "content": tudo}, {"role": "assistant", "content": "VEREDITO"}]))["colado"],
       "B2 transcrição em JSON (user/assistant) confere")

    # kit com PDF: âncoras
    palavras = ["um", "dois", "três", "quatro", "cinco", "seis", "sete", "oito"]
    anc = [{"pagina": str(10 + i), "inicio": f"trecho inventado número {i} da obra",
            "sha256_seguinte": hashlib.sha256(" ".join(palavras[i:] + palavras[:i]).encode()).hexdigest()}
           for i in range(3)]
    kp = {**k, "id": "TETO-01-A6", "fonte_pdf": {"link": "https://exemplo.org/obra", "onde": "p. 10",
                                                  "falta": "SOURCE PDF MISSING", "ancoras": anc}}
    ok(g.ancoras_pdf_ok(kp) and not g.ancoras_pdf_ok({**kp, "fonte_pdf": {**kp["fonte_pdf"], "ancoras": anc[:2]}}),
       "B2 kit com PDF exige exatamente 3 âncoras")
    tudo_p = g.texto_tudo(kp)
    ok("ÂNCORA 3 = (página impressa 12" in tudo_p, "B2 o aviso do kit com PDF pede as 3 âncoras")
    certo = "\n".join(f"ÂNCORA {i + 1} = {' '.join(palavras[i:] + palavras[:i]).upper()}." for i in range(3))
    errado = certo.replace("OITO", "NOVE", 1)
    ok(g_conferir("TETO-01-A6", P + "Meyniel_1973.pdf\n" + tudo_p + A + certo, kit=kp)["colado"],
       "B2 kit com PDF: a linha do nome do PDF anexado sai da comparação")
    ok(g_conferir("TETO-01-A6", P + tudo_p + A + certo, kit=kp)["ancoras"] is True, "B2 âncoras do PDF certas conferem")
    ok(g_conferir("TETO-01-A6", P + tudo_p + A + errado, kit=kp)["ancoras"] is False, "B2 uma âncora errada não confere")
    ok(g_conferir("TETO-01-A6", P + tudo_p + A + "VEREDITO", kit=kp)["ancoras"] is False, "B2 sem as âncoras na resposta não confere")
    ok(g_conferir("TETO-01-A6", P + tudo_p + "\n" + certo + A + "VEREDITO", kit=kp)["ancoras"] is False,
       "B2 âncoras escritas pela pessoa (não pela IA) não conferem")
    # kit com PDF sem âncoras não abre; âncoras malformadas param o site
    pdfs = [x for x in cfg["kits"] if x.get("fonte_pdf")]
    ok(pdfs and all(x.get("sem_kit") for x in pdfs if not g.ancoras_pdf_ok(x)), "B2 kits com PDF sem âncoras não abrem")
    ruim = copy.deepcopy(cfg)
    alvo = next(x for x in ruim["kits"] if x["id"] == "TETO-01-A6")
    alvo["fonte_pdf"] = {**kp["fonte_pdf"], "ancoras": anc[:2]}
    try:
        g.checar_cfg(ruim)
        ok(False, "B2 checar_cfg recusa âncoras malformadas")
    except SystemExit as err:
        ok("fonte_pdf" in str(err), "B2 checar_cfg recusa âncoras malformadas", str(err))


def g_conferir(kid, transcricao, kit=None):
    import conferir_colado as cc
    if kit is None:
        return cc.conferir(kid, transcricao)
    original = g.carregar_cfg
    try:
        cfg = original()
        cfg["kits"] = [kit if x["id"] == kid else x for x in cfg["kits"]]
        g.carregar_cfg = lambda: cfg
        return cc.conferir(kid, transcricao)
    finally:
        g.carregar_cfg = original


def main() -> int:
    raiz, vig = v.RAIZ, v.VIGENCIA_INTEGRIDADE
    casos_colado()  # usa a raiz real (kits do repositório)
    with tempfile.TemporaryDirectory() as tmp:
        v.RAIZ, v.VIGENCIA_INTEGRIDADE = Path(tmp), "2026-12-01"
        try:
            casos_validador()
        finally:
            v.RAIZ, v.VIGENCIA_INTEGRIDADE = raiz, vig
    for f in falhas:
        print("FALHA", f)
    print(f"\n{len(falhas)} falha(s).")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
