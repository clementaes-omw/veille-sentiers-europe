#!/usr/bin/env python3
"""
Guet des réouvertures. La veille cherche surtout ce qui ferme ; ce script relit chaque alerte encore affichée et
demande : « qu'est-ce qui laisse penser que c'est fini ? ».

    python3 admin/reouvertures.py                      lit les sources et les pages d'actualités, affiche les signaux
    python3 admin/reouvertures.py --hors-ligne         échéances et confirmations anciennes seulement, sans réseau
    python3 admin/reouvertures.py --tout               affiche aussi les relectures au-delà du budget du passage
    python3 admin/reouvertures.py --delais             délai entre chaque levée datée et sa mise en ligne
    python3 admin/reouvertures.py juger VERDICT ID [ID…] --motif T
                                                       VERDICT : ecarte, a_confirmer, leve, toujours_ferme ; ID : affiché au dernier relevé

Six signaux, du plus sûr au plus faible :
    AVIS RETIRÉ       l'identifiant suisse de la fiche n'est plus dans le fichier officiel
    ARRÊTÉ PUBLIÉ     un recueil d'arrêtés de préfecture abroge ou lève quelque chose qui ressemble à l'alerte (recueils.py)
    ÉCHÉANCE PASSÉE   la date (et l'heure) de fin écrite dans la fiche est dépassée
    LEVÉE ANNONCÉE    une source, ou la page d'actualités d'un organisme, parle de réouverture ou de levée
    PAGE DISPARUE     une source de la fiche répond 404
    À RELIRE          le calendrier (calendrier.py) dit qu'il est temps de chercher la levée : un jour après une tempête, un mois
                      après un éboulement. « toujours_ferme » range la relecture jusqu'à la prochaine échéance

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
from admin import calendrier, lecture, recueils, sante, social
from admin.commun import ADMIN, PARIS, ecrit_csv, empreinte, lit_csv
from admin.social import b, m

JUGES = ADMIN / "reouvertures.csv"
DERNIER = Path(tempfile.gettempdir()) / "alertes-rando-reouvertures.json"     # le relevé que `juger` relit
PAGES = ADMIN / "pages-actualites.csv"
COLONNES = ["id", "cle", "signal", "juge_le", "verdict", "motif"]
VERDICTS = ("ecarte", "a_confirmer", "leve", "toujours_ferme")
BUDGET = 30                                    # fiches ouvertes par passage, signaux et relectures confondus
RELECTURES_MIN = 10                            # même un jour de tempête, les fermetures anciennes avancent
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
DATE = m.DATE_FR
# « levée de l'interdiction d'accès aux massifs forestiers » ne nomme aucun lieu : sur une page locale, le sujet suffit
SUJET = re.compile(r"for[êe]ts?\b|foresti|massif|\bbois[ée]|sentier|randonn|littoral|chemin|passerelle|\bGRP?\b|trail|\bpath|"
                   r"sentier[oi]|sender|camino|\bweg|wander|szlak|chodník|stig\b|leden\b", re.I)
# mots à capitale qui ne désignent pas un lieu : ils feraient correspondre n'importe quelle page
VAGUES = {"sentier", "sentiers", "chemin", "raison", "fait", "hypothese", "fermeture", "france", "suisse", "espagne", "italie",
          "allemagne", "bretagne", "via", "tour", "grande", "grand", "parc", "national", "office", "commune", "mairie",
          "prefecture", "arrete", "aucune", "depuis", "saint", "sainte", "plage", "pointe", "port", "col", "mont", "pont",
          "ouest", "nord", "nord-est", "littoral", "europe", "camino", "coast", "path", "south", "west", "foret", "forets",
          "alpes", "pyrenees", "haute", "hautes", "haut", "basse", "route", "vallee", "refuge", "deviation", "etape",
          "risque", "tempete", "eric", "toute", "toutes", "deux", "trois", "cette", "seul", "seule", "entre", "dans",
          "pour", "lac", "gorges", "cap", "fort", "interdit", "interdiction", "acces", "massif", "massifs", "valais"}


# ---------------------------------------------------------------- ce que dit la fiche

fins = m.fins


def echeance_passee(c, maint: datetime) -> str:
    dates = fins(c["validite"])
    passees = [d for d in dates if d <= maint]
    if not passees:
        return ""
    reste = len(passees) < len(dates) or re.search(r"nouvel ordre|sans date|ind[ée]termin", c["validite"], re.I)
    return f"fin écrite le {max(passees):%d/%m/%Y à %Hh%M}" + (" ; la fiche a une autre échéance" if reste else "")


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
    x = LEVEE.search(ligne)
    debut, fin = max(0, x.start() - 160), min(len(ligne), x.end() + 160)
    return ("…" if debut else "") + ligne[debut:fin].strip() + ("…" if fin < len(ligne) else "")


def phrases(texte: str) -> list:
    """Les phrases qui parlent de levée. Une ligne longue est coupée : le lieu doit être dans la même phrase."""
    return [p.strip() for x in texte.splitlines() for p in (re.split(r"(?<=[.!?])\s+", x) if len(x) > 200 else [x])
            if LEVEE.search(p)]


def parle_de(phrase: str, noms: set, locale=False) -> bool:
    """`locale` : la page ne parle que de ce coin. Le sujet suffit alors, sans le nom du lieu."""
    return bool(noms & set(re.findall(r"[a-z0-9]{4,}", b.fold_txt(phrase))) or locale and SUJET.search(phrase))


def signaux(cartes: dict, lues: dict, flux, maint: datetime, actus=(), actes=(), juges=()) -> list:
    """[{id, cle, signal, detail, url}]. `actus` : lignes de pages-actualites.csv. `flux` : None, non lu.
    `actes` : trouvailles de recueils.py. `juges` : jugements passés, pour le calendrier."""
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
        par_recueil = {}
        for x in actes:
            if x["cle"] == c["cle"]:
                par_recueil.setdefault(x["url"], []).append(x)
        for u, xs in par_recueil.items():
            pose(c, "ARRÊTÉ PUBLIÉ", "\n      ".join(
                f"p. {x['page']}" + (", cite l'arrêté de la fiche" if x["numero"] else "") + f" : …{x['extrait']}…" for x in xs), u, u)
    suivies = {c["cle"] for c in cartes.values() if flux is not None and ids_suisses(c)}
    for x in calendrier.echeancier(cartes.values(), juges, maint.date(), suivies):
        if x["retard"] >= 0:
            pose(cartes[x["cle"]], calendrier.SIGNAL,
                 f"{x['cause']}, à rechercher tous les {x['jours']} jours".replace("tous les 1 jours", "chaque jour")
                 + (f" ; dernière recherche le {x['derniere']:%d/%m/%Y}" if x["derniere"] else " ; aucune recherche de levée notée"),
                 graine=x["prochaine"].isoformat())
            out[-1]["rang"] = len(out)
    ordre = ["AVIS RETIRÉ", "ARRÊTÉ PUBLIÉ", "ÉCHÉANCE PASSÉE", "LEVÉE ANNONCÉE", "PAGE DISPARUE", calendrier.SIGNAL]
    return sorted(out, key=lambda s: (ordre.index(s["signal"]), s.get("rang", 0), s["cle"]))


def restants(tous: list, juges: list) -> list:
    """Ce que personne n'a encore jugé. « à confirmer » n'est pas un jugement : le signal revient chaque jour."""
    finis = {j["id"] for j in juges if j["verdict"] in ("ecarte", "leve", "toujours_ferme")}
    return [s for s in tous if s["id"] not in finis]


def juge(ident: str, verdict: str, motif: str, tous: list, jour: date) -> None:
    if verdict not in VERDICTS:
        raise SystemExit(f"verdict inconnu : {verdict} (attendu : {', '.join(VERDICTS)})")
    if len(motif.strip()) < 15:
        raise SystemExit("motif trop court : il doit dire ce qui a été lu, et où")
    s = next((x for x in tous if x["id"] == ident), None)
    if not s:
        raise SystemExit(f"aucun signal {ident} en ce moment")
    if verdict == "toujours_ferme" and s["signal"] != calendrier.SIGNAL:
        raise SystemExit("toujours_ferme ne range qu'une relecture du calendrier ; un signal se juge ecarte, a_confirmer ou leve")
    # une relecture remplace la précédente : le fichier garde la dernière recherche, pas l'historique
    lignes = [x for x in lit_csv(JUGES) if x["id"] != ident
              and not (s["signal"] == calendrier.SIGNAL == x["signal"] and x["cle"] == s["cle"])]
    ecrit_csv(JUGES, COLONNES, lignes + [{"id": ident, "cle": s["cle"], "signal": s["signal"], "juge_le": jour.isoformat(),
                                          "verdict": verdict, "motif": " ".join(motif.split())}])


def releve(maint: datetime, hors_ligne=False) -> tuple:
    """(signaux, sources lues, sources non lues, clés sans aucune source lisible, bilan des recueils)"""
    cartes = {k: c for k, c in social.registre().items() if not b.est_close(c)}
    juges = lit_csv(JUGES)
    if hors_ligne:
        return signaux(cartes, {}, None, maint, (), recueils.trouvailles(), juges), 0, 0, [], None
    actus = pages_actualites()
    urls = [u for c in cartes.values() for u in social.sources(c)] + [a["url"] for a in actus]
    suisse = next((u for u in urls if u.endswith(FLUX_SUISSE)), None)
    with ThreadPoolExecutor(1) as ex:
        actes = ex.submit(recueils.passe, maint.date())
        lues = lit_tout(u for u in urls if not u.endswith(FLUX_SUISSE))
        flux = lit_flux(suisse) if suisse else None
        bilan = actes.result()
    bonnes = {u for u, x in lues.items() if x["etat"] == "lue"} | ({suisse} if flux else set())
    aveugles = [k for k, c in cartes.items() if not bonnes & set(social.sources(c))]
    return (signaux(cartes, lues, flux, maint, actus, recueils.trouvailles(), juges), len(bonnes),
            len(lues) + bool(suisse) - len(bonnes), aveugles, bilan)


def du_passage(reste: list) -> tuple:
    """(à traiter maintenant, relectures remises au prochain passage). Un signal d'une fiche à relire compte pour la relecture."""
    vifs = [s for s in reste if s["signal"] != calendrier.SIGNAL]
    deja = {s["cle"] for s in vifs}
    relire = [s for s in reste if s["signal"] == calendrier.SIGNAL]
    relire.sort(key=lambda s: s["cle"] not in deja)
    n = max(RELECTURES_MIN, BUDGET - len(deja)) + sum(s["cle"] in deja for s in relire)
    return vifs + relire[:n], relire[n:]


