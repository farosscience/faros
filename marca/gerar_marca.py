#!/usr/bin/env python3
"""Gera os arquivos da marca do Faros (svg/ e png/ nesta pasta).

Uso: python marca/gerar_marca.py [FONTE_INTER_DISPLAY_SEMIBOLD.otf]
Precisa de fontTools e de rsvg-convert. A palavra "Faros" usa a Inter Display
SemiBold (SIL OFL 1.1), convertida em curvas; os SVG não dependem da fonte.

Desenho geométrico próprio. Referência de forma: a descrição histórica do Farol de
Alexandria (base quadrada, meio octogonal, topo cilíndrico com fogo), como em fontes
antigas e moedas romanas de Alexandria. Nenhuma reconstrução moderna foi copiada.
"""
import os
import subprocess
import sys
from fontTools.ttLib import TTFont
from fontTools.pens.svgPathPen import SVGPathPen
from fontTools.pens.transformPen import TransformPen

NAVY = "#000000"  # fundo (antes azul-marinho #0E2340)
CREAM = "#FFFFFF"  # símbolo (antes creme #F2E3BF)
FONT = sys.argv[1] if len(sys.argv) > 1 else "/usr/share/fonts/opentype/inter/InterDisplay-SemiBold.otf"
DST = os.path.dirname(os.path.abspath(__file__))

def sym_silhueta():
    """A: a torre em três blocos, chapada, com a chama.
    Bordas horizontais em coordenadas pares: nítidas em 32 px."""
    return (
        '<path d="M18 60H46L44 36H20Z"/>'          # base quadrada (leve inclinação)
        '<path d="M22 34H42L40 22H24Z"/>'          # meio octogonal
        '<path d="M28 20H36V12H28Z"/>'             # topo cilíndrico
        '<path d="M28 10C28 6.5 32 5 32 2C32 5 36 6.5 36 10Z"/>'  # fogo
    )


def text_path(text, size, x0, baseline, tracking=0.0):
    f = TTFont(FONT)
    gs = f.getGlyphSet()
    cmap = f.getBestCmap()
    upm = f["head"].unitsPerEm
    sc = size / upm
    d = []
    x = x0
    for ch in text:
        g = cmap[ord(ch)]
        pen = SVGPathPen(gs)
        tp = TransformPen(pen, (sc, 0, 0, -sc, x, baseline))
        gs[g].draw(tp)
        d.append(pen.getCommands())
        x += gs[g].width * sc + tracking * size
    return " ".join(d), x - tracking * size

SVG = os.path.join(DST, "svg")
PNG = os.path.join(DST, "png")
for d in (SVG, PNG):
    os.makedirs(d, exist_ok=True)

SYM = sym_silhueta()
BBOX = (18, 2, 46, 60)


def doc(w, h, body, bg=None, fill="currentColor", title="Faros"):
    rect = f'<rect width="{w}" height="{h}" fill="{bg}"/>' if bg else ""
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {w} {h}" width="{w}" height="{h}" '
            f'role="img" aria-label="{title}"><title>{title}</title>{rect}<g fill="{fill}">{body}</g></svg>\n')


def centered(size, frac):
    x0, y0, x1, y1 = BBOX
    s = size * frac / max(x1 - x0, y1 - y0)
    tx = size / 2 - s * (x0 + x1) / 2
    ty = size / 2 - s * (y0 + y1) / 2
    return f'<g transform="translate({tx:.3f} {ty:.3f}) scale({s:.5f})">{SYM}</g>'


def w(name, content):
    with open(os.path.join(SVG, name), "w") as fh:
        fh.write(content)


def r(svgname, pngname, width, height=None):
    subprocess.run(["rsvg-convert", "-w", str(width), "-h", str(height or width),
                    "-o", os.path.join(PNG, pngname), os.path.join(SVG, svgname)], check=True)


# símbolo: cor herdada (currentColor), preto e branco
w("faros-simbolo.svg", doc(64, 64, SYM))
w("faros-simbolo-preto.svg", doc(64, 64, SYM, fill="#000000"))
w("faros-simbolo-branco.svg", doc(64, 64, SYM, fill="#FFFFFF"))

# símbolo + palavra (Inter Display SemiBold convertida em curvas)
tp, xend = text_path("Faros", 40, 48, 47, tracking=-0.01)
W = round(xend + 4)
body = f'<g transform="translate(-14 0)">{SYM}</g><path d="{tp}"/>'
w("faros-logo.svg", doc(W, 64, body))
w("faros-logo-preto.svg", doc(W, 64, body, fill="#000000"))
w("faros-logo-branco.svg", doc(W, 64, body, fill="#FFFFFF"))

# foto de perfil: branco sobre preto, margem de 20%
w("faros-perfil.svg", doc(400, 400, centered(400, 0.6), bg=NAVY, fill=CREAM))
# ícone do site (favicon): símbolo maior, fundo preto
w("favicon.svg", doc(64, 64, centered(64, 0.84), bg=NAVY, fill=CREAM))

# PNGs
r("faros-perfil.svg", "x-perfil-400.png", 400)
r("faros-perfil.svg", "bluesky-perfil-1000.png", 1000)
r("faros-perfil.svg", "github-perfil-500.png", 500)
r("favicon.svg", "favicon-32.png", 32)
# 16 px: versão própria, sem frestas, desenhada na grade de pixels (degraus no lugar das frestas)
F16 = ('<path d="M4 15H12V10H11V6H10V3H9V1H7V3H6V6H5V10H4Z"/>')
w("favicon-16.svg", doc(16, 16, F16, bg=NAVY, fill=CREAM))
r("favicon-16.svg", "favicon-16.png", 16)
r("favicon.svg", "apple-touch-icon-180.png", 180)
r("faros-simbolo-preto.svg", "simbolo-preto-512.png", 512)
r("faros-simbolo-branco.svg", "simbolo-branco-512.png", 512)
r("faros-logo-preto.svg", "logo-preto-1200.png", 1200, round(1200 * 64 / W))
r("faros-logo-branco.svg", "logo-branco-1200.png", 1200, round(1200 * 64 / W))

# GitHub: imagem de prévia social do repositório (1280 x 640)
sc = 6.0
lw = W * sc
soc = (f'<rect width="1280" height="640" fill="{NAVY}"/>'
       f'<g fill="{CREAM}" transform="translate({(1280 - lw) / 2:.2f} {(640 - 64 * sc) / 2:.2f}) scale({sc})">{body}</g>')
with open(os.path.join(SVG, "github-social.svg"), "w") as fh:
    fh.write(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 1280 640" width="1280" height="640" '
             f'role="img" aria-label="Faros"><title>Faros</title>{soc}</svg>\n')
r("github-social.svg", "github-social-1280x640.png", 1280, 640)
print("ok", W)
