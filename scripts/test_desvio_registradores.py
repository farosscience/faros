#!/usr/bin/env python3
"""Testes do desvio dos registradores (PAP-01, desvio D6; LTS-01, desvio D3; 14/12/2026).

Rodar: python scripts/test_desvio_registradores.py

Cobre, com entregas inventadas num item inventado da LTS-01 e da PAP-01:
  c) decisão só com 3 de 3 ou 4 de 5 votos válidos na MESMA categoria (sem somar categorias de "refuta");
  d) ordem pelo carimbo de recebimento, só entre os válidos; entrega inválida não ocupa vaga; votos
     válidos além da janela usada não contam;
  e) cegueira da coleta: item aberto publica só SHA-256 e carimbo; item fechado publica todos os textos,
     que batem com o hash publicado ao receber;
  g) implicação por vácuo: só com a categoria outro_problema (marca trivial_vacuo);
  e o que faz um voto ser válido pela regra mecânica (item b), inclusive a justificativa simétrica (item a).
"""
from __future__ import annotations

import copy
import hashlib
import json
import sys
import tempfile
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

sys.path.insert(0, str(Path(__file__).resolve().parent))
import validate as v  # noqa: E402

FORMAL = ("https://github.com/exemplo/exemplo/blob/"
          "0123456789abcdef0123456789abcdef01234567/statements/inventado.lean")
VEREDITO = {"fiel": "confirma", "mais_fraco": "refuta", "mais_forte": "refuta", "outro_problema": "refuta",
            "nao_sei": "inconclusivo"}
SCHEMA = Draft202012Validator(json.loads(v.SCHEMA.read_text(encoding="utf-8")), format_checker=FormatChecker())


def escrever_registro(linhas: list[tuple[str, str, str]]) -> None:
    """Escreve analises/ENTREGAS.tsv (na raiz de teste) com as linhas (recebido_em, kit, sha256), em ordem de carimbo,
    encadeadas por hash como o validador exige."""
    f = v.RAIZ / v.REGISTRO_ENTREGAS
    f.parent.mkdir(parents=True, exist_ok=True)
    texto, ant = [v.CABECALHO_REGISTRO], "0" * 64
    for i, (quando, kit, sha) in enumerate(sorted(linhas, key=lambda x: (v.instante(x[0]), x[2])), 1):
        l = f"{i}\t{quando}\t{kit}\t{sha}\t{ant}"
        texto.append(l)
        ant = hashlib.sha256(l.encode("utf-8")).hexdigest()
    f.write_text("\n".join(texto) + "\n", encoding="utf-8")


