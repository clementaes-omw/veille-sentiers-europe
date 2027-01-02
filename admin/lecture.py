#!/usr/bin/env python3
"""
Lecture en direct des sources officielles. L'outil de lecture web des agents résume les pages et sert
parfois une copie de la veille : il ne prouve pas ce que dit la page aujourd'hui. GitHub Actions, lui,
les ouvre vraiment (lecture.yml) et en écrit le texte brut, avec l'heure, dans le journal du job.

    python3 admin/lecture.py --lancer [CLÉ…]   lance la lecture sur main, attend, affiche le résultat
    python3 admin/lecture.py --lire RUN        réaffiche une lecture
    python3 admin/lecture.py [CLÉ…]            lit ici (c'est ce que fait GitHub Actions)

Sans clé : les sources officielles de toutes les alertes annonçables aujourd'hui.
Une clé `regle|…` lit les sources d'un post du jeudi et y cherche, mot pour mot, les phrases qui le prouvent.

Un refus est respecté : robots.txt qui interdit, page en 401, 403 ou 429, page de vérification. Il n'y a ni navigateur
déguisé, ni nouvel essai par un autre chemin. La source est alors « refusée », et l'alerte ne s'annonce pas.
"""
import argparse
import gzip
import json
import os
import re
import secrets
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import urlparse
from urllib.robotparser import RobotFileParser

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from admin.commun import PARIS
from admin import sante, social
from admin.social import b

DEPOT = "repos/clementaes-omw/veille-sentiers-europe"
ROBOT = "alertes-rando-controle"
LIENS_MAX = 40
TEXTE_MAX = 6000                      # au-delà, on ne garde que les phrases et les heures
TEXTE_LONG = 40000
TEXTE_MIN = 200                       # en dessous : page vide, mur de cookies ou vérification anti-robot
MUR = re.compile(r"captcha|verify you are human|enable javascript and cookies|checking your browser|"
                 r"access denied|acc[eè]s refus[ée] à cette page", re.I)
HEURE = re.compile(r"\b\d{1,2}\s?h(?:\s?\d\d)?\b|\b\d{1,2}:\d\d\b")
# une levée tient souvent dans un titre court : ces lignes ne sont jamais omises
DECISIF = re.compile(r"lev[ée]e?s?\b|r[ée]ouver|rouver|prolong|abrog|annul|arr[êe]t[ée]|sentier|\bGR\b|interdi|ferm[ée]", re.I)
_robots = {}


class Texte(HTMLParser):
    """Le texte visible d'une page, un bloc par ligne."""
    CACHE = {"script", "style", "noscript", "svg", "template", "nav", "footer", "header", "form"}
    BLOCS = {"p", "div", "li", "br", "tr", "h1", "h2", "h3", "h4", "h5", "section", "article", "time", "main", "td"}

    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.pile, self.sortie = [], []

    def handle_starttag(self, tag, attrs):
        if tag in self.CACHE:
            self.pile.append(tag)
        elif tag in self.BLOCS:
            self.sortie.append("\n")

    def handle_endtag(self, tag):
        if tag in self.CACHE and tag in self.pile:
            while self.pile.pop() != tag:
                pass
        elif tag in self.BLOCS:
            self.sortie.append("\n")

    def handle_data(self, data):
        if not self.pile:
            self.sortie.append(data)


def propre(txt: str) -> str:
    lignes = (re.sub(r"[ \t\xa0]+", " ", x).strip() for x in txt.splitlines())
    return "\n".join(x for x in lignes if x)


def essentiel(txt: str) -> tuple:
    """(extrait, lignes omises). Une page longue est surtout faite de menus et de listes de titres : on garde
    ses phrases, les lignes qui portent une heure ou un mot décisif, et leurs voisines. Une liste de titres n'a pas de point final."""
    lignes = txt.splitlines()
    if len(txt) <= TEXTE_MAX:
        return txt, 0
    forts = {i for i, x in enumerate(lignes)
             if DECISIF.search(x) or len(x) >= 120 or HEURE.search(x) or (len(x) >= 40 and x[-1] in ".;:,")}
    garde = sorted({j for i in forts for j in (i - 1, i, i + 1) if 0 <= j < len(lignes)})
    return "\n".join(lignes[i] for i in garde), len(lignes) - len(garde)


