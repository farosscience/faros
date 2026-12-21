#!/usr/bin/env python3
"""Gera o site estático do Faros (porta de entrada para auditar) em _site/.

Fonte da verdade: entries/*.yaml (progresso, quem auditou) e os arquivos dos kits.
O que não está nos YAML (arquivos de cada etapa, tempo estimado) fica em site/kits.yaml.
Os créditos usam as mesmas funções que geram AUDITORES.md (scripts/validate.py).

Uso: python scripts/gerar_site.py [pasta_de_saida]
"""
from __future__ import annotations

import hashlib
import html
import json
import re
import shutil
import unicodedata
import sys
import zipfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as v  # noqa: E402
import divergencias as dv  # noqa: E402

RAIZ = v.RAIZ
REPO = "https://github.com/farosscience/faros"
QUORUM = 3
FAMILIA = {"OpenAI": "ChatGPT", "Google": "Gemini", "Anthropic": "Claude"}


def E(texto) -> str:
    """Escapa para HTML (inclusive aspas) e tira caracteres de controle, formato e direção."""
    t = "".join(c for c in str(texto) if c in "\n\t" or unicodedata.category(c)[0] != "C")
    return html.escape(t, quote=True)


ID_KIT = re.compile(r"[A-Z]{3,4}-[0-9]{2,4}-A[1-9][0-9]*")
NOME_ARQUIVO = re.compile(r"[A-Za-z0-9][A-Za-z0-9._-]*")
FORM_OK = "https://docs.google.com/forms/"


def caminho_seguro(rel: str, onde: str) -> Path:
    """Arquivo do repositório que pode ir para o site público.

    Recusa caminho absoluto, '..', pastas ocultas (.git, .github) e nomes com caracteres fora
    de [A-Za-z0-9._-]: um erro no kits.yaml não pode publicar a configuração do git (que no
    Actions guarda o token) nem gerar um nome de arquivo que quebre o HTML.
    """
    partes = Path(rel).parts
    if (not rel or Path(rel).is_absolute() or any(x in ("..", "") or x.startswith(".") for x in partes)
            or not NOME_ARQUIVO.fullmatch(Path(rel).name)):
        raise SystemExit(f"kits.yaml: caminho recusado em {onde}: {rel!r}")
    bruto = RAIZ / rel
    if any(q.is_symlink() for q in (bruto, *bruto.parents) if q != RAIZ and RAIZ in q.parents):
        raise SystemExit(f"kits.yaml: link simbólico recusado em {onde}: {rel!r}")
    p = bruto.resolve()
    raiz = RAIZ.resolve()
    if (raiz not in p.parents or not p.is_file()
            or any(x.startswith(".") for x in p.relative_to(raiz).parts)):
        raise SystemExit(f"kits.yaml: arquivo fora do repositório, oculto ou inexistente em {onde}: {rel!r}")
    return p


# Estudos de leitura de fidelidade com kits gerados a partir de um sorteio (desde 09/12/2026: LTS-01; PAP-01).
ESTUDOS_GERADOS = {
    "LTS-01": {"yaml": "site/kits-lts01.yaml", "kits": "analises/LTS-01/kits", "aud": "analises/LTS-01/kits-auditoria",
               "id": re.compile(r"LTS-01-A[1-9][0-9]*"), "cfg": "lts01", "pre": "lts"},
    "PAP-01": {"yaml": "site/kits-pap01.yaml", "kits": "analises/PAP-01/kits", "aud": "analises/PAP-01/kits-auditoria",
               "id": re.compile(r"PAP-01-A[1-9][0-9]*"), "cfg": "pap01", "pre": "pap"},
}


def fidelidade_kit(k: dict) -> bool:
    return k.get("entrada") in ESTUDOS_GERADOS


def auditoria_kit_ok(k: dict) -> bool:
    """Kit gerado (LTS-01, PAP-01) com "Começar" só se: todos os arquivos dele estão em <kits>/<id>/ e batem com o
    SHA256SUMS da pasta (recalculado aqui); o CARTAO.json da pasta (que está no código) é igual ao kit inteiro no
    YAML gerado, menos sem_kit (subtítulo, requisito, tempo, voto, cego_extra, arquivos…; desde 09/12/2026, noite); e exatamente uma
    seção '## <id>' nos relatórios de <kits-auditoria>/ traz o código do kit (SHA-256 do SHA256SUMS), cita cada id
    de SUBSTITUICOES.txt e tem uma única linha de veredito, exatamente 'VEREDITO: aprovado'."""
    kid = k["id"]
    est = ESTUDOS_GERADOS[k["entrada"]]
    pasta = RAIZ / est["kits"] / kid
    base = f"{est['kits']}/{kid}/"
    usados = [k["roteiro"].split("#")[0], k["etapa1"]["texto"].get("arquivo", ""), k["etapa2"]["texto"].get("arquivo", ""),
              (k.get("etapa1b") or {}).get("texto", {}).get("arquivo", ""), *k["etapa1"]["arquivos"], *k["etapa2"]["arquivos"]]
    en = k.get("en") or {}  # versão em inglês: os arquivos dela também têm de estar no kit auditado
    usados += [str(en.get("roteiro") or "").split("#")[0], *(en.get("etapa1") or {}).get("arquivos", []),
               *(en.get("etapa2") or {}).get("arquivos", [])]
    usados += [(en.get(e) or {}).get("texto", {}).get("arquivo", "") for e in ("etapa1", "etapa1b", "etapa2")]
    somas = pasta / "SHA256SUMS"
    if not somas.is_file() or any(not u.startswith(base) or "/" in u[len(base):] for u in usados if u):
        return False
    esperado = "".join(f"{hashlib.sha256(p.read_bytes()).hexdigest()}  {p.name}\n"
                       for p in sorted(pasta.iterdir()) if p.is_file() and p.name != "SHA256SUMS")
    if somas.read_text(encoding="utf-8") != esperado or any(Path(u).name not in esperado for u in usados if u):
        return False
    cartao = pasta / "CARTAO.json"
    if not cartao.is_file() or json.loads(cartao.read_text(encoding="utf-8")) != {c: x for c, x in k.items() if c != "sem_kit"}:
        return False
    codigo = hashlib.sha256(somas.read_bytes()).hexdigest()
    subs = [l.split("\t")[0] for l in (pasta / "SUBSTITUICOES.txt").read_text(encoding="utf-8").splitlines() if l] \
        if (pasta / "SUBSTITUICOES.txt").is_file() else []
    secoes = []
    for rel in sorted((RAIZ / est["aud"]).glob("*.md")):
        secoes += re.findall(rf"^## {re.escape(kid)}[ \t]*$(.*?)(?=^## |\Z)", rel.read_text(encoding="utf-8"), re.M | re.S)
    if len(secoes) != 1:
        return False
    sec = secoes[0]
    vered = [l.strip() for l in sec.splitlines() if re.match(r"[\W_]*(vered|verdict)", l.strip(), re.I)]  # mesma regra da porta (13/12/2026)
    cita = lambda i: re.search(rf"(?<![A-Za-z0-9_.-]){re.escape(i)}(?![A-Za-z0-9_])", sec) is not None
    return codigo in sec and vered == ["VEREDITO: aprovado"] and all(cita(i) for i in subs)


auditoria_lts01_ok = auditoria_kit_ok  # nome antigo


# Leituras abertas (PAP-01, desvio D8; LTS-01, desvio D5; 15/12/2026): sem voto, quórum, placar nem contagem por item.
# Um kit desses estudos só abre se estiver na lista do piloto (leituras_abertas.itens, escolhida pela regra do item (7)),
# se o Texto 1 for o novo (pede divergências localizáveis e termina em END OF READING / FIM DA LEITURA, sem linha de
# veredito) e se a janela estiver aberta. Fora disso o kit aparece "em preparação", sem botão.
FIM_LEITURA = ("END OF READING", "FIM DA LEITURA")


def leituras_abertas(cfg: dict) -> dict:
    return cfg.get("leituras_abertas") or {}


def em_leitura_aberta(k: dict, cfg: dict) -> bool:
    return k.get("entrada") in (leituras_abertas(cfg).get("estudos") or [])


def texto1_novo(k: dict) -> bool:
    try:
        t = ler_texto(k["etapa1"]["texto"])
    except (KeyError, SystemExit, OSError):
        return False
    linhas = [l.strip() for l in t.splitlines()]
    return (any(l in FIM_LEITURA for l in linhas)
            and not any(l.startswith(("VERDICT:", "VEREDITO:", "VERDICT ", "VEREDITO ")) for l in linhas))


