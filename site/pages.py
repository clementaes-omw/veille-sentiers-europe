"""
Gabarits du site : chaque fonction `page_*` rend une page HTML complète.

Appelé par build_site.build(), qui fournit les données dans un `Contexte`. Rien ici ne lit
le registre ni ne décide de la qualité : ce module met en forme, build_site contrôle.
"""
import hashlib
import html
import json
import re
from collections import OrderedDict
from pathlib import Path

import build_site as b

SITE = "https://www.alertes-rando.info"
NOM = "Alertes-Rando.info"
STATIQUE = Path(__file__).resolve().parent / "statique"
SEV_LABEL = {"haute": "Alerte rouge", "moyenne": "Alerte orange", "info": "Info",
             "clos": "Alerte close"}
SEV_ORDRE = {"haute": 0, "moyenne": 1, "info": 2, "clos": 3}
N_RAPPORTS_RAIL = 8
# Au-delà, un titre de résultat Google est coupé : on n'y ajoute pas le nom du site.
TITRE_MAX = 62


# ---------------------------------------------------------------- petits outils

def e(s: str) -> str:
    return html.escape(s, quote=True)


def t(s: str) -> str:
    """Texte du registre, échappé : rien de ce qui en vient ne peut injecter de balise."""
    return html.escape(s, quote=False)


def typo(corps: str) -> str:
    """Typographie française du texte affiché, balises et attributs exclus : espace insécable
    avant « : ; ? ! » et ® en exposant."""
    morceaux = re.split(r"(<script\b.*?</script>|<[^>]+>)", corps, flags=re.S)
    for i in range(0, len(morceaux), 2):
        x = re.sub(r" (?=[:;?!»](?:\s|$|[.,)]))|(?<=«) ", "\u00a0", morceaux[i])
        morceaux[i] = x.replace("®", "<sup>®</sup>")
    return "".join(morceaux)


def nombre(n: int, singulier: str, pluriel: str = "") -> str:
    return f"{n} {singulier if n < 2 else (pluriel or singulier + 's')}"


def date_longue(champ: str) -> str:
    """« 2026-12-23 » → « 23 décembre 2026 » ; « 2025-07 » → « juillet 2025 »."""
    m = re.match(r"(\d{4})-(\d{2})(?:-(\d{2}))?", (champ or "").strip())
    if not m:
        return ""
    if m.group(3):
        return b.fr_date(m.group(0))
    return f"{b.MOIS[int(m.group(2)) - 1]} {m.group(1)}"


def balise_date(champ: str) -> str:
    m = re.match(r"\d{4}-\d{2}(?:-\d{2})?", (champ or "").strip())
    return f'<time datetime="{m.group(0)}">{date_longue(champ)}</time>' if m else ""


def texte_nu(md: str) -> str:
    """Markdown → texte simple, pour les descriptions et les extraits."""
    t = b.LINK_RE.sub(lambda m: m.group(1), md)
    t = re.sub(r"\*\*|`|~~", "", t).replace("[FAIT]", "")
    t = re.sub(r"\[HYPOTHÈSE( faible)?\]", "(hypothèse)", t)
    return re.sub(r"\s+", " ", t).replace(" ,", ",").strip()


def coupe(texte: str, n: int) -> str:
    """Coupe à la fin d'une phrase si elle tombe dans la seconde moitié, sinon au mot. Un
    point suivi d'une minuscule ou d'un chiffre (« coef. 90 ») ne finit pas une phrase."""
    if len(texte) <= n:
        return texte
    fins = [m.end() for m in re.finditer(r"\w{3,}[.](?= [A-ZÀ-Ý«])|[)»][.](?= )", texte[:n + 2])]
    if fins and fins[-1] > n * 0.5:
        return texte[:fins[-1]]
    return texte[:n].rsplit(" ", 1)[0].rstrip(" ,;:(«") + "…"


def extrait(md: str, n: int) -> str:
    return b.inline(coupe(texte_nu(md), n))


def ld(objet) -> str:
    return ('<script type="application/ld+json">'
            + json.dumps(objet, ensure_ascii=False).replace("</", "<\\/") + "</script>")


def url_alerte(c) -> str:
    return f"/alertes/{b.slug_cle(c['cle'])}/"


def sev_de(c) -> str:
    return "clos" if b.est_close(c) else b.sev_class(c["sev"])


def tri_sev(cards) -> list:
    """Rouges d'abord, puis les fiches vérifiées le plus récemment."""
    recents = sorted(cards, key=lambda c: c["verif"][:10], reverse=True)
    return sorted(recents, key=lambda c: SEV_ORDRE[sev_de(c)])


# ---------------------------------------------------------------- contexte

class Contexte:
    """Tout ce que les gabarits partagent, calculé une fois."""

    def __init__(self, cards, digests, bivouac, zones, latest_iso):
        self.cards, self.digests, self.bivouac = cards, digests, bivouac
        self.zones, self.latest = zones, latest_iso
        self.actives = tri_sev([c for c in cards if not b.est_close(c)])
        self.closes = sorted((c for c in cards if b.est_close(c) and not b.est_doublon(c)),
                             key=lambda c: (b.date_cloture(c) or c["verif"][:10]), reverse=True)
        self.rouges = [c for c in self.actives if sev_de(c) == "haute"]
        self.par_cle = {c["cle"]: c for c in cards}
        self.assets, self.css = {}, ""

        par_sentier = OrderedDict()
        for c in self.actives + self.closes:
            for s in b.sentiers_de(c):
                par_sentier.setdefault(s, []).append(c)
        self.par_sentier = par_sentier
        self.pages_sentiers = [s for s in b.load_sentiers_pages() if par_sentier.get(s["nom"])]
        self.url_sentier = {s["nom"]: f"/sentiers/{s['slug']}/" for s in self.pages_sentiers}

        self.reperes = {}
        for r in b.load_reperes():
            self.reperes.setdefault(r["slug"], []).append(r)

        par_region = {}
        for c in self.actives + self.closes:
            r = b.region_de(c)
            if r:
                par_region.setdefault(r["slug"], []).append(c)
        self.par_region = par_region
        self.pages_regions = [r for r in b.load_regions() if par_region.get(r["slug"])]

    def etat_au(self) -> str:
        return b.fr_date(self.latest)


def modif(cards, defaut: str) -> str:
    """Dernière vérification d'un lot de fiches : la seule date de fraîcheur honnête
    (jamais la date de construction du site)."""
    dates = [c["verif"][:10] for c in cards if re.match(r"\d{4}-\d{2}-\d{2}", c["verif"])]
    return max(dates) if dates else defaut


def modif_sentier(ctx, s) -> str:
    """Fiches du sentier et repères : la page change aussi quand un repère est ajouté ou relu."""
    return modif(ctx.par_sentier[s["nom"]]
                 + [{"verif": r["lu"]} for r in ctx.reperes.get(s["slug"], [])], ctx.latest)


# ---------------------------------------------------------------- squelette

FLECHE_HAUT = ('<svg width="20" height="20" viewBox="0 0 20 20" fill="none" aria-hidden="true" '
               'focusable="false"><path d="M10 15V5M10 5l-5 5M10 5l5 5" stroke="currentColor" '
               'stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>')

ORGANISATION = {"@type": "Organization", "@id": f"{SITE}/#organisation", "name": NOM,
                "url": f"{SITE}/", "logo": f"{SITE}/icone-512.png"}


def navigation(actif: str, avec_bivouac: bool) -> str:
    def lien(cle, href, texte):
        etat = ' class="navlink active" aria-current="page"' if cle == actif else ' class="navlink"'
        return f'<a{etat} href="{href}">{texte}</a>'
    puce = '<span class="navgroup-sep" aria-hidden="true">•</span>'
    liens = [lien("carte", "/carte/", "Carte"), lien("liste", "/", "Liste"),
             lien("sentiers", "/sentiers/", "Par sentier")]
    if avec_bivouac:
        liens.append(lien("bivouac", "/bivouac/", "Réglementation bivouac"))
    return (f'<nav class="topnav" aria-label="Navigation"><div class="nav-in">'
            f'<div class="navgroup"><span class="navgroup-label">Alertes actives&nbsp;:</span>'
            f'{puce.join(liens)}</div>{lien("apropos", "/a-propos/", "À propos")}</div></nav>')


def fil_ariane(etapes) -> str:
    """etapes = [(nom, url)…], la dernière sans lien."""
    if not etapes:
        return ""
    li = "".join(f'<li><a href="{u}">{t(n)}</a></li>' for n, u in etapes[:-1])
    if len(etapes[-1][0]) <= 40:        # au-delà, le fil répéterait le titre juste au-dessus de lui
        li += f'<li aria-current="page">{t(etapes[-1][0])}</li>'
    return f'<nav class="fil" aria-label="Fil d\'Ariane"><ol>{li}</ol></nav>'


def fil_ld(etapes) -> dict:
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": SITE + u}
        for i, (n, u) in enumerate(etapes, 1)]}


