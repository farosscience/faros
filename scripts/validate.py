#!/usr/bin/env python3
"""Valida as entradas do catálogo Faros e, com --catalogo, gera CATALOGO.md.

Uso:
    python scripts/validate.py              # só valida
    python scripts/validate.py --catalogo   # valida e reescreve CATALOGO.md

Sai com código 1 se houver qualquer erro.
"""
from __future__ import annotations

import datetime as dt
import hashlib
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

# Desvio dos registradores (PAP-01, desvio D6; LTS-01, desvio D3; 14/12/2026, antes de qualquer voto):
# validade só por regra mecânica; ordem pelo carimbo de recebimento, só entre os válidos; decisão só com
# 3 de 3 ou 4 de 5 na MESMA categoria; cegueira da coleta (até o item fechar, só o SHA-256 de cada entrega);
# implicação por vácuo = outro_problema com a marca trivial_vacuo. Fixado aqui por entrada, e não por um
# campo do YAML, para que ninguém tire uma entrada da regra editando a entrada.
DESVIO_REGISTRADORES = {"PAP-01", "LTS-01"}
FECHADOS = ("confirmada", "refutada", "contestada", "sem_quorum")
# categoria -> (o original implica o formal?, o formal implica o original?)
DIRECOES = {"fiel": (True, True), "mais_fraco": (True, False), "mais_forte": (False, True),
            "outro_problema": (False, False)}
CAMPOS_MECANICOS = ("sha256_entrega", "recebido_em", "codigo_kit", "recibo_conferido", "declaracao_cega",
                    "declaracao_sem_busca", "data_corte_modelo", "justificativa", "trivial_vacuo")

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
    """Votos que contam no protocolo: faros-v0.1, cegos, não operados pelo autor, com veredito decisivo; não contam
    os marcados 'nao_conta' (decisão datada, com a regra) nem os do mantenedor. Em ordem de recebimento."""
    votos = []
    for ref in afirmacao.get("auditorias", []):
        a = auds.get(ref)
        if (a and a["protocolo"] == "faros-v0.1" and a.get("cega") is True
                and a.get("operada_pelo_autor") is False and not a.get("nao_conta")
                and not eh_mantenedor(a)
                and a["veredito"] in ("confirma", "com_ressalvas", "refuta")):
            votos.append(a)
    # ordem de recebimento: data, e na mesma data a ordem da lista (desvio: o carimbo; ver ordem_recebimento)
    return sorted(votos, key=lambda v: str(v.get("data", "")))


def decisao_sequencial(votos: list[dict], chave) -> tuple[str | None, str | None, list[dict]]:
    """B3 e R7: os votos vêm em ordem de recebimento; o item decide no PRIMEIRO quórum válido (3 de 3 nos 3
    primeiros; senão 4 de 5 nos 5 primeiros) e votos depois disso não mudam o resultado. Um quórum só vale com
    ao menos um voto de família não Claude entre os votos decisivos (os da categoria vencedora na janela).
    Devolve (decisão, categoria, votos decisivos); 5 votos sem 4 iguais = contestada."""
    cats = [chave(v) for v in votos]
    for k, minimo in ((3, 3), (5, 4)):
        if len(cats) < k:
            break
        janela = cats[:k]
        for c in dict.fromkeys(janela):
            if janela.count(c) >= minimo:
                decisivos = [v for v, cv in zip(votos[:k], janela) if cv == c]
                if any(familia_nao_claude(v) for v in decisivos):
                    return c, c, decisivos
        if k == 5 and max(janela.count(c) for c in set(janela)) < 4:
            return "contestada", None, []
    return None, None, []


def decisao(votos: list[dict]) -> str | None:
    """Regra do PROTOCOLO (3 de 3 iguais, ou 4 de 5; com 5 sem maioria de 4, contestada), sequencial:
    para no primeiro quórum válido; com_ressalvas conta como confirma; R7 (família não Claude) vale."""
    d, _, _ = decisao_sequencial(votos, lambda v: "confirmada" if v["veredito"] in ("confirma", "com_ressalvas")
                                 else "refutada")
    return d


