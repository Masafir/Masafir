"""Dessine la bannière et les cartes du profil dans images/. Pour ajouter une appli : une ligne dans APPS,
son icône dans icones/, puis la carte dans README.md."""
import base64
from pathlib import Path

ICI = Path(__file__).resolve().parent
POLICE = "'Segoe UI Variable Display','Segoe UI',-apple-system,BlinkMacSystemFont,'Helvetica Neue',Arial,sans-serif"

# nom, accroche, deux lignes de description, trois couleurs de fond
APPS = [
    ("Hop", "Open anything in a few keystrokes.", ["A glass search bar for apps, games, settings,", "math and every program on your PC."],
     ("#4096ff", "#9650f5", "#ff5c80")),
    ("Nid", "Every window in its place.", ["Sends windows to the right screen", "and tiles them in one click."],
     ("#2563eb", "#0ea5e9", "#14b8a6")),
    ("Mue", "Change the format, not the quality.", ["Converts images, audio, video and documents,", "and only re-encodes what it has to."],
     ("#7c3aed", "#db2777", "#f59e0b")),
    ("Encre", "Fill in a PDF, fast and clean.", ["Type, tick, sign and initial", "contracts and forms, fully offline."],
     ("#1e40af", "#4f46e5", "#0891b2")),
    ("Vélin", "Your books on any e-reader.", ["Turns PDFs into real e-books and sends", "them over Wi-Fi or USB, in the format you pick."],
     ("#ea580c", "#db2777", "#7c3aed")),
    ("Plume", "A little motion on your desktop.", ["Video wallpapers, one per screen,", "designed to go easy on resources."],
     ("#0f766e", "#2563eb", "#a855f7")),
]


def fichier(nom):
    return nom.lower().replace("é", "e")


def icone(nom):
    return "data:image/png;base64," + base64.b64encode((ICI / "icones" / f"{fichier(nom)}.png").read_bytes()).decode()


def fond(w, h, rayon, couleurs, base="#0b1026"):
    """Taches de couleur floues qui dérivent lentement ; immobiles si le système demande moins d'animations."""
    a, b, c = couleurs
    r = h * 0.75
    return f'''<defs>
<clipPath id="k"><rect width="{w}" height="{h}" rx="{rayon}"/></clipPath>
<filter id="f" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="{h * .19:.0f}"/></filter>
<linearGradient id="v" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity=".08"/></linearGradient>
<linearGradient id="r" x1="0" y1="0" x2="0" y2="1"><stop stop-color="#fff" stop-opacity=".16"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
</defs>
<style>
text{{font-family:{POLICE}}}
.a{{animation:a 16s ease-in-out infinite alternate}}.b{{animation:b 20s ease-in-out infinite alternate}}.c{{animation:c 18s ease-in-out infinite alternate}}
@keyframes a{{to{{transform:translate({w * .12:.0f}px,{h * .15:.0f}px)}}}}
@keyframes b{{to{{transform:translate({-w * .12:.0f}px,{h * .18:.0f}px)}}}}
@keyframes c{{to{{transform:translate({-w * .10:.0f}px,{-h * .15:.0f}px)}}}}
@keyframes curseur{{50%{{opacity:0}}}}
.curseur{{animation:curseur 1.1s steps(1) infinite}}
@media (prefers-reduced-motion:reduce){{*{{animation:none!important}}}}
</style>
<g clip-path="url(#k)"><rect width="{w}" height="{h}" fill="{base}"/>
<g filter="url(#f)" opacity=".82"><circle class="a" cx="{w * .08:.0f}" cy="{h * .1:.0f}" r="{r:.0f}" fill="{a}"/>
<circle class="b" cx="{w * .85:.0f}" cy="0" r="{r:.0f}" fill="{b}"/>
<circle class="c" cx="{w * .75:.0f}" cy="{h * 1.15:.0f}" r="{r * .85:.0f}" fill="{c}"/></g></g>'''


def verre(x, y, w, h, r, voile=.30):
    return (f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="#05070f" fill-opacity="{voile}"/>'
            f'<rect x="{x}" y="{y}" width="{w}" height="{h * .55:.0f}" rx="{r}" fill="url(#r)"/>'
            f'<rect x="{x + .75}" y="{y + .75}" width="{w - 1.5}" height="{h - 1.5}" rx="{r - .75}" fill="none" stroke="url(#v)" stroke-width="1.5"/>')


def svg(w, h, titre, corps):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img" '
            f'aria-label="{titre}"><title>{titre}</title>\n{corps}\n</svg>\n')


def banniere():
    w, h = 840, 330
    o = [fond(w, h, 22, ("#4096ff", "#9650f5", "#ff5c80"))]
    o.append(f'<text x="420" y="92" text-anchor="middle" font-size="58" font-weight="700" fill="#fff" letter-spacing="-1">Masafir</text>')
    o.append(f'<text x="420" y="128" text-anchor="middle" font-size="19" fill="#fff" fill-opacity=".86">Small Windows apps, native and lightweight.</text>')
    # La barre de Hop, puis les icônes posées sur le même verre.
    x, y, bw, bh = 170, 160, 500, 130
    o.append(verre(x, y, bw, bh, 18, .34))
    o.append(f'<g fill="none" stroke="#7cc4ff" stroke-width="2.6" stroke-linecap="round"><circle cx="{x + 31}" cy="{y + 23}" r="7.5"/><path d="M{x + 36.6} {y + 28.6}l6.4 6.4"/></g>')
    o.append(f'<text x="{x + 58}" y="{y + 33}" font-size="18" fill="#fff">my apps</text>')
    o.append(f'<rect class="curseur" x="{x + 127}" y="{y + 17}" width="1.8" height="21" fill="#fff"/>')
    o.append(f'<rect x="{x}" y="{y + 52}" width="{bw}" height="1" fill="#fff" fill-opacity=".16"/>')
    pas = bw / len(APPS)
    for i, (nom, *_) in enumerate(APPS):
        cx = x + pas * (i + .5)
        o.append(f'<image x="{cx - 21:.0f}" y="{y + 61}" width="42" height="42" href="{icone(nom)}"/>')
        o.append(f'<text x="{cx:.0f}" y="{y + 119}" text-anchor="middle" font-size="12.5" fill="#fff" fill-opacity=".9">{nom}</text>')
    return svg(w, h, "Masafir: small Windows apps, native and lightweight", "\n".join(o))


def carte(nom, accroche, lignes, couleurs):
    w, h = 410, 200  # plus 8 de marge transparente dessous : les cartes ne se touchent pas sur mobile
    o = [fond(w, h, 18, couleurs), verre(12, 12, w - 24, h - 24, 14)]
    o.append(f'<image x="30" y="30" width="60" height="60" href="{icone(nom)}"/>')
    o.append(f'<text x="106" y="58" font-size="26" font-weight="700" fill="#fff">{nom}</text>')
    o.append(f'<text x="106" y="82" font-size="15" fill="#fff" fill-opacity=".95">{accroche}</text>')
    for i, l in enumerate(lignes):
        o.append(f'<text x="30" y="{128 + i * 23}" font-size="15.5" fill="#fff" fill-opacity=".9">{l}</text>')
    return svg(w, h + 8, f"{nom}: {accroche}", "\n".join(o))


(ICI / "images" / "banniere.svg").write_bytes(banniere().encode())
for app in APPS:
    (ICI / "images" / f"{fichier(app[0])}.svg").write_bytes(carte(*app).encode())
