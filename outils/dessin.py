"""Briques de dessin SVG, communes à tous les schémas (reprises de ManuelLab)."""
from html import escape
from pathlib import Path

SORTIE = Path(__file__).resolve().parent.parent / "schemas"
SORTIE.mkdir(exist_ok=True)

ENCRE, GRIS, TRAIT = "#1f2328", "#5a6673", "#c9d1d9"
BLEU, BLEU_C = "#1565c0", "#eaf2fc"
VERT, VERT_C = "#2e7d32", "#eef7ee"
ORANGE, ORANGE_C = "#c75300", "#fff4e5"
ROUGE, ROUGE_C = "#c8102e", "#fdecee"
VIOLET, VIOLET_C = "#6a1b9a", "#f4ecf8"
JAUNE, JAUNE_C = "#a87900", "#fff3bf"
SOMBRE = "#374151"
BLANC = "#ffffff"


# ---------- briques de dessin ----------
def T(x, y, s, taille=15, c=ENCRE, gras=False, a="middle", mono=False):
    police = "Cascadia Code,Consolas,monospace" if mono else "Segoe UI,Calibri,Arial,sans-serif"
    return (f'<text x="{x}" y="{y}" font-family="{police}" font-size="{taille}" fill="{c}" '
            f'font-weight="{700 if gras else 400}" text-anchor="{a}" xml:space="preserve">{escape(s)}</text>')


def R(x, y, w, h, fond=BLANC, bord=TRAIT, rx=10, ep=1.5, tirets=""):
    d = f' stroke-dasharray="{tirets}"' if tirets else ""
    return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{fond}" stroke="{bord}" stroke-width="{ep}"{d}/>'


def L(x1, y1, x2, y2, c=GRIS, ep=3, tirets=""):
    d = f' stroke-dasharray="{tirets}"' if tirets else ""
    return f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{c}" stroke-width="{ep}" stroke-linecap="round"{d}/>'


def P(d, fond="none", bord=GRIS, ep=2):
    return f'<path d="{d}" fill="{fond}" stroke="{bord}" stroke-width="{ep}" stroke-linejoin="round" stroke-linecap="round"/>'


def F(x1, y1, x2, y2, c=BLEU, ep=3, tirets=""):
    """Flèche de (x1,y1) vers (x2,y2)."""
    n = ((x2 - x1) ** 2 + (y2 - y1) ** 2) ** .5
    ux, uy = (x2 - x1) / n, (y2 - y1) / n
    bx, by = x2 - ux * 13, y2 - uy * 13
    tete = f"M{x2:.1f},{y2:.1f} L{bx - uy * 7:.1f},{by + ux * 7:.1f} L{bx + uy * 7:.1f},{by - ux * 7:.1f} Z"
    return L(x1, y1, round(bx, 1), round(by, 1), c, ep, tirets) + P(tete, c, c, 1)


def pc(cx, cy, c=BLEU, eteint=False):
    ecran = "#8b949e" if eteint else c
    return (R(cx - 30, cy - 26, 60, 40, BLANC, ecran, 5, 3)
            + R(cx - 23, cy - 19, 46, 26, "#d5dae0" if eteint else c, "none", 2, 0)
            + P(f"M{cx - 40},{cy + 22} L{cx + 40},{cy + 22} L{cx + 32},{cy + 15} L{cx - 32},{cy + 15} Z", ecran, ecran, 1))


def serveur(cx, cy, c=VERT, eteint=False):
    k = "#8b949e" if eteint else c
    s = R(cx - 25, cy - 31, 50, 56, BLANC, k, 5, 3)
    for i in range(3):
        y = cy - 24 + i * 15
        s += R(cx - 18, y, 36, 11, "#d5dae0" if eteint else k, "none", 2, 0)
        s += f'<circle cx="{cx + 11}" cy="{y + 5.5}" r="2.4" fill="{BLANC}"/>'
    return s


def globe(cx, cy, r=25, c=GRIS):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLANC}" stroke="{c}" stroke-width="2.5"/>'
            f'<ellipse cx="{cx}" cy="{cy}" rx="{r * .45}" ry="{r}" fill="none" stroke="{c}" stroke-width="1.8"/>'
            + L(cx - r, cy, cx + r, cy, c, 1.8)
            + P(f"M{cx - r * .86},{cy - r * .5} Q{cx},{cy - r * .2} {cx + r * .86},{cy - r * .5}", "none", c, 1.8)
            + P(f"M{cx - r * .86},{cy + r * .5} Q{cx},{cy + r * .2} {cx + r * .86},{cy + r * .5}", "none", c, 1.8))


def oui(cx, cy, r=14):
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{VERT}" stroke="{BLANC}" stroke-width="2"/>'
            + P(f"M{cx - r * .45},{cy} L{cx - r * .1},{cy + r * .38} L{cx + r * .5},{cy - r * .38}", "none", BLANC, 3))


def non(cx, cy, r=14):
    k = r * .38
    return (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{ROUGE}" stroke="{BLANC}" stroke-width="2"/>'
            + L(cx - k, cy - k, cx + k, cy + k, BLANC, 3) + L(cx - k, cy + k, cx + k, cy - k, BLANC, 3))


def maison(cx, base, w=90, mur=BLANC, c=VERT, fenetre="#f6c453", tirets=""):
    h = w * .55
    d = f' stroke-dasharray="{tirets}"' if tirets else ""
    s = R(cx - w * .4, base - h, w * .8, h, mur, c, 2, 2.5, tirets)
    s += (f'<path d="M{cx - w * .52},{base - h} L{cx},{base - h - w * .42} L{cx + w * .52},{base - h} Z" '
          f'fill="{c if not tirets else BLANC}" stroke="{c}" stroke-width="2.5" stroke-linejoin="round"{d}/>')
    if fenetre:
        s += R(cx - w * .28, base - h * .72, w * .2, w * .2, fenetre, c, 1, 1.5)
        s += R(cx + w * .06, base - h * .66, w * .2, h * .66, c, "none", 1, 0)
    return s


def mur(x, y, w, h):
    s = R(x, y, w, h, "#d9a38a", "#9c4a2f", 2, 1.5)
    rang, yy = 0, y
    while yy < y + h - 1:
        s += L(x, yy, x + w, yy, "#9c4a2f", 1.2)
        xm = x + (w * .5 if rang % 2 else w * .25)
        s += L(xm, yy, xm, min(yy + 16, y + h), "#9c4a2f", 1.2)
        yy += 16
        rang += 1
    return s


def enregistrer(nom, largeur, hauteur, titre, *formes):
    svg = (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {largeur} {hauteur}" role="img" '
           f'aria-label="{escape(titre, quote=True)}">'
           f'<rect width="{largeur}" height="{hauteur}" fill="{BLANC}"/>' + "".join(formes) + "</svg>")
    (SORTIE / f"{nom}.svg").write_text(svg, encoding="utf-8", newline="\n")
