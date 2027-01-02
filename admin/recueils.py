#!/usr/bin/env python3
"""
Lecture des recueils d'arrêtés des préfectures. Une préfecture ferme un massif par communiqué et le rouvre souvent par un
arrêté que personne n'annonce : l'interdiction du feu des Hautes-Pyrénées, abrogée le 21/08/2026, est restée 129 jours
affichée ici parce que seul le recueil n° 299 le disait.

    python3 admin/recueils.py                    lit les recueils nouveaux, note ce qui touche une alerte active
    python3 admin/recueils.py --essai URL        lit un recueil et affiche ce qu'il y trouve, sans rien noter
    python3 admin/recueils.py --liste            ce que chaque préfecture publie, sans rien télécharger

La liste des préfectures est dans admin/recueils.csv, ce qui a été lu dans admin/recueils-lus.csv. Une page est retenue si elle
parle d'abroger, de lever ou de mettre fin, et si elle cite le numéro d'un arrêté de la fiche, ou si un sujet de randonnée est tout
près de ces mots avec un lieu de la fiche. Le guet (reouvertures.py) en fait des signaux « ARRÊTÉ PUBLIÉ » ; un agent lit l'acte avant de toucher à la fiche.

Un recueil scanné sans texte est compté, pas lu. robots.txt et les refus sont respectés, une page à la fois par site.
"""
import argparse
import json
import re
import subprocess
import sys
import tempfile
import time
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from html import unescape
from pathlib import Path
from urllib.parse import unquote, urljoin, urlparse

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from admin import lecture, sante, social
from admin.commun import ADMIN, PARIS, ecrit_csv, lit_csv
from admin.social import b

LISTE = ADMIN / "recueils.csv"                 # url;cles;organisme
LUS = ADMIN / "recueils-lus.csv"
COL_LUS = ["url", "lu_le", "etat", "trouve"]
PAUSE = 1.0                                    # secondes entre deux recueils : au-delà, ces sites coupent la connexion (02/01/2027)
PAR_PASSAGE = 6                                # recueils neufs lus par préfecture et par passage, les plus récents
GARDE = timedelta(days=120)                    # une ligne plus ancienne, sans rien de trouvé, s'efface
POIDS_MAX = 40_000_000
REFUS = "le site coupe la connexion au robot"     # anciens sites de préfecture : la liste s'ouvre, pas les PDF
MOIS = ["janvier", "fevrier", "mars", "avril", "mai", "juin", "juillet", "aout", "septembre", "octobre", "novembre", "decembre"]

ACTE = re.compile(r"abrog|\blev[ée]e? (?:de|des|du|l['’])|\b(?:est|sont) lev[ée]|met(?:tant)? fin|r[ée]ouver|rouver|rapport[ée]e?s? l['’]arr[êe]t", re.I)
SUJET = re.compile(r"for[êe]ts?\b|forestier|massifs?\b|sentier|randonn|littoral|\bGRP?\s?®?\s?\d|emploi du feu|feux? de v[ée]g[ée]tation|"
                   r"circulation des pi[ée]tons|acc[èe]s (?:aux|au|à la) (?:plage|falaise|domaine)", re.I)
# une fiche qui couvre tout un département : aucun lieu précis à retrouver dans l'arrêté qui la lève
LARGE = re.compile(r"for[êe]ts|massifs|littoral|ensemble-des-sentiers|sentiers-c[ôo]tiers|toutes", re.I)
PRES = 250                                     # caractères entre « abroge » et le sujet
# des pages entières d'un recueil parlent d'abroger sans intéresser un marcheur
HORS = re.compile(r"d[ée]l[ée]gation de signature|vid[ée]oprotection|taxi|pharmacie|agr[ée]ment|habilitation|commission|sanglier|chasse|[ée]lection", re.I)


def numeros(c) -> set:
    """Les numéros d'arrêtés que cite la fiche, sans ponctuation : « 2026-2580 » → « 20262580 ». Les courts sont trop ambigus."""
    txt = re.sub(r"https?://\S+", " ", " ".join(c[k] for k in ("validite", "portion", "zone", "source", "cle")))
    bruts = re.findall(r"(?:n°\s?|AP[- ]|arr[êe]t[ée]s? )((?:[A-Z]{1,6}[-_ /]?)*\d[\w./-]{4,}\d)", txt)
    return {n for n in (plat(x) for x in bruts) if len(re.sub(r"\D", "", n)) >= 7}


