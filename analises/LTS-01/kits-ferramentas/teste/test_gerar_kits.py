#!/usr/bin/env python3
"""Testes do gerar_kits.py com um sorteio FALSO, num diretório temporário.

Não usa a rodada 6727646 nem a lista real: o sorteio falso é feito pelo próprio sorteio_drand.executar com a
rodada 1000 da cadeia padrão e a lista de mentira de sorteio-ferramentas/teste/checkout-falso (ids inventados
oeis-A9…), exatamente como o test_sorteio.py. Os arquivos .lean, as provas e o NOTICE do open-math-agents são
inventados aqui. O repositório é copiado para a pasta temporária (sem .git); nada do repositório real muda.

Confere: recusa sem sorteio, com sorteio adulterado (lista trocada com SHA256SUMS refeito, assinatura trocada,
sorteio_drand.py diferente do registrado, fora da main); itens ativos = 10 primeiros menos descartes; descarte
automático só pelas falhas objetivas; descarte à mão só de item ativo, com motivo válido, e nunca de item com
leitura; reserva além do 50º pela mesma ordem; afirmações com leitura não mudam; kits só com "Começar" depois
da auditoria do kit; e que nem o "Copiar tudo" nem a página do kit têm nada da etapa 2 (marcas CANARIO), que
está no texto2.txt.

Uso: python3 -I test_gerar_kits.py   (exige py_ecc, pyyaml, jsonschema e `npm ci` em sorteio-ferramentas/)
"""
from __future__ import annotations

import hashlib
import importlib.util
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

TESTE = Path(__file__).resolve().parent
FERR = TESTE.parent
LTS01 = FERR.parent
REPO = LTS01.parent.parent
SDT = LTS01 / "sorteio-ferramentas" / "teste"

spec = importlib.util.spec_from_file_location("gerar_kits", FERR / "gerar_kits.py")
gk = importlib.util.module_from_spec(spec)
sys.modules["gerar_kits"] = gk
spec.loader.exec_module(gk)
sd = gk.sd

falhas: list[str] = []



def sem_leituras_abertas(raiz) -> None:
    """15/12/2026: a PAP-01 e a LTS-01 estão em leituras abertas (desvios D8 e D5) e nenhum kit delas abre no site.
    Para continuar conferindo as páginas de kit geradas (vazamentos, Copiar tudo, etapas), só na cópia do teste sai
    o bloco leituras_abertas do site/kits.yaml antes da segunda geração do site (o caminho geral, com votos)."""
    import re as _re
    kc = raiz / "site" / "kits.yaml"
    kt, n = _re.subn(r"^leituras_abertas:.*?(?=^\S)", "", kc.read_text(encoding="utf-8"), count=1, flags=_re.M | _re.S)
    assert n == 1, "bloco leituras_abertas não achado"
    kc.write_text(kt, encoding="utf-8")

