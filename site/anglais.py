#!/usr/bin/env python3
"""
Les pages anglaises du site, /en/<sentier>/.

Une traduction en retard est plus dangereuse qu'une traduction absente. Chaque texte anglais porte
donc l'empreinte du texte français qu'il traduit. Si le français a changé, ou si une date, un nombre
ou un lieu anglais ne se retrouve pas dans le français, la page n'affiche plus le texte anglais :
elle garde la gravité, la date de vérification et les liens officiels, tirés de la fiche du jour.
Rien ici ne bloque la mise en ligne des alertes françaises.

- livrables/anglais/<fiche>.md   une alerte traduite, même nom de fichier que la fiche française
- referentiel/anglais.json       les pages, leur présentation et les règles de bivouac traduites

Usage : python3 site/anglais.py      état des traductions, et l'empreinte à recopier
"""
import hashlib
import json
import re
import sys
from datetime import date
from pathlib import Path

if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).resolve().parent))
import build_site as b
import dessin as d
import mots as m

RACINE = Path(__file__).resolve().parent.parent
DOSSIER = RACINE / "livrables" / "anglais"
PAGES = RACINE / "referentiel" / "anglais.json"
SECTIONS = {"closed": "closed", "detour": "detour", "dates": "dates"}

MONTHS = ["January", "February", "March", "April", "May", "June", "July", "August", "September",
          "October", "November", "December"]
NIVEAUX = {"haute": ("red alert", "red alerts"), "moyenne": ("orange alert", "orange alerts"),
           "info": ("good to know", "good to know")}
REGLES = {"interdit": "Not allowed", "tolere": "Tolerated, with conditions", "autorise": "Allowed, with conditions",
          "variable": "Varies"}
# Le nom anglais des sites officiels cités par les fiches ; un site absent d'ici garde son adresse.
SOURCES = {"data.geo.admin.ch": "Swiss federal data on trail closures (CSV file)",
           "ffrandonnee.fr": "French Hiking Federation (in French)"}

PRUDENCE = ("A trail may have been closed this morning, or a closure may have escaped us. The official order, "
            "the park's page or the authority's map always prevails: check it before you set out.")
PRUDENCE_COURTE = ("Free, no account, no ads. Alertes-Rando.info lists closed trails and detours in Europe, each with "
                   "its source and the date we last checked it.")


# ---------------------------------------------------------------- empreintes et lecture

def _empreinte(*champs) -> str:
    return hashlib.sha256(" | ".join(re.sub(r"\s+", " ", x).strip() for x in champs).encode()).hexdigest()[:12]


def empreinte_alerte(c) -> str:
    """Ce que le marcheur lit. La date de vérification n'y est pas : elle vient de la fiche du jour."""
    return _empreinte(b.titre_de(c), c["validite"], c["portion"], c["alternative"])


def empreinte_bivouac(f) -> str:
    return _empreinte(f["regle"], f["conditions"], f["source_url"], f["statut"])


CHAMPS = ("slug", "sentier", "h1", "titre", "court", "intro", "bivouac_titre", "bivouac_note", "bivouac")
CHAMPS_REGLE = ("nom", "name", "source", "rule", "empreinte")


def charge() -> tuple:
    """(pages complètes, motifs des autres). Un fichier mal formé retire la page anglaise, jamais le site."""
    try:
        pages = json.loads(PAGES.read_text(encoding="utf-8"))["pages"]
        faux = [p for p in pages if not all(p.get(k) for k in CHAMPS)
                or not all(r.get(k) for r in p["bivouac"] for k in CHAMPS_REGLE)]
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return [], [f"fichier illisible ({type(e).__name__}), aucune page anglaise construite"]
    return [p for p in pages if p not in faux], [f"page {p.get('slug', '?')} incomplète, non construite" for p in faux]


def traduction(c) -> dict:
    """La traduction d'une fiche, ou {} si elle n'existe pas."""
    p = DOSSIER / c["_fichier"]
    if not p.exists():
        return {}
    try:
        _, tete, corps = p.read_text(encoding="utf-8").split("---\n", 2)
    except ValueError:
        return {"title": ""}
    tr = {k.strip(): v.strip() for k, _, v in (x.partition(":") for x in tete.splitlines()) if v}
    for bloc in re.split(r"^## ", corps, flags=re.M)[1:]:
        nom, _, texte = bloc.partition("\n")
        tr[SECTIONS.get(nom.strip().lower(), nom.strip())] = " ".join(texte.split())
    return tr


# ---------------------------------------------------------------- contrôle des faits