def squelette(ctx, *, chemin, titre, description, corps, actif="", etapes=None, graphe=None,
              noindex=False, og_type="website", scripts=(), tete="", recherche="/", mast=""):
    """Assemble une page. `chemin` = URL canonique relative à la racine, « / » compris."""
    complet = titre if len(titre) > TITRE_MAX - 16 else f"{titre} | Alertes-Rando"
    canon = SITE + chemin
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ""
    noeuds = list(graphe or [])
    if etapes:
        noeuds.append(fil_ld(etapes))
    donnees = ld({"@context": "https://schema.org", "@graph": noeuds}) if noeuds else ""
    analytics = (f'<script defer src="https://cloud.umami.is/script.js" '
                 f'data-website-id="{b.UMAMI_WEBSITE_ID}"></script>' if b.UMAMI_WEBSITE_ID else "")
    rapports = "".join(
        f'<a class="navlink" href="/rapports/{iso}/">{b.fr_date(iso, court=True)}'
        f'<span class="yr">{iso[:4]}</span></a>' for iso, _ in ctx.digests[:N_RAPPORTS_RAIL])
    js = "".join(f'<script defer src="{ctx.assets[s]}"></script>' for s in ("site.js", *scripts))
    corps = typo(corps)
    entete = typo(mast) or (f'<header class="mast compact"><p class="marque"><a href="/">{NOM}</a></p>'
                      f'</header>')
    libelle = ("Rechercher une règle de bivouac" if recherche == "#" else
               "Rechercher les alertes par sentier ou par commune")
    invite = "Rechercher un parc…" if recherche == "#" else "Rechercher un sentier…"
    return f"""<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(complet)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canon}">
{robots}<meta name="theme-color" content="#20261f" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#1a1e1a" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{NOM}">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="fr_FR">
<meta property="og:image" content="{SITE}/partage.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="Alertes-Rando.info : sentiers fermés et déviations en Europe">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/icone-180.png">
<link rel="preload" href="/fonts/Roboto-var.woff2" as="font" type="font/woff2" crossorigin>
{tete}<style>{ctx.css}</style>
{analytics}
{donnees}
</head>
<body>
<a class="skip" href="#main">Aller au contenu</a>
{navigation(actif, bool(ctx.bivouac))}
<div class="wrap">
{entete}
<div class="layout">
<div class="rail">
  <form class="search" role="search" action="/" method="get" data-cible="{recherche}">
    <input type="search" id="q" name="q" placeholder="{invite}" aria-label="{libelle}">
  </form>
  <nav class="rail-nav" aria-label="Rapports quotidiens">
  <p class="rail-label">Rapports quotidiens</p>
  {rapports}
  <a class="navlink tous" href="/rapports/">Tous les rapports</a>
  </nav>
</div>
<main id="main" tabindex="-1">
{typo(fil_ariane(etapes))}
{corps}
</main>
</div>
<footer>
  <span>État au {ctx.etat_au()}</span><span aria-hidden="true">·</span>
  <span>Gratuit, sans compte ni publicité</span><span aria-hidden="true">·</span>
  <a href="/comment-savoir-si-un-sentier-est-ferme/">Savoir si un sentier est fermé</a><span aria-hidden="true">·</span>
  <a href="/alertes/">Toutes les alertes</a><span aria-hidden="true">·</span>
  <a href="/a-propos/#contact">Contact</a>
</footer>
</div>
<button type="button" id="totop" class="to-top" aria-label="Remonter en haut de la page">{FLECHE_HAUT}</button>
{js}
</body>
</html>
"""


# ---------------------------------------------------------------- morceaux partagés

LEGENDE = """<p class="legende">
  <span class="l-haute"><b>Alerte rouge</b> étape bloquée ou interdiction</span>
  <span class="l-moyenne"><b>Orange</b> impact réel, sans blocage</span>
  <span class="l-info"><b>Info</b> bon à savoir avant de partir</span>
</p>"""

PRUDENCE = ("Une fermeture peut avoir été décidée ce matin, ou nous avoir échappé. "
            "L'arrêté, la page du parc ou la carte de la préfecture font foi : "
            "vérifiez-les avant de partir.")


def badges(ctx, c, liens=False) -> str:
    out = []
    for s in b.itin_badges(c):
        u = ctx.url_sentier.get(s) if liens else None
        out.append(f'<a class="badge itin" href="{u}">{t(s)}</a>' if u
                   else f'<span class="badge itin">{t(s)}</span>')
    sev = sev_de(c)
    out.append(f'<span class="badge sev-{sev}">{SEV_LABEL[sev]}</span>')
    if c["cle"] in b.cles_du_jour() and sev != "clos":
        out.append('<span class="chip changed">changé</span>')
    out.append(f'<span class="type">{b.inline(c["type"])}</span>')
    return "\n".join(out)


def est_compostelle(c) -> bool:
    return any(s.startswith("Camino") or s in ("GR®65", "GR®653", "GR®655", "GR®654", "GR®78")
               for s in b.sentiers_de(c))


def carte_alerte(ctx, c, niveau=3) -> str:
    """Carte résumée d'une alerte. Ordre fixé le 17/07/2026 : sentiers, portion, alternative,
    détails, dates. Le texte complet et toutes les sources sont sur la page de l'alerte."""
    r = b.region_de(c)
    portion = texte_nu(c["portion"] or c["zone"])
    affiche = coupe(portion, 250)
    # Ce que la carte n'affiche pas reste trouvable par la recherche (une commune citée
    # en fin de portion, la région, le tracé complet).
    cache = b.fold_txt(" ".join([texte_nu(c["itin"]), r["nom"] if r else "",
                                 "Compostelle" if est_compostelle(c) else "",
                                 portion[len(affiche) - 1:] if affiche != portion else ""]))
    cat = b.categorize(c)
    alt = c["alternative"] or "Aucune alternative connue à ce jour."
    return f"""<article class="card {sev_de(c)}" data-cat="{cat['slug'] if cat else ''}" data-r="{e(cache)}">
<div class="card-top">{badges(ctx, c)}</div>
<h{niveau} class="titre"><a href="{url_alerte(c)}">{t(b.titre_de(c))}</a></h{niveau}>
<p class="portion">{b.inline(affiche)}</p>
<p class="alt"><span class="alt-label">Alternative</span> {extrait(alt, 170)}</p>
<p class="meta dates">Vérifiée le {balise_date(c['verif'])}<span class="sep">·</span><a href="{url_alerte(c)}">Détails et sources</a></p>
</article>"""


def ligne_alerte(c, avec_date=True) -> str:
    sev = sev_de(c)
    if sev == "clos":
        d = b.date_cloture(c)
        quand = f"close le {date_longue(d)}" if d else "close"
    else:
        quand = f"vérifiée le {date_longue(c['verif'])}"
    fin = f'<span class="quand">{quand}</span>' if avec_date else ""
    pastille = "" if sev == "clos" else f'<span class="badge sev-{sev}">{SEV_LABEL[sev]}</span> '
    return (f'<li>{pastille}<a href="{url_alerte(c)}">{t(b.titre_de(c))}</a> {fin}</li>')


def liste_alertes(cards) -> str:
    return '<ul class="liste">' + "\n".join(ligne_alerte(c) for c in cards) + "</ul>"


def compte_actives(cards) -> int:
    return sum(1 for c in cards if not b.est_close(c))


def puces(elements, classe="puces") -> str:
    """elements = [(nom, url, nombre)…]"""
    li = "".join(f'<li><a href="{u}"><span>{t(n)}</span>'
                 + (f' <b>{k}</b>' if k else "") + "</a></li>" for n, u, k in elements)
    return f'<ul class="{classe}">{li}</ul>'


def puces_sentiers(ctx) -> str:
    return puces([(s["nom"], ctx.url_sentier[s["nom"]], compte_actives(ctx.par_sentier[s["nom"]]))
                  for s in ctx.pages_sentiers])


def puces_regions(ctx, regions=None) -> str:
    return puces([(r["nom"], f"/regions/{r['slug']}/", compte_actives(ctx.par_region[r["slug"]]))
                  for r in (regions or ctx.pages_regions)])


# Une parenthèse écrite pour la veille (« page de nouveau accessible ce run ») n'a pas sa
# place dans le titre d'un lien.
NOTE_DE_VEILLE = re.compile(r"\s*\([^()]*\b(?:ce|dernier|prochain) run\b[^()]*\)")


def liens_sources(c) -> list:
    """[(titre, url)…] des sources d'une fiche."""
    return [(NOTE_DE_VEILLE.sub("", m.group(1)).strip(), m.group(2).strip())
            for m in b.LINK_RE.finditer(c["source"])
            if m.group(2).strip().startswith("http")]


