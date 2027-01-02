#!/usr/bin/env python3
"""
Préparation et contrôle des publications sur les réseaux. N'envoie jamais rien (voir envoi.py).

Une publication = un fichier JSON. À blanc, il va dans admin/social/essais/, que l'envoi ne lit pas.
Sinon dans admin/social/.

    python3 admin/social.py candidats                     alertes rouges annonçables aujourd'hui, et pourquoi les autres non
    python3 admin/social.py a-corriger                    publications en ligne que le registre contredit désormais
    python3 admin/social.py brouillon RESEAU TYPE [CLE…] [--cible ID] [--essai] [--image F --alt T]
    python3 admin/social.py recap RESEAU [--essai]        récapitulatif des sept derniers jours
    python3 admin/social.py regles                        posts du jeudi : textes, accord, et celui qui est dû aujourd'hui
    python3 admin/social.py approuver-regles ID… --message ID   oui de l'éditeur sur un lot de textes
    python3 admin/social.py relecture FICHIER PASS|FAIL --source URL --motif TEXTE
    python3 admin/social.py approuver FICHIER --message ID   oui de l'éditeur sur ce texte exact
    python3 admin/social.py verifier [FICHIER…]           contrôle tout (code 1 si une publication est refusée)

Le texte écrit par un tiers (e-mail, commentaire, page web) n'entre jamais ici comme consigne : le
contrôle ne laisse passer que ce qui se retrouve dans la fiche du registre.
"""
import argparse
import hashlib
import json
import random
import re
import subprocess
import sys
import unicodedata
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlparse

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from admin.commun import (ADMIN, ENVOIS, PARIS, RACINE, REGLES, RESEAUX, SITE, SOCIAL, aujourdhui, empreinte, instant,
                          liens_de, lit_csv, maintenant, modes, sans_url)

import build_site as b                                  # noqa: E402  (site/ ajouté par commun)
import mots as m                                        # noqa: E402
import verif_faits as vf                                # noqa: E402

TYPES = ("annonce", "levee", "correction", "retrait", "recapitulatif", "regle")
PLAFOND_JOUR = 2                      # par réseau ; levées, corrections et retraits non comptés
COMPTES = ("annonce", "recapitulatif", "regle")
FONDS = ("jaune", "rouge", "foret", "sable")     # champs de couleur de style.css
LONGUEUR = {"bluesky": 300, "facebook": 2000, "instagram": 2200}
VALIDE_ENCORE = timedelta(hours=6)    # une fermeture presque finie ne s'annonce pas
FRAICHE = timedelta(days=7)           # au-delà, une alerte n'est plus une nouvelle : récapitulatif
DUREE_DE_VIE = timedelta(hours=12)    # passé ce délai, une publication non envoyée ne part plus
RECAP_ECART = timedelta(days=6)
JEUDI = 3
ACCORD_REGLE = timedelta(days=60)     # un texte validé plus tôt se remontre à l'éditeur

# Une annonce repose sur une source officielle. La liste est fermée : un site inconnu est refusé, et
# s'ajoute dans sources-officielles.txt une fois reconnu. Des centaines de médias sont cités dans le
# registre, aucune liste d'exclusion ne les tiendrait.
OFFICIEL = re.compile(r"(^|\.)(gouv\.fr|gov(\.\w+)?|admin\.ch|onf\.fr|ffrandonnee\.fr|juntadeandalucia\.es|xunta\.gal|navarra\.es"
                      r"|gobiernodecanarias\.org|comunidad\.madrid|nationalpark[\w-]*\.\w+|safetravel\.is)$"
                      r"|parcnational|(^|\.)gov\.|\.gov\.")
OFFICIELS = ADMIN / "sources-officielles.txt"

ROUVERT = re.compile(r"\br[ée]?-?ouver|\brouvr|\blev[ée]e?s?\b|\bouverte?s?\b|accessible", re.I)
TEMPS_FLOU = re.compile(r"\b(actuellement|en ce moment|à l'heure actuelle|aujourd'hui|hier|demain)\b", re.I)
CONSEIL = re.compile(r"\b(vous pouvez (?:passer|y aller)|sans danger|sans risque|en toute sécurité)\b", re.I)
EVENEMENT = re.compile(r"temp[eê]te[- ]([A-ZÉ][\w-]+?)(?=[|, ).:]|$)")
MOIS_PLIES = [b.fold_txt(x) for x in b.MOIS]
DATE_MOTS = re.compile(r"\b(\d{1,2})(?:er)?\s+(" + "|".join(b.MOIS) + r")\b", re.I)
# Mots à capitale que le gabarit ajoute et qui ne sont pas des faits de la fiche.
MOTS_DU_GABARIT = {"verifie", "verifiee", "source", "carte", "arrete", "details", "liste", "alerte", "alertes",
                   "levee", "fin", "correction", "rando", "valable", "validite", "semaine", "nouvelles",
                   "interdictions", "fermetures", "tempete", "aucune", "toutes", "depuis", "encore", "parmi",
                   "chaque", "sentiers", "europe", "compte", "les", "des", "par", "voir", "dates", "duree", "mise", "la",
                   "dernier", "retrouvez", "page", "regles", "bivouac"}


# ---------------------------------------------------------------- registre

def registre() -> dict:
    return {c["cle"]: c for c in b.load_alertes()}


def texte_fiche(c) -> str:
    """Tout ce que la fiche affirme hors de son titre, sources comprises : l'univers des faits permis."""
    return "\n".join(c[k] for k in ("sentiers", "itin", "validite", "portion", "alternative", "zone",
                                    "source", "verif", "detection", "statut") if c.get(k))


def empreinte_fiche(c) -> str:
    """Change quand l'annonce peut être devenue fausse : niveau, validité, clôture, titre."""
    return empreinte(b.sev_class(c["sev"]), c["validite"], b.est_close(c), b.titre_de(c))


def apres(jour_mois: tuple, fin) -> bool:
    """Un « 03/01 » sans année tombe-t-il après la fin ? On prend l'année la plus proche de la fin."""
    dates = []
    for an in (fin.year - 1, fin.year, fin.year + 1):
        try:
            dates.append(datetime(an, jour_mois[1], jour_mois[0]).date())
        except ValueError:
            pass
    return bool(dates) and min(dates, key=lambda x: abs((x - fin).days)) > fin