DATE_EN = re.compile(rf"\b(\d{{1,2}}) ({'|'.join(MONTHS)})(?: (\d{{4}}))?\b")
DATE_FR = re.compile(rf"\b(\d{{1,2}})(?:er)? ({'|'.join(b.MOIS)})(?: (\d{{4}}))?\b", re.I)
DATE_NUM = re.compile(r"\b(\d{1,2})/(\d{1,2})(?:/(\d{4}))?\b")
# Mots à majuscule qui ne sont pas des lieux, ou dont le nom anglais diffère du français.
CONNUS = set("""swiss switzerland italy italian france french alpine club national park european
    municipality order regional law""".split()) | {x.lower() for x in MONTHS}


def _dates(texte: str) -> tuple:
    """({(jour, mois, année ou 0)}, texte sans ses dates)."""
    vues = set()
    for motif, mois in ((DATE_EN, MONTHS), (DATE_FR, b.MOIS)):
        for x in motif.finditer(texte):
            rang = [y.lower() for y in mois].index(x[2].lower()) + 1
            vues.add((int(x[1]), rang, int(x[3] or 0)))
        texte = motif.sub(" ", texte)
    for x in DATE_NUM.finditer(texte):
        vues.add((int(x[1]), int(x[2]), int(x[3] or 0)))
    return vues, DATE_NUM.sub(" ", texte)


def _nombres(texte: str) -> set:
    plat = re.sub(r"(?<=\d)[\s\u00a0\u202f,](?=\d{3}\b)", "", texte)
    return {x.replace(",", ".") for x in re.findall(r"\d+(?:[.,]\d+)?", plat)}


def ecarts(anglais: str, francais: str, dates_dues: str = "") -> list:
    """Ce que l'anglais dit et que le français ne dit pas, et les dates dues qu'il tait."""
    de, reste_en = _dates(anglais)
    df, reste_fr = _dates(francais)
    jours = {x[:2] for x in df}
    out = [f"date {j} {MONTHS[mo - 1]} {a or ''}".strip() + " absente du français" for j, mo, a in sorted(de)
           if (j, mo) not in jours or (a and (j, mo, a) not in df and (j, mo, 0) not in df)]
    due = {x[:2] for x in _dates(dates_dues)[0]} - {x[:2] for x in de}
    out += [f"date {j} {MONTHS[mo - 1]} absente de l'anglais" for j, mo in sorted(due)]
    out += [f"nombre {x} absent du français" for x in sorted(_nombres(reste_en) - _nombres(reste_fr))]
    plie = re.sub(r"[^a-z0-9]+", " ", b.fold_txt(francais))
    for x in re.finditer(r"(?<![.:!?] )(?<!^)(?<![\w'’-])([A-ZÀ-Ý][\w'’]+)", reste_en):
        mot = re.sub(r"[^a-z0-9]+", " ", b.fold_txt(re.sub(r"['’]s$", "", x[1]))).strip()
        if mot not in CONNUS and not re.search(rf"\b{re.escape(mot)}\b", plie):
            out.append(f"nom « {x[1]} » absent du français")
    return out


def etat(c) -> tuple:
    """(traduction utilisable ou {}, motif de refus)."""
    tr = traduction(c)
    if not tr:
        return {}, "à traduire"
    manque = [k for k in ("empreinte", "title", "closed", "detour", "dates") if not tr.get(k)]
    if manque:
        return {}, "incomplète : " + ", ".join(manque)
    if tr["empreinte"] != empreinte_alerte(c):
        return {}, "le français a changé, à relire"
    anglais = " . ".join(tr[k] for k in ("title", "closed", "detour", "dates"))
    francais = " ".join((b.titre_de(c), c["validite"], c["portion"], c["alternative"], *b.sentiers_de(c)))
    pb = ecarts(anglais, francais, c["validite"])
    return ({}, "; ".join(pb)) if pb else (tr, "")


def etat_regle(r, f) -> tuple:
    if r.get("empreinte") != empreinte_bivouac(f):
        return {}, "le français a changé, à relire"
    pb = ecarts(r["rule"], " ".join((f["nom"], f["conditions"], f["source_url"])))
    return ({}, "; ".join(pb)) if pb else (r, "")


# ---------------------------------------------------------------- mise en forme

def en_date(iso: str) -> str:
    x = re.match(r"(\d{4})-(\d{2})-(\d{2})", iso or "")
    return f"{int(x[3])} {MONTHS[int(x[2]) - 1]} {x[1]}" if x else ""


def balise(iso: str) -> str:
    x = re.match(r"\d{4}-\d{2}-\d{2}", iso or "")
    return f'<time datetime="{x[0]}">{en_date(iso)}</time>' if x else ""


def typo(corps: str) -> str:
    """Apostrophe courbe, unité collée à son nombre, ® en exposant ; pas d'espace avant « : »."""
    morceaux = re.split(r"(<script\b.*?</script>|<[^>]+>)", corps, flags=re.S)
    for i in range(0, len(morceaux), 2):
        x = re.sub(r"(?<=\d) (?=(?:km|m)\b)", "\u00a0", morceaux[i])
        morceaux[i] = re.sub(r"(?<=\w)'(?=\w)", "’", x).replace("®", "<sup>®</sup>")
    return "".join(morceaux)


