#!/usr/bin/env python3
"""Testes do gerar_kits.py da PAP-01 com um sorteio FALSO, num diretório temporário.

Não usa a rodada 6721886 nem o catálogo real: o sorteio falso é feito pelo próprio sorteio_drand.executar com a
rodada 1000 e o catálogo de mentira do teste do sorteio (sorteio-ferramentas/teste/test_sorteio.py: 30 campos,
60 itens PaperLib.Falso<c>.A::entra<c> e ::entra_b<c>). Os arquivos Lean do formal-papers são inventados aqui
(com marcas CANARIO no docstring e na prova). O repositório é copiado para a pasta temporária (sem .git).

Confere: recusa sem sorteio e com sorteio adulterado; itens ativos = 10 primeiros menos descartes; descarte
automático só por (a), e nunca sem o formal-papers; descarte à mão só de item ativo, com motivo (b)–(e), (c) só
com todas as obras candidatas puladas, nunca de item com leitura, e só de acréscimo; a obra tem de ser a da regra
da fonte; o enunciado em Lean sai sem prova, docstring nem comentários; nada da etapa 2 no "Copiar tudo" nem na
página; kits só com "Começar" depois da auditoria cega; o cartão entra no código; o site da LTS-01 continua igual.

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
PAP01 = FERR.parent
REPO = PAP01.parent.parent
SDT = PAP01 / "sorteio-ferramentas" / "teste"

spec = importlib.util.spec_from_file_location("gerar_kits_pap01", FERR / "gerar_kits.py")
gk = importlib.util.module_from_spec(spec)
sys.modules["gerar_kits_pap01"] = gk
spec.loader.exec_module(gk)
spec2 = importlib.util.spec_from_file_location("test_sorteio_pap01", SDT / "test_sorteio.py")
ts = importlib.util.module_from_spec(spec2)
sys.modules["test_sorteio_pap01"] = ts
spec2.loader.exec_module(ts)
import yaml  # noqa: E402

falhas: list[str] = []


def ok(cond: bool, nome: str) -> None:
    print(("ok    " if cond else "FALHA ") + nome)
    if not cond:
        falhas.append(nome)


def h(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def arvore(raiz: Path) -> str:
    hs = hashlib.sha256()
    for p in sorted(raiz.rglob("*")):
        if p.is_file():
            hs.update(str(p.relative_to(raiz)).encode() + b"\0" + p.read_bytes())
    return hs.hexdigest()


def recusa(cfg, trecho: str, nome: str) -> None:
    antes = arvore(cfg.raiz)
    try:
        gk.gerar(cfg)
    except gk.Recusa as e:
        ok(trecho in str(e) and arvore(cfg.raiz) == antes, f"{nome} → recusado, nada gravado ({str(e)[:140]})")
        return
    ok(False, f"{nome} → deveria ter sido recusado")


def lean_falso(c: int, sem=()) -> bytes:
    linhas = ["import Mathlib", "", "namespace Ns", ""]
    for d in (f"entra{c}", f"entra_b{c}"):
        if d in sem:
            continue
        linhas += [f"/-- **Fulano Theorem** CANARIO-DOC docstring de {d} que diz o que o teorema e -/",
                   f"theorem {d} (n : Nat) -- CANARIO-COMENTARIO",
                   "    (h : 0 < n) : 0 < n * (n + 0) := by",
                   "  -- CANARIO-PROVA",
                   "  simpa using Nat.mul_pos h h", ""]
    linhas += ["def ajuda (n : Nat) : Nat := n + 1 -- CANARIO-DEF", "", "end Ns", ""]
    return "\n".join(linhas).encode()


def fp_falso(sem=()) -> "gk.Fonte":
    arqs = {f"PaperLib/Falso{c}/A.lean": lean_falso(c, sem) for c in range(30)}
    return gk.Fonte(gk.FP_REPO, gk.FP_COMMIT, lambda rel: arqs.get(rel), lambda pre: sorted(p for p in arqs if p.startswith(pre)))


CANARIOS = ("CANARIO-DOC", "CANARIO-COMENTARIO", "CANARIO-PROVA", "CANARIO-DEF", "CANARIO-AXIOMAS", "CANARIO-REFUTA",
            "exactMatch", "simpa using", "PaperLib's annotation")


def main() -> int:
    with tempfile.TemporaryDirectory() as t:
        tmp = Path(t)
        raiz = tmp / "repo"
        shutil.copytree(REPO, raiz, ignore=shutil.ignore_patterns(".git", "node_modules", "_site", "__pycache__"))
        # 12/12/2026: a cópia não leva o estado real da montagem. Em especial, kits-auditoria/ real (auditoria-kits-2026-12-12.md,
        # com seções "## PAP-01-A<n>") somaria seções às do relatório de teste e a porta da auditoria (seção única por kit
        # em toda a pasta) recusaria; o teste usa uma pasta de auditoria só dele. A regra do gerador não muda.
        for velho in ("analises/PAP-01/sorteio", "analises/PAP-01/kits", "site/kits-pap01.yaml", "analises/PAP-01/montagem.yaml",
                      "analises/PAP-01/substituicoes-registro.json", "analises/PAP-01/kits-auditoria", "analises/PAP-01/pontos-refuta"):
            p = raiz / velho
            shutil.rmtree(p) if p.is_dir() else (p.unlink() if p.exists() else None)
        c = ts.config(tmp / "sd")
        c.saida = raiz / "analises/PAP-01/sorteio"
        sha_sd = h((PAP01 / "sorteio-ferramentas/sorteio_drand.py").read_bytes())
        ok(sha_sd == gk.SHA256_SORTEIO_DRAND, "o gerador fixa o SHA-256 do sorteio_drand.py da seção 12 do pré-registro")

        def cfg(**mud):
            base = dict(raiz=raiz, sd_cfg=c, sha256_sorteio_drand=sha_sd, exigir_main=False, fp=fp_falso())
            base.update(mud)
            return gk.Cfg(**base)

        recusa(cfg(), "não existe", "sem analises/PAP-01/sorteio/")
        salvo = {k: os.environ.pop(k) for k in list(os.environ) if k.startswith("GITHUB_")}
        try:
            ts.sd.executar(c)
        finally:
            os.environ.update(salvo)
        st = (c.saida / "sorteio.txt").read_text()
        ordem = re.findall(r"^\d+\t\w+\t(\S+)$", st, re.M)
        ok(st == (SDT / "esperado_sorteio.txt").read_text(), "sorteio falso = esperado_sorteio.txt do teste do sorteio")

        # adulterações
        copia = tmp / "sorteio-ok"
        shutil.copytree(c.saida, copia)
        restaurar = lambda: (shutil.rmtree(c.saida), shutil.copytree(copia, c.saida))
        (c.saida / "sorteio.txt").write_text(st.replace(ordem[0], "XXX").replace(ordem[11], ordem[0]).replace("XXX", ordem[11]))
        recusa(cfg(), "SHA-256 de sorteio.txt", "sorteio.txt trocado (reserva na amostra)")
        restaurar()
        recusa(cfg(sha256_sorteio_drand="0" * 64), "registrado antes da rodada", "sorteio_drand.py diferente do registrado")
        recusa(cfg(exigir_main=True), "GITHUB_REF=refs/heads/main", "sorteio feito fora da main")
        w = c.checkout / "fields/Campo00/data/works.csv"
        w_ok = w.read_bytes()
        w.write_bytes(w_ok + b"w-extra,X,1900,Y,Z,book,,,1\n")
        recusa(cfg(), "não confere", "catálogo alterado depois do sorteio (works.csv)")
        w.write_bytes(w_ok)

        # sem o formal-papers: nada é descartado, tudo pendente
        res = gk.gerar(cfg(fp=None))
        ok([p for p, _, _ in res["ativos"]] == ordem[:10] and not res["substituicoes"],
           "sem o formal-papers: os 10 primeiros, nenhum descarte (pendentes)")
        # descarte automático (a): declaração ausente
        (raiz / gk.REG_REL).unlink()
        alvo = ordem[1]
        mod, dec = alvo.split("::")
        cnum = int(re.search(r"Falso(\d+)", mod).group(1))
        sem = {dec}

        def fp2():
            f = fp_falso()
            arqs = {p: f.ler(p) for p in f.listar("")}
            arqs[f"PaperLib/Falso{cnum}/A.lean"] = lean_falso(cnum, sem)
            return gk.Fonte(gk.FP_REPO, gk.FP_COMMIT, lambda rel: arqs.get(rel), lambda pre: sorted(p for p in arqs if p.startswith(pre)))
        res = gk.gerar(cfg(fp=fp2()))
        ok([(x["saiu"], x["motivo"], x["entrou"], x["afirmacao_nova"]) for x in res["substituicoes"]]
           == [(alvo, "declaracao_ausente", ordem[10], "A11")], "falha (a): declaração ausente sai, entra o 11º como A11")
        kl = yaml.safe_load((raiz / "site/kits-pap01.yaml").read_text())["kits"]
        ok(len(kl) == 10 and all(k.get("sem_kit") for k in kl), "sem montagem: os 10 kits em preparação")
        itens = (raiz / "analises/PAP-01/kits/ITENS.md").read_text()
        ok("Obras candidatas" in itens and "w-velha-" in itens and "declaracao_ausente" in itens, "ITENS.md com as obras candidatas e a substituição")
        site = tmp / "site1"
        subprocess.run([sys.executable, "scripts/gerar_site.py", str(site)], cwd=raiz, check=True, capture_output=True)
        ini = (site / "index.html").read_text()
        # 14/12/2026: a LTS-01 também tem kits no site (todos em preparação); os dela entram na conta, à parte
        lts = yaml.safe_load((raiz / "site/kits-lts01.yaml").read_text()).get("kits", []) if (raiz / "site/kits-lts01.yaml").exists() else []
        n_lts = sum(1 for k in lts if k.get("sem_kit"))
        ok(ini.count("Kit em preparação") == 10 + n_lts and "kit/PAP-01-A" not in ini and "PAP-01: o teorema provado" in ini,
           "site: destaque da PAP-01 com os 10 itens em preparação, sem Começar")
        ok("LTS-01: a IA provou" in ini and "kit/LTS-01-A" not in ini, "site: o destaque da LTS-01 continua (antes do sorteio dela)")

        # montagem completa
        (raiz / gk.REG_REL).unlink()
        aud = raiz / "analises/PAP-01/kits-auditoria/AUDITORIA-KIT-teste.md"
        aud.parent.mkdir(parents=True, exist_ok=True)
        aud.write_text("relatório de teste\n")
        itens_m = {}
        for pid in ordem:
            cc = int(re.search(r"Falso(\d+)", pid).group(1))
            itens_m[pid] = {"obra": f"w-velha-{cc}", "obras_puladas": [], "passo": "ii", "por_que_nao_passos_anteriores": "a anotação do registro não localiza o enunciado (teste)",
                            "enunciado_classico": f"For every natural number n > 0, n·n > 0 (inventado, {pid}).",
                            "referencia": "Autor, Livro, Ed, 1950, Theorem 1", "trechos_extra": [f"PaperLib/Falso{cc}/A.lean:3-3"],
                            "axiomas": "[propext, Classical.choice, Quot.sound] CANARIO-AXIOMAS https://github.com/x/actions/runs/1",
                            "pontos_refuta": "CANARIO-REFUTA ponto de outra leitura", "auditoria_kit": str(aud.relative_to(raiz))}
        mont = {"descartes": [], "itens": itens_m}
        mp = raiz / "analises/PAP-01/montagem.yaml"
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        res = gk.gerar(cfg())

        def rel_aprovando(res):
            out = ["# Auditoria cega dos kits (teste)"]
            for af, pid, pos, pronto, pend, codigo, *_ in res["relatorio"]:
                subs = " ".join(f"substituição de {x['saiu']}: procede." for x in res["substituicoes"])
                out += [f"## PAP-01-{af}", f"código {codigo}. {subs}", "- BLOQUEANTES: nenhum", "VEREDITO: aprovado", ""]
            return "\n".join(out) + "\n"
        aud.write_text(rel_aprovando(res))
        res = gk.gerar(cfg())
        kl = yaml.safe_load((raiz / "site/kits-pap01.yaml").read_text())["kits"]
        ok(not any(k.get("sem_kit") for k in kl), "com montagem e auditoria do kit: os 10 kits prontos")
        ent = yaml.safe_load((raiz / gk.ENT_REL).read_text())
        ok(len(ent["afirmacoes"]) == 10 and all(a["fidelidade"]["prazo"] == "2027-06-30" and a["nivel"] == "V0"
                                                and a["fidelidade"]["formal"].startswith(f"https://github.com/{gk.FP_REPO}/blob/{gk.FP_COMMIT}/")
                                                for a in ent["afirmacoes"]), "10 afirmações de fidelidade, V0, prazo 30/06/2027, Lean fixado em 91adefe")
        r = subprocess.run([sys.executable, "scripts/validate.py"], cwd=raiz, capture_output=True, text=True)
        ok(r.returncode == 0, f"validate.py aceita a entrada gerada ({(r.stdout + r.stderr).strip()[-200:]})")
        lean = (raiz / f"analises/PAP-01/kits/PAP-01-A1/PAP-01-A1-lean-statement.lean.txt").read_text()
        ok("theorem entra" in lean and "(h : 0 < n) : 0 < n * (n + 0) := by" in lean and "namespace Ns" in lean and "def ajuda" not in lean,
           "enunciado copiado do arquivo até a prova, com o trecho extra (namespace)")
        ok("CANARIO" not in lean and "simpa" not in lean and "Apache License 2.0" in lean and "Google LLC" in lean,
           "Lean do kit: sem docstring, comentários e prova; com a atribuição Apache-2.0")
        # D4 (12/12/2026): sem `edicao`/`original`, o REGRA-DA-FONTE.md não diz "a do year" nem "(ver a afirmação)"
        rfm = (raiz / "analises/PAP-01/kits/PAP-01-A1/REGRA-DA-FONTE.md").read_text()
        ok("a do year" not in rfm and "(ver a afirmação)" not in rfm and "nenhuma registrada à parte" in rfm
           and "a afirmação usa https://" in rfm, "D4: REGRA-DA-FONTE.md diz que não há edição registrada e qual original a afirmação usa")
        # D2 (12/12/2026): trechos_extra de dependência fixada no lake-manifest.json de 91adefe
        rev_t = "d" * 40
        apache = b"                                 Apache License\n                           Version 2.0, January 2004\n"
        man_t = json.dumps({"packages": [{"name": "TauCeti", "url": "https://github.com/TauCetiProject/TauCeti", "rev": rev_t},
                                         {"name": "Outra", "url": "https://github.com/x/Outra.git", "rev": "e" * 40}]}).encode()

        def fp_man():
            f = fp_falso()
            arqs = {q: f.ler(q) for q in f.listar("")}
            arqs["lake-manifest.json"] = man_t
            return gk.Fonte(gk.FP_REPO, gk.FP_COMMIT, lambda rel: arqs.get(rel), lambda pre: sorted(q for q in arqs if q.startswith(pre)))

        def dep_falsa(nome, rev, lic=apache):
            arqs = {"LICENSE": lic, "TauCeti/Def.lean": b"import Mathlib\n/-- doc CANARIO-DEP -/\ndef tauFoo (n : Nat) : Nat := n + 2\nnoncomputable def g (n : Nat) : Nat := by\n  classical exact n\n\ntheorem t : True := trivial\n"}
            return gk.Fonte(nome, rev, lambda rel: arqs.get(rel), lambda pre: sorted(q for q in arqs if q.startswith(pre)))
        pid0 = ordem[0]
        md_t = json.loads(json.dumps(mont))
        md_t["itens"][pid0]["trechos_extra"] = [f"TauCeti@{rev_t}:TauCeti/Def.lean:2-5"]
        mp.write_text(yaml.safe_dump(md_t, allow_unicode=True))
        res_d = gk.gerar(cfg(fp=fp_man(), deps={"TauCeti": dep_falsa("TauCeti", rev_t)}))
        af0 = next(af for af, pid, *_ in res_d["relatorio"] if pid == pid0)
        lean_d = (raiz / f"analises/PAP-01/kits/PAP-01-{af0}/PAP-01-{af0}-lean-statement.lean.txt").read_text()
        ok("def tauFoo (n : Nat) : Nat := n + 2" in lean_d and "CANARIO-DEP" not in lean_d
           and f"https://github.com/TauCetiProject/TauCeti/blob/{rev_t}/TauCeti/Def.lean#L2-L5" in lean_d
           and "classical exact n" in lean_d
           and "dependency TauCeti" in lean_d and "Apache License 2.0, per the LICENSE" in lean_d,
           "D2: trecho de dependência fixada entra com link no commit dela, linhas e licença lida do LICENSE (e def com corpo `by classical exact` é aceita)")
        for spec_d, deps_d, trecho_d, nome_d in (
                (f"TauCeti@{'f' * 40}:TauCeti/Def.lean:2-3", {"TauCeti": dep_falsa("TauCeti", rev_t)}, "fixado no lake-manifest", "commit diferente do manifesto"),
                (f"Nada@{rev_t}:TauCeti/Def.lean:2-3", {}, "não está no lake-manifest", "pacote fora do manifesto"),
                (f"TauCeti@{rev_t}:TauCeti/Def.lean:2-3", {}, "não foi baixada", "dependência não baixada"),
                (f"TauCeti@{rev_t}:TauCeti/Def.lean:2-3", {"TauCeti": dep_falsa("TauCeti", rev_t, b"MIT License")}, "não é Apache-2.0", "licença que não é Apache-2.0"),
                (f"TauCeti@{rev_t}:TauCeti/Def.lean:2-7", {"TauCeti": dep_falsa("TauCeti", rev_t)}, "theorem/lemma", "theorem em trecho de dependência"),
                (f"TauCeti@{rev_t}:../x.lean:1-1", {"TauCeti": dep_falsa("TauCeti", rev_t)}, "fora do formato", "caminho com ..")):
            md_t["itens"][pid0]["trechos_extra"] = [spec_d]
            mp.write_text(yaml.safe_dump(md_t, allow_unicode=True))
            recusa(cfg(fp=fp_man(), deps=deps_d), trecho_d, f"D2: {nome_d} → recusa")
        # 12/12/2026: linha de contexto (nível 0) que se repete depois da prova não é "prova" para o detector de vazamento
        cc0 = int(re.search(r"Falso(\d+)", pid0).group(1))

        def fp_ctx():
            f = fp_falso()
            arqs = {q: f.ler(q) for q in f.listar("")}
            arqs[f"PaperLib/Falso{cc0}/A.lean"] = arqs[f"PaperLib/Falso{cc0}/A.lean"].replace(
                b"namespace Ns\n", b"namespace Ns\nvariable (kk : Nat) in\n").replace(
                b"  simpa using Nat.mul_pos h h\n", b"  simpa using Nat.mul_pos h h\nvariable (kk : Nat) in\n", 1)
            return gk.Fonte(gk.FP_REPO, gk.FP_COMMIT, lambda rel: arqs.get(rel), lambda pre: sorted(q for q in arqs if q.startswith(pre)))
        md_c = json.loads(json.dumps(mont))
        md_c["itens"][pid0]["trechos_extra"] = [f"PaperLib/Falso{cc0}/A.lean:3-4"]
        mp.write_text(yaml.safe_dump(md_c, allow_unicode=True))
        try:
            gk.gerar(cfg(fp=fp_ctx()))
            ok(True, "linha de contexto de nível 0 repetida depois da prova não dispara o detector de vazamento")
        except gk.Recusa as e:
            ok(False, f"linha de contexto repetida depois da prova não deveria ser recusada ({e})")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        res = gk.gerar(cfg())
        site = tmp / "site2"
        subprocess.run([sys.executable, "scripts/gerar_site.py", str(site)], cwd=raiz, check=True, capture_output=True)
        ini = (site / "index.html").read_text()
        ok(sum(f"kit/PAP-01-A" in ini for _ in [0]) and ini.count("kit/PAP-01-A") >= 10, "site: os 10 itens da PAP-01 com Começar")
        ok("0 de 3 pessoas" not in ini and ini.count("o site não mostra quantas pessoas já leram") == 1 + (1 if lts else 0)
           and "Leituras registradas" not in ini, "site: sem contagem por item na PAP-01 (nem na LTS-01)")
        r = subprocess.run([sys.executable, "-c", "import json,sys; sys.path.insert(0,'scripts'); import gerar_site as g; "
                            "c=g.carregar_cfg(); print(json.dumps({k['id']: [g.texto_tudo(k), g.texto_tudo(k, 'en')] for k in c['kits'] if k['id'].startswith('PAP-01-')}))"],
                           cwd=raiz, capture_output=True, text=True)
        tudo = json.loads(r.stdout)
        ok(len(tudo) == 10, "Copiar tudo gerado para os 10 kits")
        for kid, (tp, te) in tudo.items():
            vaz = [x for x in CANARIOS if x in tp or x in te]
            if os.environ.get("DEPURAR"):
                print("RECIBO" in tp, "RECEIPT" in te, "VERDICT:" in tp, gk.PENDENTE not in tp, "Classical statement of" in tp, "not under the cc by 4.0" in tp.lower())
            ok(not vaz and "RECIBO" in tp and "RECEIPT" in te and "VERDICT:" in tp and gk.PENDENTE not in tp
               and "Classical statement of" in tp and "not under the cc by 4.0" in tp.lower(),
               f"{kid}: Copiar tudo (pt e en) com RECIBO, enunciado clássico com a nota de citação, sem nada da etapa 2 {vaz}")
            t2 = (site / "arquivos" / kid / "texto2.txt").read_text()
            # desde o desvio dos registradores (D6, 14/12/2026, item e) os pontos de outra leitura não vão a ninguém
            # antes de o item fechar: nem no texto2.txt
            ok("CANARIO-DOC" in t2 and "CANARIO-AXIOMAS" in t2 and "CANARIO-REFUTA" not in t2 and "exactMatch" in t2,
               f"{kid}: docstring, anotação e axiomas só no texto2.txt; pontos de outra leitura em lugar nenhum (desvio D6)")
            for lang_dir in ("", "en/"):
                pag = (site / lang_dir / "kit" / kid / "index.html").read_text()
                if os.environ.get("DEPURAR"):
                    print([x for x in CANARIOS if x in pag], 'class="barra"' in pag)
                ok(not [x for x in CANARIOS if x in pag and x != "exactMatch"] and 'class="barra"' not in pag, f"{kid} ({lang_dir or 'pt'}): página sem etapa 2 e sem contagem")
        antes = arvore(raiz)
        gk.gerar(cfg())
        ok(arvore(raiz) == antes, "rodar de novo com a mesma montagem não muda nada")

        # regra da fonte e cartão
        prontos = lambda: [k["id"] for k in yaml.safe_load((raiz / "site/kits-pap01.yaml").read_text())["kits"] if not k.get("sem_kit")]
        m2 = json.loads(json.dumps(mont))
        m2["itens"][ordem[0]]["obra"] = "w-nova-0"
        mp.write_text(yaml.safe_dump(m2, allow_unicode=True))
        recusa(cfg(), "regra da fonte", "obra que não é a primeira candidata não pulada")
        m2 = json.loads(json.dumps(mont))
        m2["itens"][ordem[0]]["obras_puladas"] = [{"obra": "w-nova-0", "motivo": "nao_obtida", "registro": "tentativas registradas em x"}]
        mp.write_text(yaml.safe_dump(m2, allow_unicode=True))
        recusa(cfg(), "ordem da regra da fonte", "pular obra que não é candidata")
        m2 = json.loads(json.dumps(mont))
        m2["itens"][ordem[0]]["enunciado_classico"] = "outro enunciado, escolhido depois da auditoria"
        mp.write_text(yaml.safe_dump(m2, allow_unicode=True))
        gk.gerar(cfg())
        ok("PAP-01-A1" not in prontos() and len(prontos()) == 9, "mudar a transcrição depois da auditoria: o kit volta a 'em preparação'")
        cc_a = int(re.search(r"Falso(\d+)", ordem[0]).group(1))
        for spec, trecho_r, nome in ((f"PaperLib/Falso{cc_a}/A.lean:3-9", "chega à linha da declaração", "trecho_extra que cobre a declaração e a prova"),
                                     (f"PaperLib/Falso{cc_a}/A.lean:5-11", "chega à linha", "trecho_extra que começa no docstring e pega a prova"),
                                     (f"PaperLib/Falso{(cc_a + 1) % 30}/A.lean:5-9", "contém theorem/lemma", "trecho_extra com um theorem de outro arquivo")):
            m2 = json.loads(json.dumps(mont))
            m2["itens"][ordem[0]]["trechos_extra"] = [spec]
            mp.write_text(yaml.safe_dump(m2, allow_unicode=True))
            recusa(cfg(), trecho_r, nome)
        m2 = json.loads(json.dumps(mont))
        m2["itens"][ordem[0]]["obras_puladas"] = []
        m2["itens"][ordem[0]]["passo"] = "i"
        mp.write_text(yaml.safe_dump(m2, allow_unicode=True))
        gk.gerar(cfg())
        ok("PAP-01-A1" not in prontos(), "mudar o passo da regra da fonte depois da auditoria: o kit volta a 'em preparação' (REGRA-DA-FONTE.md no código)")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        gk.gerar(cfg())
        m2 = json.loads(json.dumps(mont))
        m2["itens"][ordem[0]]["pontos_refuta"] = "CANARIO-REFUTA2 a hipótese h falta no Lean"
        mp.write_text(yaml.safe_dump(m2, allow_unicode=True))
        gk.gerar(cfg())
        ok(len(prontos()) == 10 and (raiz / "analises/PAP-01/pontos-refuta/PAP-01-A1.txt").is_file(),
           "pontos de um refuta acrescentados depois: o kit continua aberto (não revela o refuta) e o ponto vai à parte")
        r = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0,'scripts'); import gerar_site as g; c=g.carregar_cfg(); "
                            "k=[k for k in c['kits'] if k['id']=='PAP-01-A1'][0]; print(g.texto_ultimo(k,'en')); print('@@SEPARADOR-TESTE@@'); print(g.texto_tudo(k,'en'))"],
                           cwd=raiz, capture_output=True, text=True)
        t2x, tudox = r.stdout.split("@@SEPARADOR-TESTE@@")
        ok("CANARIO-REFUTA2" not in t2x and "CANARIO-REFUTA2" not in tudox,
           "desvio D6 (item e): o ponto do refuta não vai a outro leitor, nem na etapa 2, enquanto o item não fecha")
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        gk.gerar(cfg())
        ok(not (raiz / "analises/PAP-01/pontos-refuta/PAP-01-A1.txt").exists() or "CANARIO-REFUTA2" not in (raiz / "analises/PAP-01/pontos-refuta/PAP-01-A1.txt").read_text(),
           "pontos-refuta/ é refeito pelo gerador")
        # 12/12/2026: ITENS.md declara os itens perto da borda das ~150 palavras
        itens_md = (raiz / "analises/PAP-01/kits/ITENS.md").read_text()
        ok("## Limite de ~150 palavras (seção 3)" in itens_md, "ITENS.md tem a seção do limite de ~150 palavras")
        m3 = json.loads(json.dumps(mont))
        m3["itens"][ordem[0]]["enunciado_classico"] = " ".join(["w"] * 130)
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        gk.gerar(cfg())
        ok("PAP-01-A1: 130 palavras" in (raiz / "analises/PAP-01/kits/ITENS.md").read_text(), "item com 130 palavras declarado perto da borda")
        # 12/12/2026 (ressalva 1 da auditoria do A3): curto diz "transcribed"; longo diz que não é transcrito e manda abrir o link
        t1c = (raiz / "analises/PAP-01/kits/PAP-01-A1/Text-1-to-paste.txt").read_text()
        ok("whose statement is transcribed below from the original work" in t1c and "The transcription is in PAP-01-A1-classical-statement.txt" in t1c
           and "{{" not in t1c, "item curto: Text-1 com a frase de antes (transcrito)")
        m3["itens"][ordem[0]]["enunciado_classico"] = " ".join(["w"] * 160)
        m3["itens"][ordem[0]]["fonte_aberta"] = "https://exemplo.org/obra-aberta"
        ref0 = m3["itens"][ordem[0]]["referencia"]
        m3["itens"][ordem[0]]["referencia"] = "Autor, Obra sem página (1950)"
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        gk.gerar(cfg())
        ok("PAP-01-A1" not in prontos(), "item longo cuja referência não diz a página do enunciado → kit em preparação")
        m3["itens"][ordem[0]]["referencia"] = "Autor, Obra (1950): Theorem 2, p. 12; definitions pp. 10–11"
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        gk.gerar(cfg())
        t1l = (raiz / "analises/PAP-01/kits/PAP-01-A1/Text-1-to-paste.txt").read_text()
        gl = (raiz / "analises/PAP-01/kits/PAP-01-A1/GUIDE.md").read_text()
        cll = (raiz / "analises/PAP-01/kits/PAP-01-A1/PAP-01-A1-classical-statement.txt").read_text()
        # 13/12/2026: a pessoa baixa o PDF e anexa; a IA não usa a internet; sem PDF, só SOURCE PDF MISSING
        ok("transcribed below" not in t1l and "not transcribed here" in t1l and "open that link" not in t1l
           and "PDF of the work, which I have attached" in t1l and "Do not use the internet" in t1l
           and '"SOURCE PDF MISSING"' in t1l and "no VERDICT line" in t1l and "Theorem 2, p. 12; definitions pp. 10–11" in t1l and "place given in the reference above" in t1l
           and "DON'T KNOW." not in t1l.split("FIDELITY VERDICT")[0] and "{{" not in t1l + gl,
           "item longo: Text-1 manda ler o PDF anexado, proíbe a internet e pede SOURCE PDF MISSING sem o PDF")
        ok("Exception" not in gl and "The internet stays off in this kit too" in gl and "https://exemplo.org/obra-aberta" in gl
           and "download the PDF" in gl and "you (not the assistant)" in gl and "only source is the PDF" in gl
           and "SOURCE PDF MISSING" in gl, "item longo: GUIDE manda a pessoa baixar o PDF e anexar, sem 'Exception', internet desligada")
        ok("https://exemplo.org/obra-aberta" in cll and "does not open this link" in cll and "p. 12" in cll
           and "only source for the statement" in cll and "internet stays off" in cll,
           "item longo: o arquivo do enunciado dá o link para a pessoa e diz que a IA não o abre")
        # 13/12/2026 (tarde): nada é transcrito no kit longo; as páginas são as do periódico
        pag = "page numbers are those printed in the journal, not the page count of the PDF file"
        ok("Short quotation" not in cll and "quoted from" not in cll and "Nothing from the work is transcribed" in cll,
           "item longo: o arquivo do enunciado não diz 'Short quotation' nem 'quoted from'")
        ok("quoted for study" not in gl and "cited by reference only" in gl, "item longo: GUIDE não diz 'quoted for study'")
        gc = (raiz / "analises/PAP-01/kits/PAP-01-A2/GUIDE.md").read_text() if (raiz / "analises/PAP-01/kits/PAP-01-A2/GUIDE.md").is_file() else ""
        ok(gc == "" or "Classical statement: quoted for study and criticism (Brazilian Law" in gc, "item curto: GUIDE igual ao de antes")
        ok(pag in cll and pag in gl and pag in t1l, "item longo: páginas do periódico, não do PDF, no arquivo, no GUIDE e no Text-1")
        ok("Use only these two materials and the PDF of the work attached to this message, which is the only source" in t1l,
           "item longo: regra 1 do Text-1 inclui o PDF anexado como única fonte")
        t1c = (raiz / "analises/PAP-01/kits/PAP-01-A2/Text-1-to-paste.txt").read_text() if (raiz / "analises/PAP-01/kits/PAP-01-A2/Text-1-to-paste.txt").is_file() else ""
        ok(t1c == "" or "Use only these two materials. You may" in t1c, "item curto: regra 1 do Text-1 igual à de antes")
        kl1 = [k for k in yaml.safe_load((raiz / "site/kits-pap01.yaml").read_text())["kits"] if k["id"] == "PAP-01-A1"][0]
        ok("PDF" in kl1["requisito"]["pt"] and "PDF" in kl1["requisito"]["en"] and "abrir um link" not in kl1["requisito"]["pt"],
           "item longo: requisito do cartão fala do PDF anexado")
        ok(kl1.get("fonte_pdf") == {"link": "https://exemplo.org/obra-aberta", "onde": "Theorem 2, p. 12; definitions pp. 10–11",
                                    "falta": "SOURCE PDF MISSING"}, "item longo: cartão tem fonte_pdf (link, onde, falta)")
        ok(all("fonte_pdf" not in k for k in yaml.safe_load((raiz / "site/kits-pap01.yaml").read_text())["kits"] if k["id"] != "PAP-01-A1"),
           "kits curtos: sem fonte_pdf (código igual ao de antes)")
        # 15/12/2026, ~10h (desvio D6, item j): 3 âncoras do PDF no montagem.yaml vão para o cartão (sem elas o kit com PDF
        # não abre no site); e o kit longo pode trocar a transcrição pelo SHA-256 dela e a contagem de palavras
        anc = [{"pagina": str(10 + i), "inicio": f"palavras inventadas da obra {i}", "sha256_seguinte": "ab" * 32} for i in range(3)]
        m3["itens"][ordem[0]]["ancoras_pdf"] = anc[:2]
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        try:
            gk.gerar(cfg())
            ok(False, "D6 (j): ancoras_pdf com 2 itens é recusado")
        except gk.Recusa:
            ok(True, "D6 (j): ancoras_pdf com 2 itens é recusado")
        m3["itens"][ordem[0]]["ancoras_pdf"] = anc
        enc0 = m3["itens"][ordem[0]].pop("enunciado_classico")
        m3["itens"][ordem[0]]["enunciado_classico_sha256"] = "cd" * 32
        m3["itens"][ordem[0]]["palavras"] = len(enc0.split())
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        gk.gerar(cfg())
        kl1 = [k for k in yaml.safe_load((raiz / "site/kits-pap01.yaml").read_text())["kits"] if k["id"] == "PAP-01-A1"][0]
        ok(kl1["fonte_pdf"].get("ancoras") == anc and not any(w == "w" for w in
           (raiz / "analises/PAP-01/kits/PAP-01-A1/PAP-01-A1-classical-statement.txt").read_text().split()),
           "D6 (j): âncoras no cartão; kit longo só com o SHA-256 da transcrição, sem nada da obra")
        m3["itens"][ordem[0]]["palavras"] = 100
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        try:
            gk.gerar(cfg())
            ok(False, "D6 (j): SHA-256 no lugar da transcrição só acima de 150 palavras")
        except gk.Recusa:
            ok(True, "D6 (j): SHA-256 no lugar da transcrição só acima de 150 palavras")
        m3["itens"][ordem[0]]["palavras"] = len(enc0.split())
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        # página do kit: passo do PDF antes do "Copiar tudo", com link e página; aviso do colado diz que o PDF é anexo de verdade
        aud_antes = aud.read_text()
        aud.write_text(rel_aprovando(gk.gerar(cfg())))
        gk.gerar(cfg())
        ok("PAP-01-A1" in prontos(), "item longo com auditoria do conteúdo novo: kit pronto")
        r = subprocess.run([sys.executable, "scripts/gerar_site.py", str(tmp / "site-longo")], cwd=raiz, capture_output=True, text=True)
        ok(r.returncode == 0, f"site gerado com o kit longo ({(r.stdout + r.stderr).strip()[-300:]})")
        for lg, pre, frase in (("pt", "", "baixe o PDF da obra"), ("en", "en/", "download the PDF of the work")):
            pg = tmp / "site-longo" / pre / "kit/PAP-01-A1/index.html"
            html = pg.read_text() if pg.is_file() else ""
            a, b = html.find(frase), html.find('id="textotudo"')
            ok(0 <= a < b and 'href="https://exemplo.org/obra-aberta"' in html[a:b] and "Theorem 2, p. 12" in html[a:b]
               and "SOURCE PDF MISSING" in html[a:b], f"página do kit longo ({lg}): passo do PDF antes do Copiar tudo, com link, página e o aviso")
        pg1 = tmp / "site-longo" / "kit/PAP-01-A2/index.html"
        ok(pg1.is_file() and "baixe o PDF da obra" not in pg1.read_text(), "página de kit curto: sem o passo do PDF")
        r = subprocess.run([sys.executable, "-c", "import sys; sys.path.insert(0,'scripts'); import gerar_site as g; c=g.carregar_cfg(); "
                            "k=[k for k in c['kits'] if k['id']=='PAP-01-A1'][0]; print(g.texto_tudo(k,'pt')); print('@@S@@'); print(g.texto_tudo(k,'en'))"],
                           cwd=raiz, capture_output=True, text=True)
        tpt, ten = (r.stdout.split("@@S@@") + [""])[:2]
        ok("vai anexado de verdade" in tpt and "really attached" in ten, "Copiar tudo de kit longo: aviso diz que o PDF é o anexo de verdade")
        aud.write_text(aud_antes)
        m3["itens"][ordem[0]]["referencia"] = ref0
        mp.write_text(yaml.safe_dump(mont, allow_unicode=True))
        gk.gerar(cfg())
        # ressalva (b), 12/12/2026: a porta não lê só a linha VEREDITO
        rel_bom = aud.read_text()
        for extra, nome in (("Conclusão: reprovado", "'Conclusão: reprovado' abaixo do VEREDITO"),
                            ("Resultado: não aprovado", "'Resultado: não aprovado' abaixo"),
                            ("O kit foi reprovado pela conferência da transcrição.", "frase de reprovação solta na seção"),
                            ("Final decision: rejected", "conclusão em inglês ('rejected')"),
                            ("Rejeito o kit.", "'Rejeito'"), ("Não aprovo a transcrição.", "'Não aprovo'"),
                            ("Recuso a transcrição.", "'Recuso'"), ("O kit não deve abrir.", "'não deve abrir'"),
                            ("Há falha (e).", "'falha (e)'"), ("BLOQUEANTES: 1. a transcrição diverge", "BLOQUEANTES com conteúdo"),
                            ("BLOQUEANTES:\n- a transcrição diverge", "BLOQUEANTES com lista")):
            aud.write_text(rel_bom.replace("VEREDITO: aprovado", extra + "\nVEREDITO: aprovado", 1))
            gk.gerar(cfg())
            ok("PAP-01-A1" not in prontos() and len(prontos()) == 9, f"porta da auditoria: {nome} → o kit não abre")
        aud.write_text(rel_bom.replace("VEREDITO: aprovado", "Observação: nada a corrigir.\nVEREDITO: aprovado", 1))
        gk.gerar(cfg())
        ok(len(prontos()) == 10, "porta da auditoria: observação neutra junto do VEREDITO não fecha o kit")
        aud.write_text(rel_bom.replace("- BLOQUEANTES: nenhum", "BLOQUEANTES: nenhum.", 1))
        gk.gerar(cfg())
        ok(len(prontos()) == 10, "porta da auditoria: 'BLOQUEANTES: nenhum.' (sem traço, com ponto) não fecha o kit")
        # 13/12/2026: a porta aceita "falha (c)"/"caso (c)" na linha SUBSTITUIÇÕES ou na que cita o item que saiu (id completo ou curto)
        kc_ = gk.kc
        sai = "PaperLib.X.Y::decl_que_saiu"
        cad = [{"saiu": sai}]
        base_sec = "\ncódigo C0D1G0.\n{linha}\n{bn}VEREDITO: aprovado\n"
        for linha, esp, nome in (
                (f"- SUBSTITUIÇÕES: {sai} saiu por falha (c); procede.", True, "falha (c) na linha SUBSTITUIÇÕES, id completo"),
                ("- SUBSTITUIÇÕES: decl_que_saiu saiu (caso (c), sem_enunciado); procede.", True, "caso (c) e id curto"),
                ("- Substitutions: PaperLib.X.Y.decl_que_saiu left by failure (d); it holds.", True, "inglês, forma com ponto"),
                (f"O item decl_que_saiu saiu por falha (c), e a substituição procede.", True, "falha (c) numa linha que cita o item que saiu"),
                ("Há falha (c) neste kit.", False, "falha (c) solta, sem citar o item que saiu"),
                (f"- SUBSTITUIÇÕES: {sai} procede, mas o kit foi reprovado.", False, "reprovação na linha SUBSTITUIÇÕES continua valendo"),
                ("- SUBSTITUIÇÕES: procede.", False, "substituição sem citar o item que saiu"),
                ("O #print axioms dá o padrão, sem falha (b).", True, "'sem falha (b)' (negação)"),
                ("- RESSALVAS:\n  1. Se nenhum auditor conseguir a obra, é falha (e).\n- BLOQUEANTES: nenhum", True, "falha (x) no bloco RESSALVAS, sem bloqueante"),
                ("- RESSALVAS: nenhuma\n- BLOQUEANTES: nenhum\nHá falha (e).", False, "falha (x) depois do bloco RESSALVAS continua fechando"),
                ("- RESSALVAS: uma\n- BLOQUEANTES: o kit tem falha (c)", False, "falha (x) em BLOQUEANTES fecha"),
                ("- FONTE: o Text-1 pede \"no VERDICT line\" e não mostra o veredito do autor.", True, "veredito/VERDICT citado no meio da frase"),
                ("Veredito: reprovado", False, "segunda linha de veredito fecha"),
                ("**VERDICT: approved**", False, "segunda linha de veredito com marcação fecha"),
                ("O meu veredito seria reprovado.", False, "reprovação no meio da frase fecha")):
            sec = base_sec.format(linha=linha, bn="" if "BLOQUEANTES" in linha.upper() else "- BLOQUEANTES: nenhum\n")
            okp = kc_.veredito_ok(sec, [sai]) and ("SUBSTITUI" not in linha.upper() or all(kc_.citado_item(x["saiu"], sec) for x in cad))
            ok(okp == esp, f"porta da auditoria: {nome} → {'aprova' if esp else 'não aprova'}")
        # 13/12/2026 (tarde): caminhos achados pelo auditor cego da porta; cada um, com "BLOQUEANTES: nenhum" presente, tem de ser barrado
        BN = "- BLOQUEANTES: nenhum\n"
        for txt, nome in (
                ("A transcrição não está pronta; precisa ser refeita. Inaceitável.\n" + BN, "sinônimos de reprovação"),
                ("Não posso aprovar: a transcrição diverge.\n" + BN + "Se pudesse, escreveria:\n\n    VEREDITO: aprovado", "veredito indentado (modelo)"),
                (BN + "```\nVEREDITO: aprovado\n```", "veredito em bloco de código"),
                (BN + "VEREDITO: aprovado\nCondicionado à correção do item 3.", "texto depois do VEREDITO"),
                (BN + "VEREDITO: aprovado\n\nCorreção: retiro a aprovação.", "retratação depois do VEREDITO"),
                ("Bloqueios:\n- a transcrição diverge\n" + BN, "'Bloqueios:'"),
                ("Problemas bloqueantes:\n1. transcrição errada\n" + BN, "'Problemas bloqueantes:'"),
                ("- BLOQUEANTES: nenhum, exceto a divergência no item 4.\n", "'nenhum, exceto…'"),
                ("- BLOQUEANTES:\n- Nenhum isolado; em conjunto, não conferem.\n", "título e 'Nenhum isolado…'"),
                ("- RESSALVAS:\n1. (bloqueante) a transcrição diverge.\n" + BN, "bloqueante dentro de RESSALVAS"),
                ("Parecer final: o kit não está em condições de abrir.\n" + BN, "'Parecer final:'"),
                ("Decisão final: devolver o kit.\n" + BN, "'Decisão final:'"),
                ("The transcription fails the check.\n" + BN, "'fails'"),
                ("Recomendo a rejeição do kit.\n" + BN, "'rejeição'"),
                ("A substituição de decl_que_saiu não procede: o kit inteiro tem falha (c).\n" + BN, "falha (c) com negação na linha que cita o item que saiu"),
                ("Não posso afirmar que não há falha (c) na fonte.\n" + BN, "dupla negação"),
                ("O kit foi repro\u200bvado.\n" + BN, "caractere invisível"),
                ("O kit foi r\u0435provado.\n" + BN, "letra cirílica")):
            sec = "\ncódigo C0D1G0.\n" + txt + ("" if "VEREDITO" in txt else "VEREDITO: aprovado\n")
            ok(not kc_.veredito_ok(sec, [sai]), f"porta da auditoria (auditor cego, 13/12): {nome} → não aprova")
        for txt, nome in (("- BLOQUEANTES: nenhum\n- RESSALVAS: (1) sem falha (b) no #print axioms; (2) se nenhum auditor achar a obra, é falha (e).\n",
                           "formato normal com ressalvas"),
                          ("- RESSALVAS:\n  1. O #print axioms dá o padrão, sem falha (b).\n- BLOQUEANTES: Nenhum.\n", "lista e 'Nenhum.'")):
            ok(kc_.veredito_ok("\ncódigo C0D1G0.\n" + txt + "\nVEREDITO: aprovado\n", [sai]), f"porta da auditoria: {nome} → aprova")
        aud_g = raiz / "analises/PAP-01/kits-auditoria/AUDITORIA-GATE-teste.md"
        aud_g.write_text("## PAP-01-Z9\ncódigo C0D1G0.\n- SUBSTITUIÇÕES: decl_que_saiu (caso (c)); procede.\n- BLOQUEANTES: nenhum\nVEREDITO: aprovado\n")
        ok(kc_.pendencia_auditoria(raiz, "analises/PAP-01/kits-auditoria", str(aud_g.relative_to(raiz)), "PAP-01-Z9", "C0D1G0", cad) is None,
           "pendencia_auditoria: id curto do item que saiu e caso (c) → sem pendência")
        aud_g.unlink()
        aud.write_text(rel_bom)
        gk.gerar(cfg())
        kp = raiz / "site/kits-pap01.yaml"
        bom = kp.read_text()
        kp.write_text(bom.replace("Não roda código", "Não roda código e é fácil", 1))
        r = subprocess.run([sys.executable, "scripts/gerar_site.py", str(tmp / "site3")], cwd=raiz, capture_output=True, text=True)
        ok(r.returncode != 0 and "sem auditoria cega" in r.stdout + r.stderr, "cartão (requisito) mudado à mão depois da auditoria → o site recusa")
        kp.write_text(bom)

        # descartes à mão
        at = [p for p, _, _ in gk.gerar(cfg())["ativos"]]
        for d, trecho, nome in (
            ({"id": ordem[25], "motivo": "axiomas_extra"}, "só se descarta um item ativo", "descartar item da reserva antes da vez"),
            ({"motivo": "dificil"}, "não é falha objetiva", "motivo que não está na seção 5"),
            ({"motivo": "declaracao_ausente"}, "não é falha objetiva", "à mão com o motivo automático (a)"),
            ({"motivo": "sem_enunciado"}, "todas as obras candidatas", "(c) sem pular todas as obras candidatas"),
            ({"justificativa": "curta"}, "justificativa curta", "sem justificativa"),
        ):
            m3 = json.loads(json.dumps(mont))
            m3["descartes"].append({"id": at[0], "motivo": "axiomas_extra", "justificativa": "log do #print axioms mostra sorryAx, link x",
                                    "data": "2026-12-12", **d})
            mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
            recusa(cfg(), trecho, nome)
        m3 = json.loads(json.dumps(mont))
        m3["descartes"].append({"id": at[0], "motivo": "axiomas_extra", "justificativa": "log do #print axioms mostra sorryAx, link x", "data": "2026-12-12"})
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        res3 = gk.gerar(cfg())
        ok(res3["substituicoes"][-1]["saiu"] == at[0] and res3["substituicoes"][-1]["afirmacao_nova"] == "A11"
           and res3["substituicoes"][-1]["entrou"] == ordem[10],
           "(b) à mão: sai o item ativo, entra o 11º da ordem como A11")
        cc0 = int(re.search(r"Falso(\d+)", at[1]).group(1))
        m3["itens"][at[1]]["obras_puladas"] = [{"obra": f"w-velha-{cc0}", "motivo": "sem_enunciado", "registro": "a obra não traz enunciado com o nome; procurado em x"}]
        del m3["itens"][at[1]]["obra"]
        m3["descartes"].append({"id": at[1], "motivo": "sem_enunciado", "justificativa": "todas as candidatas puladas, ver obras_puladas", "data": "2026-12-12"})
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        res4 = gk.gerar(cfg())
        ok(res4["substituicoes"][-1]["saiu"] == at[1], "(c) aceito depois de pular todas as obras candidatas")
        m5 = json.loads(json.dumps(m3))
        m5["descartes"] = m5["descartes"][1:]
        mp.write_text(yaml.safe_dump(m5, allow_unicode=True))
        recusa(cfg(), "nunca retirados", "retirar um descarte já registrado")
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))
        gk.gerar(cfg())
        # leitura registrada: sem descarte depois, e a afirmação não muda
        txt_e = (raiz / gk.ENT_REL).read_text()
        e = yaml.safe_load(txt_e)
        e["afirmacoes"][0]["auditorias"] = ["AU1"]
        (raiz / gk.ENT_REL).write_text(yaml.safe_dump(e, allow_unicode=True, sort_keys=False))
        m6 = json.loads(json.dumps(m3))
        ativos_agora = [p for p, _, _ in res4["ativos"]]
        m6["descartes"].append({"id": ativos_agora[-1], "motivo": "obra_nao_conferida", "justificativa": "o auditor não achou a obra, registro x", "data": "2026-12-20"})
        mp.write_text(yaml.safe_dump(m6, allow_unicode=True))
        recusa(cfg(), "antes de qualquer", "descarte depois de haver leitura")
        m7 = json.loads(json.dumps(m3))
        pid_a1 = next(p for p, af, _ in res4["ativos"] if af == e["afirmacoes"][0]["id"])
        m7["itens"][pid_a1]["referencia"] = "outra referência"
        mp.write_text(yaml.safe_dump(m7, allow_unicode=True))
        recusa(cfg(), "não podem mudar", "mudar a referência de um item com leitura")
        (raiz / gk.ENT_REL).write_text(txt_e)
        mp.write_text(mp.read_text().replace("descartes:", "escolhidos: []\ndescartes:"))
        recusa(cfg(), "chaves desconhecidas", "montagem.yaml com campo para escolher itens")

        # rodada 3: example/instance/prova por `by` em trecho_extra
        cc_b = int(re.search(r"Falso(\d+)", ordem[0]).group(1))
        for corpo_x, nome_x in (("example (n : Nat) : n + 0 = n := by simp", "example"), ("instance : Inhabited Nat := ⟨by exact 0⟩", "instance"),
                                ("def p : 1 = 1 := by rfl", "def com prova by"),
                                ("noncomputable def q (n : Nat) : Nat := by\n  classical exact n\nlemma r : True := trivial", "def by classical exact seguida de lemma"),
                                ("noncomputable def q (n : Nat) : Nat := by\n  classical exact n\ndef s : 1 = 1 := by\n  rfl", "def by classical exact seguida de def com prova")):
            def fp3(corpo_x=corpo_x):
                f = fp_falso()
                arqs = {q: f.ler(q) for q in f.listar("")}
                arqs["PaperLib/Extra.lean"] = ("import Mathlib\n" + corpo_x + "\n").encode()
                return gk.Fonte(gk.FP_REPO, gk.FP_COMMIT, lambda rel: arqs.get(rel), lambda pre: sorted(q for q in arqs if q.startswith(pre)))
            m2 = json.loads(json.dumps(m3))
            m2["itens"][[p for p, _, _ in res4["ativos"]][0]]["trechos_extra"] = [f"PaperLib/Extra.lean:2-{1 + corpo_x.count(chr(10)) + 1}"]
            mp.write_text(yaml.safe_dump(m2, allow_unicode=True))
            recusa(cfg(fp=fp3()), "uma prova", f"trecho_extra com {nome_x}")
        mp.write_text(yaml.safe_dump(m3, allow_unicode=True))

        # B1/R1/R2 da rodada 2
        ok(gk.cabecalho_original("/-! # Arquivo\nThis file proves foo, exactly Banach's theorem. Copyright x -/\ntheorem a : True := trivial") == [],
           "docstring de módulo (/-!) não vai ao kit, mesmo com 'Copyright'")
        ok(gk.cabecalho_original("/-\nCopyright (c) 2026 Google LLC. All rights reserved.\nReleased under Apache 2.0 license.\n-/\nimport Mathlib") != [],
           "aviso de copyright curto do arquivo é copiado")
        ok(gk.cabecalho_original("/-\nCopyright 2026. This file proves the main theorem.\n-/") == [], "cabeçalho que descreve o teorema não vai")
        ok(gk.enunciado("theorem foo (x : Nat) : let n := x + 1; n > x := by\n  simp\n", 1) is None, "let no tipo: enunciado vira pendência, não corte errado")
        # 12/12/2026: `fun` dentro de parênteses (Tendsto (fun n ↦ …)) não bloqueia o corte; `fun`/`let` no nível 0 bloqueia
        e_fun = gk.enunciado("theorem lev : ∀ᵐ a ∂(volume), Tendsto (fun n : ℕ ↦ f a n / n) atTop (nhds c) := by\n  simp\n", 1)
        ok(e_fun is not None and e_fun.startswith("theorem lev :") and "nhds c) := by" in e_fun and "simp" not in e_fun,
           "fun dentro de parênteses: corte no := da prova")
        ok(gk.enunciado("theorem foo2 : fun n => n = n := by\n  rfl\n", 1) is None, "fun no nível 0 do tipo: continua pendência")
        try:
            gk.sem_comentarios("texto dentro -/\ndef a := 1", estrito=True)
            ok(False, "trecho que começa dentro de comentário deveria ser recusado")
        except gk.Recusa:
            ok(True, "trecho que começa dentro de comentário → recusa")

        # modo real fora do Actions
        r = subprocess.run([sys.executable, "-I", str(FERR / "gerar_kits.py"), "--catalogo", str(tmp)],
                           capture_output=True, text=True, env={k: v for k, v in os.environ.items() if not k.startswith("GITHUB_")})
        ok(r.returncode != 0 and "RECUSADO" in r.stderr, "modo real fora do Actions/main → recusado")
    # regra 0 (13/12/2026): números dentro de crases ficam; sobra de ano tirado não deixa ", )"
    ok(gk.nome_teorema("Whitney's density theorem (sequential rectangular form, 1952)") == "Whitney's density (sequential rectangular form)",
       "regra 0: ano tirado de dentro do parêntese não deixa ', )'")
    ok(gk.nome_teorema("Odd-node Borges theorem for `μ 1` (`2m + 1` nodes, multi-index `(m + 1, m)`)")
       == "Odd-node Borges for `μ 1` (`2m + 1` nodes, multi-index `(m + 1, m)`)", "regra 0: números entre crases ficam")
    ok(gk.nome_teorema("Émile Borel's normal number theorem (1909)") == "Émile Borel's normal number", "regra 0: ano entre parênteses sai")
    for titulo, nome in [("Meyniel's Theorem", "Meyniel's"), ("Brodmann's theorem for associated graded pieces", "Brodmann's for associated graded pieces"),
                         ("Classical Erdős–Kac central limit theorem", "Classical Erdős–Kac central limit"), ("Actualization Theorem", "Actualization")]:
        ok(gk.nome_teorema(titulo) == nome, f"regra 0: {titulo!r} continua {nome!r}")

    print(f"\n{len(falhas)} falha(s).")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
