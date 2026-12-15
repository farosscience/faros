#!/usr/bin/env python3
"""Testes da entrada do site (08/12/2026): "Copiar tudo", perguntas finais e destaque da LTS-01.

Rodar: python scripts/test_site_kits.py. Trabalha em cópias temporárias; não altera o repositório.
"""
from __future__ import annotations

import hashlib
import json
import html
import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import hashlib
import yaml

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import gerar_site as g  # noqa: E402

falhas: list[str] = []


def checar(cond: bool, msg: str) -> None:
    print(("ok    " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def linhas_longas(t: str) -> list[str]:
    return [ln.strip() for ln in t.splitlines() if len(ln.strip()) > 30]


def gerar(raiz: Path) -> Path:
    saida = raiz / "_site"
    r = subprocess.run([sys.executable, "scripts/gerar_site.py", str(saida)], cwd=raiz, capture_output=True, text=True)
    if r.returncode != 0:
        print(r.stdout, r.stderr)
    return saida


def copia() -> Path:
    dest = Path(tempfile.mkdtemp()) / "r"
    shutil.copytree(RAIZ, dest, ignore=shutil.ignore_patterns(".git", "_site", "__pycache__"))
    return dest


def copia_sorteado_sem_kits() -> Path:
    """Cópia com a LTS-01 no estado "sorteio publicado, nenhum kit", para os casos sintéticos. Desde 14/12/2026 o
    workflow lts01-kits.yml roda este teste DEPOIS do gerar_kits.py, e depois os kits ficam na main: aqui se desfaz,
    só na cópia, tudo o que o gerador escreve (kits/, pontos-refuta/, substituicoes-registro.json,
    site/kits-lts01.yaml e as afirmações de entries/LTS-01.yaml) e os registros de auditoria dos kits da LTS-01.
    O sorteio.txt real fica. O estado "lista" do site vem só de haver kits da LTS-01 (estado_lts em gerar_site.py)."""
    r = copia()
    lts = r / "analises" / "LTS-01"
    for d in (lts / "kits", lts / "pontos-refuta", lts / "kits-auditoria"):  # kits-auditoria/ da LTS-01: tudo é dela
        shutil.rmtree(d, ignore_errors=True)
    for f in (lts / "substituicoes-registro.json", r / "site" / "kits-lts01.yaml"):
        f.unlink(missing_ok=True)
    ent = r / "entries" / "LTS-01.yaml"
    txt = ent.read_text(encoding="utf-8")
    antes = yaml.safe_load(txt)
    # troca só o bloco afirmacoes (mesma regra do kits_comum.trocar_afirmacoes), sem reescrever o resto do arquivo
    txt_novo, k = re.subn(r"^afirmacoes:.*?(?=^[^\s#-]|\Z)", "afirmacoes: []\n", txt, count=1, flags=re.M | re.S)
    if k != 1 or yaml.safe_load(txt_novo) != {**antes, "afirmacoes": []}:
        raise SystemExit("copia_sorteado_sem_kits: não consegui esvaziar só as afirmações de entries/LTS-01.yaml")
    ent.write_text(txt_novo, encoding="utf-8")
    # 15/12/2026: a LTS-01 e a PAP-01 estão em leituras abertas (desvios D5 e D8), sem voto; os casos sintéticos
    # abaixo testam o caminho geral de um estudo de fidelidade com votos, que continua no código. Por isso, só na
    # cópia, sai o bloco leituras_abertas do site/kits.yaml. O caminho das leituras abertas é testado no fim.
    kc = r / "site" / "kits.yaml"
    kt, n = re.subn(r"^leituras_abertas:.*?(?=^\S)", "", kc.read_text(encoding="utf-8"), count=1, flags=re.M | re.S)
    if n != 1:
        raise SystemExit("copia_sorteado_sem_kits: bloco leituras_abertas não achado no site/kits.yaml")
    kc.write_text(kt, encoding="utf-8")
    return r


cfg = yaml.safe_load((RAIZ / "site" / "kits.yaml").read_text(encoding="utf-8"))
perguntas = (RAIZ / "site" / "perguntas-finais.txt").read_text(encoding="utf-8").strip()
saida = gerar(copia())
# Kit cuja afirmação já foi decidida pelo quórum sai do site (filtro em gerar_site.py, pela decisão dos votos;
# aqui a conferência é pelo campo estado, que o validate.py exige coerente com o quórum). Desde 10/12/2026 a A5 da
# TETO-01 está confirmada (V2): o kit TETO-01-A5 não tem mais página; os testes de página valem para os publicados.
publicados = {d.name for d in (saida / "kit").iterdir()}
_est = {(e["id"], a["id"]): a["estado"] for e in (yaml.safe_load(f.read_text(encoding="utf-8"))
        for f in (RAIZ / "entries").glob("*.yaml")) for a in e.get("afirmacoes") or []}
for k in cfg["kits"]:
    decidido = _est.get((k["entrada"], k["afirmacao"])) in ("confirmada", "refutada", "contestada")
    if not k.get("sem_kit") and not k["id"].startswith(("LTS-01-", "PAP-01-")):
        checar((k["id"] in publicados) != decidido, f"{k['id']}: publicado se e só se a afirmação não está decidida")

# 1. "Copiar tudo": Texto 1 inteiro, arquivos inteiros, nada da etapa 1b nem da 2, nada das perguntas.
leitura = [k for k in cfg["kits"] if k.get("colar_tudo")]
checar(len(leitura) >= 2, f"há kits de leitura com colar_tudo ({len(leitura)})")
for k in leitura:
    tudo = g.texto_tudo(k)
    t1 = g.ler_texto(k["etapa1"]["texto"])
    t2 = g.ler_texto(k["etapa2"]["texto"])
    checar(t1 in tudo, f"{k['id']}: Copiar tudo traz o Texto 1 sem mudança")
    for a in k["etapa1"]["arquivos"]:
        checar((RAIZ / a).read_text(encoding="utf-8").rstrip("\n") in tudo, f"{k['id']}: traz {Path(a).name} inteiro")
    vaza = [ln for ln in linhas_longas(t2) if ln in tudo]
    if k.get("etapa1b"):
        vaza += [ln for ln in linhas_longas(g.ler_texto(k["etapa1b"]["texto"])) if ln in tudo]
    for a in k["etapa2"]["arquivos"]:
        vaza += [ln for ln in linhas_longas((RAIZ / a).read_text(encoding="utf-8")) if ln in tudo]
    checar(not vaza, f"{k['id']}: nada da etapa 1b/2 no Copiar tudo {vaza[:2]}")
    checar("DECLARAÇÕES" not in tudo and perguntas.splitlines()[1] not in tudo,
           f"{k['id']}: as perguntas finais não estão no Copiar tudo")
    # Recibo (desde 09/12/2026): código no aviso, antes do Texto 1; código de fim só na última linha;
    # linhas pedidas existem no arquivo; os valores das linhas não aparecem fora do arquivo colado.
    r = g.recibo(k)
    checar(re.fullmatch(rf"FAROS-{re.escape(k['id'])}-[0-9a-f]{{8}}", r["codigo"]) is not None, f"{k['id']}: código do kit")
    checar(tudo.index(r["codigo"]) < tudo.index(t1), f"{k['id']}: pedido de RECIBO antes do Texto 1")
    checar(tudo.count(r["fim"]) == 1 and tudo.rstrip().endswith(f"(código de fim: {r['fim']}) ====="),
           f"{k['id']}: código de fim só na última linha")
    alvo = next(a for a in k["etapa1"]["arquivos"] if Path(a).name == r["arquivo"])
    ls = (RAIZ / alvo).read_text(encoding="utf-8").rstrip("\n").split("\n")
    checar(r["n_linhas"] == len(ls) and len(r["pares"]) == 3
           and all(ls[na - 1] == x and ls[nb - 1] == y and nb > na and not any(l.strip() for l in ls[na:nb - 1])
                   for na, x, nb, y in r["pares"]), f"{k['id']}: pares do recibo conferem com {r['arquivo']}")
    aviso = tudo[:tudo.index(t1)]
    checar(not any(y.strip() in aviso for _, _, _, y in r["pares"]), f"{k['id']}: o aviso não entrega as linhas pedidas")
    checar(all(tudo.count(x.strip()) == 2 and tudo.count(y.strip()) == 1 for _, x, _, y in r["pares"]),
           f"{k['id']}: âncoras e respostas únicas no colado")
    k2 = dict(k); k2["etapa1"] = dict(k["etapa1"]); k2["etapa1"]["texto"] = {"arquivo": k["etapa1"]["texto"]["arquivo"]}
    checar(g.recibo(k2)["codigo"] == r["codigo"], f"{k['id']}: recibo reprodutível")
    orig = g.ler_texto
    g.ler_texto = lambda spec: orig(spec) + " "
    checar(g.recibo(k)["codigo"] != r["codigo"], f"{k['id']}: código muda se o Texto 1 muda")
    g.ler_texto = orig
    checar(not any(x.strip().startswith(("--", "/-", "#", "theorem ", "lemma ", "def ")) or y.strip().startswith(("--", "/-", "#"))
                   for _, x, _, y in r["pares"]), f"{k['id']}: âncoras sem comentários, #print nem cabeçalhos")
    for lang, pre in (("pt", ""), ("en", "en/")):
        if k["id"] not in publicados:
            break
        pag = (saida / pre / "kit" / k["id"] / "index.html").read_text(encoding="utf-8")
        m = re.search(r'<textarea id="textotudo"[^>]*>(.*?)</textarea>', pag, re.S)
        checar(bool(m) and html.unescape(m.group(1)) == g.texto_tudo(k, lang), f"{k['id']} ({lang}): a página copia exatamente esse texto")
    # Versão em inglês (desde 09/12/2026): Texto 1 en sem mudança, arquivos en inteiros, recibo EN, nada em
    # português fora do .lean, perguntas finais em inglês no fim do texto2 en, e TRADUCAO.md com os SHA-256
    # atuais dos originais e das traduções (se um original muda, a tradução precisa ser refeita e conferida).
    if g.tem_en(k):
        ke = g.kl(k, "en")
        te = g.texto_tudo(k, "en")
        re_ = g.recibo(k, "en")
        checar(g.ler_texto(ke["etapa1"]["texto"]) in te, f"{k['id']} (en): Copiar tudo traz o Texto 1 en sem mudança")
        checar(all((RAIZ / a).read_text(encoding="utf-8").rstrip("\n") in te for a in ke["etapa1"]["arquivos"]),
               f"{k['id']} (en): traz os arquivos en inteiros")
        checar(re.fullmatch(rf"FAROS-{re.escape(k['id'])}-EN-[0-9a-f]{{8}}", re_["codigo"]) is not None
               and re_["codigo"] != r["codigo"], f"{k['id']} (en): código do recibo próprio")
        checar(te.rstrip().endswith(f"(end code: {re_['fim']}) =====") and te.count(re_["fim"]) == 1,
               f"{k['id']} (en): código de fim só na última linha")
        lean = next(a for a in ke["etapa1"]["arquivos"] if ".lean" in a)
        checar(lean in k["etapa1"]["arquivos"], f"{k['id']} (en): o .lean é o mesmo arquivo do kit pt")
        fora = te.replace((RAIZ / lean).read_text(encoding="utf-8").rstrip("\n"), "")
        checar(not re.search(r"\b(não|você|afirmação|etapa|INÍCIO|RECIBO|anexei|colei)\b", fora),
               f"{k['id']} (en): nada em português no Copiar tudo fora do .lean")
        if k["id"] in publicados:
            t2e = (saida / "arquivos" / k["id"] / "en" / "texto2.txt").read_text(encoding="utf-8")
            checar(t2e.startswith(g.ler_texto(ke["etapa2"]["texto"])) and "DECLARATIONS:" in t2e and "DECLARAÇÕES" not in t2e,
                   f"{k['id']} (en): texto2 en com as perguntas finais em inglês")
        trad = (RAIZ / Path(ke["roteiro"]).parent / "TRADUCAO.md").read_text(encoding="utf-8")
        orig = list(k["etapa1"]["arquivos"]) + [k["etapa1"]["texto"]["arquivo"], k["etapa2"]["texto"]["arquivo"]]
        trs = list(ke["etapa1"]["arquivos"]) + [ke["etapa1"]["texto"]["arquivo"], ke["etapa2"]["texto"]["arquivo"]]
        for a in sorted(set(orig + trs)) + ["site/perguntas-finais.txt", "site/perguntas-finais.en.txt"]:
            hx = hashlib.sha256((RAIZ / a).read_bytes()).hexdigest()
            checar(f"{hx}  {a}" in trad, f"{k['id']} (en): TRADUCAO.md traz o SHA-256 atual de {a}")
        if k["id"] in publicados:
            checar(not any(ln in html.unescape(pag) for ln in linhas_longas(t2)), f"{k['id']} ({lang}): Texto 2 fora do HTML")
            checar("chatgpt.com/?q" not in pag and "claude.ai/new?q" not in pag,
                   f"{k['id']} ({lang}): sem botão de conversa preenchida (não confiável no teste de 08/12)")

# 2. Perguntas finais: no fim do texto da etapa 2 de todo kit, depois do texto original (e do formato do voto).
for k in cfg["kits"]:
    if k.get("sem_kit") or k["id"] not in publicados:
        continue
    t2 = g.ler_texto(k["etapa2"]["texto"])
    arq = (saida / "arquivos" / k["id"] / "texto2.txt").read_text(encoding="utf-8")
    checar(arq.startswith(t2) and arq.rstrip().endswith(perguntas) and arq.index(perguntas) > len(t2) - 1,
           f"{k['id']}: perguntas finais no fim do Texto 2, depois do texto original")
    t1 = (saida / "kit" / k["id"] / "index.html").read_text(encoding="utf-8")
    checar("DECLARAÇÕES" not in html.unescape(t1), f"{k['id']}: perguntas fora da página (só no texto2.txt)")

# 3. Destaque da LTS-01: antes do sorteio, depois do sorteio sem kits, e com kits.
inicio = (saida / "index.html").read_text(encoding="utf-8")
# 14/12/2026: a âncora é o marcador do quadro (existe nos três estados), não a data, que só aparece no estado "antes"
QUADRO_LTS = 'class="card destaque lts"'
checar("Faros em 1 minuto" in inicio and QUADRO_LTS in inicio, "início pt: 1 minuto e quadro da LTS-01")
checar(inicio.index("Faros em 1 minuto") < inicio.index(QUADRO_LTS) < inicio.index("Outras auditorias abertas"),
       "ordem: 1 minuto, LTS-01, kits")
# o conteúdo do quadro conferido pelo estado real (mesma conta que pag_inicio/bloco_lts fazem no site)
_cfg_e = g.carregar_cfg()
_ent_e = g.carregar_entradas()
_kits_e = g.montar(_ent_e, _cfg_e)
_lts_abertos = [k for k in _kits_e if k["entrada"] == "LTS-01"]
_lts_todos = [k for k in list(_kits_e) + g.decididos_fid(_ent_e, _cfg_e) if k["entrada"] == "LTS-01"]
_estado = g.estado_lts(_cfg_e, _lts_todos)
_qd = inicio[inicio.index(QUADRO_LTS):]
_qd = _qd[:_qd.index("</section>")]
print(f"      (estado real da LTS-01: {_estado})")
if _estado == "antes":
    checar("segunda, 14/12" in _qd, "quadro LTS-01 (antes): traz a data do sorteio")
elif _estado == "sorteado":
    checar("foram sorteados" in _qd and "segunda, 14/12" not in _qd, "quadro LTS-01 (sorteado): 'foram sorteados', sem a data")
else:
    # kit com sem_kit (em preparação, como o gerador publica antes da auditoria cega do kit) não tem botão
    _prontos = [k for k in _lts_abertos if not k.get("sem_kit")]
    _prep = [k for k in _lts_abertos if k.get("sem_kit")]
    checar(bool(_lts_abertos) and all(f'href="kit/{k["id"]}/index.html"' in _qd for k in _prontos)
           and not any(f'href="kit/{k["id"]}/' in _qd for k in _prep),
           f"quadro LTS-01 (lista): botão de cada kit pronto ({len(_prontos)}), nenhum nos em preparação ({len(_prep)})")
    if _prep:
        checar(_qd.count(g.T["pt"]["lts_prep"]) == len(_prep), "quadro LTS-01 (lista): itens em preparação aparecem como tal")
# 13/12/2026: entrada enxuta (sem o bloco "Participe agora, sem baixar nada" nem a frase do piloto; ela fica na página de auditores)
# 13/12/2026: quadro da LTS-01 em linguagem simples (sem jargão) e cartões da PAP-01 com nome em português
import re as _re
# só nos estados em que o bloco_lts promete o texto simples (antes de abrir); na lista, os cartões são técnicos
for _lg, _pg in ([] if _estado == "lista" else (("pt", inicio), ("en", (saida / "en" / "index.html").read_text(encoding="utf-8")))):
    _q = _pg[_pg.index('class="card destaque lts"'):]
    _q = html.unescape(_re.sub("<[^>]+>", " ", _q[:_q.index("</section>")])).lower()
    for _w in ("kit", "afirmação", "claim", "v0", "v2", "quórum", "quorum", "drand", "pré-registro", "pre-registration", "lean"):
        checar(_w not in _q, f"quadro LTS-01 ({_lg}) sem '{_w}'")
    checar(("detalhes" if _lg == "pt" else "details") in _q, f"quadro LTS-01 ({_lg}) com link de detalhes")
_h3 = [html.unescape(x) for x in _re.findall(r"<h3>(.*?)</h3>", inicio)]
checar(not any("'s" in x or "exactMatch" in x for x in _h3), "cartões pt sem nome em inglês")
checar(all(k["id"] in g.NOMES_PT for k in g.carregar_cfg()["kits"] if k["entrada"] == "PAP-01"), "todo kit da PAP-01 tem nome em português")
# LTS-01 (14/12/2026): cartões com nome em português, sem nada da etapa 2 (sentido, revisão, prova)
_lts = [k for k in g.carregar_cfg()["kits"] if k["entrada"] == "LTS-01"]
checar(all(k["id"] in g.NOMES_PT for k in _lts), "todo kit da LTS-01 tem nome em português")
for _k in _lts:
    _n = g.NOMES_PT[_k["id"]].lower()
    checar(not any(w in _n for w in ("prov", "refut", "revis", "conjectur", "left to solve", "routine", "fiel", "statement")),
           f"nome do cartão {_k['id']} sem nada da etapa 2")
    checar(html.escape(g.NOMES_PT[_k["id"]], quote=False) in inicio or g.NOMES_PT[_k["id"]] in html.unescape(inicio),
           f"cartão {_k['id']} com o nome em português na página inicial")
checar("Participe agora" not in inicio and "fase de teste" not in inicio and "conhecem o autor" not in inicio,
       "início: sem o bloco 'sem baixar nada' e sem a frase do piloto")
aud_pg = (saida / "auditores" / "index.html").read_text(encoding="utf-8")
checar("Até agora, quem conferiu conhece o autor do Faros. Queremos gente de fora." in aud_pg, "auditores (pt): linha de quem conhece o autor")
checar("So far, everyone who checked knows the Faros author." in (saida / "en" / "auditores" / "index.html").read_text(encoding="utf-8"),
       "auditores (en): linha de quem conhece o autor")
checar(inicio.index("Faros em 1 minuto") < inicio.index("Como participar (sem saber matemática)") < inicio.index(QUADRO_LTS),
       "ordem: 1 minuto, Como participar, LTS-01")
# "Começar agora": só kit curto, pronto para colar, que não pede PDF (13/12/2026)
_cfg_all = g.carregar_cfg()
_pub = [k for k in _cfg_all["kits"] if k["id"] in publicados]
_pub = [k for k in _pub if g.fidelidade_kit(k)] + [k for k in _pub if not g.fidelidade_kit(k)]
kpart_k = g.kit_participar(_cfg_all, _pub)
kpart = kpart_k["id"]
checar(not kpart_k.get("fonte_pdf") and kpart_k.get("colar_tudo"), f"Começar agora: {kpart} é curto e não pede PDF")
checar(f'<a class="btn grande" href="kit/{kpart}/index.html">Começar agora</a>' in inicio, f"Começar agora leva ao kit {kpart}")
_longo = [k for k in _pub if k.get("fonte_pdf")]
if _longo:
    _k = g.kit_participar({**_cfg_all, "participar": _longo[0]["id"]}, _pub)
    checar(_k is not None and not _k.get("fonte_pdf"), "Começar agora: participar apontando para kit com PDF é ignorado")
checar('<details class="dentro"><summary>Como funciona por dentro</summary>' in inicio and "<details open" not in inicio,
       "regras recolhidas num bloco fechado")
kp5 = (saida / "kit" / kpart / "index.html").read_text(encoding="utf-8")
checar(kp5.index("Antes de começar") < kp5.index('<details class="dentro">') < kp5.index("Para o voto contar como cego")
       < kp5.index('id="textotudo"'), "kit de leitura: essencial visível, regras completas recolhidas")
checar("Fazer o mesmo" not in kp5 and "Use a sua própria conta" in kp5, "kit: regra de memória continua na página")
checar("Faros in 1 minute" in (saida / "en" / "index.html").read_text(encoding="utf-8"), "início en")
checar("não se conhecem" not in inicio and "don't know each other" not in inicio,
       "não afirma que os auditores não se conhecem")
# casos sintéticos da LTS-01: partem de uma cópia sem kits (vale antes e depois do gerador ter rodado na main)
r = copia_sorteado_sem_kits()
# desde 14/12/2026 o sorteio real existe: a pasta pode já estar lá, e o sorteio.txt real não é sobrescrito
(r / "analises" / "LTS-01" / "sorteio").mkdir(exist_ok=True)
if not (r / "analises" / "LTS-01" / "sorteio" / "sorteio.txt").is_file():
    (r / "analises" / "LTS-01" / "sorteio" / "sorteio.txt").write_text("teste\n")
s2 = gerar(r)
pag = (s2 / "index.html").read_text(encoding="utf-8")
checar("foram sorteados" in pag and "segunda, 14/12" not in pag, "LTS-01 depois do sorteio, sem kits")
# com um kit de teste (afirmação inventada, só nesta cópia)
ent = r / "entries" / "LTS-01.yaml"
d = yaml.safe_load(ent.read_text(encoding="utf-8"))
d.setdefault("afirmacoes", []).append({"id": "A1", "texto": "teste", "nivel": "V0", "estado": "registrada",
                                       "auditorias": [], "evidencia": "teste"})
ent.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
c2 = yaml.safe_load((r / "site" / "kits.yaml").read_text(encoding="utf-8"))
base = next(k for k in c2["kits"] if k["id"] == "TETO-01-A5")
# desde 09/12/2026 um kit da LTS-01 só abre com os arquivos em analises/LTS-01/kits/<id>/, conferidos pelo
# SHA256SUMS, e com a auditoria cega do conteúdo atual (kits-auditoria/)
kd = r / "analises" / "LTS-01" / "kits" / "LTS-01-A1"
kd.mkdir(parents=True)
def para_kit(rel):
    shutil.copyfile(r / rel, kd / Path(rel).name)
    return f"analises/LTS-01/kits/LTS-01-A1/{Path(rel).name}"
kit = {**base, "id": "LTS-01-A1", "entrada": "LTS-01", "afirmacao": "A1",
       "roteiro": para_kit(base["roteiro"]),
       "etapa1": {"arquivos": [para_kit(a) for a in base["etapa1"]["arquivos"]], "texto": {"arquivo": para_kit(base["etapa1"]["texto"]["arquivo"])}},
       "etapa1b": {"texto": {"arquivo": para_kit("analises/LTS-01/kit-modelo/Texto-1b-para-colar.txt")}},
       "etapa2": {"arquivos": [], "texto": {"arquivo": para_kit(base["etapa2"]["texto"]["arquivo"])}}}
be = base["en"]
kit["en"] = {**be, "roteiro": para_kit(be["roteiro"]) if be.get("roteiro") else None,
             "etapa1": {"arquivos": [para_kit(a) for a in be["etapa1"]["arquivos"]], "texto": {"arquivo": para_kit(be["etapa1"]["texto"]["arquivo"])}},
             "etapa1b": {"texto": {"arquivo": para_kit("analises/LTS-01/kit-modelo/Texto-1b-para-colar.en.txt")}},
             "etapa2": {**be["etapa2"], "texto": {"arquivo": para_kit(be["etapa2"]["texto"]["arquivo"])}}}
kit["en"] = {k: v for k, v in kit["en"].items() if v is not None}
# desde 09/12/2026 (noite) kits da LTS-01/PAP-01 só vêm do arquivo gerado (site/kits-lts01.yaml), e o cartão do
# site (subtítulo, requisito, tempo, voto, aviso) está no kit como CARTAO.json, portanto no código de auditoria
c_kits = c2["kits"] + [kit]
(r / "site" / "kits.yaml").write_text(yaml.safe_dump({**c2, "kits": c_kits}, allow_unicode=True, sort_keys=False), encoding="utf-8")
rr = subprocess.run([sys.executable, str(r / "scripts" / "gerar_site.py"), str(r / "_no_kits_yaml")], capture_output=True, text=True)
checar(rr.returncode != 0 and "só pode vir do gerador" in rr.stdout + rr.stderr, "kit da LTS-01 posto à mão no site/kits.yaml: recusado")
(r / "site" / "kits.yaml").write_text(yaml.safe_dump(c2, allow_unicode=True, sort_keys=False), encoding="utf-8")
(r / "site" / "kits-lts01.yaml").write_text(yaml.safe_dump({"kits": [kit]}, allow_unicode=True, sort_keys=False), encoding="utf-8")
CAMPOS_CARTAO = ("subtitulo", "requisito", "tempo", "voto", "aviso")
(kd / "CARTAO.json").write_text(json.dumps(kit, ensure_ascii=False, sort_keys=True, indent=1) + "\n")
somas = "".join(f"{hashlib.sha256(q.read_bytes()).hexdigest()}  {q.name}\n" for q in sorted(kd.iterdir()))
(kd / "SHA256SUMS").write_text(somas)
s_sem = r / "_sem_auditoria"
rr = subprocess.run([sys.executable, str(r / "scripts" / "gerar_site.py"), str(s_sem)], capture_output=True, text=True)
checar(rr.returncode != 0 and "sem auditoria cega" in rr.stdout + rr.stderr, "LTS-01: kit sem auditoria do kit não é publicado")
(r / "analises" / "LTS-01" / "kits-auditoria").mkdir()
(r / "analises" / "LTS-01" / "kits-auditoria" / "teste.md").write_text(
    "## LTS-01-A1\n" + hashlib.sha256(somas.encode()).hexdigest() + "\nVEREDITO: aprovado\n")
s3 = gerar(r)
pag = (s3 / "index.html").read_text(encoding="utf-8") if (s3 / "index.html").exists() else ""
checar("Os 10 problemas sorteados" in pag and "kit/LTS-01-A1/index.html" in pag, "LTS-01 com kits: lista os itens com Começar")
kp = (s3 / "kit" / "LTS-01-A1" / "index.html").read_text(encoding="utf-8") if (s3 / "kit" / "LTS-01-A1").exists() else ""
checar('id="texto1b"' in kp and kp.index('id="textotudo"') < kp.index('id="texto1b"') < kp.index('id="texto2"'),
       "kit com etapa 1b: ordem Copiar tudo, 1b, 2")
# o cartão entra no código: mudar o requisito (ou o subtítulo) no YAML gerado depois da auditoria impede o site
for campo, novo_val in (("requisito", {"pt": "outro texto", "en": "other"}), ("subtitulo", {"pt": "outro", "en": "other"}),
                        ("cego_extra", {"pt": "regra nova", "en": "new rule"}), ("afirmacao", "A2")):
    (r / "site" / "kits-lts01.yaml").write_text(yaml.safe_dump({"kits": [{**kit, campo: novo_val}]}, allow_unicode=True, sort_keys=False), encoding="utf-8")
    rr = subprocess.run([sys.executable, str(r / "scripts" / "gerar_site.py"), str(r / f"_cartao_{campo}")], capture_output=True, text=True)
    checar(rr.returncode != 0 and "sem auditoria cega" in rr.stdout + rr.stderr, f"cartão: {campo} mudado depois da auditoria → kit não publica")
(r / "site" / "kits-lts01.yaml").write_text(yaml.safe_dump({"kits": [kit]}, allow_unicode=True, sort_keys=False), encoding="utf-8")

# vazamento da divergência (09/12/2026, noite): com 0, 3 ou 4 leituras, a lista e a página do kit são iguais
# (fora o total do bloco, que não identifica o item); nunca "até 5, por divergência" nem "x de 3" por item
def pagina_com_votos(nv):
    d2 = yaml.safe_load(ent.read_text(encoding="utf-8"))
    d2["auditorias"] = [{"id": f"AU{i}", "tipo": "leitura_fidelidade", "data": "2026-12-20"} for i in range(1, nv + 1)]
    return d2
import importlib.util
sys.path.insert(0, str(r / "scripts"))
_sp = importlib.util.spec_from_file_location("gerar_site_copia", r / "scripts" / "gerar_site.py")
gs = importlib.util.module_from_spec(_sp)
_sp.loader.exec_module(gs)
gs.RAIZ = r
cfg_t = gs.carregar_cfg()
k_t = next(k for k in cfg_t["kits"] if k["id"] == "LTS-01-A1")
vistos = set()
for nv in (0, 2, 3, 4):
    kk = {**k_t, "votos": nv, "lista_votos": [], "fams": ["ChatGPT", "Claude", "Gemini"][:min(nv, 3)], "e": {"id": "LTS-01", "titulo": "t", "en": {"titulo": "t"}}, "ordem": 0}
    for lang in ("pt", "en"):
        bl = gs.bloco_lts(lang, cfg_t, [kk], "LTS-01")
        bl_sem_total = re.sub(r'<p class="mut">(Leituras registradas|Readings recorded)[^<]*</p>', "", bl)
        pk = gs.texto_falta(kk, lang) + gs.texto_familia(kk, lang)
        vistos.add((lang, bl_sem_total, pk))
        checar("divergência)" not in bl and "after disagreement)" not in bl and f"{nv} de 3" not in bl and f"{nv} of 3" not in bl,
               f"LTS-01, {nv} leituras ({lang}): a lista não mostra a contagem do item")
checar(len(vistos) == 2, "com 0, 2, 3 ou 4 leituras, o item aparece igual na lista e na página (só o total do bloco muda)")
kp2 = (s3 / "kit" / "LTS-01-A1" / "index.html").read_text(encoding="utf-8")
# quem leu qual item: nem na página do kit nem na de auditores, enquanto a pergunta está aberta
e_t = {**yaml.safe_load(ent.read_text(encoding="utf-8")), "estado": "aberta"}
e_t["auditorias"] = [{"id": f"AU{i}", "tipo": "leitura_fidelidade", "data": "2026-12-20", "auditor": f"Leitor {i}",
                      "operada_pelo_autor": False, "protocolo": "faros-v0.1", "cega": True, "veredito": "confirma", "agente": {"modelo": "m", "provedor": "openai"}} for i in (1, 2, 3)]
e_t["afirmacoes"] = [{**e_t["afirmacoes"][0], "auditorias": ["AU1", "AU2", "AU3"]}]
try:
    cr = gs.creditos(e_t, "pt") + gs.creditos(e_t, "en")
    checar("(A1" not in cr and "item não mostrado" in cr and "item not shown" in cr, "créditos da LTS-01 aberta não dizem qual item cada pessoa leu")
except Exception as ex:  # se a função mudar de assinatura, o teste tem de falhar visivelmente
    checar(False, f"créditos da LTS-01 aberta: {ex}")
checar('class="barra"' not in kp2 and "0 de 3 votos" not in kp2, "página do kit da LTS-01 sem barra de votos")

# ressalva (a) da auditoria do gerador da PAP-01 (12/12/2026): item decidido não some da lista ("Os 10…" com 9) e,
# com todos decididos, o destaque não volta a "kits em preparação"
_dv, _vv = gs.v.decisao, gs.v.votos_validos
try:
    gs.v.votos_validos = lambda af, auds: [{"id": "AUx"}] * 3
    gs.v.decisao = lambda votos: "confirmada"
    ents = gs.carregar_entradas()
    ents["LTS-01"] = e_t
    cfg_d = gs.carregar_cfg()
    dec = gs.decididos_fid(ents, cfg_d)
    # 12/12/2026: o votos_validos simulado vale para toda afirmação de fidelidade; com kits da PAP-01 abertos (gerador),
    # eles também aparecem "decididos". O teste é da LTS-01: olha só os itens dela.
    so_lts = lambda ks: [k["id"] for k in ks if k["id"].startswith("LTS-01-")]
    checar(so_lts(dec) == ["LTS-01-A1"], "decididos_fid: o item com quórum aparece como decidido")
    abertos_d = gs.montar(ents, cfg_d)
    checar("LTS-01-A1" not in [k["id"] for k in abertos_d], "montar(): o item decidido continua fora das auditorias abertas")
    for lang, lista, enc in (("pt", "Os 10 problemas sorteados", "Leituras deste item encerradas"),
                             ("en", "The 10 problems drawn", "Readings for this item are closed")):
        pg = gs.pag_inicio(lang, abertos_d, ents, cfg_d)
        checar(lista in pg and enc in pg and "kit/LTS-01-A1/index.html" not in pg.split(gs.T[lang]["lts_rot"])[1].split("</section>")[0],
               f"todos decididos ({lang}): o destaque continua na lista, com 'encerradas' e sem botão")
        checar(gs.T[lang]["lts_sorteado"] not in pg, f"todos decididos ({lang}): não volta a 'kits em preparação'")
    ents["LTS-01"] = {**e_t, "estado": "resolvida"}
    pg = gs.pag_inicio("pt", gs.montar(ents, cfg_d), ents, cfg_d)
    checar(so_lts(gs.decididos_fid(ents, cfg_d)) == ["LTS-01-A1"] and gs.T["pt"]["lts_sorteado"] not in pg
           and "Leituras deste item encerradas" in pg, "pergunta resolvida e todos decididos: não volta a 'kits em preparação'")
finally:
    gs.v.decisao, gs.v.votos_validos = _dv, _vv

# 4. Marca e peso: logo e favicon em todas as páginas, nada carregado de fora.
for h in saida.rglob("*.html"):
    t = h.read_text(encoding="utf-8")
    rel = h.relative_to(saida)
    checar('class="marca"' in t and "<svg" in t and 'rel="icon"' in t, f"{rel}: logo e favicon")
    externos = re.findall(r'<(?:link|script|img)[^>]+(?:href|src)="https?://[^"]+"', t)
    checar(not externos, f"{rel}: nada carregado de fora {externos[:1]}")
for f in ("favicon.svg", "favicon-32.png", "apple-touch-icon.png"):
    checar((saida / f).is_file(), f"{f} publicado")
checar(max(h.stat().st_size for h in saida.glob("index.html")) < 60_000, "página inicial leve (< 60 kB)")

# Leituras abertas (15/12/2026; PAP-01 D8, LTS-01 D5), no site gerado do repositório real
_la = g.carregar_cfg().get("leituras_abertas") or {}
checar(set(_la.get("estudos") or []) == {"PAP-01", "LTS-01"} and not _la.get("itens"),
       "leituras abertas: PAP-01 e LTS-01, nenhum item do piloto aberto ainda")
for _q in ('class="card destaque lts"', 'class="card destaque pap"'):
    if _q in inicio:
        _blk = inicio[inicio.index(_q):].split("</section>", 1)[0]
        checar("Leituras abertas: sem voto e sem placar" in _blk, f"{_q}: texto de leituras abertas")
        checar(not re.search(r"\d+ de 3|3 pessoas|3 juízes|votos? cegos?|quórum", _blk), f"{_q}: nada de placar, quórum ou '3 pessoas'")
        checar('href="divergencias/index.html"' in _blk, f"{_q}: link para o registro de divergências")
        checar('class="btn"' not in _blk, f"{_q}: nenhum kit aberto (Texto 1 antigo ou fora do piloto)")
checar(not any(d.startswith(("PAP-01-", "LTS-01-")) for d in publicados), "nenhuma página de kit da PAP-01 ou da LTS-01 publicada")
_dv = (saida / "divergencias" / "index.html").read_text(encoding="utf-8")
checar("Registro de divergências" in _dv and "Nenhuma divergência registrada" in _dv and "Não declara nenhum enunciado fiel" in _dv,
       "página de divergências (pt), vazia, com a promessa pública")
checar("Divergence register" in (saida / "en" / "divergencias" / "index.html").read_text(encoding="utf-8"), "página de divergências (en)")
_kp = next(k for k in g.carregar_cfg()["kits"] if k["entrada"] == "PAP-01" and not k.get("sem_kit"))
checar(not g.texto1_novo(_kp), f"{_kp['id']}: o Texto 1 gerado antes (com VERDICT) não conta como novo")
checar(g.janela_aberta(g.carregar_cfg(), "2027-01-19T15:00:00Z") and not g.janela_aberta(g.carregar_cfg(), "2027-02-09T15:00:00Z"),
       "janela: início inclusivo, fim exclusivo")
for _ruim, _rot in (({**_la, "itens": ["PAP-01-A8"]}, "itens do piloto antes de adaptar a página do kit"),
                    ({**_la, "janela": {"inicio": "2027-01-01T00:00:00Z", "fim": "2027-02-09T15:00:00Z"}}, "janela diferente da dos desvios"),
                    ({**_la, "estudos": ["TETO-01"]}, "estudo que não é de fidelidade gerado")):
    try:
        g.checar_cfg({**g.carregar_cfg(), "leituras_abertas": _ruim})
        checar(False, f"leituras abertas: recusa {_rot}")
    except SystemExit:
        checar(True, f"leituras abertas: recusa {_rot}")
# texto de fora no registro sai como texto (e só link https vira link)
_reg = Path(tempfile.mkdtemp()) / "divergencias.yaml"
_t = 'DIVERGENCE 1 <script>alert(1)</script> "x" & y'
_reg.write_text(yaml.safe_dump({"propostas": [{"id": "D-PAP-01-A8-001", "estudo": "PAP-01", "item": "A8", "leitor": "L-001 <b>",
                                               "link": "javascript:alert(1)", "texto": _t, "estado": "nao_investigada"}],
                                "grupos": []}, allow_unicode=True), encoding="utf-8")
_orig = g.dv.REGISTRO
g.dv.REGISTRO = _reg
try:
    _pg = g.pag_divergencias("pt", g.carregar_cfg())
finally:
    g.dv.REGISTRO = _orig
checar("<script>alert" not in _pg and "&lt;script&gt;" in _pg and "javascript:" not in _pg and "L-001 &lt;b&gt;" in _pg,
       "página de divergências: texto de fora escapado, link não https descartado")

print(f"\n{len(falhas)} falha(s).")
sys.exit(1 if falhas else 0)