class Caso:
    """Uma entrada (LTS-01 ou PAP-01 real, sem afirmações) com um item inventado A1 e entregas inventadas.
    Os textos das entregas ficam numa raiz temporária (v.RAIZ é trocado durante os testes)."""

    def __init__(self, entrada="LTS-01"):
        self.entrada = entrada
        with (v.ENTRADAS / f"{entrada}.yaml").open(encoding="utf-8") as f:
            self.e = copy.deepcopy(v.normalizar(yaml.load(f, Loader=v.LoaderSemDuplicatas)))
        self.e["auditorias"] = []
        self.e["afirmacoes"] = [{
            "id": "A1", "texto": "item inventado", "evidencia": "teste", "nivel": "V0", "estado": "em_auditoria",
            "auditorias": [], "recebimentos": [],
            "fidelidade": {"formal": FORMAL, "original": "https://example.org/original",
                           "trecho": "linha inventada", "prazo": v.PRAZOS_PREREGISTRADOS[entrada]}}]
        self.n = 0
        self.registro: list[tuple[str, str, str]] = []
        escrever_registro(self.registro)

    def registra(self, quando: str, sha: str):
        self.registro.append((quando, f"{self.entrada}-A1", sha))
        escrever_registro(self.registro)

    @property
    def a1(self):
        return self.e["afirmacoes"][0]

    def _texto(self, conteudo: str) -> str:
        b = conteudo.encode()
        s = hashlib.sha256(b).hexdigest()
        pasta = v.pasta_entregas(self.entrada, "A1")
        pasta.mkdir(parents=True, exist_ok=True)
        (pasta / f"{s}.txt").write_bytes(b)
        return s

    def voto(self, cat: str, minuto: int, vacuo=False, **troca) -> str:
        """Entrega válida (todos os campos da regra mecânica), recebida em 14/12/2026 às 12h<minuto> UTC."""
        self.n += 1
        quando = f"2026-12-14T12:{minuto:02d}:00Z"
        s = self._texto(f"entrega {self.n} | link https://exemplo.invalid/share/{self.n} | {cat}\n")
        ida, volta = v.DIRECOES.get(cat, (False, False))
        lei = {"categoria": cat, "trivial": "nao_sei", "sha256_entrega": s, "recebido_em": quando,
               "codigo_kit": f"FAROS-{self.entrada}-A1-0123abcd", "recibo_conferido": True,
               "declaracao_cega": True, "declaracao_sem_busca": True, "data_corte_modelo": "2026-03",
               "justificativa": {"original_implica_formal": {"vale": ida, "texto": "argumento ou diferença"},
                                 "formal_implica_original": {"vale": volta, "texto": "argumento ou diferença"}},
               "trivial_vacuo": vacuo}
        conf = {"link": f"https://exemplo.invalid/share/{self.n}", "codigo_kit": lei["codigo_kit"],
                "sha256_entrega": s, "colado_conferido": True}
        conf.update(troca.pop("conferencia", {}))
        lei.update(troca)
        aid = f"AU{self.n}"
        self.e["auditorias"].append({
            "id": aid, "data": "2026-12-14", "auditor": f"leitor {self.n}", "protocolo": "faros-v0.1",
            "identificador": f"P{self.n:04d}", "agente": {"modelo": "GPT", "provedor": "OpenAI", "declarado": True},
            "tipo": "leitura_fidelidade", "texto_votado": "3f26439", "cega": True, "operada_pelo_autor": False,
            "veredito": VEREDITO[cat], "resumo": "teste", "leitura": lei, "conferencia": conf})
        self.registra(quando, s)
        self.a1["auditorias"].append(aid)
        self.a1["recebimentos"].append({"sha256": s, "recebido_em": quando})
        return aid

    def invalida(self, minuto: int, motivo="busca_antes") -> str:
        self.n += 1
        quando = f"2026-12-14T12:{minuto:02d}:00Z"
        s = self._texto(f"entrega inválida {self.n} | link https://exemplo.invalid/share/{self.n}\n")
        self.a1["recebimentos"].append({"sha256": s, "recebido_em": quando})
        self.a1.setdefault("entregas_invalidas", []).append({"sha256": s, "motivo": motivo})
        self.registra(quando, s)
        return s

    def fecha(self, estado: str, cat: str | None = None, nivel="V0"):
        self.a1.update(estado=estado, nivel=nivel)
        if cat:
            self.a1["categoria_decidida"] = cat
        return self

    def erros(self) -> list[str]:
        sch = [f"schema: {x.message}" for x in SCHEMA.iter_errors(self.e)]
        return sch + v.checar_entrada(self.entrada, self.e, {self.entrada, "TETO-01", "LTS-01", "PAP-01"})