def plat(s: str) -> str:
    return re.sub(r"[^a-z0-9]", "", b.fold_txt(s))


def lieux(c) -> set:
    from admin import reouvertures             # il importe aussi ce module
    return reouvertures.lieux(c)


# ---------------------------------------------------------------- trouver les recueils

def liens(html: str, base: str) -> list:
    """[(adresse, texte)] dans l'ordre de la page."""
    out = []
    for h, t in re.findall(r'<a\b[^>]*?href="([^"#]+)"[^>]*>(.*?)</a>', html, re.S | re.I):
        out.append((urljoin(base, unescape(h)), re.sub(r"<[^>]+>|\s+", " ", unescape(t)).strip()))
    return list(dict.fromkeys(out))


def est_pdf(u: str) -> bool:
    return urlparse(u).path.lower().endswith(".pdf")


def suites(html: str, base: str, jour: date) -> list:
    """Les sous-pages à ouvrir quand la page ne porte pas les recueils : l'année en cours, le mois en cours, le précédent."""
    avant = jour.replace(day=1) - timedelta(days=1)
    racine, notes = urlparse(base), []
    for u, t in liens(html, base):
        v = urlparse(u)
        if v.netloc != racine.netloc or est_pdf(u) or u.rstrip("/") == base.rstrip("/") or "offset" in u:
            continue
        nom = b.fold_txt(unquote(v.path.rsplit("/", 1)[-1]) + " " + t).replace("-", " ")
        if not re.search(r"recueil|\braa\b|actes administratifs", b.fold_txt(unquote(v.path)).replace("-", " ") + " " + nom):
            continue
        an = {d.year: d for d in (avant, jour)}
        rang = max([3 if MOIS[d.month - 1] in nom and str(d.year) in nom else 2 if str(a) in nom and not re.search("|".join(MOIS), nom)
                    else 0 for a, d in an.items()] + [3 if MOIS[d.month - 1] in nom and str(d.year) in nom else 0 for d in (avant, jour)])
        if not rang and re.search(r"a partir d|depuis|en cours", nom):
            annees = [int(x) for x in re.findall(r"20\d\d", nom)]
            rang = 1 + (max(annees) - 2000) / 100 if annees else 1
        if rang:
            notes.append((rang, u))
    notes.sort(key=lambda x: -x[0])
    return list(dict.fromkeys(u for _, u in notes))[:3]


def page_html(url: str) -> tuple:
    non = lecture.refus_robots(url)
    if non:
        return "", non
    code, corps, h = sante.lit(url)
    if not 200 <= code < 300:
        return "", f"le site répond {code}"
    return lecture.decompresse(corps, h).decode("utf-8", "replace"), ""


def derniers(url: str, jour: date, profondeur=3) -> tuple:
    """([recueils en PDF, dans l'ordre de la page], raison si aucun)"""
    html, non = page_html(url)
    if non:
        return [], non
    pdf = [u for u, _ in liens(html, url) if est_pdf(u)]
    if 'name="month"' in html and 'name="year"' in html and "?" not in url:      # un formulaire par mois : le 2, il est encore vide
        for d in {jour, jour.replace(day=1) - timedelta(days=1)}:
            autre = page_html(f"{url}?month={d.month}&year={d.year}")[0]
            pdf += [u for u, _ in liens(autre, url) if est_pdf(u) and u not in pdf]
    if pdf or not profondeur:
        return pdf, "" if pdf else "aucun recueil sur la page"
    out = []
    for u in suites(html, url, jour):
        out += derniers(u, jour, profondeur - 1)[0]
    return list(dict.fromkeys(out)), "" if out else "aucun recueil trouvé"


NUMERO_ANNUEL = re.compile(r"\b\d{2,3}-(20\d\d)-(\d{2,4})(?!\d)")     # « recueil-65-2026-299-… »