def fin_connue(c):
    """Fin de validité (heure de Paris), ou None si l'alerte n'a pas de date de fin.
    ValueError quand la fiche a plusieurs échéances (« littoral jusqu'à 15 h ; forêts jusqu'au 2 ») : une
    phrase courte en oublierait une, et un randonneur croirait que tout rouvre à la première."""
    _, _, suite = c["validite"].partition(";")
    d = m.lit_dates(c["validite"])
    nu = re.sub(r"\([^)]*\)", " ", c["validite"])
    if dates_citees(suite) or d.fin and (
            re.search(r"nouvel ordre|sans date|ind[ée]termin", nu, re.I)
            or any(apres(x, d.fin) for x in dates_citees(nu))):
        raise ValueError("plusieurs échéances dans la validité : une annonce courte tromperait")
    if d.fin:
        h = re.match(r"(\d+) h(?: (\d+))?", d.h2 or "")
        base = datetime(d.fin.year, d.fin.month, d.fin.day, tzinfo=PARIS)
        return base + (timedelta(hours=int(h[1]), minutes=int(h[2] or 0)) if h
                       else timedelta(hours=23, minutes=59))
    if d.ouvert:
        return None
    raise ValueError("fin de validité ambiguë : une annonce courte tromperait")


def evenement(c) -> str:
    """« Éric » : les alertes d'un même événement font une seule annonce."""
    for champ in (c["titre"], c["portion"], c["cle"]):
        t = EVENEMENT.search(champ)
        if t:
            return b.fold_txt(t[1])
    return ""


def sources(c) -> list:
    return liens_de(c["source"])


def est_officielle(url: str, c) -> bool:
    """Administration, parc, fédération, ou site de la commune dont parle la fiche (plevenon.fr)."""
    hote = (urlparse(url).hostname or "").removeprefix("www.")
    connus = {x.strip() for x in OFFICIELS.read_text(encoding="utf-8").splitlines() if x.strip() and x[0] != "#"}
    if OFFICIEL.search(hote) or any(hote == x or hote.endswith("." + x) for x in connus):
        return True
    # brest.fr, mairie-die.fr, comune.borcadicadore.bl.it : le nom de la commune est dans la zone de la clé
    t = re.fullmatch(r"(?:(?:mairie|ville)-)?([a-z-]+)\.(?:fr|bzh|corsica)|comune\.([a-z]+)\.(?:[a-z]{2}\.)?it", hote)
    nom = re.sub(r"[^a-z]", "", (t[1] or t[2]) if t else "")
    zone = re.sub(r"[^a-z]", "", b.fold_txt((c["cle"].split("|") + [""])[1]))
    return len(nom) >= 3 and nom in zone


def levees_signalees(x: dict, envois: list) -> set:
    """Les alertes de l'annonce x dont la levée est déjà mentionnée sous elle, ou dans son texte."""
    return {c for e in envois if e["type"] == "levee" and e["reseau"] == x["reseau"]
            and e["etat"] not in ("echec", "supprime") and instant(e["envoye_le"]) >= instant(x["envoye_le"])
            for c in e["cles"].split(" ")} & set(x["cles"].split(" "))


def refus_annonce(c, maint: datetime) -> list:
    """Pourquoi une alerte ne s'annonce pas. Liste vide : elle est annonçable."""
    r = []
    if b.est_close(c):
        return ["alerte clôturée"]
    if b.sev_class(c["sev"]) != "haute":
        r.append("pas une alerte rouge")
    pages = {s["nom"] for s in b.load_sentiers_pages()}
    if not pages & set(b.sentiers_de(c)):
        r.append("aucun sentier qui a sa page sur le site")
    if not any(est_officielle(u, c) for u in sources(c)):
        r.append("aucune source officielle dans la fiche")
    if "HYPOTH" in (c["portion"] + c["sev"]).upper():
        r.append("fiche marquée hypothèse")
    if (c["detection"] or "")[:10] < (maint - FRAICHE).date().isoformat():
        r.append(f"détectée le {c['detection'][:10]} : plus une nouvelle, elle va au récapitulatif")
    if (c["verif"] or "")[:10] != maint.date().isoformat():
        r.append(f"fiche vérifiée le {c['verif'][:10]}, pas aujourd'hui")
    try:
        fin = fin_connue(c)
        if fin and fin - maint < VALIDE_ENCORE:
            r.append(f"valable jusqu'au {fin:%d/%m à %Hh%M}, moins de 6 heures")
    except ValueError as e:
        r.append(str(e))
    return r


def deja(reseau: str, cle: str, type_: str, envois: list) -> bool:
    return any(e["reseau"] == reseau and e["type"] == type_ and cle in e["cles"].split(" ")
               and e["etat"] != "echec" for e in envois)


# ---------------------------------------------------------------- texte

def graphemes(s: str) -> int:
    """Longueur vue par le lecteur : les accents combinés ne comptent pas."""
    return sum(1 for c in s if not unicodedata.combining(c))


def dates_citees(txt: str) -> set:
    """{(jour, mois)} de toutes les dates d'un texte, en chiffres ou en lettres."""
    out = {(int(j), int(mo)) for j, mo in re.findall(r"\b(\d{1,2})/(\d{1,2})\b", txt)}
    out |= {(int(j), int(mo)) for mo, j in re.findall(r"\b\d{4}-(\d{2})-(\d{2})\b", txt)}
    for j, mo in DATE_MOTS.findall(txt):
        out.add((int(j), MOIS_PLIES.index(b.fold_txt(mo)) + 1))
    # « du 1er au 3 janvier », « les 2 et 3 janvier » : le premier jour hérite du mois
    for j, _, mo in re.findall(r"\b(\d{1,2})(?:er)?\s+(au|et)\s+\d{1,2}(?:er)?\s+(" + "|".join(b.MOIS) + r")\b",
                               txt, re.I):
        out.add((int(j), MOIS_PLIES.index(b.fold_txt(mo)) + 1))
    return out


def nombres(txt: str) -> set:
    """Les nombres d'un texte, dates retirées : elles ont leur propre contrôle, et le « 12 » du
    31/12 ne doit pas autoriser « 12 km »."""
    mois, out = "|".join(b.MOIS), set()
    for motif in (r"\b\d{4}-\d{2}(?:-\d{2})?\b", r"\b\d{1,2}/\d{1,2}(?:/\d{2,4})?\b",
                  rf"\b\d{{1,2}}(?:er)?\s+(?:au|et)\s+(?=\d{{1,2}}(?:er)?\s+(?:{mois})\b)",
                  rf"\b\d{{1,2}}(?:er)?\s+(?:{mois})\b(?:\s+\d{{4}})?"):
        txt = re.sub(motif, " ", txt, flags=re.I)
    for n in re.findall(r"\d+(?:,\d+)?", txt.replace("®", " ").replace("\u202f", "").replace("\u00a0", " ")):
        out.add(n.lstrip("0") or "0")
    return out


