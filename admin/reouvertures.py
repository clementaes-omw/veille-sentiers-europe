#!/usr/bin/env python3
"""
Guet des réouvertures. La veille cherche surtout ce qui ferme ; ce script relit chaque alerte encore affichée et
demande : « qu'est-ce qui laisse penser que c'est fini ? ».

    python3 admin/reouvertures.py                      lit les sources et les pages d'actualités, affiche les signaux
    python3 admin/reouvertures.py --hors-ligne         échéances et confirmations anciennes seulement, sans réseau
    python3 admin/reouvertures.py juger VERDICT ID [ID…] --motif T
                                                       VERDICT : ecarte, a_confirmer, leve ; ID : affiché au dernier relevé

Cinq signaux, du plus sûr au plus faible :
    AVIS RETIRÉ       l'identifiant suisse de la fiche n'est plus dans le fichier officiel
    ÉCHÉANCE PASSÉE   la date (et l'heure) de fin écrite dans la fiche est dépassée
    LEVÉE ANNONCÉE    une source, ou la page d'actualités d'un organisme, parle de réouverture ou de levée
    PAGE DISPARUE     une source de la fiche répond 404
    À RECONFIRMER     pas de date de fin, et la source datée la plus récente a plus de 90 jours

Aucun signal ne vaut réouverture : une page retirée ou une échéance passée ne disent pas « ouvert ». Le script ne
modifie aucune fiche. Il reste un signal tant que personne ne l'a jugé : le verdict et son motif vont dans
admin/reouvertures.csv, pour qu'une annonce ne soit plus écartée en silence. Une phrase nouvelle fait un nouveau signal.

Refus respectés comme dans lecture.py : robots.txt, 401, 403, 429. Une page à la fois par site.
"""
import argparse
import csv
import io
import json
import re
import sys
import tempfile
from concurrent.futures import ThreadPoolExecutor
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from admin import lecture, sante, social
from admin.commun import ADMIN, PARIS, ecrit_csv, empreinte, lit_csv
from admin.social import b

JUGES = ADMIN / "reouvertures.csv"
DERNIER = Path(tempfile.gettempdir()) / "alertes-rando-reouvertures.json"     # le relevé que `juger` relit
PAGES = ADMIN / "pages-actualites.csv"
COLONNES = ["id", "cle", "signal", "juge_le", "verdict", "motif"]
VERDICTS = ("ecarte", "a_confirmer", "leve")
ANCIEN = timedelta(days=90)
FLUX_SUISSE = "sperrungen_umleitungen_line.csv"

LEVEE = re.compile(
    # français
    r"\br[ée]-?ouver[tr]|\br[ée]-?ouvr|\brouver|\brouvr|(?:est|sont|a été|ont été) lev[ée]|\blev[ée]e (?:de|des|du|partielle|totale)\b"
    r"|fin de (?:l'|la |l’)?(?:interdiction|fermeture|restriction)|abrog|(?:de|à) nouveau (?:accessible|ouvert|praticable)"
    # italien, espagnol, portugais
    r"|riapert|riapr|revoca|di nuovo (?:percorribil|accessibil|apert)|reabier|reabr|reapert|levantad[ao]|levantamiento"
    # allemand, anglais
    r"|wieder (?:ge)?öffn|wieder (?:frei|begehbar|offen|zugänglich)|aufgehoben|aufhebung|freigegeben"
    r"|re-?open|now open|(?:closure|restriction|diversion)s? (?:has|have) been (?:lifted|removed)"
    # slovaque, polonais, scandinave
    r"|opäť otvoren|znovu otvoren|ponownie otwart|otwarcie szlak|gjenåpn|återöppn|öppen igen", re.I)
DATE = r"(\d{1,2})/(\d{1,2})/(\d{4})"
JOUR = r"(?:(?:lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche) )?"
HEURE = r"(?: à (\d{1,2}) ?h ?(\d{2})?)?"
# « aucune levée publiée au 24/12/2026 » n'est pas une fin : il faut « jusqu'au », « → » ou « du … au … »
FIN = re.compile(rf"(?:jusqu'au|→|\bdu {JOUR}\d{{1,2}}/\d{{1,2}}(?:/\d{{4}})?(?: à \d{{1,2}} ?h ?(?:\d{{2}})?)? au) {JOUR}{DATE}{HEURE}")
# « levée de l'interdiction d'accès aux massifs forestiers » ne nomme aucun lieu : sur une page locale, le sujet suffit
SUJET = re.compile(r"for[êe]ts?\b|foresti|massif|\bbois[ée]|sentier|randonn|littoral|chemin|passerelle|\bGRP?\b|trail|\bpath|"
                   r"sentier[oi]|sender|camino|\bweg|wander|szlak|chodník|stig\b|leden\b", re.I)
