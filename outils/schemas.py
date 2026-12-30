"""Dessine les schémas du manuel de cryptographie (fichiers SVG dans schemas/).
Usage, depuis ManuelCrypto/ :  python outils/schemas.py"""
import math
import random
from dessin import *

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


# ---------- pictogrammes ----------
def pave(x, y, w, h, t, fond=BLANC, bord=TRAIT, c=ENCRE, taille=14, mono=False, gras=True, rx=8):
    return R(x, y, w, h, fond, bord, rx, 2) + T(x + w / 2, y + h / 2 + taille * .36, t, taille, c, gras, "middle", mono)


def perso(cx, cy, c=BLEU, nom="", role=""):
    s = f'<circle cx="{cx}" cy="{cy - 17}" r="12" fill="{c}"/>' + P(f"M{cx - 22},{cy + 22} Q{cx - 22},{cy} {cx},{cy} Q{cx + 22},{cy} {cx + 22},{cy + 22} Z", c, c, 1)
    if nom:
        s += T(cx, cy + 43, nom, 15, c, True)
    if role:
        s += T(cx, cy + 61, role, 13, GRIS)
    return s


def cle(cx, cy, c=ORANGE, e=1.0):
    r = 9 * e
    return (f'<circle cx="{cx - 14 * e}" cy="{cy}" r="{r}" fill="{BLANC}" stroke="{c}" stroke-width="{5 * e}"/>'
            + L(cx - 4 * e, cy, cx + 24 * e, cy, c, 5 * e) + L(cx + 22 * e, cy, cx + 22 * e, cy + 9 * e, c, 5 * e) + L(cx + 13 * e, cy, cx + 13 * e, cy + 7 * e, c, 5 * e))


def cadenas(cx, cy, c=VERT, e=1.0, ouvert=False):
    a = 11 * e
    if ouvert:
        anse = P(f"M{cx - a},{cy - 5 * e} L{cx - a},{cy - 17 * e} A{a},{a} 0 0 1 {cx + a},{cy - 17 * e} L{cx + a},{cy - 14 * e}", "none", c, 4 * e)
    else:
        anse = P(f"M{cx - a},{cy - 5 * e} L{cx - a},{cy - 13 * e} A{a},{a} 0 0 1 {cx + a},{cy - 13 * e} L{cx + a},{cy - 5 * e}", "none", c, 4 * e)
    return (anse + R(cx - 18 * e, cy - 5 * e, 36 * e, 27 * e, c, "none", 4 * e, 0)
            + f'<circle cx="{cx}" cy="{cy + 6 * e}" r="{4 * e}" fill="{BLANC}"/>' + L(cx, cy + 8 * e, cx, cy + 14 * e, BLANC, 3 * e))


def doc(cx, cy, c=BLEU, brouille=False, e=1.0):
    w, h = 40 * e, 50 * e
    x, y = cx - w / 2, cy - h / 2
    s = R(x, y, w, h, SOMBRE if brouille else BLANC, SOMBRE if brouille else c, 4, 2.5)
    for i in range(4):
        yy = y + 11 * e + i * 9 * e
        s += L(x + 8 * e, yy, x + w - (8 if i < 3 else 18) * e, yy, BLANC if brouille else c, 2.5, "3 6" if brouille else "")
    return s


def bits(x, y, mot, cw=26, c="#f6c453", b="#b7860b", ecart=0):
    s = ""
    for k, v in enumerate(mot):
        xx = x + k * cw + (ecart if k > 3 else 0)
        s += R(xx, y, cw - 3, 32, c if v == "1" else "#eef0f3", b if v == "1" else TRAIT, 4, 1.5) + T(xx + (cw - 3) / 2, y + 22, v, 16, ENCRE, v == "1", "middle", True)
    return s


def lettres(x, y, mot, fonds, cw=38, h=36, bord=GRIS, taille=18):
    return "".join(R(x + i * cw, y, cw - 4, h, f, bord, 5, 1.5) + T(x + i * cw + (cw - 4) / 2, y + h / 2 + 6, l, taille, ENCRE, True, "middle", True)
                   for i, (l, f) in enumerate(zip(mot, fonds)))


def fleche_courbe(d, x, y, angle, c, ep=3.5):
    return P(d, "none", c, ep) + f'<path d="M0,0 L-14,-7 L-14,7 Z" transform="translate({x},{y}) rotate({angle})" fill="{c}"/>'


# ---------- partie 1 ----------
def s01_personnages():
    enregistrer(
        "01-personnages", 760, 268, "Alice écrit à Bob, Ève écoute, Mallory modifie, Trent garantit",
        perso(80, 96, BLEU, "Alice", "envoie"), perso(680, 96, BLEU, "Bob", "reçoit"), F(120, 96, 640, 96, BLEU, 4),
        R(318, 34, 124, 36, BLANC, BLEU, 18, 2), T(380, 57, "le message", 15, BLEU, True),
        P("M250,106 L250,160", "none", VIOLET, 3), f'<path d="M250,170 L243,156 L257,156 Z" fill="{VIOLET}"/>', perso(250, 196, VIOLET, "", ""),
        T(286, 192, "Ève", 15, VIOLET, True, "start"), T(286, 211, "elle écoute", 13, GRIS, False, "start"),
        F(500, 172, 500, 104, ROUGE, 3.5), perso(500, 196, ROUGE, "", ""), T(536, 192, "Mallory", 15, ROUGE, True, "start"), T(536, 211, "il modifie, il ment", 13, GRIS, False, "start"),
        R(130, 228, 500, 32, VERT_C, VERT, 8, 1.5), T(380, 249, "Trent, le tiers de confiance : il garantit qui est qui", 14, VERT, True))


def s02_chiffrer():
    def ligne(y, titre, a, b, c, cc, m1, m2, f1, f2):
        return [T(20, y + 4, titre, 15, c, True, "start"), pave(20, y + 14, 190, 48, a, f1, GRIS, BLANC if f1 == SOMBRE else ENCRE, 18, True),
                F(214, y + 38, 262, y + 38, c, 3.5), R(268, y + 6, 224, 64, cc, c, 10, 2.5), T(380, y + 32, m1, 15, c, True), T(380, y + 53, m2, 14, ENCRE),
                F(496, y + 38, 544, y + 38, c, 3.5), pave(550, y + 14, 190, 48, b, f2, GRIS, BLANC if f2 == SOMBRE else ENCRE, 18, True)]
    enregistrer(
        "02-chiffrer", 760, 246, "Chiffrer avec la clé, déchiffrer avec la clé",
        *ligne(22, "CHIFFRER", "RDV 14H", "UGY 14K", ROUGE, ROUGE_C, "l'algorithme : César", "+3 sur chaque lettre", BLANC, SOMBRE),
        *ligne(152, "DÉCHIFFRER", "UGY 14K", "RDV 14H", VERT, VERT_C, "l'algorithme : César", "−3 sur chaque lettre", SOMBRE, BLANC),
        cle(362, 116, ORANGE, .9), T(396, 121, "la clé : 3", 15, ORANGE, True, "start"))


