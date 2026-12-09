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


class Recusa(Exception):
    """O gerador não pode seguir; nada é gravado."""


@dataclasses.dataclass
class Fonte:
    """Arquivos de um repositório num commit fixado: ler(rel) -> bytes|None e listar(prefixo) -> [rel]."""
    repo: str
    commit: str
    ler: Callable[[str], bytes | None]
    listar: Callable[[str], list[str]]


def fonte_git(pasta: Path, repo: str, commit: str) -> Fonte:
    """Existência de arquivo pelo ls-tree (as árvores já estão no clone parcial, sem rede); um arquivo que existe
    e não pode ser lido (rede, por exemplo) é recusa, nunca "ausente": falha de rede não pode virar descarte."""
    todos: list[set] = []

    def ler(rel: str) -> bytes | None:
        if not todos:
            todos.append(set(listar("")))
        if rel not in todos[0]:
            return None
        r = subprocess.run(["git", "-C", str(pasta), "show", f"{commit}:{rel}"], capture_output=True)
        if r.returncode != 0:
            raise Recusa(f"{repo}@{commit[:7]}: {rel} existe mas não pôde ser lido ({r.stderr.decode()[:200]}); tente de novo")
        return r.stdout

    def listar(prefixo: str) -> list[str]:
        r = subprocess.run(["git", "-C", str(pasta), "ls-tree", "-r", "--name-only", commit]
                           + (["--", prefixo] if prefixo else []), capture_output=True, text=True)
        if r.returncode != 0:
            raise Recusa(f"git ls-tree falhou em {repo}: {r.stderr.strip()}")
        return r.stdout.splitlines()
    return Fonte(repo, commit, ler, listar)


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


