# Manuel d'initiation à la cryptographie

Un manuel gratuit, en français, pour comprendre comment on protège l'information, **du code de César jusqu'au HTTPS**. Il s'adresse à des débutants complets : aucune connaissance en mathématiques ou en sécurité n'est nécessaire.

![Couverture : une scytale antique, une lettre cachetée, une machine à rotors et un ordinateur portable](schemas/couverture.jpg)

Le manuel contient 21 chapitres, 35 schémas en couleur, 49 exercices corrigés et 9 TP guidés.

> ⚠️ **Règle d'éthique.** Les techniques présentées ne doivent être utilisées que sur tes propres machines ou dans un environnement de TP autorisé (article 323-1 du Code pénal).

## Lire le manuel

| Tu veux… | Ouvre… |
|---|---|
| Lire en ligne ou imprimer | [`Manuel-Cryptographie.pdf`](Manuel-Cryptographie.pdf) (90 pages) |
| Lire dans ton navigateur, avec le sommaire cliquable | [`Manuel-Cryptographie.html`](Manuel-Cryptographie.html), à télécharger puis à ouvrir |

## Le plan

| Partie | Thème | Chapitres |
|---|---|---|
| 1 | Les bases : vocabulaire, objectifs de sécurité, Kerckhoffs, binaire, Base64, XOR, modulo | 1 à 4 |
| 2 | Les fondations historiques : César, transposition, Vigenère, Enigma, masque jetable | 5 à 9 |
| 3 | La cryptographie moderne : AES, RSA, Diffie-Hellman, hachage, signatures, hasard | 10 à 15 |
| 4 | La cryptographie en pratique : certificats, TLS et HTTPS, SSH, VPN, GPG | 16 à 18 |
| 5 | Attaques et avenir, dont l'ordinateur quantique | 19 à 21 |
| Annexes | Petites mathématiques, TP, exercices, corrigés, glossaire, fiches mémo | A à F |

## Reconstruire le manuel

Il faut Python 3 (aucun paquet à installer) et Microsoft Edge, qui sert à imprimer le PDF.

```bash
python outils/schemas.py
python outils/construire.py
```

| Dossier | Contenu |
|---|---|
| `originaux/` | Le texte du manuel, en 6 fichiers HTML |
| `schemas/` | Les 35 schémas en SVG et l'image de couverture, générée par IA |
| `outils/` | Les scripts Python qui dessinent les schémas et assemblent le manuel |

## Licence

Voir [`LICENSE`](LICENSE) (MIT).