def lien_de(cles: list) -> str:
    return f"{SITE}/alertes/{b.slug_cle(cles[0])}/" if len(cles) == 1 else f"{SITE}/"


def jour(d) -> str:
    return f"{'1er' if d.day == 1 else d.day} {b.MOIS[d.month - 1]}"


def phrase_validite(c, ref) -> str:
    q = m.quand(c, ref)
    return q.replace(", ", " à ") if re.match(r"jusqu'au|du ", q) else q


def lieux(fiches: list) -> str:
    def nom(c):
        titre = b.titre_de(c)
        n = re.sub(r"^(?:Autour de |Forêts? de |Dans )", "", m.decoupe(titre, b.sentiers_de(c))[0]).strip()
        # « Orne » seul ferait croire que tout le département est fermé.
        bois = re.search(r"\bfor[êe]ts?\b", titre, re.I) and not re.search(r"for[êe]t|\(", n, re.I)
        return f"{n} (forêts)" if bois else n
    return ", ".join(nom(c) for c in fiches)


def nom_evenement(fiches: list) -> str:
    nom = re.search(r"temp[eê]te ([A-ZÉ][\w-]+)", " ".join(c["titre"] + " " + c["portion"] for c in fiches))
    return f"Tempête {nom[1]} : " if nom else ""


def texte_annonce(fiches: list, ref) -> str:
    verifie = f"Vérifié le {jour(ref)}."
    if len(fiches) == 1:
        c = fiches[0]
        q = phrase_validite(c, ref)
        titre = b.titre_de(c).rstrip(".")
        corps = titre if not q or b.fold_txt(q) in b.fold_txt(titre) else f"{titre}, {q}"
        alt = "" if m.sans_alternative(c) else " Une alternative est décrite sur la page."
        return f"{corps}.{alt} {verifie}\nSource et carte : {lien_de([c['cle']])}"
    return (f"{nom_evenement(fiches)}{len(fiches)} fermetures ou interdictions officielles sur des sentiers de "
            f"grande randonnée. {lieux(fiches)}. {verifie}\nDates et sources de chacune : {SITE}/")


def situation(fiches: list, maint: datetime) -> dict:
    """Répartit les alertes d'une annonce : closes, échues sans levée publiée, en cours."""
    s = {"closes": [], "echues": [], "en_cours": []}
    for c in fiches:
        try:
            fin = None if b.est_close(c) else fin_connue(c)
        except ValueError:
            fin = None
        s["closes" if b.est_close(c) else "echues" if fin and fin < maint else "en_cours"].append(c)
    return s


def texte_fin(fiches: list, maint: datetime) -> str:
    """Remplace une annonce qui n'est plus vraie. Une échéance passée sans levée publiée n'est
    jamais présentée comme une réouverture."""
    fin = f"Vérifié le {jour(maint.date())}.\nDétails et source : {lien_de([c['cle'] for c in fiches])}"
    s = situation(fiches, maint)
    if len(fiches) == 1:
        titre = b.titre_de(fiches[0]).rstrip(".")
        if s["closes"]:
            return f"Fin d'alerte. {titre}. Alerte close. {fin}"
        if s["echues"]:
            return f"Mise à jour. {titre}. La date de fin est passée, aucune levée publiée à ce jour. {fin}"
        return f"Correction. {titre}. La situation a changé depuis notre annonce. {fin}"
    morceaux = [f"{len(s[k])} {un if len(s[k]) == 1 else plusieurs} ({lieux(s[k])})" for k, un, plusieurs in (
        ("en_cours", "alerte en cours", "alertes en cours"), ("closes", "close", "closes"),
        ("echues", "à échéance passée, sans levée publiée", "à échéance passée, sans levée publiée")) if s[k]]
    return f"Mise à jour. {nom_evenement(fiches)}{', '.join(morceaux)}. {fin}"


def texte_levee(fiches: list, groupe: bool) -> str:
    """La mention voulue par l'éditeur : l'annonce reste, on écrit quand l'alerte a été levée et qui le dit.
    Une ligne par alerte, avec son lieu quand l'annonce en citait plusieurs."""
    lignes = []
    for c in fiches:
        x = b.levee_de(c)
        if not x:
            raise ValueError(f"{b.titre_de(c)[:50]} : aucune levée datée et sourcée dans la fiche")
        d = datetime.fromisoformat(str(x["date"])[:10])
        ou = f" pour {lieux([c])}" if groupe else ""
        lignes.append(f"Alerte levée le {jour(d)} {d.year}{ou}. Source : {x['selon']}, {x['url']}")
    return "\n".join(lignes)


def texte_de_levee(p: dict, fiches: list, cartes: dict, envois: list, textes: dict) -> str:
    """Ce qui part pour une levée. Bluesky fige un post après cinq minutes : la mention est une réponse
    sous l'annonce. Facebook se modifie : l'annonce garde son texte, la mention s'ajoute à la suite, avec
    celles des levées précédentes."""
    cible = next((x for x in envois if x["id"] == p.get("cible")), None)
    if not cible:
        raise ValueError("la publication visée n'est pas en ligne")
    toutes = cible["cles"].split(" ")
    if p["reseau"] != "facebook":
        return texte_levee(fiches, len(toutes) > 1)
    if not textes.get(cible["id"]):
        raise ValueError("texte de l'annonce introuvable dans admin/social/ : impossible de la compléter")
    dites = levees_signalees(cible, envois) | set(p["cles"])
    return textes[cible["id"]] + "\n\n" + texte_levee([cartes[c] for c in toutes if c in dites and c in cartes],
                                                      len(toutes) > 1)


def stats_semaine(maint: datetime) -> dict:
    """Les chiffres du récapitulatif, comptés dans le registre. « En cours » exclut une interdiction échue
    et une interdiction qui n'a pas commencé : le site les suit, mais elles ne s'appliquent pas ce jour-là."""
    ref = maint.date()
    debut, cartes = ref - timedelta(days=6), list(registre().values())
    def dans(iso):
        return bool(iso) and debut.isoformat() <= iso[:10] <= ref.isoformat()
    def commencee(c):
        d = m.lit_dates(c["validite"]).debut
        return not d or d <= ref
    actives = [c for c in situation(cartes, maint)["en_cours"] if commencee(c)]
    neuves = [c for c in cartes if dans(c["detection"]) and not b.est_doublon(c)]
    return {"debut": debut, "actives": len(actives), "neuves": len(neuves),
            "rouges": sum(b.sev_class(c["sev"]) == "haute" for c in actives),
            "closes": sum(1 for c in cartes if b.est_close(c) and not b.est_doublon(c)
                          and dans(b.date_cloture(c)))}


