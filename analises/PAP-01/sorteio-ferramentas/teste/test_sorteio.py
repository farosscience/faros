#!/usr/bin/env python3
"""Testes do sorteio_drand.py com uma rodada antiga do drand e uma lista de mentira.

PAP-01 (adaptado dos testes da LTS-01). Não usa a rodada 6721886 nem a lista real: a rodada é a
1000 da cadeia padrão (dados reais do mainnet, copiados dos testes do cliente oficial drand-client,
commit a9c24d4; a assinatura é verificada aqui pelas duas implementações), e a população vem de um
catálogo falso de 30 campos gerado aqui (declarações inventadas, sem enunciado real). O sortear.py é
copiado para uma pasta temporária com o SHA-256 do manifesto trocado pelo do catálogo falso; o
resto do script é o pré-registrado.

Uso:  python3 -I test_sorteio.py            (offline)
      python3 -I test_sorteio.py --ao-vivo  (também busca a rodada 1000 nos relays e compara)
Exige py_ecc (requirements.txt) e `npm ci` em sorteio-ferramentas/.
"""
from __future__ import annotations

import copy
import datetime as dt
import hashlib
import importlib.util
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

TESTE = Path(__file__).resolve().parent
FERR = TESTE.parent
PAP01 = FERR.parent
spec = importlib.util.spec_from_file_location("sorteio_drand", FERR / "sorteio_drand.py")
sd = importlib.util.module_from_spec(spec)
sys.modules["sorteio_drand"] = sd
spec.loader.exec_module(sd)

RODADA_TESTE = 1000
INFO = (TESTE / "drand_info_padrao.json").read_bytes()
ROD = (TESTE / "drand_rodada_1000.json").read_bytes()
ROD1 = json.loads((TESTE / "drand_rodada_1.json").read_bytes())
CHECKOUT = Path(tempfile.mkdtemp(prefix="pap01-catalogo-falso-"))
ESPERADO = TESTE / "esperado_sorteio.txt"
NOMES = ("named_results.csv.gz", "results.jsonl.gz", "works.csv", "megatheorems.csv")


def gz(texto: str) -> bytes:
    import gzip, io
    b = io.BytesIO()
    with gzip.GzipFile(fileobj=b, mode="wb", mtime=0, filename="") as f:
        f.write(texto.encode())
    return b.getvalue()


def criar_catalogo_falso(raiz: Path) -> None:
    """30 campos; em cada um, casos que entram e casos que cada critério tira (declarações inventadas)."""
    for c in range(30):
        d = raiz / "fields" / f"Campo{c:02d}" / "data"
        d.mkdir(parents=True)
        m, mm = f"PaperLib.Falso{c}.A", f"PaperLib.Falso{c}.Mega"
        named = ["module,declaration,kind,title,line,stated_not_proved,depends_on_megatheorem,source_url"]
        res, works = [], ["id,authors,year,title,venue,type,doi,link,modules_citing",
                          f"w-velha-{c},Autor,1950,Livro,Ed,book,,,1", f"w-nova-{c},Autor,1995,Artigo,R,article-journal,,,1"]
        def add(dec, titulo, rel="exactMatch", kind="theorem", obra=f"w-velha-{c}", papel="proves", mod=m,
                snp="0", dep="0", ktipo="theorem"):
            named.append(f'{mod},{dec},{ktipo},"{titulo}",1,{snp},{dep},https://x/{dec}')
            res.append(json.dumps({"module": mod, "kind": kind, "relation": rel, "note": "",
                                   "declarations": [f"Ns.{dec}"], "works": [{"id": obra, "role": papel}]}))
        add(f"entra{c}", "Fulano Theorem")
        add(f"entra_b{c}", "Teorema de Fulano (main theorem)", kind="formalizes")
        add(f"sem_palavra{c}", "Fulano Lemma")
        add(f"close{c}", "Fulano Theorem", rel="closeMatch")
        add(f"defn{c}", "Fulano Theorem", kind="definition")
        add(f"nova{c}", "Fulano Theorem", obra=f"w-nova-{c}")
        add(f"papel{c}", "Fulano Theorem", papel="states")
        add(f"obra_fora{c}", "Fulano Theorem", obra="nao-existe")
        add(f"dep{c}", "Fulano Theorem", dep="1", mod=f"PaperLib.Falso{c}.Dep")
        add(f"vizinho_dep{c}", "Fulano Theorem", mod=f"PaperLib.Falso{c}.Dep")
        add(f"mega_mod{c}", "Fulano Theorem", mod=mm)
        named.append(f'{mm},axioma{c},megatheorem,"Big Theorem",1,1,0,https://x/a')
        (d / "named_results.csv.gz").write_bytes(gz("\n".join(named) + "\n"))
        (d / "results.jsonl.gz").write_bytes(gz("\n".join(res) + "\n"))
        (d / "works.csv").write_text("\n".join(works) + "\n")
        (d / "megatheorems.csv").write_text(f"declaration,title,module,sources,source_url\naxioma{c},Big Theorem,{mm},x,y\n")


