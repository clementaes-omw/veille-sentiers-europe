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


def empreinte_repere(r) -> str:
    return _empreinte(r["texte"], r["lien"], r["url"])


def empreinte_bivouac(f) -> str:
    return _empreinte(f["regle"], f["conditions"], f["source_url"], f["statut"])


CHAMPS = ("slug", "sentier", "nom", "h1", "titre", "intro")
CHAMPS_REGLE = ("name", "source", "rule", "empreinte")
CHAMPS_REPERE = ("text", "source", "empreinte")


def charge() -> tuple:
    """({pages, regles, reperes}, motifs d'écart). Un fichier mal formé retire des textes anglais, jamais le site."""
    vide = {"pages": [], "regles": {}, "reperes": []}
    try:
        lu = json.loads(PAGES.read_text(encoding="utf-8"))
        pages, regles, reperes = lu["pages"], dict(lu.get("regles", {})), list(lu.get("reperes", []))
        bons = {"pages": [p for p in pages if all(p.get(k) for k in CHAMPS)],
                "regles": {n: r for n, r in regles.items() if all(r.get(k) for k in CHAMPS_REGLE)},
                "reperes": [r for r in reperes if all(r.get(k) for k in CHAMPS_REPERE)]}
        perdus = ([f"page {p.get('slug', '?')} incomplète, non construite" for p in pages if p not in bons["pages"]]
                  + [f"règle « {n} » incomplète" for n in regles if n not in bons["regles"]]
                  + [f"repère {r.get('empreinte', '?')} incomplet" for r in reperes if r not in bons["reperes"]])
    except (OSError, ValueError, KeyError, TypeError, AttributeError) as e:
        return vide, [f"fichier illisible ({type(e).__name__}), aucune page anglaise construite"]
    return bons, perdus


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
    corps, _, sources = corps.partition("\n## Sources\n")
    tr["sources"] = [(x[1], x[2]) for x in b.LINK_RE.finditer(sources)]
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
    municipality order regional law rome roman corsica navarre galicia castile tuscany charles""".split()) | {x.lower() for x in MONTHS}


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
    texte = re.sub(r"\b(\d{1,2}) pm\b", lambda x: str(int(x[1]) % 12 + 12), texte)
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
    out += [f"nombre {x} absent du français" for x in sorted(_nombres(reste_en) - _nombres(reste_fr) - {str(a) for _, _, a in df})]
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
    if not r:
        return {}, "à traduire"
    if r.get("empreinte") != empreinte_bivouac(f):
        return {}, "le français a changé, à relire"
    pb = ecarts(r["rule"], " ".join((f["nom"], f["conditions"], f["source_url"])))
    return ({}, "; ".join(pb)) if pb else (r, "")


def etat_repere(r, traduits) -> tuple:
    tr = next((x for x in traduits if x["empreinte"] == empreinte_repere(r)), None)
    if not tr:
        return {}, "à traduire"
    pb = ecarts(tr["text"], " ".join((r["texte"], r["lien"], r["url"])))
    return ({}, "; ".join(pb)) if pb else (tr, "")


# ---------------------------------------------------------------- mise en forme

def en_date(iso: str) -> str:
    x = re.match(r"(\d{4})-(\d{2})(?:-(\d{2}))?", iso or "")
    return f"{int(x[3])} {MONTHS[int(x[2]) - 1]} {x[1]}" if x and x[3] else f"{MONTHS[int(x[2]) - 1]} {x[1]}" if x else ""


def balise(iso: str) -> str:
    x = re.match(r"\d{4}-\d{2}(-\d{2})?", iso or "")
    return f'<time datetime="{x[0]}">{en_date(iso)}</time>' if x else ""


def typo(corps: str) -> str:
    """Apostrophe courbe, unité collée à son nombre, ® en exposant ; pas d'espace avant « : »."""
    morceaux = re.split(r"(<script\b.*?</script>|<[^>]+>)", corps, flags=re.S)
    for i in range(0, len(morceaux), 2):
        x = re.sub(r"(?<=\d) (?=(?:km|m|am|pm)\b)", "\u00a0", morceaux[i])
        morceaux[i] = re.sub(r"(?<=\w)'", "’", x).replace("®", "<sup>®</sup>")
    return "".join(morceaux)