def s03_trois():
    f = []
    for i, (t, but, a, b, ret, m, c, cc) in enumerate((("ENCODER", "changer de format", "CIEL", "Q0lFTA==", "Tout le monde relit", None, ORANGE, ORANGE_C),
                                                      ("CHIFFRER", "garder un secret", "CIEL", "KQMT", "Avec la clé seulement", "cle", VERT, VERT_C),
                                                      ("HACHER", "prendre une empreinte", "CIEL", "64 caractères", "Aucun retour possible", "non", BLEU, BLEU_C))):
        x = 12 + i * 249
        f += [R(x, 12, 238, 252, cc, c, 12, 2.5), T(x + 119, 42, t, 18, c, True), T(x + 119, 64, but, 14, GRIS),
              pave(x + 49, 78, 140, 38, a, BLANC, GRIS, ENCRE, 18, True), F(x + 88, 122, x + 88, 158, c, 3.5),
              pave(x + 34, 164, 170, 38, b, SOMBRE, SOMBRE, BLANC, 16, True), T(x + 119, 240, ret, 15, c, True)]
        f.append(non(x + 150, 140, 12) if m == "non" else F(x + 150, 158, x + 150, 122, c, 3.5))
        if m == "cle":
            f.append(cle(x + 186, 138, ORANGE, .7))
    enregistrer("03-encoder-chiffrer-hacher", 760, 276, "Encoder, chiffrer et hacher : trois opérations différentes", *f)


def s04_dicp():
    f = []
    for i, (l, t, q1, q2, c, cc) in enumerate((("D", "Disponibilité", "Est-ce que ça", "marche ?", BLEU, BLEU_C), ("I", "Intégrité", "Est-ce que ça", "a été modifié ?", ORANGE, ORANGE_C),
                                               ("C", "Confidentialité", "Qui peut", "le lire ?", VERT, VERT_C), ("P", "Preuve", "Qui a fait quoi,", "et quand ?", VIOLET, VIOLET_C))):
        x = 10 + i * 187
        f += [R(x, 30, 178, 136, cc, c, 12, 2.5), f'<circle cx="{x + 89}" cy="32" r="22" fill="{c}" stroke="{BLANC}" stroke-width="2"/>', T(x + 89, 40, l, 22, BLANC, True),
              T(x + 89, 86, t, 17, c, True), T(x + 89, 118, q1, 15, ENCRE), T(x + 89, 139, q2, 15, ENCRE)]
    enregistrer("04-dicp", 760, 178, "Les quatre critères : disponibilité, intégrité, confidentialité, preuve", *f)


def s05_kerckhoffs():
    enregistrer(
        "05-kerckhoffs", 760, 206, "L'algorithme est public, la clé est secrète",
        R(12, 12, 362, 182, BLEU_C, BLEU, 12, 2.5), cadenas(80, 92, BLEU, 1.7), T(142, 56, "L'ALGORITHME", 17, BLEU, True, "start"), T(142, 84, "Tout le monde le connaît,", 15, ENCRE, False, "start"),
        T(142, 105, "l'ennemi aussi.", 15, ENCRE, False, "start"), T(142, 138, "PUBLIC", 18, BLEU, True, "start"), T(142, 162, "comme le modèle du cadenas", 14, GRIS, False, "start"),
        R(386, 12, 362, 182, ORANGE_C, ORANGE, 12, 2.5), cle(446, 92, ORANGE, 1.6), T(512, 56, "LA CLÉ", 17, ORANGE, True, "start"), T(512, 84, "Toute la sécurité", 15, ENCRE, False, "start"),
        T(512, 105, "repose sur elle.", 15, ENCRE, False, "start"), T(512, 138, "SECRÈTE", 18, ORANGE, True, "start"), T(512, 162, "comme la combinaison", 14, GRIS, False, "start"))


def s06_taille_cle():
    f = []
    for i, n in enumerate((1, 2, 3, 4, 5)):
        y, k = 16 + i * 36, 2 ** n
        f += [T(96, y + 19, f"{n} bit{'s' if n > 1 else ''}", 15, ENCRE, True, "end")]
        f += [R(112 + j * 16, y + 2, 13, 24, ORANGE, "none", 3, 0) for j in range(k)]
        f.append(T(112 + k * 16 + 10, y + 20, f"{k} clés", 15, ORANGE, True, "start"))
    f += [L(20, 204, 740, 204, TRAIT, 2), T(380, 230, "Un bit de plus = deux fois plus de clés à essayer", 16, ROUGE, True)]
    enregistrer("06-taille-de-cle", 760, 244, "Chaque bit ajouté double le nombre de clés", *f)


def s07_octet():
    f = [T(24, 44, "Lettre", 15, GRIS, False, "start"), pave(330, 18, 100, 40, "A", BLANC, BLEU, BLEU, 22, True), T(450, 44, "numéro 65", 15, GRIS, False, "start"),
         F(380, 62, 380, 86, GRIS, 3), T(24, 116, "1 octet = 8 bits", 15, GRIS, False, "start")]
    for k, v in enumerate("01000001"):
        x = 208 + k * 42 + (12 if k > 3 else 0)
        f += [R(x, 92, 38, 40, "#f6c453" if v == "1" else "#eef0f3", "#b7860b" if v == "1" else TRAIT, 5, 1.8), T(x + 19, 119, v, 20, ENCRE, v == "1", "middle", True),
              T(x + 19, 150, str(2 ** (7 - k)), 13, ENCRE if v == "1" else "#8b949e", v == "1")]
    f += [T(566, 118, "64 + 1 = 65", 16, ENCRE, True, "start"), P("M208,160 L208,167 L372,167 L372,160", "none", ROUGE, 2.5), P("M388,160 L388,167 L552,167 L552,160", "none", ROUGE, 2.5),
          pave(265, 176, 50, 40, "4", ROUGE_C, ROUGE, ROUGE, 22, True), pave(445, 176, 50, 40, "1", ROUGE_C, ROUGE, ROUGE, 22, True),
          T(24, 202, "2 chiffres hexa", 15, GRIS, False, "start"), T(566, 202, "4 × 16 + 1 = 65", 16, ENCRE, True, "start")]
    enregistrer("07-octet", 760, 230, "La lettre A : 65, soit 01000001 en binaire et 41 en hexadécimal", *f)


