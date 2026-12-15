#!/usr/bin/env python3
"""Testes de regressão do validate.py (rodar: python scripts/test_validate.py).

Cobre a regra de V3: o 'enunciado_formal' do nível da entrada não pode valer como prova
de uma afirmação; a própria afirmação precisa apontar para o Lean ou para uma replicação.
"""
from __future__ import annotations

import copy
import datetime as dt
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
        for i in (1, 2, 3, 4, 5, 6, 7)  # AU4 a AU7: a A5 e a A6 reais citam a AU4 a AU7 (09 e 10/12/2026)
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

    # nao_conta (15/12/2026, AUDITAR item 3a): o voto fica registrado, mas não conta para quórum nem nível.
    # Caso real: a AU6 da TETO-01 A5. Com ela marcada, a A5 em V2/confirmada é recusada; sem a marca, aceita.
    def teto_real() -> dict:
        with (v.ENTRADAS / "TETO-01.yaml").open(encoding="utf-8") as f:
            return v.normalizar(yaml.load(f, Loader=v.LoaderSemDuplicatas))
    e = teto_real()
    au6 = next(x for x in e["auditorias"] if x["id"] == "AU6")
    a5 = next(x for x in e["afirmacoes"] if x["id"] == "A5")
    if not au6.get("nao_conta") or a5["nivel"] != "V1" or a5["estado"] != "registrada":
        falhas.append("TETO-01 real: AU6 com nao_conta e A5 em V1/registrada")
    if [x["id"] for x in v.votos_validos(a5, {x["id"]: x for x in e["auditorias"]})] != ["AU3", "AU4"]:
        falhas.append("nao_conta: votos_validos da A5 deveriam ser só AU3 e AU4")
    if v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"}):
        falhas.append(f"TETO-01 real deveria passar: {v.checar_entrada('TETO-01', e, {'TETO-01', 'FAR-01'})[:2]}")
    a5.update(nivel="V2", estado="confirmada")
    if not v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"}):
        falhas.append("nao_conta: A5 em V2/confirmada com a AU6 fora do quórum deveria ser recusada")
    del au6["nao_conta"]
    if v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"}):
        falhas.append("sem nao_conta, a AU6 conta e a A5 em V2 passa (controle)")
    esquema = Draft202012Validator(json.loads(v.SCHEMA.read_text(encoding="utf-8")), format_checker=FormatChecker())
    for ruim, nome in (({"decidido_em": "2026-12-15T09:34:00-03:00", "regra": "AUDITAR, item 3a"}, "sem nota"),
                       ({"decidido_em": "15/12/2026", "regra": "AUDITAR, item 3a", "nota": "decisão datada"}, "data sem formato"),
                       ({"decidido_em": "2026-12-15T09:34:00-03:00", "regra": "x", "nota": "decisão datada"}, "regra curta")):
        e2 = teto_real()
        next(x for x in e2["auditorias"] if x["id"] == "AU6")["nao_conta"] = ruim
        if not list(esquema.iter_errors(e2)):
            falhas.append(f"schema deveria recusar nao_conta {nome}")

    falhas += testes_fidelidade()

    for f in falhas:
        print("FALHA", f)
    print("OK: testes do validate.py passaram." if not falhas else f"{len(falhas)} falha(s).")
    return 1 if falhas else 0


FORMAL = ("https://github.com/exemplo/exemplo/blob/"
          "0123456789abcdef0123456789abcdef01234567/statements/inventado.lean")


def base_fid(n_votos: int, vereditos=None, nivel="V0", estado="em_auditoria", prazo="2027-03-31") -> dict:
    """LTS-01 real com um item inventado (A1) e n leituras de fidelidade cegas."""
    with (v.ENTRADAS / "LTS-01.yaml").open(encoding="utf-8") as f:
        e = copy.deepcopy(v.normalizar(yaml.load(f, Loader=v.LoaderSemDuplicatas)))
    vereditos = vereditos or ["confirma"] * n_votos
    cat = {"confirma": "fiel", "com_ressalvas": "fiel", "refuta": "mais_forte", "inconclusivo": "nao_sei"}
    e["auditorias"] = [
        {"id": f"AU{i+1}", "data": "2026-12-07", "auditor": f"leitor {i+1}", "protocolo": "faros-v0.1",
         "tipo": "leitura_fidelidade", "texto_votado": "3f26439", "cega": True,
         "operada_pelo_autor": False, "veredito": ver, "resumo": "teste",
         "leitura": {"categoria": cat[ver], "trivial": "nao"}}
        for i, ver in enumerate(vereditos)]
    e["afirmacoes"] = [{
        "id": "A1", "texto": "item inventado", "evidencia": "teste", "nivel": nivel, "estado": estado,
        "auditorias": [a["id"] for a in e["auditorias"]],
        "fidelidade": {"formal": FORMAL, "original": "https://oeis.org/A000000",
                       "trecho": "linha inventada", "prazo": prazo}}]
    return e