def h(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


# ---------------------------------------------------------------- 1. o sorteio arquivado

def verificar_sorteio(cfg: Cfg) -> dict:
    s, c = cfg.sorteio, cfg.sd_cfg
    if not s.is_dir():
        raise Recusa(f"{s.relative_to(cfg.raiz)} não existe: o sorteio ainda não foi feito (workflow lts01-sorteio.yml)")
    for nome in ("sorteio.txt", "verificacao.txt", "SHA256SUMS"):
        if not (s / nome).is_file():
            raise Recusa(f"sorteio/{nome} não existe: o arquivo do sorteio está incompleto")
    # SHA256SUMS: tudo o que ele lista confere, e todo arquivo da pasta está nele
    listados = {}
    for linha in (s / "SHA256SUMS").read_text().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  (\S+)", linha)
        if not m:
            raise Recusa(f"SHA256SUMS: linha fora do formato: {linha!r}")
        listados[m.group(2)] = m.group(1)
    locais = {p.name for p in s.iterdir() if p.is_file() and p.name != "SHA256SUMS"}
    if locais != {n for n in listados if "/" not in n}:
        raise Recusa("SHA256SUMS não lista exatamente os arquivos da pasta sorteio/")
    alvos = {n: s / n for n in locais}
    alvos["../sortear.py"] = c.sortear
    alvos["../sorteio-ferramentas/sorteio_drand.py"] = LTS01_REAL / "sorteio-ferramentas" / "sorteio_drand.py"
    for rel in ("content/open_review.json", "data/statements.json", "data/catalog.json"):
        alvos[f"open-math-agents/{rel}"] = c.checkout / rel
    for nome, caminho in alvos.items():
        if nome not in listados:
            raise Recusa(f"SHA256SUMS não traz {nome}")
        if h(caminho.read_bytes()) != listados[nome]:
            raise Recusa(f"SHA-256 de {nome} não confere com o SHA256SUMS do sorteio")
    if listados["../sorteio-ferramentas/sorteio_drand.py"] != cfg.sha256_sorteio_drand:
        raise Recusa("o sorteio_drand.py usado não é o registrado antes da rodada (587924e9…)")
    if h(c.sortear.read_bytes()) != c.sha256_sortear:
        raise Recusa("sortear.py difere do pré-registrado")
    verif = (s / "verificacao.txt").read_text()
    if cfg.exigir_main and "GITHUB_REF=refs/heads/main" not in verif.splitlines():
        raise Recusa("verificacao.txt não mostra o sorteio feito na main (GITHUB_REF=refs/heads/main)")
    cfg.log.append("SHA256SUMS do sorteio confere (sorteio_drand.py = o registrado antes da rodada)")

    # assinatura BLS, de novo, a partir das respostas brutas arquivadas
    infos = sorted(s.glob("drand_info_*.json"))
    rods = sorted(s.glob(f"drand_rodada_{c.rodada}_*.json"))
    if not infos or len(infos) != len(rods):
        raise Recusa("sorteio/ sem as respostas brutas do drand")
    trincas = set()
    for ia, ra in zip(infos, rods):
        info, rod = json.loads(ia.read_bytes()), json.loads(ra.read_bytes())
        if ((info.get("hash") or info.get("chain_hash")) != c.chain_hash or info.get("public_key") != c.chave_publica
                or info.get("period") != c.periodo or info.get("genesis_time") != c.genese
                or (info.get("schemeID") or info.get("scheme")) != "pedersen-bls-chained"):
            raise Recusa(f"{ia.name}: cadeia, chave, período, gênese ou esquema diferentes dos fixados")
        if rod.get("round") != c.rodada:
            raise Recusa(f"{ra.name}: rodada {rod.get('round')}, não {c.rodada}")
        trincas.add((rod.get("signature"), rod.get("previous_signature"), rod.get("randomness")))
    if len(trincas) != 1:
        raise Recusa("as respostas arquivadas dos relays não concordam")
    assinatura, anterior, rnd_campo = trincas.pop()
    ok_py = sd.verificar_py_ecc(c.chave_publica, assinatura, anterior, c.rodada)
    ok_of, saida_of = sd.verificar_oficial(c, infos[0], rods[0])
    falsa_arq = cfg.raiz / ".lts01-rodada-falsa.json"
    falsa = json.loads(rods[0].read_bytes())
    falsa["signature"] = sd.trocar_um_bit(assinatura)
    falsa["randomness"] = h(bytes.fromhex(falsa["signature"]))
    falsa_arq.write_text(json.dumps(falsa))
    try:
        neg_py = sd.verificar_py_ecc(c.chave_publica, falsa["signature"], anterior, c.rodada)
        neg_of, _ = sd.verificar_oficial(c, infos[0], falsa_arq)
    finally:
        falsa_arq.unlink()
    if not (ok_py and ok_of):
        raise Recusa(f"assinatura BLS arquivada não verificada (py_ecc {ok_py}, drand-client {ok_of}: {saida_of})")
    if neg_py or neg_of:
        raise Recusa("um verificador aceitou a assinatura com 1 bit trocado: verificação não confiável")
    randomness = h(bytes.fromhex(assinatura))
    if randomness != rnd_campo:
        raise Recusa("randomness arquivado difere de SHA-256(assinatura)")
    cfg.log.append(f"BLS da rodada {c.rodada} verificada de novo (py_ecc e drand-client; controle negativo recusado)")

    # o sortear.py, de novo, tem de dar o mesmo arquivo
    r = subprocess.run([sys.executable, "-I", str(c.sortear), "sortear", str(c.checkout), randomness],
                       capture_output=True, text=True, timeout=600)
    if r.returncode != 0 or r.stdout != (s / "sorteio.txt").read_text():
        raise Recusa("rodar de novo o sortear.py não reproduz o sorteio.txt arquivado")
    campos = dict(re.findall(r"^(\w+): (\S+)$", r.stdout, re.M))
    if campos.get("populacao") != str(c.populacao) or campos.get("sha256_lista_ordenada") != c.sha256_lista:
        raise Recusa("população ou lista diferentes das pré-registradas")
    linhas = re.findall(r"^(\d+)\t(amostra|reserva)\t(\S+)$", r.stdout, re.M)
    ordem = [pid for _, _, pid in linhas]
    if [t for _, t, _ in linhas] != ["amostra"] * N + ["reserva"] * (len(linhas) - N) or len(ordem) != len(set(ordem)):
        raise Recusa("sorteio.txt fora do formato (10 de amostra, reserva na ordem)")
    cfg.log.append(f"sortear.py reproduz o sorteio.txt (semente {campos['semente']})")
    return {"ordem": ordem, "semente": campos["semente"], "randomness": randomness}


def ordem_alem(cfg: Cfg, semente: str, ja: list[str]) -> list[str]:
    """Reserva além do 50º (LEIA-ME do sorteio): a mesma ordem, SHA-256(semente + id), sobre a população
    calculada pelo próprio sortear.py pré-registrado."""
    spec2 = importlib.util.spec_from_file_location("sortear_lts01", cfg.sd_cfg.sortear)
    m = importlib.util.module_from_spec(spec2)
    spec2.loader.exec_module(m)
    pop = m.populacao(cfg.sd_cfg.checkout)
    tudo = sorted(pop, key=lambda pid: h((semente + pid).encode()))
    if tudo[:len(ja)] != ja:
        raise Recusa("a continuação da ordem não começa pelos 50 do sorteio.txt")
    return tudo


# ---------------------------------------------------------------- 2. o que o gerador acha sozinho

def a_oeis(pid: str) -> str | None:
    m = re.search(r"A(\d{6})", pid)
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


def citado(pid: str, texto: str) -> bool:
    return re.search(rf"(?<![A-Za-z0-9_.-]){re.escape(pid)}(?![A-Za-z0-9_])", texto) is not None


def link(fonte: Fonte, rel: str) -> str:
    return f"https://github.com/{fonte.repo}/blob/{fonte.commit}/{rel}"


# ---------------------------------------------------------------- 3. itens ativos, sem escolha

def ler_montagem(cfg: Cfg) -> dict:
    p = cfg.lts / "montagem.yaml"
    m = yaml.safe_load(p.read_text(encoding="utf-8")) if p.is_file() else {}
    m = m or {}
    if set(m) - {"descartes", "itens"}:
        raise Recusa(f"montagem.yaml: chaves desconhecidas {sorted(set(m) - {'descartes', 'itens'})}")
    m.setdefault("descartes", [])
    m.setdefault("itens", {})
    for d in m["descartes"] or []:
        if set(d) != {"id", "motivo", "justificativa", "data"}:
            raise Recusa(f"montagem.yaml: descarte precisa de id, motivo, justificativa e data: {d}")
        if d["motivo"] not in MOTIVOS_MANUAIS:
            raise Recusa(f"montagem.yaml: motivo {d['motivo']!r} não é falha objetiva conferida à mão "
                         f"({', '.join(MOTIVOS_MANUAIS)}); as outras o gerador confere sozinho")
        if len(str(d["justificativa"]).strip()) < 20:
            raise Recusa(f"montagem.yaml: justificativa curta demais no descarte de {d['id']}")
    permitidos = {"linha", "data_corte", "lean_formal_conjectures", "link_pagina_lts", "link_pr", "sentido",
                  "pontos_refuta", "auditoria_kit"}
    for pid, it in (m["itens"] or {}).items():
        if set(it or {}) - permitidos:
            raise Recusa(f"montagem.yaml: campos desconhecidos em {pid}: {sorted(set(it) - permitidos)}")
        if (it or {}).get("data_corte") and not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(it["data_corte"])):
            raise Recusa(f"montagem.yaml: data_corte de {pid} fora do formato AAAA-MM-DD")
    return m