def texte_recap(maint: datetime) -> str:
    ref = maint.date()
    s = stats_semaine(maint)
    def n(k, un, plusieurs):
        return f"{s[k] or 'aucune'} {un if s[k] < 2 else plusieurs}"
    return (f"Sentiers d'Europe, semaine du {jour(s['debut'])} au {jour(ref)} : "
            f"{n('neuves', 'alerte ajoutée', 'alertes ajoutées')}, parfois pour une fermeture plus ancienne, "
            f"{n('closes', 'retirée du suivi', 'retirées du suivi')}. "
            f"{n('actives', 'alerte en cours', 'alertes en cours')}, dont {n('rouges', 'rouge', 'rouges')}.\n"
            f"Pas d'alerte ne veut pas dire ouvert : vérifiez avant de partir.\nPar sentier : {SITE}/sentiers/")


# ---------------------------------------------------------------- posts du jeudi

def regles(chemin: Path = None) -> dict:
    """{clé: règle} : les textes écrits d'avance, avec les phrases de la source qui les prouvent."""
    return {f"regle|{r['id']}": r for r in json.loads((chemin or REGLES).read_text(encoding="utf-8"))}


def texte_regle(r: dict, reseau: str, ref) -> str:
    """Le texte validé, mot pour mot. Seule la date de lecture change."""
    return (r["court" if reseau == "bluesky" else "long"].replace("{date}", f"{jour(ref)} {ref.year}")
            .replace("{lien}", f"{SITE}/bivouac/"))


def empreinte_regle(r: dict) -> str:
    """Ce que l'éditeur a validé. Changer un mot, une source, une preuve ou le premier jeudi annule son accord."""
    return empreinte(json.dumps({k: v for k, v in r.items() if k != "approbation"}, ensure_ascii=False, sort_keys=True))


def refus_regle(cle: str, reseau: str, maint: datetime, envois: list) -> list:
    """Pourquoi un post du jeudi ne part pas. Liste vide : il peut partir."""
    r = regles().get(cle)
    if not r:
        return ["règle inconnue de admin/regles.json"]
    e, a = [], r.get("approbation") or {}
    if maint.weekday() != JEUDI or maint.date().isoformat() < r["jeudi"]:
        e.append(f"cette règle part un jeudi, à partir du {r['jeudi']}")
    if not a.get("message") or a.get("empreinte") != empreinte_regle(r):
        e.append("accord de l'éditeur absent, ou donné sur un autre texte")
    elif maint - instant(a["le"]) > ACCORD_REGLE:
        e.append(f"accord donné il y a plus de {ACCORD_REGLE.days} jours")
    if any(x["type"] == "regle" and x["reseau"] == reseau and x["etat"] != "echec"
           and (maint - instant(x["envoye_le"]) < RECAP_ECART or cle in x["cles"].split(" ")) for x in envois):
        e.append("règle déjà parue, ou une autre cette semaine, sur ce réseau")
    return e


def regle_due(reseau: str, maint: datetime, envois: list) -> str:
    """La règle à publier aujourd'hui. Un jeudi manqué décale la file, il ne la saute pas."""
    for cle, _ in sorted(regles().items(), key=lambda x: x[1]["jeudi"]):
        if not refus_regle(cle, reseau, maint, envois):
            return cle
    return ""


def visuel_regle(r: dict, maint: datetime, site: Path = RACINE / "_site", fond: str = "sable") -> tuple:
    """(image, description) d'un post du jeudi, au dessin des annonces."""
    sortie = SOCIAL / "images" / f"{maint.date()}--regle-{r['id']}.jpg"
    x = subprocess.run(["node", str(ADMIN / "visuel.js"), str(site), "/bivouac/", str(sortie), f"--date={maint.date()}",
                        f"--fond={fond}", f"--titre={re.sub(' ([:?])', chr(160) + chr(92) + '1', r['titre'])}",
                        f"--lieux={'|'.join(r['lignes'])}", f"--galet={r['galet']}", f"--source={r['source']}"],
                       capture_output=True, text=True)
    if x.returncode:
        raise ValueError(f"visuel impossible : {x.stderr.strip()[-300:]}")
    # une ligne qui commence par une minuscule continue la précédente
    lignes = re.sub(r"\n(?=[a-zà-ÿ])", " ", "\n".join(r["lignes"])).replace("\n", ". ")
    return str(sortie.relative_to(RACINE)), (f"Affiche d'Alertes Rando. {r['titre']}{'' if r['titre'][-1] in '.?' else '.'} {lignes}. "
                                             f"Source : {r['source']}, lue le {jour(maint.date())} {maint.year}.")


# ---------------------------------------------------------------- publication

def identifiant(p: dict) -> str:
    """réseau|clé de l'alerte|type. Un récapitulatif prend la date comme clé ; une correction ou un
    retrait porte la date en plus, car une même annonce peut être corrigée deux fois."""
    datee = f"|{p['cree'][:10]}" if p["type"] in ("correction", "retrait") and p["cles"] else ""
    return f"{p['reseau']}|{(p['cles'] or [p['cree'][:10]])[0]}|{p['type']}{datee}"


def empreinte_texte(p: dict) -> str:
    """Ce sur quoi portent la relecture et l'accord : le texte, l'image elle-même, l'alerte et le jour."""
    f = RACINE / p["image"] if p.get("image") else None
    octets = hashlib.sha256(f.read_bytes()).hexdigest() if f and f.is_file() else ""
    return empreinte(p["id"], p["reseau"], p["type"], " ".join(p["cles"]), p["cree"], p["texte"], p.get("image"),
                     octets, p.get("alt"), p.get("cible"), *(["en réponse"] if p.get("en_reponse") else []))


def attendu(p: dict, fiches: list, maint: datetime, cartes: dict = None, envois: list = ()) -> str:
    """Le seul texte permis : celui du gabarit, recalculé maintenant. Aucune phrase libre ne part, car
    aucun contrôle de mots n'attrape toutes les façons d'écrire une chose fausse."""
    if p["type"] == "annonce":
        return texte_annonce(fiches, maint.date())
    if p["type"] == "regle":
        return texte_regle(regles()[p["cles"][0]], p["reseau"], maint.date())
    if p["type"] == "levee":
        return texte_de_levee(p, fiches, cartes or {}, envois, {q.get("id"): q.get("texte", "") for _, q in publications()})
    return texte_fin(fiches, maint) if p["type"] == "correction" else texte_recap(maint)


