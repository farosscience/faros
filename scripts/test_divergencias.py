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
    g12 = dv.id_grupo(("PAP-01", "A8", "Further, if Q commutes with A,", "(hxy : ⁅⁅x, y⁆, y⁆ = 0)"))
    g3 = dv.id_grupo(("PAP-01", "A8", "Further, if Q commutes with A,", dv.SEM_FORMAL))
    ok(sorted(gs, key=lambda g: g["id"]) == gs and
       {g["id"]: g["propostas"] for g in gs} == {g12: ["D-PAP-01-A8-001", "D-PAP-01-A8-002"], g3: ["D-PAP-01-A8-003"]},
       "mesmos trechos (normalizados) juntam; trecho do Lean diferente fica sozinho")
    # id do grupo derivado do conteúdo (correção de 15/12/2026, auditoria única, rodada 2)
    import hashlib
    ok(g12 == "G-" + hashlib.sha256("PAP-01\nA8\nFurther, if Q commutes with A,\n(hxy : ⁅⁅x, y⁆, y⁆ = 0)"
                                     .encode("utf-8")).hexdigest(),
       "id do grupo = G- + SHA-256 de estudo, item e trechos normalizados (qualquer pessoa refaz)")
    rand = "a" * 64
    ordens = []
    import itertools
    for perm in itertools.permutations([prop(), p2, p3]):
        # mesmo conjunto de propostas em outra ordem de registro, com os números trocados pela ordem de chegada
        renum = [dict(q, id=f"D-PAP-01-A8-00{i + 1}") for i, q in enumerate(perm)]
        fila = dv.ordem_da_fila(dv.grupos_da_fila(renum), rand)
        ordens.append([(g["id"], len(g["propostas"])) for g in fila])
    ok(all(o == ordens[0] for o in ordens),
       "a mesma fila (ids e posições) para o mesmo conjunto de propostas em qualquer ordem de chegada")
    ok(all(dv.grupos_da_fila(list(perm)) == gs for perm in itertools.permutations([prop(), p2, p3])),
       "a mesma lista de grupos para as mesmas propostas em qualquer ordem do registro")
    fila = dv.ordem_da_fila(gs, rand)
    ok([g["id"] for g in fila] == sorted((g["id"] for g in gs),
                                         key=lambda i: hashlib.sha256((rand + i).encode("utf-8")).hexdigest()),
       "fila = ordem crescente de SHA-256(randomness + id do grupo)")
    ok(erros(prop(elegivel=True), p2, grupos=[{"id": g12, "propostas": [p2["id"], prop()["id"]]}]) == [],
       "grupos declarados iguais aos recalculados passam (ordem das propostas no grupo não importa)")
    ok(any("agrupamento mecânico" in m for m in erros(prop(), p2, grupos=[{"id": "G-PAP-01-A8-001",
                                                                          "propostas": [prop()["id"], p2["id"]]}])),
       "id de grupo tirado da ordem do registro é recusado")
    ok(any("agrupamento mecânico" in m for m in erros(prop(), p3, grupos=[{"id": "G1", "propostas": [prop()["id"], p3["id"]]}])),
       "juntar propostas com trechos diferentes na fila é recusado")
    ok(any("agrupamento mecânico" in m for m in erros(prop(), prop(id="D-PAP-01-A8-002"),
                                                      grupos=[{"id": g12, "propostas": [prop()["id"]]},
                                                              {"id": g12 + "x", "propostas": ["D-PAP-01-A8-002"]}])),
       "separar na fila propostas com os mesmos trechos é recusado")
    fora = prop(id="D-PAP-01-A8-004", marcas=["sem_consentimento_de_publicacao"])
    ok(any("sem consentimento" in m for m in erros(fora)),
       "entrega sem consentimento não entra no registro de divergências (só a linha do registro de recebimentos)")
    # link que não abriu no recebimento (correção da rodada 3): só vale proposta tirada do anexo
    sem_link = prop(id="D-PAP-01-A8-005", marcas=["link_nao_abre"])
    ok(any("link_nao_abre" in m for m in erros(sem_link)),
       "entrega link_nao_abre sem anexo não tem proposta no registro")
    ok(erros(dict(sem_link, de_anexo=True)) == [],
       "entrega link_nao_abre com proposta tirada do PDF ou print passa, e segue as regras das outras")
    # remoções de dados pessoais (exceção à preservação literal, correção da rodada 2)
    enviado = "DIVERGENCE 1 (Ana Silva, fone 0000-0000)\nCLASSICAL EXCERPT: \"Further, if Q commutes with A,\""
    publicado = "DIVERGENCE 1 ([nome removido], [telefone removido])\nCLASSICAL EXCERPT: \"Further, if Q commutes with A,\""
    rm = prop(texto=publicado, sha256_texto=dv.sha256_texto(enviado), sha256_texto_publicado=dv.sha256_texto(publicado),
              remocoes=[{"tipo": "nome", "local": "linha 1"}, {"tipo": "telefone", "local": "linha 1"}])
    ok(erros(rm) == [], "proposta com dado pessoal removido, marcado e listado, passa")
    ok(any("sha256_texto_publicado" in m for m in erros(dict(rm, sha256_texto_publicado="0" * 64))),
       "com remoções, o SHA-256 do publicado tem de bater")
    ok(any("sem a marca" in m for m in erros(dict(rm, remocoes=[{"tipo": "email", "local": "linha 1"}]))),
       "remoção sem a marca do tipo no texto é recusada")
    ok(any("local" in m for m in erros(dict(rm, remocoes=[{"tipo": "nome"}]))), "remoção sem local é recusada")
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
