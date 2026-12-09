#!/usr/bin/env python3
"""PAP-01: sorteio com a rodada 6721886 do drand (pré-registro PAP-01, seção 5).

O que faz, nesta ordem, e para no primeiro problema sem escrever nada em analises/PAP-01/sorteio/:
  1. confere o SHA-256 do sortear.py pré-registrado (af4875b6…4f4b); o sortear.py não é alterado;
  2. recusa rodar antes da hora da rodada (gênese + (rodada − 1) × período = 12/12/2026 15h00 UTC)
     e recusa se a pasta de saída já existir (o primeiro sorteio arquivado é o que vale);
  3. busca /info e a rodada em todos os relays fixados abaixo e guarda as respostas brutas;
     exige chave pública, chain hash, período e gênese iguais aos fixados, e que todos os relays
     que responderam devolvam a mesma rodada (mesma assinatura); basta um relay responder;
  4. verifica a assinatura BLS com duas implementações publicadas e independentes: py_ecc
     (G2Basic, DST ..._NUL_, a do esquema pedersen-bls-chained) e o cliente oficial drand-client
     (verificar_oficial.mjs); as duas também têm de recusar a mesma assinatura com um bit trocado;
  5. randomness = SHA-256(assinatura), conferido contra o campo `randomness` da resposta;
  6. roda `python3 -I sortear.py sortear <checkout> <randomness>`; o sortear.py confere os SHA-256
     dos 120 arquivos do catálogo (manifesto) e combina: semente = SHA-256(semente_publicada + randomness),
     ordem = SHA-256(semente + id), 10 menores = amostra, 40 seguintes = reserva;
  7. confere tamanho (7.345) e SHA-256 da lista da população (75ea1359…fbcf), a semente impressa
     contra a calculada aqui, e que saíram 10 itens da amostra e 40 de reserva;
  8. só então grava em analises/PAP-01/sorteio/: respostas brutas do drand, verificacao.txt,
     sorteio.txt (saída integral do sortear.py) e SHA256SUMS.

Não há parâmetro que mude rodada, cadeia, semente, relays, n ou o script: tudo está fixado neste
arquivo. O único argumento é o caminho do checkout do catálogo, cujos arquivos o próprio
sortear.py confere por SHA-256. A cadeia quicknet (alternativa da seção 5, só se a cadeia padrão
deixar de existir) não está aqui de propósito: usá-la exige um desvio datado e uma mudança neste
arquivo com auditoria cega, para que não haja como escolher entre duas aleatoriedades.

Uso (só no Actions, workflow pap01-sorteio.yml):
  python3 -I sorteio_drand.py --checkout <pasta do paper-lib-entire-catalog no commit 34060a3>
"""
from __future__ import annotations

import argparse
import datetime as dt
import hashlib
import json
import os
import platform
import re
import subprocess
import sys
import urllib.request
from dataclasses import dataclass, field
from pathlib import Path
from typing import Callable

AQUI = Path(__file__).resolve().parent
PAP01 = AQUI.parent

# ---- Fixado pelo pré-registro PAP-01, seção 5 (não muda) ----
CHAIN_HASH = "8990e7a9aaed2ffed73dbd7092123d6f289930540d7651336225dc172e51b2ce"
# Chave pública da cadeia padrão da League of Entropy (pedersen-bls-chained, chave em G1).
CHAVE_PUBLICA = ("868f005eb8e6e4ca0a47c8a77ceaa5309a47978a7c71bc5cce96366b5d7a569937c529ee"
                 "da66c7293784a9402801af31")
PERIODO = 30
GENESE = 1595431050
RODADA = 6721886
SEMENTE_PUBLICADA = "bb1b8fe603d8a677e279cafca23c6487"
SHA256_SORTEAR = "af4875b6deba523c8011d6d2c12737bf50735563772120bf996250640db64f4b"
POPULACAO = 7345
SHA256_LISTA = "75ea1359f01940319c0d7013467bc62743e37927e97dc58a348b7cf9879dfbcf"
N, RESERVA = 10, 40
RELAYS = (
    "https://api.drand.sh",
    "https://api2.drand.sh",
    "https://api3.drand.sh",
    "https://drand.cloudflare.com",
)
SAIDA = PAP01 / "sorteio"


class Recusa(Exception):
    """O sorteio não pode seguir; nada é gravado."""


