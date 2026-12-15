#!/usr/bin/env python3
"""PAP-01: monta os kits de leitura a partir do sorteio arquivado (pré-registro v0.2, seções 3, 5, 6, 7 e 8).

Escrito em 09/12/2026, antes do sorteio (rodada 6721886 do drand, 12/12/2026 15h00 UTC). Só roda no Actions, na
main (workflow pap01-kits.yml); os testes usam um sorteio falso (rodada 1000, catálogo de mentira) num diretório
temporário. As partes comuns com a LTS-01 estão em scripts/kits_comum.py.

O que faz, nesta ordem, e para no primeiro problema sem escrever nada:
  1. confere o sorteio arquivado em analises/PAP-01/sorteio/ (recusa se a pasta não existir): SHA256SUMS de
     todos os arquivos (inclusive os 120 do catálogo), o sorteio_drand.py com o SHA-256 da seção 12 do
     pré-registro, GITHUB_REF=refs/heads/main, a assinatura BLS de novo (py_ecc e drand-client, com o controle
     negativo) e o sortear.py pré-registrado rodado de novo dando o sorteio.txt idêntico;
  2. itens ativos SEM escolha: os 10 primeiros da ordem menos os descartados; cada descarte puxa o próximo.
     Descarte automático só pela falha (a) da seção 5: a declaração não existe no commit 91adefe do formal-papers
     a partir da linha indicada pelo catálogo (sem o formal-papers nesta execução, o item fica pendente, nunca é
     descartado). Descarte à mão só pelas falhas (b) a (e), com justificativa e data, só de item ativo e antes de
     qualquer leitura; (c) só depois de esgotadas, no montagem.yaml, todas as obras candidatas da regra da fonte;
  3. regra da fonte (seção 5, passos 1, 3 e 4): o gerador calcula, só com o catálogo, a lista ordenada de obras
     candidatas de cada item; a obra do kit tem de ser a primeira candidata que o montagem.yaml não pulou com
     motivo e registro (nenhuma escolha livre de fonte). O passo 2 (qual enunciado da obra) e a transcrição são
     de quem monta, e a auditoria cega do kit refaz;
  4. o enunciado em Lean sai do próprio arquivo no commit 91adefe: da linha da declaração até o início da prova,
     sem comentários; contexto e definições do PaperLib que o enunciado usa vêm de trechos (arquivo:linhas) que
     quem monta aponta no montagem.yaml e o gerador copia sem comentários. Etapa 2: a anotação do PaperLib, o
     docstring, o link da prova e o #print axioms;
  5. kit em inglês (texto votado; seção 6); confere que nada da etapa 2 está no Texto 1, no GUIDE nem nos dois
     arquivos colados; gera site/kits-pap01.yaml (itens "em preparação" até a auditoria cega de cada kit) e as
     afirmações de fidelidade em entries/PAP-01.yaml.

Uso (só no Actions):
  python3 -I gerar_kits.py --catalogo <checkout do catálogo em 34060a3> [--fp <clone parcial do formal-papers em 91adefe>]
"""
from __future__ import annotations

import argparse
import csv
import dataclasses
import gzip
import importlib.util
import io
import json
import os
import re
import shutil
import sys
from pathlib import Path

import yaml

AQUI = Path(__file__).resolve().parent
PAP01_REAL = AQUI.parent
_kc = importlib.util.spec_from_file_location("kits_comum", PAP01_REAL.parent.parent / "scripts" / "kits_comum.py")
kc = importlib.util.module_from_spec(_kc)
sys.modules.setdefault("kits_comum", kc)
_kc.loader.exec_module(kc)
_sp = importlib.util.spec_from_file_location("sorteio_drand_pap01", PAP01_REAL / "sorteio-ferramentas" / "sorteio_drand.py")
sd = importlib.util.module_from_spec(_sp)
sys.modules.setdefault("sorteio_drand_pap01", sd)
_sp.loader.exec_module(sd)
Recusa, Fonte, h = kc.Recusa, kc.Fonte, kc.h

# ---- Fixado antes da rodada (pré-registro, seção 12) ----
SHA256_SORTEIO_DRAND = "897fce1fc9957e421e58207a8a404edd3dcd6ff1f5e0096520dc1fa6b256b558"
FP_REPO = "google-deepmind/formal-papers"
FP_COMMIT = "91adefe6461210c45db016e24d90cbff62062886"
CAT_REPO = "JosiahPark/paper-lib-entire-catalog"
CAT_COMMIT = "34060a3040eb41b76d30f5290d466fb0accf1d4e"
PRAZO = "2027-06-30"   # seção 8 (também no validate.py)
N = 10
ANO_LIMITE = 1980
TIPOS_NAO_TEOREMA = {"definition", "structure", "class", "inductive", "conjecture", "example", "exposition",
                     "authority", "algorithm"}  # seção 4, critério 4 (iguais aos do sortear.py)
MAX_PALAVRAS = 150     # seção 3
# Kits longos (13/12/2026, tarde): as páginas da referência são as impressas no periódico, não a posição no arquivo PDF.
PAGINAS_EN = "page numbers are those printed in the journal, not the page count of the PDF file"
FALTA_PDF = "SOURCE PDF MISSING"   # kit longo sem o PDF da fonte legível: não é voto (13/12/2026; AUDITAR, item 11)
MOTIVOS_AUTO = {"declaracao_ausente": "(a) a declaração não existe no commit 91adefe a partir da linha indicada pelo catálogo"}
MOTIVOS_MANUAIS = {
    "axiomas_extra": "(b) #print axioms no commit 91adefe mostra axioma além de propext, Classical.choice e Quot.sound",
    "sem_enunciado": "(c) nenhuma fonte dá um enunciado identificável pela regra da fonte",
    "sem_fonte_citavel": "(d) o enunciado clássico não pode ser dado ao leitor por nenhuma fonte citável",
    "obra_nao_conferida": "(e) a auditoria cega do kit não consegue a obra escolhida para conferir a transcrição",
}
PERMITIDOS = {"obra", "obras_puladas", "passo", "por_que_nao_passos_anteriores", "identificacao_cega", "enunciado_classico", "referencia", "edicao",
              "nota_notacao", "fonte_aberta", "original", "trechos_extra", "axiomas", "pontos_refuta", "auditoria_kit",
              # 15/12/2026, ~10h (desvio D6, item j): kit longo sem a transcrição no repositório público (só o SHA-256 e a
              # contagem) e as 3 âncoras do PDF (AUDITAR, "Integridade das entregas", item 4)
              "enunciado_classico_sha256", "palavras", "ancoras_pdf"}
TEMPO = {"pt": "não medido (os textos são em inglês)", "en": "not measured"}
PENDENTE = "⟦PENDING⟧"
REG_REL = "analises/PAP-01/substituicoes-registro.json"
ENT_REL = "entries/PAP-01.yaml"


@dataclasses.dataclass
class Cfg:
    raiz: Path
    sd_cfg: "sd.Config"
    sha256_sorteio_drand: str
    exigir_main: bool
    fp: Fonte | None              # formal-papers em 91adefe (None: itens pendentes, nunca descartados)
    log: list[str] = dataclasses.field(default_factory=list)
    deps: dict = dataclasses.field(default_factory=dict)   # D2: pacote -> Fonte da dependência no rev do lake-manifest

    @property
    def pap(self) -> Path:
        return self.raiz / "analises" / "PAP-01"


