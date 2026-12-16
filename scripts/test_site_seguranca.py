#!/usr/bin/env python3
"""Testes de segurança do site e do AUDITORES.md (rodar: python scripts/test_site_seguranca.py).

Texto que vem de fora (nome do auditor, modelo declarado, campos dos YAML) tem de sair como
texto, nunca como HTML, script, link ou cabeçalho. Cada teste trabalha numa cópia do
repositório em pasta temporária; nada aqui altera os arquivos reais.
"""
from __future__ import annotations

import re
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(RAIZ / "scripts"))
import validate as v  # noqa: E402

ATAQUE = ('<script>alert(1)</script>"><img src=x onerror=alert(2)>[x](javascript:alert(3))\n# cabeçalho'
          "\" onmouseover=\"alert(4) &lt;b&gt; www.evil.example ana" + "@evil.example \u202evoto\u200b")
CRUS = ("<script>alert", "<img src=x", '"><img', '" onmouseover', "\u202e", "\u200b")
falhas: list[str] = []


def checar(cond: bool, msg: str) -> None:
    print(("ok    " if cond else "FALHA ") + msg)
    if not cond:
        falhas.append(msg)


def copia() -> Path:
    """Cópia do repositório com um .git/config falso contendo um 'token' (para os testes de vazamento)."""
    dest = Path(tempfile.mkdtemp()) / "r"
    shutil.copytree(RAIZ, dest, ignore=shutil.ignore_patterns(".git", "_site", "__pycache__"))
    (dest / ".git").mkdir()
    (dest / ".git" / "config").write_text("[http]\n  extraheader = AUTHORIZATION: basic TOKEN_FALSO\n")
    return dest


def rodar(pasta: Path, *args: str) -> subprocess.CompletedProcess:
    return subprocess.run([sys.executable, *args], cwd=pasta, capture_output=True, text=True)


def auditores_externos(d: dict) -> list[dict]:
    return [a for a in d["auditorias"]
            if a.get("operada_pelo_autor") is False and a.get("auditor") not in (None, "agente sem contexto")]


# 1. O validador recusa marcação nos campos de fora (nome do auditor e modelo).
for campo in ("auditor", "modelo"):
    r = copia()
    p = r / "entries" / "RAM-06.yaml"
    d = yaml.safe_load(p.read_text(encoding="utf-8"))
    alvo = auditores_externos(d)[0]
    if campo == "auditor":
        alvo["auditor"] = ATAQUE
    else:
        alvo["agente"]["modelo"] = ATAQUE
    p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
    res = rodar(r, "scripts/validate.py")
    checar(res.returncode == 1 and "campos de fora são texto puro" in res.stdout,
           f"validate.py recusa marcação em {campo}")

# 1b. Payloads de uma linha que passariam por uma lista de proibidos ingênua.
for ruim in ('Ana" onmouseover="x', "&lt;b&gt;", "www.evil.example", "ana" + "@evil.example", "javascript:alert(1)",
             "Ana\u202eatnoc", "Ana\u200bMaria", "Ana\u2028Maria", "a" + "\u0301" * 5, "\uff57\uff57\uff57.x", "\U0001d406\U0001d40f\U0001d413", "x" * 201, "- item", "Ana "):
    checar(v.problema_texto_externo(ruim) is not None, f"recusa {ruim[:30]!r}")

# 2. Nomes comuns continuam aceitos.
for nome in ("Clara", "Ana-Maria (amiga do autor)", "José da Silva Jr.", "GPT-6.2 Astra Pro", "D'Ávila",
             "Gemini (modo declarado: Neon - Alto)", "Gemini, rótulo na tela 'Neon', alto esforço", "Zoë Ñúñez"):
    checar(v.problema_texto_externo(nome) is None, f"aceita {nome!r}")

# 3. Mesmo que um valor malicioso passasse do validador, o AUDITORES.md o escapa.
md = v.gerar_auditores({"RAM-06": (None, {
    "afirmacoes": [{"id": "A1", "auditorias": ["AU1"]}],
    "auditorias": [{"id": "AU1", "auditor": ATAQUE, "operada_pelo_autor": False,
                    "agente": {"modelo": ATAQUE}, "veredito": "confirma",
                    "protocolo": "faros-v0.1"}],
})})
corpo_md = md.split("[AUDITAR.md](AUDITAR.md).", 1)[1]
linhas_md = [ln for ln in corpo_md.splitlines() if ln.strip()]
checar(len(linhas_md) == 2 and linhas_md[0].startswith("## ") and linhas_md[1].startswith("- "),
       "AUDITORES.md: o valor de fora fica numa linha só (cabeçalho e item)")
checar(not re.search(r"(?<!\\)[<\[&@(:]|(?<!\\)\]|www\.|[\u202e\u200b]", corpo_md),
       "AUDITORES.md escapa marcação, entidades, autolinks e caracteres invisíveis")

# 4. Gerador do site: valores maliciosos nos YAML (contornando o validador) saem escapados.
r = copia()
p = r / "entries" / "RAM-06.yaml"
d = yaml.safe_load(p.read_text(encoding="utf-8"))
for a in auditores_externos(d):
    a["auditor"] = ATAQUE
    a["agente"]["modelo"] = ATAQUE