# « vendredi 01/01/2027 de 6h à 15h », « toute la journée du vendredi 01/01/2027 »
MEME_JOUR = re.compile(rf"{DATE} de \d{{1,2}} ?h ?(?:\d{{2}})? à (\d{{1,2}}) ?h ?(\d{{2}})?|journée du {JOUR}{DATE}")
# mots à capitale qui ne désignent pas un lieu : ils feraient correspondre n'importe quelle page
VAGUES = {"sentier", "sentiers", "chemin", "raison", "fait", "hypothese", "fermeture", "france", "suisse", "espagne", "italie",
          "allemagne", "bretagne", "via", "tour", "grande", "grand", "parc", "national", "office", "commune", "mairie",
          "prefecture", "arrete", "aucune", "depuis", "saint", "sainte", "plage", "pointe", "port", "col", "mont", "pont",
          "ouest", "nord", "nord-est", "littoral", "europe", "camino", "coast", "path", "south", "west", "foret", "forets",
          "alpes", "pyrenees", "haute", "hautes", "haut", "basse", "route", "vallee", "refuge", "deviation", "etape",
          "risque", "tempete", "eric", "toute", "toutes", "deux", "trois", "cette", "seul", "seule", "entre", "dans",
          "pour", "lac", "gorges", "cap", "fort", "interdit", "interdiction", "acces", "massif", "massifs", "valais"}


# ---------------------------------------------------------------- ce que dit la fiche

def fins(validite: str) -> list:
    """Toutes les échéances écrites, à l'heure de Paris. Sans heure : la fin du jour."""
    out, v = [], validite.replace("’", "'")
    jour_meme = [(*g[:5],) if g[0] else (*g[5:8], "", "") for g in MEME_JOUR.findall(v)]
    for j, mo, a, h, mn in FIN.findall(v) + jour_meme:
        try:
            d = datetime(int(a), int(mo), int(j), tzinfo=PARIS)
        except ValueError:
            continue
        out.append(d + (timedelta(hours=int(h), minutes=int(mn or 0)) if h else timedelta(hours=23, minutes=59)))
    return out


def sans_fin(c) -> bool:
    return not fins(c["validite"])


def echeance_passee(c, maint: datetime) -> str:
    dates = fins(c["validite"])
    passees = [d for d in dates if d <= maint]
    if not passees:
        return ""
    reste = len(passees) < len(dates) or re.search(r"nouvel ordre|sans date|ind[ée]termin", c["validite"], re.I)
    return f"fin écrite le {max(passees):%d/%m/%Y à %Hh%M}" + (" ; la fiche a une autre échéance" if reste else "")


def derniere_source(c, ref: date):
    """La date la plus récente citée dans la source ou la validité, hors dates de simple relecture (« lu le »)."""
    txt = re.sub(r"(?:lue?s?|relue?s?|consult[ée]e?s?|vue?s?|vérifi[ée]e?s?|fichier du|ce jour)(?: en direct)?(?: le| du)?\s*"
                 r"\d{1,2}(?:/|\.)\d{1,2}(?:/\d{4})?", " ", c["source"] + " " + c["validite"], flags=re.I)
    vues = []
    for j, mo, a in re.findall(DATE, txt):
        try:
            vues.append(date(int(a), int(mo), int(j)))
        except ValueError:
            pass
    return max((d for d in vues if d <= ref), default=None)


def lieux(c) -> set:
    """Les noms propres qui situent l'alerte, pliés : « porteils », « prieure », « krivan »."""
    txt = " ".join((c["titre"], c["itin"], c["portion"].split("Raison")[0], c["cle"].split("|")[1].replace("-", " ")))
    mots = re.findall(r"\b[A-ZÉÈÀÂÎÔÛŠČŤŽÁÍÓÚÄÖÜ][\w’'-]{3,}", re.sub(r"\S*https?://\S+", " ", txt))
    return {m for x in mots for m in re.split(r"[-’']", b.fold_txt(x)) if len(m) >= 4} - VAGUES


