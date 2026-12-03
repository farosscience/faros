#!/usr/bin/env python3
"""Gera o site estático do Faros (porta de entrada para auditar) em _site/.

Fonte da verdade: entries/*.yaml (progresso, quem auditou) e os arquivos dos kits.
O que não está nos YAML (arquivos de cada etapa, tempo estimado) fica em site/kits.yaml.
Os créditos usam as mesmas funções que geram AUDITORES.md (scripts/validate.py).

Uso: python scripts/gerar_site.py [pasta_de_saida]
"""
from __future__ import annotations

import html
import re
import shutil
import unicodedata
import sys
import zipfile
from pathlib import Path

import yaml

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as v  # noqa: E402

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


def checar_cfg(cfg: dict) -> None:
    """Confere o kits.yaml antes de gerar qualquer página."""
    for lang in ("pt", "en"):
        url = (cfg.get("formulario") or {}).get(f"url_{lang}") or ""
        if url and not url.startswith(FORM_OK):
            raise SystemExit(f"kits.yaml: url_{lang} precisa começar com {FORM_OK}")
    for k in cfg["kits"]:
        if not ID_KIT.fullmatch(str(k.get("id", ""))):
            raise SystemExit(f"kits.yaml: id de kit inválido: {k.get('id')!r}")
        if k.get("sem_kit"):
            continue
        for etapa in ("etapa1", "etapa2"):
            for a in k[etapa]["arquivos"]:
                caminho_seguro(a, f"{k['id']}/{etapa}")
            if "arquivo" in k[etapa]["texto"]:
                caminho_seguro(k[etapa]["texto"]["arquivo"], f"{k['id']}/{etapa}/texto")
        caminho_seguro(k["roteiro"].split("#")[0], f"{k['id']}/roteiro")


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


def externas(e: dict) -> list[dict]:
    return [a for a in e["auditorias"] if a.get("operada_pelo_autor") is False and v.nome_auditor(a)]


# ---------------------------------------------------------------- textos fixos