def url_page(p) -> str:
    return f"/en/{p['slug']}/"


def officielles(ctx, c) -> list:
    """[(nom anglais, adresse)…] : les sources nommées par la traduction et encore citées par la fiche,
    sinon ses sources officielles, une par site."""
    import pages as g
    citees = {u for _, u in g.liens_sources(c)}
    nommees = [(n, u) for n, u in traduction(c).get("sources", []) if u in citees]
    if nommees:
        return nommees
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


def regle(ctx, nom, sous="") -> str:
    import pages as g
    f = next((x for x in ctx.bivouac if x["nom"] == nom), None)
    r = ctx.anglais["regles"].get(nom)
    if not f or not r:
        return ""
    ok, _ = etat_regle(r, f)
    texte = ok["rule"] if ok else "English text not ready yet. Read the official page before you pitch a tent."
    _, cls = b.REGLE_META.get(f["regle"], ("", "info"))
    return (f'<li><span class="ar-niveau n-{g.classe_regle(cls)}">{REGLES.get(f["regle"], "Varies")}</span> '
            f'<strong>{g.t(r["name"])}</strong><br>{g.t(texte)} {sous}'
            f'<span class="quand">Source: {liens([(r["source"], f["source_url"])])}. '
            f'Checked on {balise(f["date_verif"])}.</span></li>')


def regles(ctx, p) -> str:
    lignes = [x for x in (regle(ctx, n) for n in p.get("bivouac", [])) if x]
    if not lignes:
        return ""
    li, duo = "".join(lignes), " liste--duo" if len(lignes) > 3 else ""
    return (f'<section><h2 class="ar-titre">Wild camping and bivouac rules on the {t_(p["nom"])}</h2><ul class="liste{duo}">{li}</ul>'
            f'<p class="ar-note">{t_(p.get("bivouac_note") or NOTE_BIVOUAC)}</p></section>\n')


def reperes(ctx, p) -> str:
    """Ce qui reste vrai d'une alerte à l'autre : qui ferme, où c'est publié, quand se méfier."""
    li = ""
    for r in ctx.reperes.get(slug_francais(ctx, p), []):
        tr, _ = etat_repere(r, ctx.anglais["reperes"])
        if tr:
            quand = balise(r["date"]) or f"undated page, read on {balise(r['lu'])}"
            li += f'<li>{t_(tr["text"])} <span class="quand">Source: {liens([(tr["source"], r["url"])])}, {quand}.</span></li>'
    return f'<section><h2 class="ar-titre">Before you set out</h2><ul class="liste">{li}</ul></section>' if li else ""


def slug_francais(ctx, p) -> str:
    return next(s["slug"] for s in ctx.pages_sentiers if s["nom"] == p["sentier"])


def t_(texte) -> str:
    import pages as g
    return g.t(texte)


NOTE_BIVOUAC = ("A bivouac here means one night in a small tent. This list is not complete: other areas along the "
                "trail may have their own rules. Check locally before you pitch a tent.")

LEGENDE = """<section><h2 class="ar-titre">How to read the colours</h2><ul class="ar-legende">
<li><span class="ar-niveau n-haute">Red alert</span> a stage is blocked or off limits</li>
<li><span class="ar-niveau n-moyenne">Orange alert</span> a section may be closed: read the alert first</li>
<li><span class="ar-niveau n-info">Good to know</span> worth reading before you set out</li>
</ul></section>"""


def nombre(n: int) -> str:
    return f"{n} active alert{'s' if n != 1 else ''}"


NAV = (("/en/", "Trails"), ("/en/wild-camping/", "Wild camping"))