def du_plus_recent(urls: list) -> list:
    """Chaque préfecture nomme ses fichiers à sa façon : numéro dans l'année, ou numéro dans le mois écrit en lettres."""
    nom = {u: unquote(urlparse(u).path) for u in urls}
    fichier = {u: b.fold_txt(nom[u].rsplit("/", 1)[-1]) for u in urls}
    annuels = {u: NUMERO_ANNUEL.search(fichier[u]) for u in urls}
    if sum(bool(x) for x in annuels.values()) >= 0.8 * len(urls):
        return sorted(urls, key=lambda u: tuple(map(int, annuels[u].groups())) if annuels[u] else (0, 0), reverse=True)

    def cle(u):
        dossier = re.search(r"/(20\d\d)-(\d\d)/", nom[u])
        an = max([int(x) for x in re.findall(r"20[23]\d", fichier[u])] or [int(dossier[1]) if dossier else 0])
        mois = next((i for i, x in enumerate(MOIS, 1) if x in fichier[u]), int(dossier[2]) if dossier else 0)
        num = re.search(r"n[°o ]*\s?(\d{1,4})\b", fichier[u]) or annuels[u] and re.search(r"-(\d{2,4})(?!\d)", fichier[u][annuels[u].start(2) - 1:])
        return an, mois, int(num[1]) if num else 0
    return sorted(urls, key=cle, reverse=True)


# ---------------------------------------------------------------- lire un recueil

def pages_pdf(corps: bytes) -> list:
    with tempfile.TemporaryDirectory() as d:
        f = Path(d) / "r.pdf"
        f.write_bytes(corps)
        r = subprocess.run(["pdftotext", "-layout", str(f), "-"], capture_output=True, timeout=90)
    return r.stdout.decode("utf-8", "replace").split("\f")


def cherche(pages: list, cartes: list) -> list:
    """[{cle, page, extrait, numero}]. Une page et la suivante se lisent ensemble : le titre est souvent sur l'une, l'article
    qui abroge sur l'autre."""
    out, fiches = [], [(c["cle"], numeros(c), lieux(c)) for c in cartes]
    for i, p in enumerate(pages):
        actes = list(ACTE.finditer(p))
        if not actes:
            continue
        autour = (pages[i - 1] if i else "") + "\n" + p
        mots, colle = set(re.findall(r"[a-z0-9]{4,}", b.fold_txt(autour))), plat(autour)
        sujet = None if HORS.search(p) else next((a for a in actes if SUJET.search(p[max(0, a.start() - PRES):a.end() + PRES])), None)
        for cle, nums, noms in fiches:
            num = next((n for n in nums if n in colle), "")
            if not num and not (sujet and (LARGE.search(cle) or noms & mots)):
                continue
            x = sujet or actes[0]
            out.append({"cle": cle, "page": i + 1, "numero": num,
                        "extrait": " ".join(p[max(0, x.start() - 140):x.end() + 200].split())})
    vus, nets = set(), []
    for s in sorted(out, key=lambda s: (not s["numero"], s["page"])):       # trois pages au plus par alerte
        if sum(1 for v in vus if v[0] == s["cle"]) < 3:
            vus.add((s["cle"], s["page"]))
            nets.append(s)
    return nets


def lit_recueil(url: str, cartes: list) -> dict:
    """{etat, trouve}. etat : lu, sans texte, ou la raison de l'échec."""
    non = lecture.refus_robots(url)
    if non:
        return {"etat": non, "trouve": []}
    code, corps, h = sante.lit(url, limite=POIDS_MAX + 1)
    if code == -1:                               # deux essais déjà faits par sante.lit
        return {"etat": REFUS, "trouve": []}
    if not 200 <= code < 300:
        return {"etat": f"le site répond {code}", "trouve": []}
    if len(corps) > POIDS_MAX:
        return {"etat": "trop lourd", "trouve": []}
    try:
        pages = pages_pdf(lecture.decompresse(corps, h))
    except (OSError, EOFError, subprocess.SubprocessError) as e:
        return {"etat": type(e).__name__, "trouve": []}
    utiles = [p for p in pages if len(p.strip()) > 80]
    if not utiles:
        return {"etat": "sans texte", "trouve": []}
    vides = len(pages) - 1 - len(utiles)
    return {"etat": "lu" + (f", {vides} pages sans texte" if vides > 2 else ""), "trouve": cherche(pages, cartes)}


# ---------------------------------------------------------------- passage