criar_catalogo_falso(CHECKOUT)
POP = sorted([f"PaperLib.Falso{c}.A::entra{c}" for c in range(30)] + [f"PaperLib.Falso{c}.A::entra_b{c}" for c in range(30)])
SHA_LISTA = hashlib.sha256("\n".join(POP).encode()).hexdigest()


def manifesto_falso() -> str:
    linhas = sorted(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  fields/{p.parent.parent.name}/data/{p.name}"
                    for p in (CHECKOUT / "fields").glob("*/data/*") if p.name in NOMES)
    return hashlib.sha256("\n".join(linhas).encode()).hexdigest()


falhas: list[str] = []


def ok(cond: bool, nome: str) -> None:
    print(("ok    " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def h(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def sortear_falso(pasta: Path) -> Path:
    """Cópia do sortear.py pré-registrado com o SHA-256 do manifesto trocado pelo do catálogo falso."""
    txt = (PAP01 / "sortear.py").read_text()
    assert h((PAP01 / "sortear.py").read_bytes()) == sd.SHA256_SORTEAR
    txt, n = re.subn(r'(SHA256_MANIFESTO = ")[0-9a-f]{64}"', rf'\g<1>{manifesto_falso()}"', txt)
    assert n == 1
    p = pasta / "sortear.py"
    p.write_text(txt)
    return p


def config(pasta: Path, respostas: dict | None = None, **mud) -> sd.Config:
    """Config de teste: rodada 1000, relays falsos servidos de arquivo, lista de mentira."""
    pasta.mkdir(parents=True, exist_ok=True)
    srt = sortear_falso(pasta)
    if respostas is None:
        respostas = {"https://relay-a.teste": (INFO, ROD), "https://relay-b.teste": (INFO, ROD)}

    def buscar(url: str) -> bytes:
        for relay, (info_b, rod_b) in respostas.items():
            if url == f"{relay}/{sd.CHAIN_HASH}/info":
                if info_b is None:
                    raise OSError("fora do ar")
                return info_b
            if url == f"{relay}/{sd.CHAIN_HASH}/public/{RODADA_TESTE}":
                if rod_b is None:
                    raise OSError("fora do ar")
                return rod_b
        raise OSError(f"url inesperada {url}")

    cfg = sd.Config(sd.CHAIN_HASH, sd.CHAVE_PUBLICA, sd.PERIODO, sd.GENESE, RODADA_TESTE,
                    sd.SEMENTE_PUBLICADA, srt, h(srt.read_bytes()), len(POP), SHA_LISTA,
                    tuple(respostas), pasta / "sorteio", CHECKOUT, buscar=buscar)
    for k, v in mud.items():
        setattr(cfg, k, v)
    return cfg


def recusa(cfg: sd.Config, trecho: str, nome: str) -> None:
    antes = sorted(cfg.saida.iterdir()) if cfg.saida.exists() else None
    try:
        sd.executar(cfg)
    except sd.Recusa as e:
        depois = sorted(cfg.saida.iterdir()) if cfg.saida.exists() else None
        ok(trecho in str(e) and depois == antes, f"{nome} → recusado, nada gravado ({str(e)[:160]})")
        return
    ok(False, f"{nome} → deveria ter sido recusado")


def rod_mod(**campos) -> bytes:
    r = json.loads(ROD)
    r.update(campos)
    return json.dumps(r).encode()


def main() -> None:
    raiz = Path(tempfile.mkdtemp(prefix="pap01-teste-"))
    try:
        # --- Reprodutibilidade ---
        r1 = sd.executar(config(raiz / "r1"))
        r2 = sd.executar(config(raiz / "r2"))
        s1 = (raiz / "r1/sorteio/sorteio.txt").read_text()
        s2 = (raiz / "r2/sorteio/sorteio.txt").read_text()
        ok(s1 == s2, "duas execuções dão a mesma saída")
        ok(r1["randomness"] == json.loads(ROD)["randomness"], "randomness = campo da rodada 1000")
        semente = h((sd.SEMENTE_PUBLICADA + r1["randomness"]).encode())
        ordem = sorted(POP, key=lambda pid: h((semente + pid).encode()))[:50]
        linhas = re.findall(r"^\d+\t(?:amostra|reserva)\t(\S+)$", s1, re.M)
        ok(linhas == ordem, "ordem recalculada de forma independente (semente + id) é a mesma")
        ok(f"populacao: {len(POP)}" in s1 and f"sha256_lista_ordenada: {SHA_LISTA}" in s1,
           f"população de mentira ({len(POP)}) e hash da lista conferem")
        ok(len(POP) == 60, "catálogo falso: só os 60 casos que passam por todos os critérios")
        if "--gravar-esperado" in sys.argv:
            ESPERADO.write_text(s1)
        ok(ESPERADO.exists() and ESPERADO.read_text() == s1, "saída igual à registrada em esperado_sorteio.txt")
        arqs = sorted(p.name for p in (raiz / "r1/sorteio").iterdir())
        ok(arqs == sorted(["SHA256SUMS", "sorteio.txt", "verificacao.txt",
                           "drand_info_1_relay-a-teste.json", "drand_rodada_1000_1_relay-a-teste.json",
                           "drand_info_2_relay-b-teste.json", "drand_rodada_1000_2_relay-b-teste.json"]),
           "arquivos arquivados: respostas brutas, verificação, sorteio, hashes")
        ok((raiz / "r1/sorteio/drand_rodada_1000_1_relay-a-teste.json").read_bytes() == ROD,
           "resposta bruta do drand guardada byte a byte")
        somas = (raiz / "r1/sorteio/SHA256SUMS").read_text().splitlines()
        pares = [l.split("  ", 1) for l in somas]
        nomes = [n for _, n in pares]
        conf = all(h((raiz / "r1/sorteio" / n).read_bytes()) == s for s, n in pares if "/" not in n)
        conf = conf and all(h((CHECKOUT / n[len("catalogo/"):]).read_bytes()) == s
                            for s, n in pares if n.startswith("catalogo/"))
        conf = conf and dict((n, s) for s, n in pares).get("../sortear.py") == h((raiz / "r1/sortear.py").read_bytes())
        ok(conf and sum(n.startswith("catalogo/fields/") for n in nomes) == 120
           and "../sorteio-ferramentas/sorteio_drand.py" in nomes, "SHA256SUMS confere")
        ver = (raiz / "r1/sorteio/verificacao.txt").read_text()
        ok("BLS py_ecc G2Basic: válida" in ver and "BLS drand-client (oficial): válida" in ver
           and "py_ecc recusou, drand-client recusou" in ver, "verificação: duas implementações e controle negativo")
        ok(not any(p.name.startswith(".") for p in (raiz / "r1").iterdir()), "sem pasta temporária sobrando")

        # --- Assinaturas falsas e respostas adulteradas ---
        sig = json.loads(ROD)["signature"]
        falsa = sd.trocar_um_bit(sig)
        rf = rod_mod(signature=falsa, randomness=h(bytes.fromhex(falsa)))
        recusa(config(raiz / "f1", {"https://r.teste": (INFO, rf)}), "assinatura BLS", "assinatura com 1 bit trocado")
        rf = rod_mod(signature=ROD1["signature"], randomness=ROD1["randomness"])
        recusa(config(raiz / "f2", {"https://r.teste": (INFO, rf)}), "assinatura BLS", "assinatura de outra rodada (1)")
        rf = rod_mod(previous_signature=ROD1["signature"])
        recusa(config(raiz / "f3", {"https://r.teste": (INFO, rf)}), "assinatura BLS", "assinatura anterior trocada")
        rf = rod_mod(randomness="00" * 32)
        recusa(config(raiz / "f4", {"https://r.teste": (INFO, rf)}), "assinatura BLS", "randomness que não é SHA-256(assinatura)")
        rf = rod_mod(round=999)
        recusa(config(raiz / "f5", {"https://r.teste": (INFO, rf)}), "devolveu a rodada", "rodada errada na resposta")
        info = json.loads(INFO)
        info["public_key"] = "a" * 96
        recusa(config(raiz / "f6", {"https://r.teste": (json.dumps(info).encode(), ROD)}), "chave pública", "chave pública diferente no /info")
        info = json.loads(INFO)
        info["hash"] = "b" * 64
        recusa(config(raiz / "f7", {"https://r.teste": (json.dumps(info).encode(), ROD)}), "chain hash", "chain hash diferente no /info")
        rf = rod_mod(signature=falsa, randomness=h(bytes.fromhex(falsa)))
        recusa(config(raiz / "f8", {"https://a.teste": (INFO, ROD), "https://b.teste": (INFO, rf)}),
               "rodadas diferentes", "relays que discordam")
        recusa(config(raiz / "f9", {"https://a.teste": (None, None)}), "nenhum relay", "nenhum relay respondeu")
        recusa(config(raiz / "f10", {"https://r.teste": (INFO, b"<html>")}), "não é JSON", "resposta que não é JSON")
        # um verificador que aceitasse tudo seria pego pelo controle negativo
        orig = sd.verificar_py_ecc
        sd.verificar_py_ecc = lambda *a: True
        try:
            recusa(config(raiz / "f11"), "aceitou a assinatura alterada", "verificador que aceita tudo")
        finally:
            sd.verificar_py_ecc = orig

        # o verificador oficial que aceitasse tudo também seria pego
        orig_of = sd.verificar_oficial
        sd.verificar_oficial = lambda *a: (True, "VALIDO")
        try:
            recusa(config(raiz / "f12"), "aceitou a assinatura alterada", "drand-client que aceita tudo")
        finally:
            sd.verificar_oficial = orig_of
        # passo 5 sozinho: randomness errado com a verificação oficial reduzida à assinatura
        sd.verificar_oficial = lambda cfg, a, b: (json.loads(Path(b).read_text())["signature"] == sig, "")
        try:
            recusa(config(raiz / "f13", {"https://r.teste": (INFO, rod_mod(randomness="00" * 32))}),
                   "campo randomness", "randomness errado chega ao passo 5 e é recusado")
        finally:
            sd.verificar_oficial = orig_of
        rf = rod_mod(signature=sig.upper())
        recusa(config(raiz / "f14", {"https://r.teste": (INFO, rf)}), "formato hex", "hex em maiúsculas")
        for campo, valor, trecho in (("schemeID", "bls-unchained-on-g1", "esquema"), ("period", 3, "período"),
                                     ("genesis_time", 1, "período")):
            info = json.loads(INFO)
            info[campo] = valor
            recusa(config(raiz / f"i-{campo}", {"https://r.teste": (json.dumps(info).encode(), ROD)}), trecho,
                   f"/info com {campo} diferente")

        # --- Hora, lista, script, pasta ---
        hora = sd.hora_da_rodada(sd.GENESE, sd.PERIODO, RODADA_TESTE)
        recusa(config(raiz / "h1", agora=lambda: hora - 1), "antes da hora", "um segundo antes da hora da rodada")
        r = sd.executar(config(raiz / "h2", agora=lambda: hora))
        ok(bool(r["randomness"]), "na hora exata da rodada roda")
        recusa(config(raiz / "l1", sha256_lista="0" * 64), "lista da população", "hash da lista diferente")
        recusa(config(raiz / "l2", populacao=len(POP) + 1), "população", "tamanho da população diferente")
        cfg = config(raiz / "s1")
        cfg.sortear.write_text(cfg.sortear.read_text().replace("N = 10", "N = 9"))
        recusa(cfg, "sortear.py: SHA-256", "sortear.py alterado")
        cfg = config(raiz / "p1")
        cfg.saida.mkdir()
        recusa(cfg, "já existe", "pasta de saída já existe")
        recusa(config(raiz / "c1", checkout=raiz / "nada"), "sortear.py terminou com erro", "checkout ausente")
        alterado = Path(tempfile.mkdtemp(prefix="pap01-catalogo-alterado-"))
        shutil.copytree(CHECKOUT, alterado, dirs_exist_ok=True)
        w = alterado / "fields/Campo00/data/works.csv"
        w.write_text(w.read_text() + "w-extra,Autor,1900,Livro,Ed,book,,,1\n")
        recusa(config(raiz / "m1", checkout=alterado), "manifesto", "um arquivo do catálogo alterado (manifesto)")
        shutil.rmtree(alterado, ignore_errors=True)
        r = sd.executar(config(raiz / "u1", {"https://fora.teste": (None, None), "https://r.teste": (INFO, ROD)}))
        ok((raiz / "u1/sorteio/sorteio.txt").read_text() == s1, "um relay fora do ar e outro no ar: mesmo sorteio")

        # --- Configuração real: só confere, não roda ---
        real = sd.config_real(raiz / "nada")
        hora_real = dt.datetime.fromtimestamp(sd.hora_da_rodada(real.genese, real.periodo, real.rodada), dt.timezone.utc)
        ok(hora_real == dt.datetime(2026, 12, 12, 15, 0, tzinfo=dt.timezone.utc), "rodada 6721886 = 12/12/2026 15h00 UTC")
        ok(h(real.sortear.read_bytes()) == real.sha256_sortear, "sortear.py no repositório tem o SHA-256 pré-registrado")
        pre = (PAP01 / "PREREGISTRO.md").read_text()
        for valor in (sd.CHAIN_HASH, str(sd.RODADA), sd.SEMENTE_PUBLICADA, sd.SHA256_SORTEAR, sd.SHA256_LISTA,
                      "período 30 s", f"gênese {sd.GENESE}", "**7.345 teoremas**", "**n = 10**, mais 40 de reserva", "mais 40 de reserva"):
            ok(valor in pre, f"valor fixado aparece no PREREGISTRO.md: {valor[:20]}")
        ok(h((FERR / "sorteio_drand.py").read_bytes()) in pre,
           "SHA-256 do sorteio_drand.py fixado no PREREGISTRO.md (seção 12)")
        ok(h((PAP01.parent.parent / ".github/workflows/pap01-sorteio.yml").read_bytes()) in pre,
           "SHA-256 do pap01-sorteio.yml fixado no PREREGISTRO.md (seção 12)")
        ok(real.saida == PAP01 / "sorteio", "saída real em analises/PAP-01/sorteio/")
        import os, subprocess
        amb = {k: v for k, v in os.environ.items() if k not in ("GITHUB_ACTIONS", "GITHUB_REF")}
        r = subprocess.run([sys.executable, "-I", str(FERR / "sorteio_drand.py"), "--checkout", str(raiz / "nada")],
                           capture_output=True, text=True, env=amb, timeout=60)
        ok(r.returncode != 0 and "só roda no GitHub Actions" in r.stderr, "fora do Actions/main o modo real recusa")
        if dt.datetime.now(dt.timezone.utc) < hora_real:
            real.agora = lambda: dt.datetime.now(dt.timezone.utc).timestamp()
            real.buscar = lambda url: (_ for _ in ()).throw(AssertionError("não deveria buscar"))
            recusa(real, "antes da hora", "configuração real hoje (antes de 12/12/2026 15h UTC)")

        # --- Ao vivo: a mesma rodada 1000 nos relays de verdade ---
        if "--ao-vivo" in sys.argv:
            iguais = 0
            for relay in sd.RELAYS:
                try:
                    vivo = json.loads(sd.buscar_http(f"{relay}/{sd.CHAIN_HASH}/public/{RODADA_TESTE}"))
                    info_v = json.loads(sd.buscar_http(f"{relay}/{sd.CHAIN_HASH}/info"))
                except Exception as e:
                    print(f"aviso  {relay}: {e}")
                    continue
                campos = ("round", "signature", "previous_signature", "randomness")
                igual = all(vivo.get(c) == json.loads(ROD)[c] for c in campos) and info_v.get("public_key") == sd.CHAVE_PUBLICA
                ok(igual, f"ao vivo, {relay}: rodada 1000 e chave iguais às do arquivo de teste")
                iguais += igual
            ok(iguais >= 1, "ao vivo: pelo menos um relay respondeu e confere")
            r = sd.executar(config(raiz / "v1", None, buscar=sd.buscar_http, relays=sd.RELAYS))
            ok((raiz / "v1/sorteio/sorteio.txt").read_text() == s1, "ao vivo, rodada 1000 pelos relays reais: mesmo sorteio")
    finally:
        shutil.rmtree(raiz)
        shutil.rmtree(CHECKOUT)

    print(f"\n{len(falhas)} falha(s)")
    sys.exit(1 if falhas else 0)


if __name__ == "__main__":
    main()