def tete(francais: str, ici: str) -> str:
    li = "".join(f'<a href="{u}"{" aria-current=" + chr(34) + "page" + chr(34) if u == ici else ""}>{n}</a>' for u, n in NAV)
    li += f'<a href="{francais}" hreflang="fr" lang="fr">Français</a>'
    return (f'<header class="ar-tete ar-tete--en f-jaune"><a class="ar-marque" href="/en/">Alertes-Rando.info</a>'
            f'<nav class="ar-nav" aria-label="Navigation">{li}</nav></header>')


def pied(francais: str) -> str:
    li = "".join(f'<li><a href="{u}">{n}</a></li>' for u, n in NAV)
    li += "".join(f'<li><a href="{u}" hreflang="fr">{n}</a></li>' for u, n in (
        (francais, "This page in French"), ("/carte/", "Map, in French"), ("/alertes/", "Alert list, in French"),
        ("/a-propos/#contact", "Contact"), ("/a-propos/#mentions-legales", "Legal notice, in French")))
    return (f'<footer class="ar-bande ar-pied f-petrole">{d.roches()}<p class="ar-texte">{PRUDENCE_COURTE}</p>'
            f'<ul class="ar-liens">{li}</ul></footer>')


def une(h1, phrase, chiffre, mot) -> str:
    return f"""<section class="ar-bande f-jaune ar-plate">{d.roches(("minorque", "guernesey", "reunion"))}
<div class="ar-plate-in"><div class="ar-intro"><h1 class="ar-titre ar-titre--h1">{t_(h1)}</h1><p class="ar-texte">{phrase}</p></div>
<div class="ar-signe">{d.galet("reunion", f"<b>{chiffre}</b>{mot}", "ar-galet--nb")}</div></div></section>"""


def deux_colonnes(gauche, droite, dessous="") -> str:
    import pages as g
    return g.sable(f'<div class="ar-cote-a-cote"><div class="ar-suite">{"".join(gauche)}</div>'
                   f'<div class="ar-suite">{"".join(droite)}</div></div>{dessous}')


def habille(ctx, *, chemin, francais, titre, description, corps, modif, pendant=True) -> str:
    """`pendant` : la page française dit la même chose, les deux se déclarent versions l'une de l'autre."""
    import pages as g
    return g.squelette(
        ctx, chemin=chemin, titre=titre, description=description, corps=corps, langue="en",
        entete=tete(francais, chemin), fin=pied(francais), versions={"fr": francais, "en": chemin} if pendant else None,
        graphe=[{"@type": "CollectionPage", "name": titre, "url": g.SITE + chemin, "inLanguage": "en",
                 "isAccessibleForFree": True, "dateModified": modif}])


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
        desc = (f"{p['nom'].replace('®', '')} closures and detours on {jour}: {nombre(n)}, with the closed section, the detour, "
                "the source and the date we last checked.")
    else:
        phrase = (f"<strong>No active alert on {jour}.</strong> That does not mean every section is open: a closure "
                  "may not be published yet, or may have escaped us.")
        desc = (f"{p['nom'].replace('®', '')} closures and detours on {jour}: no active alert, which is no proof that the trail is "
                "open. Where to check before you set out.")
    corps = une(p["h1"], phrase, n, "alert" if n == 1 else "alerts")
    corps += "".join(tuile(ctx, [c for c in act if g.sev_de(c) == x], x) for x in ("haute", "moyenne", "info"))
    chapo, bivouac, avant = f'<p class="ar-chapo">{t_(p["intro"])}</p>', regles(ctx, p), reperes(ctx, p)
    aide = [LEGENDE if act else "", f'<p class="ar-note">{PRUDENCE}</p>']
    # Les blocs se répartissent pour que les deux colonnes aient à peu près la même hauteur.
    corps += (deux_colonnes([chapo, avant], [bivouac, *aide]) if avant and bivouac and act else
              deux_colonnes([chapo, bivouac, *aide], [avant]) if avant else
              deux_colonnes([chapo], aide, bivouac) if "liste--duo" in bivouac else
              deux_colonnes([chapo, *aide], [bivouac]) if bivouac else deux_colonnes([chapo], aide))
    return habille(ctx, chemin=url_page(p), francais=francais, corps=corps, description=desc, modif=lastmod(ctx, p),
                   titre=f"{p['titre']}: {nombre(n)}" if act else p["titre"])


