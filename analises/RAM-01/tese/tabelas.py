"""RAM-01: extrai da tese de W. Yang (UCL Discovery 10204226) o capítulo 5 e as tabelas 5.2 e 5.3.

Baixa o PDF (acesso aberto), extrai o texto com pdftotext -layout, imprime no log o capítulo 5
inteiro (páginas numeradas) e, para as páginas com "Table 5.2"/"Table 5.3", também um OCR
(tesseract, 300 dpi), caso a tabela esteja como imagem. O PDF não vai para o repositório.
"""
import hashlib, re, subprocess, urllib.request

URL = "https://discovery.ucl.ac.uk/id/eprint/10204226/7/Wanxin%20Yang%20-%20PhD%20Thesis.pdf"
import time
b = None
for tentativa in range(8):
    try:
        req = urllib.request.Request(URL, headers={"User-Agent": "Mozilla/5.0 (faros-ram01)"})
        b = urllib.request.urlopen(req, timeout=300).read()
        break
    except Exception as e:
        print("tentativa", tentativa + 1, "falhou:", e)
        time.sleep(20 * (tentativa + 1))
assert b is not None, "PDF não baixou"
print("PDF", len(b), "bytes; sha256", hashlib.sha256(b).hexdigest())
open("/tmp/tese.pdf", "wb").write(b)
subprocess.run(["pdftotext", "-layout", "/tmp/tese.pdf", "/tmp/tese.txt"], check=True)
paginas = open("/tmp/tese.txt", errors="replace").read().split("\f")
print("páginas:", len(paginas))

def acha(pad, depois=0):
    for i, p in enumerate(paginas):
        if i >= depois and re.search(pad, p):
            return i
    return None

# início do capítulo 5 no corpo (depois do sumário) e do capítulo 6
sumario_fim = acha(r"(?i)^\s*(chapter\s*1|1\s+introduction)\b", 8) or 10
c5 = None
for i, p in enumerate(paginas):
    if i > sumario_fim and re.search(r"(?im)^\s*(chapter\s*5\b|5\s+\S.*scal)", p) and not re.search(r"\.{5,}", p):
        c5 = i; break
c6 = None
for i, p in enumerate(paginas):
    if c5 is not None and i > c5 + 3 and re.search(r"(?im)^\s*(chapter\s*6\b|6\s+(general|discussion|conclusion))", p) and not re.search(r"\.{5,}", p):
        c6 = i; break
print("capítulo 5: páginas do PDF", None if c5 is None else c5 + 1, "a", None if c6 is None else c6)
ini, fim = (c5 if c5 is not None else 0), (c6 if c6 is not None else len(paginas))
for i in range(ini, fim):
    print("\n=================== PÁGINA %d ===================" % (i + 1))
    print(paginas[i])

tab = [i for i, p in enumerate(paginas) if re.search(r"Table\s*5\.[23]", p)]
print("\npáginas com 'Table 5.2/5.3':", [i + 1 for i in tab])
for i in sorted(set(tab)):
    subprocess.run(["pdftoppm", "-r", "300", "-f", str(i + 1), "-l", str(i + 1), "-png", "/tmp/tese.pdf", "/tmp/p%d" % (i + 1)], check=True)
    import glob
    for png in sorted(glob.glob("/tmp/p%d*.png" % (i + 1))):
        o = subprocess.run(["tesseract", png, "-", "--psm", "6"], capture_output=True, text=True).stdout
        print("\n=================== OCR PÁGINA %d ===================" % (i + 1))
        print(o)
