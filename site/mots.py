"""
Les mots courts du site, tirés du registre : le lieu d'une alerte, sa phrase, ses dates.

Le registre est écrit en phrases complètes. Une affiche demande un nom de lieu, une date, un
nombre. Chaque fonction ici rend la forme courte quand elle est sûre, et sinon le texte
d'origine : jamais une forme inventée.
"""
import re
from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo

import build_site as b

CAUSES = re.compile(r"incendie|temp[êe]te|tornade|[ée]boulement|glissement|travaux|chutes?\b|crues?\b|"
                    r"hiver|arbres", re.I)
VERBE = re.compile(r"\b(ferm|interdit|coup[ée]|effondr|impraticable|d[ée]vi[ée]|inutilisable|interrompu)", re.I)
FERME = re.compile(r"\b(ferm[ée]|interdit|coup[ée]|effondr|[ée]boulement|interrompu|impraticable)", re.I)
ARTICLE = re.compile(r"^(?:le |la |les |l['’])")      # en minuscules : « L'Argentière » garde le sien
ETENDUE = re.compile(r" ((?:de |du |des |d['’])[^:]{2,24}? (?:à|au|aux) [^:]{2,24}?) : (.+)$")
ALIAS = {"Tour du Mont-Blanc": ("TMB",)}


def maj(s: str) -> str:
    return s[:1].upper() + s[1:]


def _nom(s: str) -> str:
    """« le Cap Fréhel » → « Cap Fréhel », « étang d'Ayes » → « Étang d'Ayes »."""
    return maj(ARTICLE.sub("", s.strip()))


def _lieu_dans(texte: str, repli: str = "") -> str:
    """Le lieu que nomme une fin de titre, ou « »."""
    m = re.search(r"\bentre (.+?) et (.+?)(?= \(|,|$)", texte)
    if m and len(m[1]) + len(m[2]) < 34:
        return f"{_nom(m[1])}, {_nom(m[2])}"
    m = re.search(r"(?:\bà|\bau|\baux|autour de|près de) ((?:château de )?[A-ZÉÈÎÔ][^(:,]*?)"
                  r"(?= \(| après| jusqu| pour| dès|,|$)", texte)
    if m:
        return _nom(m[1])
    m = re.search(r"\(([^()]*[A-ZÉ][^()]*)\)", texte)
    if m and not CAUSES.search(m[1]):
        return _nom(m[1])
    return repli


def _ouvre(titre: str, sentiers) -> str:
    """Le nom de sentier par lequel commence un titre, ou « »."""
    noms = [n for s in sentiers for n in (s, *ALIAS.get(s, ()))]
    return next((n for n in sorted(noms, key=len, reverse=True)
                 if re.match(re.escape(n) + r"(?![\w-])", titre)), "")


def etendue(titre: str, sentiers) -> bool:
    """« GR®34 de Guidel à Quiberon : … » : toute la partie entre les deux communes."""
    s = _ouvre(titre, sentiers)
    return bool(s and ETENDUE.match(titre[len(s):]))


def _coupe(titre: str, sentiers) -> tuple:
    s = _ouvre(titre, sentiers)
    if s:
        reste = titre[len(s):]
        m = ETENDUE.match(reste)
        if m:
            return maj(m[1]), m[2]
        m = re.match(r"(?: à| au| aux| en| dans les?| dans la| dans l['’]|,) ?(.+?) : (.+)$", reste)
        if m and len(m[1]) <= 34:
            return _nom(m[1]), m[2]
        for autre in sentiers:                       # « GR®3 et GR®655 coupés à… »
            reste = re.sub(rf"^ et {re.escape(autre)}(?= )", "", reste)
        reste = re.sub(r"^ : |^,? ", "", reste)
        m = re.match(r"([A-ZÉ][^:]{2,30}?) : (.+)$", reste)     # « GR®240 Sulayr : trois… »
        if m:
            return m[1], m[2]
        if reste != titre[len(s):].lstrip(" ") or VERBE.match(reste):
            lieu = _lieu_dans(reste)
            return (lieu, reste) if lieu else (maj(reste), "")
    m = re.match(r"([^:]{3,40}?) : (.+)$", titre)
    if m:
        return maj(m[1]), m[2]
    m = VERBE.search(titre)
    if m and 3 < m.start() < 42 and not s:
        return maj(titre[:m.start()].strip(" ,")), titre[m.start():]
    return titre, ""


def decoupe(titre: str, sentiers=()) -> tuple:
    """(lieu, phrase) d'un titre d'alerte, sans le nom du sentier déjà écrit au-dessus.
    « GR®34 à Plomodiern : fermé entre Ty Mark et Kervijen » → (« Plomodiern », « Fermé entre… »).
    Quand le titre ne se coupe pas proprement, (titre, « »)."""
    lieu, phrase = _coupe(titre.strip(), sentiers)
    return lieu, maj(phrase)