def registro_antes_da_primeira_leitura(cfg: Cfg) -> list:
    """Registro de substituições como estava no commit anterior ao primeiro em que entries/LTS-01.yaml teve uma
    leitura (no git). Sem .git (testes), o registro da cópia de trabalho."""
    reg = "analises/LTS-01/substituicoes-registro.json"
    if not (cfg.raiz / ".git").exists():
        p = cfg.raiz / reg
        return json.loads(p.read_text()) if p.is_file() else []
    git = lambda *a: subprocess.run(["git", "-C", str(cfg.raiz), *a], capture_output=True, text=True)
    # --full-history: um merge não esconde o commit que trouxe a leitura. Para cada commit com leitura, o registro
    # de cada pai dele que ainda não tinha leitura; vale só o que está em todos (interseção).
    def tem_leitura(c: str) -> bool:
        e = yaml.safe_load(git("show", f"{c}:entries/LTS-01.yaml").stdout or "{}") or {}
        return any(a.get("auditorias") for a in e.get("afirmacoes") or [])
    comuns = None
    for c in git("rev-list", "--full-history", "--topo-order", "HEAD", "--", "entries/LTS-01.yaml").stdout.split():
        if not tem_leitura(c):
            continue
        for pai in git("rev-list", "--parents", "-n", "1", c).stdout.split()[1:]:
            if git("cat-file", "-e", f"{pai}:entries/LTS-01.yaml").returncode == 0 and tem_leitura(pai):
                continue
            r = git("show", f"{pai}:{reg}")
            ids = {x["saiu"] for x in json.loads(r.stdout)} if r.returncode == 0 else set()
            comuns = ids if comuns is None else comuns & ids
    if comuns is not None:
        return [{"saiu": i} for i in sorted(comuns)]
    p = cfg.raiz / reg
    return json.loads(p.read_text()) if p.is_file() else []


