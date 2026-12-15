#!/usr/bin/env python3
"""Valida as entradas do catálogo Faros e, com --catalogo, gera CATALOGO.md.

Uso:
    python scripts/validate.py              # só valida
    python scripts/validate.py --catalogo   # valida e reescreve CATALOGO.md

Sai com código 1 se houver qualquer erro.
"""
from __future__ import annotations

import datetime as dt
import json
import re
import unicodedata
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

RAIZ = Path(__file__).resolve().parent.parent
ENTRADAS = RAIZ / "entries"
SCHEMA = RAIZ / "schema" / "entry.schema.json"
CATALOGO = RAIZ / "CATALOGO.md"
CATALOGO_EN = RAIZ / "CATALOG.en.md"
AUDITORES = RAIZ / "AUDITORES.md"

# Licenças abertas que permitem hospedar uma cópia com atribuição (README, regra 5).
LICENCAS_ARQUIVAVEIS = {"CC-BY-4.0", "CC0-1.0", "Apache-2.0", "MIT"}
NIVEIS = {"V0": 0, "V1": 1, "V2": 2, "V3": 3}
HOJE = dt.date.today().isoformat()
# Prazos de votos fixados em pré-registro (não podem ser mudados no YAML).
PRAZOS_PREREGISTRADOS = {"LTS-01": "2027-03-31",  # analises/LTS-01/PREREGISTRO.md, seção 8
                         "PAP-01": "2027-06-30"}  # analises/PAP-01/PREREGISTRO.md, seção 8

# Campos que vêm de fora (formulário de entrega): nome do auditor e modelo/provedor declarados.
# São texto puro, por lista de permitidos: letras e marcas de acento (Unicode), dígitos, espaço
# comum e  . , ' ( ) - : ; / +  — nada de <, &, @, aspas, colchetes, links, quebras de linha,
# caracteres invisíveis ou de direção (U+202E etc.), para que nada colado no formulário vire
# HTML, link, cabeçalho ou texto falsificado no site ou no AUDITORES.md.
TEXTO_EXTERNO_MAX = 200
PONTUACAO_OK = set(" .,'()-:;/+")
PROIBIDO_SEQ = re.compile(r"://|\w:(?=\S)|www\.|^\s*[-+#]|\s$", re.I)


def problema_texto_externo(valor) -> str | None:
    """None se o valor é texto puro aceitável; senão, o motivo."""
    if valor is None:
        return None
    if not isinstance(valor, str):
        return "não é texto"
    if not valor.strip() or len(valor) > TEXTO_EXTERNO_MAX:
        return f"vazio ou com mais de {TEXTO_EXTERNO_MAX} caracteres"
    if unicodedata.normalize("NFKC", valor) != valor:
        return "contém letras de largura total, matemáticas ou outras formas que imitam letras comuns"
    marcas = 0
    for c in valor:
        cat = unicodedata.category(c)
        if cat == "Mn":
            marcas += 1
            if marcas > 2:
                return "acentos combinantes demais"
            continue
        marcas = 0
        if not (cat[0] in "LN" or c in PONTUACAO_OK):
            return f"contém {c!r} (U+{ord(c):04X}; fora da lista de permitidos)"
    m = PROIBIDO_SEQ.search(valor)
    if m:
        return f"contém {m.group(0)!r} (link ou início de marcação)"
    return None


def md_seguro(texto) -> str:
    """Texto de fora para Markdown: uma linha só, caracteres de marcação escapados."""
    t = "".join(c for c in str(texto) if unicodedata.category(c)[0] != "C")  # controle, formato, bidi
    t = " ".join(t.split())
    t = re.sub(r"([\\`*_{}\[\]<>#|~!&:@()])", r"\\\1", t)
    return re.sub(r"(?i)(www)\.", r"\1\\.", t)


class LoaderSemDuplicatas(yaml.SafeLoader):
    """SafeLoader que recusa chaves repetidas (o padrão sobrescreve em silêncio)."""


