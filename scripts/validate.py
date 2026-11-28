#!/usr/bin/env python3
"""Valida as entradas do catálogo Faros e, com --catalogo, gera CATALOGO.md.

Uso:
    python scripts/validate.py              # só valida
    python scripts/validate.py --catalogo   # valida e reescreve CATALOGO.md

Sai com código 1 se houver qualquer erro.
"""
from __future__ import annotations

import datetime as dt
import json
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

RAIZ = Path(__file__).resolve().parent.parent
ENTRADAS = RAIZ / "entries"
SCHEMA = RAIZ / "schema" / "entry.schema.json"
CATALOGO = RAIZ / "CATALOGO.md"

LICENCAS_ARQUIVAVEIS = {"CC-BY-4.0", "CC0-1.0"}
NIVEIS = {"V0": 0, "V1": 1, "V2": 2, "V3": 3}


def normalizar(obj):
    """YAML transforma datas em objetos date; o schema espera texto ISO."""
    if isinstance(obj, dict):
        return {k: normalizar(v) for k, v in obj.items()}
    if isinstance(obj, list):
        return [normalizar(v) for v in obj]
    if isinstance(obj, (dt.date, dt.datetime)):
        return obj.isoformat()
    return obj


def carregar() -> dict[str, tuple[Path, dict]]:
    entradas = {}
    for caminho in sorted(ENTRADAS.glob("*.yaml")):
        with caminho.open(encoding="utf-8") as f:
            entradas[caminho.stem] = (caminho, normalizar(yaml.safe_load(f)))
    return entradas


def checar_entrada(nome: str, e: dict, todos_ids: set[str]) -> list[str]:
    erros = []
    if e.get("id") != nome:
        erros.append(f"id '{e.get('id')}' diferente do nome do arquivo '{nome}'")

    # ids internos únicos
    grupos = {
        "afirmacoes": [a["id"] for a in e["afirmacoes"]],
        "tentativas": [t["id"] for t in e["tentativas"]],
        "becos_sem_saida": [b["id"] for b in e["becos_sem_saida"]],
        "auditorias": [a["id"] for a in e["auditorias"]],
    }
    for grupo, ids in grupos.items():
        repetidos = {i for i in ids if ids.count(i) > 1}
        if repetidos:
            erros.append(f"ids repetidos em {grupo}: {sorted(repetidos)}")

    t_ids = set(grupos["tentativas"])
    au = {a["id"]: a for a in e["auditorias"]}

    # referências cruzadas
    for a in e["afirmacoes"]:
        if a.get("tentativa") and a["tentativa"] not in t_ids:
            erros.append(f"{a['id']}: tentativa {a['tentativa']} não existe")
        for ref in a.get("auditorias", []):
            if ref not in au:
                erros.append(f"{a['id']}: auditoria {ref} não existe")
        # nível acima de V0 exige auditoria no protocolo Faros
        if NIVEIS[a["nivel"]] > 0:
            validas = [r for r in a.get("auditorias", []) if r in au and au[r]["protocolo"] != "legado"]
            if not validas:
                erros.append(f"{a['id']}: nível {a['nivel']} exige auditoria no protocolo Faros (auditoria legada não conta)")
        if a["estado"] == "confirmada" and not a.get("auditorias"):
            erros.append(f"{a['id']}: afirmação confirmada sem auditoria")
    for b in e["becos_sem_saida"]:
        if b.get("tentativa") and b["tentativa"] not in t_ids:
            erros.append(f"{b['id']}: tentativa {b['tentativa']} não existe")
        if b.get("auditoria") and b["auditoria"] not in au:
            erros.append(f"{b['id']}: auditoria {b['auditoria']} não existe")

    # estado da pergunta
    if e["estado"] == "resolvida":
        ok = any(a["estado"] == "confirmada" and NIVEIS[a["nivel"]] >= 2 for a in e["afirmacoes"])
        if not ok:
            erros.append("estado 'resolvida' exige uma afirmação confirmada de nível V2 ou mais")

    # direitos autorais: só arquiva o que tem licença aberta
    for item in e.get("fontes", []) + e.get("dados", []):
        if item["hospedagem"] == "arquivado" and item.get("licenca") not in LICENCAS_ARQUIVAVEIS:
            erros.append(f"'{item.get('titulo') or item.get('nome')}' arquivado com licença {item.get('licenca')}; só CC-BY-4.0 ou CC0-1.0")

    # relacionadas
    for r in e.get("relacionadas", []):
        if r == nome:
            erros.append("a entrada aponta para si mesma em 'relacionadas'")
        elif r not in todos_ids:
            erros.append(f"relacionada {r} não existe no catálogo")
    return erros


def avisos_entrada(e: dict) -> list[str]:
    avisos = []
    becos_aud = {b.get("auditoria") for b in e["becos_sem_saida"]}
    for a in e["afirmacoes"]:
        if a["estado"] == "refutada" and not (set(a.get("auditorias", [])) & becos_aud):
            avisos.append(f"{a['id']}: afirmação refutada sem beco sem saída correspondente")
    for t in e["tentativas"]:
        if not t["artefatos"]["publicos"]:
            avisos.append(f"{t['id']}: artefatos não públicos (não dá para reproduzir)")
    return avisos


def gerar_catalogo(entradas: dict[str, tuple[Path, dict]]) -> str:
    linhas = [
        "# Catálogo Faros",
        "",
        "Gerado por `scripts/validate.py --catalogo`. Não edite à mão.",
        "",
        "| id | Pergunta | Estado | Afirmações (nível máximo) | Becos sem saída |",
        "| --- | --- | --- | --- | --- |",
    ]
    for nome, (_, e) in entradas.items():
        niveis = [a["nivel"] for a in e["afirmacoes"]]
        maximo = max(niveis, key=NIVEIS.get) if niveis else "—"
        titulo = e["titulo"].replace("|", "\\|")
        linhas.append(
            f"| [{nome}](entries/{nome}.yaml) | {titulo} | {e['estado']} | "
            f"{len(e['afirmacoes'])} ({maximo}) | {len(e['becos_sem_saida'])} |"
        )
    linhas.append("")
    return "\n".join(linhas)


def main() -> int:
    schema = json.loads(SCHEMA.read_text(encoding="utf-8"))
    validador = Draft202012Validator(schema, format_checker=FormatChecker())
    entradas = carregar()
    if not entradas:
        print("Nenhuma entrada encontrada em entries/.")
        return 1

    total_erros = 0
    todos_ids = set(entradas)
    for nome, (caminho, e) in entradas.items():
        erros = [
            f"schema: {'/'.join(map(str, err.absolute_path)) or '(raiz)'}: {err.message}"
            for err in sorted(validador.iter_errors(e), key=lambda x: list(x.absolute_path))
        ]
        if not erros:
            erros = checar_entrada(nome, e, todos_ids)
        rel = caminho.relative_to(RAIZ)
        if erros:
            total_erros += len(erros)
            for msg in erros:
                print(f"ERRO  {rel}: {msg}")
        else:
            for msg in avisos_entrada(e):
                print(f"aviso {rel}: {msg}")

    if total_erros:
        print(f"\n{total_erros} erro(s) em {len(entradas)} entrada(s).")
        return 1

    print(f"\nOK: {len(entradas)} entradas válidas.")
    if "--catalogo" in sys.argv:
        CATALOGO.write_text(gerar_catalogo(entradas), encoding="utf-8")
        print(f"CATALOGO.md atualizado.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