def instante(texto: str) -> dt.datetime | None:
    """Carimbo ISO com fuso, em UTC; None se faltar o fuso ou não for data-hora."""
    try:
        d = dt.datetime.fromisoformat(str(texto).replace("Z", "+00:00"))
    except ValueError:
        return None
    return d.astimezone(dt.timezone.utc) if d.tzinfo else None


# ---- Integridade (auditoria GPT de 15/12/2026, itens B2 e B3, e R7; acréscimo de 15/12/2026, ~9h40) ----
# Vale para entregas recebidas a partir de VIGENCIA_INTEGRIDADE em todas as entradas, e já nas do desvio dos
# registradores (PAP-01, LTS-01), que não têm voto nenhum. Votos registrados antes ficam como estão (limitação
# declarada em AUDITAR, "Integridade das entregas").
VIGENCIA_INTEGRIDADE = "2026-12-16"
REGISTRO_ENTREGAS = "analises/ENTREGAS.tsv"
CABECALHO_REGISTRO = "n\trecebido_em\tkit\tsha256_entrega\tsha256_linha_anterior"
ID_PESSOA = re.compile(r"^P[0-9]{4}$")
# Mantenedor (autor do Faros): nunca conta como externo. Nomes públicos em claro; os outros nomes e apelidos só
# pelo SHA-256 (32 primeiros dígitos) da forma canônica, para não publicar o nome civil (o hash de um nome é
# adivinhável por quem já o conhece; isso não importa aqui: a lista serve para barrar, não para esconder de quem sabe).
MANTENEDOR_PUBLICO = {"l z c", "lzc", "zuimleo", "farosscience", "faros science", "faros"}
MANTENEDOR_TOKENS = {"zuim", "zuimleo", "farosscience"}
MANTENEDOR_HASHES = {
    '053794970aba07cf664b9793dace1962', '0a57772d471c1adbdb238c4caeaa036e', '0ea54091b63c710decc38242e187c102',
    '20a95b08756d9d251a86af731db3483e', '2559e3090425093e9e59bd8bbf072a4b', '2564871b8efb525e047255f21c3bc127',
    '2802242b7d0561af8687a64e9d0210c0', '2f163d322ec870dcdadcf20ea5493d17', '3a62ed403e7a0974ea1cd91cb274254e',
    '3aab7a3dd95508c31cf6d6065d635850', '45a54fa7793f37edff2c1b5e75caf77b', '46514a723357e27e541191d5f2f7c2ba',
    '481f34549191d06392a3ed57c018b41f', '5a6edf31af6c7b8fabce2e5e9cd96b2f', '7536f71a1611ce22813986379c922190',
    '77879b0aaab30d4f15eb2b7ad99cb51a', '83b7bf1a7748d1760e6f3ff845892eb4', '852ad3420f5356f5bd0b11026eb9716a',
    '8654e0e332ed156e9c844392fec51128', '96af2f9fd2f317d1317a6f59c562dc28', 'abb5da335442df99b19ef376fa7d31bc',
    'c5005446b1e39a90ff29dba0f432e7ab', 'c6096afece89b42542e15fdfabdd875e', 'c708f4e15c69b3790927885bd045ed11',
    'c99979d529e7e3a3aef2732048516da1', 'd15a902c0759a967f722b0c5691a396f', 'd877f572f372c979b7892ee2638b1bde',
    'd9bcf6b6f24f537d3233da80aa6abdbd', 'db07ccdfaf3daac209e43628ef617f4a', 'f63d7e7e2d82be36144903becee201d8',
    'f914a0fd50428b4cab8c66396788ba52', 'fa5520120e694f5494e10abae86edbaf',
}


def tokens_nome(nome) -> list[str]:
    """Forma canônica de um nome: sem o parêntese final, sem acentos, minúsculas, só letras e dígitos."""
    t = str(nome or "").split(" (")[0]
    t = "".join(c for c in unicodedata.normalize("NFKD", t) if unicodedata.category(c) != "Mn").casefold()
    return re.findall(r"[a-z0-9]+", t)