# Sites de ceux qui décident d'une fermeture ou gèrent le sentier : préfectures, communes,
# parcs, ONF, fédérations, clubs alpins, agences publiques. La presse n'y est pas : elle
# raconte une fermeture passée, elle ne dit pas l'état du jour.
SITE_OFFICIEL = re.compile(
    r"\.gouv\.fr$|\.gov\.|^gov\.|\.admin\.ch$|parcnational|^pnr\.|onf\.fr$|ffrandonnee|^cdrp|ffcam\.fr$|"
    r"^mairie-|^ville-|^comune\.|^parc|parks?\.it$|parco|nationalpark|saechsische-schweiz|"
    r"southwestcoastpath|club-vosgien|juntadeandalucia|gobiernodecanarias|navarra\.es$|pzs\.si$|"
    r"^tanap|safetravel|^caisag|baronnies-provencales|bordesuchentein|^auzat|villelongue|rnnmassane|"
    r"^cc-acvi|comcom-|hautes-alpes\.fr$|dfci-aquitaine|landratsamt|oppenau|sainte-croix\.ch|"
    r"grandsitesaintevictoire|clarafond|pays-du-vuache|conselldemallorca|padjelanta|aixenprovence|"
    r"cg13\.eway|comunidad\.madrid|granadilladeabona\.org|cairngorms\.co\.uk|levaudoue|bouzigues\.fr")


def bloc_sources(cards, n=6, intitule="Où vérifier avant de partir") -> str:
    """Pages officielles déjà citées par ces alertes, une par site : le lecteur y vérifie
    l'état du jour. Tiré du registre, donc à jour sans entretien."""
    vus = OrderedDict()
    for c in cards:
        for titre, url in liens_sources(c):
            hote = url.split("/")[2].removeprefix("www.")
            if SITE_OFFICIEL.search(hote):
                vus.setdefault(hote, (titre, url))
    if not vus:
        return ""
    li = "".join(f'<li><a href="{e(url)}" target="_blank" rel="noopener">{t(texte_nu(titre))}</a> '
                 f'<span class="quand">{e(hote)}</span></li>'
                 for hote, (titre, url) in list(vus.items())[:n])
    return (f'<section><h2 class="bloc">{intitule}</h2>'
            '<p class="note">Sites officiels et fédérations consultés pour ces alertes.</p>'
            f'<ul class="liste">{li}</ul></section>')


RUBRIQUES = OrderedDict([("qui", "Qui décide et qui balise"), ("ou", "Où lire l'état du jour"),
                         ("quand", "Périodes et passages à surveiller")])


def bloc_reperes(reperes) -> str:
    """Repères durables d'un sentier : qui ferme, où c'est publié, quand se méfier. Chaque fait
    porte sa source et la date de cette source, ou le jour où nous l'avons lue."""
    if not reperes:
        return ""
    corps = ""
    for cle, titre in RUBRIQUES.items():
        li = ""
        for r in (x for x in reperes if x["rubrique"] == cle):
            lien = ""
            if r["lien"]:
                libelle, _, url = r["lien"].partition("|")
                lien = f" {lien_ext(url, libelle)}."
            quand = (balise_date(r["date"]) if r["date"]
                     else f"page sans date, lue le {balise_date(r['lu'])}")
            li += (f'<li>{t(r["texte"])}{lien} <span class="quand">Source : '
                   f'{lien_ext(r["url"], r["source"])}, {quand}</span></li>')
        if li:
            corps += f'<h3 class="bloc">{titre}</h3><ul class="liste">{li}</ul>'
    return f'<section class="reperes"><h2 class="bloc">Avant de partir</h2>{corps}</section>\n'


def liste_sources(champ: str) -> list:
    """Découpe « [a](u) ; [b](u) » en sources, sans couper sur un « ; » placé à l'intérieur
    d'un titre ou d'une parenthèse."""
    parts, debut, fond = [], 0, 0
    for i, ch in enumerate(champ):
        if ch in "[(":
            fond += 1
        elif ch in "])":
            fond = max(0, fond - 1)
        elif ch == ";" and not fond:
            parts.append(champ[debut:i])
            debut = i + 1
    parts.append(champ[debut:])
    return [p.strip() for p in parts if p.strip()]


def lignes_bivouac(fiches) -> str:
    out = []
    for f in fiches:
        label, cls = b.REGLE_META.get(f["regle"], (f["regle"], "info"))
        out.append(f'<li><span class="badge sev-{classe_regle(cls)}">{label}</span> '
                   f'<a href="/bivouac/#{f["ancre"]}">{t(f["nom"])}</a></li>')
    return f'<ul class="liste">{"".join(out)}</ul>'


# ---------------------------------------------------------------- pages

def page_accueil(ctx) -> str:
    n, nr = len(ctx.actives), len(ctx.rouges)
    compte = {}
    for c in ctx.actives:
        cat = b.categorize(c)
        if cat:
            compte[cat["slug"]] = compte.get(cat["slug"], 0) + 1
    filtres = (f'<button type="button" class="cat" data-cat="" aria-pressed="true">Toutes '
               f'<span>{n}</span></button>')
    filtres += "".join(
        f'<button type="button" class="cat" data-cat="{cat["slug"]}" aria-pressed="false">'
        f'{e(cat["label"])} <span>{compte[cat["slug"]]}</span></button>'
        for cat in b.CATEGORIES if compte.get(cat["slug"]))
    rouges = "\n".join(carte_alerte(ctx, c) for c in ctx.rouges)
    autres = "\n".join(carte_alerte(ctx, c) for c in ctx.actives if c not in ctx.rouges)
    bloc_rouge = (f'<section class="groupe"><h2 class="bloc">Alertes rouges : étapes bloquées et '
                  f'interdictions</h2><div class="cards">{rouges}</div></section>' if nr else "")
    mast = f"""<header class="mast">
  <div>
    <p class="marque"><a href="/">{NOM}</a></p>
    <p class="tagline">Fermetures, déviations et réglementations sur les GR®, les chemins de Compostelle et les grands itinéraires d'Europe. Veille quotidienne : chaque alerte est datée, localisée et sourcée.</p>
  </div>
  <div class="mast-stats">
    <div class="stat warn"><b>{nr}</b><span>{'alertes rouges' if nr > 1 else 'alerte rouge'}</span></div>
    <div class="stat"><b>{n}</b><span>alertes actives</span></div>
  </div>
</header>"""
    corps = f"""<h1 class="page">Alertes rando : sentiers fermés et déviations au {ctx.etat_au()}</h1>
<p class="chapo">{nombre(n, 'alerte active', 'alertes actives')}, dont {nombre(nr, 'rouge')}. Pour chacune : la portion fermée, l'alternative publiée, la date de vérification et la source. Gratuit, sans compte ni publicité.</p>
<div class="cats" role="group" aria-label="Filtrer par catégorie">{filtres}</div>
{LEGENDE}
<p id="live" class="sr-only" role="status" aria-live="polite"></p>
<div id="noresult" class="noresult" hidden><p>Aucune alerte active ne correspond à cette recherche. Cela ne garantit pas que le sentier est ouvert.</p><p id="suggestions"></p></div>
{bloc_rouge}
<section class="groupe"><h2 class="bloc">Alertes orange et informations</h2><div class="cards">{autres}</div></section>
<section id="par-sentier"><h2 class="bloc">État des sentiers, itinéraire par itinéraire</h2>
<p class="note">Le chiffre est le nombre d'alertes actives. Chaque page garde aussi les alertes closes. <a href="/sentiers/">Tous les sentiers suivis</a>.</p>
{puces_sentiers(ctx)}</section>
<section id="par-region"><h2 class="bloc">Sentiers fermés par région et par pays</h2>
{puces_regions(ctx)}</section>
<section><h2 class="bloc">D'où viennent les alertes</h2>
<p>Une veille automatisée lit chaque jour les arrêtés des préfectures et des mairies, les pages des parcs, de l'ONF et des comités de la FFRandonnée, et la presse locale. Elle date ce qu'elle trouve et garde le lien vers la source. <a href="/a-propos/">Comment le site fonctionne</a>, <a href="/comment-savoir-si-un-sentier-est-ferme/">comment vérifier soi-même qu'un sentier est ouvert</a>.</p></section>
<section><h2 class="bloc">Bivouac et anciennes alertes</h2>
<p><a href="/bivouac/">Les règles de bivouac de {len(ctx.bivouac)} parcs, réserves et pays</a> sont réunies sur une page. Les alertes closes restent consultables dans <a href="/alertes/">la liste complète</a>, et <a href="/rapports/">les rapports quotidiens</a> gardent ce qui a changé jour par jour.</p></section>"""
    graphe = [
        {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": NOM,
         "alternateName": ["Alertes Rando", "alertes-rando.info"], "inLanguage": "fr",
         "description": "Sentiers fermés, déviations et règles de bivouac sur les grands "
                        "itinéraires de randonnée d'Europe.",
         "publisher": {"@id": f"{SITE}/#organisation"}},
        ORGANISATION,
        {"@type": "CollectionPage", "@id": f"{SITE}/#page", "url": f"{SITE}/",
         "name": "Alertes rando : sentiers fermés et déviations", "inLanguage": "fr",
         "isPartOf": {"@id": f"{SITE}/#site"}, "dateModified": ctx.latest,
         "isAccessibleForFree": True}]
    return squelette(
        ctx, chemin="/", titre="Alertes rando : sentiers fermés et déviations (GR®, Europe)",
        description=(f"{n} alertes actives au {ctx.etat_au()} : sentiers fermés, déviations et "
                     f"interdictions sur les GR®, Compostelle et les grands sentiers d'Europe. "
                     f"Gratuit."),
        corps=corps, actif="liste", graphe=graphe, mast=mast,
        tete=f'<script>{REDIRECTIONS}</script>\n')


