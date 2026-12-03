#!/usr/bin/env python3
"""Gera a capa das redes do Faros (svg/capa.svg e png/capa-x-1500x500.png, png/capa-bluesky-3000x1000.png).

Uso: python marca/gerar_capa.py   (precisa de rsvg-convert; não usa fonte)

Desenho: a torre do símbolo à esquerda; dela sai um facho que atravessa uma malha de
pontos, como fichas de um catálogo. Os pontos dentro do facho ficam acesos; os de fora,
apagados. Preto e branco, sem texto, sem números. O canto inferior esquerdo fica livre,
porque no X a foto de perfil cobre essa área.
"""
import math
import os
import subprocess

DST = os.path.dirname(os.path.abspath(__file__))
SVG = os.path.join(DST, "svg")
PNG = os.path.join(DST, "png")

W, H = 1500, 500
BG, FG = "#000000", "#FFFFFF"
DIM = "#3A3A3A"  # pontos apagados

SYM = ('<path d="M18 60H46L44 36H20Z"/><path d="M22 34H42L40 22H24Z"/>'
       '<path d="M28 20H36V12H28Z"/><path d="M28 10C28 6.5 32 5 32 2C32 5 36 6.5 36 10Z"/>')

# torre: altura 58 unidades da grade (y 2..60), escala para ~230 px
S = 4.0
TX, TY = 230 - 32 * S, 236 - 31 * S          # centro da torre em (230, 236)
# fonte do facho: o topo cilíndrico (y 12..20 da grade)
SRC = (TX + 32 * S, TY + 16 * S)
ANG = math.radians(1.5)                       # facho quase horizontal, atravessa pelo meio
HALF = math.radians(6)                        # meia abertura


def in_beam(x, y):
    dx, dy = x - SRC[0], y - SRC[1]
    if dx <= 0:
        return False
    a = math.atan2(dy, dx)
    return abs(a - ANG) <= HALF


def build():
    parts = [f'<rect width="{W}" height="{H}" fill="{BG}"/>']
    # facho: triângulo branco translúcido até a borda direita
    L = (W - SRC[0]) / math.cos(ANG) + 40
    p1 = (SRC[0] + L * math.cos(ANG - HALF), SRC[1] + L * math.sin(ANG - HALF))
    p2 = (SRC[0] + L * math.cos(ANG + HALF), SRC[1] + L * math.sin(ANG + HALF))
    parts.append(f'<path d="M{SRC[0]:.1f} {SRC[1]:.1f}L{p1[0]:.1f} {p1[1]:.1f}L{p2[0]:.1f} {p2[1]:.1f}Z" '
                 f'fill="{FG}" fill-opacity="0.10"/>')
    # malha de pontos à direita da torre
    dots = []
    step = 28
    for gx in range(int(SRC[0]) + 60, W - 20, step):
        for gy in range(40, H - 30, step):
            lit = in_beam(gx, gy)
            dots.append(f'<circle cx="{gx}" cy="{gy}" r="{3.2 if lit else 2.4}" '
                        f'fill="{FG if lit else DIM}"/>')
    parts.append("".join(dots))
    # torre por cima
    parts.append(f'<g fill="{FG}" transform="translate({TX:.1f} {TY:.1f}) scale({S})">{SYM}</g>')
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" '
            f'role="img" aria-label="Faros"><title>Faros</title>{"".join(parts)}</svg>\n')


def main():
    path = os.path.join(SVG, "capa.svg")
    with open(path, "w") as fh:
        fh.write(build())
    for name, w, h in (("capa-x-1500x500.png", 1500, 500), ("capa-bluesky-3000x1000.png", 3000, 1000)):
        subprocess.run(["rsvg-convert", "-w", str(w), "-h", str(h), "-o", os.path.join(PNG, name), path], check=True)


if __name__ == "__main__":
    main()