def eh_mantenedor(aud: dict) -> bool:
    """O nome declarado é do mantenedor (nome público, apelido, iniciais L. Z. C., ou nome civil pelo hash)."""
    t = tokens_nome(aud.get("auditor"))
    if not t:
        return False
    formas = {" ".join(t), " ".join(sorted(t)), "".join(t)}
    if formas & MANTENEDOR_PUBLICO or set(t) & MANTENEDOR_TOKENS or "".join(w[0] for w in t) == "lzc":
        return True
    return any(hashlib.sha256(f.encode()).hexdigest()[:32] in MANTENEDOR_HASHES for f in formas)


def chaves_identidade(aud: dict) -> set[str]:
    """Chaves de identidade de quem votou: o identificador persistente e o nome canônico (em qualquer ordem)."""
    ch = set()
    if aud.get("identificador"):
        ch.add("id:" + str(aud["identificador"]))
    t = tokens_nome(aud.get("auditor"))
    if t:
        ch.add("nome:" + " ".join(sorted(t)))
    return ch


def familia_nao_claude(aud: dict) -> bool:
    """R7: o voto não é de um modelo Claude (provedor Anthropic ou modelo com 'claude'). Sem agente = leitura humana."""
    ag = aud.get("agente")
    if not ag:
        return True
    return "anthropic" not in str(ag.get("provedor", "")).casefold() and "claude" not in str(ag.get("modelo", "")).casefold()


def codigo_do_voto(aud: dict) -> str | None:
    return ((aud.get("conferencia") or {}).get("codigo_kit")
            or (aud.get("leitura") or {}).get("codigo_kit") or aud.get("codigo_kit"))


def entrega_nova(aud: dict, entrada: str) -> bool:
    """Entrega sujeita às regras de integridade: das entradas do desvio, ou recebida desde a vigência."""
    return entrada in DESVIO_REGISTRADORES or str(aud.get("data", "")) >= VIGENCIA_INTEGRIDADE


def kit_tem_pdf(entrada: str, afirmacao: str) -> bool:
    c = RAIZ / "analises" / entrada / "kits" / f"{entrada}-{afirmacao}" / "CARTAO.json"
    try:
        return bool(json.loads(c.read_text(encoding="utf-8")).get("fonte_pdf"))
    except (OSError, ValueError):
        return False


def ler_registro_entregas() -> tuple[list[dict], list[str]]:
    """Registro público de todas as entregas (votos, inválidas e recusadas), só acréscimo, encadeado por hash:
    cada linha leva o SHA-256 da linha anterior (a primeira, 64 zeros). Devolve (linhas, erros)."""
    f = RAIZ / REGISTRO_ENTREGAS
    if not f.is_file():
        return [], [f"falta {REGISTRO_ENTREGAS}"]
    texto = f.read_text(encoding="utf-8").split("\n")
    if texto and texto[-1] == "":
        texto = texto[:-1]
    erros, linhas = [], []
    if not texto or texto[0] != CABECALHO_REGISTRO:
        return [], [f"{REGISTRO_ENTREGAS}: cabeçalho diferente de {CABECALHO_REGISTRO!r}"]
    anterior, ultimo, vistos = "0" * 64, None, set()
    for i, l in enumerate(texto[1:], 1):
        c = l.split("\t")
        if len(c) != 5:
            erros.append(f"{REGISTRO_ENTREGAS}, linha {i}: 5 colunas separadas por tab")
            break
        n, quando, kit, sha, ant = c
        t = instante(quando)
        if n != str(i):
            erros.append(f"{REGISTRO_ENTREGAS}, linha {i}: n = {i} (sem pular nem repetir)")
        if t is None or (ultimo and t < ultimo):
            erros.append(f"{REGISTRO_ENTREGAS}, linha {i}: carimbo com fuso e em ordem")
        if not re.fullmatch(r"[A-Z]+-[0-9]+-A[1-9][0-9]*", kit):
            erros.append(f"{REGISTRO_ENTREGAS}, linha {i}: kit no formato ENTRADA-NN-A<n>")
        if not re.fullmatch(r"[0-9a-f]{64}", sha) or sha in vistos:
            erros.append(f"{REGISTRO_ENTREGAS}, linha {i}: SHA-256 da entrega inválido ou repetido")
        if ant != anterior:
            erros.append(f"{REGISTRO_ENTREGAS}, linha {i}: a cadeia quebrou (sha256_linha_anterior não é o da "
                         f"linha {i - 1}); o registro só aceita acréscimo")
        vistos.add(sha)
        ultimo = t or ultimo
        anterior = hashlib.sha256(l.encode("utf-8")).hexdigest()
        linhas.append({"n": i, "recebido_em": quando, "kit": kit, "sha256": sha})
    return linhas, erros