def sha256_hex(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def hora_da_rodada(genese: int, periodo: int, rodada: int) -> int:
    return genese + (rodada - 1) * periodo


def buscar_http(url: str) -> bytes:
    req = urllib.request.Request(url, headers={"User-Agent": "faros-pap01-sorteio"})
    with urllib.request.urlopen(req, timeout=30) as r:
        if r.status != 200:
            raise OSError(f"HTTP {r.status}")
        return r.read()


@dataclass
class Config:
    chain_hash: str
    chave_publica: str
    periodo: int
    genese: int
    rodada: int
    semente_publicada: str
    sortear: Path
    sha256_sortear: str
    populacao: int
    sha256_lista: str
    relays: tuple[str, ...]
    saida: Path
    checkout: Path
    buscar: Callable[[str], bytes] = buscar_http
    agora: Callable[[], float] = lambda: dt.datetime.now(dt.timezone.utc).timestamp()
    node_dir: Path = AQUI
    log: list[str] = field(default_factory=list)


def config_real(checkout: Path) -> Config:
    return Config(CHAIN_HASH, CHAVE_PUBLICA, PERIODO, GENESE, RODADA, SEMENTE_PUBLICADA,
                  PAP01 / "sortear.py", SHA256_SORTEAR, POPULACAO, SHA256_LISTA, RELAYS, SAIDA,
                  checkout)


# ---- Verificação BLS ----
def mensagem_encadeada(assinatura_anterior: str, rodada: int) -> bytes:
    """pedersen-bls-chained: mensagem = SHA-256(assinatura_anterior || rodada em 8 bytes big-endian)."""
    return hashlib.sha256(bytes.fromhex(assinatura_anterior) + rodada.to_bytes(8, "big")).digest()


def verificar_py_ecc(chave: str, assinatura: str, assinatura_anterior: str, rodada: int) -> bool:
    from py_ecc.bls import G2Basic  # DST BLS_SIG_BLS12381G2_XMD:SHA-256_SSWU_RO_NUL_
    try:
        return bool(G2Basic.Verify(bytes.fromhex(chave),
                                   mensagem_encadeada(assinatura_anterior, rodada),
                                   bytes.fromhex(assinatura)))
    except Exception:
        return False


def verificar_oficial(cfg: Config, info_arq: Path, rodada_arq: Path) -> tuple[bool, str]:
    r = subprocess.run(["node", str(cfg.node_dir / "verificar_oficial.mjs"), str(info_arq),
                        str(rodada_arq), str(cfg.rodada), cfg.chain_hash, cfg.chave_publica],
                       cwd=cfg.node_dir, capture_output=True, text=True, timeout=300)
    saida = (r.stdout + r.stderr).strip()
    return r.returncode == 0 and r.stdout.strip().splitlines()[-1:] == ["VALIDO"], saida


def trocar_um_bit(hex_: str) -> str:
    b = bytearray(bytes.fromhex(hex_))
    b[-1] ^= 0x01
    return b.hex()


# ---- Execução ----
def executar(cfg: Config) -> dict:
    log = cfg.log

    # 1. script pré-registrado intacto
    obtido = sha256_hex(cfg.sortear.read_bytes())
    if obtido != cfg.sha256_sortear:
        raise Recusa(f"sortear.py: SHA-256 {obtido} difere do pré-registrado {cfg.sha256_sortear}")
    log.append(f"sortear.py SHA-256 {obtido} (igual ao pré-registrado)")

    # 2. hora da rodada e pasta de saída
    hora = hora_da_rodada(cfg.genese, cfg.periodo, cfg.rodada)
    agora = cfg.agora()
    hora_txt = dt.datetime.fromtimestamp(hora, dt.timezone.utc).isoformat()
    agora_txt = dt.datetime.fromtimestamp(agora, dt.timezone.utc).isoformat()
    if agora < hora:
        raise Recusa(f"antes da hora da rodada {cfg.rodada} ({hora_txt}); agora {agora_txt}")
    log.append(f"hora da rodada {cfg.rodada}: {hora_txt}; agora {agora_txt}")
    if cfg.saida.exists():
        raise Recusa(f"{cfg.saida} já existe: o sorteio já foi arquivado e não se repete")

    # 3. busca nos relays
    brutos: dict[str, tuple[bytes, bytes]] = {}
    for relay in cfg.relays:
        try:
            info_b = cfg.buscar(f"{relay}/{cfg.chain_hash}/info")
            rod_b = cfg.buscar(f"{relay}/{cfg.chain_hash}/public/{cfg.rodada}")
        except Exception as e:  # relay fora do ar: registra e segue para o próximo
            log.append(f"relay {relay}: sem resposta ({type(e).__name__}: {e})")
            continue
        brutos[relay] = (info_b, rod_b)
        log.append(f"relay {relay}: respondeu (/info {len(info_b)} bytes, rodada {len(rod_b)} bytes)")
    if not brutos:
        raise Recusa("nenhum relay respondeu; tentar de novo mais tarde (a rodada é pública para sempre)")

    assinaturas = set()
    for relay, (info_b, rod_b) in brutos.items():
        try:
            info, rod = json.loads(info_b), json.loads(rod_b)
        except ValueError:
            raise Recusa(f"relay {relay}: resposta não é JSON")
        if (info.get("hash") or info.get("chain_hash")) != cfg.chain_hash:
            raise Recusa(f"relay {relay}: chain hash do /info difere do fixado")
        if info.get("public_key") != cfg.chave_publica:
            raise Recusa(f"relay {relay}: chave pública do /info difere da fixada")
        if info.get("period") != cfg.periodo or info.get("genesis_time") != cfg.genese:
            raise Recusa(f"relay {relay}: período ou gênese do /info diferem dos fixados")
        if (info.get("schemeID") or info.get("scheme")) != "pedersen-bls-chained":
            raise Recusa(f"relay {relay}: esquema diferente de pedersen-bls-chained")
        if rod.get("round") != cfg.rodada:
            raise Recusa(f"relay {relay}: devolveu a rodada {rod.get('round')}, não {cfg.rodada}")
        for campo in ("signature", "previous_signature", "randomness"):
            if not isinstance(rod.get(campo), str) or not re.fullmatch(r"[0-9a-f]+", rod[campo]):
                raise Recusa(f"relay {relay}: campo {campo} ausente ou fora do formato hex")
        assinaturas.add((rod["signature"], rod["previous_signature"], rod["randomness"]))
    if len(assinaturas) != 1:
        raise Recusa("os relays devolveram rodadas diferentes")
    assinatura, anterior, randomness_campo = assinaturas.pop()

    # 4. assinatura BLS, duas implementações, e controle negativo
    relay0 = next(iter(brutos))
    tmp = cfg.saida.parent / f".{cfg.saida.name}.tmp"
    if tmp.exists():
        for f in tmp.iterdir():
            f.unlink()
    tmp.mkdir(parents=True, exist_ok=True)
    try:
        info_arq, rod_arq = tmp / "info.json", tmp / "rodada.json"
        info_arq.write_bytes(brutos[relay0][0])
        rod_arq.write_bytes(brutos[relay0][1])
        ok_py = verificar_py_ecc(cfg.chave_publica, assinatura, anterior, cfg.rodada)
        ok_of, saida_of = verificar_oficial(cfg, info_arq, rod_arq)
        falsa = json.loads(brutos[relay0][1])
        falsa["signature"] = trocar_um_bit(assinatura)
        falsa["randomness"] = sha256_hex(bytes.fromhex(falsa["signature"]))
        falsa_arq = tmp / "rodada_falsa.json"
        falsa_arq.write_text(json.dumps(falsa))
        neg_py = verificar_py_ecc(cfg.chave_publica, falsa["signature"], anterior, cfg.rodada)
        neg_of, saida_neg = verificar_oficial(cfg, info_arq, falsa_arq)
    finally:
        for f in tmp.iterdir():
            f.unlink()
        tmp.rmdir()
    log.append(f"BLS py_ecc G2Basic: {'válida' if ok_py else 'INVÁLIDA'}")
    log.append(f"BLS drand-client (oficial): {'válida' if ok_of else 'INVÁLIDA'} [{saida_of}]")
    log.append(f"controle (assinatura com 1 bit trocado): py_ecc {'aceitou' if neg_py else 'recusou'}, "
               f"drand-client {'aceitou' if neg_of else 'recusou'} [{saida_neg}]")
    if not (ok_py and ok_of):
        raise Recusa("assinatura BLS da rodada não verificada")
    if neg_py or neg_of:
        raise Recusa("um verificador aceitou a assinatura alterada: verificação não confiável")

    # 5. randomness
    randomness = sha256_hex(bytes.fromhex(assinatura))
    if randomness != randomness_campo:
        raise Recusa("campo randomness difere de SHA-256(assinatura)")
    log.append(f"randomness = SHA-256(assinatura) = {randomness}")

    # 6. sortear.py pré-registrado, sem alteração
    r = subprocess.run([sys.executable, "-I", str(cfg.sortear), "sortear", str(cfg.checkout), randomness],
                       capture_output=True, text=True, timeout=600)
    if r.returncode != 0:
        raise Recusa(f"sortear.py terminou com erro: {(r.stdout + r.stderr).strip()}")
    saida_sorteio = r.stdout

    # 7. conferências da saída
    campos = dict(re.findall(r"^(\w+): (\S+)$", saida_sorteio, re.M))
    if campos.get("populacao") != str(cfg.populacao):
        raise Recusa(f"população {campos.get('populacao')} difere da pré-registrada {cfg.populacao}")
    if campos.get("sha256_lista_ordenada") != cfg.sha256_lista:
        raise Recusa("SHA-256 da lista da população difere do pré-registrado")
    semente = sha256_hex((cfg.semente_publicada + randomness).encode())
    if campos.get("semente") != semente:
        raise Recusa("semente impressa pelo sortear.py difere da calculada aqui")
    linhas = re.findall(r"^(\d+)\t(amostra|reserva)\t(\S+)$", saida_sorteio, re.M)
    if ([int(i) for i, _, _ in linhas] != list(range(1, N + RESERVA + 1))
            or [t for _, t, _ in linhas] != ["amostra"] * N + ["reserva"] * RESERVA):
        raise Recusa("saída do sortear.py fora do formato esperado (10 de amostra e 40 de reserva)")
    log.append(f"população {cfg.populacao}, SHA-256 da lista {cfg.sha256_lista} (iguais aos pré-registrados)")
    log.append(f"semente final = SHA-256(semente_publicada + randomness) = {semente}")

    # 8. arquivo
    cfg.saida.mkdir(parents=True)
    arquivos = {}
    for i, (relay, (info_b, rod_b)) in enumerate(brutos.items(), 1):
        nome = re.sub(r"[^a-z0-9]+", "-", relay.split("//", 1)[1]).strip("-")
        arquivos[f"drand_info_{i}_{nome}.json"] = info_b
        arquivos[f"drand_rodada_{cfg.rodada}_{i}_{nome}.json"] = rod_b
    arquivos["sorteio.txt"] = saida_sorteio.encode()
    ambiente = [
        f"GITHUB_SHA={os.environ.get('GITHUB_SHA', '')}",
        f"GITHUB_REF={os.environ.get('GITHUB_REF', '')}",
        f"GITHUB_RUN_ID={os.environ.get('GITHUB_RUN_ID', '')}",
        f"GITHUB_RUN_ATTEMPT={os.environ.get('GITHUB_RUN_ATTEMPT', '')}",
        f"python {platform.python_version()}",
    ]
    verificacao = "\n".join([
        "PAP-01: verificação do sorteio (sorteio_drand.py)",
        f"cadeia {cfg.chain_hash}, período {cfg.periodo} s, gênese {cfg.genese}",
        f"chave pública {cfg.chave_publica}",
        f"rodada {cfg.rodada}",
        f"assinatura {assinatura}",
        f"assinatura_anterior {anterior}",
        f"mensagem SHA-256(assinatura_anterior || rodada) = {mensagem_encadeada(anterior, cfg.rodada).hex()}",
        f"semente publicada {cfg.semente_publicada}",
        "",
        *log,
        "",
        *ambiente,
        "",
    ])
    arquivos["verificacao.txt"] = verificacao.encode()
    for nome, conteudo in arquivos.items():
        (cfg.saida / nome).write_bytes(conteudo)
    somas = [f"{sha256_hex(c)}  {n}" for n, c in sorted(arquivos.items())]
    somas.append(f"{sha256_hex(cfg.sortear.read_bytes())}  ../sortear.py")
    somas.append(f"{sha256_hex(Path(__file__).read_bytes())}  ../sorteio-ferramentas/sorteio_drand.py")
    for rel in sorted(str(p.relative_to(cfg.checkout)) for p in (cfg.checkout / "fields").glob("*/data/*")
                      if p.name in ("named_results.csv.gz", "results.jsonl.gz", "works.csv", "megatheorems.csv")):
        somas.append(f"{sha256_hex((cfg.checkout / rel).read_bytes())}  catalogo/{rel}")
    (cfg.saida / "SHA256SUMS").write_text("\n".join(somas) + "\n")
    return {"randomness": randomness, "semente": semente, "sorteio": saida_sorteio}


def main() -> None:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--checkout", required=True, type=Path)
    args = ap.parse_args()
    cfg = config_real(args.checkout.resolve())
    # Só no Actions e na main (o arquivo do workflow também exige a main; aqui é a segunda trava,
    # contra um arquivo feito à mão por engano). A garantia de fato é que qualquer pessoa pode
    # recalcular o resultado a partir da rodada pública e da lista fixada por hash.
    if os.environ.get("GITHUB_ACTIONS") != "true" or os.environ.get("GITHUB_REF") != "refs/heads/main":
        sys.exit("RECUSADO: o sorteio real só roda no GitHub Actions, na main (GITHUB_ACTIONS/GITHUB_REF)")
    try:
        res = executar(cfg)
    except Recusa as e:
        print("\n".join(cfg.log))
        sys.exit(f"RECUSADO: {e}")
    print("\n".join(cfg.log))
    print(res["sorteio"])


if __name__ == "__main__":
    main()