def texte_html(corps: bytes, entete: str = "") -> str:
    m = re.search(r"charset=[\"']?([\w-]+)", entete) or re.search(rb"charset=[\"']?([\w-]+)", corps[:3000])
    jeu = (m[1].decode() if m and isinstance(m[1], bytes) else m[1]) if m else "utf-8"
    try:
        html = corps.decode(jeu, "replace")
    except LookupError:
        html = corps.decode("utf-8", "replace")
    p = Texte()
    p.feed(html)
    return propre("".join(p.sortie))


def texte_pdf(corps: bytes) -> tuple:
    """(texte, manière). Un arrêté scanné passe par la reconnaissance de caractères, et on le dit."""
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "a.pdf"
        f.write_bytes(corps)
        r = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, timeout=60)
        txt = propre(r.stdout.decode("utf-8", "replace"))
        if len(txt) >= TEXTE_MIN:
            return txt, "PDF"
        subprocess.run(["pdftoppm", "-r", "200", "-l", "5", "-png", str(f), str(Path(d) / "p")],
                       capture_output=True, timeout=120)
        pages = [subprocess.run(["tesseract", str(i), "-", "-l", "fra"], capture_output=True, timeout=120)
                 .stdout.decode("utf-8", "replace") for i in sorted(Path(d).glob("p*.png"))]
        return propre("\n".join(pages)), "PDF scanné, reconnaissance de caractères"


def decompresse(corps: bytes, h) -> bytes:
    return gzip.decompress(corps) if h and h.get("Content-Encoding") == "gzip" and corps else corps


def refus_robots(url: str) -> str:
    """Vide si robots.txt permet la page. RFC 9309, 2.3.1.3 et 2.3.1.4 : fichier non servi
    (4xx) : rien n'est interdit, et c'est la réponse de la page qui décide. Panne ou 429 : tout est interdit."""
    u = urlparse(url)
    racine = f"{u.scheme}://{u.netloc}"
    if racine not in _robots:
        code, corps, h = sante.lit(racine + "/robots.txt")
        rp, pourquoi = RobotFileParser(), "robots.txt interdit la page"
        if 200 <= code < 300:
            rp.parse(decompresse(corps, h).decode("utf-8", "replace").splitlines())
        elif 400 <= code < 500 and code != 429:
            rp.allow_all = True
        else:
            rp.disallow_all, pourquoi = True, f"robots.txt injoignable (réponse {code})"
        rp.modified()
        _robots[racine] = rp, pourquoi
    rp, pourquoi = _robots[racine]
    return "" if rp.can_fetch(ROBOT, url) else pourquoi


def lit_source(url: str) -> dict:
    """{url, etat, detail, lu_le, texte}. etat : lue, refusee, disparue, panne, illisible."""
    r = {"url": url, "etat": "panne", "detail": "", "lu_le": datetime.now(PARIS).isoformat(timespec="seconds"), "texte": ""}
    non = refus_robots(url)
    if non:
        return r | {"etat": "refusee", "detail": non}
    code, corps, h = sante.lit(url)
    if code in (401, 403, 429, 451):
        return r | {"etat": "refusee", "detail": f"le site répond {code}"}
    if code in (404, 410):
        return r | {"etat": "disparue", "detail": f"le site répond {code}"}
    if not 200 <= code < 300:
        return r | {"detail": f"réponse {code}"}
    try:
        corps = decompresse(corps, h)
        genre = (h.get("Content-Type") or "").lower()
        if corps[:5] == b"%PDF-":
            texte, maniere = texte_pdf(corps)
        elif "html" in genre or corps.lstrip()[:1] == b"<":
            texte, maniere = texte_html(corps, genre), "page web"
        else:
            return r | {"etat": "illisible", "detail": f"format {genre or 'inconnu'}"}
    except (OSError, EOFError, subprocess.SubprocessError) as e:
        return r | {"etat": "illisible", "detail": f"{type(e).__name__}"}
    if len(texte) < 1500 and MUR.search(texte):
        return r | {"etat": "refusee", "detail": "page de vérification anti-robot"}
    if len(texte) < TEXTE_MIN:
        return r | {"etat": "illisible", "detail": f"{maniere}, presque sans texte"}
    return r | {"etat": "lue", "detail": maniere, "texte": texte}


