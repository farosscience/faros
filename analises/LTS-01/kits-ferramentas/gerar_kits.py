#!/usr/bin/env python3
"""LTS-01: monta os kits de leitura a partir do sorteio arquivado (pré-registro v0.3, seções 5, 6 e 11).

Escrito em 09/12/2026, antes do sorteio. Só roda no Actions, na main (workflow lts01-kits.yml); os testes
usam um sorteio falso (rodada 1000, lista de mentira) num diretório temporário.

O que faz, nesta ordem, e para no primeiro problema sem escrever nada:
  1. confere o sorteio arquivado em analises/LTS-01/sorteio/ (recusa se a pasta não existir):
     SHA256SUMS de todos os arquivos; o sorteio_drand.py com o SHA-256 registrado antes da rodada;
     GITHUB_REF=refs/heads/main no verificacao.txt; refaz a verificação da assinatura BLS a partir das
     respostas brutas arquivadas, com as duas implementações (py_ecc e drand-client) e o controle
     negativo; randomness = SHA-256(assinatura); roda de novo o sortear.py pré-registrado e exige
     saída idêntica, byte a byte, ao sorteio.txt;
  2. lê analises/LTS-01/montagem.yaml (o que quem monta os kits preencheu: a linha da entrada da OEIS,
     a data de corte, campos da etapa 2, o relatório da auditoria cega de cada kit e as substituições);
  3. decide os itens ativos SEM escolha: os 10 primeiros da ordem do sorteio, menos os descartados;
     cada descarte entra o próximo da ordem (reserva; além do 50º, a mesma conta, SHA-256(semente + id)).
     Descarte automático só por falha objetiva que o próprio gerador confere (o .lean não existe no
     commit fixado; não há prova em proofs/ no commit fixado). Descarte à mão (a entrada da OEIS não
     abre; a conjectura não se identifica de modo único) só com um dos motivos da seção 5, justificativa
     e data, só de um item ATIVO naquele momento (não dá para pular um item da reserva antes da vez) e
     só se o item ainda não tem nenhuma leitura. Cada substituição vai para analises/LTS-01/kits/ITENS.md,
     e a auditoria cega do kit a julga;
  4. monta 1 kit por item ativo a partir do kit-modelo (Texto 1 com o .lean colado, e por isso com o
     RECIBO do site; Texto 1b; Texto 2 só com os campos da etapa 2), cria as afirmações de fidelidade em
     entries/LTS-01.yaml (só para itens com a linha e a data de corte preenchidas) e gera
     site/kits-lts01.yaml, que o gerar_site.py junta ao site/kits.yaml. Um kit só vai para o site com
     "Começar" quando todos os campos estão preenchidos e montagem.yaml aponta o relatório da auditoria
     cega dele; antes disso o item aparece no destaque da LTS-01 como "kit em preparação";
  5. confere que nada da etapa 2 (página, revisão, routine, prova, pull request, sentido) está no Texto 1,
     no Texto 1b, no ROTEIRO nem no .lean colado.

Uso (só no Actions):
  python3 -I gerar_kits.py --oma <clone parcial do open-math-agents em b4fa886>
                           [--fc <clone parcial do formal-conjectures>] [--fc-commit <SHA de 40>]
"""
from __future__ import annotations

import argparse
import dataclasses
import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
from pathlib import Path
from typing import Callable

import yaml

AQUI = Path(__file__).resolve().parent
LTS01_REAL = AQUI.parent
_kc = importlib.util.spec_from_file_location("kits_comum", LTS01_REAL.parent.parent / "scripts" / "kits_comum.py")
kc = importlib.util.module_from_spec(_kc)
sys.modules.setdefault("kits_comum", kc)
_kc.loader.exec_module(kc)
spec = importlib.util.spec_from_file_location("sorteio_drand", LTS01_REAL / "sorteio-ferramentas" / "sorteio_drand.py")
sd = importlib.util.module_from_spec(spec)
sys.modules.setdefault("sorteio_drand", sd)
spec.loader.exec_module(sd)

# ---- Fixado antes da rodada (HISTORICO, "LTS-01: workflow do sorteio", 07/12/2026) ----
SHA256_SORTEIO_DRAND = "587924e9f8e180eacb058eca9a9f7a8fc12dec432e14fe5e49e95e75c9a978bc"
OMA_REPO = "lefttosolve2/open-math-agents"
OMA_COMMIT = "b4fa88609e4964ef0a5aeeb5a498ae13f400e347"
FC_REPO = "google-deepmind/formal-conjectures"
FC_COMMIT_CURTO = "9097e2f"
PRAZO = "2027-03-31"  # pré-registro, seção 8 (fixado também no validate.py)
N = 10
MOTIVOS_MANUAIS = {
    "oeis_nao_abre": "a entrada da OEIS não abre nem em arquivo",
    "lean_ausente_fc": "o arquivo Lean do item (OeisA) não existe no formal-conjectures no commit fixado",
    "conjectura_nao_unica": "não dá para identificar de modo único qual conjectura da entrada o item formaliza",
}
MOTIVOS_AUTO = {
    "lean_ausente": "o arquivo Lean do item não existe no commit fixado",
    "sem_prova": "não há prova aceita do item em proofs/ no commit fixado",
}
TEMPO = {"pt": "25 a 45 minutos (estimativa do ensaio com agente, ENSAIO-E-ESTIMATIVA.md; não medido com pessoas)",
         "en": "25 to 45 minutes (estimate from the agent rehearsal, ENSAIO-E-ESTIMATIVA.md; not measured with people)"}
