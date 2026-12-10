#!/usr/bin/env python3
"""LEI-01: população e sorteio da amostra (RASCUNHO v0.1; ver PREREGISTRO.md).

População: as linhas de direito/resultados/todas.tsv do repositório
c0utin/vigiadopovo no commit 3c2f9288 (arquivo idêntico em ed5a304c), com as
9 linhas que repetem, byte a byte, uma linha anterior colapsadas na primeira
ocorrência (seção 4 do pré-registro). Cada item é identificado pelo número da
linha no arquivo (2 a 4968), escrito como L0002 ... L4968.

Uso:
  python3 -I sortear.py contar  <caminho do todas.tsv>
  python3 -I sortear.py sortear <caminho do todas.tsv> <randomness do drand, 64 hex>

`contar` imprime o tamanho da população, as linhas colapsadas e o SHA-256 da
lista ordenada de ids. `sortear` imprime os 30 ids do piloto e as 15 reservas,
na ordem. Nenhum modo imprime o conteúdo de uma linha. Só biblioteca padrão;
não usa o módulo random: a ordem de cada id é SHA-256(semente_final || id).
"""
import hashlib
import re
import sys

SHA256_ARQUIVO = "92a31af0ceed9ec45341b27f7a2de03448d93fc55bce0098de56da35e2280e8d"
CABECALHO = "tipo\tnorma\tdispositivo\tdetalhe\tredacao\tcausa"
TIPOS = {"lei-revogada", "revogado", "inexistente", "vetado", "inconstitucional",
         "lacuna", "repeticao", "unico-com-outros", "fora-de-ordem"}
SEMENTE_PUBLICADA = "9b70b2b5e46da4e80f80a02373225655"  # PROVISÓRIA (v0.1)
N_PILOTO = 30
N_RESERVA = 15
N_ESPERADO = 4958


def ler(caminho):
    dados = open(caminho, "rb").read()
    h = hashlib.sha256(dados).hexdigest()
    if h != SHA256_ARQUIVO:
        sys.exit(f"recusado: SHA-256 do arquivo {h} != {SHA256_ARQUIVO}")
    texto = dados.decode("utf-8")
    if not texto.endswith("\n"):
        sys.exit("recusado: arquivo sem quebra de linha final")
    linhas = texto[:-1].split("\n")
    if linhas[0] != CABECALHO:
        sys.exit("recusado: cabeçalho diferente")
    populacao, colapsadas, vistas = [], [], {}
    for numero, linha in enumerate(linhas[1:], start=2):
        campos = linha.split("\t")
        if len(campos) != 6 or campos[0] not in TIPOS or not all(campos[1:4]):
            sys.exit(f"recusado: linha {numero} fora do formato")
        if linha in vistas:
            colapsadas.append((numero, vistas[linha]))
            continue
        vistas[linha] = numero
        populacao.append(f"L{numero:04d}")
    if len(populacao) != N_ESPERADO:
        sys.exit(f"recusado: população {len(populacao)} != {N_ESPERADO}")
    return populacao, colapsadas


def contar(caminho):
    populacao, colapsadas = ler(caminho)
    lista = "\n".join(populacao).encode()
    print(f"população: {len(populacao)} linhas distintas")
    print("colapsadas (linha -> primeira ocorrência): "
          + ", ".join(f"{a}->{b}" for a, b in colapsadas))
    print(f"SHA-256 da lista de ids: {hashlib.sha256(lista).hexdigest()}")


def sortear(caminho, randomness):
    if not re.fullmatch(r"[0-9a-f]{64}", randomness):
        sys.exit("recusado: randomness tem de ser 64 hex minúsculos")
    populacao, _ = ler(caminho)
    semente_final = hashlib.sha256((SEMENTE_PUBLICADA + randomness).encode()).hexdigest()
    ordem = sorted(populacao, key=lambda i: hashlib.sha256((semente_final + i).encode()).hexdigest())
    print(f"semente_final: {semente_final}")
    for pos, i in enumerate(ordem[: N_PILOTO + N_RESERVA], start=1):
        papel = "piloto" if pos <= N_PILOTO else "reserva"
        print(f"{pos}\t{papel}\t{i}")


if __name__ == "__main__":
    if len(sys.argv) == 3 and sys.argv[1] == "contar":
        contar(sys.argv[2])
    elif len(sys.argv) == 4 and sys.argv[1] == "sortear":
        sortear(sys.argv[2], sys.argv[3])
    else:
        sys.exit(__doc__)