# Les vues de l'ancien site vivaient derrière un fragment : ces liens circulent encore.
REDIRECTIONS = ("(function(){var h=location.hash.slice(1),m;if(!h)return;"
                "var v={carte:'/carte/',bivouac:'/bivouac/',apropos:'/a-propos/',"
                "contact:'/a-propos/#contact'}[h];"
                "if(!v&&(m=h.match(/^rapport-(\\d{4}-\\d{2}-\\d{2})$/)))v='/rapports/'+m[1]+'/';"
                "if(!v&&(m=h.match(/^a-([a-z0-9-]+)$/)))v='/alertes/'+m[1]+'/';"
                "if(v)location.replace(v)})();")


def page_alerte(ctx, c) -> str:
    close, sev, titre = b.est_close(c), sev_de(c), b.titre_de(c)
    region, sentiers = b.region_de(c), b.sentiers_de(c)
    if close:
        d = b.date_cloture(c)
        quand = f"Alerte close le {balise_date(d)}." if d else "Alerte close."
        etat = (f"<strong>{quand}</strong> Cette fiche reste en ligne pour l'historique. Elle ne "
                f"dit pas l'état du sentier aujourd'hui.")
    else:
        etat = (f"<strong>{SEV_LABEL[sev]} active.</strong> Dernière vérification le "
                f"{balise_date(c['verif'])}.")
    dates = []
    if c["validite"]:
        v = c["validite"].replace("[CLÔTURÉ]", "").strip()
        dates.append(("Validité", b.inline(v[:1].upper() + v[1:])))
    if balise_date(c["detection"]):
        dates.append(("Détectée le", balise_date(c["detection"])))
    if balise_date(c["verif"]):
        dates.append(("Vérifiée le", balise_date(c["verif"])))
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in dates)

    li = [f"<li>{b.inline(p)}</li>" for p in liste_sources(NOTE_DE_VEILLE.sub("", c["source"]))]
    sources = f'<ul class="sources">{"".join(li[:6])}</ul>'
    if len(li) > 6:
        sources += (f'<details><summary>{nombre(len(li) - 6, "autre source", "autres sources")}'
                    f'</summary><ul class="sources">{"".join(li[6:])}</ul></details>')

    voisines, vues = [], {c["cle"]}
    for s in sentiers:
        for x in ctx.par_sentier.get(s, []):
            if x["cle"] not in vues and not b.est_close(x):
                vues.add(x["cle"]); voisines.append(x)
    lieu = sentiers[0] if voisines else ""
    if not voisines and region:
        voisines = [x for x in ctx.par_region.get(region["slug"], [])
                    if x["cle"] not in vues and not b.est_close(x)]
        lieu = region["nom"]
    bloc = ""
    if voisines:
        bloc = (f'<section><h2 class="bloc">Autres alertes actives : {t(lieu)}</h2>'
                f'{liste_alertes(voisines[:6])}</section>')
    suites = [f'<a href="{ctx.url_sentier[s]}">État du sentier : {t(s)}</a>'
              for s in sentiers if s in ctx.url_sentier]
    if region:
        suites.append(f'<a href="/regions/{region["slug"]}/">Sentiers fermés {region["lieu"]}</a>')
    suites.append('<a href="/a-propos/#contact">Signaler une erreur ou une réouverture</a>')

    corps = f"""<article class="fiche {sev}">
<div class="card-top">{badges(ctx, c, liens=True)}</div>
<h1 class="page">{t(titre)}</h1>
<p class="etat {sev}">{etat}</p>
<h2 class="bloc">Portion concernée</h2>
{b.md_to_html(c["portion"] or c["zone"])}
<h2 class="bloc">Alternative</h2>
<div class="alt">{b.md_to_html(c["alternative"] or "Aucune alternative connue à ce jour.")}</div>
<details><summary>Détails et suivi daté</summary><div class="suivi">{b.md_to_html(c["zone"])}</div></details>
<dl class="dates">{dl}</dl>
<h2 class="bloc">Sources</h2>
{sources}
<p class="disclaimer">{PRUDENCE}</p>
</article>
{bloc}
<nav class="suites" aria-label="Pages liées"><ul>{"".join(f"<li>{s}</li>" for s in suites)}</ul></nav>"""
    etapes = [("Alertes", "/")]
    page = next((s for s in ctx.pages_sentiers if s["nom"] in sentiers), None)
    if page:
        etapes.append((page["nom"], f"/sentiers/{page['slug']}/"))
    elif region:
        etapes.append((region["nom"], f"/regions/{region['slug']}/"))
    etapes.append((titre, url_alerte(c)))
    verif = f"Vérifiée le {date_longue(c['verif'])}." if date_longue(c["verif"]) else ""
    tete = "Alerte close. " if close else ""
    resume = coupe(texte_nu(c["portion"]), 155 - len(verif) - len(tete) - 1)
    article = {"@type": "Article", "headline": titre, "inLanguage": "fr",
               "url": SITE + url_alerte(c), "mainEntityOfPage": SITE + url_alerte(c),
               "image": f"{SITE}/partage.png", "isAccessibleForFree": True,
               "author": ORGANISATION, "publisher": {"@id": f"{SITE}/#organisation"}}
    for champ, cle in (("datePublished", "detection"), ("dateModified", "verif")):
        m = re.match(r"\d{4}-\d{2}(-\d{2})?", c[cle])
        if m:
            article[champ] = m.group(0)
    if region:
        article["contentLocation"] = {"@type": "Place", "name": region["nom"]}
    return squelette(ctx, chemin=url_alerte(c),
                     titre=f"Alerte close | {titre}" if close else titre,
                     description=f"{tete}{resume} {verif}".strip(), corps=corps, actif="",
                     etapes=etapes, graphe=[article], og_type="article",
                     noindex=b.est_doublon(c))


def etat_chiffre(ctx, cards, sujet: str) -> str:
    act = [c for c in cards if not b.est_close(c)]
    if not act:
        return (f"<strong>{sujet} : aucune alerte active au {ctx.etat_au()}.</strong> Cela ne "
                f"garantit pas que tout est ouvert : une fermeture peut ne pas être publiée ou "
                f"nous avoir échappé.")
    r = sum(1 for c in act if sev_de(c) == "haute")
    rouge = f"dont {nombre(r, 'rouge')}" if r else "aucune n'est rouge"
    return (f"<strong>{sujet} : {nombre(len(act), 'alerte active', 'alertes actives')} au "
            f"{ctx.etat_au()}</strong>, {rouge}. Dernière fiche vérifiée le "
            f"{balise_date(modif(act, ctx.latest))}.")


def corps_dossier(ctx, h1, etat, texte, cards, bivouac, liens, reperes=()) -> str:
    """Corps commun d'une page de sentier ou de région."""
    act = tri_sev([c for c in cards if not b.est_close(c)])
    clo = [c for c in cards if b.est_close(c)]
    corps = (f'<h1 class="page">{t(h1)}</h1>\n<p class="chapo">{etat}</p>\n'
             f'<p>{texte}</p>\n')
    if act:
        corps += ('<section><h2 class="bloc">Alertes actives</h2><div class="cards">'
                  + "\n".join(carte_alerte(ctx, c) for c in act) + "</div></section>\n")
    corps += bloc_reperes(reperes)
    if clo:
        corps += ('<section><h2 class="bloc">Alertes closes</h2><p class="note">Gardées pour '
                  "l'historique. Une alerte close ne prouve pas que le sentier est ouvert "
                  f"aujourd'hui.</p>{liste_alertes(clo)}</section>\n")
    corps += (bloc_sources(act + clo, intitule="Sites officiels cités par ces alertes") if reperes
              else bloc_sources(act + clo))
    if bivouac:
        corps += ('<section><h2 class="bloc">Bivouac : la règle</h2>'
                  f"{lignes_bivouac(bivouac)}</section>\n")
    return corps + liens + f'<p class="disclaimer">{PRUDENCE}</p>'


def titre_dossier(base: str, n: int) -> str:
    """Titre avec le nombre d'alertes s'il tient dans un résultat Google."""
    if n:
        long = f"{base} ({nombre(n, 'alerte')})"
        if len(long) <= TITRE_MAX:
            return long
    return base


def resume_dossier(ctx, sujet: str, n: int, total: int) -> str:
    """Description d'une page de sentier ou de région."""
    if n:
        return (f"{sujet} : {nombre(n, 'alerte active', 'alertes actives')} au {ctx.etat_au()}. "
                f"Portion fermée, alternative, date de vérification et source pour chacune.")
    return (f"{sujet} : aucune alerte active au {ctx.etat_au()}. "
            f"{nombre(total, 'alerte passée', 'alertes passées')}, et où vérifier l'état du jour "
            f"avant de partir.")