def _mapa_sem_duplicatas(loader, node, deep=False):
    vistos = set()
    for chave_node, _ in node.value:
        chave = loader.construct_object(chave_node, deep=deep)
        if chave in vistos:
            raise yaml.constructor.ConstructorError(
                None, None, f"chave repetida: '{chave}'", chave_node.start_mark)
        vistos.add(chave)
    return loader.construct_mapping(node, deep=deep)


LoaderSemDuplicatas.add_constructor(
    yaml.resolver.BaseResolver.DEFAULT_MAPPING_TAG, _mapa_sem_duplicatas)


def normalizar(obj):
    """YAML transforma datas em objetos date; o schema espera texto ISO."""
    if isinstance(obj, dict):
        return {k: normalizar(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [normalizar(v) for v in obj]
    if isinstance(obj, (dt.date, dt.datetime)):
        return obj.isoformat()
    return obj


def votos_validos(afirmacao: dict, auds: dict) -> list[dict]:
    """Votos que contam no protocolo: faros-v0.1, cegos, não operados pelo autor, com veredito decisivo."""
    votos = []
    for ref in afirmacao.get("auditorias", []):
        a = auds.get(ref)
        if (a and a["protocolo"] == "faros-v0.1" and a.get("cega") is True
                and a.get("operada_pelo_autor") is False
                and a["veredito"] in ("confirma", "com_ressalvas", "refuta")):
            votos.append(a)
    return votos


def decisao(votos: list[dict]) -> str | None:
    """Aplica a regra do PROTOCOLO: 3 de 3 iguais, ou 4 de 5; com 5 sem maioria de 4, contestada."""
    n = len(votos)
    c = sum(v["veredito"] in ("confirma", "com_ressalvas") for v in votos)  # ressalvas contam como confirma
    r = n - c
    if n >= 3 and (c == n or (n >= 5 and c >= 4)):
        return "confirmada"
    if n >= 3 and (r == n or (n >= 5 and r >= 4)):
        return "refutada"
    if n >= 5:
        return "contestada"
    return None


def checar_entrada(nome: str, e: dict, todos_ids: set[str]) -> list[str]:
    erros = []
    if e.get("id") != nome:
        erros.append(f"id '{e.get('id')}' diferente do nome do arquivo '{nome}'")

    grupos = {
        "afirmacoes": [a["id"] for a in e["afirmacoes"]],
        "tentativas": [t["id"] for t in e["tentativas"]],
        "becos_sem_saida": [b["id"] for b in e["becos_sem_saida"]],
        "auditorias": [a["id"] for a in e["auditorias"]],
    }
    for grupo, ids in grupos.items():
        repetidos = {i for i in ids if ids.count(i) > 1}
        if repetidos:
            erros.append(f"ids repetidos em {grupo}: {sorted(repetidos)}")

    tent = {t["id"]: t for t in e["tentativas"]}
    auds = {a["id"]: a for a in e["auditorias"]}

    # datas: nada no futuro; critério antes das tentativas (ou entrada marcada retroativa)
    datas = [("registrada_em", e["registrada_em"])]
    datas += [(t["id"], t["data"]) for t in e["tentativas"]]
    datas += [(a["id"], a["data"]) for a in e["auditorias"]]
    for rotulo, data in datas:
        if data > HOJE:
            erros.append(f"{rotulo}: data no futuro ({data})")
    anteriores = [t["id"] for t in e["tentativas"] if t["data"] < e["registrada_em"]]
    if anteriores and not e["retroativa"]:
        erros.append(f"tentativas {anteriores} anteriores ao registro; marque 'retroativa: true' (o critério não foi fixado antes)")

    for a in e["auditorias"]:
        campos = [("auditor", a.get("auditor"))]
        campos += [(f"agente.{c}", (a.get("agente") or {}).get(c)) for c in ("modelo", "provedor")]
        for campo, valor in campos:
            motivo = problema_texto_externo(valor)
            if motivo:
                erros.append(f"{a['id']}: {campo} {motivo}; campos de fora são texto puro")

    for a in e["auditorias"]:
        lei = a.get("leitura")
        if a.get("tipo") == "leitura_fidelidade":
            if not lei:
                erros.append(f"{a['id']}: leitura_fidelidade exige o campo 'leitura'")
            else:
                cat, ver = lei["categoria"], a["veredito"]
                esperado = {"fiel": ("confirma", "com_ressalvas"), "nao_sei": ("inconclusivo",)}.get(
                    cat, ("refuta",))
                if ver not in esperado:
                    erros.append(f"{a['id']}: categoria '{cat}' não combina com o veredito '{ver}'")
                if lei.get("ja_resolvido") == "sim" and not (lei.get("fonte_ja_resolvido")
                                                            and lei.get("data_fonte_ja_resolvido")):
                    erros.append(f"{a['id']}: ja_resolvido 'sim' exige 'fonte_ja_resolvido' e "
                                 f"'data_fonte_ja_resolvido'")
            if a["protocolo"] != "faros-v0.1":
                erros.append(f"{a['id']}: leitura_fidelidade só existe no protocolo faros-v0.1")
            if not a.get("texto_votado"):
                erros.append(f"{a['id']}: leitura_fidelidade exige 'texto_votado'")
        elif lei:
            erros.append(f"{a['id']}: o campo 'leitura' só existe em auditoria leitura_fidelidade")

    for a in e["afirmacoes"]:
        refs = a.get("auditorias", [])
        if a.get("tentativa") and a["tentativa"] not in tent:
            erros.append(f"{a['id']}: tentativa {a['tentativa']} não existe")
        for ref in refs:
            if ref not in auds:
                erros.append(f"{a['id']}: auditoria {ref} não existe")
            elif a.get("tentativa") in tent and auds[ref]["data"] < tent[a["tentativa"]]["data"]:
                erros.append(f"{a['id']}: auditoria {ref} anterior à tentativa {a['tentativa']}")
            if (ref in auds and auds[ref].get("tipo") == "leitura_formal"
                    and not a.get("enunciado_formal")):
                erros.append(f"{a['id']}: auditoria {ref} é leitura_formal e só vota em afirmação "
                             f"com 'enunciado_formal' próprio")

        fid = a.get("fidelidade")
        for ref in refs:
            tipo_ref = auds.get(ref, {}).get("tipo", "recomputacao")
            if tipo_ref == "leitura_fidelidade" and not fid:
                erros.append(f"{a['id']}: auditoria {ref} é leitura_fidelidade e só vota em afirmação "
                             f"com 'fidelidade'")
            if fid and ref in auds and tipo_ref != "leitura_fidelidade":
                erros.append(f"{a['id']}: afirmação de fidelidade só aceita auditorias leitura_fidelidade "
                             f"({ref} é {tipo_ref})")

        votos = votos_validos(a, auds)
        resultado = decisao(votos)
        estado = a["estado"]

        if fid:
            # Leituras de fidelidade (PROTOCOLO; LTS-01, pré-registro v0.3, seção 8): um voto não sobe
            # nível; V0 até o quórum; V2 só com quórum que confirma; V1 e V3 não se usam.
            if a["nivel"] in ("V1", "V3"):
                erros.append(f"{a['id']}: afirmação de fidelidade não usa {a['nivel']} "
                             f"(V0 até o quórum; V2 só com quórum que confirma)")
            if a.get("enunciado_formal") or a.get("replicacao"):
                erros.append(f"{a['id']}: afirmação de fidelidade não leva 'enunciado_formal' nem "
                             f"'replicacao' (nenhum Lean prova fidelidade)")
            prazo_fixo = PRAZOS_PREREGISTRADOS.get(nome)
            if prazo_fixo and fid["prazo"] != prazo_fixo:
                erros.append(f"{a['id']}: prazo {fid['prazo']} diferente do pré-registrado ({prazo_fixo})")
            for ref in refs:
                if ref in auds and auds[ref]["data"] > fid["prazo"]:
                    erros.append(f"{a['id']}: auditoria {ref} depois do prazo ({fid['prazo']}); não vota")
            quem = [(v.get("auditor") or "").strip() for v in votos]
            if len(set(quem)) < len(quem):
                erros.append(f"{a['id']}: o mesmo leitor votou mais de uma vez nesta afirmação")
            if len(votos) > 5:
                erros.append(f"{a['id']}: no máximo 5 votos por afirmação de fidelidade ({len(votos)})")
            if estado == "sem_quorum" and (resultado is not None or HOJE <= fid["prazo"]):
                erros.append(f"{a['id']}: 'sem_quorum' só depois do prazo ({fid['prazo']}) e sem decisão "
                             f"do quórum (decisão calculada: {resultado or 'nenhuma'})")
        elif estado == "sem_quorum":
            erros.append(f"{a['id']}: 'sem_quorum' só existe em afirmação de fidelidade")

        # estados decididos exigem o quórum do protocolo
        if estado in ("confirmada", "refutada", "contestada") and resultado != estado:
            erros.append(
                f"{a['id']}: estado '{estado}' exige o quórum do PROTOCOLO "
                f"(votos válidos: {len(votos)}; decisão calculada: {resultado or 'nenhuma'})")
        if estado == "questionada" and not any(auds.get(r, {}).get("protocolo") == "legado" for r in refs):
            erros.append(f"{a['id']}: 'questionada' exige ao menos uma auditoria legada")

        # níveis
        nivel = NIVEIS[a["nivel"]]
        if fid:
            if nivel >= 2 and resultado != "confirmada":
                erros.append(f"{a['id']}: {a['nivel']} exige afirmação confirmada pelo quórum")
            continue
        # V1: em afirmação empírica, uma recomputação confirmada; em afirmação provada em Lean
        # (enunciado_formal próprio), a compilação faz esse papel e basta um voto que confirme.
        confirmam = [v for v in votos if v["veredito"] in ("confirma", "com_ressalvas")]
        if a.get("enunciado_formal"):
            v1_ok = bool(confirmam)
        else:
            v1_ok = any(v.get("tipo", "recomputacao") == "recomputacao" for v in confirmam)
        if nivel == 1 and not v1_ok:
            erros.append(f"{a['id']}: V1 exige ao menos uma recomputação confirmada no protocolo Faros "
                         f"(ou, em afirmação com 'enunciado_formal', um voto que confirme)")
        if nivel >= 2 and resultado != "confirmada":
            erros.append(f"{a['id']}: {a['nivel']} exige afirmação confirmada pelo quórum")
        # V3: a própria afirmação aponta para o Lean ou para uma replicação. O 'enunciado_formal'
        # do nível da entrada não conta: senão uma afirmação empírica herdaria a prova de outra.
        if nivel == 3 and not (a.get("enunciado_formal") or a.get("replicacao")):
            erros.append(f"{a['id']}: V3 exige 'enunciado_formal' (Lean) ou 'replicacao' na própria "
                         f"afirmação; o 'enunciado_formal' da entrada não basta")

    for b in e["becos_sem_saida"]:
        if b.get("tentativa") and b["tentativa"] not in tent:
            erros.append(f"{b['id']}: tentativa {b['tentativa']} não existe")
        if b.get("auditoria") and b["auditoria"] not in auds:
            erros.append(f"{b['id']}: auditoria {b['auditoria']} não existe")

    # estado da pergunta
    est = e["estado"]
    fids = [a for a in e["afirmacoes"] if a.get("fidelidade")]
    so_fid = bool(fids) and len(fids) == len(e["afirmacoes"])
    if fids and est not in ("aberta", "resolvida"):
        erros.append(f"estado '{est}' não se usa em pergunta com afirmações de fidelidade "
                     f"(só aberta ou resolvida)")
    if fids and est == "resolvida":
        # pergunta de fidelidade: todos os itens decididos (ou sem quórum depois do prazo) e
        # relatório agregado aprovado por auditoria cega (o link é conferido aqui; a aprovação, não)
        abertos = [a["id"] for a in fids
                   if a["estado"] not in ("confirmada", "refutada", "contestada", "sem_quorum")]
        if abertos:
            erros.append(f"estado 'resolvida' exige todos os itens de fidelidade decididos ou sem quórum "
                         f"(faltam {abertos})")
        if not e.get("relatorio_agregado"):
            erros.append("estado 'resolvida' de pergunta de fidelidade exige 'relatorio_agregado'")
    if est == "resolvida" and not so_fid and not any(
            a["estado"] == "confirmada" and NIVEIS[a["nivel"]] >= 2 for a in e["afirmacoes"]):
        erros.append("estado 'resolvida' exige uma afirmação confirmada de nível V2 ou mais")
    if est == "contestada" and not any(a["estado"] == "contestada" for a in e["afirmacoes"]):
        erros.append("estado 'contestada' exige uma afirmação contestada pelo quórum")
    if est == "parcial" and not any(
            a["estado"] == "confirmada" for a in e["afirmacoes"]) and not any(
            f.get("conferida") for f in e.get("fontes", [])):
        erros.append("estado 'parcial' exige uma afirmação confirmada ou uma fonte conferida")

    # direitos autorais
    for item in e.get("fontes", []) + e.get("dados", []):
        if item["hospedagem"] == "arquivado" and item.get("licenca") not in LICENCAS_ARQUIVAVEIS:
            erros.append(f"'{item.get('titulo') or item.get('nome')}' arquivado com licença "
                         f"{item.get('licenca')}; só {', '.join(sorted(LICENCAS_ARQUIVAVEIS))}")

    for r in e.get("relacionadas", []):
        if r == nome:
            erros.append("a entrada aponta para si mesma em 'relacionadas'")
        elif r not in todos_ids:
            erros.append(f"relacionada {r} não existe no catálogo")
    return erros


def avisos_entrada(e: dict) -> list[str]:
    avisos = []
    becos_aud = {b.get("auditoria") for b in e["becos_sem_saida"]}
    for a in e["afirmacoes"]:
        if a.get("fidelidade"):
            continue  # item de fidelidade refutado é achado registrado, não beco sem saída (PROTOCOLO)
        if a["estado"] in ("refutada", "questionada") and not (set(a.get("auditorias", [])) & becos_aud):
            avisos.append(f"{a['id']}: afirmação {a['estado']} sem beco sem saída correspondente")
    for t in e["tentativas"]:
        if not t["artefatos"]["publicos"]:
            avisos.append(f"{t['id']}: artefatos não públicos (não dá para reproduzir)")
    if e["retroativa"]:
        avisos.append("entrada retroativa: critério escrito depois das tentativas")
    return avisos


def gerar_catalogo(entradas: dict) -> str:
    linhas = [
        "# Catálogo Faros",
        "",
        "Gerado por `scripts/validate.py --catalogo`. Não edite à mão.",
        "",
        "A coluna **Precisa de auditor** lista as afirmações que já têm votos válidos mas",
        "ainda não chegaram a uma decisão (regra 3 de 3, ou 4 de 5). Para auditar, veja",
        "[AUDITAR.md](AUDITAR.md). Quem já auditou está em [AUDITORES.md](AUDITORES.md).",
        "",
        "| id | Pergunta | Estado | Afirmações (nível máximo) | Precisa de auditor | Becos sem saída | Retroativa |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for nome, (_, e) in entradas.items():
        niveis = [a["nivel"] for a in e["afirmacoes"]]
        maximo = max(niveis, key=NIVEIS.get) if niveis else "—"
        titulo = md_seguro(e["titulo"])
        auds = {a["id"]: a for a in e["auditorias"]}
        pendentes = []
        for a in e["afirmacoes"]:
            votos = votos_validos(a, auds)
            if votos and decisao(votos) is None:
                alvo = 3 if len(votos) < 3 else 5
                pendentes.append(f"{a['id']} ({len(votos)} de {alvo} votos)")
        precisa = ", ".join(pendentes) or "—"
        linhas.append(
            f"| [{nome}](entries/{nome}.yaml) | {titulo} | {e['estado']} | "
            f"{len(e['afirmacoes'])} ({maximo}) | {precisa} | {len(e['becos_sem_saida'])} | "
            f"{'sim' if e['retroativa'] else 'não'} |")
    linhas.append("")
    return "\n".join(linhas)


ESTADO_EN = {"aberta": "open", "parcial": "partial", "resolvida": "resolved", "contestada": "contested",
             "mal-posta": "ill-posed", "pausada": "paused"}


def gerar_catalogo_en(entradas: dict) -> str:
    linhas = [
        "# Faros catalog (English)",
        "",
        "Generated by `scripts/validate.py --catalogo`. Do not edit by hand. Translations of titles",
        "and questions; the Portuguese entries in `entries/` are the reference. Full table:",
        "[CATALOGO.md](CATALOGO.md). To help: [START-HERE.md](START-HERE.md).",
        "",
        "| id | Title | Question | State | Highest level | Needs auditor | Retroactive |",
        "| --- | --- | --- | --- | --- | --- | --- |",
    ]
    for nome, (_, e) in sorted(entradas.items()):
        en = e.get("en") or {}
        niveis = [a.get("nivel", "V0") for a in e["afirmacoes"]]
        maximo = max(niveis) if niveis else "—"
        esc = md_seguro
        auds = {a["id"]: a for a in e["auditorias"]}
        pend = []
        for a in e["afirmacoes"]:
            votos = votos_validos(a, auds)
            if votos and decisao(votos) is None:
                pend.append(f"{a['id']} ({len(votos)} of {3 if len(votos) < 3 else 5} votes)")
        linhas.append(f"| [{nome}](entries/{nome}.yaml) | {esc(en.get('titulo', e['titulo']))} | "
                      f"{esc(en.get('pergunta', e['pergunta']))} | {ESTADO_EN.get(e['estado'], e['estado'])} | {maximo} | "
                      f"{', '.join(pend) or '—'} | {'yes' if e['retroativa'] else 'no'} |")
    return "\n".join(linhas) + "\n"


ANONIMO = "Auditor(a) anônimo(a), a pedido"


def nome_auditor(aud: dict) -> str:
    """Nome publicado em AUDITORES.md. Anonimato só por pedido explícito (campo 'anonimo')."""
    if aud.get("anonimo") is True:
        return ANONIMO
    nome = (aud.get("auditor") or "").split(" (")[0].strip()
    if nome == "agente sem contexto":
        return ""
    return nome


def votos_validos_da_entrada(e: dict) -> list[dict]:
    auds = {a["id"]: a for a in e["auditorias"]}
    vistos = []
    for f in e["afirmacoes"]:
        for v in votos_validos(f, auds):
            if v not in vistos:
                vistos.append(v)
    return vistos


def gerar_auditores(entradas: dict) -> str:
    """Lista quem auditou de fora (operada_pelo_autor false), com entrada, afirmações e modelo."""
    por_nome: dict[str, list[str]] = {}
    for nome, (_, e) in entradas.items():
        for a in e["auditorias"]:
            if a.get("operada_pelo_autor") is not False:
                continue
            quem = nome_auditor(a)
            if not quem:
                continue
            afs = [f["id"] for f in e["afirmacoes"] if a["id"] in f.get("auditorias", [])]
            modelo = (a.get("agente") or {}).get("modelo", "sem IA")
            conta = "voto válido" if (a in votos_validos_da_entrada(e)) else "não vota"
            por_nome.setdefault(quem, []).append(
                f"{nome} {a['id']} ({', '.join(afs) or 'sem afirmação'}; {modelo}; "
                f"veredito: {a['veredito']}; {conta})")
    linhas = [
        "# Auditores do Faros",
        "",
        "Gerado por `scripts/validate.py --catalogo`. Não edite à mão.",
        "",
        "Pessoas de fora do projeto, convidadas pelo autor, que auditaram trabalho do catálogo",
        "com um agente de IA. Todas conhecem o autor. \"Não vota\" = a auditoria fica registrada,",
        "mas não conta para o quórum (por exemplo, número decisivo refeito depois de ver o",
        "resultado, conta do autor ou leitura feita antes do texto da afirmação existir; o motivo",
        "está no resumo da auditoria). Auditorias de agentes operados pelo autor não entram aqui.",
        "Para entrar nesta lista, veja [AUDITAR.md](AUDITAR.md).",
        "",
    ]
    for quem in sorted(por_nome):
        linhas.append(f"## {md_seguro(quem)}")
        linhas.append("")
        linhas += [f"- {md_seguro(item)}" for item in por_nome[quem]]
        linhas.append("")
    return "\n".join(linhas)



# Desvio consolidado PAP-01 D7 / LTS-01 D4 (15/12/2026) e PROTOCOLO, "Ameaças e briefing adversarial".
PROMESSA_PT = ("Qualquer interessado pode refazer a apuração das entregas publicadas, e existem mecanismos para detectar "
               "e contestar omissões ou alterações. A independência dos leitores, a unicidade das pessoas, a cegueira "
               "efetiva e a correção matemática do resultado não são garantidas.")
PROMESSA_EN = ("Anyone can redo the count of the published submissions, and there are mechanisms to detect and contest "
               "omissions or alterations. The independence of the readers, the uniqueness of persons, effective "
               "blindness and the mathematical correctness of the result are not guaranteed.")
ATACANTES = ("R", "A", "LC", "MC", "IA", "CE")
DESVIOS_V2 = {"PAP-01": "D7", "LTS-01": "D4"}


def _sem_quebras(t: str) -> str:
    return re.sub(r"\s+", " ", t)


def checar_ameacas(texto: str) -> list[str]:
    """AMEACAS.md: os 6 atacantes; cada ataque com id único (sigla + 2 dígitos), 5 colunas e ao menos uma das
    três colunas de tratamento preenchida (fechado, mitigado ou limitação)."""
    erros = []
    for a in ATACANTES:
        if not re.search(rf"^\| \*\*{a}\*\* \|", texto, re.M):
            erros.append(f"AMEACAS.md: atacante {a} ausente da tabela de atacantes")
    ids = []
    for linha in texto.splitlines():
        m = re.match(r"^\| ((?:R|A|LC|MC|IA|CE)\d{2}) \|", linha)
        if not m:
            continue
        ids.append(m.group(1))
        cel = [c.strip() for c in linha.strip().strip("|").split("|")]
        if len(cel) != 5:
            erros.append(f"AMEACAS.md: {m.group(1)} precisa de 5 colunas (id, ataque, fechado, mitigado, limitação)")
        elif all(c in ("", "—", "-") for c in cel[2:]):
            erros.append(f"AMEACAS.md: {m.group(1)} sem fechado, mitigado nem limitação")
    if len(ids) != len(set(ids)):
        erros.append("AMEACAS.md: id de ataque repetido")
    for a in ATACANTES:
        if not any(re.fullmatch(rf"{a}\d{{2}}", i) for i in ids):
            erros.append(f"AMEACAS.md: nenhum ataque do atacante {a}")
    return erros


def trecho_desvio(prereg: str, dn: str) -> str | None:
    m = re.search(rf"^### {dn} — .*?(?=^### |\Z)", prereg, re.M | re.S)
    return m.group(0) if m else None


def checar_desvio_v2(raiz: Path = RAIZ) -> list[str]:
    erros = []
    am = raiz / "AMEACAS.md"
    if not am.is_file():
        return ["AMEACAS.md ausente (PROTOCOLO, Ameaças e briefing adversarial)"]
    erros += checar_ameacas(am.read_text(encoding="utf-8"))
    for arq, frase in (("PROTOCOLO.md", PROMESSA_PT), ("README.md", PROMESSA_PT), ("README.en.md", PROMESSA_EN),
                       ("AMEACAS.md", PROMESSA_PT)):
        if frase not in _sem_quebras((raiz / arq).read_text(encoding="utf-8")):
            erros.append(f"{arq}: sem a promessa pública exata (desvio D7/D4, item (k))")
    itens = {}
    for est, dn in DESVIOS_V2.items():
        t = trecho_desvio((raiz / "analises" / est / "PREREGISTRO.md").read_text(encoding="utf-8"), dn)
        if t is None:
            erros.append(f"{est}: desvio {dn} ausente")
            continue
        for letra in "abcdefghijk":
            if not re.search(rf"^{letra}\) \*\*", t, re.M):
                erros.append(f"{est} {dn}: item ({letra}) ausente")
        for obrig in ("Resposta ao AMEACAS.md", "proposta reprovada, não aplicada", PROMESSA_PT,
                      "Conferência de que não há voto"):
            if obrig not in _sem_quebras(t):
                erros.append(f"{est} {dn}: falta {obrig!r}")
        if "ou porque um deles é falso, não conta" in t:
            erros.append(f"{est} {dn}: a falsidade não pode anular uma implicação (item (e))")
        itens[est] = [l + ") " + _sem_quebras(x) for l, x in re.findall(r"^([a-k])\) \*\*([^*]+)\*\*", t, re.M)]
    if len(itens) == 2 and itens["PAP-01"] != itens["LTS-01"]:
        erros.append("D7 da PAP-01 e D4 da LTS-01 não estão espelhados (títulos dos itens (a)–(k) diferentes)")
    return erros


def checar_votos_antes_da_janela(nome: str, e: dict, raiz: Path = RAIZ) -> list[str]:
    """Desvio D7/D4 (a): nenhum voto da PAP-01 ou da LTS-01 sem o manifesto publicado da janela."""
    if nome not in DESVIOS_V2 or (raiz / "analises" / nome / "janela" / "MANIFESTO.sha256").is_file():
        return []
    n = len(e.get("auditorias") or []) + sum(len(a.get("auditorias") or []) for a in e.get("afirmacoes") or [])
    return [f"{nome}: {n} auditoria(s) registrada(s) sem analises/{nome}/janela/MANIFESTO.sha256 (desvio "
            f"{DESVIOS_V2[nome]}, item (a))"] if n else []


def main() -> int:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    validador = Draft202012Validator(schema, format_checker=FormatChecker())

    total_erros = 0
    for caminho in sorted(ENTRADAS.glob("*.yml")):
        print(f"ERRO  {caminho.relative_to(RAIZ)}: use a extensão .yaml")
        total_erros += 1

    entradas = {}
    for caminho in sorted(ENTRADAS.glob("*.yaml")):
        try:
            with caminho.open(encoding="utf-8") as f:
                entradas[caminho.stem] = (caminho, normalizar(yaml.load(f, Loader=LoaderSemDuplicatas)))
        except yaml.YAMLError as err:
            print(f"ERRO  {caminho.relative_to(RAIZ)}: YAML inválido: {err}")
            total_erros += 1
    if not entradas:
        print("Nenhuma entrada válida encontrada em entries/.")
        return 1

    todos_ids = set(entradas)
    for nome, (caminho, e) in entradas.items():
        erros = [
            f"schema: {'/'.join(map(str, err.absolute_path)) or '(raiz)'}: {err.message}"
            for err in sorted(validador.iter_errors(e), key=lambda x: list(x.absolute_path))
        ]
        if not erros:
            erros = checar_entrada(nome, e, todos_ids) + checar_votos_antes_da_janela(nome, e)
        rel = caminho.relative_to(RAIZ)
        if erros:
            total_erros += len(erros)
            for msg in erros:
                print(f"ERRO  {rel}: {msg}")
        else:
            for msg in avisos_entrada(e):
                print(f"aviso {rel}: {msg}")

    for msg in checar_desvio_v2():
        print(f"ERRO  {msg}")
        total_erros += 1

    if total_erros:
        print(f"\n{total_erros} erro(s).")
        return 1

    print(f"\nOK: {len(entradas)} entradas válidas.")
    if "--catalogo" in sys.argv:
        CATALOGO.write_text(gerar_catalogo(entradas), encoding="utf-8")
        AUDITORES.write_text(gerar_auditores(entradas), encoding="utf-8")
        CATALOGO_EN.write_text(gerar_catalogo_en(entradas), encoding="utf-8")
        print("CATALOGO.md, CATALOG.en.md e AUDITORES.md atualizados; faça commit dos três.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