PENDENTE = "⟦PENDENTE⟧"
CAMPOS_ETAPA2 = ("LINK_PAGINA_LTS", "NOTA_REVISAO", "ROUTINE", "LINK_PROVA", "LINK_PR", "SENTIDO", "PONTOS_REFUTA")


Recusa = kc.Recusa
Fonte = kc.Fonte
fonte_git = kc.fonte_git
h = kc.h
citado = kc.citado
link = kc.link
preencher = kc.preencher


@dataclasses.dataclass
class Cfg:
    raiz: Path                      # raiz do repositório onde se escreve (real: o Faros; teste: cópia temporária)
    sd_cfg: "sd.Config"             # constantes do drand, sortear.py e checkout dos metadados
    sha256_sorteio_drand: str
    exigir_main: bool
    oma: Fonte
    fc: Fonte | None
    log: list[str] = dataclasses.field(default_factory=list)

    @property
    def lts(self) -> Path:
        return self.raiz / "analises" / "LTS-01"

    @property
    def sorteio(self) -> Path:
        return self.lts / "sorteio"


# ---------------------------------------------------------------- 1. o sorteio arquivado

def verificar_sorteio(cfg: Cfg) -> dict:
    c = cfg.sd_cfg
    meta = {f"open-math-agents/{rel}": c.checkout / rel
            for rel in ("content/open_review.json", "data/statements.json", "data/catalog.json")}
    return kc.verificar_sorteio(cfg.raiz, sd, c, cfg.sha256_sorteio_drand,
                                LTS01_REAL / "sorteio-ferramentas" / "sorteio_drand.py", meta, cfg.exigir_main, N, cfg.log)


def ordem_alem(cfg: Cfg, semente: str, ja: list[str]) -> list[str]:
    """Reserva além do 50º (LEIA-ME do sorteio): a mesma ordem, SHA-256(semente + id)."""
    return kc.ordem_alem(cfg.sd_cfg.sortear, cfg.sd_cfg.checkout, semente, ja)


# ---------------------------------------------------------------- 2. o que o gerador acha sozinho

def a_oeis(pid: str) -> str | None:
    # 14/12/2026: os ids reais são oeis-a253228 (a minúsculo); OeisA… tem A maiúsculo
    m = re.search(r"A(\d{6})", pid, re.I)
    return f"A{m.group(1)}" if m else None


def caminho_lean(cfg: Cfg, pid: str) -> tuple[Fonte | None, str | None, str]:
    """(fonte, caminho, observação). Para os oeis-: statements/<id>.lean no b4fa886. Para os OeisA: o único
    arquivo OEIS/<número>.lean do formal-conjectures no 9097e2f; se não achar um só, fica pendente (não descarta)."""
    if pid.startswith("oeis-"):
        rel = f"statements/{pid}.lean"
        return (cfg.oma, rel, "") if cfg.oma.ler(rel) is not None else (cfg.oma, None, "ausente")
    a = a_oeis(pid)
    if cfg.fc is None or a is None:
        return None, None, "pendente: formal-conjectures não disponível nesta execução"
    num = int(a[1:])
    achados = [p for p in cfg.fc.listar("") if re.search(r"(^|/)OEIS/0*(\d+)\.lean$", p)
               and int(re.search(r"(\d+)\.lean$", p).group(1)) == num]
    if len(achados) == 1:
        return cfg.fc, achados[0], ""
    return None, None, f"pendente: {len(achados)} arquivos OEIS/{num}.lean no formal-conjectures"


_INDICE: dict[int, dict[str, list[str]]] = {}


def provas(cfg: Cfg, pid: str, todas: list[str]) -> list[str]:
    """Arquivos de proofs/ cujo caminho tem um trecho igual ao id (pasta <id>/ ou arquivo <id>.lean)."""
    if id(todas) not in _INDICE:
        ind: dict[str, list[str]] = {}
        for p in todas:
            partes = p.split("/")
            nomes = set(partes[:-1]) | ({partes[-1][:-5]} if partes[-1].endswith(".lean") else set())
            for n in nomes:
                ind.setdefault(n, []).append(p)
        _INDICE.clear()
        _INDICE[id(todas)] = ind
    return sorted(_INDICE[id(todas)].get(pid, []))


# ---------------------------------------------------------------- 3. itens ativos, sem escolha

PERMITIDOS = {"linha", "data_corte", "lean_formal_conjectures", "link_pagina_lts", "link_pr", "sentido",
              "pontos_refuta", "auditoria_kit", "trecho_oeis", "autores_oeis", "versao_oeis", "citadas_oeis"}
TRECHOS_REL = "analises/LTS-01/oeis-trechos"   # desvios D1 e D1a (14/12/2026): entrada da OEIS colada no kit
REG_REL = "analises/LTS-01/substituicoes-registro.json"


def ler_montagem(cfg: Cfg) -> dict:
    m = kc.ler_montagem(cfg.lts / "montagem.yaml", PERMITIDOS, MOTIVOS_MANUAIS)
    for pid, it in m["itens"].items():
        for campo in ("data_corte", "versao_oeis"):
            if (it or {}).get(campo) and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(it[campo])):
                raise Recusa(f"montagem.yaml: {campo} de {pid} fora do formato AAAA-MM-DD")
    return m