def itens_ativos(cfg: Cfg, sorteio: dict, montagem: dict, entrada: dict, todas_provas: list[str]) -> tuple[list, list]:
    """Devolve (ativos, substituições). ativos = [(id, afirmação, posição)]; cada substituição registra quem saiu,
    por quê e quem entrou. Ids de afirmação nunca são reutilizados: os 10 do sorteio são A1–A10, na ordem; quem
    entra por substituição recebe o próximo número livre."""
    ordem = list(sorteio["ordem"])
    com_leitura = {a["id"] for a in entrada.get("afirmacoes", []) if a.get("auditorias")}
    af_de = {}       # id do problema -> id da afirmação
    for i, pid in enumerate(ordem[:N], 1):
        af_de[pid] = f"A{i}"
    prox = [N + 1]
    fora: dict[str, tuple[str, str]] = {}
    subs = []

    estendida = [False]

    def ativos() -> list[str]:
        nonlocal ordem
        out = [pid for pid in ordem if pid not in fora][:N]
        if len(out) < N and not estendida[0]:
            ordem = ordem_alem(cfg, sorteio["semente"], sorteio["ordem"])
            estendida[0] = True
            return ativos()
        if len(out) < N:
            raise Recusa("a população acabou antes de completar 10 itens")
        return out

    def descartar(pid: str, motivo: str, texto: str):
        if af_de.get(pid) in com_leitura:
            raise Recusa(f"{pid} ({af_de[pid]}) já tem leitura registrada: não pode ser descartado")
        antes = ativos()
        fora[pid] = (motivo, texto)
        novo = next(x for x in ativos() if x not in antes)
        af_de[novo] = f"A{prox[0]}"
        prox[0] += 1
        subs.append({"saiu": pid, "afirmacao": af_de[pid], "motivo": motivo, "texto": texto, "entrou": novo,
                     "afirmacao_nova": af_de[novo], "posicao_nova": ordem.index(novo) + 1})

    def automaticos():
        while True:
            falha = None
            for pid in ativos():
                fonte, rel, obs = caminho_lean(cfg, pid)
                if obs == "ausente":
                    falha = (pid, "lean_ausente", f"{MOTIVOS_AUTO['lean_ausente']} (statements/{pid}.lean em {OMA_COMMIT[:7]})")
                elif not provas(cfg, pid, todas_provas):
                    falha = (pid, "sem_prova", f"{MOTIVOS_AUTO['sem_prova']} ({OMA_COMMIT[:7]})")
                if falha:
                    break
            if not falha:
                return
            descartar(*falha)

    automaticos()
    ja = {x["saiu"] for x in registro_antes_da_primeira_leitura(cfg)} if com_leitura else set()
    for d in montagem["descartes"]:
        if com_leitura and d["id"] not in ja:
            raise Recusa(f"descarte de {d['id']}: a seção 5 exige a substituição decidida antes de qualquer leitura, "
                         "e já há leitura registrada na LTS-01")
        if d["motivo"] == "lean_ausente_fc" and not d["id"].startswith("OeisA"):
            raise Recusa(f"descarte de {d['id']}: lean_ausente_fc só vale para itens OeisA (os oeis- o gerador confere)")
        if d["id"] not in ativos():
            raise Recusa(f"descarte de {d['id']}: só se descarta um item ativo naquele momento "
                         f"(ativos: {', '.join(ativos())}); não dá para pular a reserva")
        descartar(d["id"], d["motivo"], f"{MOTIVOS_MANUAIS[d['motivo']]}: {d['justificativa']} ({d['data']})")
        automaticos()
    reg = cfg.lts / "substituicoes-registro.json"
    anteriores = json.loads(reg.read_text()) if reg.is_file() else []
    chave = lambda x: (x["saiu"], x["motivo"], x["texto"], x["entrou"], x["afirmacao_nova"])
    versoes = [anteriores]
    if (cfg.raiz / ".git").exists():  # no Actions o checkout tem o histórico inteiro: toda versão antiga conta
        rel = "analises/LTS-01/substituicoes-registro.json"
        hs = subprocess.run(["git", "-C", str(cfg.raiz), "rev-list", "--full-history", "--all", "--", rel],
                            capture_output=True, text=True).stdout.split()
        for hh in hs:
            r = subprocess.run(["git", "-C", str(cfg.raiz), "show", f"{hh}:{rel}"], capture_output=True, text=True)
            if r.returncode == 0:
                versoes.append(json.loads(r.stdout))
    if any([chave(x) for x in subs[:len(v)]] != [chave(x) for x in v] for v in versoes):
        raise Recusa("as substituições já registradas (substituicoes-registro.json) mudaram ou sumiram: descartes "
                     "só podem ser acrescentados, nunca retirados nem reordenados")
    return [(pid, af_de[pid], ordem.index(pid) + 1) for pid in ativos()], subs


