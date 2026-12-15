#!/usr/bin/env python3
"""Testes do registro de divergências e da suspensão de votos nas leituras abertas (PAP-01 D8, LTS-01 D5).

Rodar: python scripts/test_divergencias.py. Usa o material real dos kits (PAP-01-A8, LTS-01-A1); as propostas são
inventadas e não entram em registro nenhum.
"""
from __future__ import annotations

import copy
import sys
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import divergencias as dv  # noqa: E402
import validate as v  # noqa: E402

FALHAS: list[str] = []


def ok(cond: bool, nome: str) -> None:
    print(("ok    " if cond else "FALHA ") + nome)
    if not cond:
        FALHAS.append(nome)


def prop(**kw) -> dict:
    texto = kw.pop("texto", "DIVERGENCE 1\nCLASSICAL EXCERPT: \"Further, if Q commutes with A,\"\nLEAN EXCERPT: ...")
    base = {"id": "D-PAP-01-A8-001", "estudo": "PAP-01", "item": "A8", "entrega": 1, "leitor": "L-001",
            "link": "https://chatgpt.com/share/x", "recebida_em": "2027-01-20T10:00:00Z", "plataforma": "chatgpt.com",
            "texto": texto, "sha256_texto": dv.sha256_texto(texto),
            "trecho_original": "Further, if Q commutes with A,",
            "trecho_lean": "(hxy : ⁅⁅x, y⁆, y⁆ = 0)", "sem_correspondente_formal": False,
            "o_que_muda": "inventado para o teste", "marcas": [], "operada_pelo_autor": False,
            "estado": "nao_investigada", "resultado": None, "forca": None,
            "historico": [{"data": "2027-02-10", "estado": "nao_investigada", "resultado": None, "nota": "registro"}]}
    base.update(kw)
    return base


def concluida(**kw) -> dict:
    p = prop(estado="concluida", resultado="rejeitada", forca="argumentada",
             justificativa={"afirmacao": "a", "evidencias": "b", "raciocinio": "c", "premissas": "d"},
             revisao_adversarial={"modelo": "GPT", "provedor": "openai", "data": "2027-03-01", "instrucoes": "link",
                                  "etapa1": "link1", "etapa2": "link2"},
             historico=[{"data": "2027-02-10", "estado": "nao_investigada", "resultado": None},
                        {"data": "2027-03-02", "estado": "concluida", "resultado": "rejeitada"}])
    p.update(kw)
    return p


def erros(*props, grupos=None, agrupamentos_descritivos=None) -> list[str]:
    return dv.checar({"propostas": list(props), "grupos": grupos or [],
                      "agrupamentos_descritivos": agrupamentos_descritivos or []})