def sans_sentier(titre: str, sentiers=()) -> str:
    """Le titre sans le sentier qui l'ouvre : « Ault : chemin des douaniers interdit… »."""
    lieu, phrase = _coupe(titre.strip(), sentiers)
    if not phrase:
        return lieu
    if any(b.fold_txt(x.strip()) in b.fold_txt(phrase) for x in re.split(r", | et ", lieu)):
        return maj(phrase)
    return f"{lieu} : {phrase}"


# ---------------------------------------------------------------- dates

JOUR = r"(?:(?:lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche) )?"
D = r"(\d{1,2})/(\d{1,2})/(\d{4})"
H = r"(?: à (\d{1,2}) ?h ?(\d{2})?)?"
OUVERT = re.compile(r"nouvel ordre|sans date de|sans échéance|aucune échéance|aucune date|durée indéterminée|"
                    r"jusqu'à la |jusqu'à levée|jusqu'à sa levée|sans fin", re.I)


class Dates:
    """Début et fin d'une alerte, lus dans la première partie de sa validité."""

    def __init__(self, debut=None, h1="", fin=None, h2="", ouvert=False):
        self.debut, self.h1, self.fin, self.h2, self.ouvert = debut, h1, fin, h2, ouvert

    def __bool__(self):
        return bool(self.debut or self.fin or self.ouvert)


def _date(j, m, a):
    try:
        return date(int(a), int(m), int(j))
    except ValueError:
        return None


def _heure(h, mn):
    return f"{int(h)} h{' ' + mn if mn and mn != '00' else ''}" if h else ""


def lit_dates(validite: str) -> Dates:
    v = validite.replace("[CLÔTURÉ]", "").replace("’", "'").strip()
    v = re.split(r" ; ", v)[0]
    if re.search(r"\b(?:re|ré|r)?ouvert(?:e|s|es)?\b", v) or re.match(r"[^,(:]{3,40} : ", v):        # une partie rouverte, ou un seul lieu : trop fin pour une date en grand
        return Dates()
    m = re.search(rf"^(?:fermé )?du {JOUR}{D}{H} (?:au|→) {JOUR}{D}{H}", v)
    if m:
        g = m.groups()
        return Dates(_date(*g[:3]), _heure(*g[3:5]), _date(*g[5:8]), _heure(*g[8:10]))
    m = re.match(rf"{D} → {D}", v)
    if m:
        return Dates(_date(*m.groups()[:3]), "", _date(*m.groups()[3:]))
    ouvert = bool(OUVERT.search(v))
    m = (re.search(rf"\b(?:depuis le|à compter du|dès le|à partir du) {JOUR}{D}{H}", v)
         or re.match(rf"du {JOUR}{D}{H}", v))
    debut, h1 = (_date(*m.groups()[:3]), _heure(*m.groups()[3:5])) if m else (None, "")
    f = re.search(rf"\bjusqu'au {JOUR}{D}{H}", v)
    if f and not ouvert:
        return Dates(debut, h1, _date(*f.groups()[:3]), _heure(*f.groups()[3:5]))
    return Dates(debut, h1, ouvert=ouvert) if ouvert or debut else Dates()


PARIS = ZoneInfo("Europe/Paris")
DATE_FR = r"(\d{1,2})/(\d{1,2})/(\d{4})"
JOUR_SEMAINE = r"(?:(?:lundi|mardi|mercredi|jeudi|vendredi|samedi|dimanche) )?"
HEURE = r"(?: à (\d{1,2}) ?h ?(\d{2})?)?"
# « aucune levée publiée au 24/12/2026 » n'est pas une fin : il faut « jusqu'au », « → » ou « du … au … »
FIN = re.compile(rf"(?:jusqu'au|→|\bdu {JOUR_SEMAINE}\d{{1,2}}/\d{{1,2}}(?:/\d{{4}})?(?: à \d{{1,2}} ?h ?(?:\d{{2}})?)? au) {JOUR_SEMAINE}{DATE_FR}{HEURE}")
# « vendredi 01/01/2027 de 6h à 15h », « toute la journée du vendredi 01/01/2027 »
MEME_JOUR = re.compile(rf"{DATE_FR} de \d{{1,2}} ?h ?(?:\d{{2}})? à (\d{{1,2}}) ?h ?(\d{{2}})?|journée du {JOUR_SEMAINE}{DATE_FR}")
SUITE_OUVERTE = re.compile(r"nouvel ordre|sans (?:date|fin|échéance|limite)|ind[ée]termin|durable|pérenne|jusqu'en ", re.I)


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


def fin_seche(c):
    """La dernière échéance, si la fiche n'en laisse aucune ouverte. None dans le doute : le site n'écrit « fin
    dépassée » que quand plus rien, dans la validité, ne dit que l'interdiction continue."""
    dates = fins(c["validite"])
    return max(dates) if dates and not SUITE_OUVERTE.search(c["validite"]) else None