MARCA_INI = "[Marcação do kit: início da conjectura testada]"   # desvio D1a (14/12/2026)
MARCA_FIM = "[Marcação do kit: fim da conjectura testada]"
AVISO_H = "linhas %H (links) omitidas"


def _data(x, onde: str) -> str:
    x = str(x or "").strip()
    if x and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", x):
        raise Recusa(f"montagem.yaml: {onde} fora do formato AAAA-MM-DD")
    return x


def trecho_oeis(cfg: Cfg, pid: str, a: str | None, it: dict) -> tuple[str | None, str | None]:
    """Desvios D1 e D1a (pré-registro, 14/12/2026): (conteúdo do arquivo do kit, pendência).
    analises/LTS-01/oeis-trechos/<id>.txt = a entrada inteira na versão da data de corte, menos as linhas %H,
    uma linha da OEIS por linha, no formato interno (%N A…… nome; %O …; %S …; %C …), sem alteração, com a
    conjectura identificada cercada por MARCA_INI / MARCA_FIM (linhas do Faros, não da OEIS).
    Para cada outra sequência A citada dentro do bloco marcado: analises/LTS-01/oeis-trechos/<id>.<A>.txt com
    as linhas %N, %O, %S e %C dela, na versão da mesma data de corte, e autores e versão em citadas_oeis.
    O gerador põe os cabeçalhos de atribuição. Sem trecho, autores ou versão, o kit fica em preparação."""
    rel = str(it.get("trecho_oeis") or "").strip()
    autores = str(it.get("autores_oeis") or "").strip()
    versao = _data(it.get("versao_oeis"), f"versao_oeis de {pid}")
    corte = _data(it.get("data_corte"), f"data_corte de {pid}")
    citadas = it.get("citadas_oeis") or {}
    if not isinstance(citadas, dict):
        raise Recusa(f"montagem.yaml: citadas_oeis de {pid} precisa ser um mapa A…… → {{autores, versao}}")
    if not (rel and autores and versao):
        return None, "trecho da entrada da OEIS (desvios D1/D1a: trecho_oeis, autores_oeis e versao_oeis em montagem.yaml)"
    if rel != f"{TRECHOS_REL}/{pid}.txt":
        raise Recusa(f"montagem.yaml: trecho_oeis de {pid} tem de ser {TRECHOS_REL}/{pid}.txt")
    p = cfg.raiz / rel
    if not p.is_file():
        raise Recusa(f"{rel}: não existe")
    if not a:
        raise Recusa(f"{pid}: trecho da OEIS sem número A")
    if corte and versao > corte:
        raise Recusa(f"{pid}: versao_oeis {versao} é posterior à data de corte {corte}")
    corpo = p.read_text(encoding="utf-8").strip("\n")
    # 15/12/2026, ~10h (desvio D3, item j; GPT R6, Sabiá R7): o arquivo bruto começa com um cabeçalho de licença do
    # Faros, linhas "# ...", que não vão ao kit (o kit tem o cabeçalho próprio, abaixo)
    while corpo.startswith("# "):
        corpo = corpo.split("\n", 1)[1] if "\n" in corpo else ""
    corpo = corpo.strip("\n")
    linhas = corpo.split("\n")
    for l in linhas:
        if l in (MARCA_INI, MARCA_FIM):
            continue
        if not re.fullmatch(rf"%[A-Za-z] {a}( .*)?", l):   # %e, %p, %t, %o são minúsculas na OEIS
            raise Recusa(f"{rel}: linha fora do formato interno da entrada {a} da OEIS: {l[:60]!r}")
        if l.startswith("%H "):
            raise Recusa(f"{rel}: linha %H (desvio D1a: as linhas %H ficam fora)")
    if sum(l.startswith(f"%N {a} ") for l in linhas) != 1:
        raise Recusa(f"{rel}: o trecho precisa de exatamente uma linha %N {a}")
    if linhas.count(MARCA_INI) != 1 or linhas.count(MARCA_FIM) != 1:
        raise Recusa(f"{rel}: precisa de exatamente uma marcação de início e uma de fim da conjectura testada (D1a)")
    i, f = linhas.index(MARCA_INI), linhas.index(MARCA_FIM)
    if not i < f - 1:
        raise Recusa(f"{rel}: a marcação de fim tem de vir depois da de início, com ao menos uma linha entre elas (D1a)")
    bloco = "\n".join(linhas[i + 1:f])
    citadas_bloco = sorted(set(re.findall(r"A\d{6}", bloco)) - {a})
    if sorted(map(str, citadas)) != citadas_bloco:
        raise Recusa(f"montagem.yaml: citadas_oeis de {pid} ({sorted(map(str, citadas))}) tem de ser exatamente as "
                     f"sequências citadas no bloco marcado ({citadas_bloco}) (D1a)")
    if re.search(r"lefttosolve|left\s*to\s*solve|open-math-agents", corpo, re.I):
        raise Recusa(f"{rel}: o trecho menciona o Left to Solve (desvio D1: nada do Left to Solve)")
    cab = [
        f"Entrada {a} da OEIS (The On-Line Encyclopedia of Integer Sequences), sem alteração, no formato interno da OEIS",
        "(%N = nome da sequência; %O = índice inicial; %S, %T, %U = termos; %C = comentários; %F = fórmulas; as outras",
        f"linhas como estão na entrada). Aviso: {AVISO_H}.",
        f"Fonte: The OEIS Foundation Inc., https://oeis.org/{a} ; versão de {versao} (histórico: https://oeis.org/{a}/history).",
        f"Autores da entrada, como aparecem na OEIS: {autores}.",
        "Licença: CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ . Este arquivo não está sob a CC BY 4.0",
        "dos documentos do Faros. Estas linhas de cabeçalho e as duas linhas \"[Marcação do kit: ...]\" são do Faros, não",
        "da OEIS: as marcações cercam a conjectura testada (pré-registro da LTS-01, desvios D1 e D1a).",
    ]
    partes = ["\n".join(cab) + "\n\n" + corpo + "\n"]
    for c in citadas_bloco:
        d = citadas[c] if isinstance(citadas[c], dict) else {}
        if set(d) - {"autores", "versao"}:
            raise Recusa(f"montagem.yaml: citadas_oeis.{c} de {pid}: só autores e versao")
        ca = str(d.get("autores") or "").strip()
        cv = _data(d.get("versao"), f"citadas_oeis.{c}.versao de {pid}")
        crel = f"{TRECHOS_REL}/{pid}.{c}.txt"
        if not (ca and cv) or not (cfg.raiz / crel).is_file():
            return None, f"linhas %N, %O, %S e %C de {c}, citada na conjectura (D1a: {crel} e citadas_oeis.{c})"
        if corte and cv > corte:
            raise Recusa(f"{pid}: versão de {c} ({cv}) é posterior à data de corte {corte}")
        ccorpo = (cfg.raiz / crel).read_text(encoding="utf-8").strip("\n")
        while ccorpo.startswith("# "):  # cabeçalho de licença do arquivo bruto (D3, item j): não vai ao kit
            ccorpo = ccorpo.split("\n", 1)[1] if "\n" in ccorpo else ""
        ccorpo = ccorpo.strip("\n")
        cl = ccorpo.split("\n")
        for l in cl:
            if not re.fullmatch(rf"%[NOSC] {c}( .*)?", l):
                raise Recusa(f"{crel}: só linhas %N, %O, %S e %C da entrada {c}: {l[:60]!r}")
        if sum(l.startswith(f"%N {c} ") for l in cl) != 1:
            raise Recusa(f"{crel}: precisa de exatamente uma linha %N {c}")
        if re.search(r"lefttosolve|left\s*to\s*solve|open-math-agents", ccorpo, re.I):
            raise Recusa(f"{crel}: menciona o Left to Solve")
        partes.append("\n".join([
            f"Linhas %N, %O, %S e %C da entrada {c} da OEIS, citada na conjectura testada, sem alteração (desvio D1a).",
            f"Fonte: The OEIS Foundation Inc., https://oeis.org/{c} ; versão de {cv} (histórico: https://oeis.org/{c}/history).",
            f"Autores da entrada, como aparecem na OEIS: {ca}.",
            "Licença: CC BY-SA 4.0, https://creativecommons.org/licenses/by-sa/4.0/ . Estas linhas de cabeçalho são do Faros.",
        ]) + "\n\n" + ccorpo + "\n")
    sobra = sorted(q.name for q in (cfg.raiz / TRECHOS_REL).glob(f"{pid}.A*.txt")
                   if q.name[len(pid) + 1:-4] not in citadas_bloco)
    if sobra:
        raise Recusa(f"{TRECHOS_REL}: arquivo de sequência não citada no bloco marcado de {pid}: {sobra} (D1a)")
    return "\n".join(partes), None