def checar_identidades(entradas: dict) -> list[str]:
    """B3: o identificador persistente e o nome canônico apontam sempre para a mesma pessoa, no catálogo inteiro."""
    por_id: dict[str, set] = {}
    por_nome: dict[str, set] = {}
    for nome, (_, e) in entradas.items():
        for a in e["auditorias"]:
            ident = a.get("identificador")
            t = tokens_nome(a.get("auditor"))
            chave_nome = " ".join(sorted(t)) if t else None
            if ident and chave_nome:
                por_id.setdefault(ident, set()).add(chave_nome)
                por_nome.setdefault(chave_nome, set()).add(ident)
    erros = [f"identificador {i} usado para nomes diferentes: {sorted(n)}" for i, n in sorted(por_id.items()) if len(n) > 1]
    erros += [f"o nome '{n}' tem identificadores diferentes: {sorted(i)}" for n, i in sorted(por_nome.items()) if len(i) > 1]
    return erros


def problemas_integridade(aud: dict, entrada: str, afirmacao: str, registro: dict) -> list[str]:
    """B2/B3: o que uma entrega nova precisa ter para votar. 'registro' = {sha256: linha do ENTREGAS.tsv}."""
    p = []
    if not ID_PESSOA.fullmatch(str(aud.get("identificador") or "")):
        p.append("identificador persistente (P0000)")
    conf = aud.get("conferencia") or {}
    if not str(conf.get("link", "")).startswith("https://"):
        p.append("conferencia.link (https) da conversa")
    if conf.get("colado_conferido") is not True:
        p.append("conferencia.colado_conferido: true (scripts/conferir_colado.py)")
    if kit_tem_pdf(entrada, afirmacao) and conf.get("ancoras_pdf") is not True:
        p.append("conferencia.ancoras_pdf: true (kit com PDF da fonte)")
    kit = f"{entrada}-{afirmacao}"
    cod = codigo_do_voto(aud)
    if not (cod and (str(cod).startswith(f"FAROS-{kit}-"))):
        p.append(f"conferencia.codigo_kit do kit {kit}")
    linha = registro.get(conf.get("sha256_entrega"))
    if not linha or linha["kit"] != kit:
        p.append(f"conferencia.sha256_entrega registrado em {REGISTRO_ENTREGAS} com o kit {kit}")
    lei = aud.get("leitura") or {}
    if lei.get("sha256_entrega") and lei.get("sha256_entrega") != conf.get("sha256_entrega"):
        p.append("leitura.sha256_entrega igual ao da conferencia")
    if eh_mantenedor(aud):
        p.append("o mantenedor nunca conta como externo")
    return p


def pasta_entregas(entrada: str, afirmacao: str) -> Path:
    """Onde ficam os textos das entregas de um item, publicados só quando ele fecha (desvio, item e)."""
    return RAIZ / "analises" / entrada / "entregas" / afirmacao