def ok(cond: bool, nome: str) -> None:
    print(("ok    " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def h(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


CHECKOUT = SDT / "checkout-falso"
INFO = (SDT / "drand_info_padrao.json").read_bytes()
ROD = (SDT / "drand_rodada_1000.json").read_bytes()
ARQS = ("content/open_review.json", "data/statements.json", "data/catalog.json")


def sortear_falso(pasta: Path) -> Path:
    txt = (LTS01 / "sortear.py").read_text()
    for rel in ARQS:
        txt, n = re.subn(rf'("{re.escape(rel)}": ")[0-9a-f]{{64}}"', rf'\g<1>{h((CHECKOUT / rel).read_bytes())}"', txt)
        assert n == 1
    p = pasta / "sortear.py"
    p.write_text(txt)
    return p


def populacao(srt: Path) -> list[str]:
    s = importlib.util.spec_from_file_location("srt_falso", srt)
    m = importlib.util.module_from_spec(s)
    s.loader.exec_module(m)
    return m.populacao(CHECKOUT)


def novo_repo(tmp: Path) -> Path:
    raiz = tmp / "repo"
    shutil.copytree(REPO, raiz, ignore=shutil.ignore_patterns(".git", "node_modules", "_site", "__pycache__"))
    for velho in (raiz / "analises/LTS-01/sorteio", raiz / "analises/LTS-01/kits", raiz / "site/kits-lts01.yaml",
                  raiz / "analises/LTS-01/montagem.yaml"):
        if velho.is_dir():
            shutil.rmtree(velho)
        elif velho.exists():
            velho.unlink()
    return raiz


def sd_cfg(raiz: Path, tmp: Path) -> "sd.Config":
    srt = sortear_falso(tmp)
    pop = populacao(srt)

    def buscar(url: str) -> bytes:
        if url.endswith("/info"):
            return INFO
        if url.endswith("/public/1000"):
            return ROD
        raise OSError(url)
    return sd.Config(sd.CHAIN_HASH, sd.CHAVE_PUBLICA, sd.PERIODO, sd.GENESE, 1000, sd.SEMENTE_PUBLICADA, srt,
                     h(srt.read_bytes()), len(pop), h("\n".join(pop).encode()),
                     ("https://relay-a.teste", "https://relay-b.teste"), raiz / "analises/LTS-01/sorteio", CHECKOUT,
                     buscar=buscar)


def fonte_falsa(repo: str, commit: str, arquivos: dict[str, bytes]) -> "gk.Fonte":
    return gk.Fonte(repo, commit, lambda rel: arquivos.get(rel),
                    lambda pre: sorted(p for p in arquivos if p.startswith(pre)))


def oma_falso(ids: list[str], sem_lean=(), sem_prova=(), lean_extra: dict | None = None) -> "gk.Fonte":
    arqs = {"NOTICE": b"open-math-agents NOTICE (falso, para teste)\n"}
    for i, pid in enumerate(ids):
        if pid.startswith("oeis-") and pid not in sem_lean:
            arqs[f"statements/{pid}.lean"] = (f"import Mathlib\n\n/-- conjectura inventada {pid} -/\n"
                                              f"theorem falso_{i} (n : Nat) (hn : 1 <= n) :\n    n * n + 0 = n ^ 2 := by\n  sorry\n").encode()
        if pid not in sem_prova:
            arqs[f"proofs/{pid}/Proof.lean"] = b"-- CANARIO-PROVA conteudo da prova\n"
    arqs.update(lean_extra or {})
    return fonte_falsa(gk.OMA_REPO, gk.OMA_COMMIT, arqs)


def fc_falso() -> "gk.Fonte":
    return fonte_falsa(gk.FC_REPO, "9097e2f" + "0" * 33, {
        "FormalConjectures/OEIS/900999.lean": b"theorem fc_falso (n : Nat) : n + 0 = n := by\n  sorry\n",
        "LICENSE": b"Apache License 2.0 (falso)\n"})


def arvore(raiz: Path) -> str:
    hs = hashlib.sha256()
    for p in sorted(raiz.rglob("*")):
        if p.is_file():
            hs.update(str(p.relative_to(raiz)).encode() + b"\0" + p.read_bytes())
    return hs.hexdigest()


def recusa(cfg: "gk.Cfg", trecho: str, nome: str) -> None:
    antes = arvore(cfg.raiz)
    try:
        gk.gerar(cfg)
    except gk.Recusa as e:
        ok(trecho in str(e) and arvore(cfg.raiz) == antes, f"{nome} → recusado, nada gravado ({str(e)[:140]})")
        return
    ok(False, f"{nome} → deveria ter sido recusado")


def py_no_repo(raiz: Path, codigo: str) -> str:
    r = subprocess.run([sys.executable, "-c", codigo], cwd=raiz, capture_output=True, text=True)
    if r.returncode:
        raise RuntimeError(r.stdout + r.stderr)
    return r.stdout


CANARIOS = ("CANARIO-PAGINA", "CANARIO-PR", "CANARIO-SENTIDO", "CANARIO-REFUTA", "CANARIO-PROVA", "proofs/",
            "Agora você pode ver o que o projeto Left to Solve registrou", "open_review", "Nota de revisão deles")


def main() -> int:
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        raiz = novo_repo(tmp)
        c = sd_cfg(raiz, tmp)
        ids = populacao(c.sortear)

        def cfg(**mud) -> "gk.Cfg":
            base = dict(raiz=raiz, sd_cfg=c, sha256_sorteio_drand=h((LTS01 / "sorteio-ferramentas/sorteio_drand.py").read_bytes()),
                        exigir_main=False, oma=oma_falso(ids, sem_lean={ordem[1]}, sem_prova={ordem[2]}), fc=fc_falso())
            base.update(mud)
            return gk.Cfg(**base)

        # 0. sem sorteio: recusa
        ordem = ids
        recusa(cfg(), "não existe", "sem analises/LTS-01/sorteio/")

        # sorteio falso, pelo próprio sorteio_drand (rodada 1000, lista de mentira)
        # o sorteio falso não pode herdar GITHUB_REF=refs/heads/main do Actions (o teste "fora da main" depende disso)
        salvo = {k: os.environ.pop(k) for k in list(os.environ) if k.startswith("GITHUB_")}
        try:
            sd.executar(c)
        finally:
            os.environ.update(salvo)
        st = (raiz / "analises/LTS-01/sorteio/sorteio.txt").read_text()
        ordem = re.findall(r"^\d+\t\w+\t(\S+)$", st, re.M)
        ok(st == (SDT / "esperado_sorteio.txt").read_text(), "sorteio falso = esperado_sorteio.txt do teste do sorteio")

        # 1. adulterações do arquivo do sorteio
        s = raiz / "analises/LTS-01/sorteio"
        copia = tmp / "sorteio-ok"
        shutil.copytree(s, copia)

        def restaurar():
            shutil.rmtree(s)
            shutil.copytree(copia, s)

        def refazer_somas():
            linhas = (s / "SHA256SUMS").read_text().splitlines()
            novas = [f"{h((s / n).read_bytes())}  {n}" if "/" not in n else l
                     for l in linhas for n in [l.split("  ", 1)[1]]]
            (s / "SHA256SUMS").write_text("\n".join(novas) + "\n")

        txt = st.replace(ordem[0], "XXX").replace(ordem[11], ordem[0]).replace("XXX", ordem[11])
        (s / "sorteio.txt").write_text(txt)
        recusa(cfg(), "SHA-256 de sorteio.txt", "sorteio.txt trocado (item da reserva na amostra), SHA256SUMS antigo")
        refazer_somas()
        recusa(cfg(), "não reproduz", "sorteio.txt trocado com SHA256SUMS refeito")
        restaurar()
        for f in s.glob("drand_rodada_1000_*.json"):
            r = json.loads(f.read_text())
            r["signature"] = sd.trocar_um_bit(r["signature"])
            r["randomness"] = h(bytes.fromhex(r["signature"]))
            f.write_text(json.dumps(r))
        refazer_somas()
        recusa(cfg(), "não verificada", "assinatura com 1 bit trocado nas respostas arquivadas (SHA256SUMS refeito)")
        restaurar()
        recusa(cfg(sha256_sorteio_drand="0" * 64), "registrado antes da rodada", "sorteio_drand.py diferente do registrado")
        recusa(cfg(exigir_main=True), "GITHUB_REF=refs/heads/main", "sorteio feito fora da main")
        (s / "extra.txt").write_text("x")
        recusa(cfg(), "não lista exatamente", "arquivo a mais na pasta do sorteio")
        restaurar()

        # 2. primeira execução: sem montagem
        res = gk.gerar(cfg())
        at = [p for p, _, _ in res["ativos"]]
        esperado = [x for x in ordem if x not in (ordem[1], ordem[2])][:10]
        ok(at == esperado, "ativos = 10 primeiros da ordem menos os 2 descartes automáticos")
        subs = res["substituicoes"]
        ok([(x["saiu"], x["motivo"], x["entrou"], x["afirmacao_nova"]) for x in subs]
           == [(ordem[1], "lean_ausente", ordem[10], "A11"), (ordem[2], "sem_prova", ordem[11], "A12")],
           "substituições automáticas: lean ausente e sem prova, entram 11º e 12º como A11 e A12")
        ok([af for _, af, _ in res["ativos"]] == ["A1", "A4", "A5", "A6", "A7", "A8", "A9", "A10", "A11", "A12"],
           "ids de afirmação: os do sorteio mantêm A1–A10; quem entra recebe A11, A12")
        import yaml
        kl = yaml.safe_load((raiz / "site/kits-lts01.yaml").read_text())["kits"]
        ok(len(kl) == 10 and all(k.get("sem_kit") for k in kl), "sem linha/data/auditoria: os 10 kits ficam em preparação")
        ent = yaml.safe_load((raiz / "entries/LTS-01.yaml").read_text())
        ok(ent["afirmacoes"] == [], "sem linha e data de corte: nenhuma afirmação criada")
        itens = (raiz / "analises/LTS-01/kits/ITENS.md").read_text()
        ok("lean_ausente" in itens and "sem_prova" in itens and "em preparação" in itens, "ITENS.md lista substituições e pendências")
        ok("trecho da entrada da OEIS (desvios D1/D1a" in itens, "D1: sem trecho da OEIS, a pendência aparece no ITENS.md")
        ok(gk.a_oeis("oeis-a253228") == "A253228" and gk.a_oeis("OeisA012345") == "A012345",
           "número A sai do id com a minúsculo (ids reais oeis-a…) e com A maiúsculo")
        site = tmp / "site1"
        py_no_repo(raiz, f"import subprocess,sys; subprocess.run([sys.executable,'scripts/gerar_site.py',{str(site)!r}],check=True)")
        ini = (site / "index.html").read_text()
        # só o destaque da LTS-01 (desde 12/12/2026 o da PAP-01 também tem itens em preparação)
        bl_lts = ini.split('id="lts"', 1)[1].split("</section>", 1)[0] if 'id="lts"' in ini else ""
        ok(bl_lts.count("Kit em preparação") == 10 and "kit/LTS-01-A" not in ini,
           "site: destaque com os 10 itens e \"kit em preparação\", sem Começar")
        # desde 09/12/2026 (noite): sem contagem por item (um item aberto com 3+ leituras revelaria divergência)
        # desde 15/12/2026 (desvio D5): leituras abertas, sem voto nem placar
        ok("0 de 3 pessoas" not in ini and "Leituras abertas: sem voto e sem placar" in bl_lts and "Leituras registradas" not in ini,
           "site: sem \"x de 3 pessoas\" por item; texto de leituras abertas")

        # 3. montagem completa, com um descarte à mão de um item ativo
        aud = raiz / "analises/LTS-01/kits-auditoria/AUDITORIA-KIT-teste.md"
        aud.parent.mkdir(parents=True, exist_ok=True)
        aud.write_text("relatório de teste\n")
        itens_m = {pid: {"linha": f"comentário inventado de Fulano, 2020 ({pid})", "data_corte": "2026-11-20",
                         "link_pagina_lts": f"https://lefttosolve.com/p/CANARIO-PAGINA-{pid}",
                         "link_pr": f"https://github.com/x/pull/CANARIO-PR-{pid}", "sentido": "CANARIO-SENTIDO prova",
                         "pontos_refuta": "CANARIO-REFUTA", "auditoria_kit": str(aud.relative_to(raiz)),
                         # desvio D1 (14/12/2026): trecho da OEIS colado no kit
                         "trecho_oeis": f"{gk.TRECHOS_REL}/{pid}.txt", "autores_oeis": "Fulano de Tal (inventado)",
                         "versao_oeis": "2026-11-01"}
                   for pid in ordem}
        (raiz / gk.TRECHOS_REL).mkdir(parents=True, exist_ok=True)

        def trecho_ok(pid):
            a = gk.a_oeis(pid)
            return (f"%I {a} #1 Jan 01 2020\n%S {a} 1,2,3\n%N {a} Sequência inventada {pid} para teste.\n"
                    f"{gk.MARCA_INI}\n"
                    f"%C {a} Conjecture: TRECHO-OEIS-{pid} vale para todo n >= 1. - _Fulano de Tal_, Jan 01 2020\n"
                    f"{gk.MARCA_FIM}\n%e {a} Exemplo inventado.\n%O {a} 1,2\n")
        for pid in ordem:
            if gk.a_oeis(pid):
                (raiz / gk.TRECHOS_REL / f"{pid}.txt").write_text(trecho_ok(pid))
        mont = {"descartes": [{"id": esperado[3], "motivo": "conjectura_nao_unica",
                               "justificativa": "a entrada tem duas conjecturas e o texto de fonte não decide entre elas",
                               "data": "2026-12-14"}], "itens": itens_m}
        mp = raiz / "analises/LTS-01/montagem.yaml"
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        res = gk.gerar(cfg())
        ok(all(not p for _, _, _, p, _ in res["relatorio"]), "relatório sem as seções dos kits: nenhum kit pronto")

        def relatorio_aprovando(res, sem=()):
            out = ["# Auditoria cega dos kits (teste)"]
            for af, pid, pos, _, pend in res["relatorio"]:
                kid = f"LTS-01-{af}"
                if kid in sem:
                    continue
                cod = next(x.split()[-1] for x in pend if x.startswith("código de auditoria"))
                subs_txt = " ".join(f"substituição de {x['saiu']}: procede." for x in res["substituicoes"])
                out += [f"## {kid}", f"código {cod}. {subs_txt}", "- BLOQUEANTES: nenhum", "VEREDITO: aprovado", ""]
            return "\n".join(out) + "\n"
        aud.write_text(relatorio_aprovando(res))
        res = gk.gerar(cfg())
        at2 = [p for p, _, _ in res["ativos"]]
        ok(esperado[3] not in at2 and ordem[12] in at2 and len(at2) == 10, "descarte à mão: sai o item, entra o 13º da ordem")
        ok(res["substituicoes"][-1]["afirmacao_nova"] == "A13" and res["substituicoes"][-1]["motivo"] == "conjectura_nao_unica",
           "o que entrou por descarte à mão é A13, com o motivo registrado")
        ent = yaml.safe_load((raiz / "entries/LTS-01.yaml").read_text())
        ok(len(ent["afirmacoes"]) == 10 and all(a["fidelidade"]["prazo"] == "2027-03-31" and a["nivel"] == "V0"
                                                for a in ent["afirmacoes"]), "10 afirmações de fidelidade, V0, prazo 31/03/2027")
        r = subprocess.run([sys.executable, "scripts/validate.py"], cwd=raiz, capture_output=True, text=True)
        ok(r.returncode == 0, f"validate.py aceita a entrada gerada ({(r.stdout + r.stderr).strip()[-200:]})")
        ok(not any(k.get("sem_kit") for k in yaml.safe_load((raiz / "site/kits-lts01.yaml").read_text())["kits"]), "com tudo preenchido e auditoria do kit: kits prontos")
        site = tmp / "site2"
        py_no_repo(raiz, f"import subprocess,sys; subprocess.run([sys.executable,'scripts/gerar_site.py',{str(site)!r}],check=True)")
        ini = (site / "index.html").read_text()
        # desde 15/12/2026 (desvio D5): kit pronto não abre fora do piloto, nem com o Texto 1 de antes
        bl2 = ini.split('id="lts"', 1)[1].split("</section>", 1)[0] if 'id="lts"' in ini else ""
        ok(bl2.count("Kit em preparação") == 10 and "kit/LTS-01-A" not in ini,
           "site: leituras abertas: os 10 itens prontos continuam fechados (fora do piloto)")
        sem_leituras_abertas(raiz)
        py_no_repo(raiz, f"import subprocess,sys,shutil; shutil.rmtree({str(site)!r}); subprocess.run([sys.executable,'scripts/gerar_site.py',{str(site)!r}],check=True)")
        ini = (site / "index.html").read_text()
        ok(sum(f'kit/LTS-01-{af}/index.html' in ini for _, af, _ in res["ativos"]) == 10,
           "site (caminho geral, sem leituras abertas): os 10 itens com Começar no destaque da LTS-01")
        tudo = json.loads(py_no_repo(raiz, "import json,sys; sys.path.insert(0,'scripts'); import gerar_site as g; "
                                           "c=g.carregar_cfg(); print(json.dumps({k['id']: g.texto_tudo(k) for k in c['kits'] if k['id'].startswith('LTS-01-')}))"))
        ok(len(tudo) == 10, "Copiar tudo gerado para os 10 kits")
        for kid, txt in tudo.items():
            vaz = [x for x in CANARIOS if x in txt]
            ok(not vaz and "RECIBO" in txt and "{{" not in txt and gk.PENDENTE not in txt and "theorem falso_" in txt
               and "CC BY-SA 4.0" in txt and "Apache License 2.0" in txt,
               f"{kid}: Copiar tudo com RECIBO, .lean com atribuição, sem nada da etapa 2 {vaz}")
            i_t1, i_oeis, i_lean = (txt.find("Preciso que você leia"), txt.find(f"===== INÍCIO DO ARQUIVO {kid}-OEIS-A"),
                                    txt.find(f"===== INÍCIO DO ARQUIVO {kid}-oeis-"))
            ok(0 <= i_t1 < i_oeis < i_lean and "TRECHO-OEIS-" in txt[i_oeis:i_lean] and "The OEIS Foundation Inc." in txt[i_oeis:i_lean]
               and "Fulano de Tal (inventado)" in txt[i_oeis:i_lean] and "versão de 2026-11-01" in txt[i_oeis:i_lean]
               and "não está sob a CC BY 4.0" in txt[i_oeis:i_lean] and gk.AVISO_H in txt[i_oeis:i_lean]
               and gk.MARCA_INI in txt[i_oeis:i_lean] and gk.MARCA_FIM in txt[i_oeis:i_lean] and "%O A" in txt[i_oeis:i_lean],
               f"{kid}: D1: trecho da OEIS com atribuição colado depois do Texto 1 e antes do .lean")
            ok("vai colada no fim desta mensagem, como " + kid + "-OEIS-A" in txt and "Não precisa abrir os links" in txt,
               f"{kid}: D1: o Texto 1 diz que o trecho da OEIS vai colado")
            pag = (site / "kit" / kid / "index.html").read_text()
            ok("A entrada da OEIS também já vai colada no texto: você não precisa abrir a OEIS" in pag
               and "busca na internet fica desligada até a etapa 1 terminar" in pag
               and "a entrada da OEIS já vai colada no texto" in pag and "cole a entrada inteira" not in pag,
               f"{kid}: D1: a página do kit diz que a entrada da OEIS vem colada e que a busca fica desligada")
            som = (raiz / "analises/LTS-01/kits" / kid / "SHA256SUMS").read_text()
            ok(f"{kid}-OEIS-A" in som, f"{kid}: D1: o trecho da OEIS está no SHA256SUMS (e por isso no código de auditoria)")
            ok(not [x for x in CANARIOS if x in pag], f"{kid}: página do kit sem nada da etapa 2")
            t2 = (site / "arquivos" / kid / "texto2.txt").read_text()
            ok("CANARIO-PR" in t2 and "CANARIO-PROVA" not in t2 and "proofs/" in t2 and "DECLARAÇÕES" in t2.upper(),
               f"{kid}: a etapa 2 está só no texto2.txt (com as perguntas finais)")
            ok(not list((site / "arquivos" / kid).glob("etapa2/*")), f"{kid}: nenhum arquivo da etapa 2 para baixar")
        antes = arvore(raiz)
        gk.gerar(cfg())
        ok(arvore(raiz) == antes, "rodar de novo com a mesma montagem não muda nada")

        # auditoria do kit presa ao conteúdo
        def prontos():
            return [k["id"] for k in yaml.safe_load((raiz / "site/kits-lts01.yaml").read_text())["kits"] if not k.get("sem_kit")]
        rel_ok = aud.read_text()
        m5 = json.loads(json.dumps(mont))
        m5["itens"][at2[0]]["linha"] = "outra linha, escolhida depois da auditoria"
        mp.write_text(yaml.safe_dump(m5, allow_unicode=True))
        gk.gerar(cfg())
        ok("LTS-01-A1" not in prontos() and len(prontos()) == 9, "mudar a linha depois da auditoria: o kit volta a 'em preparação'")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        aud.write_text(rel_ok.replace("VEREDITO: aprovado", "VEREDITO: reprovado", 1))
        gk.gerar(cfg())
        ok(len(prontos()) == 9, "auditoria reprovada: o kit não abre")
        m6 = json.loads(json.dumps(mont))
        for it in m6["itens"].values():
            it["auditoria_kit"] = "analises/LTS-01/PREREGISTRO.md"
        mp.write_text(yaml.safe_dump(m6, allow_unicode=True))
        gk.gerar(cfg())
        ok(prontos() == [], "auditoria_kit apontando um .md qualquer: nenhum kit abre")
        aud.write_text(re.sub(r"substituição de \S+: procede\.", "", rel_ok))
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        gk.gerar(cfg())
        ok(len(prontos()) == 7, "kit que entrou por substituição só abre se a auditoria julgar a substituição (3 substituídos)")
        aud.write_text(rel_ok)
        m7 = json.loads(json.dumps(mont))
        for it in m7["itens"].values():
            it["sentido"] = "prova"
        mp.write_text(yaml.safe_dump(m7, allow_unicode=True))
        try:
            gk.gerar(cfg())
            ok(True, "sentido = 'prova' (valor curto) não dá falso positivo de vazamento")
        except gk.Recusa as e:
            ok(False, f"sentido = 'prova' deu falso positivo: {e}")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        gk.gerar(cfg())
        aud.write_text(rel_ok.replace("VEREDITO: aprovado", "VEREDITO: aprovado? não; reprovado", 1))
        gk.gerar(cfg())
        ok(len(prontos()) == 9, "'VEREDITO: aprovado? não' não vale: só a linha exata")
        aud.write_text(rel_ok)
        gk.gerar(cfg())
        # o site recalcula: tirar sem_kit à mão de um kit sem auditoria não publica
        kl2 = raiz / "site/kits-lts01.yaml"
        bom = kl2.read_text()
        aud.write_text(rel_ok.replace("## LTS-01-A1\n", "## LTS-01-A1-removido\n"))
        r = subprocess.run([sys.executable, "scripts/gerar_site.py", str(tmp / "site3")], cwd=raiz, capture_output=True, text=True)
        ok(r.returncode != 0 and "sem auditoria cega" in (r.stdout + r.stderr),
           "site: kit da LTS-01 sem sem_kit mas sem auditoria do conteúdo atual → o gerar_site.py recusa")
        aud.write_text(rel_ok)
        kl2.write_text(bom)
        t1 = raiz / "analises/LTS-01/kits/LTS-01-A1/Texto-1-para-colar.txt"
        t1_ok = t1.read_text()
        t1.write_text(t1_ok + "\ntexto injetado depois da auditoria\n")
        r = subprocess.run([sys.executable, "scripts/gerar_site.py", str(tmp / "site4")], cwd=raiz, capture_output=True, text=True)
        ok(r.returncode != 0, "site: Texto 1 mudado depois da auditoria (SHA256SUMS antigo) → recusa")
        t1.write_text(t1_ok)
        kid_sub = next(f"LTS-01-{x['afirmacao_nova']}" for x in res["substituicoes"])
        so = rel_ok.split(f"## {kid_sub}\n")
        aud.write_text(so[0] + f"## {kid_sub}\n" + re.sub(r"substituição de \S+: procede\.", "", so[1], count=0))
        r = subprocess.run([sys.executable, "scripts/gerar_site.py", str(tmp / "site5")], cwd=raiz, capture_output=True, text=True)
        ok(r.returncode != 0, "site: kit que entrou por substituição sem a substituição citada → recusa")
        aud.write_text(rel_ok)
        # D1: trecho da OEIS
        tr1 = raiz / gk.TRECHOS_REL / f"{at2[0]}.txt"
        a1 = gk.a_oeis(at2[0])
        for txt_ruim, trecho, nome in (
            (trecho_ok(at2[0]) + "%C A999999 linha de outra entrada\n", "fora do formato interno", "D1: trecho com linha de outra entrada"),
            (trecho_ok(at2[0]) + f"%C {a1} Proved by Left to Solve, 2026\n", "menciona o Left to Solve", "D1: trecho que menciona o Left to Solve"),
            (trecho_ok(at2[0]) + "texto solto sem prefixo\n", "fora do formato interno", "D1: trecho com linha fora do formato da OEIS"),
            (f"%C {a1} só o comentário, sem o nome\n", "exatamente uma linha %N", "D1: trecho sem a linha %N"),
            (trecho_ok(at2[0]) + f"%H {a1} Fulano, <a href=\"x\">Tabela</a>\n", "linha %H", "D1a: trecho com linha %H"),
            (trecho_ok(at2[0]).replace(gk.MARCA_FIM + "\n", ""), "exatamente uma marcação", "D1a: sem a marcação de fim"),
            (trecho_ok(at2[0]) + gk.MARCA_INI + "\n", "exatamente uma marcação", "D1a: marcação de início repetida"),
            (trecho_ok(at2[0]).replace(gk.MARCA_INI + "\n", "").replace(gk.MARCA_FIM + "\n", gk.MARCA_FIM + "\n" + gk.MARCA_INI + "\n"),
             "depois da de início", "D1a: marcação de fim antes da de início"),
            (trecho_ok(at2[0]).replace("vale para todo", "vale (ver A000045) para todo"), "citadas_oeis",
             "D1a: sequência citada no bloco sem as linhas dela"),
            (trecho_ok(at2[0]) + f"%C {a1} https://github.com/x/pull/CANARIO-PR-{at2[0]}\n", "material da etapa 2",
             "D1a: trecho com link da etapa 2"),
        ):
            tr1.write_text(txt_ruim)
            recusa(cfg(), trecho, nome)
        # D1a: sequência citada dentro do bloco marcado
        tr1.write_text(trecho_ok(at2[0]).replace("vale para todo", "vale (ver A000045) para todo"))
        cit = raiz / gk.TRECHOS_REL / f"{at2[0]}.A000045.txt"
        cit_ok = "%I A000045 #1\n%S A000045 0,1,1,2\n%N A000045 Fibonacci inventada.\n%C A000045 CITADA-DEFINICAO.\n%O A000045 0,4\n"
        m9 = json.loads(json.dumps(mont))
        m9["itens"][at2[0]]["citadas_oeis"] = {"A000045": {"autores": "Beltrano (inventado)", "versao": "2026-10-01"}}
        mp.write_text(yaml.safe_dump(m9, allow_unicode=True))
        gk.gerar(cfg())
        ok("LTS-01-A1" not in prontos(), "D1a: citada sem o arquivo dela → kit em preparação")
        cit.write_text(cit_ok)
        recusa(cfg(), "só linhas %N, %O, %S e %C", "D1a: citada com linha %I (fora de %N %O %S %C)")
        cit.write_text(cit_ok.replace("%I A000045 #1\n", ""))
        gk.gerar(cfg())
        arq = next((raiz / "analises/LTS-01/kits/LTS-01-A1").glob("LTS-01-A1-OEIS-A*.txt")).read_text()
        ok("CITADA-DEFINICAO" in arq and "Beltrano (inventado)" in arq and "versão de 2026-10-01" in arq
           and arq.index(gk.MARCA_FIM) < arq.index("CITADA-DEFINICAO"), "D1a: linhas da citada, com atribuição própria, depois da entrada")
        m9["itens"][at2[0]]["citadas_oeis"]["A000045"]["versao"] = "2026-12-01"
        mp.write_text(yaml.safe_dump(m9, allow_unicode=True))
        recusa(cfg(), "posterior à data de corte", "D1a: versão da citada depois da data de corte")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        tr1.write_text(trecho_ok(at2[0]))
        recusa(cfg(), "sequência não citada", "D1a: arquivo de sequência que o bloco não cita")
        cit.unlink()
        tr1.write_text(trecho_ok(at2[0]))
        for mud, trecho, nome in (({"versao_oeis": "2026-12-01"}, "posterior à data de corte", "D1: versão da OEIS depois da data de corte"),
                                  ({"trecho_oeis": "analises/LTS-01/outro.txt"}, "tem de ser", "D1: trecho fora de oeis-trechos/<id>.txt")):
            m9 = json.loads(json.dumps(mont))
            m9["itens"][at2[0]].update(mud)
            mp.write_text(yaml.safe_dump(m9, allow_unicode=True))
            recusa(cfg(), trecho, nome)
        m9 = json.loads(json.dumps(mont))
        del m9["itens"][at2[0]]["trecho_oeis"]
        mp.write_text(yaml.safe_dump(m9, allow_unicode=True))
        gk.gerar(cfg())
        ok("LTS-01-A1" not in prontos() and len(prontos()) == 9, "D1: kit sem trecho da OEIS fica em preparação")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        tr1.write_text(trecho_ok(at2[0]).replace("para todo n >= 1", "para todo n >= 2"))
        gk.gerar(cfg())
        ok("LTS-01-A1" not in prontos(), "D1: mudar o trecho da OEIS depois da auditoria fecha o kit (muda o código)")
        tr1.write_text(trecho_ok(at2[0]))
        gk.gerar(cfg())
        ok(len(prontos()) == 10, "D1: trecho de volta: os 10 kits abertos de novo")

        # descartes só de acréscimo
        m8 = json.loads(json.dumps(mont))
        m8["descartes"] = []
        mp.write_text(yaml.safe_dump(m8, allow_unicode=True))
        recusa(cfg(), "nunca retirados", "retirar um descarte já registrado")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))

        # 4. o que não pode
        for mud, trecho, nome in (
            ({"id": ordem[20], "motivo": "conjectura_nao_unica"}, "só se descarta um item ativo", "descartar item da reserva antes da vez"),
            ({"motivo": "dificil"}, "não é falha objetiva", "descarte com motivo que não é falha objetiva"),
            ({"motivo": "lean_ausente"}, "não é falha objetiva", "descarte à mão com motivo automático"),
            ({"justificativa": "curta"}, "justificativa curta", "descarte sem justificativa"),
            ({"motivo": "lean_ausente_fc"}, "só vale para itens OeisA", "lean_ausente_fc num item oeis-"),
        ):
            m2 = json.loads(json.dumps(mont))
            m2["descartes"].append({"id": at2[0], "motivo": "oeis_nao_abre",
                                    "justificativa": "a entrada não abre nem pelo arquivo da OEIS", "data": "2026-12-14", **mud})
            mp.write_text(yaml.safe_dump(m2, allow_unicode=True))
            recusa(cfg(), trecho, nome)
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        # uma leitura registrada em A1: não pode ser descartado nem mudar
        txt_e = (raiz / "entries/LTS-01.yaml").read_text()
        ent = yaml.safe_load(txt_e)
        ent["afirmacoes"][0]["auditorias"] = ["AU1"]
        (raiz / "entries/LTS-01.yaml").write_text(yaml.safe_dump(ent, allow_unicode=True, sort_keys=False))
        m3 = json.loads(json.dumps(mont))
        m3["descartes"].append({"id": ordem[0], "motivo": "oeis_nao_abre",
                                "justificativa": "a entrada não abre nem pelo arquivo da OEIS", "data": "2026-12-20"})
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        recusa(cfg(), "antes de qualquer leitura", "descartar item depois que já há leitura na LTS-01")
        m4 = json.loads(json.dumps(mont))
        m4["itens"][ordem[0]]["linha"] = "outra linha"
        mp.write_text(yaml.safe_dump(m4, allow_unicode=True))
        recusa(cfg(), "não podem mudar", "mudar a linha de um item que já tem leitura")
        (raiz / "entries/LTS-01.yaml").write_text(txt_e)
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        mp.write_text(mp.read_text().replace("descartes:", "escolhidos: []\ndescartes:"))
        recusa(cfg(), "chaves desconhecidas", "montagem.yaml com campo para escolher itens")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))

        # 5. reserva além do 50º: só 5 itens têm .lean entre os 55 primeiros
        mp.unlink()
        (raiz / "analises/LTS-01/substituicoes-registro.json").unlink()
        sem = {x for x in ordem[5:55] if x.startswith("oeis-")}  # o OeisA (formal-conjectures) continua com .lean
        res = gk.gerar(cfg(oma=oma_falso(ids, sem_lean=sem)))
        pos = sorted(p for _, _, p in res["ativos"])
        semente = re.search(r"^semente: (\S+)$", st, re.M).group(1)
        cont = sorted(ids, key=lambda pid: h((semente + pid).encode()))
        ok(pos[:5] == [1, 2, 3, 4, 5] and max(pos) > 50 and [p for p, _, _ in res["ativos"]]
           == [x for x in cont if x not in sem][:10], "reserva além do 50º segue SHA-256(semente + id), na ordem")

        # 5b. cadeia de substituições: X sai à mão, entra Y; Y sai à mão, entra Z; a seção de Z tem de citar X e Y
        (raiz / "analises/LTS-01/substituicoes-registro.json").unlink()
        mpc = {"descartes": [], "itens": itens_m}
        mp.write_text(yaml.safe_dump(mpc, allow_unicode=True))
        r0 = gk.gerar(cfg())
        x = [p for p, _, _ in r0["ativos"]][2]
        mpc["descartes"].append({"id": x, "motivo": "conjectura_nao_unica", "justificativa": "duas conjecturas na entrada, teste", "data": "2026-12-14"})
        mp.write_text(yaml.safe_dump(mpc, allow_unicode=True))
        r1 = gk.gerar(cfg())
        y = r1["substituicoes"][-1]["entrou"]
        mpc["descartes"].append({"id": y, "motivo": "oeis_nao_abre", "justificativa": "a entrada não abre nem em arquivo, teste", "data": "2026-12-14"})
        mp.write_text(yaml.safe_dump(mpc, allow_unicode=True))
        r2 = gk.gerar(cfg())
        z_af = r2["substituicoes"][-1]["afirmacao_nova"]
        so_y = relatorio_aprovando(r2).replace(f"substituição de {x}: procede.", "")
        aud.write_text(so_y)
        gk.gerar(cfg())
        ok(f"LTS-01-{z_af}" not in prontos(), "cadeia: a seção do último que entrou precisa julgar também a primeira substituição")
        aud.write_text(relatorio_aprovando(r2))
        r3 = gk.gerar(cfg())
        ok(f"LTS-01-{z_af}" in prontos(), "cadeia: com as duas substituições julgadas, o kit abre")

        # 6. falha de rede num clone parcial: recusa, nunca "ausente"
        orig = tmp / "orig"
        orig.mkdir()
        g = lambda *a, cwd=orig: subprocess.run(["git", *a], cwd=cwd, check=True, capture_output=True)
        g("init", "-q")
        (orig / "statements").mkdir()
        (orig / "statements/oeis-A900001.lean").write_text("theorem x : True := trivial\n")
        g("add", ".")
        g("-c", "user.name=t", "-c", "user.email=t@t", "commit", "-q", "-m", "x")
        g("config", "uploadpack.allowFilter", "true")
        sha = subprocess.run(["git", "rev-parse", "HEAD"], cwd=orig, capture_output=True, text=True).stdout.strip()
        cl = tmp / "clone"
        cl.mkdir()
        g("init", "-q", cwd=cl)
        g("remote", "add", "origin", orig.as_uri(), cwd=cl)
        g("fetch", "-q", "--depth", "1", "--filter=blob:none", "origin", sha, cwd=cl)
        shutil.move(str(orig), str(tmp / "orig-fora"))
        f = gk.fonte_git(cl, "teste/teste", sha)
        try:
            f.ler("statements/oeis-A900001.lean")
            ok(False, "arquivo listado e sem rede deveria ser recusa")
        except gk.Recusa:
            ok(f.ler("statements/oeis-A900002.lean") is None, "sem rede: arquivo listado → recusa; arquivo que não existe → ausente")

        # 6b. registro forjado num ramo e trazido por merge: a leitura não some do histórico (--full-history)
        d = tmp / "hist"
        (d / "entries").mkdir(parents=True)
        (d / "analises/LTS-01").mkdir(parents=True)
        gg = lambda *a: subprocess.run(["git", "-C", str(d), "-c", "user.name=t", "-c", "user.email=t@t", *a], check=True, capture_output=True)
        ent_l = lambda aud: yaml.safe_dump({"afirmacoes": [{"id": "A1", "auditorias": aud}]})
        rg = d / "analises/LTS-01/substituicoes-registro.json"
        gg("init", "-q", "-b", "main")
        (d / "entries/LTS-01.yaml").write_text(ent_l([]))
        rg.write_text("[]")
        gg("add", ".")
        gg("commit", "-qm", "base")
        gg("checkout", "-qb", "ramo")
        gg("checkout", "-q", "main")
        (d / "entries/LTS-01.yaml").write_text(ent_l(["AU1"]))
        gg("commit", "-qam", "leitura")
        gg("checkout", "-q", "ramo")
        rg.write_text(json.dumps([{"saiu": "oeis-X"}]))
        (d / "entries/LTS-01.yaml").write_text(ent_l(["AU1"]))
        gg("commit", "-qam", "forja")
        gg("merge", "-q", "-m", "m", "main")
        gg("checkout", "-q", "main")
        gg("merge", "-q", "--ff-only", "ramo")
        ok(gk.registro_antes_da_primeira_leitura(gk.Cfg(d, c, "", False, None, None)) == [],
           "registro forjado num ramo e trazido por merge não vale depois da leitura")

        # 7. modo real fora do Actions recusa
        r = subprocess.run([sys.executable, "-I", str(FERR / "gerar_kits.py"), "--oma", str(tmp)],
                           capture_output=True, text=True, env={k: v for k, v in os.environ.items() if not k.startswith("GITHUB_")})
        ok(r.returncode != 0 and "RECUSADO" in r.stderr, "modo real fora do Actions/main → recusado")
    print(f"\n{len(falhas)} falha(s).")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