def main() -> int:
    # localizável, contra o material real
    o, l = dv.material("PAP-01", "A8")
    ok(dv.localizavel(prop(), o, l), "PAP-01-A8: trechos literais do clássico e do Lean são localizáveis")
    ok(dv.localizavel(prop(trecho_original="Further,   if Q\ncommutes with A,"), o, l),
       "espaços e quebras de linha normalizados")
    ok(not dv.localizavel(prop(trecho_original="Further, if Q commutes with B,"), o, l),
       "trecho do clássico que não está no kit: não localizável")
    ok(not dv.localizavel(prop(trecho_lean="(hxy : ⁅⁅x, y⁆, y⁆ = 1)"), o, l), "símbolos preservados: um caractere muda tudo")
    ok(dv.localizavel(prop(trecho_lean="", sem_correspondente_formal=True), o, l),
       "hipótese sem correspondente formal: basta o trecho do clássico")
    ok(not dv.localizavel(prop(trecho_lean=""), o, l), "sem trecho do Lean e sem a marca: não localizável")
    ok(not dv.localizavel(prop(o_que_muda=""), o, l), "sem a frase do que muda: não localizável")
    o2, l2 = dv.material("LTS-01", "A1")
    linha = next(x for x in o2[0].splitlines() if x.startswith("%N"))[:40]
    ok(dv.localizavel({"trecho_original": linha, "o_que_muda": "x", "sem_correspondente_formal": True}, o2, l2),
       "LTS-01-A1: trecho da entrada da OEIS do kit é localizável")

    # registro
    ok(erros(prop()) == [], "proposta mínima não investigada passa")
    ok(any("sha256_texto" in m for m in erros(prop(sha256_texto="0" * 64))), "texto alterado depois do envio: recusado")
    ok(any("localizavel" in m for m in erros(prop(localizavel=False))), "'localizavel' declarado diferente do recalculado")
    ok(any("elegivel" in m for m in erros(prop(elegivel=True, marcas=["fora_da_janela"]))),
       "fora da janela não é elegível")
    ok(any("elegivel" in m for m in erros(prop(elegivel=True, recebida_em="2027-02-09T15:00:00Z"))),
       "fim da janela é exclusivo")
    ok(erros(prop(elegivel=True, recebida_em="2027-01-19T15:00:00Z")) == [], "início da janela é inclusivo")
    ok(any("elegivel" in m for m in erros(prop(elegivel=True, operada_pelo_autor=True))),
       "ensaio do autor não entra na fila")
    ok(erros(prop(elegivel=True, marcas=["busca_web_visivel"])) == [],
       "marca de contaminação não tira a elegibilidade (vale o que se confere na divergência)")
    ok(any("lista fixa" in m for m in erros(prop(marcas=["suspeita"]))), "marca fora da lista fixa")
    ok(any("resultado só existe" in m for m in erros(prop(resultado="rejeitada"))), "resultado sem estar concluída")
    ok(erros(concluida()) == [], "concluída com justificativa e revisão adversarial passa")
    ok(any("justificativa" in m for m in erros(concluida(justificativa={"afirmacao": "a"}))),
       "concluída sem justificativa estruturada")
    ok(any("revisão adversarial" in m for m in erros(concluida(revisao_adversarial={"modelo": "GPT"}))),
       "concluída sem as duas etapas da revisão adversarial")
    rc = concluida()
    rc["revisao_adversarial"] = {**rc["revisao_adversarial"], "provedor": "anthropic"}
    ok(any("família diferente" in m for m in erros(rc)), "revisão adversarial por Claude não vale")
    rc = concluida()
    rc["revisao_adversarial"] = {**rc["revisao_adversarial"], "mudou_entre_etapas": True}
    ok(any("sem justificativa" in m for m in erros(rc)), "mudança entre etapas sem justificativa")
    ok(any("exige força" in m for m in erros(concluida(forca=None))), "rejeitada sem força")
    h = [{"data": "2027-02-10", "estado": "nao_investigada", "resultado": None},
         {"data": "2027-03-02", "estado": "concluida", "resultado": "inconclusiva"}]
    ok(any("força só" in m for m in erros(concluida(resultado="inconclusiva", historico=h))), "inconclusiva com força")
    fd = concluida(forca="formalmente_demonstrada")
    ok(any("prova_formal" in m for m in erros(fd)), "formalmente demonstrada sem prova formal")
    fd2 = concluida(forca="formalmente_demonstrada", prova_formal="https://x/lean@abc",
                    justificativa={"afirmacao": "a", "evidencias": "b", "raciocinio": "c", "premissas": " "})
    ok(any("premissas" in m for m in erros(fd2)), "formalmente demonstrada sem premissas interpretativas")
    ok(any("histórico" in m for m in erros(concluida(historico=prop()["historico"]))),
       "estado atual tem de ser o último do histórico")
    ok(any("contestação" in m for m in erros(prop(contestacoes=[{"data": "2027-03-03"}]))), "contestação sem link")
    # agrupamento mecânico da fila (correção de 15/12/2026, auditoria única, rodada 1)
    p2 = prop(id="D-PAP-01-A8-002", trecho_original="Further,  if Q\ncommutes with A,")
    p3 = prop(id="D-PAP-01-A8-003", trecho_lean="", sem_correspondente_formal=True)
    gs = dv.grupos_da_fila([prop(), p2, p3])
    ok(gs == [{"id": "G-PAP-01-A8-001", "propostas": ["D-PAP-01-A8-001", "D-PAP-01-A8-002"]},
              {"id": "G-PAP-01-A8-003", "propostas": ["D-PAP-01-A8-003"]}],
       "mesmos trechos (normalizados) juntam; trecho do Lean diferente fica sozinho")
    ok(erros(prop(elegivel=True), p2, grupos=[{"id": "G-PAP-01-A8-001", "propostas": [prop()["id"], p2["id"]]}]) == [],
       "grupos declarados iguais aos recalculados passam")
    ok(any("agrupamento mecânico" in m for m in erros(prop(), p3, grupos=[{"id": "G1", "propostas": [prop()["id"], p3["id"]]}])),
       "juntar propostas com trechos diferentes na fila é recusado")
    ok(any("agrupamento mecânico" in m for m in erros(prop(), prop(id="D-PAP-01-A8-002"),
                                                      grupos=[{"id": "G-PAP-01-A8-001", "propostas": [prop()["id"]]},
                                                              {"id": "G-PAP-01-A8-002", "propostas": ["D-PAP-01-A8-002"]}])),
       "separar na fila propostas com os mesmos trechos é recusado")
    fora = prop(id="D-PAP-01-A8-004", marcas=["sem_consentimento_de_publicacao"])
    ok(any("agrupamento mecânico" in m for m in erros(prop(), fora,
                                                      grupos=[{"id": "G-PAP-01-A8-001", "propostas": [prop()["id"], fora["id"]]}])),
       "proposta sem consentimento não entra em grupo da fila")
    ok(erros(prop(), p3, agrupamentos_descritivos=[{"id": "AD1", "propostas": [prop()["id"], p3["id"]], "justificativa": "j"}]) == [],
       "agrupamento descritivo com justificativa passa (não muda a fila)")
    ok(any("sem justificativa" in m for m in erros(prop(), agrupamentos_descritivos=[{"id": "AD1", "propostas": [prop()["id"]]}])),
       "agrupamento descritivo sem justificativa")
    ok(any("não está em leituras abertas" in m for m in erros(prop(estudo="TETO-01"))), "estudo fora de leituras abertas")
    ok(dv.checar(dv.carregar()) == [], "registro publicado (vazio) passa")

    # suspensão de votos e níveis nas entradas
    with (v.ENTRADAS / "PAP-01.yaml").open(encoding="utf-8") as f:
        e = v.normalizar(yaml.load(f, Loader=v.LoaderSemDuplicatas))
    ok(v.checar_leituras_abertas("PAP-01", e) == [], "PAP-01 real: nada a apontar")
    e2 = copy.deepcopy(e)
    e2["afirmacoes"][0]["nivel"] = "V2"
    ok(any("V0" in m for m in v.checar_leituras_abertas("PAP-01", e2)), "PAP-01: afirmação acima de V0 recusada")
    e3 = copy.deepcopy(e)
    e3["auditorias"] = [{"id": "AU1", "tipo": "leitura_fidelidade"}]
    ok(any("não se registra voto" in m for m in v.checar_leituras_abertas("PAP-01", e3)), "PAP-01: voto recusado")
    e4 = copy.deepcopy(e)
    e4["afirmacoes"][0]["estado"] = "sem_quorum"
    ok(any("quórum" in m for m in v.checar_leituras_abertas("PAP-01", e4)), "PAP-01: estado de quórum recusado")
    ok(v.checar_leituras_abertas("TETO-01", e3) == [], "outros estudos: regra geral inalterada")

    print(f"\n{len(FALHAS)} falha(s)." if FALHAS else "\nTodos os testes passaram.")
    return 1 if FALHAS else 0


if __name__ == "__main__":
    sys.exit(main())
