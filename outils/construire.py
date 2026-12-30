"""Réunit les 6 fichiers de originaux/ en un seul manuel illustré, HTML puis PDF.
Usage, depuis ManuelCrypto/ :  python outils/schemas.py  puis  python outils/construire.py
Les originaux ne sont jamais modifiés : les schémas sont placés ici, par repère de texte."""
import base64, re, shutil, subprocess, sys, tempfile, time
from pathlib import Path

RACINE = Path(__file__).resolve().parent.parent
NOM = "Manuel-Cryptographie"
EDGE = [r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe", r"C:\Program Files\Microsoft\Edge\Application\msedge.exe"]
ANALOGIE = '<div class="box analogie"><span class="t">Analogie</span>'
PIEGE = '<div class="box piege"><span class="t">Attention, piège</span>'
SAVOIR = '<div class="box savoir"><span class="t">Le saviez-vous ?</span>'

# (partie, où, repère de texte, schéma) ; « bloc » remplace un dessin en caractères
PLACES = [
    (1, "avant", ANALOGIE + "Ève, c'est", "01-personnages"),
    (1, "bloc", "<pre>   Message clair", "02-chiffrer"),
    (1, "avant", ANALOGIE + "<b>Encoder</b>", "03-encoder-chiffrer-hacher"),
    (1, "avant", "<p>Deux notions complètent ce tableau", "04-dicp"),
    (1, "avant", ANALOGIE + "Le fonctionnement d'une serrure", "05-kerckhoffs"),
    (1, "après", "<b>double</b> le nombre de possibilités.</p>", "06-taille-de-cle"),
    (1, "après", "signale un nombre hexadécimal).</li></ul>", "07-octet"),
    (1, "bloc", "<pre>Texte     :", "08-base64"),
    (1, "bloc", '<pre>Message  "A"', "09-xor"),
    (1, "après", "<li>27 mod 26 = 1</li></ul>", "10-modulo"),
    (2, "avant", SAVOIR + "Le <b>ROT13</b>", "11-disque-cesar"),
    (2, "après", "H sera la lettre la plus fréquente du message chiffré.</p>", "12-frequences"),
    (2, "bloc", "<pre>Clé       :  C  I  E  L", "13-transposition"),
    (2, "avant", ANALOGIE + "Vigenère, c'est", "14-vigenere"),
    (2, "après", "chacun cassé par analyse fréquentielle.</p>", "15-kasiski"),
    (2, "avant", "<p>En combinant le choix et l'ordre des rotors", "16-enigma"),
    (2, "avant", ANALOGIE + "C'est comme un cadenas dont", "17-masque-jetable"),
    (3, "avant", "<h2>10.2", "18-symetrique"),
    (3, "avant", "<p>Les modes comme GCM sont appelés", "19-ecb-gcm"),
    (3, "avant", PIEGE + "La question classique", "21-deux-usages"),
    (3, "après", "ce n'est que 32 octets).</li></ol>", "22-hybride"),
    (3, "après", "au lieu de N × (N − 1) / 2 clés secrètes.</p>", "20-nombre-de-cles"),
    (3, "avant", "<h2>12.3", "23-peinture"),
    (3, "après", "(chapitres 14, 16 et 17).</p>", "24-homme-du-milieu"),
    (3, "avant", "<h2>13.3", "25-hachage"),
    (3, "après", "les tables précalculées deviennent inutiles.</p>", "26-sel"),
    (3, "bloc", "<pre>SIGNATURE (par Alice)", "27-signature"),
    (4, "bloc", "<pre>  AC racine", "28-chaine-de-confiance"),
    (4, "bloc", "<pre>  Client (navigateur)", "29-tls"),
    (4, "avant", PIEGE + "Le cadenas prouve", "30-https"),
    (4, "avant", "<table><tr><th>Technologie</th>", "31-vpn"),
    (5, "avant", "<h2>19.1", "32-contourner"),
    (5, "avant", "<p>Aujourd'hui, aucun ordinateur quantique", "33-quantique"),
    (5, "avant", "<h2>21.3", "34-recolter"),
    (6, "avant", "<p><b>Signer</b> une empreinte h = 8", "35-mini-rsa"),
]
PARTIES = ["Les bases", "Les fondations historiques", "La cryptographie moderne", "La cryptographie en pratique", "Attaques et avenir", "Annexes A à F"]
CSS_PLUS = """
.cover{padding-top:60px}
.cover .meta{margin-top:30px}
.cover img{display:block;width:100%;height:auto;border-radius:10px;margin-top:34px}
.partie{text-align:center;padding-top:230px;page-break-before:always}
.partie h1{border:none;font-size:30pt;page-break-before:avoid;margin:10px 0 30px}
.partie p{color:#555;margin:6px 0}
@page{margin:17mm 18mm}
h1,h2,h3{page-break-after:avoid}
#anE + table{page-break-inside:auto}#anE + table tr{page-break-inside:avoid}
figure{margin:16px 0;page-break-inside:avoid}
figure svg{display:block;width:100%;height:auto;border:1px solid #ddd;border-radius:8px}
@media print{body{line-height:1.48}td,th{padding:4px 6px}p,ul,ol{margin-top:8px;margin-bottom:8px}.box{margin:9px 0}h2{margin-top:17px}figure{margin:11px 0}}
.toc a{color:inherit;text-decoration:none}.toc a:hover{color:#c8102e;text-decoration:underline}
"""


def lire(n):
    return (RACINE / "originaux" / f"partie-{n}.html").read_text(encoding="utf-8").replace("\r\n", "\n")


def corps(n, brut):
    """Contenu d'une partie, sans sa couverture, avec ses schémas."""
    t = brut.split("<body>", 1)[1].rsplit("</body>", 1)[0]
    t, k = re.subn(r'\s*<div class="cover">.*?</div>\s*', "\n", t, count=1, flags=re.S)
    assert k == 1, f"couverture introuvable, partie {n}"
    for partie, ou, repere, nom in PLACES:
        if partie != n:
            continue
        assert t.count(repere) == 1, f"repère présent {t.count(repere)} fois : {repere}"
        fig = f"<figure>{(RACINE / 'schemas' / (nom + '.svg')).read_text(encoding='utf-8')}</figure>"
        i = t.index(repere)
        if ou == "avant":
            t = t[:i] + fig + "\n" + t[i:]
        elif ou == "après":
            j = i + len(repere)
            t = t[:j] + "\n" + fig + t[j:]
        else:
            j = t.index("</pre>", i) + len("</pre>")
            t = t[:i] + fig + t[j:]
    t = re.sub(r'<h1>(<span class="part">[^<]*Chapitre (\d+)</span>)', r'<h1 id="ch\2">\1', t)
    return re.sub(r'<h1>(<span class="part">Annexe ([A-F])</span>)', r'<h1 id="an\2">\1', t)


def sommaire(t):
    """Rend le sommaire cliquable."""
    a, reste = t.split('<div class="toc">', 1)
    toc, b = reste.split("</div>", 1)
    num = iter(range(1, 100))
    toc = re.sub(r"<li>(.*?)</li>", lambda m: f'<li><a href="#ch{next(num)}">{m.group(1)}</a></li>', toc)
    assert next(num) == 22, "21 chapitres attendus"
    toc = re.sub(r"([A-F])\. ([^·<]+?)( ·|</p>)", r'<a href="#an\1">\1. \2</a>\3', toc)
    return a + '<div class="toc">' + toc + "</div>" + b


def ouverture(n, t):
    titres = re.findall(r'<h1 id="(\w+)"><span class="part">[^<]*?((?:Chapitre \d+|Annexe [A-F]))</span><br>(.*?)</h1>', t)
    lignes = "".join(f"<p>{num} : {nom}</p>" for _, num, nom in titres)
    return f'<div class="partie"><p class="part">{"Partie " + str(n) if n < 6 else "Pour s’entraîner et réviser"}</p><h1>{PARTIES[n - 1]}</h1>{lignes}</div>\n'


def pdf(cible):
    edge = next((e for e in EDGE if Path(e).exists()), None)
    if not edge:
        sys.exit("Edge introuvable : HTML seul")
    # Dossier sans accent : Edge échoue à écrire dans un chemin contenant « é ».
    with tempfile.TemporaryDirectory(dir=r"C:\Users\Public", ignore_cleanup_errors=True) as d:
        d = Path(d)
        shutil.copy(cible, d / "m.html")
        subprocess.run([edge, "--headless=new", "--disable-gpu", f"--user-data-dir={d / 'profil'}", "--no-pdf-header-footer",
                        "--generate-pdf-document-outline", f"--print-to-pdf={d / 'm.pdf'}", (d / "m.html").as_uri()], timeout=90, capture_output=True)
        taille = -1
        for _ in range(60):  # Edge rend la main avant la fin de l'écriture
            t = (d / "m.pdf").stat().st_size if (d / "m.pdf").exists() else 0
            if t and t == taille:
                break
            taille = t
            time.sleep(0.5)
        shutil.copy(d / "m.pdf", RACINE / f"{NOM}.pdf")


def main():
    bruts = {n: lire(n) for n in range(1, 7)}
    css = re.search(r"<style>(.*?)</style>", bruts[1], re.S).group(1)
    css += ".ex{margin:6px 0 10px 0}" + CSS_PLUS
    morceaux = []
    for n, b in bruts.items():
        c = corps(n, b)
        if n == 1:
            c = sommaire(c)
            i = c.index('<h1 id="ch1">')
            morceaux += [c[:i], ouverture(1, c), c[i:]]
        else:
            morceaux += [ouverture(n, c), c]
    image = base64.b64encode((RACINE / "schemas" / "couverture.jpg").read_bytes()).decode()
    page = f"""<!DOCTYPE html>
<html lang="fr"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Manuel d'initiation à la cryptographie</title>
<style>{css}</style></head><body>
<div class="cover">
<p class="part">Cybersécurité – Niveau débutant</p>
<h1>Manuel d'initiation<br>à la cryptographie</h1>
<p class="sub">Comprendre comment on protège l'information,<br>du code de César jusqu'au HTTPS</p>
<img alt="Une scytale antique, une lettre cachetée, une machine à rotors et un ordinateur portable" src="data:image/jpeg;base64,{image}">
<p class="meta">Manuel complet : 5 parties et 6 annexes<br>Version 2.0 – Décembre 2026 · édition illustrée</p>
</div>
{"".join(morceaux)}
</body></html>"""
    cible = RACINE / f"{NOM}.html"
    cible.write_text(page, encoding="utf-8", newline="\n")
    print("HTML", cible.stat().st_size, "·", page.count("<figure>"), "schémas")
    pdf(cible)
    print("PDF", (RACINE / f"{NOM}.pdf").stat().st_size)


if __name__ == "__main__":
    main()
