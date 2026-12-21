#!/usr/bin/env python3
"""Registro de divergências das leituras abertas (PAP-01, desvio D8; LTS-01, desvio D5; 15/12/2026).

O registro fica em analises/LEITURAS-ABERTAS/divergencias.yaml. Este módulo:

- confere cada proposta pelas regras dos desvios, itens (3) e (5): texto preservado (SHA-256 do texto como enviado),
  dimensões separadas (estado, resultado, força, contestação), justificativa estruturada e revisão adversarial em
  duas etapas para toda conclusão, premissas interpretativas para "formalmente demonstrada", histórico permanente;
- recalcula "localizável" por comparação de texto contra o material do kit (espaços e quebras normalizados,
  símbolos preservados), para que qualquer pessoa refaça a elegibilidade (AMEACAS, ED04);
- monta os grupos da fila de modo mecânico (correção de 15/12/2026, auditoria única, rodada 1): cada proposta
  elegível é um grupo de uma, e só se juntam as do mesmo item que citam exatamente os mesmos trechos literais do
  original e do Lean (ou o mesmo trecho do original e, as duas, "sem correspondente formal"), depois da mesma
  normalização; se o registro trouxer `grupos`, eles têm de ser iguais aos recalculados;
- deriva o id de cada grupo do conteúdo (correção de 15/12/2026, auditoria única, rodada 2): SHA-256 do estudo, do item
  e dos trechos literais normalizados que definem o grupo, de modo que a ordem de chegada (a ordem do registro) não
  muda o id, e portanto não muda a posição do grupo na fila SHA-256(randomness + id); quem refizer obtém o mesmo id;
- confere as remoções de dados pessoais de um texto (marcas do tipo no lugar do que saiu, lista por tipo e local, e o
  SHA-256 do publicado), e recusa no registro proposta de entrega sem consentimento de publicação (dela fica só a linha
  do registro de recebimentos);
- confere os agrupamentos descritivos (publicados à parte, com justificativa; não mudam a fila).

O script confere só a presença literal dos trechos e de uma frase do que muda. Ele não julga se a frase explica a
mudança, se a falta de correspondente formal procede nem se a divergência é real: isso só acontece na investigação.

Nada aqui decide se um enunciado é fiel: não existe campo para isso (desvios, item (1)).

Uso: python scripts/divergencias.py            (confere o registro, se existir)
     python scripts/divergencias.py localizavel <estudo> <item> <trecho_original> [<trecho_lean>]
"""
from __future__ import annotations

import datetime as dt
import hashlib
import re
import sys
from pathlib import Path

import yaml

RAIZ = Path(__file__).resolve().parent.parent
REGISTRO = RAIZ / "analises" / "LEITURAS-ABERTAS" / "divergencias.yaml"

# Estudos em leituras abertas e o desvio que as instituiu (pré-registro de cada um)
ESTUDOS = {"PAP-01": "D8", "LTS-01": "D5"}
JANELA = ("2027-01-19T15:00:00Z", "2027-02-09T15:00:00Z")  # desvios, item (2): início inclusivo, fim exclusivo, UTC.
# Se as datas andarem por semanas inteiras (item (2)), muda aqui e no site/kits.yaml, num commit que cita o adiamento.

ESTADOS = ("nao_investigada", "em_investigacao", "concluida")
RESULTADOS = ("confirmada", "rejeitada", "inconclusiva")
FORCAS = ("argumentada", "formalmente_demonstrada")
MARCAS = ("colado_nao_visivel", "texto_diferente_do_kit", "busca_web_visivel", "viu_texto2_antes",
          "memoria_ou_projeto", "link_nao_abre", "fora_da_janela", "entrega_repetida",
          "plataforma_nao_identificada", "sem_consentimento_de_publicacao")
SEM_FORMAL = "sem correspondente formal"
# Remoções de dados pessoais (desvios, item (2)): tipo -> marca que fica no lugar do que saiu
REMOCOES = {"nome": "[nome removido]", "email": "[e-mail removido]", "telefone": "[telefone removido]",
            "terceiro": "[dado de terceiro removido]"}
JUSTIFICATIVA = ("afirmacao", "evidencias", "raciocinio", "premissas")
REVISAO = ("modelo", "provedor", "data", "instrucoes", "etapa1", "etapa2")
PROVEDORES_CLAUDE = {"anthropic", "claude"}


def normalizar(texto: str) -> str:
    """Espaços, tabulações e quebras de linha viram um espaço; nada mais muda (símbolos preservados)."""
    return re.sub(r"\s+", " ", str(texto or "")).strip()