def a_relire(c) -> list:
    """Les pages à rouvrir : les sources de la fiche, et d'abord l'annonce de la levée s'il y en a une."""
    levee = (b.levee_de(c) or {}).get("url")
    return list(dict.fromkeys(([levee] if levee else []) + social.sources(c)))


def cibles(cles: list, maint: datetime) -> dict:
    """{clé: [adresses officielles de la fiche]}"""
    cartes = social.registre()
    if not cles:
        tous = social.candidats(maint, cartes, [])["annoncables"]
        cles = sorted({c for groupes in tous.values() for g in groupes for c in g})
    return {k: list(social.regles()[k]["preuves"]) if k in social.regles() else
            [u for u in a_relire(cartes[k]) if social.est_officielle(u, cartes[k])] if k in cartes else []
            for k in cles}


def preuves_absentes(attendues: list, texte: str) -> list:
    """Les phrases de la règle que la page ne contient plus. Seuls la ponctuation et les blancs peuvent différer."""
    plat = lambda t: " " + " ".join(re.findall(r"\w+", b.fold_txt(t))) + " "
    page = plat(texte)
    return [x for x in attendues if plat(x) not in page]


def sur_accueil(cartes: dict, cles: list) -> dict:
    """{clé: vrai si l'accueil en ligne montre l'alerte}. Le message y renvoie : le lecteur doit l'y trouver."""
    code, corps, h = sante.lit(social.SITE + "/")
    page = texte_html(decompresse(corps, h)) if 200 <= code < 300 else ""
    plat = lambda t: re.sub(r"\W+", " ", b.fold_txt(t)).strip()
    page = plat(page)
    return {k: bool(page) and k in cartes and plat(b.titre_de(cartes[k])) in page for k in cles}


def rapport(cles: list, maint: datetime) -> None:
    par_cle = cibles(cles, maint)
    urls = list(dict.fromkeys(u for us in par_cle.values() for u in us))
    par_site = {}
    for u in urls[:LIENS_MAX]:
        par_site.setdefault(urlparse(u).netloc, []).append(u)
    with ThreadPoolExecutor(8) as ex:                     # plusieurs sites à la fois, une page à la fois par site
        lots = ex.map(lambda us: [lit_source(u) for u in us], par_site.values())
        lues = {x["url"]: x for lot in lots for x in lot}
    cartes = social.registre()
    accueil = sur_accueil(cartes, list(par_cle))
    # le texte d'une page ne doit jamais pouvoir passer pour une commande GitHub
    jeton = secrets.token_hex(16)
    print(f"::stop-commands::{jeton}")
    print("=== LECTURE " + maint.isoformat(timespec="seconds"))
    for k, us in par_cle.items():
        absentes = 0
        bonnes = [u for u in us if lues.get(u, {}).get("etat") == "lue"]
        print(f"{'RELISIBLE' if bonnes else 'NON RELUE'}  {k}")
        for u in us:
            x = lues.get(u) or {"etat": "non lue", "detail": f"plus de {LIENS_MAX} liens"}
            print(f"    {x['etat']} ({x['detail']}) {u}")
        for u in a_relire(cartes[k]) if k in cartes else []:
            if u not in us:
                print(f"    écartée (site non reconnu comme officiel) {u}")
        if k in social.regles():
            for u, attendues in social.regles()[k]["preuves"].items():
                for x in preuves_absentes(attendues, lues.get(u, {}).get("texte", "")):
                    absentes += 1
                    print(f"    PREUVE ABSENTE {u} : {x}")
            print(f"    règle {'À REVOIR, ne pas publier' if absentes else 'INCHANGÉE, toutes les phrases sont sur la page'}")
            continue
        print(f"    accueil d'alertes-rando.info : {'alerte présente' if accueil[k] else 'ALERTE ABSENTE'}")
    for u, x in lues.items():
        if x["etat"] == "lue":
            print(f"\n=== TEXTE {u}\n=== lu le {x['lu_le']}, {x['detail']}, {len(x['texte'])} caractères")
            extrait_, omises = essentiel(x["texte"])
            print("\n".join("| " + y for y in extrait_[:TEXTE_LONG].splitlines()))
            if omises or len(extrait_) > TEXTE_LONG:
                print(f"=== page longue : {omises} lignes courtes omises, sans mot de fermeture ni de levée"
                      + (f", coupée à {TEXTE_LONG} caractères" if len(extrait_) > TEXTE_LONG else ""))
    print("=== FIN")
    print(f"::{jeton}::")