def registro_antes_da_primeira_leitura(cfg: Cfg) -> list:
    return kc.registro_antes_da_primeira_leitura(cfg.raiz, "entries/LTS-01.yaml", REG_REL)


def itens_ativos(cfg: Cfg, sorteio: dict, montagem: dict, entrada: dict, todas_provas: list[str]) -> tuple[list, list]:
    """Os 10 primeiros da ordem menos os descartados (kits_comum.escolher_ativos); descarte automático só por
    .lean ausente ou prova ausente no commit fixado."""
    def falha_auto(pid):
        fonte, rel, obs = caminho_lean(cfg, pid)
        if obs == "ausente":
            return "lean_ausente", f"{MOTIVOS_AUTO['lean_ausente']} (statements/{pid}.lean em {OMA_COMMIT[:7]})"
        if not provas(cfg, pid, todas_provas):
            return "sem_prova", f"{MOTIVOS_AUTO['sem_prova']} ({OMA_COMMIT[:7]})"
        return None

    def conferir_manual(d):
        if d["motivo"] == "lean_ausente_fc" and not d["id"].startswith("OeisA"):
            raise Recusa(f"descarte de {d['id']}: lean_ausente_fc só vale para itens OeisA (os oeis- o gerador confere)")
    return kc.escolher_ativos(
        raiz=cfg.raiz, ordem=sorteio["ordem"], n=N,
        estender=lambda: ordem_alem(cfg, sorteio["semente"], sorteio["ordem"]),
        com_leitura={a["id"] for a in entrada.get("afirmacoes", []) if a.get("auditorias")},
        falha_auto=falha_auto, descartes=montagem["descartes"], motivos_manuais=MOTIVOS_MANUAIS,
        conferir_manual=conferir_manual, entrada_rel="entries/LTS-01.yaml", reg_rel=REG_REL)