def page_sentier(ctx, s) -> str:
    cards = ctx.par_sentier[s["nom"]]
    n = compte_actives(cards)
    libelles = {b.fold_txt(x) for x in s["bivouac"].split("|") if x}
    biv = [f for f in ctx.bivouac
           if libelles & {b.fold_txt(x.strip()) for x in f["sentiers_bruts"].split(",")}]
    regions = [r for r in ctx.pages_regions if any(c in ctx.par_region[r["slug"]] for c in cards)]
    liens = ""
    if regions:
        liens = ('<section><h2 class="bloc">Par région traversée</h2>'
                 f"{puces_regions(ctx, regions)}</section>\n")
    chemin = f"/sentiers/{s['slug']}/"
    corps = corps_dossier(ctx, f"{s['titre']} : sentiers fermés et déviations",
                          etat_chiffre(ctx, cards, s["nom"]), t(s["descriptif"]), cards, biv,
                          liens, ctx.reperes.get(s["slug"], []))
    return squelette(
        ctx, chemin=chemin, titre=titre_dossier(f"{s['nom']} : sentiers fermés et déviations", n),
        description=resume_dossier(ctx, s["nom"], n, len(cards)),
        corps=corps, actif="sentiers",
        etapes=[("Alertes", "/"), ("Sentiers", "/sentiers/"), (s["nom"], chemin)],
        graphe=[{"@type": "CollectionPage", "name": f"{s['titre']} : sentiers fermés et déviations",
                 "url": SITE + chemin, "inLanguage": "fr", "isAccessibleForFree": True,
                 "dateModified": modif_sentier(ctx, s)}])


def page_region(ctx, r) -> str:
    cards = ctx.par_region[r["slug"]]
    n = compte_actives(cards)
    biv = [f for f in ctx.bivouac if (b.region_du_code(f["zone"]) or {}).get("slug") == r["slug"]]
    noms = []
    for c in cards:
        for s in b.sentiers_de(c):
            if s in ctx.url_sentier and s not in noms:
                noms.append(s)
    liens = ""
    if noms:
        liens = ('<section><h2 class="bloc">Itinéraires suivis</h2>'
                 + puces([(s, ctx.url_sentier[s], compte_actives(ctx.par_sentier[s]))
                          for s in noms]) + "</section>\n")
    chemin = f"/regions/{r['slug']}/"
    h1 = f"Sentiers fermés et déviations {r['lieu']}"
    corps = corps_dossier(ctx, h1, etat_chiffre(ctx, cards, r["nom"]),
                          "Fermetures, déviations et règles d'accès relevées sur les itinéraires "
                          "suivis, avec la date de vérification et la source de chaque alerte.",
                          cards, biv, liens)
    return squelette(
        ctx, chemin=chemin, titre=titre_dossier(f"Sentiers fermés {r['lieu']}", n),
        description=resume_dossier(ctx, f"Sentiers fermés {r['lieu']}", n, len(cards)),
        corps=corps, actif="",
        etapes=[("Alertes", "/"), ("Régions", "/regions/"), (r["nom"], chemin)],
        graphe=[{"@type": "CollectionPage", "name": h1, "url": SITE + chemin, "inLanguage": "fr",
                 "isAccessibleForFree": True, "dateModified": modif(cards, ctx.latest)}])


def page_index_sentiers(ctx) -> str:
    autres = [(s, cs) for s, cs in ctx.par_sentier.items() if s not in ctx.url_sentier]
    autres.sort(key=lambda x: b.fold_txt(x[0]))
    li = "".join(
        f'<li><strong>{t(s)}</strong> : '
        + ", ".join(f'<a href="{url_alerte(c)}">{t(b.titre_de(c))}</a>'
                    + (" (close)" if b.est_close(c) else "") for c in cs) + "</li>"
        for s, cs in autres)
    corps = f"""<h1 class="page">État des sentiers : GR®, Compostelle et grands itinéraires</h1>
<p class="chapo">Choisissez un itinéraire pour voir ses portions fermées, ses déviations et les alertes passées. Le chiffre est le nombre d'alertes actives au {ctx.etat_au()}.</p>
{puces_sentiers(ctx)}
<p class="note">Un itinéraire absent de cette page n'a pas d'alerte au registre. Cela ne garantit pas qu'il est ouvert.</p>
<section><h2 class="bloc">Autres itinéraires touchés par une alerte</h2><ul class="liste">{li}</ul></section>
<section><h2 class="bloc">Par région et par pays</h2>{puces_regions(ctx)}</section>"""
    return squelette(ctx, chemin="/sentiers/", titre="État des sentiers : GR®, Compostelle, Europe",
                     description=("GR®10, GR®20, GR®34, Tour du Mont-Blanc, Compostelle : l'état des "
                                  "grands sentiers, itinéraire par itinéraire, avec les portions "
                                  "fermées et les déviations."),
                     corps=corps, actif="sentiers",
                     etapes=[("Alertes", "/"), ("Sentiers", "/sentiers/")])


def page_index_regions(ctx) -> str:
    pays = OrderedDict()
    for r in ctx.pages_regions:
        pays.setdefault("France" if r["pays"] == "France" else "Europe", []).append(r)
    blocs = "".join(f'<section><h2 class="bloc">{p}</h2>{puces_regions(ctx, rs)}</section>'
                    for p, rs in pays.items())
    corps = f"""<h1 class="page">Sentiers fermés par région et par pays</h1>
<p class="chapo">Le chiffre est le nombre d'alertes actives au {ctx.etat_au()}. La <a href="/carte/">carte</a> montre les mêmes alertes zone par zone.</p>
{blocs}"""
    return squelette(ctx, chemin="/regions/", titre="Sentiers fermés par région et par pays",
                     description=("Bretagne, Pyrénées, Écrins, Corse, La Réunion, Suisse, Dolomites, "
                                  "Espagne : les sentiers fermés et les déviations, région par région."),
                     corps=corps, etapes=[("Alertes", "/"), ("Régions", "/regions/")])


def page_index_alertes(ctx) -> str:
    blocs = []
    for r in ctx.pages_regions:
        act = tri_sev([c for c in ctx.par_region[r["slug"]] if not b.est_close(c)])
        if act:
            blocs.append(f'<h3 class="bloc">{t(r["nom"])}</h3>{liste_alertes(act)}')
    mois = OrderedDict()
    for c in ctx.closes:
        iso = b.date_cloture(c) or c["verif"][:10]
        mois.setdefault(iso[:7], []).append(c)
    closes = "".join(f'<h3 class="bloc">Closes en {date_longue(m)}</h3>{liste_alertes(cs)}'
                     for m, cs in mois.items())
    corps = f"""<h1 class="page">Toutes les alertes, actives et closes</h1>
<p class="chapo">{len(ctx.actives)} alertes actives et {len(ctx.closes)} alertes closes au {ctx.etat_au()}. La veille a commencé en juillet 2026.</p>
<section><h2 class="bloc">Alertes actives, par région</h2>{"".join(blocs)}</section>
<section><h2 class="bloc">Alertes closes</h2>{closes}</section>"""
    return squelette(ctx, chemin="/alertes/", titre="Toutes les alertes rando, actives et closes",
                     description=(f"La liste complète : {len(ctx.actives)} alertes actives par région et "
                                  f"{len(ctx.closes)} alertes closes depuis juillet 2026, avec leur date "
                                  f"et leur source."),
                     corps=corps, etapes=[("Alertes", "/"), ("Toutes les alertes", "/alertes/")])


def page_carte(ctx) -> str:
    donnees = (json.dumps(ctx.zones, ensure_ascii=False, separators=(",", ":"))
               .replace("<", "\\u003c"))
    li = "".join(
        f'<li><strong>{t(z["nom"])}</strong><ul class="liste">'
        + "".join(ligne_alerte(ctx.par_cle[a["cle"]], avec_date=False) for a in z["alertes"])
        + "</ul></li>" for z in ctx.zones)
    corps = f"""<h1 class="page">Carte des sentiers fermés et des alertes rando</h1>
<p class="chapo">Un repère par zone touchée par au moins une alerte active. Il marque le centre indicatif de la zone (département, massif ou région), pas le point exact de l'incident.</p>
<div id="carte-map" class="carte-map" role="application" aria-label="Carte des zones en alerte active"></div>
<p class="carte-compte" id="carte-compte">{nombre(len(ctx.zones), 'zone')} en alerte active.</p>
{LEGENDE}
<section><h2 class="bloc">Les mêmes alertes, en liste</h2><ul class="zones">{li}</ul></section>
<p class="disclaimer">Fond cartographique &copy; les contributeurs <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>.</p>
<script type="application/json" id="zones">{donnees}</script>"""
    return squelette(
        ctx, chemin="/carte/", titre="Carte des sentiers fermés en France et en Europe",
        description=(f"{len(ctx.zones)} zones en alerte active au {ctx.etat_au()} sur la carte : "
                     f"sentiers fermés, déviations et interdictions d'accès, avec le lien vers "
                     f"chaque alerte."),
        corps=corps, actif="carte", scripts=("carte.js",),
        tete=(f'<link rel="stylesheet" href="{b.LEAFLET_CSS_URL}" '
              f'integrity="{b.LEAFLET_CSS_SRI}" crossorigin="">\n'
              f'<script defer src="{b.LEAFLET_JS_URL}" integrity="{b.LEAFLET_JS_SRI}" '
              f'crossorigin=""></script>\n'),
        etapes=[("Alertes", "/"), ("Carte", "/carte/")])