def ids_suisses(c) -> list:
    if FLUX_SUISSE not in c["source"]:
        return []
    txt = re.sub(r"ancien(?:nement|ne)?(?: id)? (?:id )?\d+", " ", c["source"] + " " + c["validite"])
    return sorted(set(re.findall(r"\bid (\d{5,8})\b", txt)))


# ---------------------------------------------------------------- lecture

def pages_actualites() -> list:
    return lit_csv(PAGES)


def lit_flux(url: str):
    """Identifiants présents dans le fichier suisse, ou None s'il n'a pas pu être lu en entier."""
    if lecture.refus_robots(url):
        return None
    code, corps, h = sante.lit(url)
    if code != 200:
        return None
    ids = {x.get("id") for x in csv.DictReader(io.StringIO(lecture.decompresse(corps, h).decode("utf-8-sig", "replace")))}
    return ids if len(ids) > 50 else None


def lit_tout(urls) -> dict:
    par_site = {}
    for u in dict.fromkeys(urls):
        par_site.setdefault(urlparse(u).netloc, []).append(u)
    with ThreadPoolExecutor(16) as ex:
        return {x["url"]: x for lot in ex.map(lambda us: [lecture.lit_source(u) for u in us], par_site.values()) for x in lot}


# ---------------------------------------------------------------- signaux

def extrait(ligne: str) -> str:
    m = LEVEE.search(ligne)
    debut, fin = max(0, m.start() - 160), min(len(ligne), m.end() + 160)
    return ("…" if debut else "") + ligne[debut:fin].strip() + ("…" if fin < len(ligne) else "")


def phrases(texte: str) -> list:
    """Les phrases qui parlent de levée. Une ligne longue est coupée : le lieu doit être dans la même phrase."""
    return [p.strip() for x in texte.splitlines() for p in (re.split(r"(?<=[.!?])\s+", x) if len(x) > 200 else [x])
            if LEVEE.search(p)]


def parle_de(phrase: str, noms: set, locale=False) -> bool:
    """`locale` : la page ne parle que de ce coin. Le sujet suffit alors, sans le nom du lieu."""
    return bool(noms & set(re.findall(r"[a-z0-9]{4,}", b.fold_txt(phrase))) or locale and SUJET.search(phrase))


def signaux(cartes: dict, lues: dict, flux, maint: datetime, actus=()) -> list:
    """[{id, cle, signal, detail, url}]. `actus` : lignes de pages-actualites.csv. `flux` : None, non lu."""
    out = []

    def pose(c, signal, detail, url="", graine=None):
        out.append({"id": empreinte(c["cle"], signal, graine or detail)[:8], "cle": c["cle"], "signal": signal,
                    "detail": detail, "url": url})
    for c in cartes.values():
        if b.est_close(c):
            continue
        absents = [i for i in ids_suisses(c) if flux is not None and i not in flux]
        if absents:
            pose(c, "AVIS RETIRÉ", f"id {', '.join(absents)} absent du fichier officiel suisse")
        fin = echeance_passee(c, maint)
        if fin:
            pose(c, "ÉCHÉANCE PASSÉE", fin)
        noms, vues = lieux(c), set()
        pages = {u: social.est_officielle(u, c) for u in social.sources(c)}
        pages |= {a["url"]: a["cles"] != "." for a in actus if re.search(a["cles"], c["cle"], re.I)}
        for u, locale in pages.items():
            x = lues.get(u) or {}
            if x.get("etat") == "disparue" and locale:   # un article de presse retiré ne dit rien
                pose(c, "PAGE DISPARUE", x["detail"], u, u)
            neuves = [p for p in dict.fromkeys(phrases(x.get("texte", ""))) if p not in vues and parle_de(p, noms, locale)]
            vues.update(neuves)
            if neuves:                                    # un signal par page ; une phrase de plus, et il revient
                pose(c, "LEVÉE ANNONCÉE", "\n      ".join(extrait(p) for p in neuves[:4])
                     + (f"\n      (et {len(neuves) - 4} autres phrases)" if len(neuves) > 4 else ""), u,
                     u + "|".join(sorted(neuves)))
        if sans_fin(c) and not ids_suisses(c):
            d = derniere_source(c, maint.date())
            if d is None or maint.date() - d > ANCIEN:
                # un jugement vaut un mois : ensuite, la question se repose
                pose(c, "À RECONFIRMER", "aucune date dans les sources" if d is None else
                     f"dernière source datée du {d:%d/%m/%Y}, il y a {(maint.date() - d).days} jours",
                     graine=f"{d}|{maint:%Y-%m}")
    ordre = ["AVIS RETIRÉ", "ÉCHÉANCE PASSÉE", "LEVÉE ANNONCÉE", "PAGE DISPARUE", "À RECONFIRMER"]
    return sorted(out, key=lambda s: (ordre.index(s["signal"]), s["cle"]))