# ---------------------------------------------------------------- catálogo (só metadados)

@dataclasses.dataclass
class Item:
    pid: str
    modulo: str
    decl: str
    campo: str
    titulo: str
    linha: int
    exatos: list[dict]       # registros exactMatch de tipo teorema que listam a declaração, na ordem do arquivo
    candidatas: list[dict]   # obras da regra da fonte, na ordem (passo 1, depois o recurso do passo 4)
    obras: dict              # works.csv do campo



def ancoras_pdf(it: dict, pid: str) -> list[dict]:
    """3 âncoras do PDF (AUDITAR, "Integridade das entregas", item 4): página impressa, primeiras palavras (de 4 a 6,
    as únicas palavras da obra que o kit mostra) e o SHA-256 das 8 palavras seguintes, normalizadas como
    scripts/gerar_site.normalizar_ancora."""
    a = it.get("ancoras_pdf")
    if not (isinstance(a, list) and len(a) == 3 and all(
            isinstance(x, dict) and set(x) == {"pagina", "inicio", "sha256_seguinte"} and str(x["pagina"]).strip()
            and 4 <= len(str(x["inicio"]).split()) <= 6 and re.fullmatch(r"[0-9a-f]{64}", str(x["sha256_seguinte"]))
            for x in a)):
        raise Recusa(f"montagem.yaml: {pid}: ancoras_pdf = 3 itens {{pagina, inicio (4 a 6 palavras), sha256_seguinte}}")
    return [{"pagina": str(x["pagina"]), "inicio": str(x["inicio"]), "sha256_seguinte": str(x["sha256_seguinte"])} for x in a]

def ler_catalogo(checkout: Path, pids: list[str]) -> dict[str, Item]:
    quer = {}
    for pid in pids:
        mod, dec = pid.split("::", 1)
        quer.setdefault(mod, set()).add(dec)
    out = {}
    for d in sorted((checkout / "fields").glob("*/data")):
        nomeados = [r for r in csv.DictReader(gzip.open(d / "named_results.csv.gz", "rt", encoding="utf-8"))
                    if r["module"] in quer and r["declaration"] in quer[r["module"]] and r["kind"] == "theorem"]
        if not nomeados:
            continue
        obras = {w["id"]: w for w in csv.DictReader(io.open(d / "works.csv", encoding="utf-8"))}
        regs = {}
        for linha in gzip.open(d / "results.jsonl.gz", "rt", encoding="utf-8"):
            r = json.loads(linha)
            if r.get("module") in quer:
                regs.setdefault(r["module"], []).append(r)
        for r in nomeados:
            mod, dec = r["module"], r["declaration"]
            pid = f"{mod}::{dec}"
            if pid in out:
                continue
            todos = regs.get(mod, [])
            exatos = [g for g in todos if g.get("relation") == "exactMatch" and g.get("kind") not in TIPOS_NAO_TEOREMA
                      and any(x == dec or x.endswith("." + dec) for x in g.get("declarations", []))]
            out[pid] = Item(pid, mod, dec, d.parent.name, r["title"], int(r["line"] or 0), exatos,
                            candidatas(exatos, todos, obras), obras)
    falta = set(pids) - set(out)
    if falta:
        raise Recusa(f"itens do sorteio que o catálogo não tem: {sorted(falta)[:3]}")
    return out


def _ano(obras: dict, wid: str) -> int | None:
    y = str((obras.get(wid) or {}).get("year") or "")
    return int(y) if y.isdigit() else None


def candidatas(exatos: list[dict], todos: list[dict], obras: dict) -> list[dict]:
    """Regra da fonte, passos 1 e 3: obras `proves` anteriores a 1980 dos registros exactMatch, da mais antiga para
    a mais nova (empate: a primeira na ordem dos registros e, dentro deles, da lista works); obras sem ano não
    entram. Passo 4 (recurso): obras com type = book, anteriores a 1980, citadas com papel proves ou states em
    qualquer registro do mesmo módulo, na ordem dos registros e das listas works."""
    vistos, p1 = set(), []
    for i, g in enumerate(exatos):
        for j, w in enumerate(g.get("works", [])):
            a = _ano(obras, w.get("id"))
            if w.get("role") == "proves" and a is not None and a < ANO_LIMITE and w["id"] not in vistos:
                vistos.add(w["id"])
                p1.append((a, i, j, w["id"]))
    lista = [{"obra": wid, "passo": 1} for *_, wid in sorted(p1)]
    for g in todos:
        for w in g.get("works", []):
            o = obras.get(w.get("id")) or {}
            a = _ano(obras, w.get("id"))
            if (w.get("role") in ("proves", "states") and o.get("type") == "book" and a is not None and a < ANO_LIMITE
                    and w["id"] not in vistos):
                vistos.add(w["id"])
                lista.append({"obra": w["id"], "passo": 4})
    return lista


def nome_teorema(titulo: str) -> str:
    """Passo 0: o título do docstring sem a palavra "theorem" e sem numeração (marcas de negrito tiradas)."""
    # 13/12/2026: números dentro de código (entre crases) são parte do enunciado, não numeração, e ficam; vírgula
    # ou parêntese que sobram de um número tirado (", 1952)" → ")") são limpos.
    partes = titulo.replace("*", "").split("`")
    for k in range(0, len(partes), 2):
        t = partes[k].replace("_", " ")
        t = re.sub(r"\btheorem\b", " ", t, flags=re.I)
        t = re.sub(r"\(\s*[0-9][0-9.]*[a-z]?\s*\)|(?<![\w])[0-9]+(?:\.[0-9]+)*[a-z]?(?![\w])", " ", t)
        partes[k] = t
    t = "`".join(partes)
    t = re.sub(r"\s*,\s*\)", ")", t)
    t = re.sub(r"\(\s*\)", " ", t)
    return re.sub(r"\s+", " ", t).strip(" .:,;-") or titulo.strip()


def descrever_obra(o: dict) -> str:
    partes = [o.get("authors") or "?", o.get("title") or "?", o.get("venue") or "", str(o.get("year") or "?"),
              o.get("type") or ""] + ([f"doi:{o['doi']}"] if o.get("doi") else []) + ([o["link"]] if o.get("link") else [])
    return "; ".join(p for p in partes if p)


# ---------------------------------------------------------------- o arquivo Lean em 91adefe

DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec)\s+)*(?:theorem|lemma)\s+([^\s:({\[]+)")


def arquivo_do_modulo(modulo: str) -> str:
    return modulo.replace(".", "/") + ".lean"


def achar_declaracao(texto: str, decl: str, linha: int) -> int | None:
    """Número (1-based) da linha `theorem`/`lemma` que declara `decl`, procurando a partir da linha do catálogo
    (até 200 linhas adiante)."""
    linhas = texto.split("\n")
    ini = max(linha - 1, 0)
    for i in range(ini, min(len(linhas), ini + 200)):
        m = DECL.match(linhas[i])
        if m:
            nm = m.group(1)
            if nm == decl or nm.endswith("." + decl) or decl.endswith("." + nm):
                return i + 1
    return None


def sem_comentarios(txt: str, estrito: bool = False) -> str:
    out, i, prof = [], 0, 0
    while i < len(txt):
        if txt.startswith("/-", i):
            prof += 1
            i += 2
        elif txt.startswith("-/", i) and (prof or estrito):
            if not prof:
                raise Recusa("trecho começa dentro de um comentário (há '-/' sem '/-'): escolha linhas fora de comentários")
            prof -= 1
            i += 2
        elif prof:
            i += 1
        elif txt.startswith("--", i):
            j = txt.find("\n", i)
            i = len(txt) if j < 0 else j
        else:
            out.append(txt[i])
            i += 1
    linhas = [l.rstrip() for l in "".join(out).split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(linhas)).strip("\n")


def enunciado(texto: str, num: int) -> str | None:
    """Da linha da declaração até o `:=` que abre a prova (profundidade 0 de parênteses), sem comentários."""
    resto = sem_comentarios("\n".join(texto.split("\n")[num - 1:num + 119]))
    prof = 0
    abre, fecha = "([{⟨⦃", ")]}⟩⦄"
    raso = []   # o texto na profundidade 0 (desde 12/12/2026: um `fun` dentro de parênteses, como em
                # `Tendsto (fun n ↦ …)`, não abre um `:=` de profundidade 0 e não deve bloquear o corte)
    for i, ch in enumerate(resto):
        if ch in abre:
            prof += 1
            raso.append(" ")
        elif ch in fecha:
            prof -= 1
            raso.append(" ")
        elif prof == 0 and resto.startswith(":=", i):
            if re.search(r"(?<![\w.])(let|have|show|fun|λ)(?![\w.])", "".join(raso)):
                return None   # um := de let/have no tipo: o corte automático não é confiável (pendência; R1, rodada 2)
            return resto[:i].rstrip() + " := by\n  -- (proof left out of this kit: it is in step 2)"
        elif prof == 0 and resto.startswith("\n  |", i):
            return None
        if ch not in abre and ch not in fecha:
            raso.append(ch if prof == 0 else " ")
    return None


def docstring(texto: str, num: int) -> str:
    """O docstring /-- … -/ logo antes da declaração (pulando linhas de atributo e em branco)."""
    linhas = texto.split("\n")[:num - 1]
    while linhas and (not linhas[-1].strip() or linhas[-1].strip().startswith("@[")):
        linhas.pop()
    bloco = "\n".join(linhas)
    if not bloco.rstrip().endswith("-/"):
        return "(no docstring)"
    ini = bloco.rfind("/--")
    return bloco[ini:].strip() if ini >= 0 else "(no docstring)"


def cabecalho_original(texto: str) -> list[str]:
    """Comentário inicial do arquivo (aviso de copyright/licença, se houver), copiado sem mudança."""
    linhas, out = texto.split("\n"), []
    if linhas and linhas[0].lstrip().startswith("/-") and not linhas[0].lstrip().startswith(("/--", "/-!")):
        for l in linhas[:60]:
            out.append(l)
            if "-/" in l:
                break
        else:
            out = []
    else:
        for l in linhas[:60]:
            if l.startswith("--"):
                out.append(l)
            else:
                break
    # só um aviso de copyright/licença curto; qualquer outra coisa (descrição do arquivo, do teorema) não vai (B1, rodada 2)
    txt = "\n".join(out)
    if not re.search(r"copyright|license|licensed|spdx", txt, re.I) or len(out) > 15 \
            or re.search(r"theorem|lemma|prove|statement|result", txt, re.I):
        return []
    return out


def manifesto(fp: Fonte) -> dict[str, dict]:
    """Pacotes do lake-manifest.json do formal-papers em 91adefe: nome (sem «») -> {rev, url}."""
    b = fp.ler("lake-manifest.json")
    if b is None:
        raise Recusa(f"lake-manifest.json não existe em {FP_COMMIT[:7]}")
    return {str(p["name"]).strip("«»"): {"rev": p.get("rev"), "url": str(p.get("url") or "")}
            for p in json.loads(b.decode("utf-8")).get("packages", [])}


def link_dep(url: str, commit: str, rel: str) -> str:
    base = url[:-4] if url.endswith(".git") else url
    return f"{base}/blob/{commit}/{rel}"


def licenca_dep(dep: Fonte, nome: str) -> str:
    """D2: só Apache-2.0, lida do LICENSE da própria dependência no commit fixado."""
    lic = None
    for cand in ("LICENSE", "LICENSE.txt", "LICENSE.md", "COPYING"):
        lic = dep.ler(cand)
        if lic is not None:
            break
    if lic is None or not re.search(r"Apache License\s*\n?\s*Version 2\.0", lic.decode("utf-8", "replace")):
        raise Recusa(f"montagem.yaml: dependência {nome}: LICENSE não é Apache-2.0 (ou não existe) no commit fixado; "
                     "outra licença exige decisão nova (desvio D2)")
    return "Apache License 2.0"


def trecho(fp: Fonte, spec: str, deps: dict | None = None) -> tuple[str, str, str]:
    """-> (arquivo, corpo sem comentários, cabeçalho da linha do kit). Formas: PaperLib/<arq>.lean:a-b (formal-papers em
    91adefe) e, desde o desvio D2, <pacote>@<commit>:<arq>.lean:a-b (dependência fixada no lake-manifest.json em 91adefe)."""
    m = re.fullmatch(r"(PaperLib/[A-Za-z0-9_/.]+\.lean):([0-9]+)-([0-9]+)", str(spec))
    md = re.fullmatch(r"([A-Za-z0-9_-]+)@([0-9a-f]{40}):([A-Za-z0-9_][A-Za-z0-9_/.-]*\.lean):([0-9]+)-([0-9]+)", str(spec))
    if m and ".." not in m.group(1):
        rel, a, b = m.group(1), int(m.group(2)), int(m.group(3))
        corpo, onde = fp.ler(rel), FP_COMMIT[:7]
        cab = f"-- Context or definition used by the statement: {spec}"
    elif md and ".." not in md.group(3):
        nome, commit, rel, a, b = md.group(1), md.group(2), md.group(3), int(md.group(4)), int(md.group(5))
        man = manifesto(fp)
        if nome not in man:
            raise Recusa(f"montagem.yaml: trecho {spec}: {nome} não está no lake-manifest.json de {FP_COMMIT[:7]} "
                         f"(pacotes: {', '.join(sorted(man))})")
        if man[nome]["rev"] != commit:
            raise Recusa(f"montagem.yaml: trecho {spec}: o commit de {nome} fixado no lake-manifest.json de {FP_COMMIT[:7]} "
                         f"é {man[nome]['rev']}, não {commit}")
        dep = (deps or {}).get(nome)
        if dep is None or dep.commit != commit:
            raise Recusa(f"montagem.yaml: trecho {spec}: a dependência {nome}@{commit[:7]} não foi baixada nesta execução; "
                         "rode de novo (o workflow baixa as dependências citadas em trechos_extra)")
        corpo, onde = dep.ler(rel), f"{nome}@{commit[:7]}"
        lic = licenca_dep(dep, nome)
        cab = (f"-- Context or definition used by the statement: {spec}\n"
               f"-- (dependency {nome}, pinned in lake-manifest.json of {FP_REPO} at {FP_COMMIT[:7]}: "
               f"{link_dep(man[nome]['url'], commit, rel)}#L{a}-L{b}; {lic}, per the LICENSE of that repository)")
    else:
        raise Recusa(f"montagem.yaml: trecho_extra fora do formato PaperLib/<arquivo>.lean:<início>-<fim> ou "
                     f"<pacote>@<commit>:<arquivo>.lean:<início>-<fim>: {spec!r}")
    if corpo is None or not (1 <= a <= b) or b - a > 300:
        raise Recusa(f"montagem.yaml: trecho {spec} não existe em {onde} (ou tem mais de 300 linhas)")
    linhas = corpo.decode("utf-8").split("\n")
    if b > len(linhas):
        raise Recusa(f"montagem.yaml: trecho {spec} passa do fim do arquivo")
    corpo_t = "\n".join(linhas[a - 1:b])
    if corpo_t.count("/-") != corpo_t.count("-/"):
        raise Recusa(f"montagem.yaml: trecho {spec} corta um comentário ao meio: escolha linhas fora de comentários")
    return rel, sem_comentarios(corpo_t, estrito=True), cab


# ---------------------------------------------------------------- gerar

def verificar_sorteio(cfg: Cfg) -> dict:
    c = cfg.sd_cfg
    meta = {f"catalogo/{p.relative_to(c.checkout)}": p for p in sorted((c.checkout / "fields").glob("*/data/*"))
            if p.name in ("named_results.csv.gz", "results.jsonl.gz", "works.csv", "megatheorems.csv")}
    return kc.verificar_sorteio(cfg.raiz, sd, c, cfg.sha256_sorteio_drand, PAP01_REAL / "sorteio-ferramentas" / "sorteio_drand.py",
                                meta, cfg.exigir_main, N, cfg.log)


def gerar(cfg: Cfg) -> dict:
    sorteio = verificar_sorteio(cfg)
    montagem = kc.ler_montagem(cfg.pap / "montagem.yaml", PERMITIDOS, MOTIVOS_MANUAIS)
    entrada = yaml.safe_load((cfg.raiz / ENT_REL).read_text(encoding="utf-8"))
    estender = lambda: kc.ordem_alem(cfg.sd_cfg.sortear, cfg.sd_cfg.checkout, sorteio["semente"], sorteio["ordem"])
    toda = estender()
    cat = ler_catalogo(cfg.sd_cfg.checkout, toda)
    if cfg.fp is None:
        cfg.log.append("aviso: formal-papers não disponível nesta execução; os itens ficam pendentes (nunca descartados)")
    textos: dict[str, str | None] = {}

    def texto_lean(pid: str) -> str | None:
        if pid not in textos:
            b = cfg.fp.ler(arquivo_do_modulo(cat[pid].modulo)) if cfg.fp else None
            textos[pid] = b.decode("utf-8") if b is not None else None
        return textos[pid]

    def falha_auto(pid):
        if cfg.fp is None:
            return None
        t = texto_lean(pid)
        if t is None or achar_declaracao(t, cat[pid].decl, cat[pid].linha) is None:
            return "declaracao_ausente", (f"{MOTIVOS_AUTO['declaracao_ausente']} ({arquivo_do_modulo(cat[pid].modulo)}, "
                                          f"linha {cat[pid].linha} do catálogo)")
        return None

    def conferir_manual(d):
        if d["motivo"] == "sem_enunciado":
            it = montagem["itens"].get(d["id"]) or {}
            puladas = [x.get("obra") for x in it.get("obras_puladas") or [] if isinstance(x, dict)]
            if puladas != [x["obra"] for x in cat[d["id"]].candidatas]:
                raise Recusa(f"descarte de {d['id']} por (c): antes, todas as obras candidatas da regra da fonte têm de "
                             "estar puladas, na ordem, com motivo e registro, em montagem.yaml (obras_puladas)")

    ativos, subs = kc.escolher_ativos(
        raiz=cfg.raiz, ordem=sorteio["ordem"], n=N, estender=estender,
        com_leitura={a["id"] for a in entrada.get("afirmacoes") or [] if a.get("auditorias")},
        falha_auto=falha_auto, descartes=montagem["descartes"], motivos_manuais=MOTIVOS_MANUAIS,
        conferir_manual=conferir_manual, entrada_rel=ENT_REL, reg_rel=REG_REL)

    modelo = cfg.pap / "kit-modelo"
    saida = cfg.pap / "kits"
    novo: dict[Path, bytes] = {}
    kits_site, afirmacoes, relatorio = [], [], []
    contagem: dict[str, int | None] = {}   # palavras do enunciado clássico por kit (ITENS.md, seção "Limite de ~150 palavras")
    for pid, af, pos in ativos:
        item = cat[pid]
        it = montagem["itens"].get(pid) or {}
        kid = f"PAP-01-{af}"
        pasta = saida / kid
        base = f"analises/PAP-01/kits/{kid}"
        pend, nome = [], nome_teorema(item.titulo)
        rel_fp = arquivo_do_modulo(item.modulo)
        lk = kc.link(Fonte(FP_REPO, FP_COMMIT, None, None), rel_fp)

        # Lean
        t = texto_lean(pid)
        num = achar_declaracao(t, item.decl, item.linha) if t else None
        enun = enunciado(t, num) if num else None
        if cfg.fp is None:
            pend.append("formal-papers não baixado nesta execução: rode de novo")
        elif enun is None:
            pend.append(f"o gerador não conseguiu separar o enunciado da prova em {rel_fp}:{num} (montagem à mão não "
                        "está prevista: decidir com auditoria cega e desvio datado)")
        extras = []
        if cfg.fp is not None:
            for spec in it.get("trechos_extra") or []:
                arq_t, corpo_t, cab_t = trecho(cfg.fp, spec, cfg.deps)
                fim_t = int(str(spec).rsplit("-", 1)[1])
                if "@" not in str(spec) and arq_t == rel_fp and num and fim_t >= num:
                    raise Recusa(f"montagem.yaml: {pid}: trecho_extra {spec} chega à linha da declaração ({num}) ou passa dela: "
                                 "o enunciado sai do próprio gerador e a prova não pode ir à etapa 1")
                # 12/12/2026: uma definição de dado cujo corpo é só `by classical exact <termo>` (cabeçalho numa linha,
                # `def`/`noncomputable def`) não é prova; qualquer outro `by` continua recusado
                corpo_chk = re.sub(r"(?m)^(\s*(?:@\[[^\]]*\]\s*)*(?:noncomputable\s+)?def\s[^\n]*?):=\s*by\s*\n?\s*classical\s+exact\b",
                                   r"\1:=", corpo_t)
                if re.search(r"(?m)^\s*(?:@\[[^\]]*\]\s*)*(?:(?:private|protected|noncomputable|nonrec|scoped)\s+)*(?:theorem|lemma|example|instance|abbrev\s+\S+\s*:\s*Prop)\b", corpo_t) \
                        or re.search(r":=\s*by\b|\bby\s*$|⟨\s*by\b", corpo_chk, re.M):
                    raise Recusa(f"montagem.yaml: {pid}: trecho_extra {spec} contém theorem/lemma/example/instance ou uma prova "
                                 "(`by`): só contexto e definições")
                extras.append((cab_t, arq_t, corpo_t))
        if len(extras) > 12:
            raise Recusa(f"montagem.yaml: {pid}: mais de 12 trechos_extra")
        if "trechos_extra" not in it:
            pend.append("trechos_extra (contexto e definições do PaperLib que o enunciado usa e não estão na Mathlib; "
                        "lista vazia se não houver) em montagem.yaml")
        arq_lean = f"{kid}-lean-statement.lean.txt"
        lean_txt = "\n".join([
            f"-- Statement of {item.decl} (module {item.modulo}) from {FP_REPO}, commit {FP_COMMIT},",
            f"-- file {rel_fp}" + (f", line {num}" if num else "") + f": {lk}" + (f"#L{num}" if num else ""),
            "-- Copyright 2026 Google LLC and contributors. Apache License 2.0, https://www.apache.org/licenses/LICENSE-2.0",
            "-- Comments and docstrings removed and the proof left out by the Faros kit generator; these header lines are Faros's.",
            ] + ([f"-- Original header of {rel_fp}, unchanged:"] + cabecalho_original(t) if t and cabecalho_original(t) else [])
            + [""] + [f"{cab}\n{body}\n" for cab, _, body in extras]
            + [enun or PENDENTE]) + "\n"
        # obra (regra da fonte)
        cands = item.candidatas
        puladas = it.get("obras_puladas") or []
        if not isinstance(puladas, list) or any(not isinstance(x, dict) or set(x) != {"obra", "motivo", "registro"}
                                                or x["motivo"] not in ("sem_enunciado", "nao_obtida")
                                                or len(str(x["registro"]).strip()) < 20 for x in puladas):
            raise Recusa(f"montagem.yaml: {pid}: obras_puladas = lista de {{obra, motivo (sem_enunciado|nao_obtida), registro}}")
        ids_p = [x["obra"] for x in puladas]
        if ids_p != [c["obra"] for c in cands[:len(ids_p)]]:
            raise Recusa(f"montagem.yaml: {pid}: obras_puladas tem de seguir a ordem da regra da fonte "
                         f"({', '.join(c['obra'] for c in cands)})")
        devida = cands[len(ids_p)]["obra"] if len(ids_p) < len(cands) else None
        obra = it.get("obra")
        if obra is not None and obra != devida:
            raise Recusa(f"montagem.yaml: {pid}: a obra pela regra da fonte é {devida!r} (a primeira candidata não "
                         f"pulada), não {obra!r}")
        if it.get("original") and not str(it["original"]).startswith("https://"):
            raise Recusa(f"montagem.yaml: {pid}: original precisa ser um link https (DOI ou página da obra)")
        enc = str(it.get("enunciado_classico") or "").strip()
        ref = str(it.get("referencia") or "").strip()
        # 15/12/2026, ~10h (desvio D6, item j; auditorias GPT R6 e Sabiá R7): no kit longo a transcrição sai do
        # repositório público; ficam o SHA-256 dela (UTF-8, como estava no campo) e a contagem de palavras do gerador.
        sha_enc = str(it.get("enunciado_classico_sha256") or "").strip()
        if sha_enc:
            if enc or not re.fullmatch(r"[0-9a-f]{64}", sha_enc) or not isinstance(it.get("palavras"), int) \
                    or it["palavras"] <= MAX_PALAVRAS:
                raise Recusa(f"montagem.yaml: {pid}: enunciado_classico_sha256 só no lugar da transcrição, com palavras "
                             f"(inteiro) acima de {MAX_PALAVRAS}")
            enc = "x " * it["palavras"]  # só para a contagem: nada da obra vai ao kit longo
        passo = str(it.get("passo") or "")
        if not obra:
            pend.append("obra (regra da fonte): " + (f"a devida é {devida}" if devida else "candidatas esgotadas: falha (c)"))
        if not enc or not ref:
            pend.append("enunciado_classico e referencia (autor, título, ano, número do enunciado ou página)")
        if passo not in ("i", "ii", "iii"):
            pend.append("passo (i, ii ou iii) da regra da fonte, passo 2")
        elif passo in ("ii", "iii") and len(str(it.get("por_que_nao_passos_anteriores") or "").strip()) < 20:
            pend.append("por_que_nao_passos_anteriores (passo 2 vai na ordem i, ii, iii: por que os anteriores não serviram)")
        elif passo == "iii" and len(str(it.get("identificacao_cega") or "").strip()) < 20:
            pend.append("identificacao_cega (passo iii: quem identificou o enunciado vendo só o nome e a obra, e onde está o registro)")
        contagem[kid] = len(enc.split()) if enc else None
        longo = len(enc.split()) > MAX_PALAVRAS
        if longo and not str(it.get("fonte_aberta") or "").startswith("https://"):
            pend.append(f"enunciado com mais de {MAX_PALAVRAS} palavras: o kit dá só a referência e precisa de fonte_aberta (https)")
        # 13/12/2026 (teste do autor no ChatGPT com o A3): a IA não abre o link (a editora bloqueia acesso automático) e
        # navegar quebraria a leitura cega. Num kit longo, a PESSOA abre a fonte aberta, baixa o PDF e anexa; o kit diz
        # onde está o enunciado: o trecho da referência depois do último ": " (enunciado e página).
        onde = ref.rsplit(": ", 1)[1].strip() if (longo and ": " in ref) else ""
        if longo and not re.search(r"\bpp?\.\s*\d", onde):
            pend.append("kit longo: a referencia tem de terminar com ': <onde está o enunciado, com a página (p. N)>', que o kit "
                        "mostra a quem baixa o PDF")
        arq_cl = f"{kid}-classical-statement.txt"
        # 13/12/2026 (tarde, pedido do autor e ressalvas 3 e 4 da auditoria do A6): no kit longo nada é transcrito, então o
        # arquivo não diz "quoted from" nem "Short quotation"; e as páginas da referência são as impressas no periódico.
        cl_txt = ((f'Classical statement of "{nome}", quoted from: {ref or PENDENTE}'
                   + (f" (edition: {it['edicao']})" if it.get("edicao") else "") + "\n"
                   "(Short quotation of the statement only, for study and criticism: Brazilian Law 9.610/1998, art. 46, III; "
                   "fair use in the US. Not under the CC BY 4.0 of the Faros documents.)\n\n") if not longo else
                  (f'Reference for the classical statement of "{nome}": {ref or PENDENTE}'
                   + (f" (edition: {it['edicao']})" if it.get("edicao") else "") + "\n"
                   "(Nothing from the work is transcribed in this file.)\n\n"))
        cl_txt += (f"The statement is longer than about {MAX_PALAVRAS} words and is not transcribed here. It is in the PDF of the work, "
                     f"which the person downloads from {it.get('fonte_aberta')} and attaches to the chat (statement and definitions: "
                     f"{onde or PENDENTE}; {PAGINAS_EN}). The attached PDF is the only source for the statement. The assistant does not "
                     "open this link or any web page: the internet stays off.\n"
                     if longo else (enc or PENDENTE) + "\n")
        cl_txt += ((f"\n[Notation note added by the kit, not part of the quotation and without interpretation: {it['nota_notacao']}]\n"
                     if it.get("nota_notacao") else ""))
        # etapa 2
        anot = json.dumps([{**{k: g.get(k) for k in ("relation", "kind", "note", "declarations")},
                            "works": [{**w, "work": descrever_obra(item.obras.get(w.get("id")) or {})} for w in g.get("works", [])]}
                           for g in item.exatos], ensure_ascii=False, indent=1)
        doc = docstring(t, num) if (t and num) else PENDENTE
        if not str(it.get("axiomas") or "").strip():
            pend.append("axiomas (resultado de #print axioms no commit 91adefe, com o link do log)")
        campos1 = {"ITEM": af, "DECLARACAO": item.decl, "ARQUIVO_LEAN_FP": rel_fp, "COMMIT_FP": FP_COMMIT[:7],
                   "NOTA_ANEXO": f"The statement is pasted at the end of this message, as {arq_lean}.",
                   "NOME": nome, "REFERENCIA": ref or PENDENTE, "ARQUIVO_CLASSICO": arq_cl, "LINK_LEAN": lk,
                   "TEMPO_ESTIMADO": TEMPO["en"]}
        # 12/12/2026 (ressalva 1 da auditoria do A3): acima de ~150 palavras o enunciado não é transcrito; o Text-1, o
        # GUIDE e o requisito dizem isso. Abaixo, o texto é o de antes, byte a byte (os códigos dos kits curtos não mudam).
        # 13/12/2026: no kit longo a fonte vai num PDF que a pessoa baixa e anexa; a IA não usa a internet; sem o PDF
        # legível, responde só SOURCE PDF MISSING ("falta o PDF da fonte"), que não é voto (AUDITAR, item 11).
        if longo:
            campos1.update({
                "CLASSICO_FRASE": f"whose statement is in the original work (it is longer than about {MAX_PALAVRAS} words, so it is not transcribed here)",
                "CLASSICO_ONDE": (f"{arq_cl}, pasted at the end of this message, gives only the reference. The statement and the definitions "
                                  "it uses are in the PDF of the work, which I have attached to this message as a real file (it is not "
                                  "pasted), at the place given in the reference above (" + PAGINAS_EN + "). That PDF is the only source for the "
                                  "classical statement: read the statement and the definitions only there. Do not use the internet: do not "
                                  "search and do not open any link or web page in this step, including the links in the files. If the PDF "
                                  "of the work is not attached, or you cannot read the statement in it, answer only the line "
                                  f"\"{FALTA_PDF}\" (after the RECEIPT block, if this message asks for one) and nothing else: no "
                                  "analysis and no VERDICT line. That answer is not a vote; the person will redo it in a new chat."),
                # 13/12/2026 (tarde): sem "Exception" logo depois de "busca desligada", que podia ser lido como licença para navegar
                "GUIA_FONTE": (f" The internet stays off in this kit too. In this kit the classical statement is longer than about "
                               f"{MAX_PALAVRAS} words and is not transcribed; its only source is the PDF of the work, which you attach. "
                               f"Before step 3, you (not the assistant) open {it.get('fonte_aberta') or PENDENTE} in your own browser, "
                               f"download the PDF of the work (the statement is at: {onde or PENDENTE}; {PAGINAS_EN}) and attach it to "
                               "the chat together with the rest. If the assistant answers only "
                               f"\"{FALTA_PDF}\", that is not a vote: start again in a new chat with the PDF attached."),
                "MATERIAIS_EXTRA": " and the PDF of the work attached to this message, which is the only source for the classical statement",
                "GUIA_CLASSICO": "Classical statement: cited by reference only (nothing from the work is transcribed in this kit)."})
        else:
            campos1.update({"CLASSICO_FRASE": "whose statement is transcribed below from the original work",
                            "CLASSICO_ONDE": f"The transcription is in {arq_cl}, pasted at the end of this message.",
                            "GUIA_FONTE": "", "MATERIAIS_EXTRA": "",
                            "GUIA_CLASSICO": ("Classical statement: quoted for study and criticism (Brazilian Law 9.610/1998, art. 46, III; "
                                              "fair use in the US); not under the CC BY 4.0 of the Faros documents.")})
        campos2 = {"COMMIT_CAT": CAT_COMMIT[:7], "ARQUIVO_RESULTS": f"fields/{item.campo}/data/results.jsonl.gz",
                   "ANOTACAO": anot, "DOCSTRING": doc, "LINK_PROVA": f"{lk}#L{num}" if num else PENDENTE,
                   "AXIOMAS": str(it.get("axiomas") or PENDENTE),
                   "PONTOS_REFUTA": "if there are any, they are at the end of this text"}
        if str(it.get("pontos_refuta") or "").strip():   # fora do kit e do código (o site acrescenta à etapa 2)
            novo[cfg.pap / "pontos-refuta" / f"{kid}.txt"] = (str(it["pontos_refuta"]).strip() + "\n").encode()
        t1 = kc.preencher((modelo / "Text-1-to-paste.txt").read_text(encoding="utf-8"), campos1)
        t2 = kc.preencher((modelo / "Text-2-to-paste.txt").read_text(encoding="utf-8"), {**campos1, **campos2})
        guia = kc.preencher((modelo / "GUIDE.md").read_text(encoding="utf-8"), campos1)
        sinais = [x for x in (doc if doc not in ("(no docstring)", PENDENTE) else "",
                              *[str(g.get("note") or "") for g in item.exatos], str(it.get("axiomas") or ""),
                              str(it.get("pontos_refuta") or "")) if len(x) >= 12]
        sinais += [x.strip() for x in doc.split("\n") if len(x.strip()) >= 25 and doc not in ("(no docstring)", PENDENTE)]
        sinais += ["exactMatch", "closeMatch"]
        if t and num and enun:   # a prova: linhas depois do := até a próxima declaração (no máximo 80)
            depois = t.split("\n")[num:num + 80]
            for l in depois:
                # a prova acaba na próxima declaração ou na primeira linha de nível 0 depois dela (end/section/variable…:
                # contexto, que pode ir nos trechos_extra; 12/12/2026)
                if DECL.match(l) or (l[:1].strip() and not l.startswith(("·", "|", "<;>"))):
                    break
                if len(l.strip()) >= 20 and l.strip() not in enun:
                    sinais.append(l.strip())
        kc.sinais_vazamento([("Text 1", t1), ("GUIDE", guia), (".lean colado", lean_txt), ("enunciado clássico", cl_txt)],
                            sinais, kid)
        novo[pasta / "Text-1-to-paste.txt"] = t1.encode()
        novo[pasta / "Text-2-to-paste.txt"] = t2.encode()
        novo[pasta / "GUIDE.md"] = guia.encode()
        novo[pasta / arq_lean] = lean_txt.encode()
        novo[pasta / arq_cl] = cl_txt.encode()
        notice = cfg.fp.ler("NOTICE") if cfg.fp else None
        if notice is not None:
            novo[pasta / "NOTICE-formal-papers.txt"] = notice
        # regra da fonte, passo 5: o kit registra as obras candidatas, o que foi pulado e por quê, o passo usado
        rf = [f"# PAP-01-{af}: regra da fonte (pré-registro, seção 5), registro do kit", "",
              f"Item: {pid}. Título no catálogo: {item.titulo!r}. Nome pela regra 0: {nome!r}.", "",
              "Obras candidatas, na ordem (passo 1, depois o recurso do passo 4), calculadas pelo gerador só com o catálogo:"]
        rf += [f"{i}. `{c['obra']}` (passo {c['passo']}): {descrever_obra(item.obras.get(c['obra']) or {})}" for i, c in enumerate(cands, 1)] or ["(nenhuma)"]
        rf += ["", "Puladas (montagem.yaml):"] + [f"- `{x['obra']}`: {x['motivo']}; registro: {x['registro']}" for x in puladas] + (["- nenhuma"] if not puladas else [])
        ob_rf = item.obras.get(obra) or {} if obra else {}
        orig_rf = (str(it.get("original") or "") or (f"https://doi.org/{ob_rf['doi']}" if ob_rf.get("doi") else "")
                   or (ob_rf.get("link") if str(ob_rf.get("link") or "").startswith("https://") else "")
                   or (f"https://github.com/{CAT_REPO}/blob/{CAT_COMMIT}/fields/{item.campo}/data/works.csv" if obra else ""))
        ed_rf = (f"Edição registrada: {it['edicao']}." if it.get("edicao") else
                 "Edição: nenhuma registrada à parte (campo `edicao` vazio; pela seção 5, passo 2, vale a do ano no catálogo"
                 + (f", {ob_rf.get('year')}" if ob_rf.get("year") else "") + "; a auditoria cega do kit confere).")
        or_rf = (f"Original (campo `original`): {it['original']}." if it.get("original") else
                 f"Original: campo `original` vazio; a afirmação usa {orig_rf or PENDENTE} (cálculo da seção 8).")
        rf += ["", f"Obra do kit: `{obra or PENDENTE}`. Passo 2 usado: {passo or PENDENTE}."
               + (f" Por que não os passos anteriores: {it.get('por_que_nao_passos_anteriores')}" if passo in ("ii", "iii") else "")
               + (f" Identificação cega (passo iii): {it.get('identificacao_cega')}" if passo == "iii" else ""),
               f"Referência: {ref or PENDENTE}. {ed_rf} {or_rf}"
               + (f" Fonte aberta para o leitor (enunciado acima de {MAX_PALAVRAS} palavras): {it['fonte_aberta']}." if longo and it.get("fonte_aberta") else ""), ""]
        novo[pasta / "REGRA-DA-FONTE.md"] = ("\n".join(rf) + "\n").encode()
        cadeia = kc.cadeia(pid, subs)
        sub = {"pt": nome[:80], "en": nome[:80]}
        k = {"id": kid, "entrada": "PAP-01", "afirmacao": af, "subtitulo": sub, "tempo": TEMPO, "python": False,
             "colar_tudo": True,
             **({"fonte_pdf": {"link": str(it.get("fonte_aberta") or ""), "onde": onde, "falta": FALTA_PDF,
                               **({"ancoras": ancoras_pdf(it, pid)} if it.get("ancoras_pdf") else {})}} if longo else {}),
             "requisito": ({"pt": "qualquer assistente (ChatGPT, Claude ou Gemini). Não roda código: ele lê um enunciado em Lean e um enunciado clássico transcrito da obra e diz se dizem a mesma coisa. Os textos deste kit são em inglês (é o texto votado). Busca e execução de código desligadas até a etapa 1 terminar.",
                           "en": "any assistant (ChatGPT, Claude or Gemini). No code to run: it reads a Lean statement and a classical statement transcribed from the work and says whether they say the same thing. Search and code execution off until step 1 ends."}
                           if not longo else
                           {"pt": f"qualquer assistente que aceite um PDF anexado (ChatGPT, Claude ou Gemini). Não roda código: ele lê um enunciado em Lean e o enunciado clássico na própria obra, num PDF que você baixa pelo link do kit e anexa à conversa (o enunciado passa de ~{MAX_PALAVRAS} palavras e não é transcrito), e diz se dizem a mesma coisa. Os textos deste kit são em inglês (é o texto votado). Busca e execução de código desligadas até a etapa 1 terminar: a IA não abre link nenhum.",
                            "en": f"any assistant that accepts an attached PDF (ChatGPT, Claude or Gemini). No code to run: it reads a Lean statement and the classical statement in the work itself, in a PDF that you download from the kit's link and attach to the chat (the statement is longer than about {MAX_PALAVRAS} words and is not transcribed), and says whether they say the same thing. Search and code execution off until step 1 ends: the assistant opens no link."}),
             "roteiro": f"{base}/GUIDE.md",
             "etapa1": {"arquivos": [f"{base}/{arq_lean}", f"{base}/{arq_cl}"], "texto": {"arquivo": f"{base}/Text-1-to-paste.txt"}},
             "etapa2": {"arquivos": [], "texto": {"arquivo": f"{base}/Text-2-to-paste.txt"}},
             "voto": {"pt": "O voto é o veredito da etapa 1. A etapa 2 só acrescenta observações.",
                      "en": "The vote is the verdict of step 1. Step 2 only adds remarks."}}
        k["en"] = {"roteiro": k["roteiro"], "etapa1": json.loads(json.dumps(k["etapa1"])), "etapa2": json.loads(json.dumps(k["etapa2"]))}
        codigo = kc.montar_pasta_kit(novo, pasta, cadeia, k)
        p_aud = kc.pendencia_auditoria(cfg.raiz, "analises/PAP-01/kits-auditoria", str(it.get("auditoria_kit") or "").strip(),
                                       kid, codigo, cadeia)
        if p_aud:
            pend.append(p_aud)
        pronto = not pend
        if not pronto:
            k["sem_kit"] = True
        kits_site.append(k)
        if num and enun and obra and enc and ref:
            ob = item.obras.get(obra) or {}
            orig = (str(it.get("original") or "") or (f"https://doi.org/{ob['doi']}" if ob.get("doi") else "")
                    or (ob.get("link") if str(ob.get("link") or "").startswith("https://") else "")
                    or f"https://github.com/{CAT_REPO}/blob/{CAT_COMMIT}/fields/{item.campo}/data/works.csv")
            afirmacoes.append((af, {
                "id": af,
                "texto": f"O enunciado de `{item.decl}` em `{item.modulo}` no commit 91adefe diz o que o {nome} ({ref}) diz.",
                "evidencia": (f"Item {pid}, posição {pos} do sorteio (analises/PAP-01/sorteio/sorteio.txt). Kit em {base}/. "
                              "Decidida só por leituras cegas leitura_fidelidade com quórum (PROTOCOLO, Leituras de fidelidade)."),
                "nivel": "V0", "estado": "registrada", "auditorias": [],
                "fidelidade": {"formal": lk, "original": orig, "trecho": f"linha {num} do .lean; {ref}; edição: {it.get('edicao') or 'a do ano no catálogo'}", "prazo": PRAZO},
            }))
        relatorio.append((af, pid, pos, pronto, pend, codigo, nome, item))

    txt_novo, entrada = kc.trocar_afirmacoes((cfg.raiz / ENT_REL).read_text(encoding="utf-8"), entrada, afirmacoes)
    novo[cfg.raiz / ENT_REL] = txt_novo.encode()

    md = ["# PAP-01: itens e kits (gerado por kits-ferramentas/gerar_kits.py; não editar à mão)", "",
          f"Sorteio: analises/PAP-01/sorteio/ (semente {sorteio['semente']}), conferido de novo nesta execução:", ""]
    md += [f"- {x}" for x in cfg.log] + ["", "## Itens ativos", "",
                                          "| Afirmação | Item (módulo::declaração) | Posição | Kit no site | Pendências |", "|---|---|---|---|---|"]
    for af, pid, pos, pronto, pend, codigo, nome, item in relatorio:
        md.append(f"| {af} | {pid} | {pos} | {'pronto' if pronto else 'em preparação'} | {'; '.join(pend) or '—'} |")
    md += ["", "## Por item: nome (passo 0), obras candidatas da regra da fonte e código de auditoria", ""]
    for af, pid, pos, pronto, pend, codigo, nome, item in relatorio:
        md += [f"### PAP-01-{af}: {pid}", "", f"- Declaração achada pelo gerador: {arquivo_do_modulo(item.modulo)}, linha "
               f"{(achar_declaracao(textos.get(pid) or '', item.decl, item.linha) or 'não achada / formal-papers ausente')} (a auditoria confere que é a declaração certa).",
               f"- Título no catálogo: {item.titulo!r}; nome pela regra 0: {nome!r} (a auditoria confere).",
               f"- Arquivo: {arquivo_do_modulo(item.modulo)}, linha {item.linha} do catálogo; campo {item.campo}.",
               f"- Código de auditoria do kit: {codigo}", "- Obras candidatas, na ordem (passo 1, depois o recurso do passo 4):"]
        md += [f"  {i}. `{c['obra']}` (passo {c['passo']}): {descrever_obra(item.obras.get(c['obra']) or {})}"
               for i, c in enumerate(item.candidatas, 1)] or ["  (nenhuma: falha (c))"]
        md.append("")
    md += ["## Campos que o pré-registro deixa para quem monta (montagem.yaml) e que a auditoria cega do kit confere", "",
           "- `passo` e a escolha do enunciado dentro da obra (passo 2: i, ii ou iii), `identificacao_cega` no passo iii;",
           "- `enunciado_classico` (transcrição), `referencia`, `edicao` (se não for a do `year`), `nota_notacao` (opcional);",
           "- `obras_puladas` (obra, motivo `sem_enunciado` ou `nao_obtida`, registro das tentativas);",
           "- `trechos_extra` (contexto e definições do PaperLib usados pelo enunciado; o gerador copia sem comentários);",
           "- `axiomas` (#print axioms no commit 91adefe, com o link do log) e `original` (DOI ou link da obra; sem ele, o works.csv);",
           "- `pontos_refuta` (etapa 2, depois de um refuta válido) e `auditoria_kit`.", "",
           "## Limite de ~150 palavras (seção 3)", "",
           "O pré-registro diz \"~150 palavras\" sem fixar a borda nem a regra de contagem. Contagem usada pelo gerador desde 09/12/2026: "
           "sequências separadas por espaço em branco no `enunciado_classico` (fórmulas e números contam como as palavras em que o "
           "espaço as divide); acima de 150, o kit dá só a referência e pede `fonte_aberta`. Nenhum item sai por isso sem decisão "
           "explícita registrada. Itens com transcrição entre 120 e 180 palavras (perto da borda) ficam declarados aqui:", ""]
    perto = [(k, n) for k, n in contagem.items() if n is not None and 120 <= n <= 180]
    md += [f"- {k}: {n} palavras ({'acima de 150: só referência + fonte_aberta' if n > MAX_PALAVRAS else 'até 150: transcrito no kit'}; "
           "perto da borda, declarado)" for k, n in perto] or [
        "- nenhum" + (" (nenhum item tem transcrição ainda: " + ", ".join(k for k, n in contagem.items() if n is None) + ")"
                      if any(n is None for n in contagem.values()) else "")]
    md += ["", "## Substituições (seção 5; a auditoria cega do kit julga cada uma)", ""]
    md += [f"- {s['afirmacao']} {s['saiu']} saiu: {s['texto']} [motivo `{s['motivo']}`]. Entrou {s['entrou']} "
           f"(posição {s['posicao_nova']} da ordem), como {s['afirmacao_nova']}." for s in subs] or ["- nenhuma"]
    md += ["", "Ids sorteados (amostra, na ordem): " + ", ".join(sorteio["ordem"][:N]) + "."]
    novo[saida / "ITENS.md"] = ("\n".join(md) + "\n").encode()
    novo[cfg.raiz / REG_REL] = kc.registro_json(subs)
    cab = ("# Gerado por analises/PAP-01/kits-ferramentas/gerar_kits.py (workflow pap01-kits.yml); não editar à mão.\n"
           "# O gerar_site.py junta estes kits aos do site/kits.yaml. sem_kit: true = kit em preparação.\n")
    novo[cfg.raiz / "site" / "kits-pap01.yaml"] = (cab + yaml.safe_dump({"kits": kits_site}, allow_unicode=True,
                                                                         sort_keys=False, width=1000)).encode()
    for d in (saida, cfg.pap / "pontos-refuta"):
        if d.exists():
            shutil.rmtree(d)
    for p, c in novo.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(c)
    return {"ativos": ativos, "substituicoes": subs, "relatorio": relatorio, "log": cfg.log}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--catalogo", required=True, type=Path)
    ap.add_argument("--fp", type=Path)
    ap.add_argument("--deps", type=Path, help="pasta com um clone parcial por dependência citada em trechos_extra (D2)")
    args = ap.parse_args()
    if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("GITHUB_REF") != "refs/heads/main":
        sys.exit("RECUSADO: o gerador real só roda no GitHub Actions, na main (os testes usam um sorteio falso)")
    raiz = PAP01_REAL.parent.parent
    fp = kc.fonte_git(args.fp, FP_REPO, FP_COMMIT) if args.fp else None
    cfg = Cfg(raiz, sd.config_real(args.catalogo.resolve()), SHA256_SORTEIO_DRAND, True, fp)
    if fp and args.deps and args.deps.is_dir():
        man = manifesto(fp)
        for d in sorted(args.deps.iterdir()):
            if d.name in man and man[d.name]["rev"]:
                cfg.deps[d.name] = kc.fonte_git(d, d.name, man[d.name]["rev"])
    try:
        res = gerar(cfg)
    except Recusa as e:
        print("\n".join(cfg.log))
        sys.exit(f"RECUSADO: {e}")
    print("\n".join(res["log"]))
    for af, pid, pos, pronto, pend, *_ in res["relatorio"]:
        print(f"{af}\t{pid}\tposição {pos}\t{'pronto' if pronto else 'em preparação: ' + '; '.join(pend)}")
    for s in res["substituicoes"]:
        print(f"substituição: {s['saiu']} → {s['entrou']} ({s['motivo']})")


if __name__ == "__main__":
    main()