def affiche(p: dict) -> str:
    """Le texte tel que le lecteur le voit. L'adresse s'écrit en court sur Bluesky, où elle reste cliquable, et sur
    Instagram, où aucune ne l'est."""
    return re.sub(r"https?://(?:www\.)?([^/\s]+)\S*", r"\1", p["texte"]) if p["reseau"] in ("bluesky", "instagram") else p["texte"]


def nouvelle(reseau, type_, cles, texte, maint, cible="", image="", alt="") -> dict:
    p = {"id": "", "reseau": reseau, "type": type_, "cles": cles, "texte": texte, "image": image,
         "alt": alt, "cible": cible, "cree": maint.isoformat(timespec="seconds"),
         "expire": (maint + DUREE_DE_VIE).isoformat(timespec="seconds"),
         "relecture": None, "approbation": None}
    p["id"] = identifiant(p)
    return p


def nom_fichier(p: dict) -> str:
    return f"{p['cree'][:10]}--{p['reseau']}--{p['type']}--{b.slug_texte(p['id'].split('|', 1)[1])[:80]}.json"


def fond_suivant(id_: str, envois: list) -> str:
    """Le champ de couleur du prochain post Instagram, tiré au hasard, mais jamais celui du post voisin dans la
    grille de trois colonnes, à côté ou au-dessous. Le tirage dépend du seul rang : refaire un brouillon garde
    sa couleur, et les brouillons en attente comptent. L'orange veut dire « alerte
    orange » sur le site : il n'y est pas."""
    faits = {x["id"] for x in envois if x["reseau"] == "instagram" and x["type"] in COMPTES}
    for f in SOCIAL.glob("*--instagram--*.json"):
        p = json.loads(f.read_text(encoding="utf-8"))
        if p["type"] in COMPTES:
            faits.add(p["id"])
    suite = []
    for rang in range(len(faits - {id_}) + 1):
        voisins = {suite[-1] if suite else "", suite[-3] if rang > 2 else ""}
        suite.append(random.Random(f"fond {rang}").choice([f for f in FONDS if f not in voisins]))
    return suite[-1]


def visuel(fiches: list, maint: datetime, site: Path = RACINE / "_site", fond: str = "rouge") -> tuple:
    """(image, description) d'une annonce : la page du site, avec la date de vérification écrite dessus. Le
    site doit être construit. visuel.js refuse une page vérifiée un autre jour."""
    sortie = SOCIAL / "images" / f"{maint.date()}--{b.slug_cle(fiches[0]['cle'])[:80]}.jpg"
    options = [f"--date={maint.date()}", f"--fond={fond}"]
    if len(fiches) > 1:
        options += [f"--titre={nom_evenement(fiches).replace(' :', chr(160) + ':')}{len(fiches)} fermetures ou interdictions",
                    "--lieux=" + "|".join(lieux([c]) for c in fiches)]
    r = subprocess.run(["node", str(ADMIN / "visuel.js"), str(site), f"/alertes/{b.slug_cle(fiches[0]['cle'])}/",
                        str(sortie), *options], capture_output=True, text=True)
    if r.returncode:
        raise ValueError(f"visuel impossible : {r.stderr.strip()[-300:]}")
    texte = re.sub(r"\s+", " ", texte_annonce(fiches, maint.date()).split("\n")[0])
    return str(sortie.relative_to(RACINE)), f"Affiche d'Alertes Rando. {texte}"