T = {
    "pt": {
        "lang": "pt-BR", "outro": "en", "outro_nome": "English",
        "tema": "Tema", "tema_r": "◐ Tema auto|☀ Claro|☾ Escuro",
        "titulo": "Faros: auditar com um assistente de IA",
        "sobre": [
            "O Faros é um catálogo aberto de perguntas científicas, cada uma com um critério, escrito antes, do que contaria como resposta.",
            "Para cada afirmação ficam registrados a evidência, o que já foi tentado e falhou, e quem conferiu.",
            "Uma afirmação só sobe de nível quando pessoas de fora refazem ou conferem o trabalho com o próprio assistente de IA (ChatGPT, Gemini ou Claude), sem ver o resultado antes. No piloto, os auditores até agora foram pessoas convidadas que conhecem o autor; qualquer pessoa pode auditar.",
        ],
        "voce_faz": "O que você faz: baixa alguns arquivos, cola dois textos prontos numa conversa nova do seu assistente, ele refaz o trabalho, e você manda o link da conversa. Não precisa saber programar.",
        "resolvidas": "Perguntas resolvidas até hoje: {n} de {t}.",
        "acao": "A auditoria com mais votos até agora",
        "votos": "{n} de {q} votos cegos",
        "falta": "Falta {k} voto cego para completar {q}. Três votos iguais decidem; se houver divergência, são precisos mais 2 auditores.",
        "faltam": "Faltam {k} votos cegos para completar {q}. Três votos iguais decidem; se houver divergência, são precisos mais 2 auditores.",
        "tempo": "Tempo estimado",
        "precisa_py": "Precisa de um assistente que execute código Python (ChatGPT, Claude ou Gemini; os limites de cada um variam).",
        "precisa_ler": "Não precisa programar nem executar código: o assistente só lê.",
        "familia": "Os votos que já contam usaram {fams}. Modelos parecidos tendem a errar juntos, por isso um voto com {outras} é o mais útil. Qualquer um dos três vale.",
        "familia_nenhuma": "Ainda não há voto que conte. Qualquer um dos três assistentes vale.",
        "comecar": "Começar",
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
        "passo3": "Depois, copie o Texto 2",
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
        "r_conta": "Use a sua própria conta do assistente, numa conversa nova. Se esta conta já conversou com este assistente sobre o Faros (conta qualquer auditoria anterior do Faros, ou ter falado do projeto ou do autor), desligue a memória antes de começar, sem apagar conversas: no Claude, nas configurações, desligue “Gerar memória a partir dos chats” e “Buscar e consultar chats”; no ChatGPT, desligue “Memória” e “Consultar histórico de chats”; em outro assistente, as opções equivalentes, se houver. Religue depois de terminar e compartilhar. Se é a primeira vez que fala do Faros com ele, pode deixar como está. Em todo caso, não rode dentro de um Projeto do assistente nem com instruções personalizadas que falem do Faros. Se já havia conversa sobre o Faros e a memória ou o histórico estavam ligados, ou se isso não for respondido, o voto não conta como cego. Não use chat temporário: ele costuma não gerar link, e sem o link da conversa compartilhada a entrega não conta.",
        "r_antes": "Nesta conversa, não fale do Faros antes de colar o Texto 1, não abra o repositório e não leia o resultado de outras auditorias antes de terminar.",
        "r_py": "Deixe a execução de código ligada. Desligue a busca na web, se houver a opção.",
        "r_ler": "Desligue a busca na web e a execução de código, se houver essas opções.",
        "r_conhece": "Conhecer o autor não impede a auditoria: só diga no formulário. Diga também se já tinha conversado sobre o Faros com o assistente; o formulário pergunta.",
        "textos_pt": "",
        "erro_texto2": "Não foi possível carregar o Texto 2. Recarregue a página e tente de novo.",
        "roteiro": "Roteiro completo (para quem aplica; abra só depois de entregar)",
        "pergunta": "Pergunta",
        "ja_auditou": "Já auditaram esta pergunta (em qualquer afirmação)",
        "ninguem": "Ninguém de fora ainda.",
        "conta": "voto conta", "nao_conta": "registrada, não vota",
        "pag_auditores": "Auditores",
        "aud_intro": "Pessoas de fora do projeto que auditaram trabalho do catálogo com um assistente de IA. Todas foram convidadas e conhecem o autor. \"Registrada, não vota\": a auditoria fica no registro, mas não conta para o quórum (o motivo está na entrada). O nome entra aqui depois que a entrega é conferida.",
        "aud_lista": "Lista gerada de",
        "entrega_titulo": "Entregar uma auditoria",
        "entrega_txt": "Depois do envio, a entrega é conferida (o link da conversa é aberto: sem link que abra, não conta; as duas etapas na ordem, condições do voto cego). Conferida, ela entra no registro da pergunta e o seu nome, apelido ou \"anônimo\" entra na lista de auditores. Nenhum dado de contato é publicado.",
        "rodape": "Textos: CC BY 4.0. Código: Apache-2.0.",
    },
    "en": {
        "lang": "en", "outro": "pt", "outro_nome": "Português",
        "tema": "Theme", "tema_r": "◐ Theme auto|☀ Light|☾ Dark",
        "titulo": "Faros: audit with an AI assistant",
        "sobre": [
            "Faros is an open catalog of scientific questions, each with a criterion, written in advance, for what would count as an answer.",
            "For each claim it records the evidence, what has been tried and failed, and who checked it.",
            "A claim only moves up a level when outside people redo or check the work with their own AI assistant (ChatGPT, Gemini or Claude), without seeing the result first. In the pilot, auditors so far have been invited people who know the author; anyone can audit.",
        ],
        "voce_faz": "What you do: download a few files, paste two ready-made texts into a new chat with your assistant, it redoes the work, and you send the chat link. No programming needed.",
        "resolvidas": "Questions resolved so far: {n} of {t}.",
        "acao": "The audit with the most votes so far",
        "votos": "{n} of {q} blind votes",
        "falta": "{k} more blind vote is needed to reach {q}. Three matching votes decide; if they disagree, 2 more auditors are needed.",
        "faltam": "{k} more blind votes are needed to reach {q}. Three matching votes decide; if they disagree, 2 more auditors are needed.",
        "tempo": "Estimated time",
        "precisa_py": "Needs an assistant that runs Python code (ChatGPT, Claude or Gemini; each has different limits).",
        "precisa_ler": "No programming or code execution: the assistant only reads.",
        "familia": "The votes that already count used {fams}. Similar models tend to make the same mistakes, so a vote with {outras} is the most useful. Any of the three counts.",
        "familia_nenhuma": "No vote counts yet. Any of the three assistants counts.",
        "comecar": "Start",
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
        "passo3": "Then copy Text 2",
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
        "r_ler": "Turn web search and code execution off, if there are those options.",
        "r_conhece": "Knowing the author does not rule you out: just say so in the form. Also say whether you had talked about Faros with the assistant before; the form asks.",
        "erro_texto2": "Could not load Text 2. Reload the page and try again.",
        "textos_pt": "The texts and files are in Portuguese. Paste them unchanged: the assistants handle them well, and the answer can come in any language.",
        "roteiro": "Full script (for whoever runs it, in Portuguese; open only after you submit)",
        "pergunta": "Question",
        "ja_auditou": "Already audited this question (any claim)",
        "ninguem": "No outside auditor yet.",
        "conta": "vote counts", "nao_conta": "recorded, does not vote",
        "pag_auditores": "Auditors",
        "aud_intro": "People outside the project who audited catalog work with an AI assistant. All were invited and know the author. \"Recorded, does not vote\": the audit stays in the record but does not count toward quorum (the reason is in the entry). A name is added here after the submission is checked.",
        "aud_lista": "List generated from",
        "entrega_titulo": "Submit an audit",
        "entrega_txt": "After you submit, the audit is checked (the chat link is opened: no working link, no count; both steps in order, blind-vote conditions). Once checked, it goes into the question's record and your name, nickname or \"anonymous\" goes into the auditors list. No contact data is published.",
        "rodape": "Texts: CC BY 4.0. Code: Apache-2.0.",
    },
}