def url_page(p) -> str:
    return f"/en/{p['slug']}/"


def officielles(ctx, c) -> list:
    """[(nom anglais, adresse)…] des sources officielles d'une fiche, une par site."""
    import pages as g
    vus = {}
    for _, url in g.liens_sources(c):
        hote = url.split("/")[2].removeprefix("www.")
        if g.SITE_OFFICIEL.search(hote):
            vus.setdefault(hote, (SOURCES.get(hote, hote), url))
    return list(vus.values())


def liens(paires) -> str:
    return ", ".join(f'<a href="{b.html.escape(u)}" target="_blank" rel="noopener">{b.html.escape(n)}</a>'
                     for n, u in paires)


def alerte(ctx, c) -> str:
    import pages as g
    t = g.t
    tr, _ = etat(c)
    off = officielles(ctx, c)
    source = f"Source: {liens(off)}. " if off else ""
    verif = (f'<p class="ar-verif">{source}Checked on {balise(c["verif"])}. '
             f'<a href="{g.url_alerte(c)}" hreflang="fr">Full record, in French</a></p>')
    if not tr:
        return (f'<li><h3 lang="fr">{t(b.titre_de(c))}</h3><p><strong>English text not ready yet.</strong> '
                "This alert is active. Read the official source or the French record before you set out."
                f"</p>{verif}</li>")
    return (f'<li><h3>{t(tr["title"])}</h3><p>{t(tr["closed"])}</p>'
            f'<p><strong>Detour:</strong> {t(tr["detour"])}</p>'
            f'<p><strong>Dates:</strong> {t(tr["dates"])}</p>{verif}</li>')


def tuile(ctx, cards, sev) -> str:
    import pages as g
    if not cards:
        return ""
    n = len(cards)
    ile = "wight" if n > 9 else {"haute": "belleile", "moyenne": "ouessant", "info": "guernesey"}[sev]
    return (f'<section class="ar-bande {g.CHAMP[sev]}"><div class="ar-compte">{d.galet(ile, str(n))}'
            f'<h2 class="ar-titre">{NIVEAUX[sev][n > 1]}</h2></div><ul class="ar-lues">'
            + "".join(alerte(ctx, c) for c in cards) + "</ul></section>\n")


def regles(ctx, p) -> str:
    par_nom = {f["nom"]: f for f in ctx.bivouac}
    li = ""
    for r in p.get("bivouac", []):
        f = par_nom.get(r["nom"])
        if not f:
            continue
        ok, _ = etat_regle(r, f)
        lien = liens([(r["source"], f["source_url"])])
        texte = (f'{ok["rule"]}' if ok else "English text not ready yet. Read the official page before you pitch a tent.")
        _, cls = b.REGLE_META.get(f["regle"], ("", "info"))
        import pages as g
        li += (f'<li><span class="ar-niveau n-{g.classe_regle(cls)}">{REGLES.get(f["regle"], "Varies")}</span> '
               f'<strong>{g.t(r["name"])}</strong><br>{g.t(texte)} '
               f'<span class="quand">Source: {lien}. Checked on {balise(f["date_verif"])}.</span></li>')
    if not li:
        return ""
    return (f'<section><h2 class="ar-titre">{p["bivouac_titre"]}</h2><ul class="liste">{li}</ul>'
            f'<p class="ar-note">{p["bivouac_note"]}</p></section>\n')


LEGENDE = """<section><h2 class="ar-titre">How to read the colours</h2><ul class="ar-legende">
<li><span class="ar-niveau n-haute">Red alert</span> a stage is blocked or off limits</li>
<li><span class="ar-niveau n-moyenne">Orange alert</span> real trouble, but not a full stop</li>
<li><span class="ar-niveau n-info">Good to know</span> worth reading before you set out</li>
</ul></section>"""


def nombre(n: int) -> str:
    return f"{n} active alert{'s' if n != 1 else ''}"


def tete(champ: str, francais: str) -> str:
    liens_nav = "".join(f'<a href="{u}" hreflang="fr"{x}>{n}</a>' for u, n, x in (
        ("/carte/", "Map (in French)", ""), (francais, "Français", ' lang="fr"')))
    return (f'<header class="ar-tete ar-tete--en {champ}"><a class="ar-marque" href="/" hreflang="fr">Alertes-Rando.info</a>'
            f'<nav class="ar-nav" aria-label="Navigation">{liens_nav}</nav></header>')


