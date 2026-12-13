#!/usr/bin/env python3
"""Partes comuns dos geradores de kits de leitura de fidelidade (LTS-01 e PAP-01), desde 09/12/2026.

Cada gerador (analises/<ESTUDO>/kits-ferramentas/gerar_kits.py) cuida do conteúdo do kit, que segue o seu
pré-registro. Aqui fica o que não depende do estudo e não pode deixar escolha depois do sorteio:

- verificar_sorteio: confere a pasta do sorteio arquivado (SHA256SUMS completo, sorteio_drand.py com o SHA-256
  registrado antes da rodada, GITHUB_REF=refs/heads/main), refaz a assinatura BLS das respostas brutas com as
  duas implementações (py_ecc e drand-client), com o controle negativo do bit trocado, e roda de novo o
  sortear.py pré-registrado exigindo saída idêntica ao sorteio.txt;
- ordem_alem: a reserva além do 50º, pela mesma conta SHA-256(semente + id);
- escolher_ativos: os N primeiros da ordem menos os descartados; quem entra é sempre o próximo; descarte
  automático só pelas falhas que o gerador confere; descarte à mão só de item ativo, antes de qualquer leitura,
  e o registro de substituições só cresce (conferido contra todas as versões dele no git);
- montar_pasta_kit: SHA256SUMS e código de auditoria do kit (SHA-256 do SHA256SUMS). O cartão do site
  (subtítulo, requisito, tempo, voto) entra no kit como CARTAO.json, e por isso no código;
- pendencia_auditoria: a porta da auditoria cega por kit (seção única "## <kit>", com o código do kit, a linha
  exata "VEREDITO: aprovado" e cada id que saiu na cadeia de substituições até ele);
- trocar_afirmacoes: refaz só o bloco afirmacoes de entries/<ESTUDO>.yaml, sem mudar afirmação com leitura.
"""
from __future__ import annotations

import dataclasses
import hashlib
import importlib.util
import json
import re
import unicodedata
import subprocess
import sys
from pathlib import Path
from typing import Callable

import yaml


class Recusa(Exception):
    """O gerador não pode seguir; nada é gravado."""