def sha256_texto(texto: str) -> str:
    return hashlib.sha256(str(texto).encode("utf-8")).hexdigest()


def _posicao(estudo: str, item: str) -> int:
    m = re.fullmatch(r"A(\d+)", item or "")
    if not m:
        raise ValueError(f"item '{item}' fora do formato A<n>")
    return int(m.group(1))


def material(estudo: str, item: str, raiz: Path = RAIZ) -> tuple[list[str], list[str]]:
    """(textos do original, textos do Lean) do kit do item, como estão no repositório.

    PAP-01: o arquivo *-classical-statement.txt do kit e, para os itens longos (só referência no kit), a transcrição
    registrada no montagem.yaml (desvio D3 da PAP-01), que a auditoria cega do kit confere contra a obra.
    LTS-01: o trecho da OEIS em analises/LTS-01/oeis-trechos/ (desvios D1 e D1a). Lean: o *.lean.txt do kit."""
    pasta = raiz / "analises" / estudo / "kits" / f"{estudo}-{item}"
    lean = [p.read_text(encoding="utf-8") for p in sorted(pasta.glob("*.lean.txt"))]
    orig: list[str] = []
    if estudo == "PAP-01":
        orig += [p.read_text(encoding="utf-8") for p in sorted(pasta.glob("*-classical-statement.txt"))]
        pos = _posicao(estudo, item)
        linhas = (raiz / "analises/PAP-01/sorteio/sorteio.txt").read_text(encoding="utf-8").splitlines()
        decl = next((l.split("\t")[2] for l in linhas if l.split("\t")[0] == str(pos)), None)
        mont = yaml.safe_load((raiz / "analises/PAP-01/montagem.yaml").read_text(encoding="utf-8")) or {}
        enun = ((mont.get("itens") or {}).get(decl) or {}).get("enunciado_classico") if decl else None
        if enun:
            orig.append(str(enun))
    elif estudo == "LTS-01":
        ids = {m.group(0) for p in pasta.glob("*.lean.txt") for m in [re.search(r"oeis-a\d+", p.name)] if m}
        for i in sorted(ids):
            orig += [p.read_text(encoding="utf-8") for p in sorted((raiz / "analises/LTS-01/oeis-trechos").glob(f"{i}*.txt"))]
    else:
        raise ValueError(f"estudo '{estudo}' não está em leituras abertas")
    return orig, lean


def localizavel(prop: dict, orig: list[str], lean: list[str]) -> bool:
    """Critério público dos desvios, item (3): trecho literal do original (obrigatório) e, quando houver, trecho
    literal do Lean, ou a marca "sem correspondente formal"; mais uma frase do que muda."""
    to, tl = normalizar(prop.get("trecho_original")), normalizar(prop.get("trecho_lean"))
    if not to or not normalizar(prop.get("o_que_muda")):
        return False
    if not any(to in normalizar(t) for t in orig):
        return False
    if prop.get("sem_correspondente_formal"):
        return not tl
    return bool(tl) and any(tl in normalizar(t) for t in lean)


def chave_grupo(prop: dict) -> tuple:
    """Chave do agrupamento mecânico: mesmo estudo, mesmo item e os mesmos trechos literais (normalizados)."""
    lean = SEM_FORMAL if prop.get("sem_correspondente_formal") else normalizar(prop.get("trecho_lean"))
    return (prop.get("estudo"), prop.get("item"), normalizar(prop.get("trecho_original")), lean)


def id_grupo(chave: tuple) -> str:
    """Id do grupo derivado só do conteúdo que o define: G- + SHA-256 de estudo, item, trecho do original e trecho do
    Lean (ou "sem correspondente formal"), normalizados, separados por quebra de linha (que a normalização já tirou dos
    trechos, então a separação é inequívoca). A ordem de chegada não entra; quem refizer obtém o mesmo id."""
    return "G-" + sha256_texto("\n".join(str(c or "") for c in chave))


def grupos_da_fila(props: list[dict]) -> list[dict]:
    """Grupos da fila, com id derivado do conteúdo; grupos em ordem de id e propostas em ordem de id, para que o mesmo
    conjunto de propostas, em qualquer ordem de registro, dê exatamente a mesma lista."""
    por_chave: dict = {}
    for p in props:
        por_chave.setdefault(chave_grupo(p), []).append(p["id"])
    return sorted(({"id": id_grupo(k), "propostas": sorted(ids)} for k, ids in por_chave.items()),
                  key=lambda g: g["id"])