# ---------------------------------------------------------------- 4. kits, afirmações, site

def preencher(modelo: str, campos: dict) -> str:
    out = modelo
    for k, v in campos.items():
        out = out.replace("{{" + k + "}}", v)
    resto = re.findall(r"\{\{[A-Z_]+\}\}", out)
    if resto:
        raise Recusa(f"campo do kit-modelo sem valor: {sorted(set(resto))}")
    return out


def cabecalho_lean(fonte: Fonte, rel: str) -> str:
    oeis = "open-math-agents" in fonte.repo
    linhas = [
        f"-- Cópia sem alteração de {rel}, repositório {fonte.repo}, commit {fonte.commit}.",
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
        lean_txt = ""
        if rel:
            corpo = fonte.ler(rel).decode("utf-8").rstrip("\n")
            lean_txt = cabecalho_lean(fonte, rel) + "\n\n" + corpo + "\n"
            novo[pasta / arq_lean] = lean_txt.encode()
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
            "NOTA_ANEXO": f"(o arquivo vai colado no fim desta mensagem, como {arq_lean}; se veio anexado, é o mesmo arquivo)",
            "ARQUIVO_LEAN": arq_lean,
            "ANEXO_LEAN_OU_LINK": f"No site, use \"Copiar tudo\" (o `.lean` vai colado); fora do site, anexe `{arq_lean}`.",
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
            "PONTOS_REFUTA": it.get("pontos_refuta") or "",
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
        for nome, txt in (("Texto 1", t1), ("Texto 1b", t1b), ("ROTEIRO", rot), (".lean colado", lean_txt)):
            for sinal in sinais + (genericos if nome in ("Texto 1", "ROTEIRO") else []):
                if sinal and sinal in txt:
                    raise Recusa(f"{kid}: {nome} contém material da etapa 2 ({sinal[:60]!r})")
        novo[pasta / "Texto-1-para-colar.txt"] = t1.encode()
        novo[pasta / "Texto-1b-para-colar.txt"] = t1b.encode()
        novo[pasta / "Texto-2-para-colar.txt"] = t2.encode()
        novo[pasta / "ROTEIRO.md"] = rot.encode()
        entrou_por, fila = [], [pid]   # a cadeia inteira: quem saiu para este entrar, e quem saiu antes dele
        while fila:
            alvo = fila.pop()
            for x in subs:
                if x["entrou"] == alvo:
                    entrou_por.append(x)
                    fila.append(x["saiu"])
        novo[pasta / "SUBSTITUICOES.txt"] = ("".join(f"{x['saiu']}\t{x['motivo']}\n" for x in entrou_por)).encode()
        somas = "".join(f"{h(c)}  {p.name}\n" for p, c in sorted(novo.items()) if p.parent == pasta)
        novo[pasta / "SHA256SUMS"] = somas.encode()

        if not it.get("sentido") or not it.get("link_pr"):
            pend.append("sentido do resultado e link do pull request (Texto 2)")
        # código de auditoria: SHA-256 da lista de hashes de tudo o que o leitor recebe no kit (menos nada)
        codigo = h(somas.encode())
        aud = str(it.get("auditoria_kit") or "").strip()
        if not aud:
            pend.append(f"auditoria cega do kit (montagem.yaml, auditoria_kit; o relatório cita {kid} e o código {codigo})")
        elif (not re.fullmatch(r"analises/LTS-01/kits-auditoria/[A-Za-z0-9._-]+\.md", aud) or not (cfg.raiz / aud).is_file()):
            pend.append(f"auditoria_kit precisa ser um arquivo existente em analises/LTS-01/kits-auditoria/: {aud}")
        else:
            rel_aud = (cfg.raiz / aud).read_text(encoding="utf-8")
            bloco_kit = re.search(rf"^## {re.escape(kid)}[ \t]*$(.*?)(?=^## |\Z)", rel_aud, re.M | re.S)
            corpo_aud = bloco_kit.group(1) if bloco_kit else ""
            vereditos = [l.strip() for l in corpo_aud.splitlines() if re.search(r"vered|verdict", re.sub(r"[^\w:]", "", l.lower()))]
            if not bloco_kit or codigo not in corpo_aud or vereditos != ["VEREDITO: aprovado"]:
                pend.append(f"o relatório {aud} não tem a seção '## {kid}' com o código {codigo} e 'VEREDITO: aprovado' "
                            "numa linha única e exata (o kit mudou depois da auditoria, ou ela não aprovou)")
            elif any(not citado(x["saiu"], corpo_aud) for x in entrou_por):
                pend.append(f"a seção '## {kid}' não julga a substituição de {', '.join(x['saiu'] for x in entrou_por)}")
        pronto = not pend
        base = f"analises/LTS-01/kits/{kid}"
        k = {"id": kid, "entrada": "LTS-01", "afirmacao": af,
             "subtitulo": {"pt": f"OEIS {a or pid}", "en": f"OEIS {a or pid}"},
             "tempo": TEMPO, "python": False, "colar_tudo": True,
             "requisito": {"pt": "qualquer assistente (ChatGPT, Claude ou Gemini). Não roda código: ele lê um enunciado em Lean e uma conjectura da OEIS e diz se dizem a mesma coisa. Busca e execução de código desligadas até a etapa 1 terminar; logo depois de colar, cole na conversa a entrada inteira da OEIS (o link está no texto).",
                           "en": "any assistant (ChatGPT, Claude or Gemini). No code to run: it reads a Lean statement and an OEIS conjecture and says whether they say the same thing. Search and code execution off until step 1 ends; right after pasting, paste the whole OEIS entry into the chat (the link is in the text)."},
             "roteiro": f"{base}/ROTEIRO.md",
             "etapa1": {"arquivos": [f"{base}/{arq_lean}"] if rel else [], "texto": {"arquivo": f"{base}/Texto-1-para-colar.txt"}},
             "etapa1b": {"texto": {"arquivo": f"{base}/Texto-1b-para-colar.txt"}},
             "etapa2": {"arquivos": [], "texto": {"arquivo": f"{base}/Texto-2-para-colar.txt"}},
             "voto": {"pt": "O voto é o veredito da etapa 1. As etapas 1b e 2 só acrescentam observações.",
                      "en": "The vote is the verdict of step 1. Steps 1b and 2 only add remarks."}}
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
    antigas = {a["id"]: a for a in entrada.get("afirmacoes") or []}
    novas_ids = {af for af, _ in afirmacoes}
    for aid, a in antigas.items():
        if a.get("auditorias") and aid not in novas_ids:
            raise Recusa(f"{aid} tem leitura registrada e deixaria de existir")
    lista = []
    for af, a in afirmacoes:
        velha = antigas.get(af)
        if velha and velha.get("auditorias"):
            if (velha["texto"], velha["fidelidade"]) != (a["texto"], a["fidelidade"]):
                raise Recusa(f"{af} tem leitura registrada: o texto e a fidelidade não podem mudar")
            lista.append(velha)
        else:
            lista.append(a)
    lista.sort(key=lambda a: int(a["id"][1:]))
    entrada["afirmacoes"] = lista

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
    novo[cfg.lts / "substituicoes-registro.json"] = (json.dumps(
        [{k: x[k] for k in ("saiu", "afirmacao", "motivo", "texto", "entrou", "afirmacao_nova", "posicao_nova")} for x in subs],
        ensure_ascii=False, indent=1) + "\n").encode()

    cab = ("# Gerado por analises/LTS-01/kits-ferramentas/gerar_kits.py (workflow lts01-kits.yml); não editar à mão.\n"
           "# O gerar_site.py junta estes kits aos do site/kits.yaml. sem_kit: true = kit em preparação.\n")
    novo[cfg.raiz / "site" / "kits-lts01.yaml"] = (cab + yaml.safe_dump({"kits": kits_site}, allow_unicode=True,
                                                                         sort_keys=False, width=1000)).encode()
    txt_entrada = (cfg.raiz / "entries" / "LTS-01.yaml").read_text(encoding="utf-8")
    bloco = yaml.safe_dump({"afirmacoes": entrada["afirmacoes"]}, allow_unicode=True, sort_keys=False, width=110)
    txt_novo, n = re.subn(r"^afirmacoes:.*?(?=^[^\s#-])", lambda _: bloco, txt_entrada, count=1, flags=re.M | re.S)
    if n != 1 or yaml.safe_load(txt_novo) != entrada:
        raise Recusa("não consegui substituir só o bloco afirmacoes de entries/LTS-01.yaml")
    novo[cfg.raiz / "entries" / "LTS-01.yaml"] = txt_novo.encode()

    # gravação: a pasta kits/ é refeita do zero (é inteira gerada)
    if saida.exists():
        shutil.rmtree(saida)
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