def page_accueil(ctx) -> str:
    import pages as g
    act = {p["slug"]: [c for c in ctx.par_sentier[p["sentier"]] if not b.est_close(c)] for p in ctx.pages_anglaises}
    n = len({c["_fichier"] for cs in act.values() for c in cs})
    lignes = "".join(f'<li><a href="{url_page(p)}"><span>{t_(p["nom"])}</span><span>{len(act[p["slug"]])}</span></a></li>'
                     for p in ctx.pages_anglaises)
    jour, k = en_date(ctx.latest), len(ctx.pages_anglaises)
    corps = une("Is your trail closed? Check before you set out",
                f"<strong>{nombre(n)} on {jour}</strong> on the {k} trails we cover in English. "
                "Choose yours: the number is its count of active alerts.", n, "alert" if n == 1 else "alerts")
    corps += (f'<section class="ar-bande f-foret ar-portion"><h2 class="ar-cache">Trails in English</h2>'
              f'<ul class="ar-comptes">{lignes}</ul></section>')
    corps += deux_colonnes(
        ['<p class="ar-chapo">Closures are published by prefectures, parks, municipalities and federations, each on its '
         "own site. We read them so that you find yours before you leave, not at the trailhead.</p>",
         '<section><h2 class="ar-titre">How it works</h2><p>Every morning, an automated system checks official sources '
         "and the local press, then cross-checks and dates what it finds. Each alert gives the closed section, a detour when "
         "one is known, the source and the date we last checked it.</p>"
         "<p>The alerts are written in French first. When one changes, its English text is withdrawn until it has been "
         "translated again, and the page sends you to the official source.</p></section>"],
        [f'<section><h2 class="ar-titre">Beyond these trails</h2><p>A trail that is not listed here may still have an '
         f'alert: the <a href="/alertes/" hreflang="fr">full list in French</a> holds {len(ctx.actives)} active alerts in '
         'Europe, and the <a href="/carte/" hreflang="fr">map</a> shows where they are.</p><p>Planning to sleep out? '
         'Read the <a href="/en/wild-camping/">wild camping rules</a> along these trails.</p></section>',
         LEGENDE, f'<p class="ar-note">{PRUDENCE}</p>'])
    return habille(ctx, chemin="/en/", francais="/", corps=corps, modif=ctx.latest,
                   titre="Trail closures and detours in Europe, in English",
                   description=(f"Tour du Mont Blanc, GR20, Camino Francés, Cinque Terre: {nombre(n)} on {jour}, with the "
                                "closed section, the detour, the source and the date. Free, no account."))


PAYS = {"FR": "France", "CH": "Switzerland", "IT": "Italy", "ES": "Spain"}


def camping_actif(ctx) -> list:
    """[(fiche de bivouac, [pages qui l'emploient])…], dans l'ordre des pages."""
    fiches, out = {f["nom"]: f for f in ctx.bivouac}, {}
    for p in ctx.pages_anglaises:
        for nom in p.get("bivouac", []):
            if nom in fiches and nom in ctx.anglais["regles"]:
                out.setdefault(nom, (fiches[nom], []))[1].append(p)
    return list(out.values())