def problemas_mecanicos(aud: dict, entrada: str, afirmacao: str) -> list[str]:
    """Desvio, item b: o que faz uma entrega ser voto válido, só por regra mecânica (sem juízo da matemática)."""
    p = []
    lei = aud.get("leitura") or {}
    if aud.get("tipo") != "leitura_fidelidade":
        p.append("não é leitura_fidelidade")
    if aud.get("protocolo") != "faros-v0.1" or aud.get("cega") is not True or aud.get("operada_pelo_autor") is not False:
        p.append("protocolo faros-v0.1, cega: true e operada_pelo_autor: false")
    if aud.get("veredito") not in ("confirma", "com_ressalvas", "refuta"):
        p.append("veredito decisivo (NÃO SEI não é voto)")
    faltam = [c for c in CAMPOS_MECANICOS if c not in lei]
    if faltam:
        p.append(f"campos {faltam}")
        return p
    if not re.search(r"\b(19|20)[0-9]{2}\b", str(lei["data_corte_modelo"])):
        p.append("data_corte_modelo com ao menos o ano")
    if instante(lei["recebido_em"]) is None:
        p.append("recebido_em com data, hora e fuso")
    kit = f"FAROS-{entrada}-{afirmacao}-"
    if not (str(lei["codigo_kit"]).startswith(kit) or str(lei["codigo_kit"]).startswith(f"FAROS-{entrada}-{afirmacao}-EN-")):
        p.append(f"codigo_kit do kit {entrada}-{afirmacao}")
    for c in ("recibo_conferido", "declaracao_cega", "declaracao_sem_busca"):
        if lei[c] is not True:
            p.append(f"{c}: true")
    cat = lei.get("categoria")
    if cat not in DIRECOES:
        p.append(f"categoria decisiva (não '{cat}')")
    else:
        j = lei["justificativa"] if isinstance(lei["justificativa"], dict) else {}
        par = tuple((j.get(d) or {}).get("vale") for d in ("original_implica_formal", "formal_implica_original"))
        if par != DIRECOES[cat]:
            p.append(f"justificativa no formato: a categoria '{cat}' pede as direções {DIRECOES[cat]}, não {par}")
    if lei["trivial_vacuo"] is True and cat != "outro_problema":
        p.append("implicação por vácuo (trivial_vacuo) só com a categoria outro_problema")
    p += problemas_integridade(aud, entrada, afirmacao, registro_atual())
    return p


def registro_atual() -> dict:
    return {l["sha256"]: l for l in ler_registro_entregas()[0]}


def ordem_recebimento(aud: dict) -> tuple:
    """Desvio, item d: ordem pelo carimbo de recebimento; empate, pelo SHA-256 da entrega."""
    lei = aud.get("leitura") or {}
    return (instante(lei.get("recebido_em")) or dt.datetime.max.replace(tzinfo=dt.timezone.utc),
            lei.get("sha256_entrega", ""))


def decisao_mesma_categoria(votos: list[dict]) -> tuple[str | None, str | None]:
    """Desvio, itens c e d: sobre os votos VÁLIDOS em ordem de recebimento, decide-se com os 3 primeiros
    todos na mesma categoria; senão, com 4 dos 5 primeiros na mesma categoria; 5 sem 4 iguais = contestada.
    Votos válidos além da janela usada não contam. Nunca se somam categorias diferentes. Com R7: entre os
    votos decisivos, ao menos um de família não Claude."""
    vs = sorted(votos, key=ordem_recebimento)
    d, c, _ = decisao_sequencial(vs, lambda v: v["leitura"]["categoria"])
    if d in (None, "contestada"):
        return d, None
    return ("confirmada" if c == "fiel" else "refutada"), c