def s08_base64():
    f = [T(20, 40, "3 octets", 15, GRIS, False, "start"), T(20, 116, "24 bits", 15, GRIS, False, "start"), T(20, 206, "4 paquets de 6", 15, GRIS, False, "start"), T(20, 256, "4 caractères", 15, GRIS, False, "start")]
    mot = "".join(f"{b:08b}" for b in b"Man")
    fonds = (("#cfe2f8", BLEU), ("#cfead1", VERT), ("#ffdfb8", ORANGE), ("#e3cdee", VIOLET))
    for i, (l, n) in enumerate((("M", 77), ("a", 97), ("n", 110))):
        f.append(pave(150 + i * 196, 14, 188, 40, f"{l}  =  {n}", BLANC, SOMBRE, ENCRE, 18, True))
        f.append(L(244 + i * 196, 56, 244 + i * 196, 86, TRAIT, 2.5))
    for k, v in enumerate(mot):
        fo, bo = fonds[k // 6]
        f += [R(150 + k * 24.5, 92, 21.5, 36, fo, bo, 3, 1.4), T(150 + k * 24.5 + 10.75, 116, v, 16, ENCRE, True, "middle", True)]
    for i, l in enumerate("TWFu"):
        v = int(mot[i * 6:i * 6 + 6], 2)
        fo, bo = fonds[i]
        cx = 150 + i * 147 + 72
        f += [F(cx, 134, cx, 172, bo, 3), pave(cx - 40, 178, 80, 38, str(v), fo, bo, ENCRE, 18, True), pave(cx - 40, 230, 80, 40, l, bo, bo, BLANC, 22, True)]
    enregistrer("08-base64", 760, 284, "Base64 : trois octets redécoupés en quatre paquets de 6 bits", *f)


def s09_xor():
    def bloc(x, titre, a, b, c, na, nb, nc, coul, cc):
        s = [R(x, 12, 362, 218, cc, coul, 12, 2.5), T(x + 181, 40, titre, 17, coul, True)]
        for y, n, m, col, bo in ((54, na, a, "#f6c453", "#b7860b"), (98, nb, b, "#ffb870", ORANGE), (158, nc, c, "#f6c453", "#b7860b")):
            s += [T(x + 14, y + 22, n, 14, ENCRE, True, "start"), bits(x + 96, y, m, 28, col, bo)]
        return s + [L(x + 14, 144, x + 330, 144, coul, 2.5), T(x + 344, 122, "⊕", 20, ORANGE, True)]
    m, k = 0x41, 0x2A
    b = lambda v: f"{v:08b}"
    enregistrer(
        "09-xor", 760, 278, "Deux XOR avec la même clé rendent le message",
        *bloc(12, "CHIFFRER", b(m), b(k), b(m ^ k), "message", "clé 0x2A", "chiffré", ROUGE, ROUGE_C), T(193, 216, "« A » (0x41) devient « k » (0x6B)", 15, ROUGE, True),
        *bloc(386, "DÉCHIFFRER", b(m ^ k), b(k), b(m), "chiffré", "clé 0x2A", "message", VERT, VERT_C), T(567, 216, "on retrouve « A » (0x41)", 15, VERT, True),
        T(380, 260, "Bit de clé à 1 : on inverse.   Bit de clé à 0 : on ne touche à rien.", 15, ORANGE, True))


def s10_horloge():
    f = []

    def cadran(cx, cy, r, n, noms, dep, pas, taille):
        s = [f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="{BLANC}" stroke="{SOMBRE}" stroke-width="3"/>']
        for i in range(n):
            a = 2 * math.pi * i / n - math.pi / 2
            x, y = cx + (r - 16) * math.cos(a), cy + (r - 16) * math.sin(a)
            fin = (dep + pas) % n
            if i in (dep, fin):
                s.append(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="{taille * .8:.1f}" fill="{BLEU if i == dep else VERT}"/>')
            s.append(T(round(x, 1), round(y + taille * .36, 1), noms[i], taille, BLANC if i in (dep, fin) else ENCRE, i in (dep, fin)))
        rr = r - 38
        a1, a2 = (2 * math.pi * v / n - math.pi / 2 for v in (dep + .15, dep + pas - .2))
        x1, y1, x2, y2 = cx + rr * math.cos(a1), cy + rr * math.sin(a1), cx + rr * math.cos(a2), cy + rr * math.sin(a2)
        s.append(fleche_courbe(f"M{x1:.1f},{y1:.1f} A{rr},{rr} 0 0 1 {x2:.1f},{y2:.1f}", round(x2 + 8 * math.cos(a2 + math.pi / 2), 1), round(y2 + 8 * math.sin(a2 + math.pi / 2), 1), round(math.degrees(a2) + 90), ORANGE))
        return s
    f += cadran(170, 132, 112, 12, ["12"] + [str(i) for i in range(1, 12)], 10, 5, 17) + [T(170, 128, "+ 5", 20, ORANGE, True), T(170, 150, "heures", 14, GRIS)]
    f += cadran(570, 132, 120, 26, list(ALPHA), 25, 3, 14) + [T(570, 128, "+ 3", 20, ORANGE, True), T(570, 150, "lettres", 14, GRIS)]
    f += [T(170, 282, "10 h + 5 h = 3 h", 17, ENCRE, True), T(170, 304, "15 mod 12 = 3", 15, GRIS), T(570, 282, "Z + 3 = C", 17, ENCRE, True), T(570, 304, "28 mod 26 = 2", 15, GRIS),
          L(370, 20, 370, 300, TRAIT, 2)]
    enregistrer("10-modulo", 760, 318, "Le modulo tourne en rond, comme une horloge", *f)


# ---------- partie 2 ----------
def s11_disque():
    cx, cy = 190, 190
    f = [f'<circle cx="{cx}" cy="{cy}" r="176" fill="{BLEU_C}" stroke="{BLEU}" stroke-width="3"/>', f'<circle cx="{cx}" cy="{cy}" r="136" fill="{ROUGE_C}" stroke="{ROUGE}" stroke-width="3"/>',
         f'<circle cx="{cx}" cy="{cy}" r="96" fill="{BLANC}" stroke="{ROUGE}" stroke-width="2"/>']
    for i in range(26):
        a = 2 * math.pi * i / 26 - math.pi / 2
        b = a + math.pi / 26
        f.append(L(round(cx + 96 * math.cos(b), 1), round(cy + 96 * math.sin(b), 1), round(cx + 176 * math.cos(b), 1), round(cy + 176 * math.sin(b), 1), "#d8dee5", 1))
        f += [T(round(cx + 156 * math.cos(a), 1), round(cy + 156 * math.sin(a) + 6, 1), ALPHA[i], 17, BLEU, True), T(round(cx + 116 * math.cos(a), 1), round(cy + 116 * math.sin(a) + 6, 1), ALPHA[(i + 3) % 26], 17, ROUGE, True)]
    f += [R(173, 16, 34, 78, "none", ORANGE, 8, 3.5), T(cx, cy - 6, "clé", 16, GRIS), T(cx, cy + 24, "3", 32, ORANGE, True),
          T(400, 60, "Disque extérieur : le message", 16, BLEU, True, "start"), T(400, 86, "Disque intérieur : le chiffré", 16, ROUGE, True, "start"), T(400, 118, "Tourné de 3 crans, A tombe sur D.", 15, ENCRE, False, "start"),
          lettres(400, 146, "BONJOUR", [BLEU_C] * 7, 48, 44, BLEU, 21)]
    f += [F(422 + i * 48, 196, 422 + i * 48, 226, ORANGE, 3) for i in range(7)]
    f += [lettres(400, 232, "ERQMRXU", [ROUGE_C] * 7, 48, 44, ROUGE, 21), T(400, 310, "Pour déchiffrer : on lit de l'intérieur", 15, GRIS, False, "start"), T(400, 331, "vers l'extérieur.", 15, GRIS, False, "start")]
    enregistrer("11-disque-cesar", 760, 380, "Le disque de César réglé sur la clé 3", *f)


def s12_frequences():
    # fréquences usuelles du français, en %, arrondies
    fr = dict(zip(ALPHA, (7.6, .9, 3.3, 3.7, 14.7, 1.1, .9, .7, 7.5, .5, .1, 5.5, 3.0, 7.1, 5.4, 3.0, 1.4, 6.6, 7.9, 7.2, 6.3, 1.6, .1, .4, .3, .1)))
    f = []
    for y0, dec, c, clair, haut in ((132, 0, BLEU, "#a9c9ee", "En français : le E domine"), (316, 3, ROUGE, "#f0a9b4", "Après un César de clé 3 : même forme, le pic passe de E à H")):
        f += [T(24, y0 - 104, haut, 16, c, True, "start"), L(20, y0, 740, y0, GRIS, 1.5)]
        for i, l in enumerate(ALPHA):
            v = fr[ALPHA[(i - dec) % 26]] * 6
            x = 24 + i * 27.6
            pic = v > 80
            f += [R(round(x, 1), round(y0 - v, 1), 21, round(v, 1), c if pic else clair, "none", 2, 0), T(round(x + 10.5, 1), y0 + 17, l, 14, c if pic else ENCRE, pic)]
    enregistrer("12-frequences", 760, 346, "Les fréquences des lettres survivent au décalage", *f)


def s13_transposition():
    coul = {"C": ("#cfe2f8", BLEU), "I": ("#ffdfb8", ORANGE), "E": ("#cfead1", VERT), "L": ("#e3cdee", VIOLET)}
    msg = "RENDEZVOUSAMIDIX"
    f = [T(20, 28, "1. J'écris en lignes", 15, ENCRE, True, "start"), T(300, 28, "2. Je lis colonne par colonne, dans l'ordre 1, 2, 3, 4", 15, ENCRE, True, "start")]
    for i, (k, o) in enumerate(zip("CIEL", (1, 3, 2, 4))):
        fo, bo = coul[k]
        x = 24 + i * 56
        f += [pave(x, 44, 50, 40, k, bo, bo, BLANC, 20, True), T(x + 25, 104, str(o), 17, bo, True)]
        for j in range(4):
            f += [R(x, 114 + j * 42, 50, 38, fo, bo, 5, 1.5), T(x + 25, 140 + j * 42, msg[j * 4 + i], 19, ENCRE, True, "middle", True)]
    for n, (k, i) in enumerate((("C", 0), ("E", 2), ("I", 1), ("L", 3))):
        fo, bo = coul[k]
        y = 50 + n * 58
        f += [f'<circle cx="316" cy="{y + 21}" r="15" fill="{bo}"/>', T(316, y + 27, str(n + 1), 16, BLANC, True), T(342, y + 27, f"colonne {k}", 15, bo, True, "start"),
              lettres(452, y, msg[i::4], [fo] * 4, 52, 42, bo, 20)]
        if n < 3:
            f.append(F(684, y + 21, 684, y + 74, GRIS, 2.5))
    f.append(R(20, 296, 720, 38, ROUGE_C, ROUGE, 8, 2))
    f.append(T(380, 321, "REUI  NVAI  EZSD  DOMX", 19, ROUGE, True, "middle", True))
    enregistrer("13-transposition", 760, 346, "La transposition par colonnes avec la clé CIEL", *f)


def s14_vigenere():
    def bloc(y, titre, dec, chif, c, cc, conc):
        t2 = [("#ffe08a" if l == "T" else BLANC) for l in "ATTAQUE"]
        s = [R(12, y, 736, 134, cc, c, 12, 2.5), T(30, y + 30, titre, 17, c, True, "start"), T(30, y + 58, conc[0], 15, ENCRE, False, "start"), T(30, y + 79, conc[1], 15, ENCRE, False, "start"),
             lettres(330, y + 12, "ATTAQUE", t2, 58, 36, GRIS, 19)]
        for i, d in enumerate(dec):
            s.append(T(330 + i * 58 + 27, y + 72, f"+{d}", 16, ORANGE, True))
        return s + [lettres(330, y + 86, chif, t2, 58, 36, c, 19)]
    ces = "".join(ALPHA[(ALPHA.index(l) + 3) % 26] for l in "ATTAQUE")
    enregistrer(
        "14-vigenere", 760, 302, "César décale toujours pareil, Vigenère change à chaque lettre",
        *bloc(12, "CÉSAR, clé 3", [3] * 7, ces, ROUGE, ROUGE_C, ("Les deux T donnent", "deux fois W.")),
        *bloc(156, "VIGENÈRE, clé CIEL", [2, 8, 4, 11, 2, 8, 4], "CBXLSCI", VERT, VERT_C, ("Les deux T donnent", "B, puis X.")))


def s15_kasiski():
    fonds = ("#cfe2f8", "#ffdfb8", "#cfead1", "#e3cdee")
    bords = (BLEU, ORANGE, VERT, VIOLET)
    f = [T(20, 28, "La clé fait 4 lettres : elle recommence toutes les 4 positions.", 15, ENCRE, True, "start")]
    for i in range(16):
        k = i % 4
        x = 22 + i * 45
        f += [R(x, 42, 40, 42, fonds[k], bords[k], 5, 1.6), T(x + 20, 69, str(i + 1), 17, ENCRE, True), T(x + 20, 104, "CIEL"[k], 16, bords[k], True, "middle", True)]
    for k in range(4):
        x = 14 + k * 185
        f += [R(x, 126, 176, 84, fonds[k], bords[k], 10, 2), T(x + 88, 154, f"n° {k + 1}, {k + 5}, {k + 9}, {k + 13}…", 16, ENCRE, True), T(x + 88, 177, "même décalage :", 14, ENCRE), T(x + 88, 197, "un simple César", 14, bords[k], True)]
    enregistrer("15-kasiski", 760, 222, "Quatre César entrelacés", *f)


def s16_enigma():
    f = [R(12, 12, 736, 226, "#f6f7f9", SOMBRE, 14, 2.5), pave(30, 66, 96, 44, "clavier", BLANC, BLEU, BLEU, 15), pave(30, 164, 96, 44, "lampes", BLANC, ORANGE, ORANGE, 15),
         R(172, 48, 92, 178, BLANC, GRIS, 8, 2), T(218, 128, "tableau", 14, ENCRE, True), T(218, 146, "de câbles", 14, ENCRE, True)]
    for i in range(3):
        x = 306 + i * 92
        f += [R(x, 48, 72, 178, VERT_C, VERT, 18, 2.5), T(x + 36, 128, "rotor", 14, VERT, True), T(x + 36, 148, str(i + 1), 17, VERT, True), fleche_courbe(f"M{x + 20},36 A20,12 0 0 1 {x + 50},33", x + 58, 40, 45, VERT, 2.5)]
    f += [R(610, 48, 110, 178, ROUGE_C, ROUGE, 8, 2.5), T(665, 146, "réflecteur", 15, ROUGE, True)]
    f += [L(128, 88, 640, 88, BLEU, 4), P("M640,88 Q690,88 690,112 M690,162 Q690,186 640,186", "none", BLEU, 4), L(690, 112, 690, 126, BLEU, 4), L(690, 156, 690, 164, BLEU, 4), F(640, 186, 130, 186, ORANGE, 4),
          T(150, 78, "A", 18, BLEU, True), T(150, 176, "G", 18, ORANGE, True), T(380, 264, "Les rotors tournent à chaque touche : la même lettre donne un autre résultat la fois suivante.", 14, ENCRE, True)]
    enregistrer("16-enigma", 760, 280, "Le trajet du courant dans la machine Enigma (lettres d'exemple)", *f)


def s17_masque():
    f = [pave(26, 104, 150, 56, "LKJ", SOMBRE, SOMBRE, BLANC, 26, True), T(101, 184, "ce que voit l'espion", 14, GRIS)]
    for y, k, r, c in ((24, "XQB", "OUI", VERT), (104, "YWW", "NON", ROUGE), (184, "autre", "…", GRIS)):
        f += [P(f"M180,132 C220,132 220,{y + 28} 252,{y + 28}", "none", GRIS, 3), cle(286, y + 28, ORANGE, .9), T(330, y + 34, f"clé {k}" if k != "autre" else "une autre clé", 17, ORANGE, True, "start"),
              F(462, y + 28, 530, y + 28, GRIS, 3), pave(540, y, 190, 56, r if r != "…" else "un autre mot", BLANC, c, c, 26 if r != "…" else 17, r != "…")]
    f.append(T(380, 274, "Toutes les réponses sont possibles : rien ne dit laquelle est la bonne.", 15, ROUGE, True))
    enregistrer("17-masque-jetable", 760, 290, "Un même chiffré peut donner OUI ou NON selon la clé", *f)


# ---------- partie 3 ----------
def s18_symetrique():
    enregistrer(
        "18-symetrique", 760, 190, "Une seule clé, partagée par Alice et Bob",
        perso(60, 78, BLEU, "Alice"), doc(148, 80), F(176, 80, 226, 80, GRIS, 3), cadenas(262, 78, VERT, 1.2), F(298, 80, 344, 80, GRIS, 3), doc(380, 80, SOMBRE, True), F(408, 80, 458, 80, GRIS, 3),
        cadenas(496, 78, VERT, 1.2, True), F(532, 80, 582, 80, GRIS, 3), doc(612, 80), perso(700, 78, BLEU, "Bob"),
        cle(256, 134, ORANGE, 1), cle(490, 134, ORANGE, 1), L(292, 134, 462, 134, ORANGE, 2.5, "6 6"), T(377, 126, "la même clé", 15, ORANGE, True),
        T(377, 174, "Problème : comment lui donner cette clé sans qu'Ève la copie ?", 15, ROUGE, True))


def s19_ecb():
    dessin = ("............", "...######...", "..########..", ".##########.", ".##..##..##.", ".##..##..##.", ".##########.", ".#.######.#.", ".##......##.", "..########..", "...######...", "............")
    random.seed(7)
    f = []
    for n, (t, s, c, x) in enumerate((("L'image de départ", "", ENCRE, 40), ("Chiffrée en ECB", "le dessin se voit encore", ROUGE, 285), ("Chiffrée en GCM", "plus aucun motif", VERT, 530))):
        f.append(T(x + 96, 28, t, 17, c, True))
        for j, l in enumerate(dessin):
            for i, p in enumerate(l):
                if n == 0:
                    co = "#f6c453" if p == "#" else "#dbeafe"
                elif n == 1:
                    co = "#6d5b8f" if p == "#" else "#7fae9b"
                else:
                    co = random.choice(("#6d5b8f", "#7fae9b", "#c98b6b", "#56789a", "#b9a25a", "#8a4f6d"))
                f.append(f'<rect x="{x + i * 16}" y="{42 + j * 16}" width="16" height="16" fill="{co}"/>')
        f.append(R(x, 42, 192, 192, "none", c, 0, 2.5))
        f.append(T(x + 96, 260, s, 15, c, True))
    enregistrer("19-ecb-gcm", 760, 276, "ECB laisse voir le dessin, GCM le fait disparaître", *f)


def s20_nombre_cles():
    f = []
    noms = "ABCDE"
    pts = lambda cx: [(cx + 82 * math.cos(2 * math.pi * i / 5 - math.pi / 2), 138 + 82 * math.sin(2 * math.pi * i / 5 - math.pi / 2)) for i in range(5)]
    f += [R(12, 12, 362, 276, ROUGE_C, ROUGE, 12, 2.5), T(193, 40, "SYMÉTRIQUE", 17, ROUGE, True), R(386, 12, 362, 276, VERT_C, VERT, 12, 2.5), T(567, 40, "ASYMÉTRIQUE", 17, VERT, True)]
    p = pts(193)
    p = [(193 + (x - 193) * .92, y * .92 + 24) for x, y in p]
    f += [L(round(p[i][0], 1), round(p[i][1], 1), round(p[j][0], 1), round(p[j][1], 1), ORANGE, 2.5) for i in range(5) for j in range(i)]
    q = [(x + 374, y) for x, y in p]
    for l, c in ((p, ROUGE), (q, VERT)):
        for (x, y), n in zip(l, noms):
            f += [f'<circle cx="{x:.1f}" cy="{y:.1f}" r="17" fill="{c}" stroke="{BLANC}" stroke-width="2"/>', T(round(x, 1), round(y + 6, 1), n, 16, BLANC, True)]
    f += [cle(round(x + (35 if x > 560 else -39), 1), round(y + d, 1), k, .6) for x, y in q for d, k in ((-9, BLEU), (9, ROUGE))]
    f += [T(193, 252, "5 personnes = 10 clés secrètes", 16, ENCRE, True), T(193, 274, "une par trait ; à 1 000 : 499 500", 14, GRIS), T(567, 252, "5 personnes = 5 paires", 16, ENCRE, True), T(567, 274, "une paire par personne ; à 1 000 : 1 000", 14, GRIS)]
    enregistrer("20-nombre-de-cles", 760, 300, "Une clé par couple de personnes, ou une paire par personne", *f)


def s21_deux_usages():
    def ligne(y, titre, c, cc, g1, g2, c1, d1, d2, c2):
        return [R(12, y, 736, 138, cc, c, 12, 2.5), T(30, y + 30, titre, 17, c, True, "start"), perso(76, y + 74, BLEU, "Alice"), F(372, y + 76, 432, y + 76, GRIS, 3.5),
                cle(154, y + 76, c1, 1.1), T(192, y + 72, g1, 14, ENCRE, True, "start"), T(192, y + 92, g2, 15, c1, True, "start"),
                cle(464, y + 76, c2, 1.1), T(502, y + 72, d1, 14, ENCRE, True, "start"), T(502, y + 92, d2, 15, c2, True, "start"), ]
    enregistrer(
        "21-deux-usages", 760, 336, "Chiffrer avec la clé publique de Bob, signer avec sa propre clé privée",
        *ligne(12, "ENVOYER UN SECRET À BOB", VERT, VERT_C, "Elle chiffre avec", "la clé publique de Bob", BLEU, "Bob déchiffre avec", "sa clé privée", ROUGE), perso(700, 86, BLEU, "Bob"),
        *ligne(160, "SIGNER UN DOCUMENT", VIOLET, VIOLET_C, "Elle signe avec", "sa clé privée", ROUGE, "Tous vérifient avec", "la clé publique d'Alice", BLEU), perso(700, 234, GRIS, "Tous"),
        cle(196, 316, BLEU, .7), T(222, 321, "clé publique : à tout le monde", 14, BLEU, True, "start"), cle(466, 316, ROUGE, .7), T(492, 321, "clé privée : à une seule personne", 14, ROUGE, True, "start"))


def s22_hybride():
    enregistrer(
        "22-hybride", 760, 262, "Le fichier est chiffré en AES, la clé AES est chiffrée avec la clé publique",
        R(12, 12, 520, 108, BLEU_C, BLEU, 12, 2.5), T(28, 36, "1. Le gros fichier, en AES : rapide", 15, BLEU, True, "start"), doc(76, 78, BLEU, False, 1.1), F(110, 80, 196, 80, GRIS, 3), cle(250, 80, ORANGE, 1.1), T(250, 108, "clé AES au hasard", 13, ORANGE, True), F(300, 80, 400, 80, GRIS, 3), doc(440, 78, BLEU, True, 1.1),
        R(12, 136, 520, 108, VERT_C, VERT, 12, 2.5), T(28, 160, "2. La petite clé, en RSA : lent, mais 32 octets", 15, VERT, True, "start"), cle(76, 204, ORANGE, 1.1), F(116, 204, 196, 204, GRIS, 3), cle(250, 204, BLEU, 1.1), T(250, 232, "publique de Bob", 13, BLEU, True), F(300, 204, 396, 204, GRIS, 3),
        R(410, 178, 62, 48, SOMBRE, SOMBRE, 6, 1), cle(438, 200, ORANGE, .8),
        F(536, 66, 594, 108, GRIS, 3.5), F(536, 190, 594, 148, GRIS, 3.5), R(600, 60, 148, 136, BLANC, SOMBRE, 12, 3), T(674, 90, "Le colis envoyé", 15, ENCRE, True), doc(642, 138, BLEU, True), R(676, 118, 56, 42, SOMBRE, SOMBRE, 6, 1), cle(702, 137, ORANGE, .7), T(674, 220, "Bob ouvre la clé,", 14, GRIS), T(674, 239, "puis le fichier.", 14, GRIS))


def s23_peinture():
    J, Ro, B, O, V, Br = "#f7d038", "#d7263d", "#2468c9", "#ef7d1a", "#3f9b45", "#74492b"

    def pot(cx, cy, c):
        return (P(f"M{cx - 24},{cy - 16} L{cx - 20},{cy + 24} L{cx + 20},{cy + 24} L{cx + 24},{cy - 16} Z", c, SOMBRE, 2)
                + f'<ellipse cx="{cx}" cy="{cy - 16}" rx="24" ry="7" fill="{c}" stroke="{SOMBRE}" stroke-width="2"/>')
    f = [R(262, 8, 236, 392, VIOLET_C, VIOLET, 12, 2, "7 6"), T(380, 32, "Ce que voit Ève", 16, VIOLET, True), T(130, 32, "Alice", 17, BLEU, True), T(630, 32, "Bob", 17, BLEU, True)]
    f += [pot(380, 76, J), T(380, 122, "départ : jaune", 14, ENCRE, True), F(346, 76, 224, 76, GRIS, 2.5), F(414, 76, 536, 76, GRIS, 2.5), pot(190, 76, J), pot(570, 76, J),
          T(130, 84, "+", 26, ENCRE, True), pot(76, 76, Ro), T(76, 122, "secret : rouge", 14, ROUGE, True), T(630, 84, "+", 26, ENCRE, True), pot(684, 76, B), T(684, 122, "secret : bleu", 14, BLEU, True)]
    f += [F(130, 128, 130, 160, GRIS, 3), F(630, 128, 630, 160, GRIS, 3), pot(130, 190, O), T(130, 236, "orange", 14, ENCRE, True), pot(630, 190, V), T(630, 236, "vert", 14, ENCRE, True),
          L(164, 180, 596, 260, O, 4), F(540, 249.6, 596, 260, O, 4), L(596, 180, 220, 249.6, V, 4), F(220, 249.6, 164, 260, V, 4)]
    f += [pot(130, 290, V), T(76, 298, "+", 26, ENCRE, True), pot(38, 290, Ro), pot(630, 290, O), T(684, 298, "+", 26, ENCRE, True), pot(722, 290, B), F(130, 322, 130, 346, GRIS, 3), F(630, 322, 630, 346, GRIS, 3)]
    f += [pave(40, 352, 180, 42, "le même brun", Br, Br, BLANC, 16), pave(540, 352, 180, 42, "le même brun", Br, Br, BLANC, 16), T(380, 330, "Elle a l'orange et le vert,", 14, ENCRE), T(380, 350, "mais ni le rouge ni le bleu :", 14, ENCRE), T(380, 376, "pas de brun pour elle", 15, VIOLET, True)]
    enregistrer("23-peinture", 760, 408, "Diffie-Hellman raconté avec des pots de peinture", *f)


def s24_mitm():
    enregistrer(
        "24-homme-du-milieu", 760, 214, "Mallory se place entre Alice et Bob",
        perso(76, 74, BLEU, "Alice"), perso(380, 74, ROUGE, "Mallory", "lit et relaie tout"), perso(684, 74, BLEU, "Bob"),
        F(230, 66, 336, 66, ORANGE, 4), F(230, 66, 120, 66, ORANGE, 4), F(530, 66, 424, 66, VIOLET, 4), F(530, 66, 640, 66, VIOLET, 4),
        T(228, 48, "secret n° 1", 15, ORANGE, True), T(532, 48, "secret n° 2", 15, VIOLET, True), T(228, 94, "« Je suis Bob »", 14, ROUGE, True), T(532, 94, "« Je suis Alice »", 14, ROUGE, True),
        R(90, 158, 580, 42, VERT_C, VERT, 8, 2), T(380, 185, "La parade : Bob signe son échange, Alice vérifie avec son certificat.", 15, VERT, True))


def s25_hachage():
    f = []
    for y, a, b, note in ((14, "Bonjour", "9172e8eec99f144f…9493bc44", ""), (72, "bonjour", "2cb4b1431b84ec15…ae23e18", ""), (130, "un film de 50 Go", "encore 64 caractères", "")):
        f += [pave(16, y, 176, 44, a, BLANC, BLEU, ENCRE, 17), F(196, y + 22, 252, y + 22, GRIS, 3), F(398, y + 22, 452, y + 22, GRIS, 3), pave(458, y, 288, 44, b, SOMBRE, SOMBRE, BLANC, 16, y < 100)]
    f += [R(258, 14, 134, 160, ROUGE_C, ROUGE, 12, 2.5), T(325, 88, "SHA-256", 19, ROUGE, True), T(325, 112, "le hachoir", 14, GRIS),
          F(602, 204, 172, 204, GRIS, 3, "8 7"), non(387, 204, 17), T(387, 244, "Revenir en arrière est impossible. Une majuscule en moins, et tout change.", 15, ROUGE, True)]
    enregistrer("25-hachage", 760, 260, "Le hachage : toujours 64 caractères, et aucun retour", *f)


def s26_sel():
    f = []
    for x, t, c, cc, l, fin in ((12, "SANS SEL", ROUGE, ROUGE_C, (("Alice", "", "9f3a…"), ("Bob", "", "9f3a…")), "Même empreinte : un cassé, deux trouvés"),
                                (386, "AVEC UN SEL", VERT, VERT_C, (("Alice", "k7Qz", "e21c…"), ("Bob", "M4xp", "70b8…")), "Deux empreintes : à casser une par une")):
        f += [R(x, 12, 362, 226, cc, c, 12, 2.5), T(x + 181, 42, t, 18, c, True)]
        for i, (n, s, h) in enumerate(l):
            y = 62 + i * 68
            f += [T(x + 16, y + 26, n, 15, BLEU, True, "start"), pave(x + 64, y, 108, 40, "Soleil2026", BLANC, GRIS, ENCRE, 14)]
            if s:
                f += [T(x + 180, y + 27, "+", 18, ENCRE, True), pave(x + 189, y, 56, 40, s, "#ffe3c2", ORANGE, ORANGE, 14, True), F(x + 248, y + 20, x + 272, y + 20, GRIS, 3)]
            else:
                f.append(F(x + 178, y + 20, x + 268, y + 20, GRIS, 3))
            f.append(pave(x + 276, y, 74, 40, h, SOMBRE, SOMBRE, BLANC, 15, True))
        f.append(T(x + 181, 222, fin, 15, c, True))
    f.append(T(380, 262, "(empreintes inventées, pour l'exemple)", 13, GRIS))
    enregistrer("26-sel", 760, 274, "Le sel rend deux mots de passe identiques différents", *f)


def s27_signature():
    enregistrer(
        "27-signature", 760, 322, "Signer avec la clé privée, vérifier avec la clé publique",
        R(12, 12, 736, 138, VIOLET_C, VIOLET, 12, 2.5), T(30, 40, "ALICE SIGNE", 17, VIOLET, True, "start"), doc(70, 90), F(98, 90, 142, 90, GRIS, 3), pave(148, 68, 104, 44, "SHA-256", BLANC, GRIS, ENCRE, 15), F(256, 90, 298, 90, GRIS, 3),
        pave(304, 68, 110, 44, "empreinte", SOMBRE, SOMBRE, BLANC, 15), F(418, 90, 462, 90, GRIS, 3), cle(502, 86, ROUGE, 1.2), T(504, 126, "clé privée d'Alice", 14, ROUGE, True), F(546, 90, 594, 90, GRIS, 3), pave(600, 68, 126, 44, "signature", VIOLET, VIOLET, BLANC, 16),
        F(380, 154, 380, 178, GRIS, 3.5), T(396, 170, "document + signature", 14, GRIS, True, "start"),
        R(12, 182, 736, 128, BLEU_C, BLEU, 12, 2.5), T(30, 210, "N'IMPORTE QUI VÉRIFIE", 17, BLEU, True, "start"), doc(62, 262, BLEU, False, .9), T(96, 270, "+", 22, ENCRE, True), pave(112, 240, 100, 44, "signature", VIOLET, VIOLET, BLANC, 15), F(216, 262, 262, 262, GRIS, 3),
        cle(302, 256, BLEU, 1.2), T(304, 296, "clé publique d'Alice", 14, BLEU, True), F(348, 262, 408, 262, GRIS, 3),
        oui(432, 238, 14), T(454, 243, "document intact, signé par Alice", 15, VERT, True, "start"), non(432, 280, 14), T(454, 285, "document modifié ou faux signataire", 15, ROUGE, True, "start"))


# ---------- partie 4 ----------
def s28_chaine():
    def carte(x, t1, t2, c, cc, ico):
        return R(x, 30, 200, 120, cc, c, 12, 2.5) + ico + T(x + 100, 113, t1, 16, c, True) + T(x + 100, 135, t2, 13, GRIS)
    enregistrer(
        "28-chaine-de-confiance", 760, 238, "La racine signe l'intermédiaire, qui signe le serveur",
        carte(12, "AC racine", "auto-signée, préinstallée", VERT, VERT_C, cadenas(112, 66, VERT, 1.1)), carte(280, "AC intermédiaire", "elle travaille au quotidien", BLEU, BLEU_C, doc(380, 64, BLEU, False, .9)),
        carte(548, "www.mabanque.fr", "le certificat du site", ORANGE, ORANGE_C, serveur(648, 67, ORANGE)),
        F(216, 90, 276, 90, VIOLET, 4), T(246, 78, "signe", 14, VIOLET, True), F(484, 90, 544, 90, VIOLET, 4), T(514, 78, "signe", 14, VIOLET, True),
        fleche_courbe("M648,158 C648,206 112,206 112,168", 112, 158, -90, GRIS, 3), T(380, 222, "Le navigateur remonte la chaîne jusqu'à une racine qu'il connaît.", 15, ENCRE, True))


def s29_tls():
    f = [pc(80, 38), T(80, 80, "Navigateur", 15, BLEU, True), serveur(680, 38), T(680, 80, "Serveur", 15, VERT, True), L(80, 90, 80, 420, TRAIT, 3), L(680, 90, 680, 420, TRAIT, 3)]

    def msg(y, sens, n, t, d, c):
        x1, x2 = (90, 670) if sens > 0 else (670, 90)
        return [F(x1, y, x2, y, c, 3), f'<circle cx="{120 if sens > 0 else 640}" cy="{y - 18}" r="13" fill="{c}"/>', T(120 if sens > 0 else 640, y - 13, n, 14, BLANC, True), T(380, y - 26, t, 15, c, True), T(380, y - 8, d, 14, ENCRE)]
    f += msg(134, 1, "1", "ClientHello", "« Je parle TLS 1.3, voici mes algorithmes et ma part ECDHE »", BLEU)
    f += msg(184, -1, "2", "ServerHello", "« Je choisis AES-256-GCM, voici ma part ECDHE »", VERT)
    f += [R(170, 194, 420, 28, ORANGE_C, ORANGE, 14, 2), T(380, 213, "Les deux calculent la même clé : la suite est chiffrée", 14, ORANGE, True)]
    f += msg(268, -1, "3", "Certificat", "« Voici ma carte d'identité »", VERT)
    f += msg(316, -1, "4", "CertificateVerify + Finished (étape 5)", "« Et la preuve que j'ai la clé privée »", VERT)
    f += [R(170, 326, 420, 28, VIOLET_C, VIOLET, 14, 2), T(380, 345, "6. Le navigateur vérifie : chaîne, nom, dates, signature", 14, VIOLET, True)]
    f += msg(406, 1, "7", "Finished", "« D'accord, on y va »", BLEU)
    f += [R(60, 420, 640, 40, SOMBRE, SOMBRE, 8, 1), cadenas(100, 438, "#7ddc8a", .7), T(392, 445, "Pages, mots de passe, images : tout passe en symétrique", 15, BLANC, True)]
    enregistrer("29-tls", 760, 470, "La poignée de main TLS 1.3, étape par étape", *f)


def s30_https():
    f = [pc(70, 84), T(70, 130, "votre PC", 15, ENCRE, True), serveur(690, 84), T(690, 130, "le site", 15, ENCRE, True), R(130, 46, 500, 88, SOMBRE, SOMBRE, 44, 1), cadenas(176, 90, "#7ddc8a", 1.1),
         T(400, 80, "pages, mots de passe, cookies,", 16, BLANC, True), T(400, 104, "adresse exacte de la page", 16, BLANC, True), T(380, 30, "CACHÉ : dans le tunnel TLS", 15, VERT, True),
         T(380, 164, "VISIBLE : sur l'étiquette", 15, ORANGE, True), pave(150, 176, 220, 36, "l'adresse IP du serveur", ORANGE_C, ORANGE, ENCRE, 15), pave(390, 176, 220, 36, "souvent, le nom du site", ORANGE_C, ORANGE, ENCRE, 15),
         T(380, 244, "Et rien ne dit que le site est honnête : vérifiez son nom.", 15, ROUGE, True)]
    enregistrer("30-https", 760, 260, "Ce que HTTPS cache et ce qui reste visible", *f)


def s31_vpn():
    enregistrer(
        "31-vpn", 760, 210, "Un tunnel chiffré à travers Internet",
        maison(80, 118, 100, BLANC, BLEU), T(80, 144, "télétravail", 15, BLEU, True), R(646, 34, 74, 84, BLANC, VERT, 3, 3), *[R(656 + (i % 3) * 20, 44 + (i // 3) * 22, 13, 13, VERT, "none", 1, 0) for i in range(9)], T(683, 144, "entreprise", 15, VERT, True),
        P("M210,88 C180,40 250,10 300,30 C340,0 440,0 470,30 C530,14 590,46 556,92 C580,140 500,160 460,146 C420,168 320,168 290,146 C230,160 180,130 210,88 Z", "#f1f3f5", TRAIT, 2.5), T(380, 44, "Internet", 15, GRIS, True),
        R(136, 72, 504, 44, SOMBRE, SOMBRE, 22, 1), doc(236, 94, BLEU, False, .55), doc(300, 94, BLEU, False, .55), T(420, 100, "tunnel chiffré", 16, BLANC, True), F(500, 94, 620, 94, "#7ddc8a", 3.5),
        T(380, 192, "De l'extérieur, on voit le tunnel, pas ce qui passe dedans.", 15, ENCRE, True))


# ---------- partie 5 ----------
def s32_contourner():
    f = [R(290, 26, 180, 200, VERT_C, VERT, 12, 3), cadenas(380, 108, VERT, 2), T(380, 184, "AES", 22, VERT, True), T(380, 207, "la porte blindée", 14, GRIS)]
    for x, y, t, s, d in ((14, 26, "Mots de passe", "« 123456 », déjà fuités", 1), (14, 98, "L'humain", "hameçonnage", 1), (14, 170, "Le hasard", "clés prévisibles", 1),
                          (546, 26, "Le code", "bug : Heartbleed", -1), (546, 98, "La configuration", "vieux TLS, mode ECB", -1), (546, 170, "Le matériel", "temps de calcul mesuré", -1)):
        f += [R(x, y, 200, 56, ROUGE_C, ROUGE, 10, 2), T(x + 100, y + 25, t, 16, ROUGE, True), T(x + 100, y + 45, s, 13, ENCRE)]
        f.append(F(x + 204, y + 28, 284, y + 28, ROUGE, 3.5) if d > 0 else F(x - 4, y + 28, 476, y + 28, ROUGE, 3.5))
    f.append(T(380, 254, "Personne ne perce la porte : on passe par les fenêtres.", 16, ROUGE, True))
    enregistrer("32-contourner", 760, 270, "Les attaques visent ce qui entoure l'algorithme", *f)


def s33_quantique():
    f = []
    for x, t, ex, al, r1, r2, c, cc, m in ((12, "ASYMÉTRIQUE", "RSA, Diffie-Hellman, ECC", "algorithme de Shor", "Cassé", "il faut le remplacer : ML-KEM, ML-DSA", ROUGE, ROUGE_C, non),
                                          (386, "SYMÉTRIQUE", "AES-256, SHA-256", "algorithme de Grover", "Affaibli, mais solide", "AES-256 garde environ 128 bits", VERT, VERT_C, oui)):
        f += [R(x, 12, 362, 200, cc, c, 12, 2.5), T(x + 181, 42, t, 18, c, True), T(x + 181, 66, ex, 15, ENCRE), pave(x + 81, 80, 200, 36, al, BLANC, VIOLET, VIOLET, 15), F(x + 181, 120, x + 181, 142, VIOLET, 3.5),
              m(x + 181 - len(r1) * 5 - 20, 162, 15), T(x + 192, 168, r1, 18, c, True), T(x + 181, 196, r2, 14, GRIS)]
    enregistrer("33-quantique", 760, 224, "L'ordinateur quantique menace surtout l'asymétrique", *f)


def s34_recolter():
    enregistrer(
        "34-recolter", 760, 222, "Enregistrer aujourd'hui, déchiffrer dans dix ou vingt ans",
        L(30, 120, 716, 120, SOMBRE, 4), P("M730,120 L714,112 L714,128 Z", SOMBRE, SOMBRE, 1),
        *[f'<circle cx="{x}" cy="120" r="10" fill="{BLANC}" stroke="{c}" stroke-width="4"/>' for x, c in ((126, BLEU), (380, GRIS), (620, ROUGE))],
        doc(86, 64, BLEU, True), F(114, 64, 146, 64, GRIS, 3), R(152, 42, 58, 46, VIOLET_C, VIOLET, 6, 2.5), doc(181, 65, VIOLET, True, .6), T(126, 156, "Aujourd'hui", 16, BLEU, True), T(126, 177, "on copie sans pouvoir lire", 14, ENCRE),
        T(380, 72, "10, 20, 30 ans", 17, GRIS, True), T(380, 156, "On attend", 16, GRIS, True), T(380, 177, "les données dorment", 14, ENCRE),
        cadenas(576, 66, ROUGE, 1.1, True), F(604, 64, 636, 64, GRIS, 3), doc(668, 64, ROUGE), T(620, 156, "Machine quantique", 16, ROUGE, True), T(620, 177, "on lit tout", 14, ENCRE),
        T(380, 210, "Un secret qui doit durer 20 ans est déjà concerné aujourd'hui.", 15, ROUGE, True))


# ---------- annexe ----------
def s35_mini_rsa():
    enregistrer(
        "35-mini-rsa", 760, 206, "Le mini-RSA : 7 devient 13, puis redevient 7",
        pave(20, 62, 100, 60, "7", BLANC, BLEU, BLEU, 30, True), T(70, 146, "le message", 15, GRIS), F(126, 92, 178, 92, GRIS, 3.5), R(184, 46, 156, 92, BLEU_C, BLEU, 12, 2.5), cle(258, 70, BLEU, .8), T(262, 104, "7³ mod 55", 19, ENCRE, True), T(262, 127, "clé publique (3, 55)", 14, BLEU, True),
        F(346, 92, 374, 92, GRIS, 3.5), pave(380, 62, 90, 60, "13", SOMBRE, SOMBRE, BLANC, 30, True), T(425, 146, "le chiffré", 15, GRIS), F(474, 92, 502, 92, GRIS, 3.5),
        R(508, 46, 152, 92, ROUGE_C, ROUGE, 12, 2.5), cle(580, 70, ROUGE, .8), T(584, 104, "13²⁷ mod 55", 19, ENCRE, True), T(584, 127, "clé privée (27, 55)", 14, ROUGE, True), F(664, 92, 688, 92, GRIS, 3.5), pave(692, 62, 56, 60, "7", BLANC, VERT, VERT, 30, True),
        oui(720, 146, 14), T(380, 190, "Pour trouver 27, il faut savoir que 55 = 5 × 11. Facile ici, infaisable avec 925 chiffres.", 15, ENCRE, True))


if __name__ == "__main__":
    dessins = [v for k, v in sorted(globals().items()) if k[0] == "s" and k[1:3].isdigit()]
    for dessin in dessins:
        dessin()
    print(len(dessins), "schémas dans", SORTIE.name)