def page_camping(ctx) -> str:
    fiches = camping_actif(ctx)
    blocs = {}
    for code, pays in PAYS.items():
        li = "".join(regle(ctx, f["nom"], ("Trails: " if len(ps) > 1 else "Trail: ") + ", ".join(
            f'<a href="{url_page(p)}">{t_(p["nom"])}</a>' for p in ps) + ". ") for f, ps in fiches if f["pays"] == code)
        if li:
            blocs[code] = f'<section><h2 class="ar-titre">{pays}</h2><ul class="liste">{li}</ul></section>'
    sans = [p["nom"] for p in ctx.pages_anglaises if not any(p in ps for _, ps in fiches)]
    suite = (" The Via Francigena also crosses Switzerland and the Aosta Valley: see their rules on this page."
             if "Via Francigena" in sans else "")
    manque = (f'<p class="ar-note">We have no confirmed rule yet for the {t_(" or the ".join(sans))}. '
              f"That does not mean camping is allowed there.{suite}</p>" if sans else "")
    note = f'<p class="ar-note">{NOTE_BIVOUAC}</p>{manque}'
    k = len(ctx.pages_anglaises)
    corps = une("Wild camping and bivouac rules on European trails",
                f"Where you may sleep out, and on what conditions, along the {k} trails we cover in English. "
                "Each rule carries its source and the date we last checked it.", len(fiches), "rules")
    # Un pays reste entier dans sa colonne : la France et l'Italie à gauche, la Suisse et l'Espagne à droite.
    corps += deux_colonnes([blocs.get(c, "") for c in ("FR", "IT")],
                           [blocs.get(c, "") for c in ("CH", "ES")] + [f"<section>{note}</section>"])
    return habille(ctx, chemin="/en/wild-camping/", francais="/bivouac/", corps=corps, modif=camping_modif(ctx), pendant=False,
                   titre="Wild camping rules: TMB, GR20, Haute Route, Camino",
                   description=("Wild camping and bivouac rules along the Tour du Mont Blanc, the GR20, the Haute Route, the "
                                "Alta Via 1 and the Camino Francés, each with its source."))


def camping_modif(ctx) -> str:
    return max([f["date_verif"] for f, _ in camping_actif(ctx)], default=ctx.latest)


def pages_du_site(ctx) -> list:
    """[(chemin, html, dernière modification)…], vide si aucune page de sentier n'existe."""
    if not ctx.pages_anglaises:
        return []
    return ([("/en/", page_accueil(ctx), ctx.latest), ("/en/wild-camping/", page_camping(ctx), camping_modif(ctx))]
            + [(url_page(p), page(ctx, p), lastmod(ctx, p)) for p in ctx.pages_anglaises])


def lastmod(ctx, p) -> str:
    import pages as g
    return g.modif(ctx.par_sentier[p["sentier"]], ctx.latest)


def pages_actives(ctx) -> list:
    """Une page dont le sentier n'a plus de page française n'est pas construite."""
    noms = {s["nom"] for s in ctx.pages_sentiers}
    return [p for p in ctx.anglais["pages"] if p["sentier"] in noms]


def controle(cards, bivouac, reperes_fr=()) -> list:
    """[(quoi, motif, empreinte attendue)…] des textes anglais que les pages n'affichent pas."""
    lu, motifs = charge()
    out, fiches = [("referentiel/anglais.json", x, "") for x in motifs], {f["nom"]: f for f in bivouac}
    sentiers = {p["sentier"] for p in lu["pages"]}
    for c in cards:
        if sentiers & set(b.sentiers_de(c)) and not b.est_close(c):
            out.append((c["_fichier"], etat(c)[1], empreinte_alerte(c)))
    for nom in dict.fromkeys(n for p in lu["pages"] for n in p.get("bivouac", [])):
        f = fiches.get(nom)
        out.append((f"bivouac / {nom}", etat_regle(lu["regles"].get(nom), f)[1] if f else "absente de bivouac.csv",
                    empreinte_bivouac(f) if f else ""))
    slugs = {s["slug"] for s in b.load_sentiers_pages() if s["nom"] in sentiers}
    for r in reperes_fr:
        if r["slug"] in slugs:
            out.append((f"repère / {r['slug']} / {r['texte'][:60]}", etat_repere(r, lu["reperes"])[1], empreinte_repere(r)))
    return [x for x in out if x[1]]


if __name__ == "__main__":
    reste = controle(b.load_alertes(), b.load_bivouac(), b.load_reperes())
    for quoi, motif, emp in reste:
        print(f"- {quoi}\n    {motif}\n    empreinte: {emp}")
    print(f"{len(reste)} texte(s) anglais à reprendre." if reste else "Toutes les traductions sont à jour.")
    sys.exit(1 if reste else 0)