def h(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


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


def link(fonte: Fonte, rel: str) -> str:
    return f"https://github.com/{fonte.repo}/blob/{fonte.commit}/{rel}"


def citado(pid: str, texto: str) -> bool:
    return re.search(rf"(?<![A-Za-z0-9_.-]){re.escape(pid)}(?![A-Za-z0-9_])", texto) is not None


def nomes_item(pid: str) -> list[str]:
    """Formas aceitas para citar um item (13/12/2026): o identificador completo (Módulo::declaração), a forma com
    ponto (Módulo.declaração) e o curto (só a declaração). Assim um auditor cego que escreve o nome curto do item
    que saiu não precisa ter o texto editado para passar na porta."""
    out = [pid]
    if "::" in pid:
        mod, dec = pid.split("::", 1)
        out += [f"{mod}.{dec}", dec]
    return out


def citado_item(pid: str, texto: str) -> bool:
    return any(citado(x, texto) for x in nomes_item(pid))


# ---------------------------------------------------------------- 1. o sorteio arquivado

def verificar_sorteio(raiz: Path, sd, c, sha256_sd_registrado: str, sd_path: Path, metadados: dict[str, Path],
                      exigir_main: bool, n: int, log: list[str]) -> dict:
    """c = sd.Config do estudo (com c.saida = pasta do sorteio); metadados = {nome no SHA256SUMS: arquivo local}."""
    s = c.saida
    if not s.is_dir():
        raise Recusa(f"{s.relative_to(raiz)} não existe: o sorteio ainda não foi feito")
    for nome in ("sorteio.txt", "verificacao.txt", "SHA256SUMS"):
        if not (s / nome).is_file():
            raise Recusa(f"sorteio/{nome} não existe: o arquivo do sorteio está incompleto")
    listados = {}
    for linha in (s / "SHA256SUMS").read_text().splitlines():
        m = re.fullmatch(r"([0-9a-f]{64})  (\S+)", linha)
        if not m:
            raise Recusa(f"SHA256SUMS: linha fora do formato: {linha!r}")
        listados[m.group(2)] = m.group(1)
    locais = {p.name for p in s.iterdir() if p.is_file() and p.name != "SHA256SUMS"}
    if locais != {x for x in listados if "/" not in x}:
        raise Recusa("SHA256SUMS não lista exatamente os arquivos da pasta sorteio/")
    alvos = {x: s / x for x in locais}
    alvos["../sortear.py"] = c.sortear
    alvos["../sorteio-ferramentas/sorteio_drand.py"] = sd_path
    alvos.update(metadados)
    extras = {x for x in listados if "/" in x} - set(alvos)
    if extras:
        raise Recusa(f"SHA256SUMS lista arquivos que o gerador não confere: {sorted(extras)[:3]}")
    for nome, caminho in alvos.items():
        if nome not in listados:
            raise Recusa(f"SHA256SUMS não traz {nome}")
        if h(caminho.read_bytes()) != listados[nome]:
            raise Recusa(f"SHA-256 de {nome} não confere com o SHA256SUMS do sorteio")
    if listados["../sorteio-ferramentas/sorteio_drand.py"] != sha256_sd_registrado:
        raise Recusa(f"o sorteio_drand.py usado não é o registrado antes da rodada ({sha256_sd_registrado[:8]}…)")
    if h(c.sortear.read_bytes()) != c.sha256_sortear:
        raise Recusa("sortear.py difere do pré-registrado")
    verif = (s / "verificacao.txt").read_text()
    if exigir_main and "GITHUB_REF=refs/heads/main" not in verif.splitlines():
        raise Recusa("verificacao.txt não mostra o sorteio feito na main (GITHUB_REF=refs/heads/main)")
    log.append("SHA256SUMS do sorteio confere (sorteio_drand.py = o registrado antes da rodada)")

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
    falsa_arq = raiz / ".kits-rodada-falsa.json"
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
    log.append(f"BLS da rodada {c.rodada} verificada de novo (py_ecc e drand-client; controle negativo recusado)")

    r = subprocess.run([sys.executable, "-I", str(c.sortear), "sortear", str(c.checkout), randomness],
                       capture_output=True, text=True, timeout=1200)
    if r.returncode != 0 or r.stdout != (s / "sorteio.txt").read_text():
        raise Recusa("rodar de novo o sortear.py não reproduz o sorteio.txt arquivado")
    campos = dict(re.findall(r"^(\w+): (\S+)$", r.stdout, re.M))
    if campos.get("populacao") != str(c.populacao) or campos.get("sha256_lista_ordenada") != c.sha256_lista:
        raise Recusa("população ou lista diferentes das pré-registradas")
    linhas = re.findall(r"^(\d+)\t(amostra|reserva)\t(\S+)$", r.stdout, re.M)
    ordem = [pid for _, _, pid in linhas]
    if [t for _, t, _ in linhas] != ["amostra"] * n + ["reserva"] * (len(linhas) - n) or len(ordem) != len(set(ordem)):
        raise Recusa(f"sorteio.txt fora do formato ({n} de amostra, reserva na ordem)")
    log.append(f"sortear.py reproduz o sorteio.txt (semente {campos['semente']})")
    return {"ordem": ordem, "semente": campos["semente"], "randomness": randomness}


def ordem_alem(sortear: Path, checkout: Path, semente: str, ja: list[str]) -> list[str]:
    """Reserva além do 50º: a mesma ordem, SHA-256(semente + id), sobre a população do sortear.py pré-registrado."""
    spec = importlib.util.spec_from_file_location("sortear_estudo", sortear)
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    pop = m.populacao(checkout)
    tudo = sorted(pop, key=lambda pid: h((semente + pid).encode()))
    if tudo[:len(ja)] != ja:
        raise Recusa("a continuação da ordem não começa pelos itens do sorteio.txt")
    return tudo


# ---------------------------------------------------------------- 2. itens ativos, sem escolha

def ler_montagem(p: Path, permitidos: set[str], motivos_manuais: dict) -> dict:
    m = yaml.safe_load(p.read_text(encoding="utf-8")) if p.is_file() else {}
    m = m or {}
    if set(m) - {"descartes", "itens"}:
        raise Recusa(f"montagem.yaml: chaves desconhecidas {sorted(set(m) - {'descartes', 'itens'})}")
    m["descartes"] = m.get("descartes") or []
    m["itens"] = m.get("itens") or {}
    for d in m["descartes"]:
        if not isinstance(d, dict) or set(d) != {"id", "motivo", "justificativa", "data"}:
            raise Recusa(f"montagem.yaml: descarte precisa de id, motivo, justificativa e data: {d}")
        if d["motivo"] not in motivos_manuais:
            raise Recusa(f"montagem.yaml: motivo {d['motivo']!r} não é falha objetiva conferida à mão "
                         f"({', '.join(motivos_manuais)}); as outras o gerador confere sozinho")
        if len(str(d["justificativa"]).strip()) < 20:
            raise Recusa(f"montagem.yaml: justificativa curta demais no descarte de {d['id']}")
        if not re.fullmatch(r"\d{4}-\d{2}-\d{2}", str(d["data"])):
            raise Recusa(f"montagem.yaml: data do descarte de {d['id']} fora do formato AAAA-MM-DD")
    for pid, it in m["itens"].items():
        if it is not None and not isinstance(it, dict):
            raise Recusa(f"montagem.yaml: item {pid} precisa ser um mapa de campos")
        if set(it or {}) - permitidos:
            raise Recusa(f"montagem.yaml: campos desconhecidos em {pid}: {sorted(set(it) - permitidos)}")
    return m


def registro_antes_da_primeira_leitura(raiz: Path, entrada_rel: str, reg_rel: str) -> list:
    """Registro de substituições como estava no commit anterior ao primeiro em que a entrada teve uma leitura
    (no git; --full-history, para um merge não esconder o commit da leitura; vale a interseção entre os pais
    sem leitura). Sem .git (testes), o registro da cópia de trabalho."""
    if not (raiz / ".git").exists():
        p = raiz / reg_rel
        return json.loads(p.read_text()) if p.is_file() else []
    git = lambda *a: subprocess.run(["git", "-C", str(raiz), *a], capture_output=True, text=True)

    def tem_leitura(c: str) -> bool:
        e = yaml.safe_load(git("show", f"{c}:{entrada_rel}").stdout or "{}") or {}
        return any(a.get("auditorias") for a in e.get("afirmacoes") or [])
    comuns = None
    for c in git("rev-list", "--full-history", "--topo-order", "HEAD", "--", entrada_rel).stdout.split():
        if not tem_leitura(c):
            continue
        for pai in git("rev-list", "--parents", "-n", "1", c).stdout.split()[1:]:
            if git("cat-file", "-e", f"{pai}:{entrada_rel}").returncode == 0 and tem_leitura(pai):
                continue
            r = git("show", f"{pai}:{reg_rel}")
            ids = {x["saiu"] for x in json.loads(r.stdout)} if r.returncode == 0 else set()
            comuns = ids if comuns is None else comuns & ids
    if comuns is not None:
        return [{"saiu": i} for i in sorted(comuns)]
    p = raiz / reg_rel
    return json.loads(p.read_text()) if p.is_file() else []


def escolher_ativos(*, raiz: Path, ordem: list[str], n: int, estender: Callable[[], list[str]],
                    com_leitura: set[str], falha_auto: Callable[[str], tuple[str, str] | None],
                    descartes: list[dict], motivos_manuais: dict, conferir_manual: Callable[[dict], None],
                    entrada_rel: str, reg_rel: str) -> tuple[list, list]:
    """Devolve (ativos, substituições). ativos = [(id, afirmação, posição)]. Os n do sorteio são A1–An, na ordem;
    quem entra por substituição recebe o próximo número livre; nenhum id é reutilizado."""
    ordem = list(ordem)
    af_de = {pid: f"A{i}" for i, pid in enumerate(ordem[:n], 1)}
    prox = [n + 1]
    fora: dict[str, tuple[str, str]] = {}
    subs: list[dict] = []
    estendida = [False]

    def ativos() -> list[str]:
        nonlocal ordem
        out = [pid for pid in ordem if pid not in fora][:n]
        if len(out) < n and not estendida[0]:
            ordem = estender()
            estendida[0] = True
            return ativos()
        if len(out) < n:
            raise Recusa(f"a população acabou antes de completar {n} itens")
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
                r = falha_auto(pid)
                if r:
                    falha = (pid, *r)
                    break
            if not falha:
                return
            descartar(*falha)

    automaticos()
    ja = {x["saiu"] for x in registro_antes_da_primeira_leitura(raiz, entrada_rel, reg_rel)} if com_leitura else set()
    for d in descartes:
        if com_leitura and d["id"] not in ja:
            raise Recusa(f"descarte de {d['id']}: o pré-registro exige a substituição decidida antes de qualquer "
                         "leitura, e já há leitura registrada")
        conferir_manual(d)
        if d["id"] not in ativos():
            raise Recusa(f"descarte de {d['id']}: só se descarta um item ativo naquele momento "
                         f"(ativos: {', '.join(ativos())}); não dá para pular a reserva")
        descartar(d["id"], d["motivo"], f"{motivos_manuais[d['motivo']]}: {d['justificativa']} ({d['data']})")
        automaticos()
    checar_acrescimo(raiz, reg_rel, subs)
    return [(pid, af_de[pid], ordem.index(pid) + 1) for pid in ativos()], subs


def checar_acrescimo(raiz: Path, reg_rel: str, subs: list[dict]) -> None:
    """O registro de substituições só cresce: nenhuma versão dele (cópia de trabalho e todo o histórico do git)
    pode deixar de ser prefixo das substituições de agora."""
    reg = raiz / reg_rel
    versoes = [json.loads(reg.read_text()) if reg.is_file() else []]
    if (raiz / ".git").exists():
        hs = subprocess.run(["git", "-C", str(raiz), "rev-list", "--full-history", "--all", "--", reg_rel],
                            capture_output=True, text=True).stdout.split()
        for hh in hs:
            r = subprocess.run(["git", "-C", str(raiz), "show", f"{hh}:{reg_rel}"], capture_output=True, text=True)
            if r.returncode == 0:
                versoes.append(json.loads(r.stdout))
    chave = lambda x: (x["saiu"], x["motivo"], x["texto"], x["entrou"], x["afirmacao_nova"])
    if any([chave(x) for x in subs[:len(v)]] != [chave(x) for x in v] for v in versoes):
        raise Recusa("as substituições já registradas (substituicoes-registro.json) mudaram ou sumiram: descartes "
                     "só podem ser acrescentados, nunca retirados nem reordenados")


def registro_json(subs: list[dict]) -> bytes:
    return (json.dumps([{k: x[k] for k in ("saiu", "afirmacao", "motivo", "texto", "entrou", "afirmacao_nova", "posicao_nova")}
                        for x in subs], ensure_ascii=False, indent=1) + "\n").encode()


def cadeia(pid: str, subs: list[dict]) -> list[dict]:
    """Quem saiu para este entrar, e quem saiu antes dele (a cadeia inteira)."""
    out, fila = [], [pid]
    while fila:
        alvo = fila.pop()
        for x in subs:
            if x["entrou"] == alvo:
                out.append(x)
                fila.append(x["saiu"])
    return out


# ---------------------------------------------------------------- 3. o kit e a porta da auditoria

def preencher(modelo: str, campos: dict) -> str:
    out = modelo
    for k, v in campos.items():
        out = out.replace("{{" + k + "}}", v)
    resto = re.findall(r"\{\{[A-Z_]+\}\}", out)
    if resto:
        raise Recusa(f"campo do kit-modelo sem valor: {sorted(set(resto))}")
    return out


def cartao_json(k: dict) -> bytes:
    """O kit inteiro como o site o lê (cartão, página, arquivos, regras extras), menos sem_kit; entra no código."""
    return (json.dumps({c: x for c, x in k.items() if c != "sem_kit"}, ensure_ascii=False, sort_keys=True, indent=1)
            + "\n").encode()


def montar_pasta_kit(novo: dict, pasta: Path, subs_cadeia: list[dict], k_site: dict) -> str:
    """Acrescenta SUBSTITUICOES.txt, CARTAO.json e SHA256SUMS à pasta (em memória); devolve o código de auditoria."""
    novo[pasta / "SUBSTITUICOES.txt"] = "".join(f"{x['saiu']}\t{x['motivo']}\n" for x in subs_cadeia).encode()
    novo[pasta / "CARTAO.json"] = cartao_json(k_site)
    somas = "".join(f"{h(c)}  {p.name}\n" for p, c in sorted(novo.items()) if p.parent == pasta)
    novo[pasta / "SHA256SUMS"] = somas.encode()
    return h(somas.encode())


def secoes_auditoria(texto: str, kid: str) -> list[str]:
    return re.findall(rf"^## {re.escape(kid)}[ \t]*$(.*?)(?=^## |\Z)", texto, re.M | re.S)


# Desde 12/12/2026 (ressalva (b) da auditoria do gerador da PAP-01): a porta não olha só as linhas com
# "veredito/verdict". Uma seção aprovada não pode ter outra linha de conclusão ("Conclusão: reprovado",
# "Resultado: …", "Decisão: …", "Status: …", "Parecer: …") nem palavra de reprovação em lugar nenhum.
_CONCLUSAO = re.compile(r"^\W*(conclus\w*|resultado|result|decis\w*|decision|status|parecer|outcome|veredit\w*|verdict)\W*:", re.I)
_REPROVA = re.compile(r"reprova|rejeit|recus|rejected|reject|not\s+approv|n[ãa]o\s+aprov|n[ãa]o\s+deve\s+abrir|must\s+not\s+open|"
                      r"failed\b|\bfail\b|falha\s*\(\s*[a-e]\s*\)", re.I)
_BLOQ = re.compile(r"^\W*(bloqueantes?|blocking|blockers?)\W*:?\s*(.*)$", re.I)
_NADA = re.compile(r"^\W*(nenhum|nenhuma|none|n/a|—|-)?\W*$|^\W*(nenhum|nenhuma|none)\b", re.I)


# Desde 13/12/2026: "falha (c)" ou "caso (c)" (qualquer letra de a a e) descrevem o MOTIVO de um item que saiu; na
# linha SUBSTITUIÇÕES/SUBSTITUTIONS, ou numa linha que cita um item que saiu (identificador completo ou curto), não
# contam como reprovação. Em qualquer outra linha, "falha (x)" continua fechando o kit. As outras palavras de
# reprovação valem em toda a seção, inclusive nessas linhas.
_MOTIVO_LETRA = re.compile(r"\b(?:falha|caso|failure|case)\s*\(\s*[a-e]\s*\)", re.I)
_LINHA_SUBS = re.compile(r"^\W*(substitui\w*|substitutions?)\b", re.I)


# Também (13/12/2026): "sem falha (b)", "nenhuma falha (x)", "não há falha (x)", "no failure (x)" negam a falha; e no bloco
# RESSALVAS/CAVEATS (do título até BLOQUEANTES ou VEREDITO) uma menção a "falha (x)" é ressalva, não reprovação: o que
# reprova continua sendo BLOQUEANTES com conteúdo, a linha VEREDITO ou outra palavra de reprovação.
_NEGA_LETRA = re.compile(r"\b(?:sem|nenhuma|n[ãa]o\s+h[áa]|no|without|not\s+a)\s+(?:falha|failure)\s*\(\s*[a-e]\s*\)", re.I)
_LINHA_RESS = re.compile(r"^\W*(ressalvas?|caveats?)\b", re.I)
_FIM_RESS = re.compile(r"^\W*(bloqueantes?|blocking|blockers?|vered\w*|verdict)\b", re.I)


# Desde 13/12/2026 (tarde), depois de um auditor cego da porta achar relatórios que reprovam e passavam (sinônimos fora
# da lista, veredito copiado num bloco indentado, retratação depois do VEREDITO, bloqueante com outro título, "nenhum,
# exceto…", "Parecer final:", "não procede: … falha (c)", dupla negação, caracteres invisíveis): a porta passa a exigir
# um FORMATO FIXO, além da lista de palavras. (1) "VEREDITO: aprovado" sem recuo, como última linha não vazia; (2) sem
# cerca de código; (3) uma única linha "BLOQUEANTES: nenhum" (com ou sem "- " e ponto final) e nenhuma outra menção a
# bloqueante, em lugar nenhum; (4) sem caractere invisível (categoria Cf) nem letra cirílica; (5) linha de conclusão
# reconhecida mesmo com qualificador ("Parecer final:"); (6) "falha (x)" só vira motivo numa linha que cita o item que
# saiu se a linha não tiver negação; (7) "não há falha (x)" só é negação se nada antes, na mesma oração, negar de novo.
_BLOQ_EXATO = re.compile(r"^(?:- )?(?:BLOQUEANTES|BLOCKING|BLOCKERS): (?:[Nn]enhum|[Nn]one)\.?$")
_BLOQ_PALAVRA = re.compile(r"bloque|blocker|blocking|imped(?:e|imento)", re.I)
_NEGACAO = re.compile(r"\b(?:n[ãa]o|not|nem|never|nunca|cannot|can't|n'?t)\b", re.I)
_CONCLUSAO_LIVRE = re.compile(r"^\W*(conclus\w*|resultado|result|decis\w*|decision|status|parecer|outcome|veredit\w*|verdict)\b[^:\n]{0,40}:", re.I)
_REPROVA_MAIS = re.compile(r"inaceit|unacceptabl|n[ãa]o\s+(?:posso|pode|consigo|d[áa]\s+para)\s+aprov|"
                           r"cannot\s+approv|can't\s+approv|\bfails\b|rejei[çc]|n[ãa]o\s+est[áa]\s+pront|not\s+ready|"
                           r"n[ãa]o\s+procede|does\s+not\s+hold|retir\w*\s+a\s+aprova|withdraw|condicionad|conditional", re.I)


def _formato_ok(sec: str) -> bool:
    if any(unicodedata.category(c) == "Cf" or "\u0400" <= c <= "\u04ff" for c in sec):
        return False
    if "```" in sec or "~~~" in sec:
        return False
    cruas = [l for l in sec.splitlines() if l.strip()]
    if not cruas or cruas[-1] != "VEREDITO: aprovado":
        return False
    bloq = [l for l in cruas if _BLOQ_PALAVRA.search(l)]
    return len(bloq) == 1 and _BLOQ_EXATO.match(bloq[0].strip()) is not None


def _nega_sem_negacao_antes(m: re.Match) -> str:
    oracao = re.split(r"[.;:,()\[\]]", m.string[:m.start()])[-1]  # só a oração em que a negação está
    return m.group(0) if _NEGACAO.search(oracao) else "[sem falha]"


def veredito_ok(sec: str, saidos: list[str] | tuple[str, ...] = ()) -> bool:
    if not _formato_ok(sec):
        return False
    out, em_ress = [], False
    for l in sec.splitlines():
        n = unicodedata.normalize("NFKC", l)
        if _LINHA_RESS.match(n):
            em_ress = True
        elif _FIM_RESS.match(n):
            em_ress = False
        n = _NEGA_LETRA.sub(_nega_sem_negacao_antes, n)
        if (em_ress or _LINHA_SUBS.match(n)
                or (any(citado_item(x, n) for x in saidos) and not _NEGACAO.search(_NEGA_LETRA.sub("", n)))):
            n = _MOTIVO_LETRA.sub("[motivo ou ressalva]", n)
        out.append(n)
    if _REPROVA_MAIS.search("\n".join(out)):
        return False
    sec = "\n".join(out)
    linhas = [l.strip() for l in sec.splitlines()]
    # 13/12/2026: conta como linha de veredito a que COMEÇA com veredito/verdict (uma conclusão); citar "a linha VERDICT"
    # ou "o veredito do autor" no meio de uma frase é discussão (reprovação no meio da frase continua pega por _REPROVA)
    vered = [l for l in linhas if re.match(r"[\W_]*(vered|verdict)", l, re.I)]
    if vered != ["VEREDITO: aprovado"]:
        return False
    outras = [l for l in linhas if (_CONCLUSAO.search(unicodedata.normalize("NFKC", l)) or _CONCLUSAO_LIVRE.search(unicodedata.normalize("NFKC", l)))
              and l != "VEREDITO: aprovado"]
    if outras:
        return False
    if _REPROVA.search(unicodedata.normalize("NFKC", sec)):
        return False
    # "BLOQUEANTES: …" só passa vazio de conteúdo ("nenhum"); com o título sozinho, a primeira linha seguinte decide
    for i, l in enumerate(linhas):
        m = _BLOQ.match(l)
        if not m:
            continue
        resto = m.group(2).strip()
        if not resto:
            prox = next((x for x in linhas[i + 1:] if x), "")
            resto = prox
        if not _NADA.match(resto):
            return False
    return True


def pendencia_auditoria(raiz: Path, pasta_aud_rel: str, aud: str, kid: str, codigo: str, subs_cadeia: list[dict]) -> str | None:
    """None se a auditoria cega aprova este conteúdo do kit; senão o texto da pendência."""
    if not aud:
        return f"auditoria cega do kit (montagem.yaml, auditoria_kit; o relatório cita {kid} e o código {codigo})"
    if not re.fullmatch(rf"{re.escape(pasta_aud_rel)}/[A-Za-z0-9._-]+\.md", aud) or not (raiz / aud).is_file():
        return f"auditoria_kit precisa ser um arquivo existente em {pasta_aud_rel}/: {aud}"
    secs = []
    for rel in sorted((raiz / pasta_aud_rel).glob("*.md")):
        secs += secoes_auditoria(rel.read_text(encoding="utf-8"), kid)
    sec = secoes_auditoria((raiz / aud).read_text(encoding="utf-8"), kid)
    saidos = [x["saiu"] for x in subs_cadeia]
    if len(secs) != 1 or len(sec) != 1 or codigo not in sec[0] or not veredito_ok(sec[0], saidos):
        return (f"o relatório {aud} não tem uma única seção '## {kid}' (em todo {pasta_aud_rel}/) com o código {codigo} "
                "e 'VEREDITO: aprovado' numa linha única e exata (o kit mudou depois da auditoria, ou ela não aprovou)")
    falta = [x["saiu"] for x in subs_cadeia if not citado_item(x["saiu"], sec[0])]
    if falta:
        return f"a seção '## {kid}' não julga a substituição de {', '.join(falta)}"
    return None


# ---------------------------------------------------------------- 4. a entrada

def trocar_afirmacoes(txt_entrada: str, entrada: dict, novas: list[tuple[str, dict]]) -> tuple[str, dict]:
    """Afirmações sem leitura são refeitas; as com leitura não podem mudar nem sumir. Troca só o bloco afirmacoes."""
    antigas = {a["id"]: a for a in entrada.get("afirmacoes") or []}
    novas_ids = {af for af, _ in novas}
    for aid, a in antigas.items():
        if a.get("auditorias") and aid not in novas_ids:
            raise Recusa(f"{aid} tem leitura registrada e deixaria de existir")
    lista = []
    for af, a in novas:
        velha = antigas.get(af)
        if velha and velha.get("auditorias"):
            if (velha["texto"], velha.get("fidelidade")) != (a["texto"], a["fidelidade"]):
                raise Recusa(f"{af} tem leitura registrada: o texto e a fidelidade não podem mudar")
            lista.append(velha)
        else:
            lista.append(a)
    lista.sort(key=lambda a: int(a["id"][1:]))
    entrada = {**entrada, "afirmacoes": lista}
    bloco = yaml.safe_dump({"afirmacoes": lista}, allow_unicode=True, sort_keys=False, width=110)
    txt_novo, k = re.subn(r"^afirmacoes:.*?(?=^[^\s#-])", lambda _: bloco, txt_entrada, count=1, flags=re.M | re.S)
    if k != 1 or yaml.safe_load(txt_novo) != entrada:
        raise Recusa("não consegui substituir só o bloco afirmacoes da entrada")
    return txt_novo, entrada


def sinais_vazamento(nome_txt: list[tuple[str, str]], sinais: list[str], kid: str) -> None:
    for nome, txt in nome_txt:
        for s in sinais:
            if s and s in txt:
                raise Recusa(f"{kid}: {nome} contém material da etapa 2 ({s[:60]!r})")