def classe_regle(cls: str) -> str:
    return cls if cls in ("haute", "moyenne", "info") else "ok"


PAYS_NOMS = {"FR": "France", "ES": "Espagne", "PT": "Portugal", "CH": "Suisse", "IT": "Italie",
             "AT": "Autriche", "DE": "Allemagne", "UK": "Royaume-Uni", "IE": "Irlande",
             "NO": "Norvège", "SE": "Suède", "FI": "Finlande", "IS": "Islande", "SI": "Slovénie",
             "HR": "Croatie", "BE": "Belgique", "NL": "Pays-Bas", "LU": "Luxembourg",
             "GR": "Grèce", "PL": "Pologne", "SK": "Slovaquie"}


TYPES_BIVOUAC = {"regle-generale": "règle générale", "PNR": "parc naturel régional",
                 "PN": "parc national", "NP": "parc national", "reserve": "réserve naturelle",
                 "parc-naturel": "parc naturel", "cas-particulier": "cas particulier"}
NOTE_UTILE = re.compile(r"\bamende|\bréservation|€|\bCHF\b|\bEUR\b", re.I)
NOTE_INTERNE = re.compile(r"confirm|vérifi|verifi|\brun\b|proxy|WebFetch|WebSearch|HYPOTH|recoup|fiche|"
                          r"\bligne\b|retrouv|URL|lecture|sources?\b|PDF|page\b|relu|registre|passage|"
                          r"inchang|index|attribu|erron|projet|consultation", re.I)


def note_publique(notes: str) -> str:
    """Les notes du CSV sont le journal de vérification de la veille. On n'en publie que les
    phrases utiles au marcheur (amende, réservation) qui précèdent la première « MAJ »."""
    avant = re.split(r"\s*\bMAJ \d{4}-\d{2}-\d{2}", notes)[0]
    phrases = re.split(r"(?<=[.!])\s+(?=[A-ZÉÀÎÔ])", avant.strip())
    return " ".join(p.rstrip(" .") + "." for p in phrases
                    if NOTE_UTILE.search(p) and not NOTE_INTERNE.search(p))


def fiche_bivouac(f) -> str:
    label, cls = b.REGLE_META.get(f["regle"], (f["regle"], "info"))
    cle = b.fold_txt(" ".join([f["zone"], PAYS_NOMS.get(f["pays"], "")]))
    hyp = ('<span class="tag hypo">HYPOTHÈSE</span> '
           if f["statut"].upper().startswith("HYPO") else "")
    src = f["source_url"]
    hote = src.split("/")[2] if "://" in src else src
    notes = note_publique(f["notes"])
    notes = f'<p class="meta">{b.inline(notes)}</p>' if notes else ""
    sentiers = (f'{b.inline(f["sentiers"])}<span class="sep">·</span>' if f["sentiers"] else "")
    return f"""<article class="card bcard {cls}" id="{f['ancre']}" data-r="{e(cle)}" data-regle="{f['regle']}">
<div class="card-top"><span class="badge sev-{classe_regle(cls)}">{label}</span><span class="type">{t(TYPES_BIVOUAC.get(f["type"], f["type"]))}</span></div>
<h3 class="titre">{b.inline(f["nom"])}</h3>
<p class="portion">{hyp}{b.inline(f["conditions"])}</p>
<p class="alt"><span class="alt-label">Feux</span> {b.inline(f["feu"] or "non précisé")}</p>
{notes}
<p class="meta dates">{sentiers}vérifié le {balise_date(f["date_verif"])}</p>
<p class="meta sources">Source : <a href="{e(src)}" target="_blank" rel="noopener">{e(hote)}</a></p>
</article>"""


def page_bivouac(ctx) -> str:
    compte = {}
    for f in ctx.bivouac:
        compte[f["regle"]] = compte.get(f["regle"], 0) + 1
    filtres = (f'<button type="button" class="cat" data-regle="" aria-pressed="true">Toutes '
               f'<span>{len(ctx.bivouac)}</span></button>')
    filtres += "".join(
        f'<button type="button" class="cat" data-regle="{slug}" aria-pressed="false">{e(label)} '
        f'<span>{compte[slug]}</span></button>'
        for slug, (label, _) in b.REGLE_META.items() if compte.get(slug))
    pays = OrderedDict()
    for f in ctx.bivouac:
        pays.setdefault(f["pays"], []).append(f)
    sommaire = puces([(PAYS_NOMS.get(p, p), f"#pays-{p.lower()}", len(fs)) for p, fs in pays.items()],
                     "puces neutre")
    blocs = "".join(
        f'<section class="groupe" id="pays-{p.lower()}"><h2 class="bloc">Bivouac : '
        f'{PAYS_NOMS.get(p, p)}</h2><div class="cards">'
        + "\n".join(fiche_bivouac(f) for f in fs) + "</div></section>" for p, fs in pays.items())
    n, dernier = len(ctx.bivouac), max(f["date_verif"] for f in ctx.bivouac)
    corps = f"""<h1 class="page">Bivouac : où est-il autorisé ? Règles par parc et par pays</h1>
<p class="chapo">{n} parcs, réserves et pays, avec la règle, les horaires, les feux et la source officielle. {compte.get('interdit', 0)} fiches indiquent une interdiction, {compte.get('tolere', 0)} une tolérance sous conditions, {compte.get('autorise', 0)} une autorisation.</p>
<p class="note">Les règles changent par arrêté : la source officielle fait foi. Une alerte active peut durcir une règle pour quelques semaines, voir <a href="/">la liste des alertes</a>.</p>
{sommaire}
<div class="cats" role="group" aria-label="Filtrer par règle">{filtres}</div>
<p id="live" class="sr-only" role="status" aria-live="polite"></p>
<div id="noresult" class="noresult" hidden><p>Aucune fiche pour cette recherche.</p></div>
{blocs}"""
    return squelette(ctx, chemin="/bivouac/",
                     titre="Bivouac : règles par parc national et par pays",
                     description=(f"Bivouac autorisé, toléré ou interdit : les règles de {n} parcs, "
                                  f"réserves et pays d'Europe, avec horaires, feux et source. "
                                  f"Dernière vérification : {b.fr_date(dernier)}."),
                     corps=corps, actif="bivouac", recherche="#",
                     etapes=[("Alertes", "/"), ("Bivouac", "/bivouac/")])


def page_index_rapports(ctx) -> str:
    mois = OrderedDict()
    for iso, _ in ctx.digests:
        mois.setdefault(iso[:7], []).append(iso)
    blocs = "".join(
        f'<h2 class="bloc">{date_longue(m).capitalize()}</h2>'
        + puces([(b.fr_date(i, court=True), f"/rapports/{i}/", 0) for i in jours])
        for m, jours in mois.items())
    corps = f"""<h1 class="page">Rapports quotidiens de la veille</h1>
<p class="chapo">{len(ctx.digests)} rapports depuis le {b.fr_date(ctx.digests[-1][0])}. Chacun dit ce qui est nouveau, ce qui a changé et ce qui a été levé ce jour-là.</p>
{blocs}"""
    return squelette(ctx, chemin="/rapports/", titre="Rapports quotidiens sur l'état des sentiers",
                     description=(f"{len(ctx.digests)} rapports de veille : les fermetures, déviations et "
                                  f"réouvertures de sentiers relevées jour par jour depuis juillet 2026."),
                     corps=corps, etapes=[("Alertes", "/"), ("Rapports", "/rapports/")])


def page_rapport(ctx, i: int) -> str:
    iso, md = ctx.digests[i]
    corps = b.md_to_html(md)

    # Le rapport cite les alertes par leur clé technique : on la remplace par un lien titré.
    def lien(m):
        c = ctx.par_cle.get(html.unescape(m.group(1)))
        return (f'<a href="{url_alerte(c)}">{t(b.titre_de(c))}</a>' if c else m.group(0))
    corps = re.sub(r"<code>([^<]+\|[^<]+)</code>", lien, corps)
    corps = re.sub(r"\((HAUTE|MOYENNE|INFO)\)", lambda m: (
        f'<span class="badge sev-{m.group(1).lower()}">{SEV_LABEL[m.group(1).lower()]}</span>'), corps)
    voisins = []
    if i + 1 < len(ctx.digests):
        p = ctx.digests[i + 1][0]
        voisins.append(f'<li><a rel="prev" href="/rapports/{p}/">Rapport du {b.fr_date(p)}</a></li>')
    if i > 0:
        s = ctx.digests[i - 1][0]
        voisins.append(f'<li><a rel="next" href="/rapports/{s}/">Rapport du {b.fr_date(s)}</a></li>')
    chemin = f"/rapports/{iso}/"
    corps = (f'<article class="digest"><h1 class="page">Rapport du {b.fr_date(iso)}</h1>'
             f'<p class="note">Ce rapport décrit la situation de ce jour-là. Pour l\'état actuel, '
             f'voir <a href="/">les alertes actives</a>.</p>\n{corps}</article>'
             f'<nav class="suites" aria-label="Autres rapports"><ul>{"".join(voisins)}</ul></nav>')
    # Pages datées et très proches les unes des autres : utiles au lecteur, sans valeur propre
    # dans un moteur. Elles restent hors index et laissent la place aux pages d'alerte.
    return squelette(ctx, chemin=chemin, titre=f"Rapport du {b.fr_date(iso)}",
                     description=f"État des sentiers et alertes de randonnée relevés le {b.fr_date(iso)}.",
                     corps=corps, noindex=True, og_type="article",
                     etapes=[("Alertes", "/"), ("Rapports", "/rapports/"), (b.fr_date(iso), chemin)])