def checar_desvio_registradores(nome: str, e: dict, auds: dict) -> list[str]:
    """Regras do desvio dos registradores (PAP-01 D6, LTS-01 D3) que só olham a entrada e os arquivos."""
    erros = []
    fechadas_refs = set()
    for a in e["afirmacoes"]:
        if not a.get("fidelidade"):
            continue
        refs = a.get("auditorias", [])
        rec = a.get("recebimentos", [])
        inval = a.get("entregas_invalidas", [])
        shas = [r["sha256"] for r in rec]
        if len(set(shas)) < len(shas):
            erros.append(f"{a['id']}: SHA-256 repetido em 'recebimentos'")
        if any(instante(r["recebido_em"]) is None for r in rec):
            erros.append(f"{a['id']}: 'recebido_em' de recebimento sem data, hora e fuso")
        # B3: toda entrega, inclusive recusada, está no registro público encadeado, e vice-versa
        kit = f"{nome}-{a['id']}"
        reg = registro_atual()
        for r in rec:
            l = reg.get(r["sha256"])
            if not l or l["kit"] != kit or instante(l["recebido_em"]) != instante(r["recebido_em"]):
                erros.append(f"{a['id']}: recebimento {r['sha256'][:12]} sem linha igual (kit, carimbo) em {REGISTRO_ENTREGAS}")
        faltam = sorted(sh for sh, l in reg.items() if l["kit"] == kit and sh not in set(shas))
        if faltam:
            erros.append(f"{a['id']}: entregas do registro público fora de 'recebimentos': {[x[:12] for x in faltam]}")
        if a["estado"] not in FECHADOS:
            # item e: durante a coleta, nada além do hash e do carimbo de cada entrega
            if refs or inval or a.get("categoria_decidida"):
                erros.append(f"{a['id']}: item aberto só publica 'recebimentos' (SHA-256 e carimbo); votos, "
                             f"entregas inválidas e categoria só quando o item fecha (desvio, item e)")
            continue
        fechadas_refs.update(refs)
        for ref in refs:
            if ref in auds:
                p = problemas_mecanicos(auds[ref], nome, a["id"])
                if p:
                    erros.append(f"{a['id']}: {ref} não é voto válido pela regra mecânica ({'; '.join(p)}); "
                                 f"entrega inválida vai em 'entregas_invalidas' com o motivo")
        # item d: toda entrega recebida tem destino (voto ou inválida), uma vez só, com o mesmo carimbo
        por_sha = {r["sha256"]: r for r in rec}
        destino = [str(auds[r]["leitura"].get("sha256_entrega")) for r in refs
                   if r in auds and auds[r].get("leitura")]
        destino += [i["sha256"] for i in inval]
        if sorted(destino) != sorted(set(shas)) or len(destino) != len(set(destino)):
            erros.append(f"{a['id']}: cada entrega de 'recebimentos' vira exatamente um voto ou uma entrega "
                         f"inválida, e nada fora de 'recebimentos' (desvio, item d)")
        for r in refs:
            lei = (auds.get(r) or {}).get("leitura") or {}
            ori = por_sha.get(lei.get("sha256_entrega"))
            if ori and instante(ori["recebido_em"]) != instante(lei.get("recebido_em")):
                erros.append(f"{a['id']}: {r} com 'recebido_em' diferente do publicado ao receber")
        # item e: ao fechar, os textos de todas as entregas ficam publicados e batem com o hash de antes
        pasta = pasta_entregas(nome, a["id"])
        for s in shas:
            f = pasta / f"{s}.txt"
            if not f.is_file():
                erros.append(f"{a['id']}: falta o texto da entrega {f.relative_to(RAIZ)} (item fechado)")
            elif hashlib.sha256(f.read_bytes()).hexdigest() != s:
                erros.append(f"{a['id']}: o texto {f.relative_to(RAIZ)} não bate com o SHA-256 publicado ao receber")
    for au in e["auditorias"]:
        if au.get("tipo") == "leitura_fidelidade" and au["id"] not in fechadas_refs:
            erros.append(f"{au['id']}: leitura publicada fora de um item fechado (desvio, item e)")
    return erros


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

    agora = dt.datetime.now(dt.timezone.utc)
    for a in e["auditorias"]:
        if a.get("operada_pelo_autor") is False and eh_mantenedor(a):
            erros.append(f"{a['id']}: o mantenedor nunca conta como externo (operada_pelo_autor: true)")
        nc = a.get("nao_conta")
        if nc and (instante(nc.get("decidido_em")) is None or instante(nc["decidido_em"]) > agora):
            erros.append(f"{a['id']}: nao_conta.decidido_em com data, hora e fuso, e não no futuro")
        if a.get("identificador") and not ID_PESSOA.fullmatch(str(a["identificador"])):
            erros.append(f"{a['id']}: identificador no formato P0000")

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
        # B3: uma pessoa vota uma vez por item (identificador persistente ou nome canônico, em qualquer ordem)
        vistos: list[set] = []
        for vt in votos:
            ch = chaves_identidade(vt)
            if any(ch & x for x in vistos):
                erros.append(f"{a['id']}: o mesmo leitor votou mais de uma vez nesta afirmação ({vt['id']})")
            vistos.append(ch)
        # B2/B3: entregas novas só votam com identificador, conferência do colado e registro público
        if nome not in DESVIO_REGISTRADORES:
            for vt in votos:
                if entrega_nova(vt, nome):
                    pi = problemas_integridade(vt, nome, a["id"], registro_atual())
                    if pi:
                        erros.append(f"{a['id']}: {vt['id']} não vota sem: {'; '.join(pi)}")
        # B3: todos os votos de um item sobre o mesmo texto (código do kit = hash do que foi colado; uma versão
        # por língua, porque a tradução conferida vota no mesmo item); votos antigos só pelo commit, com aviso
        if any(entrega_nova(vt, nome) for vt in votos):
            cods = [codigo_do_voto(vt) for vt in votos]
            pt = {c for c in cods if c and "-EN-" not in c}
            en = {c for c in cods if c and "-EN-" in c}
            if None in cods or len(pt) > 1 or len(en) > 1:
                erros.append(f"{a['id']}: votos sobre textos diferentes (códigos de kit {sorted(pt | en)}; "
                             f"sem código: {[vt['id'] for vt, c in zip(votos, cods) if not c]})")
        resultado = decisao(votos)
        estado = a["estado"]
        if fid and nome in DESVIO_REGISTRADORES:
            # desvio dos registradores, itens c e d: só votos válidos pela regra mecânica, em ordem de recebimento
            votos = [v for v in votos if not problemas_mecanicos(v, nome, a["id"])]
            resultado, cat_dec = decisao_mesma_categoria(votos)
            if estado in ("confirmada", "refutada") and a.get("categoria_decidida") != cat_dec:
                erros.append(f"{a['id']}: 'categoria_decidida' tem de ser a dos votos que decidiram ({cat_dec})")
            if estado not in ("confirmada", "refutada") and a.get("categoria_decidida"):
                erros.append(f"{a['id']}: 'categoria_decidida' só em item confirmado ou refutado")
        elif a.get("recebimentos") or a.get("entregas_invalidas") or a.get("categoria_decidida"):
            erros.append(f"{a['id']}: 'recebimentos', 'entregas_invalidas' e 'categoria_decidida' só nas "
                         f"entradas do desvio dos registradores ({sorted(DESVIO_REGISTRADORES)})")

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

    if nome in DESVIO_REGISTRADORES:
        erros += checar_desvio_registradores(nome, e, auds)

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
    auds = {a["id"]: a for a in e["auditorias"]}
    for a in e["afirmacoes"]:
        vs = votos_validos(a, auds)
        commits = sorted({str(x.get("texto_votado")) for x in vs})
        if len(commits) > 1 and not all(codigo_do_voto(x) for x in vs):
            avisos.append(f"{a['id']}: votos anteriores à regra do mesmo texto (B3) em commits diferentes "
                          f"{commits}; identidade do texto não conferida pela máquina")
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
    for msg in ler_registro_entregas()[1] + checar_identidades(entradas):
        print(f"ERRO  {msg}")
        total_erros += 1
    for nome, (caminho, e) in entradas.items():
        erros = [
            f"schema: {'/'.join(map(str, err.absolute_path)) or '(raiz)'}: {err.message}"
            for err in sorted(validador.iter_errors(e), key=lambda x: list(x.absolute_path))
        ]
        if not erros:
            erros = checar_entrada(nome, e, todos_ids)
        rel = caminho.relative_to(RAIZ)
        if erros:
            total_erros += len(erros)
            for msg in erros:
                print(f"ERRO  {rel}: {msg}")
        else:
            for msg in avisos_entrada(e):
                print(f"aviso {rel}: {msg}")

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