def restants(tous: list, juges: list) -> list:
    """Ce que personne n'a encore jugé. « à confirmer » n'est pas un jugement : le signal revient chaque jour."""
    finis = {j["id"] for j in juges if j["verdict"] in ("ecarte", "leve")}
    return [s for s in tous if s["id"] not in finis]


def juge(ident: str, verdict: str, motif: str, tous: list, jour: date) -> None:
    if verdict not in VERDICTS:
        raise SystemExit(f"verdict inconnu : {verdict} (attendu : {', '.join(VERDICTS)})")
    if len(motif.strip()) < 15:
        raise SystemExit("motif trop court : il doit dire ce qui a été lu, et où")
    s = next((x for x in tous if x["id"] == ident), None)
    if not s:
        raise SystemExit(f"aucun signal {ident} en ce moment")
    lignes = [x for x in lit_csv(JUGES) if x["id"] != ident]
    ecrit_csv(JUGES, COLONNES, lignes + [{"id": ident, "cle": s["cle"], "signal": s["signal"], "juge_le": jour.isoformat(),
                                          "verdict": verdict, "motif": " ".join(motif.split())}])


def releve(maint: datetime, hors_ligne=False) -> tuple:
    """(signaux, sources lues, sources non lues, clés sans aucune source lisible)"""
    cartes = {k: c for k, c in social.registre().items() if not b.est_close(c)}
    if hors_ligne:
        return signaux(cartes, {}, None, maint), 0, 0, []
    actus = pages_actualites()
    urls = [u for c in cartes.values() for u in social.sources(c)] + [a["url"] for a in actus]
    suisse = next((u for u in urls if u.endswith(FLUX_SUISSE)), None)
    lues = lit_tout(u for u in urls if not u.endswith(FLUX_SUISSE))
    flux = lit_flux(suisse) if suisse else None
    bonnes = {u for u, x in lues.items() if x["etat"] == "lue"} | ({suisse} if flux else set())
    aveugles = [k for k, c in cartes.items() if not bonnes & set(social.sources(c))]
    return signaux(cartes, lues, flux, maint, actus), len(bonnes), len(lues) + bool(suisse) - len(bonnes), aveugles


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--hors-ligne", action="store_true")
    sous = p.add_subparsers(dest="ordre")
    j = sous.add_parser("juger")
    j.add_argument("verdict", choices=VERDICTS)
    j.add_argument("ids", nargs="+", metavar="ID")
    j.add_argument("--motif", required=True)
    o = p.parse_args(argv)
    maint = datetime.now(PARIS)
    if o.ordre == "juger":
        if not DERNIER.exists():
            raise SystemExit("aucun relevé sur cette machine : lancer d'abord python3 admin/reouvertures.py")
        tous = json.loads(DERNIER.read_text(encoding="utf-8"))
        for i in o.ids:
            juge(i, o.verdict, o.motif, tous, maint.date())
        print(f"{len(o.ids)} jugement(s) enregistré(s)")
        return 0
    tous, bonnes, ratees, aveugles = releve(maint, o.hors_ligne)
    DERNIER.write_text(json.dumps(tous, ensure_ascii=False), encoding="utf-8")
    reste = restants(tous, lit_csv(JUGES))
    print(f"Guet des réouvertures, {maint:%d/%m/%Y à %Hh%M} : {len(reste)} signal(aux) à juger, "
          f"{len(tous) - len(reste)} déjà jugé(s). Sources lues : {bonnes} ; non lues : {ratees}.")
    titre = None
    for s in reste:
        if s["signal"] != titre:
            titre = s["signal"]
            print(f"\n{titre}")
        print(f"  [{s['id']}] {s['cle']}\n      {s['detail']}" + (f"\n      {s['url']}" if s["url"] else ""))
    if aveugles:
        print("\nAUCUNE SOURCE LISIBLE PAR L'OUTIL : à relire à la main ou avec l'outil web")
        print("\n".join("  " + k for k in aveugles))
    return 0


if __name__ == "__main__":
    sys.exit(main())