def delais() -> list:
    """[(jours, levée, mise en ligne, fiche)] pour chaque réouverture datée, la plus récente d'abord."""
    out = []
    for c in social.registre().values():
        lv, clos = b.levee_de(c), b.date_cloture(c)
        if lv and clos:
            out.append(((date.fromisoformat(clos) - date.fromisoformat(lv["date"])).days, lv["date"], clos, c))
    return sorted(out, key=lambda x: x[1], reverse=True)


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--hors-ligne", action="store_true")
    p.add_argument("--tout", action="store_true")
    p.add_argument("--delais", action="store_true")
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
    if o.delais:
        ds = delais()
        for n, lev, clos, c in ds:
            print(f"  {n:4d} j  levée le {lev}, en ligne le {clos}  {b.titre_de(c)}")
        recents = sorted(n for n, lev, _, _ in ds if maint.date() - date.fromisoformat(lev) <= timedelta(days=90))
        print(f"{len(ds)} réouvertures datées. Sur 90 jours : " + (f"{len(recents)}, délai médian {recents[len(recents) // 2]} j, "
              f"le pire {recents[-1]} j." if recents else "aucune."))
        return 0
    tous, bonnes, ratees, aveugles, actes = releve(maint, o.hors_ligne)
    DERNIER.write_text(json.dumps(tous, ensure_ascii=False), encoding="utf-8")
    reste = restants(tous, lit_csv(JUGES))
    print(f"Guet des réouvertures, {maint:%d/%m/%Y à %Hh%M} : {len(reste)} signal(aux) à juger, "
          f"{len(tous) - len(reste)} déjà jugé(s). Sources lues : {bonnes} ; non lues : {ratees}.")
    plus_tard = []
    if not o.tout:
        reste, plus_tard = du_passage(reste)
    titre = None
    for s in reste:
        if s["signal"] != titre:
            titre = s["signal"]
            print(f"\n{titre}")
        print(f"  [{s['id']}] {s['cle']}\n      {s['detail']}" + (f"\n      {s['url']}" if s["url"] else ""))
    if plus_tard:
        print(f"\n{len(plus_tard)} autres fiches à relire, remises au prochain passage (--tout pour les voir)")
    if actes:
        print(f"\nRECUEILS D'ARRÊTÉS : {actes['lus']} nouveaux lus, {actes['trouves']} avec une page à lire.")
        if actes["rates"]:
            print("Non lus par l'outil, à ouvrir avec l'outil web quand une alerte de ce département est à relire :")
            print("\n".join(f"  {nom} ({non})" for nom, non in actes["rates"]))
    if aveugles:
        print("\nAUCUNE SOURCE LISIBLE PAR L'OUTIL : à relire à la main ou avec l'outil web")
        print("\n".join("  " + k for k in aveugles))
    return 0


if __name__ == "__main__":
    sys.exit(main())