def jour(d: date, ref: date, court=False) -> str:
    """« 7 août », avec l'année dès qu'elle peut tromper."""
    mois = (b.MOIS_COURT if court else b.MOIS)[d.month - 1]
    ecart = (d - ref).days
    annee = "" if -330 < ecart < 100 else f" {d.year}"
    return f"{'1er' if d.day == 1 else d.day} {mois}{annee}"


def quand(c, ref: date, repli=True) -> str:
    """La validité en une ligne : « jusqu'au 1er janvier, 18 h »."""
    d = lit_dates(c["validite"])
    a_venir = d.debut and d.debut >= ref
    def j(x, h):
        return jour(x, ref) + (f", {h}" if h else "")
    if d.debut and d.fin:
        return f"du {j(d.debut, d.h1)} au {j(d.fin, d.h2)}" if a_venir and d.debut > ref else f"jusqu'au {j(d.fin, d.h2)}"
    if d.fin:
        return f"jusqu'au {j(d.fin, d.h2)}"
    if d.debut and d.ouvert:
        return (f"dès le {j(d.debut, d.h1)}, sans date de fin" if a_venir
                else f"depuis le {jour(d.debut, ref)}, jusqu'à nouvel ordre")
    if d.ouvert:
        return "jusqu'à nouvel ordre"
    if d.debut:
        return f"depuis le {jour(d.debut, ref)}"
    if not repli:
        return ""
    v = re.sub(r"\s*\([^()]*\)", "", c["validite"].replace("[CLÔTURÉ]", "")).strip()
    v = re.split(r" ; ", v)[0]
    v = re.sub(D, lambda m: jour(_date(*m.groups()), ref) if _date(*m.groups()) else m[0], v)
    return v if len(v) <= 90 else ""


def dates_geantes(c, ref: date) -> list:
    """[(petit mot, grand mot)…] pour la tuile d'une alerte."""
    d, out = lit_dates(c["validite"]), []
    premiere = re.split(r"(?<=[.])\s", re.sub(r"\*\*", "", c["portion"]))[0]
    m = re.search(r"\bsur (?:environ |près de |plus de )?(\d+(?:,\d+)?) (km|m)\b", premiere)
    if m and FERME.search(b.titre_de(c)):
        out.append(("fermé sur", f"{m[1]} {m[2]}"))
    if d.debut and d.fin and (d.h1 or d.h2):
        return [(f"du {jour(d.debut, ref)}", d.h1 or "0 h"), (f"au {jour(d.fin, ref)}", d.h2 or "24 h")]
    if d.debut and d.fin:
        return [("du", jour(d.debut, ref, True)), ("au", jour(d.fin, ref, True))]
    if d.debut and d.h1:
        return [(f"{'depuis' if d.debut < ref else 'dès'} le {jour(d.debut, ref)}", d.h1)] + ([("jusqu'à", "nouvel ordre")] if d.ouvert else [])
    if d.debut:
        out.append(("depuis le" if d.debut < ref else "dès le", jour(d.debut, ref, True)))
    if d.fin:
        out.append(("jusqu'au", jour(d.fin, ref, True)))
    if d.ouvert and len(out) < 2:
        out.append(("jusqu'à", "nouvel ordre"))
    return out


# ---------------------------------------------------------------- alternative

# Premiers mots qui se mettent en minuscule sans abîmer un nom propre.
COURANT = re.compile(r"(?:(?:Déviations?|Itinéraire|Variante|Nouveau|Nouvelle|Deux|Trois|Suivre|Emprunter|Passer|"
                     r"Route|Routes|Le|La|Les|Une?|Au?|À|Des|Consulter|Rester|Détour|Contournement|Prendre|"
                     r"Reporter|Boucle|Chemin|Sentier|Bivouac|Ce|Non|Pour|Sur|Restent)\b|L['’])")


def sans_alternative(c) -> bool:
    return not c["alternative"].strip() or bool(re.match(r"\W*aucun", b.fold_txt(c["alternative"])))


def alternative_titre(alt_nu: str) -> tuple:
    """(titre, suite) de la tuile « Alternative »."""
    if not alt_nu or re.match(r"aucun", b.fold_txt(alt_nu)):
        m = re.match(r"(?:Aucune alternative connue(?: à ce jour)?)\s*(?:[:.]\s*(.*))?$", alt_nu or "", re.S)
        return "Alternative : aucune connue" if m or not alt_nu else "Alternative : aucune", maj((m[1] or "") if m else alt_nu)
    if re.match(r"sans objet", b.fold_txt(alt_nu)):
        return "Alternative : sans objet", maj(re.sub(r"^sans objet\W*", "", alt_nu, flags=re.I))
    m = re.match(r"([^.;:]{12,92})[.;](?:\s+(.*))?$", alt_nu, re.S)
    if m and COURANT.match(m[1]) and not re.search(r"\b(?:env|m|km|St|Ste|art)$", m[1]):
        t = m[1].strip()
        return f"Alternative : {t[:1].lower()}{t[1:]}", maj(m[2] or "")
    return "Alternative", alt_nu