def prefectures(actives: list) -> list:
    """Les préfectures de la liste qui ont une alerte active : [(ligne, [fiches])]"""
    out = []
    for r in lit_csv(LISTE):
        siennes = [c for c in actives if re.search(r["cles"], c["cle"], re.I)]
        if siennes:
            out.append((r, siennes))
    return out


def passe(jour: date, ecrire=True) -> dict:
    """{lus, trouves, rates: [(organisme, raison)], restants}"""
    actives = [c for c in social.registre().values() if not b.est_close(c)]
    deja = {x["url"]: x for x in lit_csv(LUS)}

    def une(rc):
        r, siennes = rc
        tous, non = derniers(r["url"], jour)
        neufs = [u for u in du_plus_recent(tous) if u not in deja]
        lus = []
        for u in neufs[:PAR_PASSAGE]:
            time.sleep(PAUSE)
            lus.append((u, lit_recueil(u, siennes)))
            if lus[-1][1]["etat"] == REFUS or lus[-1][1]["etat"].startswith("robots.txt"):      # un refus vaut pour tout le site : on n'insiste pas
                break
        return r, non, lus, max(0, len(neufs) - PAR_PASSAGE)
    bilan = {"lus": 0, "trouves": 0, "rates": [], "restants": {}}
    with ThreadPoolExecutor(4) as ex:            # les préfectures partagent un hébergeur : 8 à la fois déclenchaient des refus
        for r, non, lus, reste in ex.map(une, prefectures(actives)):
            if non:
                bilan["rates"].append((r["organisme"], non))
            if reste:
                bilan["restants"][r["organisme"]] = reste
            for u, x in lus:
                if x["etat"].startswith("lu") or x["etat"] in ("sans texte", "trop lourd"):       # une panne se retente demain
                    bilan["lus"] += x["etat"].startswith("lu")
                    bilan["trouves"] += bool(x["trouve"])
                    deja[u] = {"url": u, "lu_le": jour.isoformat(), "etat": x["etat"],
                               "trouve": json.dumps(x["trouve"], ensure_ascii=False) if x["trouve"] else ""}
                if x["etat"] == REFUS:
                    bilan["rates"].append((r["organisme"], REFUS))
                elif not x["etat"].startswith("lu"):
                    bilan["rates"].append((f"{r['organisme']}, {unquote(u.rsplit('/', 1)[-1])[:60]}", x["etat"]))
    if ecrire:
        limite = (jour - GARDE).isoformat()
        ecrit_csv(LUS, COL_LUS, sorted((x for x in deja.values() if x["trouve"] or x["lu_le"] >= limite),
                                       key=lambda x: (x["lu_le"], x["url"])))
    return bilan


def trouvailles() -> list:
    """Ce que les recueils lus disent des alertes : [{cle, url, page, extrait, numero}]"""
    return [dict(s, url=x["url"]) for x in lit_csv(LUS) if x["trouve"] for s in json.loads(x["trouve"])]


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--essai", metavar="URL")
    p.add_argument("--liste", action="store_true")
    o = p.parse_args(argv)
    jour = datetime.now(PARIS).date()
    actives = [c for c in social.registre().values() if not b.est_close(c)]
    if o.essai:
        x = lit_recueil(o.essai, actives)
        print(x["etat"])
        for s in x["trouve"]:
            print(f"  p. {s['page']} {s['cle']}" + (f" (arrêté {s['numero']})" if s["numero"] else "") + f"\n      {s['extrait']}")
        return 0
    if o.liste:
        with ThreadPoolExecutor(8) as ex:
            for r, (pdf, non) in ex.map(lambda rc: (rc[0], derniers(rc[0]["url"], jour)), prefectures(actives)):
                pdf = du_plus_recent(pdf)
                print(f"{r['organisme']} : {non or str(len(pdf)) + ' recueils, le dernier : ' + unquote(pdf[0].rsplit('/', 1)[-1])}")
        return 0
    bl = passe(jour)
    print(f"Recueils d'arrêtés, {jour:%d/%m/%Y} : {bl['lus']} lus, {bl['trouves']} avec une page à lire.")
    for nom, n in bl["restants"].items():
        print(f"  {nom} : {n} recueils plus anciens, non lus")
    for nom, non in bl["rates"]:
        print(f"  NON LU : {nom} ({non})")
    return 0


if __name__ == "__main__":
    sys.exit(main())