def testes_fidelidade() -> list[str]:
    """leitura_fidelidade (PROTOCOLO; LTS-01, pré-registro v0.3, seção 8)."""
    falhas = []
    chk = lambda e: v.checar_entrada("LTS-01", e, {"LTS-01", "TETO-01"})
    schema = json.loads(v.SCHEMA.read_text(encoding="utf-8"))
    val = Draft202012Validator(schema, format_checker=FormatChecker())

    def espera(rotulo, e, deve_falhar, trecho=""):
        sch = [x.message for x in val.iter_errors(e)]
        erros = sch or chk(e)
        tem = any(trecho in m for m in erros) if trecho else bool(erros)
        if deve_falhar and not tem:
            falhas.append(f"[fidelidade] {rotulo}: deveria falhar ({trecho!r}); erros: {erros}")
        if not deve_falhar and erros:
            falhas.append(f"[fidelidade] {rotulo}: deveria passar; erros: {erros}")

    espera("1 voto, V0, em_auditoria", base_fid(1), False)
    espera("1 voto que confirma não dá V1", base_fid(1, nivel="V1"), True, "não usa V1")
    espera("2 votos que confirmam não dão V1", base_fid(2, nivel="V1"), True, "não usa V1")
    espera("3 votos, V1 também não", base_fid(3, nivel="V1", estado="confirmada"), True, "não usa V1")
    espera("1 voto não dá V2", base_fid(1, nivel="V2"), True, "exige afirmação confirmada")
    espera("3 de 3 confirmam: V2 confirmada", base_fid(3, nivel="V2", estado="confirmada"), False)
    espera("3 de 3 confirmam, nunca V3", base_fid(3, nivel="V3", estado="confirmada"), True, "não usa V3")
    espera("2 de 3 não decidem", base_fid(3, ["confirma", "confirma", "refuta"], estado="confirmada"),
           True, "quórum")
    espera("4 de 5 refutam: refutada, V0", base_fid(5, ["refuta"] * 4 + ["confirma"], estado="refutada"),
           False)
    espera("3 de 5: contestada", base_fid(5, ["refuta"] * 3 + ["confirma"] * 2, estado="contestada"), False)
    espera("6 votos: máximo 5", base_fid(6, ["refuta"] * 4 + ["confirma"] * 2, estado="refutada"),
           True, "no máximo 5")
    espera("com_ressalvas conta como confirma",
           base_fid(3, ["confirma", "com_ressalvas", "confirma"], nivel="V2", estado="confirmada"), False)
    espera("leitura não cega não vota",
           (lambda e: (e["auditorias"][2].update(cega=False), e)[1])(
               base_fid(3, nivel="V2", estado="confirmada")), True, "quórum")
    espera("operada pelo autor não vota",
           (lambda e: (e["auditorias"][0].update(operada_pelo_autor=True), e)[1])(
               base_fid(3, nivel="V2", estado="confirmada")), True, "quórum")
    espera("inconclusivo não é voto",
           base_fid(3, ["confirma", "confirma", "inconclusivo"], nivel="V2", estado="confirmada"),
           True, "quórum")

    # categoria e veredito têm de combinar
    e = base_fid(1); e["auditorias"][0]["leitura"]["categoria"] = "mais_fraco"
    espera("fiel/refuta trocados", e, True, "não combina")
    e = base_fid(1, ["refuta"]); e["auditorias"][0]["leitura"]["categoria"] = "fiel"
    espera("refuta com categoria fiel", e, True, "não combina")
    e = base_fid(1); del e["auditorias"][0]["leitura"]
    espera("sem campo leitura", e, True, "exige o campo 'leitura'")
    e = base_fid(1); del e["auditorias"][0]["texto_votado"]
    espera("sem texto_votado", e, True, "texto_votado")
    e = base_fid(1); e["auditorias"][0]["leitura"]["ja_resolvido"] = "sim"
    espera("ja_resolvido sim sem fonte", e, True, "fonte_ja_resolvido")
    e["auditorias"][0]["leitura"]["fonte_ja_resolvido"] = "https://example.org/x"
    espera("ja_resolvido sim com fonte sem data", e, True, "data_fonte")
    e["auditorias"][0]["leitura"]["data_fonte_ja_resolvido"] = "2015-01-01"
    espera("ja_resolvido sim com fonte e data", e, False)
    e = base_fid(1); e["auditorias"][0]["protocolo"] = "legado"
    espera("leitura_fidelidade legada", e, True, "faros-v0.1")

    # R1 da auditoria: prazo pré-registrado e votos depois do prazo
    espera("prazo diferente do pré-registrado", base_fid(1, prazo="2030-01-01"), True, "pré-registrado")
    e = base_fid(3, nivel="V2", estado="confirmada"); e["auditorias"][2]["data"] = "2027-04-01"
    e["afirmacoes"][0]["auditorias"] = ["AU1", "AU2", "AU3"]
    espera("voto depois do prazo", e, True, "depois do prazo")
    # R5: o mesmo leitor duas vezes no mesmo item
    e = base_fid(3, nivel="V2", estado="confirmada"); e["auditorias"][2]["auditor"] = "leitor 1"
    espera("mesmo leitor duas vezes", e, True, "mesmo leitor")
    # R2: 5 votos sem 4 é contestada, não sem_quorum; pergunta só aberta ou resolvida
    espera("5 votos 3 a 2 como sem_quorum",
           base_fid(5, ["refuta"] * 3 + ["confirma"] * 2, estado="sem_quorum"), True, "sem_quorum")
    e = base_fid(5, ["refuta"] * 3 + ["confirma"] * 2, estado="contestada"); e["estado"] = "contestada"
    espera("pergunta contestada por um item", e, True, "só aberta ou resolvida")

    # tipos cruzados
    e = base_fid(1); e["auditorias"][0]["tipo"] = "leitura_formal"; del e["auditorias"][0]["leitura"]
    espera("leitura_formal em afirmação de fidelidade", e, True, "só aceita auditorias leitura_fidelidade")
    e = base_fid(1); e["auditorias"][0].pop("tipo")
    espera("recomputacao em afirmação de fidelidade", e, True, "só aceita")
    e = base_fid(1); del e["afirmacoes"][0]["fidelidade"]
    espera("leitura_fidelidade em afirmação comum", e, True, "só vota em afirmação com 'fidelidade'")
    e = base_fid(1); e["afirmacoes"][0]["enunciado_formal"] = LEAN
    espera("fidelidade com enunciado_formal", e, True, "não leva 'enunciado_formal'")

    # objeto lido fixado num SHA completo
    e = base_fid(1); e["afirmacoes"][0]["fidelidade"]["formal"] = FORMAL.replace(
        "0123456789abcdef0123456789abcdef01234567", "main")
    espera("formal sem SHA", e, True)

    # sem_quorum: só depois do prazo e sem decisão
    espera("sem_quorum antes do prazo", base_fid(2, estado="sem_quorum", prazo="2999-01-01"), True, "sem_quorum")
    e = base_fid(2, estado="sem_quorum"); v.HOJE = "2027-04-01"
    espera("sem_quorum depois do prazo", e, False)
    espera("sem_quorum com quórum", base_fid(3, estado="sem_quorum"), True, "sem_quorum")
    v.HOJE = dt.date.today().isoformat()
    e = base(); a2 = next(a for a in e["afirmacoes"] if a["id"] == "A2")
    a2.update(estado="sem_quorum", nivel="V0", auditorias=[]); e["auditorias"] = []
    if not any("só existe em afirmação de fidelidade" in m
               for m in v.checar_entrada("TETO-01", e, {"TETO-01", "FAR-01"})):
        falhas.append("[fidelidade] sem_quorum aceito em afirmação comum")

    # item refutado não pede beco sem saída
    e = base_fid(3, ["refuta"] * 3, estado="refutada")
    if v.avisos_entrada(e):
        falhas.append(f"[fidelidade] item refutado gerou aviso de beco: {v.avisos_entrada(e)}")

    # estado da pergunta
    e = base_fid(1); e["estado"] = "resolvida"
    espera("resolvida com item aberto", e, True, "faltam")
    e = base_fid(3, ["refuta"] * 3, estado="refutada"); e["estado"] = "resolvida"
    espera("resolvida sem relatório", e, True, "relatorio_agregado")
    e["relatorio_agregado"] = ("https://github.com/farosscience/faros/blob/"
                               "0123456789abcdef0123456789abcdef01234567/analises/LTS-01/RELATORIO.md")
    espera("resolvida, todos refutados, com relatório (sem afirmação V2)", e, False)
    # R6: entrada mista não troca a regra antiga pela nova
    e2 = copy.deepcopy(e)
    e2["afirmacoes"].append({"id": "A2", "texto": "comum", "evidencia": "teste", "nivel": "V0",
                             "estado": "registrada"})
    espera("resolvida mista sem afirmação comum V2", e2, True, "V2 ou mais")
    return falhas


if __name__ == "__main__":
    sys.exit(main())