# ---------------------------------------------------------------- 4. kits, afirmações, site


def sem_comentarios(lean: str) -> str:
    """Desvio D3, item j (15/12/2026, ~10h; auditoria GPT R4): o .lean da etapa 1 vai sem nenhum comentário (`--`,
    `/- -/`, `/-- -/`, `/-! -/`, aninhados), porque comentários do autor da formalização podem explicar a
    interpretação, afirmar equivalência, citar controles da prova ou identificar a IA que formalizou. Regra mecânica:
    sai todo comentário, sem escolha de quem monta; o código Lean fica igual, caractere a caractere (strings e
    caracteres literais respeitados). O arquivo inteiro, com os comentários, vai na etapa 2."""
    out, i, n, prof = [], 0, len(lean), 0
    while i < n:
        c, d = lean[i], lean[i:i + 2]
        if prof:
            if d == "/-":
                prof, i = prof + 1, i + 2
            elif d == "-/":
                prof, i = prof - 1, i + 2
            else:
                i += 1
            continue
        if d == "/-":
            prof, i = 1, i + 2
        elif d == "--":
            while i < n and lean[i] != "\n":
                i += 1
        elif c == '"':
            j = i + 1
            while j < n and lean[j] != '"':
                j += 2 if lean[j] == "\\" else 1
            out.append(lean[i:j + 1])
            i = j + 1
        elif c == "'" and i + 2 < n and (lean[i + 2] == "'" or (lean[i + 1] == "\\" and i + 3 < n and lean[i + 3] == "'")):
            j = i + (3 if lean[i + 2] == "'" else 4)
            out.append(lean[i:j])
            i = j
        else:
            out.append(c)
            i += 1
    if prof:
        raise Recusa("comentário de bloco sem fechamento no .lean")
    linhas = [l.rstrip() for l in "".join(out).split("\n")]
    res: list[str] = []
    for l in linhas:
        if l or (res and res[-1]):
            res.append(l)
    return "\n".join(res).strip("\n")

def cabecalho_lean(fonte: Fonte, rel: str, etapa2: str | None = None) -> str:
    """etapa2 = nome do arquivo completo da etapa 2: este é o .lean da etapa 1, sem comentários (desvio D3, item j)."""
    oeis = "open-math-agents" in fonte.repo
    linhas = [
        (f"-- Cópia de {rel}, repositório {fonte.repo}, commit {fonte.commit}, com TODOS os comentários retirados pelo "
         f"Faros (desvio D3, item j, da LTS-01); o código Lean não mudou. O arquivo inteiro vai na etapa 2 ({etapa2})."
         if etapa2 else f"-- Cópia sem alteração de {rel}, repositório {fonte.repo}, commit {fonte.commit}."),
        f"-- Original: {link(fonte, rel)}",
        "-- Licença do código: Apache License 2.0, https://www.apache.org/licenses/LICENSE-2.0 ; aviso NOTICE do projeto:",
        f"-- {link(fonte, 'NOTICE') if oeis else link(fonte, 'LICENSE')} (cópia neste kit).",
        "-- Trechos da OEIS citados em comentários: The OEIS Foundation Inc., https://oeis.org , CC BY-SA 4.0,",
        "-- https://creativecommons.org/licenses/by-sa/4.0/ . Estas linhas de cabeçalho são do Faros, não do arquivo.",
    ]
    return "\n".join(linhas)


def ler_entrada(cfg: Cfg) -> dict:
    return yaml.safe_load((cfg.raiz / "entries" / "LTS-01.yaml").read_text(encoding="utf-8"))