def janela_aberta(cfg: dict, agora: str | None = None) -> bool:
    j = leituras_abertas(cfg).get("janela") or {}
    import datetime as _dt
    agora = agora or _dt.datetime.now(_dt.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    return bool(j.get("inicio") and j.get("fim")) and str(j["inicio"]) <= agora < str(j["fim"])


def kit_la_abre(k: dict, cfg: dict, agora: str | None = None) -> bool:
    return (k["id"] in (leituras_abertas(cfg).get("itens") or []) and texto1_novo(k) and janela_aberta(cfg, agora))


def checar_cfg(cfg: dict) -> None:
    """Confere o kits.yaml antes de gerar qualquer página."""
    ids = [str(k.get("id", "")) for k in cfg["kits"]]
    la = leituras_abertas(cfg)
    if la:
        if set(la.get("estudos") or []) - set(ESTUDOS_GERADOS):
            raise SystemExit("kits.yaml: leituras_abertas.estudos só aceita estudos de fidelidade gerados")
        if (la.get("janela") or {}) != {"inicio": dv.JANELA[0], "fim": dv.JANELA[1]}:
            raise SystemExit("kits.yaml: leituras_abertas.janela tem de ser a dos desvios (scripts/divergencias.py, JANELA)")
        if la.get("itens"):
            # 15/12/2026: a página do kit (pag_kit) ainda fala em voto e cegueira de voto; até ser adaptada e
            # auditada, nenhum item do piloto pode abrir. Trava explícita, para não abrir por engano.
            raise SystemExit("kits.yaml: leituras_abertas.itens tem de ficar vazio até a página do kit ser adaptada")
    if len(ids) != len(set(ids)):
        raise SystemExit("kits.yaml: id de kit repetido")
    for lang in ("pt", "en"):
        url = (cfg.get("formulario") or {}).get(f"url_{lang}") or ""
        if url and not url.startswith(FORM_OK):
            raise SystemExit(f"kits.yaml: url_{lang} precisa começar com {FORM_OK}")
    for k in cfg["kits"]:
        if not ID_KIT.fullmatch(str(k.get("id", ""))):
            raise SystemExit(f"kits.yaml: id de kit inválido: {k.get('id')!r}")
        if k.get("sem_kit"):
            continue
        fp = k.get("fonte_pdf")
        if fp is not None and (not isinstance(fp, dict) or set(fp) != {"link", "onde", "falta"}
                               or not str(fp["link"]).startswith("https://") or not str(fp["onde"]).strip()
                               or not k.get("colar_tudo")):
            raise SystemExit(f"{k['id']}: fonte_pdf = {{link https, onde, falta}} e só em kit com colar_tudo")
        if fidelidade_kit(k) and not auditoria_kit_ok(k):
            raise SystemExit(f"{k['id']}: kit da {k['entrada']} sem auditoria cega aprovada do conteúdo atual (kits-auditoria/)")
        for etapa in ("etapa1", "etapa2"):
            for a in k[etapa]["arquivos"]:
                caminho_seguro(a, f"{k['id']}/{etapa}")
            if "arquivo" in k[etapa]["texto"]:
                caminho_seguro(k[etapa]["texto"]["arquivo"], f"{k['id']}/{etapa}/texto")
        if k.get("etapa1b"):
            caminho_seguro(k["etapa1b"]["texto"]["arquivo"], f"{k['id']}/etapa1b/texto")
        caminho_seguro(k["roteiro"].split("#")[0], f"{k['id']}/roteiro")
        if k.get("en"):
            en = k["en"]
            for etapa in ("etapa1", "etapa2"):
                for a in en[etapa]["arquivos"]:
                    caminho_seguro(a, f"{k['id']}/en/{etapa}")
                caminho_seguro(en[etapa]["texto"]["arquivo"], f"{k['id']}/en/{etapa}/texto")
            if en.get("etapa1b"):
                caminho_seguro(en["etapa1b"]["texto"]["arquivo"], f"{k['id']}/en/etapa1b/texto")
            if bool(en.get("etapa1b")) != bool(k.get("etapa1b")):
                raise SystemExit(f"kits.yaml: {k['id']}: a versão en precisa ter as mesmas etapas da pt")
            caminho_seguro(en["roteiro"], f"{k['id']}/en/roteiro")


def carregar_entradas() -> dict:
    out = {}
    for p in sorted(v.ENTRADAS.glob("*.yaml")):
        out[p.stem] = v.normalizar(yaml.load(p.read_text(encoding="utf-8"), Loader=v.LoaderSemDuplicatas))
    return out


def bloco_auditar(secao: str, n: int) -> str:
    """n-ésimo bloco ```text da seção do AUDITAR.md (o texto continua vivendo lá)."""
    md = (RAIZ / "AUDITAR.md").read_text(encoding="utf-8")
    ini = md.index(secao)
    fim = md.find("\n## ", ini + len(secao))
    trecho = md[ini: fim if fim != -1 else len(md)]
    blocos = re.findall(r"```text\n(.*?)```", trecho, re.S)
    return blocos[n - 1].rstrip("\n")


def ler_texto(spec: dict) -> str:
    if "arquivo" in spec:
        return (RAIZ / spec["arquivo"]).read_text(encoding="utf-8").rstrip("\n")
    return bloco_auditar(spec["auditar_md"], spec["bloco"])


PERGUNTAS_FINAIS = RAIZ / "site" / "perguntas-finais.txt"
PERGUNTAS_FINAIS_EN = RAIZ / "site" / "perguntas-finais.en.txt"
AVISO_COLADO = ("Os arquivos que o texto abaixo chama de anexos não vão anexados: o conteúdo de cada um está colado "
                "no fim desta mensagem, entre as linhas \"===== INÍCIO DO ARQUIVO nome =====\" e "
                "\"===== FIM DO ARQUIVO nome =====\". Onde o texto diz \"anexei\", leia \"colei abaixo\", e trate "
                "cada trecho como o arquivo de mesmo nome.")


AVISO_COLADO_EN = ("The files that the text below calls attachments are not attached: the content of each one is pasted "
                   "at the end of this message, between the lines \"===== START OF FILE name =====\" and "
                   "\"===== END OF FILE name =====\". Where the text says \"I have attached\", read \"I pasted below\", and "
                   "treat each excerpt as the file of the same name.")
AVISO_PDF = ("Exceção: o PDF da obra que o texto pede vai anexado de verdade a esta mensagem (é o único anexo); "
             "se ele não estiver anexado ou não puder ser lido, siga o que o texto manda para esse caso.")
AVISO_PDF_EN = ("Exception: the PDF of the work that the text asks for is really attached to this message (it is the only "
                "attachment); if it is not attached or cannot be read, do what the text says for that case.")
MARCAS = {"pt": ("===== INÍCIO DO ARQUIVO {n} =====", "===== FIM DO ARQUIVO {n} =====",
                 "===== FIM DO TEXTO COLADO (código de fim: {f}) ====="),
          "en": ("===== START OF FILE {n} =====", "===== END OF FILE {n} =====",
                 "===== END OF PASTED TEXT (end code: {f}) =====")}


def tem_en(k: dict) -> bool:
    """Kit com versão em inglês conferida (PROTOCOLO, "Traduções dos textos de um kit")."""
    return bool(k.get("en"))


def kl(k: dict, lang: str) -> dict:
    """O kit na língua pedida: em inglês, etapa1/etapa1b/etapa2/roteiro vêm do bloco en do kits.yaml, se houver.
    Sem versão em inglês, vale a portuguesa (a página avisa)."""
    if lang == "en" and tem_en(k):
        return {**k, **{c: k["en"][c] for c in ("etapa1", "etapa1b", "etapa2", "roteiro") if c in k["en"]}}
    return k


def texto_ultimo(k: dict, lang: str = "pt") -> str:
    """Texto da última etapa (a 2) com as perguntas de declaração no fim, depois do formato de resposta."""
    kk = kl(k, lang)
    pf = PERGUNTAS_FINAIS_EN if (lang == "en" and tem_en(k)) else PERGUNTAS_FINAIS
    return ler_texto(kk["etapa2"]["texto"]) + pontos_refuta(k, lang) + "\n\n" + pf.read_text(encoding="utf-8").rstrip("\n")


def pontos_refuta(k: dict, lang: str) -> str:
    """Estudos gerados: os pontos de um refuta válido (pré-registro, seção 8) vão só no texto da etapa 2, a partir de
    analises/<estudo>/pontos-refuta/<kit>.txt, que o gerador escreve e que fica FORA do código de auditoria do kit:
    acrescentá-los não pode fechar o kit no meio das leituras, o que revelaria o refuta (09/12/2026, noite)."""
    if not fidelidade_kit(k):
        return ""
    p = RAIZ / "analises" / k["entrada"] / "pontos-refuta" / f"{k['id']}.txt"
    if not p.is_file():
        return ""
    cab = ("Points raised by an earlier reading of this item (after a valid refutation): say whether each one holds, and why. "
           "Your step-1 verdict does not change.") if (lang == "en" or k["entrada"] == "PAP-01") else \
          "Pontos apontados por uma leitura anterior deste item (depois de um refuta válido): diga se cada um procede, e por quê. O seu veredito da etapa 1 não muda."
    return "\n\n" + cab + "\n" + p.read_text(encoding="utf-8").strip()


def _arquivos_etapa1(k: dict) -> list[tuple[str, str]]:
    out = []
    for a in k["etapa1"]["arquivos"]:
        conteudo = caminho_seguro(a, f"{k['id']}/etapa1").read_text(encoding="utf-8").rstrip("\n")
        if any(m in conteudo for m in ("===== FIM DO ARQUIVO", "===== FIM DO TEXTO COLADO", "===== END OF FILE",
                                         "===== END OF PASTED TEXT")):
            raise SystemExit(f"{a}: contém a marca de fim de arquivo")
        out.append((Path(a).name, conteudo))
    return out


def recibo(k: dict, lang: str = "pt") -> dict:
    """Recibo do 'Copiar tudo' (desde 09/12/2026). Tudo sai do conteúdo do kit, então qualquer pessoa recalcula
    a partir do commit: código = SHA-256 do Texto 1 e dos arquivos colados (com os nomes), 8 primeiros dígitos
    hex no código do kit e os 6 seguintes no código de fim; 3 pares (âncora, linha não vazia seguinte) do arquivo
    .lean (ou do maior), sem comentários, únicos no colado, a ~25%, 55% e 85% do arquivo.
    Versão em inglês (desde 09/12/2026): mesma conta sobre o Texto 1 e os arquivos em inglês, código FAROS-<kit>-EN-."""
    en = lang == "en" and tem_en(k)
    k = kl(k, lang)
    texto1 = ler_texto(k["etapa1"]["texto"])
    arqs = _arquivos_etapa1(k)
    h = hashlib.sha256(texto1.encode("utf-8"))
    for nome, conteudo in arqs:
        h.update(b"\0" + nome.encode("utf-8") + b"\0" + conteudo.encode("utf-8"))
    hx = h.hexdigest()
    alvo = next((a for a in arqs if ".lean" in a[0]), max(arqs, key=lambda a: len(a[1])))
    linhas = alvo[1].split("\n")
    # Âncora: linha única no texto colado inteiro, com >= 30 caracteres; pede-se a linha não vazia seguinte
    # (também única), que a IA acha sem contar linhas. Âncoras a ~25%, 55% e 85% do arquivo.
    todo = texto1 + "\n" + "\n".join(c for _, c in arqs)
    def unica(l):
        st = l.strip()
        if st.startswith(("--", "/-", "-/", "*", "#", "theorem ", "lemma ", "def ", "noncomputable def ")) \
                or "-/" in st or "/-" in st:
            return False  # sem comentários, #print e cabeçalhos: o recibo não deve destacar enunciados nem frases do autor
        return len(st) >= 30 and sum(x.strip() == l.strip() for x in todo.split("\n")) == 1
    pares = []
    for i, l in enumerate(linhas):
        j = next((j for j in range(i + 1, len(linhas)) if linhas[j].strip()), None)
        if j is not None and unica(l) and unica(linhas[j]):
            pares.append((i, j))
    escolha = []
    for f in (0.25, 0.55, 0.85):
        if not pares:
            break  # arquivo curto sem linha-âncora (enunciados da LTS-01): o recibo fica com os códigos e as linhas
        p = pares[int(f * (len(pares) - 1))]
        if p not in escolha:
            escolha.append(p)
    return {"codigo": f"FAROS-{k['id']}-{'EN-' if en else ''}{hx[:8]}", "fim": hx[8:14], "en": en, "arquivo": alvo[0], "n_linhas": len(linhas),
            "pares": [(i + 1, linhas[i], j + 1, linhas[j]) for i, j in escolha]}


def aviso_recibo(r: dict) -> str:
    if r.get("en"):
        ancoras = "\n".join(f"- after: {a.strip()}" for _, a, _, _ in r["pares"])
        return ("Before anything else, start your answer with the block below, filled in with what you received. "
                "It lets whoever checks the submission know that the text arrived whole, because in some assistants "
                "the pasted text does not appear in the shared chat. Do not interpret anything here; just copy and count.\n"
                f"RECEIPT: kit code = (repeat: {r['codigo']}); end code = (repeat the code that appears in the "
                f"last line of this message); lines of the file {r['arquivo']} = (how many lines there are between its "
                "start and end marks, if you can count them)"
                + (("; following = (in the file "
                    f"{r['arquivo']}, find each line below and copy, exactly, the first non-empty line that comes right after "
                    "it, one per line, in the same order)\n" + ancoras) if r["pares"] else "") + "\n"
                "After the RECEIPT block, follow the text below normally, in the answer format it asks for.")
    ancoras = "\n".join(f"- depois de: {a.strip()}" for _, a, _, _ in r["pares"])
    seg = ("; seguintes = (no arquivo "
           f"{r['arquivo']}, ache cada linha abaixo e copie, exata, a primeira linha não vazia que vem logo depois "
           "dela, uma por linha, na mesma ordem)\n" + ancoras) if r["pares"] else ""
    return ("Antes de qualquer outra coisa, comece a sua resposta com o bloco abaixo, preenchido com o que você recebeu. "
            "Ele serve para quem confere a entrega saber que o texto chegou inteiro, porque em alguns assistentes "
            "o texto colado não aparece na conversa compartilhada. Não interprete nada aqui; só copie e conte.\n"
            f"RECIBO: código do kit = (repita: {r['codigo']}); código de fim = (repita o código que aparece na "
            f"última linha desta mensagem); linhas do arquivo {r['arquivo']} = (quantas linhas há entre as marcas de "
            f"início e de fim dele, se conseguir contar){seg}\n"
            "Depois do bloco RECIBO, siga o texto abaixo normalmente, no formato de resposta que ele pede.")


def texto_tudo(k: dict, lang: str = "pt") -> str:
    """'Copiar tudo': aviso (com o pedido de recibo) + Texto 1 sem mudança + os arquivos da etapa 1 colados +
    linha final com o código de fim. Nada da etapa 1b ou 2. Em inglês, só com a versão conferida do kit."""
    r = recibo(k, lang)
    li = "en" if r["en"] else "pt"
    ini, fim, fim_tudo = MARCAS[li]
    kk = kl(k, lang)
    aviso = AVISO_COLADO_EN if r["en"] else AVISO_COLADO
    if k.get("fonte_pdf"):  # 13/12/2026: o PDF da obra é o único anexo de verdade
        aviso += " " + (AVISO_PDF_EN if r["en"] else AVISO_PDF)
    partes = [aviso + "\n\n" + aviso_recibo(r), ler_texto(kk["etapa1"]["texto"])]
    for nome, conteudo in _arquivos_etapa1(kk):
        partes.append(f"{ini.format(n=nome)}\n{conteudo}\n{fim.format(n=nome)}")
    partes.append(fim_tudo.format(f=r["fim"]))
    return "\n\n".join(partes)


def externas(e: dict) -> list[dict]:
    return [a for a in e["auditorias"] if a.get("operada_pelo_autor") is False and v.nome_auditor(a)]


# ---------------------------------------------------------------- textos fixos

T = {
    "pt": {
        "lang": "pt-BR", "outro": "en", "outro_nome": "English",
        "tema": "Tema", "tema_r": "◐ Tema auto|☀ Claro|☾ Escuro",
        "titulo": "Faros: conferir resultados com a sua IA",
        "sobre": [
            "O Faros é um catálogo aberto de perguntas científicas, cada uma com um critério, escrito antes, do que contaria como resposta.",
            "Para cada afirmação ficam registrados a evidência, o que já foi tentado e falhou, e quem conferiu.",
            "Uma afirmação só sobe de nível quando pessoas de fora refazem ou conferem o trabalho com o próprio assistente de IA (ChatGPT, Gemini ou Claude), sem ver o resultado antes. No piloto, os auditores até agora foram pessoas convidadas que conhecem o autor; qualquer pessoa pode auditar.",
        ],
        "voce_faz": "O que você faz: baixa alguns arquivos, cola dois textos prontos numa conversa nova do seu assistente, ele refaz o trabalho, e você manda o link da conversa. Não precisa saber programar.",
        "mov": "Em andamento: {a} perguntas com auditoria aberta agora, à espera de votos; {v} votos cegos válidos registrados até hoje, em {p} perguntas",
        "mov_data": "o mais recente em {d}",
        "mov_fora": "{n} desses votos em afirmações sem kit aberto agora",
        "mov_nenhuma": ". Uma pergunta só passa a resolvida quando o critério escrito antes é cumprido por inteiro; até hoje, nenhuma chegou lá.",
        "mov_res": ". Perguntas resolvidas até hoje: {n}.",
        "acao": "A auditoria com mais votos até agora",
        "votos": "{n} de {q} votos cegos",
        "falta": "Falta {k} voto cego para completar {q}. Três votos iguais decidem; se houver divergência, são precisos mais 2 auditores.",
        "faltam": "Faltam {k} votos cegos para completar {q}. Três votos iguais decidem; se houver divergência, são precisos mais 2 auditores.",
        "tempo": "Tempo estimado",
        "precisa_py": "Precisa de um assistente que execute código Python (ChatGPT, Claude ou Gemini; os limites de cada um variam).",
        "precisa_ler": "Não precisa programar nem executar código: o assistente só lê.",
        "familia": "Os votos que já contam usaram {fams}. Modelos parecidos tendem a errar juntos, por isso um voto com {outras} é o mais útil. Qualquer um dos três vale.",
        "familia_nenhuma": "Ainda não há voto que conte. Qualquer um dos três assistentes vale.",
        "comecar": "Abrir",
        "outras": "Outras auditorias abertas",
        "leve": "Opção leve: sem rodar código",
        "precisa": "Do que precisa",
        "sem_kit": "Kit ainda não pronto.",
        "auditores": "Quem já auditou",
        "como_funciona": "Como funciona, em detalhe",
        "spoiler": "(O repositório mostra resultados e vereditos: se for auditar, abra só depois de terminar.)",
        "fonte": "O repositório no GitHub é a fonte da verdade; esta página é gerada a partir dele a cada mudança.",
        "voltar": "Início",
        "passo1": "Baixe os arquivos",
        "passo1_txt": "Baixe cada arquivo abaixo (ou todos de uma vez, em .zip). Não abra nada do repositório.",
        "baixar_tudo": "Baixar tudo da etapa 1 (.zip)",
        "baixar_tudo2": "Baixar tudo da etapa 2 (.zip)",
        "zip": "Se baixar o .zip, descompacte antes de anexar.",
        "passo2": "Copie o Texto 1 e cole numa conversa nova",
        "passo2_txt": "Abra uma conversa nova, anexe os arquivos que você baixou, cole o Texto 1 e envie. Espere a resposta inteira. Se o assistente parar no meio, mande só \"continue\".",
        "copiar": "Copiar o Texto 1", "copiar2": "Copiar o Texto 2", "copiado": "Copiado",
        "mostrar": "Mostrar o texto",
        "passo3": "Etapa 2: depois, copie o Texto 2",
        "passo3_trava": "Só abra esta etapa depois que a resposta da etapa 1 estiver completa: aqui aparece o resultado do autor.",
        "liberar": "A etapa 1 terminou: mostrar a etapa 2",
        "confirma": "A resposta da etapa 1 já está completa? Depois disso você verá o resultado do autor.",
        "passo3_txt": "Na mesma conversa, anexe os arquivos desta etapa (se houver), cole o Texto 2 e envie.",
        "passo3_txt_sem": "Na mesma conversa, cole o Texto 2 e envie.",
        "passo4": "Entregue",
        "passo4_txt": "Use o botão de compartilhar da conversa e copie o link. Depois preencha o formulário curto (não precisa de conta no GitHub).",
        "form": "Abrir o formulário de entrega",
        "form_so_pt": "",
        "form_prov": "O formulário sem conta está sendo configurado. Enquanto isso, a entrega é por uma issue no GitHub (precisa de conta): cole o link da conversa compartilhada (sem link que abra, a entrega não conta) e diga o modelo e o modo que aparecem na tela, se rodou na sua própria conta numa conversa nova, se já tinha conversado sobre o Faros com o assistente (e, se sim, se a memória e o histórico de chats estavam desligados), se conhece o autor e como quer ser creditado (nome, apelido ou anônimo).",
        "issue": "Abrir uma issue",
        "regras": "Para o voto contar como cego",
        "r_conta": "Use a sua própria conta do assistente, numa conversa nova. Se esta conta já conversou com este assistente sobre o Faros (vale qualquer auditoria anterior do Faros, ou ter falado do projeto ou do autor), desligue a memória antes de começar, sem apagar conversas: no Claude, nas configurações, desligue “Gerar memória a partir dos chats” e “Buscar e consultar chats”; no ChatGPT, desligue “Memória” e “Consultar histórico de chats”; em outro assistente, as opções equivalentes, se houver. Religue depois de terminar e compartilhar. Se é a primeira vez que fala do Faros com ele, pode deixar como está. Em todo caso, não rode dentro de um Projeto do assistente nem com instruções personalizadas que falem do Faros. Se já havia conversa sobre o Faros e a memória ou o histórico estavam ligados, ou se isso não for respondido, o voto não conta como cego. Não use chat temporário: ele costuma não gerar link, e sem o link da conversa compartilhada a entrega não conta.",
        "r_antes": "Nesta conversa, não fale do Faros antes de colar o Texto 1, não abra o repositório e não leia o resultado de outras auditorias antes de terminar.",
        "r_py": "Deixe a execução de código ligada. Desligue a busca na web, se houver a opção.",
        "r_ler": "Desligue a busca na web e a execução de código, se houver essas opções (código que não desliga pode rodar só para ler o texto colado ou os anexos; busca na web, não).",
        "r_conhece": "Conhecer o autor não impede a auditoria: só diga no formulário. Diga também se já tinha conversado sobre o Faros com o assistente; o formulário pergunta.",
        "textos_pt": "", "textos_en": "", "roteiro_en": "", "textos_pt_alguns": "",
        "outra_lingua": "Se você já fez esta afirmação na versão em inglês do kit, não faça de novo: seria o mesmo leitor votando duas vezes.",
        "erro_texto2": "Não foi possível carregar o Texto 2. Recarregue a página e tente de novo.",
        "roteiro": "Roteiro completo (para quem aplica; abra só depois de entregar)",
        "pergunta": "Pergunta",
        "ja_auditou": "Já auditaram esta pergunta (em qualquer afirmação)",
        "ninguem": "Ninguém de fora ainda.",
        "conta": "voto conta", "nao_conta": "registrada, não vota",
        "pag_auditores": "Auditores",
        "aud_intro": "Pessoas de fora do projeto que auditaram trabalho do catálogo com um assistente de IA. \"Registrada, não vota\": a auditoria fica no registro, mas não conta para o quórum (o motivo está na entrada). O nome entra aqui depois que a entrega é conferida.",
        "aud_lista": "Lista gerada de",
        "entrega_titulo": "Entregar uma auditoria",
        "entrega_txt": "Depois do envio, a entrega é conferida (o link da conversa é aberto: sem link que abra, não conta; as duas etapas na ordem, condições do voto cego). Conferida, ela entra no registro da pergunta e o seu nome, apelido ou \"anônimo\" entra na lista de auditores. Nenhum dado de contato é publicado.",
        "rodape": "Textos: CC BY 4.0. Código: Apache-2.0.",
    },
    "en": {
        "lang": "en", "outro": "pt", "outro_nome": "Português",
        "tema": "Theme", "tema_r": "◐ Theme auto|☀ Light|☾ Dark",
        "titulo": "Faros: check results with your AI",
        "sobre": [
            "Faros is an open catalog of scientific questions, each with a criterion, written in advance, for what would count as an answer.",
            "For each claim it records the evidence, what has been tried and failed, and who checked it.",
            "A claim only moves up a level when outside people redo or check the work with their own AI assistant (ChatGPT, Gemini or Claude), without seeing the result first. In the pilot, auditors so far have been invited people who know the author; anyone can audit.",
        ],
        "voce_faz": "What you do: download a few files, paste two ready-made texts into a new chat with your assistant, it redoes the work, and you send the chat link. No programming needed.",
        "mov": "In progress: {a} questions with an audit open now, waiting for votes; {v} valid blind votes recorded so far, across {p} questions",
        "mov_data": "the latest on {d}",
        "mov_fora": "{n} of these votes on claims with no kit open now",
        "mov_nenhuma": ". A question only becomes resolved when the criterion written in advance is met in full; none has got there yet.",
        "mov_res": ". Questions resolved so far: {n}.",
        "acao": "The audit with the most votes so far",
        "votos": "{n} of {q} blind votes",
        "falta": "{k} more blind vote is needed to reach {q}. Three matching votes decide; if they disagree, 2 more auditors are needed.",
        "faltam": "{k} more blind votes are needed to reach {q}. Three matching votes decide; if they disagree, 2 more auditors are needed.",
        "tempo": "Estimated time",
        "precisa_py": "Needs an assistant that runs Python code (ChatGPT, Claude or Gemini; each has different limits).",
        "precisa_ler": "No programming or code execution: the assistant only reads.",
        "familia": "The votes that already count used {fams}. Similar models tend to make the same mistakes, so a vote with {outras} is the most useful. Any of the three counts.",
        "familia_nenhuma": "No vote counts yet. Any of the three assistants counts.",
        "comecar": "Open",
        "outras": "Other open audits",
        "leve": "Light option: no code to run",
        "precisa": "What it needs",
        "sem_kit": "Kit not ready yet.",
        "auditores": "Who has audited",
        "como_funciona": "How it works, in detail",
        "spoiler": "(The repository shows results and verdicts: if you will audit, open it only after you finish.)",
        "fonte": "The GitHub repository is the source of truth; this page is generated from it on every change.",
        "voltar": "Home",
        "passo1": "Download the files",
        "passo1_txt": "Download each file below (or all at once, as .zip). Do not open anything in the repository.",
        "baixar_tudo": "Download all of step 1 (.zip)",
        "baixar_tudo2": "Download all of step 2 (.zip)",
        "zip": "If you download the .zip, unzip it before attaching.",
        "passo2": "Copy Text 1 and paste it into a new chat",
        "passo2_txt": "Open a new chat, attach the files you downloaded, paste Text 1 and send. Wait for the full answer. If the assistant stops halfway, just send \"continue\".",
        "copiar": "Copy Text 1", "copiar2": "Copy Text 2", "copiado": "Copied",
        "mostrar": "Show the text",
        "passo3": "Step 2: then copy Text 2",
        "passo3_trava": "Open this step only after the step 1 answer is complete: this is where the author's result appears.",
        "liberar": "Step 1 is done: show step 2",
        "confirma": "Is the step 1 answer complete? After this you will see the author\u0027s result.",
        "passo3_txt": "In the same chat, attach this step's files (if any), paste Text 2 and send.",
        "passo3_txt_sem": "In the same chat, paste Text 2 and send.",
        "passo4": "Submit",
        "passo4_txt": "Use the chat's share button and copy the link. Then fill in the short form (no GitHub account needed).",
        "form": "Open the submission form",
        "form_so_pt": "The form is in Portuguese for now: the first box is the shared chat link (required; it only accepts the link), then the kit, how to credit you, the model, two yes/no questions (Sim = yes, Não = no), whether you had already done another Faros audit of RAM-06 or RAM-11 (Não = no; Sim, a RAM-06 = yes, RAM-06; Sim, a RAM-11 = yes, RAM-11; Sim, as duas = yes, both), whether you had talked about Faros with this assistant before (Não = no, Sim = yes) and, if so, whether memory and chat history were off (Não se aplica = not applicable, Sim, estavam desligados = yes, they were off, Não, estavam ligados = no, they were on) and the consent box (Autorizo = I authorize).",
        "form_prov": "The no-account form is being set up. Meanwhile, submit through a GitHub issue (needs an account): paste the shared chat link (without a link that opens, the submission does not count) and say the model and mode shown on screen, whether you ran it in your own account in a new chat, whether you had talked about Faros with the assistant before (and, if so, whether memory and chat history were off), whether you know the author, and how you want to be credited (name, nickname or anonymous).",
        "issue": "Open an issue",
        "regras": "For the vote to count as blind",
        "r_conta": "Use your own assistant account, in a new chat. If this account has talked with this assistant about Faros before (any earlier Faros audit counts, as does talking about the project or its author), turn memory off before you start, without deleting chats: in Claude, in the settings, turn off “Generate memory from chat history” and “Search and reference chats”; in ChatGPT, turn off “Reference saved memories” and “Reference chat history”; in other assistants, the equivalent options, if any. Turn them back on when you have finished and shared the chat. If this is your first time talking about Faros with it, you can leave memory as it is. In any case, do not run it inside an assistant Project or with custom instructions that mention Faros. If there had been earlier talk about Faros and memory or chat history was on, or this is not answered, the vote does not count as blind. Do not use a temporary chat: it usually cannot be shared as a link, and without the shared chat link the submission does not count.",
        "r_antes": "In this chat, do not mention Faros before pasting Text 1, do not open the repository, and do not read other audits' results before you finish.",
        "r_py": "Keep code execution on. Turn web search off, if there is the option.",
        "r_ler": "Turn web search and code execution off, if there are those options (code that cannot be turned off may run only to read the pasted text or the attachments; web search may not).",
        "r_conhece": "Knowing the author does not rule you out: just say so in the form. Also say whether you had talked about Faros with the assistant before; the form asks.",
        "erro_texto2": "Could not load Text 2. Reload the page and try again.",
        "textos_pt": "This kit has no checked English version yet: its texts and files are in Portuguese. Paste them unchanged: the assistants handle them well, and the answer can come in any language.",
        "textos_en": "The texts of this kit are in English, in a translation checked for fidelity before use (back-translation by an agent without context, compared with the original by a blind auditor). The Lean file is the same as in the original kit; its comments are in Portuguese, and the assistant reads them as part of the file. A vote cast with this version counts for the same claim as one cast with the Portuguese version.",
        "roteiro_en": "Full script (for whoever runs it; open only after you submit)",
        "textos_pt_alguns": "These kits are still only in Portuguese (no checked English version yet): paste their texts unchanged; the assistants handle them well, and the answer can come in any language.",
        "outra_lingua": "If you have already done this claim with the Portuguese version of the kit, do not do it again: it would be the same reader voting twice.",
        "roteiro": "Full script (for whoever runs it, in Portuguese; open only after you submit)",
        "pergunta": "Question",
        "ja_auditou": "Already audited this question (any claim)",
        "ninguem": "No outside auditor yet.",
        "conta": "vote counts", "nao_conta": "recorded, does not vote",
        "pag_auditores": "Auditors",
        "aud_intro": "People outside the project who audited catalog work with an AI assistant. \"Recorded, does not vote\": the audit stays in the record but does not count toward quorum (the reason is in the entry). A name is added here after the submission is checked.",
        "aud_lista": "List generated from",
        "entrega_titulo": "Submit an audit",
        "entrega_txt": "After you submit, the audit is checked (the chat link is opened: no working link, no count; both steps in order, blind-vote conditions). Once checked, it goes into the question's record and your name, nickname or \"anonymous\" goes into the auditors list. No contact data is published.",
        "rodape": "Texts: CC BY 4.0. Code: Apache-2.0.",
    },
}


# Textos da entrada nova (08/12/2026): entender, querer, conseguir.
T["pt"].update({
    "um_min": "Faros em 1 minuto",
    # 11/12/2026: dois testes com pessoas leigas (08/12 e 10/12) travaram em "para que serve"; agora a ordem é
    # para que serve -> como funciona -> onde entra o Lean, sem jargão ("afirmação", "passo decisivo", "kit").
    "um_min_blocos": [
        ("Para que serve", "Todo dia surgem provas e resultados científicos anunciados com ajuda de IA. O Faros junta pessoas para conferir alguns deles, com regras escritas antes, e qualquer pessoa pode ajudar, sem saber matemática."),
        ("Como funciona", "Você copia um texto do site e cola na IA que já usa (ChatGPT, Claude, Gemini etc.). A sua IA confere sozinha a parte que decide o resultado (por exemplo: o que foi provado é mesmo o que foi anunciado?), sem ver a conclusão de quem anunciou. Quando várias pessoas, cada uma com a própria IA, chegam à mesma conclusão, o resultado ganha confiança. Quando não chegam, isso também fica registrado."),
        ("E o Lean?", "Em matemática, um programa chamado Lean confere se uma prova não tem erro. Mas ele não sabe se a prova é do problema certo: alguém pode ter provado, sem erro, uma versão mais fácil do que foi anunciado. Nos textos de matemática, é isso que a sua IA confere."),
    ],
    "um_min_mais": "Cada pergunta do catálogo tem um critério, escrito antes, do que contaria como resposta.",
    "um_min_piloto": "Por enquanto, na fase de teste, quem conferiu foram pessoas convidadas que conhecem o autor; qualquer pessoa pode conferir.",
    "lts_rot": "LTS-01: leitura de fidelidade",
    "lts_antes": "Em 14/12: o Left to Solve marca estes problemas em aberto como resolvidos por agentes de IA, com provas em Lean e o enunciado conferido. O enunciado provado diz mesmo o que o problema pedia? Sorteamos 10, e cada um precisa de 3 juízes.",
    "lts_antes_mut": "“Estes”: os 2.345 problemas da OEIS que o Left to Solve marca como resolvidos com o enunciado conferido e que entram no pré-registro. Cada juiz (um leitor de fora) confere, com o próprio assistente de IA, se o enunciado em Lean que foi provado diz o mesmo que o problema original; não refaz nem julga a prova, e um enunciado não fiel não quer dizer que a resolução anunciada esteja errada. O sorteio usa um número público (drand) que ninguém conhece antes de 14/12/2026, 15h UTC (12h em Brasília). Com divergência, um item pode precisar de até 5 juízes. Os kits saem depois do sorteio; enquanto isso, as leituras abaixo são do mesmo tipo: comparar um enunciado em Lean com uma afirmação.",
    "lts_sorteado": "Os 10 problemas foram sorteados. Os kits de leitura estão sendo preparados e conferidos; aparecem aqui assim que estiverem prontos. Cada um vai precisar de 3 juízes.",
    "lts_lista": "Os 10 problemas sorteados. Cada juiz confere, com o próprio assistente de IA, se o enunciado em Lean que foi provado diz o mesmo que o problema original. Cada um precisa de 3 juízes (até 5, se houver divergência).",
    "lts_juizes": "{n} de 3 juízes",
    "lts_juizes_mais": "{n} juízes (até 5, por divergência)",
    "lts_prereg": "Pré-registro (pode abrir: foi escrito antes e não tem resultado)",
    "sem_baixar": "Participe agora, sem baixar nada",
    "sem_baixar_txt": "Você copia um texto pronto, cola numa conversa nova do seu assistente (ChatGPT, Claude, Gemini ou o Sabiá, da Maritaca AI, em chat.maritaca.ai, testado em ensaio pelo autor só no kit da A5; nele o texto colado não aparece no link, e quem confere usa o bloco RECIBO que a IA escreve no começo da resposta), cola um segundo texto depois da resposta, responde a umas perguntas e manda o link da conversa. Não precisa saber programar nem Lean.",
    "avancada": "Opção avançada: rodar código com dados grandes",
    "avancada_txt": "Estes kits pedem baixar arquivos, anexá-los e um assistente que execute Python por bastante tempo.",
    "tudo_passo": "Etapa 1: copie tudo e cole numa conversa nova",
    "pdf_passo": "Antes: baixe o PDF da obra",
    "pdf_txt": "Neste kit o enunciado clássico é longo e não vai no texto. A IA não consegue abrir o link sozinha (a editora bloqueia acesso automático) e não deve navegar, porque isso quebra a leitura cega. Então você abre o link abaixo no seu navegador, baixa o PDF da obra e o anexa na conversa da etapa 1, junto com o texto copiado.",
    "pdf_link": "Abrir a obra (acesso aberto)",
    "pdf_onde": "Onde está o enunciado (páginas impressas na revista, não as do arquivo PDF)",
    "pdf_falta": "Se a IA responder só \"{falta}\" (falta o PDF da fonte), isso não é voto: comece de novo numa conversa nova, com o PDF anexado.",
    "tudo_txt_pdf": "Abra uma conversa nova no seu assistente, anexe o PDF da obra que você baixou, cole e envie. O arquivo .lean já vai dentro do texto; o único anexo é o PDF. Espere a resposta inteira; se ele parar no meio, mande só \"continue\".",
    "tudo_txt": "Abra uma conversa nova no seu assistente, cole e envie. O arquivo .lean já vai dentro do texto: nada para baixar nem anexar. Espere a resposta inteira; se ele parar no meio, mande só \"continue\".",
    "tudo_btn": "Copiar tudo",
    "tudo_tam": "{n} mil caracteres: o Texto 1 e, colados no fim, {arqs}. O Texto 2 vem depois, na etapa 2. Em alguns assistentes (no teste de 09/12/2026: Claude, ChatGPT e Sabiá) um texto longo colado aparece como um bloco anexado, que não fica visível no link compartilhado; por isso a IA começa a resposta com um bloco RECIBO (códigos e algumas linhas do arquivo), para quem confere saber que o texto chegou inteiro. É normal: não precisa fazer nada com ele. Colar um texto desse tamanho ainda não foi testado em todos os assistentes: se o seu recusar, use a opção de anexar logo abaixo.",
    "tudo_alt": "Prefere anexar os arquivos? Baixe-os e copie só o Texto 1",
    "passo1b": "Depois do veredito, copie o Texto 1b",
    "passo1b_txt": "Só depois que a resposta da etapa 1 trouxer o veredito. Na mesma conversa, cole e envie.",
    "copiar1b": "Copiar o Texto 1b",
    "passo4_txt": "No fim, o assistente faz algumas perguntas (modelo, conta, memória, crédito). Responda na conversa: só compartilhe depois de responder às perguntas da IA. Depois use o botão de compartilhar da conversa, copie o link e cole no formulário (não precisa de conta). Se o formulário ainda tiver outras perguntas, responda também.",
    "r_conhece": "Conhecer o autor não impede a auditoria: só diga quando o assistente perguntar, no fim. Ele também pergunta se esta conta já tinha conversado sobre o Faros com ele.",
    "rotulo_avancada": "Opção avançada",
    "logo": "Faros, início",
})
T["en"].update({
    "um_min": "Faros in 1 minute",
    "um_min_blocos": [
        ("What it is for", "Every day, proofs and scientific results are announced with the help of AI. Faros brings people together to check some of them, with rules written in advance, and anyone can help, no maths needed."),
        ("How it works", "You copy a text from the site and paste it into the AI you already use (ChatGPT, Claude, Gemini, etc.). Your AI checks, on its own, the part that decides the result (for example: is what was proved really what was announced?), without seeing the conclusion of whoever announced it. When several people, each with their own AI, reach the same conclusion, the result gains confidence. When they don't, that is recorded too."),
        ("What about Lean?", "In mathematics, a program called Lean checks that a proof has no error. But it cannot tell whether the proof is of the right problem: someone may have proved, without error, an easier version of what was announced. In the maths texts, that is what your AI checks."),
    ],
    "um_min_mais": "Each question in the catalog has a criterion, written in advance, for what would count as an answer.",
    "um_min_piloto": "For now, in the test phase, the people who checked were invited and know the author; anyone can check.",
    "lts_rot": "LTS-01: fidelity reading",
    "lts_antes": "On 14 Dec: Left to Solve marks these open problems as solved by AI agents, with Lean proofs and the statement checked. Does the proved statement really say what the problem asked? We draw 10, and each one needs 3 judges.",
    "lts_antes_mut": "“These”: the 2,345 OEIS problems that Left to Solve marks as solved with the statement checked and that fall within the pre-registration. Each judge (an outside reader) checks, with their own AI assistant, whether the Lean statement that was proved says the same as the original problem; nobody redoes or grades the proof, and an unfaithful statement does not mean the announced solution is wrong. The draw uses a public number (drand) that nobody knows before 14 Dec 2026, 15:00 UTC. If judges disagree, an item may need up to 5. The kits come out after the draw; meanwhile, the readings below are of the same kind: comparing a Lean statement with a claim.",
    "lts_sorteado": "The 10 problems have been drawn. The reading kits are being prepared and checked; they will appear here once ready. Each one will need 3 judges.",
    "lts_lista": "The 10 problems drawn. Each judge checks, with their own AI assistant, whether the Lean statement that was proved says the same as the original problem. Each needs 3 judges (up to 5 if they disagree).",
    "lts_juizes": "{n} of 3 judges",
    "lts_juizes_mais": "{n} judges (up to 5, after disagreement)",
    "lts_prereg": "Pre-registration (safe to open: written in advance, no results)",
    "sem_baixar": "Take part now, no downloads",
    "sem_baixar_txt": "You copy a ready-made text, paste it into a new chat with your assistant (ChatGPT, Claude, Gemini, or Sabiá by Maritaca AI at chat.maritaca.ai, tried in a rehearsal by the author only on the Portuguese version of the A5 kit; its shared chats do not show the pasted text, so whoever checks uses the RECEIPT block the AI writes at the start of its answer), paste a second text after the answer, answer a few questions and send the chat link. No programming or Lean needed.",
    "avancada": "Advanced option: run code on large data",
    "avancada_txt": "These kits need you to download files, attach them, and an assistant that runs Python for a long time.",
    "tudo_passo": "Step 1: copy everything and paste it into a new chat",
    "pdf_passo": "First: download the PDF of the work",
    "pdf_txt": "In this kit the classical statement is long and is not in the text. The assistant cannot open the link by itself (the publisher blocks automated access) and must not browse, because that breaks the blind reading. So you open the link below in your own browser, download the PDF of the work and attach it to the step 1 chat, together with the copied text.",
    "pdf_link": "Open the work (open access)",
    "pdf_onde": "Where the statement is (page numbers printed in the journal, not those of the PDF file)",
    "pdf_falta": "If the assistant answers only \"{falta}\", that is not a vote: start again in a new chat, with the PDF attached.",
    "tudo_txt_pdf": "Open a new chat with your assistant, attach the PDF of the work you downloaded, paste and send. The .lean file is already inside the text; the only attachment is the PDF. Wait for the full answer; if it stops halfway, just send \"continue\".",
    "tudo_txt": "Open a new chat with your assistant, paste and send. The .lean file is already inside the text: nothing to download or attach. Wait for the full answer; if it stops halfway, just send \"continue\".",
    "tudo_btn": "Copy everything",
    "tudo_tam": "{n} thousand characters: Text 1 and, pasted at the end, {arqs}. Text 2 comes later, in step 2. In some assistants (in the 9 Dec 2026 test, with the Portuguese version: Claude, ChatGPT and Sabiá) a long pasted text shows up as an attached block, which is not visible in the shared link; that is why the AI starts its answer with a RECEIPT block (codes and a few lines of the file), so whoever checks knows the text arrived whole. This is normal: you do not need to do anything with it. Pasting a text this long has not yet been tested in every assistant: if yours refuses it, use the attach option just below.",
    "tudo_alt": "Prefer to attach the files? Download them and copy only Text 1",
    "passo1b": "After the verdict, copy Text 1b",
    "passo1b_txt": "Only after the step 1 answer gives its verdict. In the same chat, paste and send.",
    "copiar1b": "Copy Text 1b",
    "passo4_txt": "At the end, the assistant asks a few questions (model, account, memory, credit). Answer them in the chat: only share after answering the AI's questions. Then use the chat's share button, copy the link and paste it into the form (no account needed). If the form still has other questions, answer them too.",
    "r_conhece": "Knowing the author does not rule you out: just say so when the assistant asks, at the end. It also asks whether this account had talked about Faros with it before.",
    "rotulo_avancada": "Advanced option",
    "logo": "Faros, home",
})

# Entrada para quem usa IA mas não é cientista (08/12/2026, tarde): "Como participar" logo depois do
# "Faros em 1 minuto"; LTS-01 em linguagem simples; regras e detalhes num bloco fechado.
T["pt"].update({
    "part_tit": "Como participar (sem saber matemática)",
    "part_lead": "Quem lê é a sua IA: você não precisa entender a resposta. São 4 passos.",
    "part_passos": [
        "Aperte o botão “Começar agora” e, na página que abrir, aperte “Copiar tudo”.",
        "Abra uma conversa nova na sua IA, cole e envie. Espere a resposta terminar (ela traz uma linha “VEREDITO”).",
        "Volte à página, aperte “A etapa 1 terminou”, copie o segundo texto e cole na mesma conversa. No fim, a IA faz umas perguntas (qual IA, se a conta é sua, se a memória estava desligada, se quer seu nome nos créditos ou prefere anônimo). Responda ali mesmo.",
        "Depois de responder, compartilhe a conversa (botão de compartilhar da IA), confira se o link abre e cole o link no formulário da página.",
    ],
    "part_tempo": "Tempo (kit A5): cerca de 10 minutos, segundo a primeira pessoa que testou pelo site (um único relato, declarado, não cronometrado, sem a etapa final de perguntas).",
    "part_tempo_outro": "Tempo: não medido com este texto. Com um texto parecido e mais curto (o da A5), a primeira pessoa que testou pelo site declarou cerca de 10 minutos (um único relato, não cronometrado, sem as perguntas do fim); este é mais longo.",
    "part_cego": "Use uma conversa nova e normal (não temporária), na sua própria conta. Já falou do Faros com essa IA antes? Então desligue a memória dela antes (a página do botão “Começar agora” explica).",
    "link_avisos": "Antes de fechar a conversa, abra o link numa janela anônima para ver se abre. No Gemini, use a conta Google pessoal (com conta de universidade ou de empresa, o link pode não abrir para quem está fora). No Claude, o link precisa estar público (qualquer pessoa com o link).",
    "link_tit": "Para o link abrir para quem confere (Gemini, Claude, janela anônima)",
    "part_resto": "Para participar, basta este botão. O resto da página é para quem quiser saber mais.",
    "part_btn": "Começar agora",
    "aud_conhece": "Até agora, quem conferiu conhece o autor do Faros. Queremos gente de fora.",
    "part_pdf": "Alguns textos pedem antes para baixar um PDF e anexar na conversa. A página avisa.",
    "lts_rot": "LTS-01: a IA provou a pergunta certa?",
    "lts_antes": "O Left to Solve, um site de matemática, anunciou provas feitas por IA. Vamos conferir algumas, escolhidas por sorteio.",
    "lts_antes_simples": "O sorteio é na segunda, 14/12, ao meio-dia (horário de Brasília). Por enquanto, não há o que fazer aqui.",
    "lts_sorteado": "Os problemas já foram sorteados. Os textos para conferir estão sendo preparados e aparecem aqui quando estiverem prontos. Por enquanto, não há o que fazer aqui.",
    "lts_lista": "Os 10 problemas sorteados. Em cada um, a sua IA confere se a pergunta que foi provada é mesmo a pergunta original. Cada um precisa de 3 pessoas (até 5, se elas discordarem).",
    "lts_juizes": "{n} de 3 pessoas",
    "lts_juizes_mais": "{n} pessoas (até 5, por divergência)",
    "lts_prep": "Kit em preparação: ele passa por uma conferência cega antes de abrir.",
    "fid_encerrado": "Leituras deste item encerradas.",
    "lts_tec": "Termos técnicos da LTS-01",
    "lts_det": "detalhes",
    "dentro": "Como funciona por dentro",
    "dentro_votos": "Cada conferência é um voto. Uma afirmação precisa de 3 votos cegos (dados sem ver a resposta do autor): três votos iguais decidem; se houver divergência, são precisos mais 2. Para o voto contar como cego, as condições estão na página de cada kit.",
    "antes_tit": "Antes de começar",
    "antes_1": "Use uma conversa nova e normal (não temporária), na sua própria conta, fora de Projetos do assistente e sem instruções personalizadas que falem do Faros. Chat temporário costuma não gerar link, e sem o link a entrega não conta.",
    "antes_2": "Se esta conta já conversou com este assistente sobre o Faros (vale ter feito outra auditoria do Faros, ou ter falado do projeto ou do autor), desligue a memória antes de começar (como fazer: em “Como funciona por dentro”, logo abaixo). Se é a primeira vez, pode deixar como está.",
    "antes_3": "Nesta conversa, não fale do Faros antes de colar o texto. Não abra o repositório do Faros nem leia outras auditorias antes de terminar. Se o assistente tiver busca na web ou execução de código, desligue para esta conversa. Se o código não desligar, tudo bem ele rodar só para ler o texto colado ou os arquivos anexados; buscar na web ou abrir páginas é que não pode: num assistente em que a busca não desliga, o voto só conta como cego se o link mostrar que a IA não buscou.",
    "antes_4": "Você não precisa entender a resposta da IA: só copie, cole e entregue.",
    "antes_3_1b": "Nesta conversa, não fale do Faros antes de colar o texto. Não abra o repositório do Faros nem leia outras auditorias antes de terminar. Se o assistente tiver busca na web ou execução de código, desligue até a etapa 1 terminar (a resposta com o veredito); a entrada da OEIS já vai colada no texto, e você não precisa abrir a OEIS. A busca pode ser ligada na etapa 1b, que pede isso. Se o código não desligar, tudo bem ele rodar só para ler o texto colado ou os arquivos anexados; antes do veredito, a IA não pode buscar na web nem abrir páginas além das que o próprio texto do kit manda abrir: num assistente em que a busca não desliga, o voto só conta como cego se o link mostrar isso.",
    "r_ler_1b": "Desligue a busca na web e a execução de código até a etapa 1 terminar (a resposta com o veredito), se houver essas opções. A busca pode ser ligada na etapa 1b.",
    "tudo_oeis": "A entrada da OEIS também já vai colada no texto: você não precisa abrir a OEIS. A busca na internet fica desligada até a etapa 1 terminar.",
})
T["en"].update({
    "part_tit": "How to take part (no maths needed)",
    "part_lead": "Your AI does the reading: you do not need to understand its answer. It takes 4 steps.",
    "part_passos": [
        "Press the “Start now” button and, on the page that opens, press “Copy everything”.",
        "Open a new chat with your AI, paste and send. Wait for the answer to finish (it includes a “VERDICT” line).",
        "Go back to the page, press “Step 1 is done”, copy the second text and paste it into the same chat. At the end, the AI asks a few questions (which AI, whether the account is yours, whether memory was off, whether you want your name in the credits or prefer anonymous). Answer them right there.",
        "After answering, share the chat (your AI's share button), check that the link opens and paste it into the form on the page.",
    ],
    "part_tempo": "Time (kit A5): about 10 minutes, according to the first person who tried it through the site, with the Portuguese version (a single report, self-reported, not timed, without the final questions step).",
    "part_tempo_outro": "Time: not measured with this text. With a similar, shorter one (A5), the first person who tried it through the site, with the Portuguese version, reported about 10 minutes (a single report, not timed, without the final questions); this one is longer.",
    "part_cego": "Use a new, normal chat (not temporary), in your own account. Talked about Faros with this AI before? Then turn its memory off first (the “Start now” page explains).",
    "link_avisos": "Before closing the chat, open the link in a private/incognito window to see that it opens. On Gemini, use your personal Google account (with a university or company account, the link may not open for outsiders). On Claude, the link must be public (anyone with the link).",
    "link_tit": "So the link opens for whoever checks it (Gemini, Claude, private window)",
    "part_resto": "To take part, this button is all you need. The rest of the page is for those who want to know more.",
    "part_btn": "Start now",
    "aud_conhece": "So far, everyone who checked knows the Faros author. We want outsiders.",
    "part_pdf": "Some texts first ask you to download a PDF and attach it to the chat. The page tells you.",
    "lts_rot": "LTS-01: did the AI prove the right question?",
    "lts_antes": "Left to Solve, a maths site, has announced proofs made by AI. We will check some of them, picked by a draw.",
    "lts_antes_simples": "The draw is on Monday, 14 Dec, at noon Brasília time (15:00 UTC). For now, there is nothing to do here.",
    "lts_sorteado": "The problems have been drawn. The texts to check are being prepared and will appear here when ready. For now, there is nothing to do here.",
    "lts_lista": "The 10 problems drawn. For each, your AI checks whether the question that was proved really is the original question. Each needs 3 people (up to 5 if they disagree).",
    "lts_juizes": "{n} of 3 people",
    "lts_juizes_mais": "{n} people (up to 5, after disagreement)",
    "lts_prep": "Kit being prepared: it goes through a blind check before it opens.",
    "fid_encerrado": "Readings for this item are closed.",
    "lts_tec": "LTS-01 technical terms",
    "lts_det": "details",
    "dentro": "How it works inside",
    "dentro_votos": "Each check is a vote. A claim needs 3 blind votes (cast without seeing the author's answer): three matching votes decide; if they disagree, 2 more are needed. The conditions for a vote to count as blind are on each kit page.",
    "antes_tit": "Before you start",
    "antes_1": "Use a new, normal chat (not temporary), in your own account, outside assistant Projects and without custom instructions that mention Faros. A temporary chat usually cannot be shared as a link, and without the link the submission does not count.",
    "antes_2": "If this account has talked with this assistant about Faros before (doing another Faros audit counts, as does talking about the project or its author), turn memory off before you start (how: under “How it works inside”, just below). If this is the first time, you can leave it as it is.",
    "antes_3": "In this chat, do not mention Faros before pasting the text. Do not open the Faros repository or read other audits before you finish. If the assistant has web search or code execution, turn them off for this chat. If code cannot be turned off, it is fine for it to run only to read the pasted text or the attached files; searching the web or opening pages is what must not happen: in an assistant where search cannot be turned off, the vote only counts as blind if the link shows the AI did not search.",
    "antes_4": "You do not need to understand the AI's answer: just copy, paste and submit.",
    "antes_3_1b": "In this chat, do not mention Faros before pasting the text. Do not open the Faros repository or read other audits before you finish. If the assistant has web search or code execution, turn them off until step 1 is done (the answer with the verdict); the OEIS entry is already pasted in the text, and you do not need to open the OEIS. Search can be turned on in step 1b, which asks for it. If code cannot be turned off, it is fine for it to run only to read the pasted text or the attached files; before the verdict, the AI must not search the web or open pages other than those the kit text itself says to open: in an assistant where search cannot be turned off, the vote only counts as blind if the link shows this.",
    "r_ler_1b": "Turn web search and code execution off until step 1 is done (the answer with the verdict), if there are those options. Search can be turned on in step 1b.",
    "tudo_oeis": "The OEIS entry is also already pasted in the text: you do not need to open the OEIS. Web search stays off until step 1 is done.",
})

CSS = """
:root{--fg:#000;--mut:#4a4a4a;--bg:#fff;--card:#f5f5f5;--bd:#cfcfcf;--ac:#000;--acfg:#fff;--av:#8a5a00;color-scheme:light}
:root[data-tema=escuro]{--fg:#fff;--mut:#bdbdbd;--bg:#000;--card:#111;--bd:#3a3a3a;--ac:#fff;--acfg:#000;--av:#e0a800;color-scheme:dark}
@media (prefers-color-scheme:dark){:root:not([data-tema=claro]){--fg:#fff;--mut:#bdbdbd;--bg:#000;--card:#111;--bd:#3a3a3a;--ac:#fff;--acfg:#000;--av:#e0a800;color-scheme:dark}}
*{box-sizing:border-box}
body{margin:0;font:17px/1.6 system-ui,-apple-system,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;color:var(--fg);background:var(--bg);-webkit-text-size-adjust:100%}
main{max-width:50rem;margin:0 auto;padding:1rem 1.25rem 3rem}
header{display:flex;justify-content:space-between;align-items:center;gap:.5rem 1rem;flex-wrap:wrap;max-width:50rem;margin:0 auto;padding:.6rem 1.25rem;border-bottom:1px solid var(--bd)}
header a{color:var(--fg);text-decoration:none}
.marca{display:inline-flex;align-items:center;gap:.45rem;font-weight:700;font-size:1.2rem;letter-spacing:.01em;padding:.3rem 0}
.marca svg{width:1.9rem;height:1.9rem;display:block}
nav{display:flex;gap:.1rem .9rem;flex-wrap:wrap;align-items:center;font-size:.95rem}nav a{display:inline-block;padding:.55rem .15rem}
.tema{font:inherit;font-size:.9rem;background:transparent;color:var(--fg);border:1px solid var(--bd);border-radius:8px;padding:.45rem .7rem;cursor:pointer;min-height:44px}
a{color:var(--fg);text-decoration-thickness:1px;text-underline-offset:.18em}
h1{font-size:1.65rem;line-height:1.2;margin:1.2rem 0 .6rem}h2{font-size:1.25rem;line-height:1.3;margin-top:2.2rem}h3{font-size:1.06rem;line-height:1.35;margin:.2rem 0 .5rem}
.faixa{display:block;width:100%;height:8.5rem;background:#000;border-radius:12px;margin:1rem 0 0}
.um{border:2px solid var(--fg);border-radius:12px;padding:1.1rem 1.2rem;margin:1rem 0}
.um h1{margin-top:0;font-size:1.45rem}.um .lead{font-size:1.15rem;line-height:1.55;font-weight:500;margin:.2rem 0 .7rem}
.card{background:var(--card);border:1px solid var(--bd);border-radius:12px;padding:1rem 1.1rem;margin:1rem 0}
.destaque{border:2px solid var(--fg);background:var(--bg)}
.rot{display:inline-block;font-size:.8rem;font-weight:700;letter-spacing:.06em;text-transform:uppercase;border:1px solid var(--fg);border-radius:999px;padding:.1rem .6rem;margin-bottom:.4rem}
.lts .lead{font-size:1.1rem;line-height:1.5;font-weight:500}
.part{border:2px solid var(--fg);border-radius:12px;padding:1.1rem 1.2rem;margin:1rem 0;background:var(--card)}
.part h2{margin-top:0}.part ol{padding-left:1.4rem}.part li{margin:.35rem 0}
details.dentro{border:1px solid var(--bd);border-radius:12px;padding:.3rem 1rem;margin:1.2rem 0}
details.dentro>summary{font-weight:700;font-size:1.05rem;padding:.4rem 0}
.grade{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr))}
.grade .card{margin:0}
.mut{color:var(--mut);font-size:.93rem}
.prog{font-weight:700}
.barra{height:8px;background:var(--bd);border-radius:4px;overflow:hidden;margin:.4rem 0}
.barra span{display:block;height:100%;background:var(--fg)}
.btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:.7rem 1.25rem;border-radius:10px;border:2px solid var(--ac);background:var(--ac);color:var(--acfg);text-decoration:none;font:inherit;font-weight:700;cursor:pointer;margin:.3rem .4rem .3rem 0}
.btn.grande{font-size:1.1rem;min-height:56px;padding:.8rem 1.6rem}
.btn.sec{background:transparent;color:var(--fg)}
.btn:focus-visible,a:focus-visible,.tema:focus-visible,summary:focus-visible{outline:3px solid var(--fg);outline-offset:3px}
.arquivos{display:flex;flex-wrap:wrap;gap:.25rem;margin:.5rem 0}
ol.passos{padding-left:0;list-style:none;counter-reset:p}
ol.passos>li{counter-increment:p;position:relative;padding:1rem 1rem 1rem 3.4rem;margin:1rem 0;background:var(--card);border:1px solid var(--bd);border-radius:12px}
ol.passos>li::before{content:counter(p);position:absolute;left:1rem;top:1rem;width:1.8rem;height:1.8rem;border-radius:50%;background:var(--fg);color:var(--bg);font-weight:700;display:flex;align-items:center;justify-content:center}
ol.passos h2{margin:0 0 .5rem;font-size:1.15rem}
textarea{width:100%;min-height:12rem;font:13px/1.4 ui-monospace,Menlo,Consolas,monospace;color:var(--fg);background:var(--bg);border:1px solid var(--bd);border-radius:8px;padding:.6rem}
details summary{cursor:pointer;margin:.5rem 0;text-decoration:underline;text-underline-offset:.18em}
[hidden]{display:none!important}
.aviso{border-left:4px solid var(--av);padding:.4rem .8rem;background:var(--card)}
ul.lim{padding-left:1.2rem}
footer{max-width:50rem;margin:0 auto;padding:1rem 1.25rem 2rem;color:var(--mut);font-size:.85rem;border-top:1px solid var(--bd)}
@media (min-width:48rem){body{font-size:16.5px}h1{font-size:1.9rem}.faixa{height:11rem}.um h1{font-size:1.6rem}}
@media (prefers-reduced-motion:no-preference){.btn{transition:opacity .15s}.btn:hover{opacity:.85}}
"""


# Marca (marca/svg/faros-simbolo.svg, em currentColor) e faixa inspirada na capa (marca/gerar_capa.py):
# o facho sai do topo da torre e acende os pontos da grade que atravessa. SVG em linha, sem imagem.
SIMBOLO = ('<svg viewBox="0 0 64 64" aria-hidden="true" focusable="false"><g fill="currentColor">'
           '<path d="M18 60H46L44 36H20Z"/><path d="M22 34H42L40 22H24Z"/><path d="M28 20H36V12H28Z"/>'
           '<path d="M28 10C28 6.5 32 5 32 2C32 5 36 6.5 36 10Z"/></g></svg>')
FAIXA = ('<svg class="faixa" viewBox="0 0 800 200" preserveAspectRatio="xMinYMid slice" aria-hidden="true" focusable="false">'
         '<defs><pattern id="pd" width="22" height="22" patternUnits="userSpaceOnUse">'
         '<circle cx="11" cy="11" r="2" fill="#3A3A3A"/></pattern>'
         '<pattern id="pa" width="22" height="22" patternUnits="userSpaceOnUse">'
         '<circle cx="11" cy="11" r="2.8" fill="#FFF"/></pattern>'
         '<clipPath id="fx"><path d="M125 52L820 4L820 132Z"/></clipPath></defs>'
         '<rect width="800" height="200" fill="#000"/>'
         '<rect x="176" width="624" height="200" fill="url(#pd)"/>'
         '<path d="M125 52L820 4L820 132Z" fill="#FFF" fill-opacity=".10"/>'
         '<rect x="176" width="624" height="200" fill="url(#pa)" clip-path="url(#fx)"/>'
         '<g fill="#FFF" transform="translate(32 6) scale(2.9)"><path d="M18 60H46L44 36H20Z"/>'
         '<path d="M22 34H42L40 22H24Z"/><path d="M28 20H36V12H28Z"/>'
         '<path d="M28 10C28 6.5 32 5 32 2C32 5 36 6.5 36 10Z"/></g></svg>')

JS = """
function copiar(id,btn){var t=document.getElementById(id);var ok=function(){var o=btn.textContent;btn.textContent=btn.dataset.ok;setTimeout(function(){btn.textContent=o},2000)};
if(navigator.clipboard&&window.isSecureContext){navigator.clipboard.writeText(t.value).then(ok,function(){t.closest('details').open=true;t.select();document.execCommand('copy');ok()})}
else{t.closest('details').open=true;t.select();document.execCommand('copy');ok()}}
function rotTema(b){var r=b.dataset.r.split("|"),t=document.documentElement.dataset.tema||"auto";b.textContent=r[["auto","claro","escuro"].indexOf(t)]}
function trocarTema(b){var o=["auto","claro","escuro"],t=document.documentElement.dataset.tema||"auto",n=o[(o.indexOf(t)+1)%3];
if(n==="auto"){delete document.documentElement.dataset.tema}else{document.documentElement.dataset.tema=n}
try{n==="auto"?localStorage.removeItem("faros-tema"):localStorage.setItem("faros-tema",n)}catch(e){}rotTema(b)}
document.querySelectorAll(".tema").forEach(rotTema);
function liberar(btn){if(!confirm(btn.dataset.q))return;var ta=document.getElementById('texto2');
fetch(ta.dataset.src,{cache:'no-store'}).then(function(r){if(!r.ok)throw r;return r.text()}).then(function(x){ta.value=x;
document.getElementById('etapa2').hidden=false;btn.hidden=true}).catch(function(){alert(btn.dataset.erro)})}
"""


# Estudos de fidelidade gerados (09/12/2026, noite): sem contagem por item; destaque da PAP-01.
T["pt"].update({
    "item_oculto": "item não mostrado enquanto as leituras estão abertas",
    "fid_total": "Cada item precisa de 3 pessoas que concordem (até 5, se elas discordarem). Enquanto as leituras estão abertas, o site não mostra quantas pessoas já leram, para não influenciar quem vai ler.",
    "fid_falta": "Cada item precisa de 3 votos cegos iguais; se houver divergência, são precisos mais 2. Por item, o site não mostra quantos votos já há, para não influenciar quem vai ler.",
    "familia_fid": "Qualquer um dos três assistentes vale. Modelos parecidos tendem a errar juntos, por isso é bom que leitores diferentes usem assistentes diferentes.",
    "pap_rot": "PAP-01: o teorema provado é o teorema clássico?",
    "pap_antes": "O PaperLib, uma biblioteca de matemática em Lean escrita por IA (google-deepmind/formal-papers), marca milhares de teoremas como formalizações exatas de resultados clássicos. A pergunta do Faros: o enunciado provado diz mesmo o que o teorema clássico diz? Em 12/12 sorteamos 10 desses teoremas, e cada um precisa de 3 pessoas que confiram com a própria IA.",
    "pap_antes_simples": "Ninguém refaz a prova: a sua IA compara o enunciado em Lean com o enunciado clássico, transcrito da obra original. Um enunciado diferente não quer dizer que o Lean esteja errado; quer dizer que o nome promete outra coisa. Os kits são em inglês e saem depois do sorteio.",
    "pap_antes_mut": "“Estes”: os 7.345 teoremas públicos do PaperLib (commit 91adefe) que as anotações do próprio PaperLib dão como exactMatch de um resultado publicado antes de 1980 e que têm a palavra “theorem” no título; a lista sai só de metadados do catálogo de JosiahPark/paper-lib-entire-catalog (commit 34060a3). O sorteio usa um número público (drand) que ninguém conhece antes de 12/12/2026, 15h UTC (12h em Brasília).",
    "pap_sorteado": "Os 10 teoremas foram sorteados. Os kits (em inglês) estão sendo preparados e conferidos às cegas e aparecem aqui assim que estiverem prontos. Cada um vai precisar de 3 pessoas.",
    "pap_lista": "Os 10 teoremas sorteados. Em cada um, a sua IA confere se o enunciado em Lean diz o mesmo que o teorema clássico. Os textos dos kits são em inglês (é o texto votado).",
    "pap_tec": "Termos técnicos da PAP-01",
})
T["en"].update({
    "item_oculto": "item not shown while readings are open",
    "fid_total": "Each item needs 3 people who agree (up to 5 if they disagree). While readings are open, the site does not show how many people have read it, so as not to influence the next reader.",
    "fid_falta": "Each item needs 3 matching blind votes; if they disagree, 2 more are needed. Per item, the site does not show how many votes there are, so as not to influence the next reader.",
    "familia_fid": "Any of the three assistants counts. Similar models tend to make the same mistakes, so it helps when different readers use different assistants.",
    "pap_rot": "PAP-01: is the proved theorem the classical theorem?",
    "pap_antes": "PaperLib, a Lean maths library written by AI (google-deepmind/formal-papers), marks thousands of theorems as exact formalisations of classical results. The Faros question: does the proved statement really say what the classical theorem says? On 12 Dec we draw 10 of these theorems, and each needs 3 people to check it with their own AI.",
    "pap_antes_simples": "Nobody redoes the proof: your AI compares the Lean statement with the classical statement, transcribed from the original work. A different statement does not mean the Lean is wrong; it means the name promises something else. The kits are in English and come out after the draw.",
    "pap_antes_mut": "“These”: the 7,345 public PaperLib theorems (commit 91adefe) that PaperLib's own annotations mark as an exactMatch of a result published before 1980 and that have the word “theorem” in their title; the list comes only from metadata of the JosiahPark/paper-lib-entire-catalog catalogue (commit 34060a3). The draw uses a public number (drand) that nobody knows before 12 Dec 2026, 15:00 UTC.",
    "pap_sorteado": "The 10 theorems have been drawn. The kits (in English) are being prepared and blind-checked and will appear here once ready. Each will need 3 people.",
    "pap_lista": "The 10 theorems drawn. For each, your AI checks whether the Lean statement says the same as the classical theorem.",
    "pap_tec": "PAP-01 technical terms",
})


def pagina(lang: str, prof: int, titulo: str, corpo: str, alt: str, github: bool = True) -> str:
    """prof = quantos níveis abaixo da raiz da língua; alt = caminho da mesma página na outra língua."""
    t = T[lang]
    base = "../" * prof + ("../" if lang == "en" else "")  # raiz do site
    raiz_lang = base + ("en/" if lang == "en" else "")
    outro = base + ("en/" if t["outro"] == "en" else "") + alt
    return f"""<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8">
<link rel="icon" href="{base}favicon.svg" type="image/svg+xml"><link rel="icon" href="{base}favicon-32.png" sizes="32x32" type="image/png"><link rel="apple-touch-icon" href="{base}apple-touch-icon.png"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(titulo)}</title><meta name="description" content="{E(t['sobre'][0])}">
<script>try{{var t=localStorage.getItem("faros-tema");if(t)document.documentElement.dataset.tema=t}}catch(e){{}}</script>
<style>{CSS}</style></head><body>
<header><a class="marca" href="{raiz_lang}index.html" aria-label="{t['logo']}">{SIMBOLO}<span>Faros</span></a>
<nav><a href="{raiz_lang}index.html">{t['voltar']}</a><a href="{raiz_lang}auditores/index.html">{t['pag_auditores']}</a>
{f'<a href="{REPO}">GitHub</a>' if github else ''}<a href="{outro}" hreflang="{t['outro']}">{t['outro_nome']}</a>
<button class="tema" type="button" onclick="trocarTema(this)" data-r="{t['tema_r']}" aria-label="{t['tema']}">{t['tema']}</button></nav></header>
<main>{corpo}</main>
<footer>{t['fonte']} {t['rodape']}</footer>
<script>{JS}</script></body></html>
"""


# ---------------------------------------------------------------- dados

def montar(entradas: dict, cfg: dict) -> list[dict]:
    kits = []
    for i, k in enumerate(cfg["kits"]):
        e = entradas[k["entrada"]]
        auds = {a["id"]: a for a in e["auditorias"]}
        af = next((a for a in e["afirmacoes"] if a["id"] == k["afirmacao"]), None)
        if af is None and not k.get("sem_kit"):
            raise SystemExit(f"kit {k['id']}: afirmação {k['afirmacao']} não existe em {k['entrada']}")
        votos = v.votos_validos(af, auds) if af else []
        fams = sorted({FAMILIA.get((a.get("agente") or {}).get("provedor"), "?") for a in votos})
        if em_leitura_aberta(k, cfg):
            votos, fams = [], []
            k = {**k, "leitura_aberta": True, **({} if kit_la_abre(k, cfg) else {"sem_kit": True})}
        kits.append({**k, "ordem": i, "e": e, "votos": len(votos), "lista_votos": votos, "fams": fams})
    abertos = [k for k in kits if k.get("sem_kit") or v.decisao(k["lista_votos"]) is None]
    return sorted(abertos, key=lambda k: (k.get("sem_kit", False), -k["votos"], k["ordem"]))


def decididos_fid(entradas: dict, cfg: dict) -> list[dict]:
    """Itens decididos dos estudos de fidelidade gerados (LTS-01, PAP-01), também depois de a pergunta ser resolvida
    (desde 12/12/2026, ressalva (a) da auditoria do gerador da PAP-01): continuam na lista do destaque, marcados
    "leituras encerradas", sem veredito e sem botão. Antes, um item decidido sumia ("Os 10…" com 9), e com os 10
    decididos o destaque voltava a "kits em preparação". Fora do destaque nada muda (montar() segue só com abertos)."""
    out = []
    for i, k in enumerate(cfg["kits"]):
        if not fidelidade_kit(k) or k.get("sem_kit") or em_leitura_aberta(k, cfg):
            continue
        e = entradas[k["entrada"]]
        auds = {a["id"]: a for a in e["auditorias"]}
        af = next((a for a in e["afirmacoes"] if a["id"] == k["afirmacao"]), None)
        votos = v.votos_validos(af, auds) if af else []
        if af is not None and v.decisao(votos) is not None:
            out.append({**k, "ordem": i, "e": e, "votos": len(votos), "lista_votos": votos, "decidido": True})
    return out


# Nomes dos cartões da página inicial em português (13/12/2026). Só o texto exibido: ids, links e o
# subtitulo do site/kits-pap01.yaml (gerado, conferido pelo CARTAO.json) não mudam. Sem entrada aqui: nome_kit.
NOMES_PT = {
    "PAP-01-A1": "Teorema de Brodmann para peças graduadas associadas",
    "PAP-01-A3": "Teorema de Meyniel",
    "PAP-01-A4": "Teorema da densidade de Whitney, forma sequencial retangular",
    "PAP-01-A6": "Teorema da base de Ritt–Raudenbush",
    "PAP-01-A8": "Teorema de Kleinecke–Shirokov para comutadores internos",
    "PAP-01-A9": "Teorema de Pillai",
    "PAP-01-A12": "Teorema da interseção de Michler–Villamayor",
    "PAP-01-A13": "Teorema central do limite de Erdős–Kac, forma clássica",
    "PAP-01-A17": "Teorema da atualização, em teoria de modelos",
    "PAP-01-A18": "Teorema dos números normais de Émile Borel",
    # LTS-01 (14/12/2026): só o nome da sequência, em português; nada da etapa 2 (sentido, revisão, prova)
    "LTS-01-A1": "Matrizes binárias (n+1) × 6 com condições nos blocos 2 × 2 (OEIS A253228)",
    "LTS-01-A2": "Diagonal do autômato celular “Regra 545” (OEIS A289097)",
    "LTS-01-A3": "Listas de 10 números com uma condição a cada 5 termos seguidos (OEIS A254704)",
    "LTS-01-A4": "Listas de 7 inteiros de soma zero, sem vizinhos de mesmo sinal (OEIS A199902)",
    "LTS-01-A5": "Série A(x) = 1 + x·A + x²·A² + 3·x³·A³ (OEIS A186240)",
    "LTS-01-A6": "Coeficientes de exp(2·eˣ − x − 2) (OEIS A217924)",
    "LTS-01-A7": "Vetores que não se repetem num processo de contagem, em base 2 (OEIS A225660)",
    "LTS-01-A8": "Matrizes n × 5 perto da distância do rei no xadrez (OEIS A252833)",
    "LTS-01-A9": "Listas de 7 números em que cada um difere de um vizinho por 2 ou mais (OEIS A221518)",
    "LTS-01-A10": "Soma dos lados do meio de triângulos isósceles de lados inteiros (OEIS A308160)",
}


def nome_cartao(k: dict, lang: str) -> str:
    if lang == "pt" and k["id"] in NOMES_PT:
        return f"{NOMES_PT[k['id']]} ({k['entrada']}, {k['afirmacao']})"
    return nome_kit(k, lang)


def nome_kit(k: dict, lang: str) -> str:
    e = k["e"]
    tit = e["en"]["titulo"] if lang == "en" else e["titulo"]
    claim = "claim" if lang == "en" else "afirmação"
    sub = f" ({k['subtitulo'][lang]})" if k.get("subtitulo") else ""
    return f"{e['id']}, {claim} {k['afirmacao']}{sub}: {tit}"


def texto_familia(k: dict, lang: str) -> str:
    t = T[lang]
    if fidelidade_kit(k):  # dizer quais famílias já votaram revelaria quantas leituras o item tem
        return t["familia_fid"]
    if not k["fams"]:
        return t["familia_nenhuma"]
    outras = [f for f in ("ChatGPT", "Gemini", "Claude") if f not in k["fams"]]
    sep = " ou " if lang == "pt" else " or "
    e_ = " e " if lang == "pt" else " and "
    return t["familia"].format(fams=e_.join(k["fams"]), outras=sep.join(outras))


def texto_falta(k: dict, lang: str) -> str:
    t = T[lang]
    if fidelidade_kit(k):  # sem contagem: não revelar divergência a quem vai ler (09/12/2026, noite)
        return t["fid_falta"]
    falta = max(QUORUM - k["votos"], 1)
    return (t["falta"] if falta == 1 else t["faltam"]).format(k=falta, q=QUORUM)


def barra(k: dict, lang: str) -> str:
    pct = min(100, int(100 * k["votos"] / QUORUM))
    return (f'<div class="prog">{T[lang]["votos"].format(n=k["votos"], q=QUORUM)}</div>'
            f'<div class="barra" role="img" aria-label="{k["votos"]}/{QUORUM}"><span style="width:{pct}%"></span></div>')


# Trechos em português do campo agente.modelo dos YAML, mostrados em inglês em /en/ (o YAML não muda).
MODELO_EN = [("(declarado pela auditora; o agente se diz modelo de raciocínio)",
              "(declared by the auditor; the agent says it is a reasoning model)"),
             ("declarado no memorando", "declared in the memo"), (" na etapa 1", " in step 1"),
             ("modo declarado: Neon - Alto", "declared mode: Neon - High"), ("modo Médio", "Medium mode"),
             ("rótulo na tela 'Neon', alto esforço", "on-screen label 'Neon', high effort")]


def modelo_lang(m: str, lang: str) -> str:
    if lang == "en":
        for a, b in MODELO_EN:
            m = m.replace(a, b)
    return m


def creditos(e: dict, lang: str) -> str:
    t = T[lang]
    validos = v.votos_validos_da_entrada(e)
    itens = []
    # estudos de fidelidade abertos: dizer qual item cada pessoa leu revelaria, ao próximo leitor, quantas leituras
    # (e divergência) o item tem antes da etapa 1 (09/12/2026, noite); os itens aparecem quando a pergunta fechar
    oculto = e["id"] in ESTUDOS_GERADOS and e.get("estado") != "resolvida"
    for a in externas(e):
        afs = [f["id"] for f in e["afirmacoes"] if a["id"] in f.get("auditorias", [])]
        if oculto:
            afs = [t["item_oculto"]]
        modelo = modelo_lang((a.get("agente") or {}).get("modelo", ""), lang)
        nome = v.nome_auditor(a)
        if lang == "en" and nome == v.ANONIMO:
            nome = "Anonymous auditor, by request"
        conta = t["conta"] if a in validos else t["nao_conta"]
        itens.append(f"<li>{E(nome)} <span class=mut>({E(', '.join(afs) or '-')}; {E(modelo)}; {conta})</span></li>")
    return "<ul>" + "".join(itens) + "</ul>" if itens else f"<p class=mut>{t['ninguem']}</p>"


# ---------------------------------------------------------------- páginas

def requisito(k, lang):
    """Texto do que a auditoria exige: o campo requisito do kits.yaml, se houver; senão o genérico."""
    t = T[lang]
    if k.get("requisito"):
        return f'<b>{t["precisa"]}:</b> {E(k["requisito"][lang])}'
    return t["precisa_py"] if k["python"] else t["precisa_ler"]


def cartao_kit(k, lang, sec=True, rotulo="", falta=True):
    t = T[lang]
    h = f'<div class="card">' + (f'<p class="rot">{rotulo}</p>' if rotulo else '')
    h += f'<h3>{E(nome_cartao(k, lang))}</h3>{barra(k, lang)}' + (f'<p>{texto_falta(k, lang)}</p>' if falta else '')
    if k.get("sem_kit"):
        return h + f'<p class="mut">{t["sem_kit"]}</p></div>'
    return h + (f'<p class="mut">{t["tempo"]}: {E(k["tempo"][lang])}. {requisito(k, lang)}</p>'
                f'<a class="btn{" sec" if sec else ""}" href="kit/{E(k["id"])}/index.html">{t["comecar"]}</a></div>')


def estado_lts(cfg: dict, kits_lts: list, chave: str = "lts01") -> str:
    """antes (sorteio não publicado), sorteado (sorteio publicado, kits ainda não) ou lista."""
    if kits_lts:
        return "lista"
    arq = (cfg.get(chave) or {}).get("sorteio", "")
    return "sorteado" if arq and (RAIZ / arq).is_file() else "antes"


def bloco_lts(lang, cfg, kits_lts, ent="LTS-01"):
    """Destaque de um estudo de fidelidade (LTS-01, PAP-01). Desde 09/12/2026 (noite) a lista NÃO mostra quantas
    pessoas já leram cada item: um item aberto com 3 leituras ou mais só pode estar em divergência, e o 4º leitor
    saberia disso antes da etapa 1. Também não mostra o total (com um item aberto, o total seria a contagem dele)."""
    t = T[lang]
    est = ESTUDOS_GERADOS[ent]
    pre = est["pre"]
    c = cfg.get(est["cfg"]) or {}
    estado = estado_lts(cfg, kits_lts, est["cfg"])
    h = f'<section class="card destaque {pre}" aria-labelledby="{pre}"><p class="rot" id="{pre}">{t[pre + "_rot"]}</p>'
    if ent in (leituras_abertas(cfg).get("estudos") or []):
        return h + bloco_la(lang, cfg, kits_lts, c) + '</section>'
    if estado in ("antes", "sorteado") and pre == "lts" and c.get("prereg"):
        # 13/12/2026: antes de abrir, só o essencial em linguagem simples; o técnico fica no GitHub (link discreto)
        h += f'<p class="lead">{t[pre + "_" + estado]}</p>' + (f'<p class="mut">{t[pre + "_antes_simples"]}</p>' if estado == "antes" else '')
        return h + f'<p class="mut det"><a href="{REPO}/blob/main/{E(c["prereg"])}">{t["lts_det"]}</a></p></section>'
    if estado == "antes":
        h += f'<p class="lead">{t[pre + "_antes"]}</p><p class="mut">{t[pre + "_antes_simples"]}</p>'
    elif estado == "sorteado":
        h += f'<p class="lead">{t[pre + "_sorteado"]}</p>'
    else:
        h += (f'<p class="lead">{t[pre + "_lista"]}</p>'
              f'<p class="mut">{t["fid_total"]}</p><div class="grade">')
        for k in kits_lts:
            h += (f'<div class="card"><h3>{E(nome_cartao(k, lang))}</h3>'
                  + (f'<p class="mut">{t["lts_prep"]}</p></div>' if k.get("sem_kit")
                     else f'<p class="mut">{t["fid_encerrado"]}</p></div>' if k.get("decidido")
                     else f'<a class="btn" href="kit/{E(k["id"])}/index.html">{t["comecar"]}</a></div>'))
        h += '</div>'
    h += f'<details><summary>{t[pre + "_tec"]}</summary>' + (f'<p class="mut">{t[pre + "_antes_mut"]}</p>' if estado == "antes" else '')
    if c.get("prereg"):
        h += f'<p class="mut"><a href="{REPO}/blob/main/{E(c["prereg"])}">{t["lts_prereg"]}</a></p>'
    return h + '</details></section>'


def bloco_la(lang, cfg, kits_lts, c) -> str:
    """Miolo do destaque de um estudo em leituras abertas: sem contagem de leituras, sem "3 pessoas", sem placar."""
    t = T[lang]
    j = leituras_abertas(cfg).get("janela") or {}
    h = (f'<p class="lead">{t["la_lead"]}</p>'
         f'<p class="mut">{t["la_janela"].format(ini=E(j.get("inicio", "")), fim=E(j.get("fim", "")))}</p><div class="grade">')
    for k in kits_lts:
        h += (f'<div class="card"><h3>{E(nome_cartao(k, lang))}</h3>'
              + (f'<p class="mut">{t["lts_prep"]}</p></div>' if k.get("sem_kit")
                 else f'<a class="btn" href="kit/{E(k["id"])}/index.html">{t["comecar"]}</a></div>'))
    h += f'</div><p class="mut"><a href="divergencias/index.html">{t["la_div"]}</a></p>'
    if c.get("prereg"):
        h += f'<p class="mut det"><a href="{REPO}/blob/main/{E(c["prereg"])}">{t["lts_det"]}</a></p>'
    return h


def link_https(u) -> str:
    u = str(u or "")
    return E(u) if re.fullmatch(r"https://[^\s\"'<>]+", u) else ""


def pag_divergencias(lang: str, cfg: dict) -> str:
    """Registro de divergências (desvios, itens (3) e (5)), em ordem fixa: estudo, item, número da proposta.
    Mostra cada proposta como enviada e as dimensões separadas; nenhum total por item, nenhum veredito."""
    t = T[lang]
    reg = dv.carregar() or {}
    props = sorted(reg.get("propostas") or [],
                   key=lambda p: (str(p.get("estudo")), int(str(p.get("item", "A0"))[1:] or 0), str(p.get("id"))))
    rot = t["la_dims"]
    corpo = f'<h1>{t["la_div"]}</h1><p class="lead">{t["la_div_lead"]}</p><p class="mut">{t["la_div_dims"]}</p>'
    if not props:
        corpo += f'<p>{t["la_div_vazio"]}</p>'
    for p in props:
        dims = [(rot["estado"], p.get("estado")), (rot["resultado"], p.get("resultado")), (rot["forca"], p.get("forca")),
                (rot["contestacao"], rot["contestada"] if p.get("contestacoes") else rot["nenhuma"])]
        lk = link_https(p.get("link"))
        corpo += (f'<section class="card"><h3>{E(p.get("id", ""))} · {E(p.get("estudo", ""))} {E(p.get("item", ""))}</h3>'
                  f'<p class="mut">{E(p.get("leitor", ""))}' + (f' · <a href="{lk}" rel="nofollow noopener">{rot["conversa"]}</a>' if lk else '')
                  + '</p><pre>' + E(p.get("texto", "")) + '</pre><ul>'
                  + "".join(f'<li>{E(a)}: {E(b if b is not None else "—")}</li>' for a, b in dims)
                  + (f'<li>{rot["marcas"]}: {E(", ".join(p.get("marcas") or []))}</li>' if p.get("marcas") else '')
                  + '</ul></section>')
    corpo += f'<p class="mut">{t["la_promessa"]}</p>'
    return pagina(lang, 1, t["la_div"], corpo, "divergencias/index.html")


def kit_participar(cfg: dict, abertos: list):
    """Kit do botão "Começar agora" (página inicial). Desde 13/12/2026: só um kit curto, pronto para colar
    (colar_tudo), aberto e que NÃO pede PDF (sem fonte_pdf). Vale o do kits.yaml (participar), se cumprir isso;
    senão o primeiro que cumprir. Escolha fixa, nunca por número de votos (contar votos revelaria leituras por item)."""
    ok = [k for k in abertos if k.get("colar_tudo") and not k.get("sem_kit") and not k.get("decidido") and not k.get("fonte_pdf")]
    alvo = cfg.get("participar") or ""
    ok.sort(key=lambda k: (k["entrada"] != alvo.rsplit("-A", 1)[0], k.get("etapa1b") is not None))  # mesmo estudo primeiro; estável
    return next((k for k in ok if k["id"] == alvo), ok[0] if ok else None)


def bloco_participar(lang, cfg, abertos):
    t = T[lang]
    k = kit_participar(cfg, abertos)
    if not k:
        return ""
    passos = "".join(f"<li>{E(x)}</li>" for x in t["part_passos"])
    return (f'<section class="part" aria-labelledby="part"><h2 id="part">{t["part_tit"]}</h2>'
            f'<p class="lead">{E(t["part_lead"])}</p><ol>{passos}</ol>'
            f'<p class="mut">{E(t["part_pdf"])}</p><p class="mut">{E(t["part_cego"])}</p>'
            + (f'<p class="mut">{t["textos_pt"]}</p>' if (t["textos_pt"] and not tem_en(k)) else '')
            + f'<a class="btn grande" href="kit/{E(k["id"])}/index.html">{t["part_btn"]}</a></section>')


def texto_movimento(lang, kits, entradas):
    """Linha de andamento da página inicial (desde 09/12/2026, no lugar de "resolvidas: n de t"): perguntas com
    auditoria aberta agora, votos cegos válidos (os que contam para o quórum), em quantas perguntas e o mais
    recente, e o aviso de que nenhuma pergunta está resolvida enquanto for verdade. Tudo sai dos YAML."""
    t = T[lang]
    abertas = len({k["entrada"] for k in kits if not k.get("sem_kit")})
    # estudos de fidelidade abertos ficam fora das contagens (contá-los revelaria leituras por item; 09/12/2026, noite)
    fora_cont = {i for i, e in entradas.items() if i in ESTUDOS_GERADOS and e.get("estado") != "resolvida"}
    votos = [(e["id"], a) for e in entradas.values() if e["id"] not in fora_cont for a in v.votos_validos_da_entrada(e)]
    n_perg = len({i for i, _ in votos})
    datas = sorted(str(a.get("data")) for _, a in votos if a.get("data"))
    txt = t["mov"].format(a=abertas, v=len(votos), p=n_perg)
    nos_kits = sum(k["votos"] for k in kits if not k.get("sem_kit") and k["entrada"] not in fora_cont)
    extra = [t["mov_fora"].format(n=len(votos) - nos_kits)] if nos_kits < len(votos) else []
    if datas:
        y, m, d = datas[-1].split("-")
        meses = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
        extra.append(t["mov_data"].format(d=f"{d}/{m}/{y}" if lang == "pt" else f"{int(d)} {meses[int(m) - 1]} {y}"))
    if extra:
        txt += " (" + "; ".join(extra) + ")"
    n_res = sum(e["estado"] == "resolvida" for e in entradas.values())
    return txt + (t["mov_nenhuma"] if n_res == 0 else t["mov_res"].format(n=n_res))


def pag_inicio(lang, kits, entradas, cfg):
    t = T[lang]
    dec = decididos_fid(entradas, cfg)
    por_est = {ent: sorted((k for k in list(kits) + dec if k["entrada"] == ent), key=lambda k: int(k["afirmacao"][1:]))
               for ent in ESTUDOS_GERADOS}
    resto = [k for k in kits if not fidelidade_kit(k)]
    leitura = [k for k in resto if k.get("colar_tudo") and not k.get("sem_kit")]
    avanc = [k for k in resto if k.get("avancado")]
    outros = [k for k in resto if k not in leitura and k not in avanc]
    corpo = FAIXA
    corpo += (f'<section class="um" aria-labelledby="um"><h1 id="um">{t["um_min"]}</h1>'
              + "".join(f'<p><b>{E(r)}:</b> {E(x)}</p>' if not r.endswith("?") else f'<p><b>{E(r)}</b> {E(x)}</p>'
                        for r, x in t["um_min_blocos"])
              + '</section>')
    corpo += bloco_participar(lang, cfg, [k for ent in ESTUDOS_GERADOS for k in por_est[ent]] + leitura)
    corpo += bloco_lts(lang, cfg, por_est["LTS-01"], "LTS-01")
    if cfg.get("pap01"):
        corpo += bloco_lts(lang, cfg, por_est["PAP-01"], "PAP-01")
    if leitura:
        corpo += f'<h2>{t["outras"]}</h2>'
        if t["textos_pt"] and any(not tem_en(k) for k in leitura):
            corpo += f'<p class="mut">{t["textos_pt_alguns"]}</p>'
        corpo += '<div class="grade">' + "".join(cartao_kit(k, lang, sec=(i > 0), falta=False) for i, k in enumerate(leitura)) + '</div>'
    if outros:
        corpo += ('' if leitura else f'<h2>{t["outras"]}</h2>') + '<div class="grade">' + "".join(cartao_kit(k, lang) for k in outros) + '</div>'
    if avanc:
        corpo += (f'<h2>{t["avancada"]}</h2><p class="mut">{t["avancada_txt"]}'
                  + (f' {t["textos_pt_alguns"]}' if (t["textos_pt"] and any(not tem_en(k) for k in avanc)) else '')
                  + '</p><div class="grade">'
                  + "".join(cartao_kit(k, lang) for k in avanc) + '</div>')
    corpo += (f'<details class="dentro"><summary>{t["dentro"]}</summary><p>{E(t["um_min_mais"])}</p>'
              f'<p>{E(t["dentro_votos"])}</p><p><a href="{REPO}/blob/main/PROTOCOLO.md">{t["como_funciona"]}</a> '
              f'<span class="mut">{t["spoiler"]}</span></p></details>')
    corpo += f'<p class="mut">{E(texto_movimento(lang, kits, entradas))}</p>'
    corpo += f'<p><a href="auditores/index.html">{t["auditores"]}</a></p>'
    return pagina(lang, 0, t["titulo"], corpo, "index.html")


def RAIZ_REL(lang):
    """Caminho relativo de uma página de kit até a raiz do site."""
    return "../../" + ("../" if lang == "en" else "")


def pasta_arq(k, lang):
    """Pasta dos arquivos do kit no site: arquivos/<kit>/ ou, na versão em inglês, arquivos/<kit>/en/."""
    return f'arquivos/{k["id"]}/' + ("en/" if (lang == "en" and tem_en(k)) else "")


def botoes(k, etapa, lang, tudo):
    r = RAIZ_REL(lang)
    arqs = kl(k, lang)[etapa]["arquivos"]
    if not arqs:
        return ""
    pa = pasta_arq(k, lang)
    h = '<div class="arquivos">'
    for a in arqs:
        nome = Path(a).name
        h += f'<a class="btn" href="{r}{E(pa)}{etapa}/{E(nome)}" download="{E(nome)}">↓ {E(nome)}</a>'
    h += f'</div><p><a class="btn sec" href="{r}{E(pa)}{E(k["id"])}-{etapa}.zip" download>{tudo}</a> <span class="mut">{T[lang]["zip"]}</span></p>'
    return h


def caixa_texto(idt, texto, rotulo, lang, src=None, grande=False):
    """Caixa com botão de copiar. Com src, o texto não vai no HTML: é carregado de src ao liberar a etapa."""
    t = T[lang]
    corpo = "" if src else E(texto)
    attr = f' data-src="{E(src)}"' if src else ""
    return (f'<button class="btn{" grande" if grande else ""}" data-ok="{t["copiado"]}" onclick="copiar(\'{idt}\',this)">{rotulo}</button>'
            f'<details><summary>{t["mostrar"]}</summary><textarea id="{idt}"{attr} readonly>{corpo}</textarea></details>')


def pag_kit(lang, k, cfg):
    t = T[lang]
    e = k["e"]
    corpo = (f'<p class="rot">{t["rotulo_avancada"]}</p>' if k.get("avancado") else '')
    corpo += f'<h1>{E(nome_kit(k, lang))}</h1>' + ("" if fidelidade_kit(k) else barra(k, lang))
    corpo += f'<p><b>{t["tempo"]}:</b> {E(k["tempo"][lang])}.</p><p>{requisito(k, lang)}</p>'
    if t["textos_pt"]:
        corpo += f'<p class="mut">{t["textos_en"] if tem_en(k) else t["textos_pt"]}</p>'
    kk = kl(k, lang)
    extra = f'<li>{E(k["cego_extra"][lang])}</li>' if k.get("cego_extra") else ''
    if k.get("colar_tudo"):
        corpo += (f'<div class="card"><h2 style="margin-top:0">{t["antes_tit"]}</h2><ul class="lim"><li>{t["antes_1"]}</li>'
                  f'<li>{t["antes_2"]}</li>{extra}' + (f'<li>{t["outra_lingua"]}</li>' if tem_en(k) else '') + f'<li>{t["antes_3_1b"] if k.get("etapa1b") else t["antes_3"]}</li><li>{t["antes_4"]}</li></ul></div>')
        corpo += f'<details class="dentro"><summary>{t["dentro"]}</summary>'
    else:
        corpo += '<div class="card">'
    corpo += (f'<h2 style="margin-top:0">{t["regras"]}</h2><ul class="lim"><li>{t["r_conta"]}</li>'
              f'<li>{t["r_antes"]}</li>{extra}<li>{t["r_py"] if k["python"] else (t["r_ler_1b"] if k.get("etapa1b") else t["r_ler"])}</li><li>{t["r_conhece"]}</li></ul>'
              f'<p>{E(k["voto"][lang])}</p>' + (f'<p class="aviso">{E(k["aviso"][lang])}</p>' if k.get("aviso") else '')
              + f'<p>{texto_falta(k, lang)} {texto_familia(k, lang)}</p>'
              + ('</details>' if k.get("colar_tudo") else '</div>'))
    corpo += '<ol class="passos">'
    if k.get("colar_tudo"):
        tudo = texto_tudo(k, lang)
        e_ = " e " if lang == "pt" else " and "
        arqs = e_.join(Path(a).name for a in kk["etapa1"]["arquivos"])
        fp = k.get("fonte_pdf")
        if fp:  # 13/12/2026: kit longo; a pessoa baixa o PDF da fonte aberta e anexa (a IA não navega)
            corpo += (f'<li><h2>{t["pdf_passo"]}</h2><p>{t["pdf_txt"]}</p>'
                      f'<a class="btn" href="{E(fp["link"])}" target="_blank" rel="noopener noreferrer">{t["pdf_link"]}</a>'
                      f'<p class="mut">{E(fp["link"])}</p><p><b>{t["pdf_onde"]}:</b> {E(fp["onde"])}</p>'
                      f'<p class="aviso">{E(t["pdf_falta"].format(falta=fp["falta"]))}</p></li>')
        # desvio D1 da LTS-01 (14/12/2026): o trecho da OEIS vai colado antes do .lean
        oeis = any("-OEIS-" in Path(a).name for a in kk["etapa1"]["arquivos"])
        corpo += (f'<li><h2>{t["tudo_passo"]}</h2><p>{t["tudo_txt_pdf"] if fp else t["tudo_txt"]}</p>'
                  + (f'<p>{t["tudo_oeis"]}</p>' if oeis else '') +
                  f'{caixa_texto("textotudo", tudo, t["tudo_btn"], lang, grande=True)}'
                  f'<p class="mut">{t["tudo_tam"].format(n=round(len(tudo) / 1000), arqs=E(arqs))}</p>'
                  f'<details><summary>{t["tudo_alt"]}</summary>{botoes(k, "etapa1", lang, t["baixar_tudo"])}'
                  f'<p>{t["passo2_txt"]}</p>{caixa_texto("texto1", ler_texto(kk["etapa1"]["texto"]), t["copiar"], lang)}</details></li>')
    else:
        corpo += f'<li><h2>{t["passo1"]}</h2><p>{t["passo1_txt"]}</p>{botoes(k, "etapa1", lang, t["baixar_tudo"])}</li>'
        corpo += f'<li><h2>{t["passo2"]}</h2><p>{t["passo2_txt"]}</p>{caixa_texto("texto1", ler_texto(kk["etapa1"]["texto"]), t["copiar"], lang)}</li>'
    if kk.get("etapa1b"):
        corpo += (f'<li><h2>{t["passo1b"]}</h2><p class="aviso">{t["passo1b_txt"]}</p>'
                  f'{caixa_texto("texto1b", ler_texto(kk["etapa1b"]["texto"]), t["copiar1b"], lang)}</li>')
    tem2 = bool(kk["etapa2"]["arquivos"])
    corpo += (f'<li><h2>{t["passo3"]}</h2><p class="aviso">{t["passo3_trava"]}</p>'
              f'<button class="btn sec" data-q="{t['confirma']}" data-erro="{t['erro_texto2']}" onclick="liberar(this)">{t["liberar"]}</button>'
              f'<div id="etapa2" hidden><p>{t["passo3_txt"] if tem2 else t["passo3_txt_sem"]}</p>'
              f'{botoes(k, "etapa2", lang, t["baixar_tudo2"])}'
              f'{caixa_texto("texto2", "", t["copiar2"], lang, src=RAIZ_REL(lang) + pasta_arq(k, lang) + "texto2.txt")}'
              f'<p class="mut"><a href="{REPO}/blob/main/{E(kk["roteiro"])}">{t["roteiro_en"] if (lang == "en" and tem_en(k)) else t["roteiro"]}</a></p></div></li>')
    f_cfg = cfg["formulario"]
    url = f_cfg.get(f"url_{lang}") or f_cfg.get("url_pt") or ""
    nota_form = t["form_so_pt"] if (lang == "en" and url and not f_cfg.get("url_en")) else ""
    form = (f'<a class="btn" href="{E(url)}" target="_blank" rel="noopener">{t["form"]}</a>'
            + (f'<p class="mut">{nota_form}</p>' if nota_form else '') if url
            else f'<p class="aviso">{t["form_prov"]}</p><a class="btn sec" href="{REPO}/issues/new?title=Auditoria%20{E(k["id"])}" target="_blank" rel="noopener">{t["issue"]}</a>')
    corpo += (f'<li><h2>{t["passo4"]}</h2><p>{t["passo4_txt"]}</p><p>{E(t["link_avisos"])}</p><p class="mut">Kit: <b>{E(k["id"])}</b></p>{form}'
              f'<p class="mut">{t["entrega_txt"]}</p></li></ol>')
    corpo += f'<h2>{t["ja_auditou"]} ({E(e["id"])})</h2>{creditos(e, lang)}'
    return pagina(lang, 2, nome_kit(k, lang), corpo, f'kit/{k["id"]}/index.html', github=False)


def pag_auditores(lang, entradas):
    t = T[lang]
    corpo = f'<h1>{t["pag_auditores"]}</h1><p><b>{E(t["aud_conhece"])}</b></p><p>{t["aud_intro"]}</p>'
    for nome, e in entradas.items():
        if not externas(e):
            continue
        tit = e["en"]["titulo"] if lang == "en" else e["titulo"]
        corpo += f'<h2>{E(nome)}: {E(tit)}</h2>{creditos(e, lang)}'
    corpo += f'<p class="mut">{t["aud_lista"]} <a href="{REPO}/blob/main/AUDITORES.md">AUDITORES.md</a> / entries/*.yaml. {t["spoiler"]}</p>'
    return pagina(lang, 1, t["pag_auditores"], corpo, "auditores/index.html")


# ---------------------------------------------------------------- saída

KITS_LTS01 = ESTUDOS_GERADOS["LTS-01"]["id"]


def carregar_cfg() -> dict:
    """site/kits.yaml + os kits gerados pelos geradores dos estudos de fidelidade (site/kits-lts01.yaml desde
    09/12/2026; site/kits-pap01.yaml desde 09/12/2026, noite). De cada arquivo gerado só entram kits do estudo dele;
    e o site/kits.yaml não pode trazer kit desses estudos (só o gerador os cria)."""
    cfg = yaml.safe_load((RAIZ / "site" / "kits.yaml").read_text(encoding="utf-8"))
    for k in cfg["kits"]:
        if fidelidade_kit(k):
            raise SystemExit(f"site/kits.yaml: kit {k.get('id')!r} da {k['entrada']} só pode vir do gerador")
    for ent, est in ESTUDOS_GERADOS.items():
        gerado = RAIZ / est["yaml"]
        if not gerado.is_file():
            continue
        extra = (yaml.safe_load(gerado.read_text(encoding="utf-8")) or {}).get("kits") or []
        for k in extra:
            if not est["id"].fullmatch(str(k.get("id", ""))) or k.get("entrada") != ent:
                raise SystemExit(f"{est['yaml']}: kit fora da {ent}: {k.get('id')!r}")
        cfg["kits"] = list(cfg["kits"]) + extra
    return cfg


def imprimir_recibo(kid: str, lang: str = "pt") -> int:
    """Valores esperados do RECIBO de um kit com colar_tudo, para conferir uma entrega (AUDITAR, item 8).
    Com 'en', os do RECEIPT da versão em inglês (código FAROS-<kit>-EN-)."""
    cfg = carregar_cfg()
    k = next(x for x in cfg["kits"] if x["id"] == kid)
    if lang == "en" and not tem_en(k):
        raise SystemExit(f"{kid}: sem versão em inglês")
    r = recibo(k, lang)
    print(f"código do kit = {r['codigo']}\ncódigo de fim = {r['fim']}\nlinhas do arquivo {r['arquivo']} = {r['n_linhas']}")
    for na, a, nb, b in r["pares"]:
        print(f"depois da linha {na} ({a.strip()}) vem a linha {nb} = {b}")
    return 0


def main() -> int:
    if len(sys.argv) > 2 and sys.argv[1] == "--recibo":
        return imprimir_recibo(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "pt")
    saida = Path(sys.argv[1] if len(sys.argv) > 1 else RAIZ / "_site")
    if saida.exists():
        shutil.rmtree(saida)
    cfg = carregar_cfg()
    checar_cfg(cfg)
    entradas = carregar_entradas()
    kits = montar(entradas, cfg)

    def escrever(rel: str, conteudo: str):
        p = saida / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(conteudo, encoding="utf-8")

    for k in kits:
        if k.get("sem_kit"):
            continue
        for etapa in ("etapa1", "etapa2"):
            arqs = k[etapa]["arquivos"]
            if not arqs:
                continue
            pasta = saida / "arquivos" / k["id"] / etapa
            pasta.mkdir(parents=True, exist_ok=True)
            with zipfile.ZipFile(saida / "arquivos" / k["id"] / f"{k['id']}-{etapa}.zip", "w", zipfile.ZIP_DEFLATED) as z:
                for a in arqs:
                    real = caminho_seguro(a, f"{k['id']}/{etapa}")  # confere de novo na hora de copiar
                    shutil.copyfile(real, pasta / Path(a).name)
                    z.write(real, Path(a).name)
        if tem_en(k):
            for etapa in ("etapa1", "etapa2"):
                arqs = k["en"][etapa]["arquivos"]
                if not arqs:
                    continue
                pasta = saida / "arquivos" / k["id"] / "en" / etapa
                pasta.mkdir(parents=True, exist_ok=True)
                with zipfile.ZipFile(saida / "arquivos" / k["id"] / "en" / f"{k['id']}-{etapa}.zip", "w", zipfile.ZIP_DEFLATED) as z:
                    for a in arqs:
                        real = caminho_seguro(a, f"{k['id']}/en/{etapa}")
                        shutil.copyfile(real, pasta / Path(a).name)
                        z.write(real, Path(a).name)
            escrever(f"arquivos/{k['id']}/en/texto2.txt", texto_ultimo(k, "en"))
        # O Texto 2 fica fora do HTML da página: só é carregado depois da confirmação da etapa 1.
        escrever(f"arquivos/{k['id']}/texto2.txt", texto_ultimo(k))
    for lang, pre in (("pt", ""), ("en", "en/")):
        escrever(pre + "index.html", pag_inicio(lang, kits, entradas, cfg))
        escrever(pre + "auditores/index.html", pag_auditores(lang, entradas))
        if leituras_abertas(cfg):
            escrever(pre + "divergencias/index.html", pag_divergencias(lang, cfg))
        for k in kits:
            if not k.get("sem_kit"):
                escrever(f"{pre}kit/{k['id']}/index.html", pag_kit(lang, k, cfg))
    for orig, dest in (("marca/svg/favicon.svg", "favicon.svg"), ("marca/png/favicon-32.png", "favicon-32.png"),
                       ("marca/png/apple-touch-icon-180.png", "apple-touch-icon.png")):
        shutil.copyfile(RAIZ / orig, saida / dest)
    (saida / ".nojekyll").write_text("")
    print(f"site gerado em {saida}: {len(kits)} auditorias abertas")
    return 0


# Leituras abertas (15/12/2026; PAP-01 D8, LTS-01 D5). Promessa pública = a do item (10) dos desvios, sem acréscimo.
T["pt"].update({
    "la_lead": "Leituras abertas: sem voto e sem placar. Quem quiser lê com a própria IA e aponta, com o trecho exato, onde o enunciado em Lean e o original podem dizer coisas diferentes. Em até 7 dias depois do fechamento, as leituras são publicadas (de um link que não abriu no recebimento, sem PDF nem print, só o registro de que chegou), com o seu nome só se você autorizar; antes, removemos nome, e-mail, telefone e dados de terceiros, mas a checagem é manual e pode falhar, e você pode pedir remoção a qualquer momento (farosscience@gmail.com). Quem retirar o consentimento antes do fechamento não tem a leitura publicada. Não coloque dados pessoais na conversa. Não achar diferença não quer dizer que o enunciado esteja certo.",
    "la_janela": "Janela de leitura: de {ini} a {fim} (UTC). Até três itens entram no piloto, escolhidos por regra fixa entre os dois estudos; os outros não entram neste piloto.",
    "la_div": "Registro de divergências",
    "la_div_lead": "Cada proposta registrada no formato pedido no kit, como foi enviada (salvo dado pessoal removido, marcado), com o estado de cada uma. Uma divergência citada fora desse formato fica na leitura publicada, mas não entra neste registro nem na fila. Fundamentação e revisões existem para as concluídas; as não investigadas aparecem só com o texto como enviado. Nenhum número aqui decide se um enunciado é fiel.",
    "la_div_dims": "Estado: não investigada, em investigação ou concluída. Resultado (só quando concluída): confirmada, rejeitada ou inconclusiva. Força: argumentada ou formalmente demonstrada (com as premissas declaradas). Contestação: qualquer pessoa pode contestar e pedir reabertura; o histórico nunca é apagado.",
    "la_div_vazio": "Nenhuma divergência registrada até agora. As leituras são publicadas em até 7 dias depois do fechamento da janela; depois disso, pela regra, um registro vazio quer dizer que nenhuma leitura publicada trouxe proposta no formato pedido no kit.",
    "la_dims": {"estado": "estado", "resultado": "resultado", "forca": "força", "contestacao": "contestação",
                "contestada": "contestada", "nenhuma": "nenhuma", "conversa": "conversa", "marcas": "marcas"},
    "la_promessa": "Em até 7 dias depois do fechamento, o Faros publica o que recebeu na janela, com o nome do leitor só se ele autorizar, exceto o conteúdo de quem retirou o consentimento antes do fechamento; de uma entrega cujo link não abriu no recebimento e que não tem PDF nem print, publica-se só a linha do registro de recebimentos, marcada `link_nao_abre`, sem conteúdo de leitura. Antes de publicar, remove nome, e-mail, telefone e dados de terceiros; a checagem é manual e pode falhar, e qualquer pessoa pode pedir remoção a qualquer momento (farosscience@gmail.com), pedido que é atendido e registrado. Publica também um registro de cada proposta de divergência registrada no formato pedido no kit, com o estado de cada uma; uma divergência citada fora desse formato fica na leitura publicada, mas não vira item do registro nem entra na fila. A fundamentação e as revisões existem para as divergências concluídas; as não investigadas aparecem só com o texto como enviado. Não declara nenhum enunciado fiel, não estima taxa de erro e não garante a independência dos leitores, a unicidade das pessoas, a completude do que foi recebido nem a correção das conclusões editoriais, que podem ser contestadas e reabertas.",
})
T["en"].update({
    "la_lead": "Open readings: no vote and no scoreboard. Anyone can read with their own AI and point out, with the exact excerpt, where the Lean statement and the original may say different things. Within 7 days after closing, readings are published (for a link that did not open on receipt, with no PDF or screenshot, only the record that it arrived), with your name only if you allow it; before that, we remove names, emails, phone numbers and third-party data, but the check is manual and can fail, and you can ask for removal at any time (farosscience@gmail.com). Anyone who withdraws consent before closing does not have their reading published. Do not put personal data in the conversation. Not finding a difference does not mean the statement is right.",
    "la_janela": "Reading window: from {ini} to {fim} (UTC). Up to three items are in the pilot, chosen by a fixed rule from the two studies; the others are not in this pilot.",
    "la_div": "Divergence register",
    "la_div_lead": "Each proposal recorded in the format the kit asks for, as it was sent (except personal data removed, marked), with the status of each one. A divergence mentioned outside that format stays in the published reading but does not enter this register or the queue. Reasoning and reviews exist for concluded ones; those not investigated appear only with the text as sent. No number here decides whether a statement is faithful.",
    "la_div_dims": "Status: not investigated, under investigation or concluded. Result (only when concluded): confirmed, rejected or inconclusive. Strength: argued or formally demonstrated (with the premises stated). Challenge: anyone can challenge and ask for reopening; the history is never deleted.",
    "la_div_vazio": "No divergence recorded so far. Readings are published within 7 days after the window closes; after that, under the rules, an empty register means no published reading contained a proposal in the format the kit asks for.",
    "la_dims": {"estado": "status", "resultado": "result", "forca": "strength", "contestacao": "challenge",
                "contestada": "challenged", "nenhuma": "none", "conversa": "chat", "marcas": "marks"},
    "la_promessa": "Within 7 days after closing, Faros publishes what it received in the window, with the reader's name only if they allow it, except the content of anyone who withdrew consent before closing; for a delivery whose link did not open on receipt and that has no PDF or screenshot, only its line in the receipt register is published, marked `link_nao_abre`, with no reading content. Before publishing, it removes names, emails, phone numbers and third-party data; the check is manual and can fail, and anyone can ask for removal at any time (farosscience@gmail.com), a request that is carried out and recorded. It also publishes a register of each divergence proposal recorded in the format the kit asks for, with the status of each; a divergence mentioned outside that format stays in the published reading but does not become a register item or enter the queue. Reasoning and reviews exist for concluded divergences; those not investigated appear only with the text as sent. It declares no statement faithful, estimates no error rate, and does not guarantee the independence of readers, that each reader is a distinct person, that everything received is complete, or that the editorial conclusions are correct; they can be challenged and reopened.",
})


if __name__ == "__main__":
    sys.exit(main())