def main() -> int:
    falhas: list[str] = []
    raiz_original = v.RAIZ

    def espera(rotulo: str, caso: Caso, deve_falhar: bool, trecho: str = ""):
        erros = caso.erros()
        tem = any(trecho in m for m in erros) if trecho else bool(erros)
        if deve_falhar and not tem:
            falhas.append(f"{rotulo}: deveria falhar ({trecho!r}); erros: {erros}")
        elif not deve_falhar and erros:
            falhas.append(f"{rotulo}: deveria passar; erros: {erros}")
        else:
            print("ok   ", rotulo)

    with tempfile.TemporaryDirectory() as tmp:
        v.RAIZ = Path(tmp)
        for entrada in ("LTS-01", "PAP-01"):
            pre = f"[{entrada}] "

            # ---- c) mesma categoria
            c = Caso(entrada)
            for m in (1, 2, 3):
                c.voto("mais_forte", m)
            espera(pre + "c: 3 de 3 MAIS FORTE decidem refutada (mais_forte)", c.fecha("refutada", "mais_forte"), False)
            c = Caso(entrada)
            for m, cat in ((1, "mais_forte"), (2, "mais_fraco"), (3, "outro_problema")):
                c.voto(cat, m)
            espera(pre + "c: 3 'refuta' de categorias diferentes não decidem", c.fecha("refutada", "mais_forte"),
                   True, "quórum")
            c = Caso(entrada)
            for m, cat in enumerate(["mais_forte", "mais_forte", "mais_fraco", "mais_fraco", "outro_problema"], 1):
                c.voto(cat, m)
            espera(pre + "c: 5 'refuta' sem 4 iguais = contestada", copy.deepcopy(c).fecha("contestada"), False)
            espera(pre + "c: 5 'refuta' sem 4 iguais não é refutada", c.fecha("refutada", "mais_forte"), True, "quórum")
            c = Caso(entrada)
            for m, cat in enumerate(["mais_fraco", "fiel", "mais_fraco", "mais_fraco", "mais_fraco"], 1):
                c.voto(cat, m)
            espera(pre + "c: 4 de 5 MAIS FRACO = refutada (mais_fraco)", copy.deepcopy(c).fecha("refutada", "mais_fraco"), False)
            espera(pre + "c: categoria_decidida errada", c.fecha("refutada", "outro_problema"), True, "categoria_decidida")
            c = Caso(entrada)
            for m in (1, 2, 3):
                c.voto("fiel", m)
            espera(pre + "c: 3 de 3 FIEL = confirmada, V2", c.fecha("confirmada", "fiel", nivel="V2"), False)

            # ---- d) ordem por carimbo, só válidos; inválida não ocupa vaga
            c = Caso(entrada)
            c.invalida(1)
            for m in (2, 3, 4):
                c.voto("fiel", m)
            espera(pre + "d: inválida antes não ocupa vaga; 3 válidos FIEL decidem", c.fecha("confirmada", "fiel"), False)
            c = Caso(entrada)
            c.voto("fiel", 2); c.voto("fiel", 3); c.voto("fiel", 4); c.voto("mais_forte", 1)
            espera(pre + "d: a ordem é a do carimbo, não a da lista (MAIS FORTE chegou primeiro)",
                   c.fecha("confirmada", "fiel"), True, "quórum")
            c = Caso(entrada)
            for m in (1, 2, 3):
                c.voto("fiel", m)
            c.voto("mais_forte", 9)
            espera(pre + "d: voto válido além da janela dos 3 primeiros não conta", c.fecha("confirmada", "fiel"), False)
            c = Caso(entrada)
            for m in (1, 2, 3):
                c.voto("fiel", m)
            c.a1["recebimentos"].append({"sha256": "a" * 64, "recebido_em": "2026-12-14T12:30:00Z"})
            espera(pre + "d: entrega recebida sem destino (nem voto nem inválida)", c.fecha("confirmada", "fiel"),
                   True, "exatamente um voto")
            c = Caso(entrada)
            for m in (1, 2, 3):
                c.voto("fiel", m)
            c.e["auditorias"][0]["leitura"]["recebido_em"] = "2026-12-14T11:00:00Z"
            espera(pre + "d: carimbo do voto diferente do publicado ao receber", c.fecha("confirmada", "fiel"),
                   True, "diferente do publicado")
            c = Caso(entrada)
            c.voto("fiel", 1, declaracao_sem_busca=False); c.voto("fiel", 2); c.voto("fiel", 3)
            espera(pre + "b/d: entrega com busca antes listada como voto é recusada", c.fecha("confirmada", "fiel"),
                   True, "regra mecânica")
            c = Caso(entrada)
            c.voto("fiel", 1); c.voto("fiel", 2); c.voto("fiel", 3)
            del c.e["auditorias"][0]["leitura"]["data_corte_modelo"]
            espera(pre + "b: sem data de corte do modelo", c.fecha("confirmada", "fiel"), True, "data_corte_modelo")
            c = Caso(entrada)
            c.voto("fiel", 1, codigo_kit=f"FAROS-{entrada}-A2-0123abcd"); c.voto("fiel", 2); c.voto("fiel", 3)
            espera(pre + "b: código de outro kit", c.fecha("confirmada", "fiel"), True, "codigo_kit")

            # ---- a) justificativa simétrica, conferida só pela forma
            c = Caso(entrada)
            c.voto("fiel", 1, justificativa={"original_implica_formal": {"vale": True, "texto": "argumento"},
                                            "formal_implica_original": {"vale": False, "texto": "diferença"}})
            c.voto("fiel", 2); c.voto("fiel", 3)
            espera(pre + "a: FIEL com uma direção que não vale está fora do formato", c.fecha("confirmada", "fiel"),
                   True, "justificativa no formato")
            c = Caso(entrada)
            c.voto("mais_fraco", 1)
            del c.e["auditorias"][0]["leitura"]["justificativa"]["formal_implica_original"]
            c.fecha("refutada", "mais_fraco")
            espera(pre + "a: MAIS FRACO sem a direção que falha", c, True, "schema")

            # ---- e) cegueira da coleta
            c = Caso(entrada)
            c.voto("fiel", 1)
            espera(pre + "e: item aberto com voto publicado", c, True, "item aberto só publica")
            c = Caso(entrada)
            c.voto("fiel", 1)
            c.a1["auditorias"] = []; c.e["auditorias"] = []
            espera(pre + "e: item aberto só com SHA-256 e carimbo", c, False)
            c = Caso(entrada)
            c.invalida(1)
            espera(pre + "e: item aberto não publica entrega inválida", c, True, "item aberto só publica")
            c = Caso(entrada)
            for m in (1, 2, 3):
                c.voto("fiel", m)
            c.fecha("confirmada", "fiel")
            (v.pasta_entregas(entrada, "A1") / f"{c.a1['recebimentos'][0]['sha256']}.txt").write_text("mudado\n")
            espera(pre + "e: texto publicado que não bate com o hash de antes", c, True, "não bate")
            c = Caso(entrada)
            for m in (1, 2, 3):
                c.voto("fiel", m)
            c.fecha("confirmada", "fiel")
            (v.pasta_entregas(entrada, "A1") / f"{c.a1['recebimentos'][1]['sha256']}.txt").unlink()
            espera(pre + "e: item fechado sem o texto de uma entrega", c, True, "falta o texto")
            c = Caso(entrada)
            c.voto("fiel", 1)
            c.a1["auditorias"] = []
            espera(pre + "e: leitura na entrada fora de item fechado", c, True, "fora de um item fechado")

            # ---- g) vácuo
            c = Caso(entrada)
            for m in (1, 2, 3):
                c.voto("outro_problema", m, vacuo=True)
            espera(pre + "g: vácuo com OUTRO PROBLEMA decide refutada (outro_problema)",
                   c.fecha("refutada", "outro_problema"), False)
            c = Caso(entrada)
            c.voto("mais_fraco", 1, vacuo=True); c.voto("mais_fraco", 2); c.voto("mais_fraco", 3)
            espera(pre + "g: vácuo marcado com MAIS FRACO é recusado", c.fecha("refutada", "mais_fraco"),
                   True, "trivial_vacuo")
            c = Caso(entrada)
            c.voto("fiel", 1, vacuo=True); c.voto("fiel", 2); c.voto("fiel", 3)
            espera(pre + "g: vácuo marcado com FIEL é recusado", c.fecha("confirmada", "fiel"), True, "trivial_vacuo")

        # o desvio não vale para outras entradas: nelas os campos novos são recusados
        c = Caso("LTS-01")
        c.a1["recebimentos"] = [{"sha256": "b" * 64, "recebido_em": "2026-12-14T12:00:00Z"}]
        desvio, v.DESVIO_REGISTRADORES = v.DESVIO_REGISTRADORES, set()
        espera("campos do desvio fora das entradas do desvio", c, True, "só nas entradas do desvio")
        v.DESVIO_REGISTRADORES = desvio
    v.RAIZ = raiz_original

    for f in falhas:
        print("FALHA", f)
    print(f"\n{len(falhas)} falha(s).")
    return 1 if falhas else 0


if __name__ == "__main__":
    sys.exit(main())