def gerar(cfg: Cfg) -> dict:
    sorteio = verificar_sorteio(cfg)
    montagem = ler_montagem(cfg)
    entrada = ler_entrada(cfg)
    modelo = cfg.lts / "kit-modelo"
    todas_provas = cfg.oma.listar("proofs")
    revisao = json.loads((cfg.sd_cfg.checkout / "content/open_review.json").read_text())
    stm = json.loads((cfg.sd_cfg.checkout / "data/statements.json").read_text())
    cat = {p["id"]: p for p in json.loads((cfg.sd_cfg.checkout / "data/catalog.json").read_text())["problems"]}
    notice = cfg.oma.ler("NOTICE")
    if notice is None:
        raise Recusa(f"NOTICE não encontrado em {OMA_REPO}@{OMA_COMMIT[:7]}")
    pop = ordem_alem(cfg, sorteio["semente"], sorteio["ordem"])
    com_prova = sum(bool(provas(cfg, pid, todas_provas)) for pid in pop)
    if com_prova < 0.9 * len(pop):
        raise Recusa(f"só {com_prova} de {len(pop)} ids da população têm prova em proofs/ pela convenção de nomes "
                     f"esperada: a convenção não confere, e o descarte 'sem_prova' não seria objetivo")
    cfg.log.append(f"provas em proofs/: {com_prova} de {len(pop)} ids da população")
    if cfg.fc is None and any(p.startswith("OeisA") for p in sorteio["ordem"][:N + 10]):
        cfg.log.append("aviso: formal-conjectures não disponível; itens OeisA ficam pendentes")
    ativos, subs = itens_ativos(cfg, sorteio, montagem, entrada, todas_provas)
    if cfg.fc is None and any(p.startswith("OeisA") for p, _, _ in ativos):
        raise Recusa("há item OeisA ativo e o formal-conjectures não foi baixado: rode de novo")

    saida = cfg.lts / "kits"
    novo: dict[Path, bytes] = {}       # tudo é montado em memória e só gravado no fim
    kits_site, afirmacoes, relatorio = [], [], []
    for pid, af, pos in ativos:
        it = (montagem["itens"] or {}).get(pid) or {}
        kid = f"LTS-01-{af}"
        pasta = saida / kid
        pend, avisos = [], []
        a = a_oeis(pid)
        if not a:
            pend.append("número A da OEIS não sai do id")
        fonte, rel, obs = caminho_lean(cfg, pid)
        if pid.startswith("OeisA") and it.get("lean_formal_conjectures") and cfg.fc:
            rel2 = it["lean_formal_conjectures"]
            m2 = re.search(r"(^|/)OEIS/0*(\d+)\.lean$", rel2)
            if cfg.fc.ler(rel2) is not None and m2 and a and int(m2.group(2)) == int(a[1:]):
                fonte, rel, obs = cfg.fc, rel2, ""
        if rel is None:
            pend.append(f"arquivo Lean ({obs})")
        linha = str(it.get("linha") or "").strip()
        corte = str(it.get("data_corte") or "").strip()
        if not linha:
            pend.append("linha da entrada da OEIS (seção 6: quem monta identifica pelo texto de fonte do Left to Solve)")
        if not corte:
            pend.append("data de corte (data do pull request da prova)")
        arq_lean = f"{kid}-{pid}.lean.txt"
        arq_lean2 = f"{kid}-{pid}-completo.lean.txt"   # etapa 2: o arquivo inteiro, com os comentários (D3, item j)
        arq_oeis = f"{kid}-OEIS-{a}.txt" if a else f"{kid}-OEIS.txt"
        oeis_txt, p_oeis = trecho_oeis(cfg, pid, a, it)
        if p_oeis:
            pend.append(p_oeis)
        else:
            novo[pasta / arq_oeis] = oeis_txt.encode()
        lean_txt = ""
        if rel:
            corpo = fonte.ler(rel).decode("utf-8").rstrip("\n")
            lean_txt = cabecalho_lean(fonte, rel, arq_lean2) + "\n\n" + sem_comentarios(corpo) + "\n"
            novo[pasta / arq_lean] = lean_txt.encode()
            novo[pasta / arq_lean2] = (cabecalho_lean(fonte, rel) + "\n\n" + corpo + "\n").encode()
            novo[pasta / ("NOTICE-open-math-agents.txt" if fonte is cfg.oma else "NOTICE-formal-conjectures.txt")] = (
                notice if fonte is cfg.oma else (cfg.fc.ler("LICENSE") or b"Apache License 2.0"))
            if re.search(r"lefttosolve|left to solve|review|revis", corpo, re.I):
                avisos.append("o .lean menciona o Left to Solve ou uma revisão: a auditoria cega do kit julga se vaza a etapa 2")
        lk = link(fonte, rel) if rel else PENDENTE
        link_oeis = f"https://oeis.org/{a}" if a else PENDENTE
        rec = revisao.get("confirmed", {}).get(pid)
        routine = next((d["routine"] for d in (rec, stm.get(pid), cat.get(pid)) if isinstance(d, dict) and "routine" in d), None)
        pr = provas(cfg, pid, todas_provas)
        campos1 = {
            "ITEM": af, "ID_LTS": pid, "A_OEIS": a or PENDENTE, "LINK_OEIS": link_oeis,
            "LINHA": linha or PENDENTE, "DATA_CORTE": corte or PENDENTE, "LINK_LEAN": lk,
            "NOTA_ANEXO": f"(o arquivo vai colado no fim desta mensagem, como {arq_lean}, sem os comentários do arquivo original)",
            "ARQUIVO_OEIS": arq_oeis,
            "NOTA_OEIS": (f"A entrada nessa versão (inteira, sem alteração, menos as linhas %H de links; a conjectura "
                          f"testada vai cercada pelas linhas \"[Marcação do kit: ...]\", que não são da OEIS; e, se ela cita "
                          f"outras sequências, as linhas %N, %O, %S e %C delas) vai colada no fim desta mensagem, como "
                          f"{arq_oeis}, antes do arquivo Lean."),
            "ARQUIVO_LEAN": arq_lean,
            "ANEXO_LEAN_OU_LINK": ("Use \"Copiar tudo\" na página do kit (o trecho da OEIS e o `.lean` vão colados) e cole "
                                   "na caixa de mensagem; não anexe arquivo e não escreva nada antes nem depois: a "
                                   "entrega só conta se o link mostrar, como 1ª mensagem, o texto igual ao do kit."),
            "TEMPO_ESTIMADO": TEMPO["pt"],
            "TEXTO_VOTADO": "o commit desta versão do kit (git log desta pasta); quem registra anota o commit em que o kit foi copiado",
        }
        campos2 = {
            "LINK_PAGINA_LTS": it.get("link_pagina_lts") or f"https://lefttosolve.com (procure o id {pid})",
            "NOTA_REVISAO": ("registro de " + pid + " em content/open_review.json (confirmed), commit " + OMA_COMMIT[:7] + ": "
                             + json.dumps(rec, ensure_ascii=False, sort_keys=True)) if rec is not None else "não consta",
            "ROUTINE": json.dumps(routine) if routine is not None else "não consta nos metadados",
            "LINK_PROVA": " ; ".join(link(cfg.oma, p) for p in pr) or "não encontrada",
            "LINK_PR": it.get("link_pr") or (f"não identificado automaticamente; histórico: https://github.com/{OMA_REPO}/commits/{OMA_COMMIT}/{pr[0]}" if pr else "não identificado"),
            "SENTIDO": it.get("sentido") or "a conferir na prova (não preenchido)",
            "ARQUIVO_LEAN_COMPLETO": arq_lean2 if rel else "não há (arquivo Lean pendente)",
            "PONTOS_REFUTA": "",   # desde 09/12/2026 (noite): fora do kit e do código (site: pontos-refuta/<kit>.txt)
        }
        t1 = preencher((modelo / "Texto-1-para-colar.txt").read_text(encoding="utf-8"), campos1)
        t1b = preencher((modelo / "Texto-1b-para-colar.txt").read_text(encoding="utf-8"), campos1)
        t2 = preencher((modelo / "Texto-2-para-colar.txt").read_text(encoding="utf-8"), {**campos1, **campos2})
        rot = preencher((modelo / "ROTEIRO.md").read_text(encoding="utf-8"), campos1)
        # 5. nada da etapa 2 antes dela
        sinais = [campos2[c] for c in ("LINK_PAGINA_LTS", "NOTA_REVISAO", "LINK_PROVA", "LINK_PR") if len(campos2[c]) > 12
                  and campos2[c] not in ("não consta", "não encontrada", "não identificado")]
        # valores curtos (por exemplo sentido = "prova") dariam falso positivo: só entram com 12+ caracteres
        sinais += [str(x) for x in (it.get("link_pagina_lts"), it.get("link_pr"), it.get("sentido"), it.get("pontos_refuta"))
                   if x and len(str(x)) >= 12]
        sinais += [p for p in pr]
        genericos = ["lefttosolve.com", "open_review", "proofs/"]  # o .lean de terceiros só gera aviso (acima)
        for nome, txt in (("Texto 1", t1), ("Texto 1b", t1b), ("ROTEIRO", rot), (".lean colado", lean_txt),
                          ("trecho da OEIS", oeis_txt or "")):
            for sinal in sinais + (genericos if nome in ("Texto 1", "ROTEIRO", "trecho da OEIS") else []):
                if sinal and sinal in txt:
                    raise Recusa(f"{kid}: {nome} contém material da etapa 2 ({sinal[:60]!r})")
        if str(it.get("pontos_refuta") or "").strip():
            novo[cfg.lts / "pontos-refuta" / f"{kid}.txt"] = (str(it["pontos_refuta"]).strip() + "\n").encode()
        novo[pasta / "Texto-1-para-colar.txt"] = t1.encode()
        novo[pasta / "Texto-1b-para-colar.txt"] = t1b.encode()
        novo[pasta / "Texto-2-para-colar.txt"] = t2.encode()
        novo[pasta / "ROTEIRO.md"] = rot.encode()
        entrou_por = kc.cadeia(pid, subs)
        if not it.get("sentido") or not it.get("link_pr"):
            pend.append("sentido do resultado e link do pull request (Texto 2)")
        base = f"analises/LTS-01/kits/{kid}"
        k = {"id": kid, "entrada": "LTS-01", "afirmacao": af,
             "subtitulo": {"pt": f"OEIS {a or pid}", "en": f"OEIS {a or pid}"},
             "tempo": TEMPO, "python": False, "colar_tudo": True,
             "requisito": {"pt": "qualquer assistente (ChatGPT, Claude ou Gemini). Não roda código: ele lê um enunciado em Lean e uma conjectura da OEIS e diz se dizem a mesma coisa. A entrada da OEIS já vai colada no \"Copiar tudo\": você não precisa abrir a OEIS. Busca na internet e execução de código desligadas até a etapa 1 terminar.",
                           "en": "any assistant (ChatGPT, Claude or Gemini). No code to run: it reads a Lean statement and an OEIS conjecture and says whether they say the same thing. The OEIS entry is already pasted in \"Copy everything\": you do not need to open the OEIS. Web search and code execution off until step 1 ends."},
             "roteiro": f"{base}/ROTEIRO.md",
             # ordem do "Copiar tudo" (desvio D1): Texto 1, trecho da OEIS, .lean
             "etapa1": {"arquivos": ([f"{base}/{arq_oeis}"] if oeis_txt else []) + ([f"{base}/{arq_lean}"] if rel else []),
                        "texto": {"arquivo": f"{base}/Texto-1-para-colar.txt"}},
             "etapa1b": {"texto": {"arquivo": f"{base}/Texto-1b-para-colar.txt"}},
             "etapa2": {"arquivos": [f"{base}/{arq_lean2}"] if rel else [],
                        "texto": {"arquivo": f"{base}/Texto-2-para-colar.txt"}},
             "voto": {"pt": "O voto é o veredito da etapa 1. As etapas 1b e 2 só acrescentam observações.",
                      "en": "The vote is the verdict of step 1. Steps 1b and 2 only add remarks."}}
        # código de auditoria: SHA-256 do SHA256SUMS de tudo o que o leitor recebe, inclusive o cartão do site
        codigo = kc.montar_pasta_kit(novo, pasta, entrou_por, k)
        p_aud = kc.pendencia_auditoria(cfg.raiz, "analises/LTS-01/kits-auditoria",
                                       str(it.get("auditoria_kit") or "").strip(), kid, codigo, entrou_por)
        if p_aud:
            pend.append(p_aud)
        pronto = not pend
        if not pronto:
            k["sem_kit"] = True
        kits_site.append(k)
        if linha and corte and rel and a:
            afirmacoes.append((af, {
                "id": af,
                "texto": (f"O enunciado em Lean em {lk} diz o que pede a conjectura da entrada {a} da OEIS "
                          f"({link_oeis}), na linha: {linha}; vale a versão da entrada em {corte}."),
                "evidencia": (f"Item {pid}, posição {pos} do sorteio (analises/LTS-01/sorteio/sorteio.txt). "
                              f"Kit em {base}/. Decidida só por leituras cegas leitura_fidelidade com quórum "
                              f"(PROTOCOLO, Leituras de fidelidade)."),
                "nivel": "V0", "estado": "registrada", "auditorias": [],
                "fidelidade": {"formal": lk, "original": link_oeis, "trecho": f"{linha}; versão de {corte}", "prazo": PRAZO},
            }))
        relatorio.append((af, pid, pos, pronto, pend + [f"atenção: {x}" for x in avisos]
                          + [f"código de auditoria {codigo}", f"prova: {', '.join(pr) or 'nenhuma'}"]))

    # afirmações: as sem leitura são refeitas; as com leitura não podem mudar
    txt_novo, entrada = kc.trocar_afirmacoes((cfg.raiz / "entries" / "LTS-01.yaml").read_text(encoding="utf-8"),
                                             entrada, afirmacoes)

    # relatório
    md = ["# LTS-01: itens e kits (gerado por kits-ferramentas/gerar_kits.py; não editar à mão)", "",
          f"Sorteio: analises/LTS-01/sorteio/ (semente {sorteio['semente']}), conferido de novo nesta execução:", ""]
    md += [f"- {x}" for x in cfg.log] + ["", "## Itens ativos", "",
                                          "| Afirmação | Id no Left to Solve | Posição no sorteio | Kit no site | Pendências |", "|---|---|---|---|---|"]
    for af, pid, pos, pronto, pend in relatorio:
        md.append(f"| {af} | {pid} | {pos} | {'pronto' if pronto else 'em preparação'} | {'; '.join(pend) or '—'} |")
    md += ["", "## Substituições (seção 5 do pré-registro; a auditoria cega do kit julga cada uma)", ""]
    md += [f"- {s['afirmacao']} {s['saiu']} saiu: {s['texto']} [motivo `{s['motivo']}`]. Entrou {s['entrou']} "
           f"(posição {s['posicao_nova']} da ordem), como {s['afirmacao_nova']}." for s in subs] or ["- nenhuma"]
    md += ["", "Ids sorteados (amostra, na ordem): " + ", ".join(sorteio["ordem"][:N]) + "."]
    novo[saida / "ITENS.md"] = ("\n".join(md) + "\n").encode()
    novo[cfg.lts / "substituicoes-registro.json"] = kc.registro_json(subs)

    cab = ("# Gerado por analises/LTS-01/kits-ferramentas/gerar_kits.py (workflow lts01-kits.yml); não editar à mão.\n"
           "# O gerar_site.py junta estes kits aos do site/kits.yaml. sem_kit: true = kit em preparação.\n")
    novo[cfg.raiz / "site" / "kits-lts01.yaml"] = (cab + yaml.safe_dump({"kits": kits_site}, allow_unicode=True,
                                                                         sort_keys=False, width=1000)).encode()
    novo[cfg.raiz / "entries" / "LTS-01.yaml"] = txt_novo.encode()

    # gravação: a pasta kits/ é refeita do zero (é inteira gerada)
    for d in (saida, cfg.lts / "pontos-refuta"):
        if d.exists():
            shutil.rmtree(d)
    for p, c in novo.items():
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_bytes(c)
    return {"ativos": ativos, "substituicoes": subs, "relatorio": relatorio, "log": cfg.log}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--oma", required=True, type=Path)
    ap.add_argument("--fc", type=Path)
    ap.add_argument("--fc-commit")
    args = ap.parse_args()
    if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("GITHUB_REF") != "refs/heads/main":
        sys.exit("RECUSADO: o gerador real só roda no GitHub Actions, na main (os testes usam um sorteio falso)")
    raiz = LTS01_REAL.parent.parent
    fc = None
    if args.fc and args.fc_commit and re.fullmatch(r"[0-9a-f]{40}", args.fc_commit) and args.fc_commit.startswith(FC_COMMIT_CURTO):
        fc = fonte_git(args.fc, FC_REPO, args.fc_commit)
    cfg = Cfg(raiz, sd.config_real(args.oma.resolve()), SHA256_SORTEIO_DRAND, True,
              fonte_git(args.oma, OMA_REPO, OMA_COMMIT), fc)
    try:
        res = gerar(cfg)
    except Recusa as e:
        print("\n".join(cfg.log))
        sys.exit(f"RECUSADO: {e}")
    print("\n".join(res["log"]))
    for af, pid, pos, pronto, pend in res["relatorio"]:
        print(f"{af}\t{pid}\tposição {pos}\t{'pronto' if pronto else 'em preparação: ' + '; '.join(pend)}")
    for s in res["substituicoes"]:
        print(f"substituição: {s['saiu']} → {s['entrou']} ({s['motivo']})")


if __name__ == "__main__":
    main()