def lien_ext(url: str, texte: str) -> str:
    return f'<a href="{e(url)}" target="_blank" rel="noopener">{t(texte)}</a>'


GUIDE_LU = "2026-12-29"        # date de lecture des pages citées dans le guide


def page_guide(ctx) -> str:
    ff = "https://www.ffrandonnee.fr/s-informer/actualites/"
    feux = lien_ext("https://feuxdeforet.fr/prevention/acces-massifs/", "feuxdeforet.fr")
    gard = lien_ext("https://www.gard.gouv.fr/index.php/contenu/telechargement/54352/409763/file/"
                    "FAQ_reglementation_acces_massifs_20072023.pdf", "préfecture du Gard")
    calanques = lien_ext("https://calanques-parcnational.fr/actualites/risque-incendie-et-acces-aux-"
                         "calanques-renseignez-vous-et-adoptez-les-bons-gestes",
                         "Parc national des Calanques")
    reunion = lien_ext(ff + "acces-aux-sentiers-de-la-reunion-une-nouvelle-interface-en-ligne",
                       "FFRandonnée")
    savoie = lien_ext("https://www.savoie.fr/upload/docs/application/pdf/2022-11/"
                      "cd73_fiches_juridiques-9_activites_randonnee_hd.pdf",
                      "fiche juridique du département de la Savoie")
    bretagne = lien_ext(ff + "bretagne-les-alertes-sentiers-de-randonnee-en-ligne",
                        "comités départementaux de la FFRandonnée")
    mercantour = lien_ext(ff + "mercantour-comment-verifier-l-etat-des-sentiers-du-parc-national",
                          "parc national du Mercantour")
    suricate = lien_ext("https://sentinelles.sportsdenature.fr/", "Suricate")
    regions = {r["slug"]: r for r in ctx.pages_regions}

    def region(slug, texte):
        return f'<a href="/regions/{slug}/">{texte}</a>' if slug in regions else texte
    corps = f"""<article class="guide">
<h1 class="page">Comment savoir si un sentier est fermé ?</h1>
<p class="chapo"><strong>À notre connaissance, aucune liste nationale ne recense les sentiers fermés.</strong> Cherchez dans cet ordre : la carte de la préfecture en période de risque d'incendie, la page du parc national, le comité départemental de la FFRandonnée, puis la mairie. Les panneaux posés sur place l'emportent sur tout ce que vous avez lu.</p>
<h2 class="bloc">Qui peut fermer un sentier</h2>
<p>Le maire, au titre de la sécurité dans sa commune, et le préfet peuvent réglementer la circulation sur un itinéraire et l'interdire, pour un temps ou sans limite de durée. La {savoie} (octobre 2022) cite la chute d'arbres après une tempête et l'éboulement. La décision s'affiche en mairie et à l'entrée du sentier.</p>
<p>À La Réunion, l'ONF propose la fermeture et le préfet la décide par arrêté. Une carte de l'ONF montre les sentiers ouverts et fermés, d'après la {reunion} (décembre 2025). Voir les {region('la-reunion', 'sentiers fermés à La Réunion')}.</p>
<h2 class="bloc">En été : la carte des massifs, la veille au soir</h2>
<p>Dans le Midi, l'accès aux massifs forestiers dépend du risque d'incendie du jour. La préfecture publie la carte la veille, vers 18 h.</p>
<ul>
<li>Bouches-du-Rhône : du 1er juin au 30 septembre, un massif en rouge est fermé, d'après le {calanques} (juin 2025). Voir {region('bouches-du-rhone', 'Calanques et Sainte-Victoire')}.</li>
<li>Gard : du 15 juin au 15 septembre, la présence dans les massifs est interdite quand la zone est en risque rouge, d'après la {gard}. Les accès ne sont pas barrés : l'absence de barrière ne veut rien dire. Voir {region('gard-lozere-cevennes', 'Gard, Lozère et Cévennes')}.</li>
<li>Var, Vaucluse, Alpes-Maritimes, Hérault, Aude, Pyrénées-Orientales et Corse ont aussi leur carte ou leur arrêté. {feux} en tient la liste.</li>
</ul>
<p>Entrer dans un massif fermé coûte en général 135 €, selon {feux} (juillet 2026).</p>
<h2 class="bloc">Sur le littoral et les GR® : le comité départemental</h2>
<p>Les {bretagne} publient les fermetures et les déviations de leur territoire. Sur la côte, c'est souvent la seule annonce en ligne. Voir <a href="{ctx.url_sentier.get('GR®34', '/sentiers/')}">les fermetures du GR®34</a> et <a href="{ctx.url_sentier.get('GR®21', '/sentiers/')}">du GR®21</a>.</p>
<h2 class="bloc">En montagne : la page du parc</h2>
<p>Le {mercantour} tient une page sur l'état de ses sentiers. Les parcs des Écrins et des Pyrénées annoncent leurs fermetures dans leurs actualités. En hiver, une page de parc décrit souvent l'état d'été : appelez la maison du parc ou l'office de tourisme. Voir {region('alpes-maritimes-mercantour', 'Mercantour')}, {region('ecrins-hautes-alpes', 'Écrins')} et {region('pyrenees', 'Pyrénées')}.</p>
<h2 class="bloc">À l'étranger</h2>
<p>En Suisse, l'office fédéral des routes et Suisse Rando publient les fermetures et les déviations de chemins, avec leur tracé. Voir {region('suisse', 'les sentiers fermés en Suisse')}. En Espagne et en Italie, l'information se trouve surtout dans les communes, les parcs et la presse régionale. Voir {region('espagne', 'Espagne')}, {region('dolomites-frioul', 'Dolomites')} et {region('italie', 'reste de l&#39;Italie')}.</p>
<h2 class="bloc">Lire une annonce sans se tromper</h2>
<ul>
<li>Regardez l'année. Les préfectures gardent en ligne les communiqués des étés passés.</li>
<li>« Jusqu'à nouvel ordre » veut dire que la fermeture dure tant qu'aucun texte ne la lève, même des mois plus tard.</li>
<li>L'absence d'annonce ne prouve pas que le sentier est ouvert.</li>
<li>Une déviation balisée vaut mieux qu'un contournement trouvé sur une carte : elle est tracée par ceux qui gèrent le sentier.</li>
</ul>
<h2 class="bloc">Signaler un sentier impraticable</h2>
<p>{suricate} reçoit les signalements de balisage manquant, de passerelle cassée ou de sentier effondré, et les transmet aux fédérations, aux départements et aux services de l'État. Vous pouvez aussi <a href="/a-propos/#contact">nous écrire</a> : chaque signalement est vérifié avant d'être publié.</p>
<h2 class="bloc">Ce que fait ce site</h2>
<p>Alertes-Rando.info lit ces sources chaque jour et les réunit : <a href="/">{len(ctx.actives)} alertes actives</a> au {ctx.etat_au()}, <a href="/sentiers/">par sentier</a>, <a href="/regions/">par région</a> ou <a href="/carte/">sur la carte</a>. C'est gratuit et sans compte. La source officielle garde toujours le dernier mot.</p>
<p class="disclaimer">Pages citées lues le {balise_date(GUIDE_LU)}.</p>
</article>"""
    chemin = "/comment-savoir-si-un-sentier-est-ferme/"
    titre = "Comment savoir si un sentier est fermé ?"
    return squelette(
        ctx, chemin=chemin, titre=titre,
        description=("Préfecture, mairie, parc national, FFRandonnée : qui ferme un sentier, où c'est "
                     "annoncé, à quelle heure sort la carte des massifs et comment lire un arrêté."),
        corps=corps, og_type="article",
        etapes=[("Alertes", "/"), ("Savoir si un sentier est fermé", chemin)],
        graphe=[{"@type": "Article", "headline": titre, "inLanguage": "fr", "url": SITE + chemin,
                 "mainEntityOfPage": SITE + chemin, "image": f"{SITE}/partage.png",
                 "datePublished": GUIDE_LU, "dateModified": GUIDE_LU, "isAccessibleForFree": True,
                 "author": ORGANISATION, "publisher": {"@id": f"{SITE}/#organisation"}}])