CSS = """
:root{--fg:#1b1f24;--mut:#57606a;--bg:#fff;--card:#f6f8fa;--bd:#d0d7de;--ac:#0b5cad;--ok:#1a7f37;color-scheme:light}
:root[data-tema=escuro]{--fg:#e6edf3;--mut:#9da7b3;--bg:#0d1117;--card:#161b22;--bd:#30363d;--ac:#58a6ff;--ok:#3fb950;color-scheme:dark}
@media (prefers-color-scheme:dark){:root:not([data-tema=claro]){--fg:#e6edf3;--mut:#9da7b3;--bg:#0d1117;--card:#161b22;--bd:#30363d;--ac:#58a6ff;--ok:#3fb950;color-scheme:dark}}
.tema{font:inherit;font-size:.9rem;margin-left:auto;background:transparent;color:var(--fg);border:1px solid var(--bd);border-radius:8px;padding:.45rem .7rem;cursor:pointer}
.btn{color:#fff}:root[data-tema=escuro] .btn:not(.sec){color:#0d1117}
@media (prefers-color-scheme:dark){:root:not([data-tema=claro]) .btn:not(.sec){color:#0d1117}}
*{box-sizing:border-box}
body{margin:0;font:17px/1.55 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:var(--fg);background:var(--bg)}
main{max-width:52rem;margin:0 auto;padding:1rem 1.25rem 3rem}
header{display:flex;justify-content:space-between;align-items:center;gap:1rem;flex-wrap:wrap;max-width:52rem;margin:0 auto;padding:.75rem 1.25rem;border-bottom:1px solid var(--bd)}
header a{color:var(--fg);text-decoration:none}.marca{font-weight:700;font-size:1.15rem}
nav{display:flex;gap:.25rem 1rem;flex-wrap:wrap;font-size:.95rem}nav a{display:inline-block;padding:.6rem .2rem}
a{color:var(--ac)}h1{font-size:1.6rem;line-height:1.25}h2{font-size:1.25rem;margin-top:2rem}
.card{background:var(--card);border:1px solid var(--bd);border-radius:10px;padding:1rem 1.1rem;margin:1rem 0}
.destaque{border:2px solid var(--ac)}
.grade{display:grid;gap:1rem;grid-template-columns:repeat(auto-fit,minmax(15rem,1fr))}
.grade .card{margin:0}
.mut{color:var(--mut);font-size:.93rem}
.prog{font-weight:700}
.barra{height:8px;background:var(--bd);border-radius:4px;overflow:hidden;margin:.4rem 0}
.barra span{display:block;height:100%;background:var(--ac)}
.btn{display:inline-block;padding:.65rem 1rem;border-radius:8px;border:1px solid var(--ac);background:var(--ac);color:#fff;text-decoration:none;font:inherit;font-weight:600;cursor:pointer;margin:.25rem .4rem .25rem 0}
.btn.sec{background:transparent;color:var(--ac)}
.arquivos{display:flex;flex-wrap:wrap;gap:.25rem;margin:.5rem 0}
ol.passos{padding-left:0;list-style:none;counter-reset:p}
ol.passos>li{counter-increment:p;position:relative;padding:1rem 1rem 1rem 3.4rem;margin:1rem 0;background:var(--card);border:1px solid var(--bd);border-radius:10px}
ol.passos>li::before{content:counter(p);position:absolute;left:1rem;top:1rem;width:1.8rem;height:1.8rem;border-radius:50%;background:var(--ac);color:#fff;font-weight:700;display:flex;align-items:center;justify-content:center}
ol.passos h2{margin:0 0 .5rem;font-size:1.15rem}
textarea{width:100%;min-height:12rem;font:13px/1.4 ui-monospace,Menlo,Consolas,monospace;color:var(--fg);background:var(--bg);border:1px solid var(--bd);border-radius:8px;padding:.6rem}
details summary{cursor:pointer;color:var(--ac);margin:.4rem 0}
[hidden]{display:none!important}
.aviso{border-left:4px solid #bf8700;padding:.4rem .8rem;background:var(--card)}
ul.lim{padding-left:1.2rem}
footer{max-width:52rem;margin:0 auto;padding:1rem 1.25rem 2rem;color:var(--mut);font-size:.85rem;border-top:1px solid var(--bd)}
@media (min-width:48rem){body{font-size:16px}h1{font-size:1.9rem}}
"""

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


