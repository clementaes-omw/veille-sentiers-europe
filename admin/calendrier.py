"""Quand relire une alerte pour savoir si elle est levée. Le pendant, côté réouvertures, des cadences de
referentiel/zones-sources.md : là-bas une zone revient selon le risque de fermeture, ici une alerte revient selon
ce qui l'a causée. Une tempête se lève en un jour, une falaise effondrée en plusieurs mois.

La dernière recherche de levée est lue dans admin/reouvertures.csv (signal « À RELIRE »). Relire la page d'où vient la
fermeture ne compte pas : une page inchangée ne prouve pas que le sentier est fermé.
"""
import re
from datetime import date, timedelta

from admin.social import b, m

# (cause, jours entre deux recherches de levée, mots qui la trahissent). Le premier qui correspond gagne.
CAUSES = [
    ("tempête ou crue", 1, r"temp[êe]te|vents? violents?|cyclone|vigilance (?:orange|rouge)|borrasca|sturm|\bcrues?\b"),
    ("fermeture saisonnière", 30, r"fermeture (?:hivernale|saisonni[èe]re|annuelle)|hivernale|pour l'hiver|domaine skiable"),
    ("règle permanente", 90, r"p[ée]renne|permanente?\b|d[ée]finitif|trac[ée] officiel|baignade|r[èe]gles? de bivouac|[ÉEée]crins bivouac"),
    ("éboulement ou érosion", 30, r"[ée]boulement|glissement|effondre|[ée]rosion|falaise|chutes? de (?:blocs|pierres)|frana|coul[ée]e|podor"),
    ("incendie", 7, r"incendie|\bfeu\b|br[ûu]l[ée]"),
    ("travaux ou ouvrage", 14, r"travaux|passerelle|\bpont\b|chantier|coupes? de bois|refuge|ouvrage"),
]
AUTRE = ("autre cause", 30)
APRES_TEMPETE = (timedelta(days=10), ("dégâts de tempête", 14))    # passé dix jours, ce sont des arbres à dégager, pas un vent qui tombe
ROUGE = 3                      # une alerte rouge ne reste jamais plus de trois jours sans recherche de levée
LOIN = timedelta(days=45)      # au-delà, une date de fin annoncée n'empêche pas une réouverture anticipée
SIGNAL = "À RELIRE"
ANCIEN_SIGNAL = "À RECONFIRMER"    # son nom jusqu'au 02/01/2027 : ces recherches comptent aussi


def cause(c, jour: date = None) -> tuple:
    """(nom, jours). La clé, le type et le titre d'abord : le texte d'une fiche cite aussi d'autres fermetures."""
    vue = jour_de(c["detection"])
    vieille = bool(jour and vue and jour - vue > APRES_TEMPETE[0])
    for txt in (" ".join((c["cle"].replace("-", " "), c["type"], b.titre_de(c))), c["validite"] + " " + c["portion"]):
        for nom, jours, motif in CAUSES:
            if re.search(motif, txt, re.I):
                return APRES_TEMPETE[1] if vieille and jours == 1 else (nom, jours)
    return AUTRE


def jour_de(iso: str):
    x = re.match(r"(\d{4})-(\d{2})-(\d{2})", iso or "")
    return date(*map(int, x.groups())) if x else None


def dernieres_recherches(juges: list) -> dict:
    """{clé: jour de la dernière recherche de levée}"""
    out = {}
    for j in juges:
        d = jour_de(j["juge_le"]) if j["signal"] in (SIGNAL, ANCIEN_SIGNAL) else None
        if d:
            out[j["cle"]] = max(d, out.get(j["cle"], d))
    return out


def echeancier(cartes, juges: list, jour: date, suivies=()) -> list:
    """[{cle, cause, jours, derniere, prochaine, retard}], la plus en retard d'abord, les rouges avant les autres.

    Sans recherche connue, le décompte part du jour où l'alerte est entrée au registre. `suivies` : les clés dont un fichier
    officiel dit chaque jour si l'avis court encore ; elles n'ont pas besoin de recherche."""
    faites, out = dernieres_recherches(juges), []
    for c in cartes:
        if b.est_close(c) or c["cle"] in suivies:
            continue
        nom, jours = cause(c, jour)
        rouge = b.sev_class(c["sev"]) == "haute"
        if rouge:
            jours = min(jours, ROUGE)
        depuis = faites.get(c["cle"]) or jour_de(c["detection"]) or jour
        prochaine = depuis + timedelta(days=jours)
        fins = [d.date() for d in m.fins(c["validite"])]
        a_venir = [d for d in fins if d >= jour]
        if a_venir and len(fins) == len(a_venir) and min(a_venir) - jour <= LOIN and m.fin_seche(c):
            prochaine = min(a_venir)            # la date est proche et la fiche n'en laisse aucune ouverte : on attend ce jour-là
        out.append({"cle": c["cle"], "cause": nom, "jours": jours, "derniere": faites.get(c["cle"]), "prochaine": prochaine,
                    "retard": (jour - prochaine).days, "rouge": rouge})
    return sorted(out, key=lambda x: (x["retard"] < 0, not x["rouge"], -x["retard"], x["cle"]))