def page_apropos(ctx) -> str:
    corps = f"""<div class="about">
<h1 class="page">À propos d'Alertes-Rando.info</h1>
<p>Alertes-Rando.info part d'une difficulté que connaissent les marcheurs au long cours : l'information est éparpillée. Un massif fermé par arrêté préfectoral en plein été, un tronçon de GR® dévié après un éboulement, un refuge qui n'accueille plus, un bivouac soudain réglementé… Ces décisions sont bel et bien publiées, mais elles dorment dans des PDF de préfectures, des communiqués de parcs nationaux, des pages de fédérations et des articles de presse locale. Personne ne les rassemblait, et la fermeture se découvrait au pied du panneau, sac sur le dos.</p>
<p>Alertes-Rando fait cette collecte à votre place. Chaque matin, une veille automatisée parcourt les sources officielles et la presse locale sur les grands itinéraires (GR® français, chemins de Compostelle, grandes traversées européennes), puis recoupe et date ce qu'elle trouve avant de le hiérarchiser : <strong>rouge</strong> pour une étape bloquée ou une interdiction, <strong>orange</strong> pour un impact réel sans blocage, <strong>info</strong> pour ce qui est bon à savoir. Chaque alerte indique la portion concernée, une alternative quand elle existe, et les sources pour vérifier par vous-même.</p>
<h2 class="bloc">Comment lire une alerte</h2>
<ul>
<li><strong>Vérifiée le</strong> est la date à laquelle la veille a relu la source ou cherché du nouveau. Les alertes rouges sont relues presque tous les jours, les autres moins souvent, selon leur gravité et la saison.</li>
<li><strong>[HYPOTHÈSE]</strong> marque ce qu'aucune source ne confirme encore.</li>
<li><strong>Alerte close</strong> veut dire que la fermeture est levée, périmée, ou que plus aucune source ne la confirme. La page reste en ligne avec sa date de clôture.</li>
</ul>
<h2 class="bloc">Ce que le site contient</h2>
<p>{len(ctx.actives)} alertes actives et {len(ctx.closes)} alertes closes au {ctx.etat_au()}, <a href="/rapports/">{len(ctx.digests)} rapports quotidiens</a> et <a href="/bivouac/">les règles de bivouac de {len(ctx.bivouac)} parcs, réserves et pays</a>. Tout est gratuit, sans compte et sans publicité. La mesure d'audience ne dépose aucun cookie.</p>
<p class="disclaimer">Ce site aide à préparer, il ne remplace jamais la source officielle. Avant de partir, vérifiez l'arrêté, la carte préfectorale ou la page du parc : elles seules font foi. <a href="/comment-savoir-si-un-sentier-est-ferme/">Où les trouver</a>.</p>
<div id="contact" class="contact">
<h2 class="bloc">Nous écrire</h2>
<p class="note">Vous avez croisé une déviation sur le terrain, ou repéré une fermeture que nous avons manquée ? Vous avez vu une erreur à signaler ? Les retours de marcheurs corrigent cette veille, et c'est ce qui la rend fiable.</p>
<form id="form-contact" action="{b.FORM_ENDPOINT}" method="POST">
  <div><label for="c-nom">Nom (facultatif)</label><input id="c-nom" type="text" name="Nom" autocomplete="name"></div>
  <div><label for="c-mail">Votre e-mail</label><input id="c-mail" type="email" name="email" autocomplete="email" required></div>
  <div><label for="c-msg">Message</label><textarea id="c-msg" name="Message" required placeholder="Sentier concerné, secteur, ce que vous avez constaté…"></textarea></div>
  <input type="text" name="_honey" class="hp" tabindex="-1" autocomplete="off" aria-hidden="true">
  <input type="hidden" name="_subject" value="Message depuis alertes-rando.info">
  <input type="hidden" name="_captcha" value="false">
  <input type="hidden" name="_template" value="table">
  <button type="submit">Envoyer</button>
  <p class="statut" id="c-statut" role="status" hidden></p>
</form>
<p class="note">Votre adresse ne sert qu'à vous répondre. Le message transite par le service FormSubmit, qui nous le fait parvenir par e-mail. Ce site ne le stocke pas, ne le transmet à personne et ne l'utilise à aucune autre fin.</p>
</div></div>"""
    return squelette(ctx, chemin="/a-propos/", titre="À propos et contact",
                     description=("Qui lit les arrêtés à votre place : comment Alertes-Rando.info relève, "
                                  "date et source les fermetures de sentiers, et comment nous écrire."),
                     corps=corps, actif="apropos",
                     etapes=[("Alertes", "/"), ("À propos", "/a-propos/")],
                     graphe=[{"@type": "AboutPage", "url": f"{SITE}/a-propos/", "inLanguage": "fr",
                              "name": "À propos d'Alertes-Rando.info", "about": ORGANISATION}])


def page_404(ctx) -> str:
    corps = f"""<h1 class="page">Cette page n'existe pas</h1>
<p class="chapo">L'adresse a peut-être été mal recopiée. Les alertes closes ne sont jamais supprimées : cherchez-la dans <a href="/alertes/">la liste complète</a>.</p>
{puces_sentiers(ctx)}
<p><a href="/">Voir les {len(ctx.actives)} alertes actives</a></p>"""
    return squelette(ctx, chemin="/404.html", titre="Page introuvable",
                     description="Cette page n'existe pas ou n'existe plus.", corps=corps, noindex=True)


# ---------------------------------------------------------------- assemblage

def feuille_compacte() -> str:
    """style.css sans commentaires ni blancs, intégrée à chaque page. On arrive presque
    toujours sur une seule page, depuis un moteur : lui éviter une requête bloquante affiche
    le texte 300 ms plus tôt en 4G lente (mesuré le 29/12/2026)."""
    css = re.sub(r"/\*.*?\*/", "", (STATIQUE / "style.css").read_text(encoding="utf-8"), flags=re.S)
    css = re.sub(r"\s+", " ", css)
    return re.sub(r" ?([{};,]) ?", r"\1", css).strip()


def fichiers_statiques() -> tuple:
    """({nom: url}, {chemin publié: contenu}). Les scripts portent une empreinte dans leur nom :
    un visiteur qui revient n'en garde jamais une version périmée. La feuille de style n'est
    pas publiée : elle est dans chaque page (voir feuille_compacte)."""
    urls, contenus = {}, {}
    for p in sorted(STATIQUE.iterdir()):
        data = p.read_bytes()
        if p.suffix == ".css":
            continue
        if p.suffix == ".js":
            nom = f"{p.stem}.{hashlib.sha256(data).hexdigest()[:10]}{p.suffix}"
            urls[p.name] = f"/statique/{nom}"
            contenus[f"statique/{nom}"] = data
        else:
            contenus[p.name] = data
    for p in sorted((STATIQUE.parent / "fonts").glob("*.woff2")):
        contenus[f"fonts/{p.name}"] = p.read_bytes()
    return urls, contenus


def construire(ctx) -> tuple:
    """(pages, sitemap, statiques) : pages = {chemin: html}, sitemap = {chemin: lastmod}."""
    ctx.assets, statiques = fichiers_statiques()
    ctx.css = feuille_compacte()
    pages, plan = OrderedDict(), OrderedDict()

    def pose(chemin, contenu, lastmod=None):
        if chemin in pages:
            raise ValueError(f"deux pages pour la même URL : {chemin}")
        pages[chemin] = contenu
        if lastmod:
            plan[chemin] = lastmod
    pose("/", page_accueil(ctx), ctx.latest)
    pose("/carte/", page_carte(ctx), modif(ctx.actives, ctx.latest))
    pose("/sentiers/", page_index_sentiers(ctx), ctx.latest)
    for s in ctx.pages_sentiers:
        pose(f"/sentiers/{s['slug']}/", page_sentier(ctx, s),
             modif_sentier(ctx, s))
    pose("/regions/", page_index_regions(ctx), ctx.latest)
    for r in ctx.pages_regions:
        pose(f"/regions/{r['slug']}/", page_region(ctx, r),
             modif(ctx.par_region[r["slug"]], ctx.latest))
    pose("/alertes/", page_index_alertes(ctx), ctx.latest)
    for c in ctx.cards:
        pose(url_alerte(c), page_alerte(ctx, c),
             None if b.est_doublon(c) else modif([c], ctx.latest))
    if ctx.bivouac:
        pose("/bivouac/", page_bivouac(ctx), max(f["date_verif"] for f in ctx.bivouac))
    if ctx.digests:
        pose("/rapports/", page_index_rapports(ctx), ctx.latest)
        for i, (iso, _) in enumerate(ctx.digests):
            pose(f"/rapports/{iso}/", page_rapport(ctx, i))
    pose("/comment-savoir-si-un-sentier-est-ferme/", page_guide(ctx), GUIDE_LU)
    pose("/a-propos/", page_apropos(ctx), ctx.latest)
    pose("/404.html", page_404(ctx))
    return pages, plan, statiques


def sitemap(plan) -> str:
    urls = "".join(f"  <url><loc>{SITE}{u}</loc><lastmod>{d}</lastmod></url>\n"
                   for u, d in plan.items())
    return ('<?xml version="1.0" encoding="UTF-8"?>\n'
            '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + urls + "</urlset>\n")


ROBOTS = f"User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n"