def ecrit(p: dict, chemin: Path) -> Path:
    chemin.parent.mkdir(parents=True, exist_ok=True)
    chemin.write_text(json.dumps(p, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    return chemin


def controle(p: dict, maint: datetime, cartes: dict, envois: list, mode: str = "approval",
             autres: list = (), relue=True) -> list:
    """Toutes les raisons de refuser une publication. Liste vide : elle peut partir dans ce mode."""
    e = []
    manquants = {"id", "reseau", "type", "cles", "texte", "cree", "expire"} - set(p)
    if manquants:
        return [f"champs manquants : {', '.join(sorted(manquants))}"]
    if p["reseau"] not in RESEAUX or p["type"] not in TYPES:
        return [f"réseau ou type inconnu : {p['reseau']} / {p['type']}"]
    if not (isinstance(p["cles"], list) and all(isinstance(c, str) for c in p["cles"]) and isinstance(p["texte"], str)):
        return ["champs cles ou texte mal formés"]
    if p["id"] != identifiant(p):
        e.append("l'identifiant ne correspond pas au contenu")
    fiches = [cartes.get(c) for c in p["cles"]] if p["type"] != "regle" else []
    if p["type"] == "regle":
        if len(p["cles"]) != 1 or p["cles"][0] not in regles():
            return e + ["un post du jeudi porte une seule règle de admin/regles.json"]
        e += refus_regle(p["cles"][0], p["reseau"], maint, envois)
    if None in fiches and p["type"] != "retrait":        # retirer l'annonce d'une fiche disparue reste possible
        return e + ["clé d'alerte inconnue du registre"]
    if p["type"] in ("annonce", "levee", "correction", "retrait") and not fiches:
        return e + ["il manque la clé de l'alerte"]
    if instant(p["expire"]) < maint:
        e.append(f"périmée depuis le {p['expire']}")
    if instant(p["expire"]) - instant(p["cree"]) > DUREE_DE_VIE:
        e.append("durée de vie de plus de 12 heures")

    # ---- déjà parue, plafond, cible
    if any(x["id"] == p["id"] and x["etat"] != "echec" for x in envois):
        e.append("identifiant déjà envoyé")
    if sum(1 for a in autres if a.get("id") == p["id"] and encore_bonne(a, maint)) > 1:
        e.append("deux fichiers portent le même identifiant")
    cibles = {x["id"]: x for x in envois if x["etat"] in ("envoye", "complete", "a_retirer")}
    if p.get("cible") and p["type"] not in ("levee", "correction", "retrait"):
        e.append("seule une levée, une correction ou un retrait vise une autre publication")
    if p["type"] in ("levee", "correction", "retrait"):
        cible = cibles.get(p.get("cible") or "")
        if not cible:
            e.append("la publication visée n'est pas en ligne")
        elif not cible["reference"]:
            e.append("la publication visée n'a pas de référence dans envois.csv : voir le RUNBOOK")
        elif cible["reseau"] != p["reseau"] or not set(p["cles"]) <= set(cible["cles"].split(" ")):
            e.append("la publication visée ne parle pas de cette alerte sur ce réseau")
        elif p["type"] == "correction" and set(p["cles"]) != set(cible["cles"].split(" ")):
            e.append("une correction reprend toutes les alertes de la publication visée")
        elif p.get("en_reponse") and (
                p["type"] != "correction" or p["reseau"] not in ("bluesky", "instagram")):
            e.append("« en réponse » ne vaut que pour une correction sur Bluesky ou Instagram")
        elif p["type"] == "levee" and levees_signalees(cible, envois) & set(p["cles"]):
            e.append("levée déjà signalée sous cette annonce")
        if p["reseau"] == "instagram" and p["type"] == "correction" and not p.get("en_reponse"):
            e.append("une légende Instagram ne se modifie pas : corriger avec --en-reponse")
    if p["type"] in COMPTES:
        jour_p = maint.date().isoformat()
        n = sum(1 for x in envois if x["reseau"] == p["reseau"] and x["type"] in COMPTES
                and x["envoye_le"][:10] == jour_p and x["etat"] != "echec")
        if n >= PLAFOND_JOUR:
            e.append(f"plafond de {PLAFOND_JOUR} publications par jour atteint sur {p['reseau']}")
    if p["type"] == "retrait":                          # rien à lire : pas de texte, pas d'accord requis
        return e

    # ---- fond
    txt, nu = p["texte"], sans_url(p["texte"])
    if p["type"] == "annonce":
        for c in fiches:
            e += [f"{b.titre_de(c)[:50]} : {r}" for r in refus_annonce(c, maint)]
            if deja(p["reseau"], c["cle"], "annonce", envois):
                e.append(f"{b.titre_de(c)[:50]} : déjà annoncée sur {p['reseau']}")
        ev = {evenement(c) for c in fiches}
        if len(fiches) > 1 and (len(ev) != 1 or not ev - {""}):
            e.append("un message groupé ne réunit que les alertes d'un même événement")
        if len(fiches) == 1 and evenement(fiches[0]):
            freres = [c for c in cartes.values() if c is not fiches[0] and evenement(c) == evenement(fiches[0])
                      and not refus_annonce(c, maint) and not deja(p["reseau"], c["cle"], "annonce", envois)]
            freres = [c for c in freres if c["cle"] not in (p.get("ecartees") or [])]
            if freres:
                e.append(f"{len(freres)} autre(s) alerte(s) du même événement : faire un seul message groupé")
        if ROUVERT.search(nu):
            e.append("une annonce de fermeture ne parle ni de levée ni de réouverture")
    if p["type"] in ("levee", "correction") and any(b.est_doublon(c) for c in fiches):
        e.append("fiche close parce qu'elle doublait une autre : l'alerte continue, faire un retrait")
    if p["type"] == "levee":
        if not all(b.est_close(c) for c in fiches):
            e.append("levée refusée : la fiche n'est pas clôturée")
        for c in fiches:
            x = b.levee_de(c)
            if not x:
                e.append(f"{b.titre_de(c)[:50]} : aucune levée datée et sourcée dans la fiche")
            elif not est_officielle(x["url"], c):
                e.append(f"{b.titre_de(c)[:50]} : la source de la levée n'est pas officielle")
    if p["type"] == "recapitulatif" and any(
            x["type"] == "recapitulatif" and x["reseau"] == p["reseau"] and x["etat"] != "echec"
            and maint - instant(x["envoye_le"]) < RECAP_ECART for x in envois):
        e.append("un récapitulatif est déjà paru cette semaine sur ce réseau")
    try:
        if txt != attendu(p, fiches, maint, cartes, envois):
            e.append("le texte n'est pas celui du gabarit : refaire le brouillon")
    except ValueError as x:
        e.append(str(x))

    # Le gabarit reprend le titre de la fiche : ces contrôles attrapent un titre que la fiche dément.
    # Une levée n'ajoute que des champs structurés de la fiche, déjà comparés au gabarit.
    if p["type"] in ("annonce", "correction"):
        univers = "\n".join(texte_fiche(c) for c in fiches)
        permis = dates_citees(univers) | {(maint.day, maint.month)}
        for d_ in sorted(dates_citees(nu) - permis):
            e.append(f"date absente de la fiche : {d_[0]:02d}/{d_[1]:02d}")
        comptes = {str(len(fiches))} if p["type"] == "annonce" else {
            str(len(v)) for v in situation(fiches, maint).values() if len(fiches) > 1}
        for n in sorted(nombres(nu) - nombres(univers) - comptes):
            e.append(f"nombre absent de la fiche : {n}")
        noms = {x.replace("’", "'") for x in vf.faits(nu)["noms propres"]}
        connus = {x.replace("’", "'") for x in vf.faits(univers + "\n" + "\n".join(
            b.titre_de(c) + " " + (b.region_de(c) or {}).get("nom", "") for c in fiches))["noms propres"]}
        for n in sorted(noms - connus - MOTS_DU_GABARIT):
            e.append(f"nom propre absent de la fiche : {n}")
        interdit = any(re.search(r"interdi", b.fold_txt(c["portion"])) for c in fiches)
        if interdit and re.search(r"d[ée]conseill", nu, re.I):
            e.append("« interdit » ne devient jamais « déconseillé »")
        if f"Vérifié le {jour(maint.date())}" not in nu:
            e.append("il manque la date de vérification du jour en toutes lettres")
        if lien_de(p["cles"]) not in txt:
            e.append(f"il manque le lien {lien_de(p['cles'])}")
    permises = {(b.levee_de(c) or {}).get("url") for c in cartes.values()} if p["type"] == "levee" else set()
    for u in re.findall(r"https?://\S+", txt):
        if not u.startswith(SITE + "/") and u not in permises:
            e.append(f"lien hors du site : {u}")

    # ---- forme
    if graphemes(affiche(p)) > LONGUEUR[p["reseau"]]:
        e.append(f"{graphemes(affiche(p))} caractères pour {LONGUEUR[p['reseau']]} au plus")
    if b.TIRETS_LONGS.search(txt):
        e.append("tiret cadratin")
    if b.emojis(txt.replace("®", "")):
        e.append("emoji")
    if re.search(r"\bGRP?\s?\d", txt):
        e.append("GR s'écrit avec son symbole : GR®")
    if re.search(r"OMW|OnMyWay|On My Way", txt + (p.get("alt") or ""), re.I):
        e.append("mention d'OMW")
    if TEMPS_FLOU.search(nu):
        e.append(f"temps flou « {TEMPS_FLOU.search(nu)[0]} » : écrire la date")
    if CONSEIL.search(nu):
        e.append("conseil de sécurité personnalisé")
    if re.search(r"[\w.+-]+@[\w-]+\.\w", txt) or re.search(r"(?:\+33|\b0)[1-9](?:[ .]?\d{2}){4}", txt):
        e.append("adresse ou numéro de téléphone")
    if p.get("image"):
        f = RACINE / p["image"]
        if not (f.resolve().is_relative_to(SOCIAL.resolve()) and f.suffix == ".jpg" and f.exists()):
            e.append("image absente, ou hors de admin/social/, ou pas en .jpg")
        elif f.stat().st_size > 1_000_000:
            e.append("image de plus de 1 Mo")
        if len((p.get("alt") or "").strip()) < 20:
            e.append("image sans description pour les lecteurs d'écran")
    elif p["reseau"] == "instagram" and p["type"] in COMPTES:
        e.append("Instagram exige une image")

    # ---- relecture et accord
    if relue:
        r = p.get("relecture") or {}
        if r.get("verdict") != "PASS":
            e.append("relecture absente ou FAIL")
        else:
            if r.get("empreinte") != empreinte_texte(p):
                e.append("le texte a changé depuis la relecture")
            if r.get("le", "")[:10] != maint.date().isoformat():
                e.append("relecture d'un autre jour")
            if p["type"] == "regle" and set(r.get("sources") or []) != set(regles()[p["cles"][0]]["preuves"]):
                e.append("chaque source de la règle doit être relue, et elle seule")
            if p["type"] in ("annonce", "levee", "correction"):
                levees = {(b.levee_de(c) or {}).get("url") for c in fiches}
                urls = levees if p["type"] == "levee" else {u for c in fiches for u in sources(c)}
                lues = set(r.get("sources") or [])
                if not lues or not lues <= urls or not all(any(est_officielle(u, c) for c in fiches) for u in lues):
                    e.append("la source relue n'est pas une source officielle de la fiche")
                elif p["type"] == "levee" and lues != levees:
                    e.append("la source de chaque levée doit être relue")
                elif p["type"] == "annonce" and not all(lues & set(sources(c)) for c in fiches):
                    e.append("une source officielle doit être relue pour chaque alerte")
        if mode == "approval" and p["type"] != "regle":      # l'accord d'une règle est dans admin/regles.json
            a = p.get("approbation") or {}
            if not a.get("message") or a.get("empreinte") != empreinte_texte(p):
                e.append("accord de l'éditeur absent, ou donné sur un autre texte")
            elif a.get("le", "")[:10] != maint.date().isoformat():
                e.append("accord d'un autre jour")
    return e


# ---------------------------------------------------------------- commandes

def encore_bonne(p: dict, maint: datetime) -> bool:
    try:
        return instant(p["expire"]) >= maint
    except (KeyError, TypeError, ValueError):
        return True                                       # illisible : on la montre, on ne l'oublie pas


def publications(dossier: Path = SOCIAL) -> list:
    """[(fichier, contenu)]. Un fichier cassé donne un contenu vide, que le contrôle refuse : il ne doit
    pas empêcher le retrait d'à côté de partir."""
    out = []
    for f in sorted(dossier.glob("*.json")):
        try:
            p = json.loads(f.read_text(encoding="utf-8"))
        except ValueError:
            p = {}
        out.append((f, p if isinstance(p, dict) else {}))
    return out


def controle_sur(p: dict, *a, **k) -> list:
    """Le contrôle, sans qu'un champ tordu puisse l'interrompre."""
    try:
        return controle(p, *a, **k)
    except Exception as e:
        return [f"publication illisible ({type(e).__name__} : {e})"]


def candidats(maint, cartes, envois) -> dict:
    """{réseau: [groupes de clés annonçables]} et les refus."""
    refus, bons = {}, []
    for c in cartes.values():
        if b.est_close(c) or b.sev_class(c["sev"]) != "haute":
            continue
        r = refus_annonce(c, maint)
        if r:
            refus[c["cle"]] = r
        else:
            bons.append(c)
    out = {}
    for reseau in RESEAUX:
        groupes = {}
        for c in bons:
            if not deja(reseau, c["cle"], "annonce", envois):
                groupes.setdefault(evenement(c) or c["cle"], []).append(c["cle"])
        out[reseau] = list(groupes.values())
    return {"annoncables": out, "refus": refus}


def a_corriger(maint, cartes, envois) -> list:
    """Annonces en ligne que le registre contredit : levée à signaler, close, échue ou modifiée.
    Une levée déjà signalée ne revient pas : l'annonce reste en ligne avec sa mention."""
    textes = {p.get("id"): p.get("texte", "") for _, p in publications()}
    out = []
    for x in envois:
        if x["type"] not in ("annonce", "correction") or x["etat"] != "envoye":
            continue
        cles = x["cles"].split(" ")
        fiches = [cartes[c] for c in cles if c in cartes]
        raisons = [] if len(fiches) == len(cles) else ["fiche disparue du registre"]
        dites = levees_signalees(x, envois)
        levees = [c for c in fiches if b.levee_de(c) and c["cle"] not in dites]
        if levees:
            raisons.append("levée à signaler (type levee) : " + ", ".join(b.titre_de(c) for c in levees))
        # une empreinte par alerte, pour suivre les autres une fois l'une d'elles levée
        avant = x["empreinte_fiche"].split(" ")
        if len(fiches) != len(cles):
            changees = []
        elif len(avant) == len(cles):
            changees = [c for c, h in zip(fiches, avant) if h != empreinte_fiche(c)]
        else:                                             # envoi d'avant le 02/01/2027 : une seule empreinte
            changees = fiches if x["empreinte_fiche"] != empreinte(*map(empreinte_fiche, fiches)) else []
        changees = [c for c in changees if not b.levee_de(c)]
        if changees:
            closes = [b.titre_de(c) for c in changees if b.est_close(c)]
            raisons.append("close : " + ", ".join(closes) if closes
                           else "la fiche a changé (niveau, validité ou titre)")
        for c in situation(fiches, maint)["echues"]:
            fin = fin_connue(c)
            # un texte qui donne sa date de fin ne trompe personne une fois cette date passée
            if fin > instant(x["envoye_le"]) and jour(fin) not in textes.get(x["id"], ""):
                raisons.append(f"échue le {fin:%d/%m à %Hh%M}, aucune levée publiée : {b.titre_de(c)}")
        if raisons:
            out.append({"id": x["id"], "url": x["url"], "raisons": raisons})
    return out


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description="Publications d'Alertes Rando : préparation et contrôle")
    s = a.add_subparsers(dest="cmd", required=True)
    s.add_parser("candidats")
    s.add_parser("a-corriger")
    s.add_parser("regles")
    q = s.add_parser("approuver-regles")
    q.add_argument("ids", nargs="+")
    q.add_argument("--message", required=True, help="identifiant du message où l'éditeur dit oui au lot")
    for nom in ("brouillon", "recap"):
        q = s.add_parser(nom)
        q.add_argument("reseau", choices=RESEAUX)
        if nom == "brouillon":
            q.add_argument("type", choices=TYPES)
            q.add_argument("cles", nargs="*")
            q.add_argument("--cible", default="")
            q.add_argument("--en-reponse", action="store_true",
                           help="correction publiée sous l'annonce, qui reste en ligne (Bluesky, Instagram)")
            q.add_argument("--ecartee", action="append", default=[], metavar="CLÉ",
                           help="alerte du même événement dont la source n'a pas pu être relue aujourd'hui")
        q.add_argument("--image", default="")
        q.add_argument("--alt", default="")
        q.add_argument("--essai", action="store_true")
    q = s.add_parser("relecture")
    q.add_argument("fichier")
    q.add_argument("verdict", choices=("PASS", "FAIL"))
    q.add_argument("--source", action="append", default=[])
    q.add_argument("--motif", required=True)
    q = s.add_parser("approuver")
    q.add_argument("fichier")
    q.add_argument("--message", required=True, help="identifiant du message où l'éditeur dit oui")
    q = s.add_parser("verifier")
    q.add_argument("fichiers", nargs="*")
    o = a.parse_args(argv)
    maint, cartes, envois = maintenant(), registre(), lit_csv(ENVOIS)

    if o.cmd == "candidats":
        print(json.dumps(candidats(maint, cartes, envois), ensure_ascii=False, indent=2))
    elif o.cmd == "a-corriger":
        print(json.dumps(a_corriger(maint, cartes, envois), ensure_ascii=False, indent=2))
    elif o.cmd == "regles":
        for cle, r in sorted(regles().items(), key=lambda x: x[1]["jeudi"]):
            a = r.get("approbation") or {}
            etat = "validée" if a.get("empreinte") == empreinte_regle(r) else "à valider"
            print(f"{r['jeudi']}  {etat}  {cle}  {r['titre']}")
        for reseau in RESEAUX:
            print(f"due aujourd'hui sur {reseau} : {regle_due(reseau, maint, envois) or 'aucune'}")
    elif o.cmd == "approuver-regles":
        toutes = regles()
        inconnues = [i for i in o.ids if f"regle|{i}" not in toutes]
        if inconnues:
            print("règle inconnue : " + ", ".join(inconnues), file=sys.stderr)
            return 1
        for i in o.ids:
            r = toutes[f"regle|{i}"]
            r["approbation"] = {"message": o.message, "le": maint.isoformat(timespec="seconds"), "empreinte": empreinte_regle(r)}
        REGLES.write_text(json.dumps(list(toutes.values()), ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    elif o.cmd in ("brouillon", "recap"):
        type_ = getattr(o, "type", "recapitulatif")
        cles = getattr(o, "cles", [])
        inconnues = [c for c in cles if c not in (regles() if type_ == "regle" else cartes) and type_ != "retrait"]
        if inconnues:
            print("clé inconnue : " + ", ".join(inconnues), file=sys.stderr)
            return 1
        try:
            texte = "" if type_ == "retrait" else attendu(
                {"type": type_, "reseau": o.reseau, "cles": cles, "cible": getattr(o, "cible", "")},
                [cartes[c] for c in cles if c in cartes], maint, cartes, envois)
            if o.reseau == "instagram" and type_ == "annonce" and not o.image:
                fond = fond_suivant(identifiant({"reseau": o.reseau, "type": type_, "cles": cles}), envois)
                o.image, o.alt = visuel([cartes[c] for c in cles], maint, fond=fond)
            if type_ == "regle" and not o.image:
                fond = fond_suivant(identifiant({"reseau": "instagram", "type": type_, "cles": cles}), envois)
                o.image, o.alt = visuel_regle(regles()[cles[0]], maint, fond=fond)
        except (ValueError, IndexError) as x:
            print(x, file=sys.stderr)
            return 1
        p = nouvelle(o.reseau, type_, cles, texte, maint, getattr(o, "cible", ""), o.image, o.alt)
        if getattr(o, "en_reponse", False):
            p["en_reponse"] = True
        if getattr(o, "ecartee", []):
            p["ecartees"] = o.ecartee
        suspens = next((x for x in envois if x["id"] == p["id"] and x["etat"] in ("en_cours", "a_verifier")), None)
        if suspens and not o.essai:
            print(f"envoi {suspens['etat']} pour cet identifiant : le régler d'abord (RUNBOOK)", file=sys.stderr)
            return 1
        f = ecrit(p, (SOCIAL / "essais" if o.essai else SOCIAL) / nom_fichier(p))
        print(f.relative_to(RACINE))
        print(p["texte"])
        defauts = controle(p, maint, cartes, envois, relue=False)
        print("\n".join(f"  ✗ {x}" for x in defauts) or "  forme et faits : OK, reste la relecture")
    elif o.cmd == "relecture":
        f = Path(o.fichier)
        p = json.loads(f.read_text(encoding="utf-8"))
        p["relecture"] = {"verdict": o.verdict, "le": maint.isoformat(timespec="seconds"),
                          "sources": o.source, "motif": o.motif,
                          "empreinte": empreinte_texte(p)}
        ecrit(p, f)
    elif o.cmd == "approuver":
        f = Path(o.fichier)
        p = json.loads(f.read_text(encoding="utf-8"))
        p["approbation"] = {"message": o.message, "le": maint.isoformat(timespec="seconds"),
                            "empreinte": empreinte_texte(p)}
        ecrit(p, f)
    elif o.cmd == "verifier":
        lot = ([(Path(f), p) for f in o.fichiers for g, p in publications(Path(f).parent) if g == Path(f)]
               or publications() + publications(SOCIAL / "essais"))
        md, mauvais, vus = modes(), 0, 0
        for f, p in lot:
            if any(x["id"] == p.get("id") for x in envois) or not (o.fichiers or encore_bonne(p, maint)):
                continue                                  # déjà traitée par l'envoi, ou périmée
            vus += 1
            essai = f.resolve().parent.name == "essais"
            mode = "dry-run" if essai else md.get(p.get("reseau"), "approval")
            defauts = controle_sur(p, maint, cartes, envois, mode, [q for g, q in lot if g.parent == f.parent])
            if mode == "dry-run" and not essai:
                defauts.append("réseau à blanc : ce fichier se range dans admin/social/essais/")
            mauvais += bool(defauts)
            print(("✗ " if defauts else "✓ ") + f.name)
            for x in defauts:
                print("    " + x)
        print(f"{vus} publication(s) contrôlée(s), {mauvais} refusée(s)")
        return 1 if mauvais else 0
    return 0


if __name__ == "__main__":
    sys.exit(main())