d["titulo"] = ATAQUE
d["en"]["titulo"] = ATAQUE
p.write_text(yaml.safe_dump(d, allow_unicode=True, sort_keys=False), encoding="utf-8")
k = r / "site" / "kits.yaml"
cfg = yaml.safe_load(k.read_text(encoding="utf-8"))
for kit in cfg["kits"]:
    for f in ("tempo", "voto", "aviso", "requisito", "cego_extra"):
        if kit.get(f):
            kit[f] = {"pt": ATAQUE, "en": ATAQUE}
k.write_text(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
res = rodar(r, "scripts/gerar_site.py", str(r / "_site"))
checar(res.returncode == 0, "gerar_site.py roda com os valores maliciosos")
paginas = list((r / "_site").rglob("*.html"))
crus = [f"{h.relative_to(r)}: {x}" for h in paginas for x in CRUS if x in h.read_text(encoding="utf-8")]
checar(bool(paginas) and not crus, f"nenhuma marcação crua em {len(paginas)} páginas {crus[:3]}")
aud_html = (r / "_site" / "auditores" / "index.html").read_text(encoding="utf-8")
checar("&quot; onmouseover=&quot;alert(4)" in aud_html and "&amp;lt;b&amp;gt;" in aud_html,
       "aspas e entidades saem escapadas no HTML")
checar(all(h.read_text(encoding="utf-8").count("<script>") == 2 for h in paginas),
       "cada página tem só os 2 scripts do próprio site")

RAIZ_COPIA: list[Path] = [RAIZ]

# 5. kits.yaml não consegue publicar arquivo fora do repositório, oculto (.git) ou id estranho.
for rotulo, mudar in (
    ("arquivo .git/config", lambda c: c["kits"][0]["etapa1"]["arquivos"].append(".git/config")),
    ("arquivo com ..", lambda c: c["kits"][0]["etapa1"]["arquivos"].append("../segredo.txt")),
    ("caminho absoluto", lambda c: c["kits"][0]["etapa1"]["arquivos"].append("/etc/passwd")),
    ("link simbólico para .git/config", lambda c: (
        (RAIZ_COPIA[0] / "analises" / "notas.md").symlink_to("../.git/config"),
        c["kits"][0]["etapa1"]["arquivos"].append("analises/notas.md"))),
    ("Texto 1 por link simbólico", lambda c: (
        (RAIZ_COPIA[0] / "analises" / "t1.txt").symlink_to("../.git/config"),
        c["kits"][0]["etapa1"].update(texto={"arquivo": "analises/t1.txt"}))),
    ("id com quebra de linha no fim", lambda c: c["kits"][0].update(id="RAM-06-A4\n")),
    ("id com marcação", lambda c: c["kits"][0].update(id='X"><script>')),
    ("formulário fora do Google Forms", lambda c: c["formulario"].update(url_pt="javascript:alert(1)")),
):
    r = copia()
    RAIZ_COPIA[0] = r
    k = r / "site" / "kits.yaml"
    cfg = yaml.safe_load(k.read_text(encoding="utf-8"))
    mudar(cfg)
    k.write_text(yaml.safe_dump(cfg, allow_unicode=True, sort_keys=False), encoding="utf-8")
    res = rodar(r, "scripts/gerar_site.py", str(r / "_site"))
    vazou = any("TOKEN_FALSO" in f.read_text(errors="ignore") for f in (r / "_site").rglob("*") if f.is_file()) \
        if (r / "_site").exists() else False
    checar(res.returncode != 0 and "kits.yaml" in res.stderr and not vazou, f"recusa {rotulo}")

# 6. Nada de segredo ou dado de quem responde o formulário nos arquivos versionados.
#    (Os links dos formulários são públicos de propósito; a planilha de respostas não.)
SEGREDOS = re.compile(
    r"gh[pousr]_[A-Za-z0-9]{20,}|github_pat_[A-Za-z0-9_]{20,}|sk-ant-[A-Za-z0-9_-]{20,}|sk-[A-Za-z0-9]{32,}|AKIA[0-9A-Z]{16}"
    r"|AIza[0-9A-Za-z_-]{30,}|xox[abp]-|-----BEGIN [A-Z ]*PRIVATE KEY"
    r"|docs\.google\.com/spreadsheets|drive\.google\.com/(?:file|drive|open)"
    r"|[A-Za-z0-9._%+-]+@(?!users\.noreply\.github\.com|anthropic\.com)(?<!forms-receipts-noreply@)[A-Za-z0-9-]+\.[A-Za-z.]{2,}")
# Única exceção: o e-mail do próprio projeto, canal dos pedidos de remoção de dados pessoais das leituras abertas
# (PAP-01 D8 / LTS-01 D5, item (2); auditoria única, rodada 2). Não é dado de quem responde o formulário.
EMAIL_DO_PROJETO = "farosscience@gmail.com"
rastreados = [x for x in subprocess.run(["git", "ls-files", "-z"], cwd=RAIZ, capture_output=True,
                                        text=True).stdout.split("\0") if x]
achados = []
for rel in rastreados:
    try:
        texto = (RAIZ / rel).read_text(encoding="utf-8")
    except (UnicodeDecodeError, FileNotFoundError, IsADirectoryError):
        continue
    achados += [f"{rel}: {m.group(0)[:40]}" for m in SEGREDOS.finditer(texto) if m.group(0) != EMAIL_DO_PROJETO]
checar(bool(rastreados) and not achados, f"nenhum token, chave, planilha ou e-mail pessoal em {len(rastreados)} arquivos {achados[:5]}")

print(f"\n{len(falhas)} falha(s).")
sys.exit(1 if falhas else 0)