def pied(francais: str) -> str:
    li = "".join(f'<li><a href="{u}" hreflang="fr">{n}</a></li>' for u, n in (
        (francais, "This page in French"), ("/alertes/", "All alerts, in French"),
        ("/a-propos/#contact", "Contact"), ("/a-propos/#mentions-legales", "Legal notice, in French")))
    return (f'<footer class="ar-bande ar-pied f-petrole">{d.roches()}<p class="ar-texte">{PRUDENCE_COURTE}</p>'
            f'<ul class="ar-liens">{li}</ul></footer>')


def page(ctx, p) -> str:
    import pages as g
    s = next(x for x in ctx.pages_sentiers if x["nom"] == p["sentier"])
    francais = ctx.url_sentier[s["nom"]]
    act = g.tri_sev([c for c in ctx.par_sentier[s["nom"]] if not b.est_close(c)])
    n, rouges, jour = len(act), sum(1 for c in act if g.sev_de(c) == "haute"), en_date(ctx.latest)
    if act:
        couleur = (f"{rouges} of them red" if rouges and n > 1 else "a red one" if rouges else
                   "none of them red" if n > 1 else "not a red one")
        phrase = (f"<strong>{nombre(n)} on {jour}</strong>, {couleur}. Last checked on "
                  f"{balise(g.modif(act, ctx.latest))}.")
        desc = (f"{p['court']} closures and detours on {jour}: {nombre(n)}, with the closed section, the detour, "
                "the source and the date we last checked.")
    else:
        phrase = (f"<strong>No active alert on {jour}.</strong> That does not mean every section is open: a closure "
                  "may not be published yet, or may have escaped us.")
        desc = (f"{p['court']} closures and detours on {jour}: no active alert, which is no proof that the trail is "
                "open. Where to check before you set out.")
    une = f"""<section class="ar-bande f-jaune ar-plate">{d.roches(("minorque", "guernesey", "reunion"))}
<div class="ar-plate-in"><div class="ar-intro"><h1 class="ar-titre ar-titre--h1">{g.t(p["h1"])}</h1><p class="ar-texte">{phrase}</p></div>
<div class="ar-signe">{d.galet("reunion", f"<b>{n}</b>{'alert' if n == 1 else 'alerts'}", "ar-galet--nb")}</div></div></section>"""
    corps = une + "".join(tuile(ctx, [c for c in act if g.sev_de(c) == x], x) for x in ("haute", "moyenne", "info"))
    gauche = f'<p class="ar-chapo">{g.t(p["intro"])}</p>{LEGENDE if act else ""}<p class="ar-note">{PRUDENCE}</p>'
    droite = regles(ctx, p)
    corps += g.sable(f'<div class="ar-cote-a-cote"><div class="ar-suite">{gauche}</div>{droite}</div>' if droite else gauche)
    titre = f"{p['titre']}: {nombre(n)}" if act else p["titre"]
    return g.squelette(
        ctx, chemin=url_page(p), titre=titre, description=desc, corps=corps, langue="en",
        entete=tete("f-jaune", francais), fin=pied(francais), versions={"fr": francais, "en": url_page(p)},
        graphe=[{"@type": "CollectionPage", "name": p["h1"], "url": g.SITE + url_page(p), "inLanguage": "en",
                 "isAccessibleForFree": True, "dateModified": lastmod(ctx, p)}])


def lastmod(ctx, p) -> str:
    import pages as g
    return g.modif(ctx.par_sentier[p["sentier"]], ctx.latest)


def pages_actives(ctx) -> list:
    """Une page dont le sentier n'a plus de page française n'est pas construite."""
    noms = {s["nom"] for s in ctx.pages_sentiers}
    return [p for p in charge()[0] if p["sentier"] in noms]


def controle(cards, bivouac) -> list:
    """[(quoi, motif, empreinte attendue)…] des textes anglais que les pages n'affichent pas."""
    pages, motifs = charge()
    out, noms, vues = [("referentiel/anglais.json", x, "") for x in motifs], {f["nom"]: f for f in bivouac}, set()
    for p in pages:
        for c in cards:
            if p["sentier"] in b.sentiers_de(c) and not b.est_close(c) and c["_fichier"] not in vues:
                vues.add(c["_fichier"])
                _, motif = etat(c)
                if motif:
                    out.append((c["_fichier"], motif, empreinte_alerte(c)))
        for r in p.get("bivouac", []):
            f = noms.get(r["nom"])
            motif = etat_regle(r, f)[1] if f else "règle absente de referentiel/bivouac.csv"
            if motif:
                out.append((f"{p['slug']} / bivouac / {r['nom']}", motif, empreinte_bivouac(f) if f else ""))
    return out


if __name__ == "__main__":
    reste = controle(b.load_alertes(), b.load_bivouac())
    for quoi, motif, emp in reste:
        print(f"- {quoi}\n    {motif}\n    empreinte: {emp}")
    print(f"{len(reste)} texte(s) anglais à reprendre." if reste else "Toutes les traductions sont à jour.")
    sys.exit(1 if reste else 0)