# ---------------------------------------------------------------- côté agent

def gh(*a) -> str:
    return subprocess.run(["gh", "api", *a], capture_output=True, text=True, check=True).stdout


def extrait(journal: str) -> str:
    """Le rapport, sans l'horodatage que GitHub met devant chaque ligne."""
    lignes = [re.sub(r"^\ufeff?\d{4}-\d\d-\d\dT[\d:.]+Z ", "", x) for x in journal.splitlines()]
    debut = next((i for i, x in enumerate(lignes) if x.startswith("=== LECTURE ")), None)
    fin = next((i for i, x in enumerate(lignes) if x == "=== FIN"), None)
    return "" if debut is None or fin is None else "\n".join(lignes[debut:fin + 1])


def affiche_run(run: str) -> int:
    r = json.loads(gh(f"{DEPOT}/actions/runs/{run}"))
    if not r["path"].startswith(".github/workflows/lecture.yml"):
        print("ce run n'est pas une lecture des sources", file=sys.stderr)
        return 1
    job = json.loads(gh(f"{DEPOT}/actions/runs/{run}/jobs"))["jobs"][0]["id"]
    txt = extrait(gh(f"{DEPOT}/actions/jobs/{job}/logs"))
    print(f"Lecture {run}, branche {r['head_branch']}, {r['conclusion']}\n{txt or 'aucun rapport dans le journal'}")
    return 0 if txt else 1


def lance(cles: list) -> int:
    avant = {r["id"] for r in json.loads(gh(f"{DEPOT}/actions/workflows/lecture.yml/runs?per_page=20"))["workflow_runs"]}
    gh("-X", "POST", f"{DEPOT}/actions/workflows/lecture.yml/dispatches", "-f", "ref=main",
       "-f", "inputs[cles]=" + "\n".join(cles))
    fin = time.time() + 480
    while time.time() < fin:
        time.sleep(8)
        for r in json.loads(gh(f"{DEPOT}/actions/workflows/lecture.yml/runs?event=workflow_dispatch&per_page=20"))["workflow_runs"]:
            if r["id"] not in avant and r["status"] == "completed":
                return affiche_run(str(r["id"]))
    print("la lecture n'a pas fini en 8 minutes", file=sys.stderr)
    return 1


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("cles", nargs="*")
    p.add_argument("--lancer", action="store_true")
    p.add_argument("--lire", metavar="RUN")
    o = p.parse_args(argv)
    if o.lire:
        return affiche_run(o.lire)
    if o.lancer:
        return lance(o.cles)
    cles = o.cles or [x.strip() for x in os.environ.get("CLES", "").splitlines() if x.strip()]
    rapport(cles, datetime.now(PARIS))
    return 0


if __name__ == "__main__":
    sys.exit(main())
