"""Etapa 0 da RAM-01/02: texto integral do Treegraph (Yang et al. 2024, doi 10.1002/rse2.399).

Tenta o PDF da editora e a tese de doutorado da primeira autora (UCL Discovery, acesso aberto),
extrai o texto com pdftotext e imprime os parágrafos com as palavras-chave. Os PDFs não vão
para o repositório.
"""
import os, re, subprocess, urllib.request

FONTES = {
    "artigo": "https://zslpublications.onlinelibrary.wiley.com/doi/pdfdirect/10.1002/rse2.399",
    "tese": "https://discovery.ucl.ac.uk/id/eprint/10204226/7/Wanxin%20Yang%20-%20PhD%20Thesis.pdf",
}
CHAVES = r"wytham|harvested|data availability|available at|zenodo|figshare|area.preserv|leonardo|scaling exponent|603 trees|milton keynes"
os.makedirs("saida", exist_ok=True)
for nome, url in FONTES.items():
    try:
        req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (faros-etapa0)"})
        b = urllib.request.urlopen(req, timeout=300).read()
    except Exception as e:
        print("==", nome, "FALHOU:", e)
        continue
    print("==", nome, len(b), "bytes; começa com", b[:5])
    if not b.startswith(b"%PDF"):
        print("   não é PDF")
        continue
    pdf = "/tmp/%s.pdf" % nome
    open(pdf, "wb").write(b)
    subprocess.run(["pdftotext", pdf, "saida/%s.txt" % nome], check=True)
    txt = open("saida/%s.txt" % nome, errors="replace").read()
    print("   páginas:", txt.count("\f") + 1, "| caracteres:", len(txt))
    linhas = txt.splitlines()
    marcadas = set()
    for k, l in enumerate(linhas):
        if re.search(CHAVES, l, re.I):
            marcadas.update(range(max(0, k - 5), min(len(linhas), k + 9)))
    ant = -2
    for k in sorted(marcadas):
        if k != ant + 1:
            print("\n[%s L%d]" % (nome, k))
        print(linhas[k])
        ant = k
    print("\n== %s: %d linhas impressas" % (nome, len(marcadas)))