def pagina(lang: str, prof: int, titulo: str, corpo: str, alt: str, github: bool = True) -> str:
    """prof = quantos níveis abaixo da raiz da língua; alt = caminho da mesma página na outra língua."""
    t = T[lang]
    base = "../" * prof + ("../" if lang == "en" else "")  # raiz do site
    raiz_lang = base + ("en/" if lang == "en" else "")
    outro = base + ("en/" if t["outro"] == "en" else "") + alt
    return f"""<!doctype html>
<html lang="{t['lang']}"><head><meta charset="utf-8">
<link rel="icon" href="data:,"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(titulo)}</title><meta name="description" content="{E(t['sobre'][0])}">
<script>try{{var t=localStorage.getItem("faros-tema");if(t)document.documentElement.dataset.tema=t}}catch(e){{}}</script>
<style>{CSS}</style></head><body>
<header><a class="marca" href="{raiz_lang}index.html">Faros</a>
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
        af = next(a for a in e["afirmacoes"] if a["id"] == k["afirmacao"])
        votos = v.votos_validos(af, auds)
        fams = sorted({FAMILIA.get((a.get("agente") or {}).get("provedor"), "?") for a in votos})
        kits.append({**k, "ordem": i, "e": e, "votos": len(votos), "lista_votos": votos, "fams": fams})
    abertos = [k for k in kits if k.get("sem_kit") or v.decisao(k["lista_votos"]) is None]
    return sorted(abertos, key=lambda k: (k.get("sem_kit", False), -k["votos"], k["ordem"]))


def nome_kit(k: dict, lang: str) -> str:
    e = k["e"]
    tit = e["en"]["titulo"] if lang == "en" else e["titulo"]
    claim = "claim" if lang == "en" else "afirmação"
    return f"{e['id']}, {claim} {k['afirmacao']}: {tit}"


def texto_familia(k: dict, lang: str) -> str:
    t = T[lang]
    if not k["fams"]:
        return t["familia_nenhuma"]
    outras = [f for f in ("ChatGPT", "Gemini", "Claude") if f not in k["fams"]]
    sep = " ou " if lang == "pt" else " or "
    e_ = " e " if lang == "pt" else " and "
    return t["familia"].format(fams=e_.join(k["fams"]), outras=sep.join(outras))


def texto_falta(k: dict, lang: str) -> str:
    t = T[lang]
    falta = max(QUORUM - k["votos"], 1)
    return (t["falta"] if falta == 1 else t["faltam"]).format(k=falta, q=QUORUM)


def barra(k: dict, lang: str) -> str:
    pct = min(100, int(100 * k["votos"] / QUORUM))
    return (f'<div class="prog">{T[lang]["votos"].format(n=k["votos"], q=QUORUM)}</div>'
            f'<div class="barra" role="img" aria-label="{k["votos"]}/{QUORUM}"><span style="width:{pct}%"></span></div>')


def creditos(e: dict, lang: str) -> str:
    t = T[lang]
    validos = v.votos_validos_da_entrada(e)
    itens = []
    for a in externas(e):
        afs = [f["id"] for f in e["afirmacoes"] if a["id"] in f.get("auditorias", [])]
        modelo = (a.get("agente") or {}).get("modelo", "")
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


def pag_inicio(lang, kits, entradas):
    t = T[lang]
    n_res = sum(e["estado"] == "resolvida" for e in entradas.values())
    corpo = f"<h1>Faros</h1>" + "".join(f"<p>{E(s)}</p>" for s in t["sobre"])
    corpo += f'<p><b>{t["voce_faz"]}</b></p>' + (f'<p class="mut">{t["textos_pt"]}</p>' if t["textos_pt"] else '')
    corpo += f'<p class="mut">{t["resolvidas"].format(n=n_res, t=len(entradas))}</p>'
    top, resto = kits[0], kits[1:]
    # Opção leve: o primeiro kit marcado "leve" (sem código) que não seja o destaque.
    leve = next((k for k in resto if k.get("leve") and not k.get("sem_kit")), None)
    if leve:
        resto = [k for k in resto if k is not leve]
    corpo += f'<h2>{t["acao"]}</h2><div class="grade"><div class="card destaque"><h3>{E(nome_kit(top, lang))}</h3>{barra(top, lang)}'
    corpo += f'<p>{texto_falta(top, lang)}</p><p><b>{t["tempo"]}:</b> {E(top["tempo"][lang])}.</p>'
    corpo += f'<p>{requisito(top, lang)}</p><p>{texto_familia(top, lang)}</p>'
    corpo += f'<a class="btn" href="kit/{E(top["id"])}/index.html">{t["comecar"]}</a></div>'
    if leve:
        corpo += (f'<div class="card"><p class="prog">{t["leve"]}</p><h3>{E(nome_kit(leve, lang))}</h3>{barra(leve, lang)}'
                  f'<p>{texto_falta(leve, lang)}</p><p><b>{t["tempo"]}:</b> {E(leve["tempo"][lang])}.</p>'
                  f'<p>{requisito(leve, lang)}</p>'
                  f'<a class="btn sec" href="kit/{E(leve["id"])}/index.html">{t["comecar"]}</a></div>')
    corpo += '</div>'
    corpo += f'<h2>{t["outras"]}</h2><div class="grade">'
    for k in resto:
        corpo += f'<div class="card"><h3>{E(nome_kit(k, lang))}</h3>{barra(k, lang)}<p>{texto_falta(k, lang)}</p>'
        if k.get("sem_kit"):
            corpo += f'<p class="mut">{t["sem_kit"]}</p></div>'
        else:
            corpo += (f'<p class="mut">{t["tempo"]}: {E(k["tempo"][lang])}. '
                      f'{requisito(k, lang)}</p>'
                      f'<a class="btn sec" href="kit/{E(k["id"])}/index.html">{t["comecar"]}</a></div>')
    corpo += f'</div><p><a href="auditores/index.html">{t["auditores"]}</a> · <a href="{REPO}/blob/main/PROTOCOLO.md">{t["como_funciona"]}</a> <span class="mut">{t["spoiler"]}</span></p>'
    return pagina(lang, 0, t["titulo"], corpo, "index.html")


def RAIZ_REL(lang):
    """Caminho relativo de uma página de kit até a raiz do site."""
    return "../../" + ("../" if lang == "en" else "")


def botoes(k, etapa, lang, tudo):
    r = RAIZ_REL(lang)
    arqs = k[etapa]["arquivos"]
    if not arqs:
        return ""
    h = '<div class="arquivos">'
    for a in arqs:
        nome = Path(a).name
        h += f'<a class="btn" href="{r}arquivos/{E(k["id"])}/{etapa}/{E(nome)}" download="{E(nome)}">↓ {E(nome)}</a>'
    h += f'</div><p><a class="btn sec" href="{r}arquivos/{E(k["id"])}/{E(k["id"])}-{etapa}.zip" download>{tudo}</a> <span class="mut">{T[lang]["zip"]}</span></p>'
    return h


def caixa_texto(idt, texto, rotulo, lang, src=None):
    """Caixa com botão de copiar. Com src, o texto não vai no HTML: é carregado de src ao liberar a etapa."""
    t = T[lang]
    corpo = "" if src else E(texto)
    attr = f' data-src="{E(src)}"' if src else ""
    return (f'<button class="btn" data-ok="{t["copiado"]}" onclick="copiar(\'{idt}\',this)">{rotulo}</button>'
            f'<details><summary>{t["mostrar"]}</summary><textarea id="{idt}"{attr} readonly>{corpo}</textarea></details>')


def pag_kit(lang, k, cfg):
    t = T[lang]
    e = k["e"]
    corpo = f'<h1>{E(nome_kit(k, lang))}</h1>{barra(k, lang)}<p>{texto_falta(k, lang)} {texto_familia(k, lang)}</p>'
    corpo += f'<p><b>{t["tempo"]}:</b> {E(k["tempo"][lang])}.</p><p>{requisito(k, lang)}</p>'
    if t["textos_pt"]:
        corpo += f'<p class="mut">{t["textos_pt"]}</p>'
    extra = f'<li>{E(k["cego_extra"][lang])}</li>' if k.get("cego_extra") else ''
    corpo += (f'<div class="card"><h2 style="margin-top:0">{t["regras"]}</h2><ul class="lim"><li>{t["r_conta"]}</li>'
              f'<li>{t["r_antes"]}</li>{extra}<li>{t["r_py"] if k["python"] else t["r_ler"]}</li><li>{t["r_conhece"]}</li></ul>'
              f'<p>{E(k["voto"][lang])}</p>' + (f'<p class="aviso">{E(k["aviso"][lang])}</p>' if k.get("aviso") else '') + '</div>')
    corpo += '<ol class="passos">'
    corpo += f'<li><h2>{t["passo1"]}</h2><p>{t["passo1_txt"]}</p>{botoes(k, "etapa1", lang, t["baixar_tudo"])}</li>'
    corpo += f'<li><h2>{t["passo2"]}</h2><p>{t["passo2_txt"]}</p>{caixa_texto("texto1", ler_texto(k["etapa1"]["texto"]), t["copiar"], lang)}</li>'
    tem2 = bool(k["etapa2"]["arquivos"])
    corpo += (f'<li><h2>{t["passo3"]}</h2><p class="aviso">{t["passo3_trava"]}</p>'
              f'<button class="btn sec" data-q="{t['confirma']}" data-erro="{t['erro_texto2']}" onclick="liberar(this)">{t["liberar"]}</button>'
              f'<div id="etapa2" hidden><p>{t["passo3_txt"] if tem2 else t["passo3_txt_sem"]}</p>'
              f'{botoes(k, "etapa2", lang, t["baixar_tudo2"])}'
              f'{caixa_texto("texto2", "", t["copiar2"], lang, src=RAIZ_REL(lang) + f"arquivos/{k['id']}/texto2.txt")}'
              f'<p class="mut"><a href="{REPO}/blob/main/{E(k["roteiro"])}">{t["roteiro"]}</a></p></div></li>')
    f_cfg = cfg["formulario"]
    url = f_cfg.get(f"url_{lang}") or f_cfg.get("url_pt") or ""
    nota_form = t["form_so_pt"] if (lang == "en" and url and not f_cfg.get("url_en")) else ""
    form = (f'<a class="btn" href="{E(url)}" target="_blank" rel="noopener">{t["form"]}</a>'
            + (f'<p class="mut">{nota_form}</p>' if nota_form else '') if url
            else f'<p class="aviso">{t["form_prov"]}</p><a class="btn sec" href="{REPO}/issues/new?title=Auditoria%20{E(k["id"])}" target="_blank" rel="noopener">{t["issue"]}</a>')
    corpo += (f'<li><h2>{t["passo4"]}</h2><p>{t["passo4_txt"]}</p><p class="mut">Kit: <b>{E(k["id"])}</b></p>{form}'
              f'<p class="mut">{t["entrega_txt"]}</p></li></ol>')
    corpo += f'<h2>{t["ja_auditou"]} ({E(e["id"])})</h2>{creditos(e, lang)}'
    return pagina(lang, 2, nome_kit(k, lang), corpo, f'kit/{k["id"]}/index.html', github=False)


def pag_auditores(lang, entradas):
    t = T[lang]
    corpo = f'<h1>{t["pag_auditores"]}</h1><p>{t["aud_intro"]}</p>'
    for nome, e in entradas.items():
        if not externas(e):
            continue
        tit = e["en"]["titulo"] if lang == "en" else e["titulo"]
        corpo += f'<h2>{E(nome)}: {E(tit)}</h2>{creditos(e, lang)}'
    corpo += f'<p class="mut">{t["aud_lista"]} <a href="{REPO}/blob/main/AUDITORES.md">AUDITORES.md</a> / entries/*.yaml. {t["spoiler"]}</p>'
    return pagina(lang, 1, t["pag_auditores"], corpo, "auditores/index.html")


# ---------------------------------------------------------------- saída

def main() -> int:
    saida = Path(sys.argv[1] if len(sys.argv) > 1 else RAIZ / "_site")
    if saida.exists():
        shutil.rmtree(saida)
    cfg = yaml.safe_load((RAIZ / "site" / "kits.yaml").read_text(encoding="utf-8"))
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
        # O Texto 2 fica fora do HTML da página: só é carregado depois da confirmação da etapa 1.
        escrever(f"arquivos/{k['id']}/texto2.txt", ler_texto(k["etapa2"]["texto"]))
    for lang, pre in (("pt", ""), ("en", "en/")):
        escrever(pre + "index.html", pag_inicio(lang, kits, entradas))
        escrever(pre + "auditores/index.html", pag_auditores(lang, entradas))
        for k in kits:
            if not k.get("sem_kit"):
                escrever(f"{pre}kit/{k['id']}/index.html", pag_kit(lang, k, cfg))
    (saida / ".nojekyll").write_text("")
    print(f"site gerado em {saida}: {len(kits)} auditorias abertas; destaque {kits[0]['id']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
