"""Etapa 0 da RAM-01/02: inspeção do Zenodo 7307956 (Calders et al.).

Baixa só o zip pequeno (análise e figuras, ~25,7 MB). Do zip grande (QSMs, ~39,5 GB)
lê só o diretório central (requisições HTTP Range) e, para conferir os nomes dos campos,
UM arquivo de QSM. Não calcula expoente nenhum. Roda no Actions (ram01-etapa0.yml).
"""
import io, json, os, zipfile, urllib.request

REC = "https://zenodo.org/api/records/7307956"
OUT = "saida"
os.makedirs(OUT, exist_ok=True)


def get(url, rng=None):
    req = urllib.request.Request(url, headers={"User-Agent": "faros-etapa0"})
    if rng:
        req.add_header("Range", "bytes=%d-%d" % rng)
    with urllib.request.urlopen(req, timeout=300) as r:
        return r.read()


class RangeFile(io.RawIOBase):
    def __init__(self, url, size):
        self.url, self.size, self.pos, self.nreq, self.nbytes = url, size, 0, 0, 0

    def seekable(self):
        return True

    def readable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, wh=0):
        self.pos = off if wh == 0 else (self.pos + off if wh == 1 else self.size + off)
        return self.pos

    def readinto(self, buf):
        n = len(buf)
        if n == 0 or self.pos >= self.size:
            return 0
        end = min(self.size, self.pos + n) - 1
        b = get(self.url, (self.pos, end))
        self.nreq += 1
        self.nbytes += len(b)
        buf[: len(b)] = b
        self.pos += len(b)
        return len(b)


rec = json.loads(get(REC))
md = rec["metadata"]
print("== registro:", md["title"], "| versão:", md.get("version"), "| publicação:",
      md["publication_date"], "| licença:", md.get("license"))
files = rec["files"]
for f in files:
    print("ARQ", f["key"], f["size"], f["checksum"])
zips = [f for f in files if f["key"].lower().endswith(".zip")]
small = min(zips, key=lambda f: f["size"])
big = max(zips, key=lambda f: f["size"])

# ---- zip pequeno (baixado inteiro)
data = get(small["links"]["self"])
print("\n== zip pequeno:", small["key"], len(data), "bytes")
z = zipfile.ZipFile(io.BytesIO(data))
z.extractall(os.path.join(OUT, "pequeno"))
for i in z.infolist():
    print("  ", i.file_size, i.filename)
import csv, collections
for i in z.infolist():
    n = i.filename.lower()
    if "__macosx" in n or os.path.basename(n).startswith(".") or ".ipynb_checkpoints" in n:
        continue
    if n.endswith(".csv") and os.path.basename(n) in ("trees_summary.csv", "tls_summary.csv"):
        rows = list(csv.DictReader(io.StringIO(z.read(i).decode("utf-8", "replace"))))
        print("\n-- CONTAGEM", i.filename, "árvores (linhas):", len(rows), "| colunas:", list(rows[0].keys()))
        for col in rows[0].keys():
            if any(t in col.lower() for t in ("spec", "sp_", "genus", "area", "plot", "census", "dead", "status")):
                c = collections.Counter(r[col] for r in rows)
                if len(c) <= 60:
                    print("  coluna", repr(col), "->", sorted(c.items(), key=lambda kv: -kv[1]))
                else:
                    print("  coluna", repr(col), ":", len(c), "valores distintos")
        if "species" in rows[0] and "Dead" in rows[0]:
            x = collections.Counter((r["species"], r["Dead"]) for r in rows)
            print("  espécie x Dead:", sorted(x.items()))
    if n.endswith((".csv", ".txt", ".tsv")) and i.file_size < 3_000_000:
        txt = z.read(i).decode("utf-8", "replace").splitlines()
        print("\n-- TABELA", i.filename, "linhas:", len(txt))
        print("\n".join(txt[:6]))
    if n.endswith(".ipynb"):
        nb = json.loads(z.read(i))
        print("\n-- NOTEBOOK", i.filename)
        for c in nb["cells"]:
            if c["cell_type"] == "code":
                print(">>>", "".join(c["source"])[:2000])
                for o in c.get("outputs", []):
                    t = o.get("text") or o.get("data", {}).get("text/plain", "")
                    t = "".join(t)
                    if t:
                        print("OUT:", t[:4000])

# ---- zip grande: só o diretório central e um QSM
print("\n== zip grande:", big["key"], big["size"], "bytes")
rf = RangeFile(big["links"]["self"], big["size"])
zb = zipfile.ZipFile(io.BufferedReader(rf, buffer_size=1 << 20))
infos = zb.infolist()
print("entradas:", len(infos), "| requisições:", rf.nreq, "| bytes lidos:", rf.nbytes)
with open(os.path.join(OUT, "lista_zip_grande.txt"), "w") as fh:
    for i in infos:
        fh.write("%d\t%d\t%s\n" % (i.file_size, i.compress_size, i.filename))
exts = {}
for i in infos:
    e = os.path.splitext(i.filename)[1].lower()
    exts.setdefault(e, [0, 0])
    exts[e][0] += 1
    exts[e][1] += i.file_size
print("por extensão (n, bytes):", exts)
for i in infos[:80]:
    print("  ", i.file_size, i.filename)
print("  ...")
for i in infos[-30:]:
    print("  ", i.file_size, i.filename)

import re as _re
for i in infos:
    if not i.filename.lower().endswith(".mat"):
        print("  NÃO-MAT:", i.file_size, i.filename)
        if i.filename.lower().endswith(".txt") and i.file_size < 200_000:
            print(zb.read(i).decode("utf-8", "replace")[:6000])
ids = collections.Counter(_re.sub(r"^.*wytham_winter_([^-]+)-.*$", r"\1", i.filename) for i in infos if i.filename.lower().endswith(".mat"))
print("árvores distintas nos QSMs:", len(ids), "| QSMs por árvore:", sorted(collections.Counter(ids.values()).items()))
mats = sorted([i for i in infos if i.filename.lower().endswith(".mat")], key=lambda i: i.file_size)
if mats:
    m = mats[len(mats) // 2]
    if m.file_size > 80_000_000:
        m = mats[0]
    b0 = rf.nbytes
    raw = zb.read(m)
    print("\n== QSM lido só para ver os campos:", m.filename, m.file_size,
          "bytes (transferidos", rf.nbytes - b0, ")")
    try:
        import scipy.io
        d = scipy.io.loadmat(io.BytesIO(raw), squeeze_me=True, struct_as_record=False)

        def show(o, p):
            if hasattr(o, "_fieldnames"):
                for k in o._fieldnames:
                    show(getattr(o, k), p + "." + k)
            elif getattr(o, "dtype", None) is not None and o.dtype == object and o.size:
                print("  ", p, "objetos", o.shape)
                show(o.flat[0], p + "[0]")
            else:
                print("  ", p, type(o).__name__, getattr(o, "shape", None))

        for k, v in d.items():
            if not k.startswith("__"):
                show(v, k)
    except NotImplementedError:
        import h5py
        h = h5py.File(io.BytesIO(raw), "r")
        h.visititems(lambda n, o: print("  ", n, getattr(o, "shape", "")))
print("\ntotal transferido do zip grande:", rf.nbytes, "bytes em", rf.nreq, "requisições")