def ordem_da_fila(grupos: list[dict], randomness: str) -> list[dict]:
    """Fila dos desvios, item (4): cada grupo recebe SHA-256(randomness + id do grupo) e a fila é a ordem crescente.
    `randomness` é o campo da rodada do drand, em hexadecimal, como a API devolve."""
    return sorted(grupos, key=lambda g: sha256_texto(str(randomness) + g["id"]))


def _instante(x) -> str:
    return x.isoformat().replace("+00:00", "Z") if isinstance(x, dt.datetime) else str(x or "")


def dentro_da_janela(recebida_em) -> bool:
    s = _instante(recebida_em)
    return bool(s) and JANELA[0] <= s < JANELA[1]


def checar(dados: dict, raiz: Path = RAIZ) -> list[str]:
    erros: list[str] = []
    props = dados.get("propostas") or []
    grupos = dados.get("grupos") or []
    ids = [p.get("id") for p in props]
    if len(set(ids)) != len(ids):
        erros.append("ids de proposta repetidos")
    cache: dict = {}
    elegiveis: list[dict] = []
    for p in props:
        pid = p.get("id") or "?"
        e = lambda m: erros.append(f"{pid}: {m}")  # noqa: E731
        if p.get("estudo") not in ESTUDOS:
            e(f"estudo '{p.get('estudo')}' não está em leituras abertas")
            continue
        remocoes = p.get("remocoes") or []
        if not str(p.get("texto") or "").strip():
            e("texto como enviado vazio (a proposta é preservada como enviada)")
        elif not remocoes and p.get("sha256_texto") != sha256_texto(p["texto"]):
            e("sha256_texto não confere com o texto: o texto como enviado não pode mudar")
        elif remocoes:
            # Exceção (b) da rodada 2: dado pessoal removido. `sha256_texto` fica sendo o do texto como enviado (o mesmo
            # do recebimento); o texto publicado traz a marca do tipo no lugar de cada remoção, e tem o próprio SHA-256.
            if p.get("sha256_texto_publicado") != sha256_texto(p["texto"]):
                e("com remoções, sha256_texto_publicado tem de ser o SHA-256 do texto publicado")
            if not p.get("sha256_texto") or p.get("sha256_texto") == p.get("sha256_texto_publicado"):
                e("com remoções, sha256_texto é o do texto como enviado, diferente do publicado")
            for r in remocoes:
                tipo = (r or {}).get("tipo")
                if tipo not in REMOCOES:
                    e(f"remoção de tipo '{tipo}' fora da lista ({', '.join(REMOCOES)})")
                elif REMOCOES[tipo] not in str(p["texto"]):
                    e(f"remoção de tipo '{tipo}' sem a marca {REMOCOES[tipo]} no texto publicado")
                if not str((r or {}).get("local") or "").strip():
                    e("cada remoção diz o local (sem o conteúdo removido)")
        for m in p.get("marcas") or []:
            if m not in MARCAS:
                e(f"marca '{m}' fora da lista fixa")
        if "sem_consentimento_de_publicacao" in (p.get("marcas") or []):
            e("entrega sem consentimento de publicação não entra no registro de divergências (fica só a linha do "
              "registro de recebimentos)")
        if "link_nao_abre" in (p.get("marcas") or []) and not p.get("de_anexo"):
            # Correção da rodada 3: a evidência só vale se salva no recebimento. Uma entrega cujo link não abriu no
            # recebimento só tem proposta no registro se ela vier do PDF ou print entregue (de_anexo: true).
            e("entrega 'link_nao_abre' só tem proposta no registro se ela vier do PDF ou print entregue (de_anexo: true); "
              "sem anexo, fica só a linha do registro de recebimentos")
        if p.get("sem_correspondente_formal") and normalizar(p.get("trecho_lean")):
            e("'sem correspondente formal' e trecho do Lean ao mesmo tempo")
        chave = (p["estudo"], p.get("item"))
        if chave not in cache:
            try:
                cache[chave] = material(*chave, raiz=raiz)
            except (ValueError, OSError) as err:
                cache[chave] = None
                e(f"material do kit indisponível: {err}")
        loc = localizavel(p, *cache[chave]) if cache[chave] else False
        if p.get("localizavel") is not None and bool(p["localizavel"]) != loc:
            e(f"'localizavel: {p['localizavel']}' diferente do recalculado ({loc})")
        marcas = set(p.get("marcas") or [])
        eleg = (loc and dentro_da_janela(p.get("recebida_em")) and "fora_da_janela" not in marcas
                and "sem_consentimento_de_publicacao" not in marcas and not p.get("operada_pelo_autor"))
        if p.get("elegivel") is not None and bool(p["elegivel"]) != eleg:
            e(f"'elegivel: {p['elegivel']}' diferente do recalculado ({eleg})")
        if eleg:
            elegiveis.append(p)

        est, res, forca = p.get("estado"), p.get("resultado"), p.get("forca")
        if est not in ESTADOS:
            e(f"estado '{est}' inválido ({', '.join(ESTADOS)})")
        if est == "concluida":
            if res not in RESULTADOS:
                e(f"concluída exige resultado ({', '.join(RESULTADOS)})")
            j = p.get("justificativa") or {}
            if any(not str(j.get(c) or "").strip() for c in JUSTIFICATIVA):
                e("concluída exige justificativa estruturada: " + ", ".join(JUSTIFICATIVA))
            r = p.get("revisao_adversarial") or {}
            if any(not str(r.get(c) or "").strip() for c in REVISAO):
                e("concluída exige revisão adversarial em duas etapas publicada: " + ", ".join(REVISAO))
            elif str(r.get("provedor")).strip().lower() in PROVEDORES_CLAUDE:
                e("a revisão adversarial é de outro modelo, de família diferente de Claude")
            if r.get("mudou_entre_etapas") and not str(r.get("justificativa_mudanca") or "").strip():
                e("mudança entre as etapas da revisão adversarial sem justificativa")
        elif res is not None:
            e("resultado só existe quando o estado é 'concluida'")
        if forca is not None:
            if res not in ("confirmada", "rejeitada"):
                e("força só para resultado confirmada ou rejeitada")
            if forca not in FORCAS:
                e(f"força '{forca}' inválida ({', '.join(FORCAS)})")
        elif res in ("confirmada", "rejeitada"):
            e("confirmada ou rejeitada exige força (argumentada ou formalmente_demonstrada)")
        if forca == "formalmente_demonstrada":
            if not str(p.get("prova_formal") or "").strip():
                e("formalmente demonstrada exige 'prova_formal' (link reproduzível, com commit e versão)")
            if not str((p.get("justificativa") or {}).get("premissas") or "").strip():
                e("formalmente demonstrada exige as premissas interpretativas declaradas")
        for c in p.get("contestacoes") or []:
            if not str(c.get("link") or "").strip() or not str(c.get("data") or "").strip():
                e("cada contestação precisa de link e data")
        hist = p.get("historico") or []
        if not hist:
            e("histórico vazio (o histórico de estados nunca é apagado)")
        else:
            datas = [str(h.get("data")) for h in hist]
            if datas != sorted(datas):
                e("histórico fora de ordem")
            if hist[-1].get("estado") != est or hist[-1].get("resultado") != res:
                e("o último registro do histórico não é o estado atual")
    if grupos:
        calc = {g["id"]: sorted(g["propostas"]) for g in grupos_da_fila(elegiveis)}
        decl = {g.get("id"): sorted(g.get("propostas") or []) for g in grupos}
        if decl != calc:
            erros.append("grupos da fila diferentes do agrupamento mecânico recalculado (só se juntam propostas "
                         "elegíveis do mesmo item com exatamente os mesmos trechos, id derivado do conteúdo)")
    for g in dados.get("agrupamentos_descritivos") or []:
        gid = g.get("id") or "?"
        if not str(g.get("justificativa") or "").strip():
            erros.append(f"{gid}: agrupamento descritivo sem justificativa")
        for pid in g.get("propostas") or []:
            if pid not in ids:
                erros.append(f"{gid}: proposta {pid} não existe")
    return erros


def carregar(caminho: Path | None = None) -> dict | None:
    caminho = caminho or REGISTRO
    if not caminho.is_file():
        return None
    return yaml.safe_load(caminho.read_text(encoding="utf-8")) or {}


def main(argv: list[str]) -> int:
    if len(argv) >= 4 and argv[1] == "localizavel":
        orig, lean = material(argv[2], argv[3])
        prop = {"trecho_original": argv[4] if len(argv) > 4 else "", "o_que_muda": "-",
                "trecho_lean": argv[5] if len(argv) > 5 else "", "sem_correspondente_formal": len(argv) <= 5}
        print("localizável" if localizavel(prop, orig, lean) else "não localizável")
        return 0
    dados = carregar()
    if dados is None:
        print(f"Sem registro ({REGISTRO.relative_to(RAIZ)}): nada a conferir.")
        return 0
    erros = checar(dados)
    for m in erros:
        print(f"ERRO  divergencias: {m}")
    print(f"{len(erros)} erro(s)." if erros else f"OK: {len(dados.get('propostas') or [])} propostas.")
    return 1 if erros else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
