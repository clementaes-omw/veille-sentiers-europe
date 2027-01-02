"""
Gabarits du site : chaque fonction `page_*` rend une page HTML complète.

Une page est une pile de tuiles de couleur sur un fond sable : une tête (affiche ou titre), les
alertes rangées par gravité, puis des textes à même le sable. Les affiches sont dans affiches.py,
les formes dans dessin.py, les phrases courtes dans mots.py.

Appelé par build_site.build(), qui fournit les données dans un `Contexte`. Rien ici ne lit
le registre ni ne décide de la qualité : ce module met en forme, build_site contrôle.
"""
import hashlib
import html
import json
import re
from collections import OrderedDict
from datetime import date, timedelta
from pathlib import Path

import affiches as a
import anglais
import build_site as b
import dessin as d
import mots as m

SITE = "https://www.alertes-rando.info"
NOM = "Alertes-Rando.info"
STATIQUE = Path(__file__).resolve().parent / "statique"
SEV_LABEL = {"haute": "Alerte rouge", "moyenne": "Alerte orange", "info": "Info",
             "clos": "Alerte close"}
SEV_ORDRE = {"haute": 0, "moyenne": 1, "info": 2, "clos": 3}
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
    avant « : ; ? ! » et les unités, apostrophe courbe, ® en exposant."""
    morceaux = re.split(r"(<script\b.*?</script>|<[^>]+>)", corps, flags=re.S)
    for i in range(0, len(morceaux), 2):
        x = morceaux[i]
        if not x or x.isspace():
            continue
        x = re.sub(r" (?=[:;?!»](?:\s|$|[.,)]))|(?<=«) |(?<=\d) (?=(?:h|km|m|€|%)(?![\w'’]))", "\u00a0", x)
        x = re.sub(r"(?<=\w)'(?=[\w«]|$)", "’", x)
        x = re.sub(r"(\w+-ils?\b|Alertes-Rando\.info|\w+(?:-(?:sur|sous|de|du|des|la|le|les|en|aux?))+-\w+)", r'<span class="ar-uni">\1</span>', x)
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


# ---------------------------------------------------------------- réouvertures

# Ce que la fiche close dit au lecteur quand aucune source n'écrit que le passage est rouvert.
RAISON_FIN = {
    "date-passee": "La date de fin annoncée est passée et nous n'avons pas trouvé de prolongation. Aucune source n'écrit que c'est rouvert.",
    "avis-retire": "L'organisme a retiré son avis. Il n'a pas écrit que c'est rouvert.",
    "termine": "L'événement est terminé et nous n'avons trouvé aucune fermeture de sentier en cours à cause de lui.",
    "sans-source": "Plus aucune source ne parle de cette fermeture. Cela ne veut pas dire que c'est rouvert.",
    "remplacee": "Une autre règle ou une autre fiche a pris la suite."}
MOIS_COURT = ("janv.", "févr.", "mars", "avril", "mai", "juin", "juil.", "août", "sept.", "oct.", "nov.", "déc.")
RECENT = 60                                     # jours pendant lesquels une fiche rouverte reste verte
ACCUEIL_ROUVERT = 30                            # jours pendant lesquels une réouverture reste sur l'accueil


def dit_levee(c, lien=True) -> str:
    """La date et qui l'écrit, toujours ensemble. « Datée du » : la source donne parfois le jour de son annonce, pas celui du passage."""
    x = b.levee_de(c)
    mot = "Levée" if re.search(r"risque|r[ée]glement", c["type"], re.I) else "Réouverture"
    selon = lien_ext(x["url"], x["selon"]) if lien else t(x["selon"])
    return f"{mot} datée du {balise_date(x['date'])}. Source : {selon}."


def plaque_levee(c) -> str:
    x = b.levee_de(c)
    long = " class=ar-long" if len(x["quoi"]) > 26 else ""
    return f'<li><a href="{url_alerte(c)}"><b{long}>{t(x["quoi"])}</b><span>{dit_levee(c, lien=False)}</span></a></li>'


def tuile_levees(cards, titre="Rouvert ces deux derniers mois", niveau_titre="h2") -> str:
    if not cards:
        return ""
    return (f'<section class="ar-bande f-citron"><div class="ar-compte">{d.galet("majorque", str(len(cards)))}'
            f'<{niveau_titre} class="ar-titre">{titre}</{niveau_titre}></div><ul class="ar-plaques">'
            + "".join(map(plaque_levee, cards)) + "</ul></section>\n")


def rouverts_accueil(cards) -> str:
    """Sur l'accueil, la fermeture passe d'abord : les réouvertures viennent après toutes les alertes et la recherche par
    sentier, sans bandeau de couleur (choix de l'éditeur, 02/01/2027)."""
    if not cards:
        return ""
    return ('<section id="rouverts"><h2 class="ar-titre">Rouverts ces trente derniers jours</h2><ul class="ar-suivi">'
            + "".join(f'<li><b><a href="{url_alerte(c)}">{t(b.levee_de(c)["quoi"])}</a></b>{dit_levee(c)}</li>' for c in cards)
            + '</ul><p><a href="/reouvertures/">Toutes les réouvertures</a></p></section>\n')


# ---------------------------------------------------------------- contexte

class Contexte:
    """Tout ce que les gabarits partagent, calculé une fois."""

    def __init__(self, cards, digests, bivouac, zones, latest_iso):
        self.cards, self.digests, self.bivouac = cards, digests, bivouac
        self.zones, self.latest = zones, latest_iso
        self.actives = tri_sev([c for c in cards if not b.est_close(c)])
        self.closes = sorted((c for c in cards if b.est_close(c) and not b.est_doublon(c)),
                             key=lambda c: (b.date_cloture(c) or c["verif"][:10]), reverse=True)
        self.levees = sorted((c for c in cards if b.levee_de(c)), key=lambda c: (b.levee_de(c)["date"], c["cle"]), reverse=True)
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

        self.anglais, _ = anglais.charge()
        self.pages_anglaises = anglais.pages_actives(self)

        n = len(self.actives)
        self.resume_sans_rouge = (
            f"{nombre(n, 'alerte active', 'alertes actives')}, aucune n'est rouge. Cela ne garantit pas "
            f"que tout est ouvert : vérifiez l'arrêté ou la page du parc avant de partir.")

    def etat_au(self) -> str:
        return b.fr_date(self.latest)

    def levees_recentes(self, jours=RECENT) -> list:
        depuis = (date.fromisoformat(self.latest) - timedelta(days=jours)).isoformat()
        return [c for c in self.levees if b.levee_de(c)["date"] >= depuis]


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

FLECHE_HAUT = ('<svg viewBox="0 0 24 24" aria-hidden="true" focusable="false"><path d="M12 20V4M5 11l7-7l7 7" '
               'fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round" '
               'stroke-linejoin="round"/></svg>')

LICENCE = "https://creativecommons.org/licenses/by/4.0/"      # textes et données : voir LICENCE.md
ORGANISATION = {"@type": "Organization", "@id": f"{SITE}/#organisation", "name": NOM,
                "url": f"{SITE}/", "logo": f"{SITE}/icone-512.png"}


def tete(champ: str, actif: str = "") -> str:
    """Le nom du site et les cinq entrées. L'en-tête est posé sur la première tuile, dont il
    prend les couleurs (`champ`). La loupe ouvre un champ sur place ; à l'accueil, elle mène au
    champ déjà affiché."""
    liens = "".join(
        f'<a{" class=ar-apropos" if cle == "apropos" else ""} href="{href}"'
        f'{" aria-current=page" if cle == actif else ""}>{texte}</a>'
        for cle, href, texte in (("carte", "/carte/", "Carte"), ("liste", "/", "Liste"),
                                 ("sentiers", "/sentiers/", "Par sentier"),
                                 ("bivouac", "/bivouac/", "Bivouac"),
                                 ("apropos", "/a-propos/", "À propos")))
    loupe = (f'<a class="ar-loupe" href="#q" aria-label="Rechercher">{d.LOUPE}</a>' if actif == "liste" else
             f'<details class="ar-loupe"><summary aria-label="Rechercher">{d.LOUPE}</summary>'
             f'<div class="ar-loupe-champ f-sable">{recherche(cible="")}</div></details>')
    return (f'<header class="ar-tete {champ}"><a class="ar-marque" href="/">{NOM}</a>'
            f'<nav class="ar-nav" aria-label="Navigation">{liens}</nav>{loupe}</header>')


def fil_ariane(etapes) -> str:
    """etapes = [(nom, url)…], la dernière sans lien."""
    if not etapes:
        return ""
    li = "".join(f'<li><a href="{u}">{t(n)}</a></li>' for n, u in etapes[:-1])
    if len(etapes[-1][0]) <= 40:        # au-delà, le fil répéterait le titre de la page
        li += f'<li aria-current="page">{t(etapes[-1][0])}</li>'
    return f'<nav class="ar-fil" aria-label="Fil d\'Ariane"><ol>{li}</ol></nav>'


def recherche(bivouac=False, cible='id="q" ') -> str:
    libelle = ("Rechercher une règle de bivouac par parc ou par pays" if bivouac else
               "Rechercher les alertes par sentier ou par commune")
    invite = "Vanoise, Espagne…" if bivouac else "GR®34, Compostelle…"
    return (f'<form class="ar-cherche" role="search" action="/" method="get">'
            f'<input type="search" {cible}name="q" placeholder="{invite}" aria-label="{libelle}">'
            f'<button aria-label="Chercher">{d.LOUPE}</button></form>')


def tuile_titre(champ, titre, texte="", signe="", plus="") -> str:
    """Tête d'une page sans carte : un titre géant, une phrase, un galet."""
    return (f'<section class="ar-bande {champ} ar-plate">{d.roches(("minorque", "guernesey", "reunion"))}'
            f'<div class="ar-plate-in"><div class="ar-intro"><h1 class="ar-titre ar-titre--h1">{t(titre)}</h1>'
            f'{f"<p class={chr(34)}ar-texte{chr(34)}>{texte}</p>" if texte else ""}{plus}</div>'
            f'{f"<div class={chr(34)}ar-signe{chr(34)}>{signe}</div>" if signe else ""}</div></section>')


def sable(contenu, cls="") -> str:
    """Du texte à même le fond."""
    return f'<div class="ar-sable{" " + cls if cls else ""}">{contenu}</div>' if contenu.strip() else ""


CREDITS = ('<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">'
           "Traits de côte © les contributeurs d'OpenStreetMap</a>")
PRUDENCE_COURTE = ("Gratuit, sans compte ni publicité. L'arrêté, la page du parc ou la carte de la "
                   "préfecture font foi : vérifiez-les avant de partir.")
LIENS_PIED = (("/comment-savoir-si-un-sentier-est-ferme/", "Savoir si un sentier est fermé"),
              ("/alertes/", "Liste des alertes"), ("/reouvertures/", "Réouvertures"), ("/rapports/", "Rapports quotidiens"),
              ("/a-propos/", "À propos"), ("/a-propos/#contact", "Contact"),
              ("/a-propos/#mentions-legales", "Mentions légales"))


def liens_pied() -> str:
    en = '<li><a href="/en/" hreflang="en" lang="en">English</a></li>' if anglais.charge()[0]["pages"] else ""
    return '<ul class="ar-liens">' + "".join(f'<li><a href="{u}">{x}</a></li>' for u, x in LIENS_PIED) + en + "</ul>"


def pied(haut="", carte=False, chercher="") -> str:
    """La dernière tuile de toutes les pages sauf l'accueil."""
    note = f'<p class="ar-texte ar-source">{CREDITS}. Le tracé est indicatif.</p>' if carte else ""
    return (f'<footer class="ar-bande ar-pied f-petrole">{d.roches()}{haut}'
            f'{chercher}<p class="ar-texte">{PRUDENCE_COURTE}</p>{note}{liens_pied()}</footer>')


def pied_photo() -> str:
    """La fin de l'accueil : la photo, et son premier plan en aplat."""
    return (f'<footer class="ar-bande ar-fin f-sable">{d.photo_de_fin()}<div class="ar-mot">'
            f"<h2 class=\"ar-titre\">Allez voir<br>avant d'y aller.</h2><div><p class=\"ar-texte\">{PRUDENCE_COURTE}</p>"
            f'{liens_pied()}<p class="ar-texte ar-source">{CREDITS}. Le tracé est indicatif. {t(d.FIN["legende"])}</p>'
            f'</div></div></footer>')


def fil_ld(etapes) -> dict:
    return {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": i, "name": n, "item": SITE + u}
        for i, (n, u) in enumerate(etapes, 1)]}


LANGUES = {
    "fr": {"locale": "fr_FR", "image": "Alertes-Rando.info : sentiers fermés et déviations en Europe",
           "contenu": "Aller au contenu", "haut": "Remonter en haut de la page"},
    "en": {"locale": "en_GB", "image": "Alertes-Rando.info: closed trails and detours in Europe",
           "contenu": "Skip to content", "haut": "Back to top"}}


def squelette(ctx, *, chemin, titre, description, corps, etapes=None, graphe=None, noindex=False,
              og_type="website", scripts=(), tete_html="", fin=None, affiche=False,
              champ="f-jaune", actif="", langue="fr", entete="", versions=None):
    """Assemble une page. `chemin` = URL canonique relative à la racine, « / » compris.
    `affiche` : la page porte une composition à l'échelle, qui se réduit sous 1440 px.
    `versions` : {langue: chemin} quand la page existe en plusieurs langues."""
    mots = LANGUES[langue]
    typographie = typo if langue == "fr" else anglais.typo
    complet = titre if len(titre) > TITRE_MAX - 16 else f"{titre} | Alertes-Rando"
    canon = SITE + chemin
    robots = '<meta name="robots" content="noindex, follow">\n' if noindex else ""
    noeuds = list(graphe or [])
    if etapes:
        noeuds.append(fil_ld(etapes))
    donnees = ld({"@context": "https://schema.org", "@graph": noeuds}) if noeuds else ""
    analytics = (f'<script defer src="https://cloud.umami.is/script.js" '
                 f'data-website-id="{b.UMAMI_WEBSITE_ID}"></script>' if b.UMAMI_WEBSITE_ID else "")
    js = "".join(f'<script defer src="{ctx.assets[s]}"></script>' for s in ("site.js", *scripts))
    autres = "".join(f'<link rel="alternate" hreflang="{x}" href="{SITE}{u}">\n' for x, u in (versions or {}).items())
    corps = typographie(corps + (f'<div class="ar-sable ar-sable--fil">{fil_ariane(etapes)}</div>' if etapes else ""))
    recherche_cible = "" if 'id="q"' in corps else recherche()
    fin = typographie(fin if fin is not None else pied(chercher=recherche_cible))
    return f"""<!doctype html>
<html lang="{langue}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(complet)}</title>
<meta name="description" content="{e(description)}">
<link rel="canonical" href="{canon}">
{autres}{robots}<meta name="theme-color" content="#ddd9c1" media="(prefers-color-scheme: light)">
<meta name="theme-color" content="#0d1510" media="(prefers-color-scheme: dark)">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="{NOM}">
<meta property="og:title" content="{e(titre)}">
<meta property="og:description" content="{e(description)}">
<meta property="og:url" content="{canon}">
<meta property="og:locale" content="{mots["locale"]}">
<meta property="og:image" content="{SITE}/partage.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{mots["image"]}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<link rel="icon" href="/favicon.ico" sizes="32x32">
<link rel="apple-touch-icon" href="/icone-180.png">
<link rel="preload" href="/fonts/YoungSerif.woff2" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="/fonts/Roboto-var.woff2" as="font" type="font/woff2" crossorigin>
{tete_html}<style>{ctx.css}</style>
{analytics}
{donnees}
</head>
<body>
<a class="ar-saut" href="#main">{mots["contenu"]}</a>
<div class="ar-page{' ar-page--affiche' if affiche else ''}">
{entete or tete(champ, actif)}
<main id="main" tabindex="-1">
{corps}
</main>
{fin}
</div>
<button type="button" id="totop" class="ar-haut-page" aria-label="{mots["haut"]}">{FLECHE_HAUT}</button>
{js}
</body>
</html>
"""


# ---------------------------------------------------------------- morceaux partagés

LEGENDE = """<ul class="ar-legende">
<li><span class="ar-niveau n-haute">Alerte rouge</span> étape bloquée ou interdiction</li>
<li><span class="ar-niveau n-moyenne">Alerte orange</span> un tronçon peut être fermé : lisez l'alerte</li>
<li><span class="ar-niveau n-info">Info</span> bon à savoir avant de partir</li>
</ul>"""

PRUDENCE = ("Une fermeture peut avoir été décidée ce matin, ou nous avoir échappé. "
            "L'arrêté, la page du parc ou la carte de la préfecture font foi : "
            "vérifiez-les avant de partir.")
CHAMP = {"haute": "f-rouge", "moyenne": "f-orange", "info": "f-petrole", "clos": "f-clos"}


def niveau(sev: str) -> str:
    return f'<span class="ar-niveau n-{sev}">{SEV_LABEL[sev]}</span>'


def est_compostelle(c) -> bool:
    return any(s.startswith("Camino") or s in ("GR®65", "GR®653", "GR®655", "GR®654", "GR®78")
               for s in b.sentiers_de(c))


def carte_alerte(ctx, c) -> str:
    """Une alerte dans la liste de l'accueil. Ordre fixé le 17/07/2026 : sentiers, portion,
    alternative, détails, dates. Le texte complet et les sources sont sur la page de l'alerte."""
    r = b.region_de(c)
    portion = texte_nu(c["portion"] or c["zone"])
    affiche = coupe(portion, 210)
    # Ce que la carte n'affiche pas reste trouvable par la recherche (une commune citée
    # en fin de portion, la région, le tracé complet).
    cache = b.fold_txt(" ".join([texte_nu(c["itin"]), r["nom"] if r else "",
                                 "Compostelle" if est_compostelle(c) else "",
                                 portion[len(affiche) - 1:] if affiche != portion else ""]))
    cat = b.categorize(c)
    change = ' <span class="ar-change">changé</span>' if c["cle"] in b.cles_du_jour() else ""
    return f"""<article class="card {sev_de(c)}" data-cat="{cat['slug'] if cat else ''}" data-r="{e(cache)}">
<p class="ar-sentiers">{" ".join(t(x) for x in b.itin_badges(c))}{change}</p>
<h4><a href="{url_alerte(c)}">{t(b.titre_de(c))}</a></h4>
<p>{b.inline(affiche)}</p>
<p class="ar-alt">{t(a.alternative_courte(c, 120))}</p>
<p class="ar-verif">Vérifiée le {balise_date(c['verif'])}</p>
</article>"""


def plaque(ctx, c, sentier="") -> str:
    """Une alerte sur la page de son sentier ou de sa région : le lieu en grand, puis la portion,
    l'alternative et les dates."""
    lieu, phrase = m.decoupe(b.titre_de(c), b.sentiers_de(c))
    noms = "" if sentier else f'<span class="ar-sentiers">{" ".join(t(x) for x in b.itin_badges(c))}</span>'
    q = m.quand(c, date.fromisoformat(ctx.latest), repli=False)
    long = " class=ar-long" if len(lieu) > 26 else ""
    change = '<span class="ar-change">changé</span> ' if c["cle"] in b.cles_du_jour() else ""
    return (f'<li><a href="{url_alerte(c)}">{noms}<b{long}>{t(lieu)}</b>'
            + (f"<span>{t(phrase)}</span>" if phrase else "")
            + f'<span class="ar-alt">{t(a.alternative_courte(c, 100))}</span>'
            f'<span class="ar-verif">{change}{t(m.maj(q)) + ". " if q else ""}Vérifiée le {balise_date(c["verif"])}.</span></a></li>')


def tuile_plaques(ctx, cards, sev, sentier="", suite="") -> str:
    if not cards:
        return ""
    ile = {"haute": "belleile", "moyenne": "ouessant", "info": "guernesey"}[sev]
    n = len(cards)
    ile = "wight" if n > 9 else ile
    noms = {"haute": ("alerte rouge", "alertes rouges"), "moyenne": ("alerte orange", "alertes orange"),
            "info": ("info à savoir", "infos à savoir")}[sev]
    return (f'<section class="ar-bande {CHAMP[sev]}"><div class="ar-compte">{d.galet(ile, str(n))}'
            f'<h2 class="ar-titre">{noms[n > 1]}{suite}</h2></div><ul class="ar-plaques">'
            + "".join(plaque(ctx, c, sentier) for c in cards) + "</ul></section>\n")


def ligne_alerte(c, avec_date=True) -> str:
    sev = sev_de(c)
    if sev == "clos":
        jour, lv = b.date_cloture(c), b.levee_de(c)
        quand = f"rouvert, {date_longue(lv['date'])}" if lv else f"close le {date_longue(jour)}" if jour else "close"
    else:
        quand = f"vérifiée le {date_longue(c['verif'])}"
    fin = f'<span class="quand">{quand}</span>' if avec_date else ""
    pastille = "" if sev == "clos" else niveau(sev) + " "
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
    return (f'<section><h2 class="ar-titre">{intitule}</h2>'
            '<p class="ar-note">Sites officiels et fédérations consultés pour ces alertes.</p>'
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
            corps += f'<h3 class="ar-titre">{titre}</h3><ul class="liste">{li}</ul>'
    return f'<section class="reperes"><h2 class="ar-titre">Avant de partir</h2>{corps}</section>\n'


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
        out.append(f'<li><span class="ar-niveau n-{classe_regle(cls)}">{label}</span> '
                   f'<a href="/bivouac/#{f["ancre"]}">{t(f["nom"])}</a></li>')
    return f'<ul class="liste">{"".join(out)}</ul>'


# ---------------------------------------------------------------- pages

# La position du site, « le réflexe avant de partir », choisie par l'éditeur le 01/01/2027. Le champ
# lexical qui en découle est dans docs/fonctionnement.md (« Les mots du site »).
ACCROCHE = "Sentiers fermés, déviations, bivouac : vérifiez avant de partir"


def page_accueil(ctx) -> str:
    n, nr = len(ctx.actives), len(ctx.rouges)
    ref = date.fromisoformat(ctx.latest)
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
    intro = (f'<div class="ar-intro"><h1 class="ar-titre">{ACCROCHE.replace("vérifiez avant de partir", "<span>vérifiez avant de partir</span>")}</h1><p class="ar-note">'
             f'{nombre(n, "alerte active", "alertes actives")} au {ctx.etat_au()}, chacune avec sa source.</p>'
             f'{recherche()}</div>')
    une, montrees = a.une_accueil(ctx, intro)
    reste = [c for c in ctx.rouges if c not in montrees]
    reste.sort(key=lambda c: 0 if a.place(c) else 1 if (b.sentiers_de(c) or [""])[0] in d.photos() else 2)
    paire, autres = reste[:2], reste[2:]
    tuiles = "".join(a.tuile_rouge(c, ref, "f-foret" if i else "f-rouge") for i, c in enumerate(paire))
    montre = (b.sentiers_de(montrees[0]) or [""])[0] if montrees else ""
    infos = [c for c in ctx.actives if sev_de(c) == "info"]
    rouverts = rouverts_accueil(ctx.levees_recentes(ACCUEIL_ROUVERT)[:6])
    listes = ""
    for sev, ancre, titre in (("haute", "rouges", "Alertes rouges"), ("moyenne", "orange", "Alertes orange"),
                              ("info", "infos", "Infos à savoir avant de partir")):
        lot = [c for c in ctx.actives if sev_de(c) == sev]
        if lot:
            listes += (f'<section class="ar-bande {CHAMP[sev]} groupe" id="{ancre}"><h3 class="ar-titre">{titre}</h3>'
                       '<div class="ar-fiches">' + "\n".join(carte_alerte(ctx, c) for c in lot)
                       + "</div></section>\n")
    corps = f"""{une}
<div class="ar-hors-liste ar-pile">{f'<div class="ar-paire">{tuiles}</div>' if tuiles else ''}{a.autres_rouges(autres)}{a.tuile_orange(ctx, montre)}{a.tuile_infos(len(infos))}</div>
<details class="ar-toutes" id="toutes"><summary><span class="ar-titre">Liste des alertes actives</span><b>{n}</b></summary>
<div class="cats" role="group" aria-label="Filtrer par catégorie">{filtres}</div>
<p id="live" class="ar-cache" role="status" aria-live="polite"></p>
<div id="noresult" class="noresult" hidden><p>Aucune alerte active ne correspond à cette recherche. Cela ne garantit pas que le sentier est ouvert.</p><p id="suggestions"></p></div>
{listes}</details>
<div class="ar-sable ar-hors-liste">
<section id="par-sentier"><h2 class="ar-titre">Votre sentier est-il fermé ?</h2>
<p class="ar-note">Le chiffre est le nombre d'alertes actives. Chaque page garde aussi les alertes closes. <a href="/sentiers/">Tous les sentiers suivis</a>.</p>
{puces_sentiers(ctx)}</section>
<section id="par-region"><h2 class="ar-titre">Sentiers fermés par région et par pays</h2>
{puces_regions(ctx)}</section>
{rouverts}<div class="ar-cote-a-cote"><section><h2 class="ar-titre">D'où viennent les alertes</h2>
<p>Une veille automatisée lit chaque jour les arrêtés des préfectures et des mairies, les pages des parcs, de l'ONF et des comités de la FFRandonnée, et la presse locale. Elle date ce qu'elle trouve et garde le lien vers la source. <a href="/a-propos/">Comment le site fonctionne</a>, <a href="/comment-savoir-si-un-sentier-est-ferme/">comment vérifier soi-même qu'un sentier est ouvert</a>.</p>
{LEGENDE}</section>
<section><h2 class="ar-titre">Bivouac et anciennes alertes</h2>
<p><a href="/bivouac/">Les règles de bivouac de {len(ctx.bivouac)} parcs, réserves et pays</a> sont réunies sur une page. Les alertes closes restent consultables dans <a href="/alertes/">la liste des alertes</a>, et <a href="/rapports/">les rapports quotidiens</a> gardent ce qui a changé jour par jour.</p></section></div></div>"""
    graphe = [
        {"@type": "WebSite", "@id": f"{SITE}/#site", "url": f"{SITE}/", "name": NOM,
         "alternateName": ["Alertes Rando", "alertes-rando.info"], "inLanguage": "fr",
         "description": "Vérifier avant de partir si un grand sentier d'Europe est fermé, dévié "
                        "ou interdit au bivouac, avec la source et la date.",
         "license": LICENCE, "publisher": {"@id": f"{SITE}/#organisation"}},
        ORGANISATION,
        {"@type": "CollectionPage", "@id": f"{SITE}/#page", "url": f"{SITE}/",
         "name": ACCROCHE, "inLanguage": "fr",
         "isPartOf": {"@id": f"{SITE}/#site"}, "dateModified": ctx.latest,
         "isAccessibleForFree": True}]
    return squelette(
        ctx, chemin="/", titre=ACCROCHE,
        description=(f"GR®, Compostelle, grandes traversées : {nombre(n, 'alerte active', 'alertes actives')} "
                     f"au {ctx.etat_au()}, avec la portion fermée, la déviation, la source et la date. Gratuit."),
        corps=corps, actif="liste", graphe=graphe, affiche=True, fin=pied_photo(),
        versions={"fr": "/", "en": "/en/"} if ctx.pages_anglaises else None,
        tete_html=f'<script>{REDIRECTIONS}</script>\n')


# Les vues de l'ancien site vivaient derrière un fragment : ces liens circulent encore.
REDIRECTIONS = ("(function(){var h=location.hash.slice(1),m;if(!h)return;"
                "var v={carte:'/carte/',bivouac:'/bivouac/',apropos:'/a-propos/',"
                "contact:'/a-propos/#contact'}[h];"
                "if(!v&&(m=h.match(/^rapport-(\\d{4}-\\d{2}-\\d{2})$/)))v='/rapports/'+m[1]+'/';"
                "if(!v&&(m=h.match(/^a-([a-z0-9-]+)$/)))v='/alertes/'+m[1]+'/';"
                "if(v)location.replace(v)})();")


SUIVI = re.compile(r"^(?:MAJ |[-*] )?\**(\d{1,2})/(\d{2})(?:/(\d{4}))?\**\s*:\s*(.+)$", re.S)


def suivi(c) -> str:
    """Le suivi daté, le plus récent d'abord. Trois entrées visibles, les autres repliées. Un texte
    qui n'est pas une suite de dates s'affiche tel quel."""
    morceaux = [x.strip() for x in re.split(r"\n\s*\n", c["zone"]) if x.strip()]
    lus = [SUIVI.match(x) for x in morceaux]
    tete_libre = "" if lus and lus[0] else (morceaux[0] if morceaux else "")
    if tete_libre:
        morceaux, lus = morceaux[1:], lus[1:]
    if not lus or not all(lus):
        contenu = b.md_to_html(c["zone"])
        if len(c["zone"]) > 900:
            return f'<details class="ar-plus"><summary>Lire le détail</summary><div class="ar-prose">{contenu}</div></details>'
        return f'<div class="ar-prose">{contenu}</div>'
    li = []
    for x in reversed(lus):
        j, mo, an = int(x[1]), int(x[2]), x[3]
        quand = f"{'1er' if j == 1 else j} {b.MOIS[mo - 1]}{' ' + an if an else ''}" if 0 < mo < 13 else x[1]
        li.append(f"<li><b>{quand}</b>{b.inline(x[4][:1].upper() + x[4][1:])}</li>")
    out = f'<ul class="ar-suivi">{"".join(li[:3])}</ul>'
    if len(li) > 3:
        out += (f'<details class="ar-plus"><summary>{nombre(len(li) - 3, "entrée plus ancienne", "entrées plus anciennes")}'
                f'</summary><ul class="ar-suivi">{"".join(li[3:])}</ul></details>')
    if tete_libre:
        out = f'<div class="ar-prose">{b.md_to_html(tete_libre)}</div>{out}'
    return out


def fin_depassee(c, ctx) -> str:
    """Le site est construit le matin, une interdiction finit parfois à 15 h. site.js montre cette phrase à
    l'heure dite. Elle ne dit jamais « ouvert » : une échéance passée n'est pas une réouverture."""
    fin = m.fin_seche(c)
    if not fin:
        return ""
    heure = f", {fin.hour} h{f' {fin.minute:02d}' if fin.minute else ''}" if (fin.hour, fin.minute) != (23, 59) else ""
    return (f'<p class="ar-texte" data-fin="{fin.isoformat()}" hidden><strong>Fin annoncée dépassée : '
            f"{m.jour(fin.date(), date.fromisoformat(ctx.latest))}{heure}.</strong> Nous n'avons pas encore vérifié si le passage est "
            "rouvert ou si l'interdiction est prolongée. Regardez la source avant de partir.</p>")


def page_alerte(ctx, c) -> str:
    close, sev, titre = b.est_close(c), sev_de(c), b.titre_de(c)
    region, sentiers = b.region_de(c), b.sentiers_de(c)
    champ, lv = CHAMP[sev], b.levee_de(c)
    if lv:
        champ = "f-citron" if c in ctx.levees_recentes() else champ      # plus ancienne, une autre fermeture a pu suivre : pas de vert
        etat = f'<p class="ar-texte"><strong>{t(lv["quoi"])}.</strong> {dit_levee(c)}</p>'
    elif close:
        jour = b.date_cloture(c)
        quand = f"Alerte close le {balise_date(jour)}." if jour else "Alerte close."
        etat = f'<p class="ar-texte"><strong>{quand}</strong> {RAISON_FIN[c["motif_fin"]]} Vérifiez avant de partir.</p>'
    else:
        etat = fin_depassee(c, ctx)
    dates = []
    if c["validite"]:
        v = c["validite"].replace("[CLÔTURÉ]", "").strip()
        dates.append(("Validité", b.inline(v[:1].upper() + v[1:])))
    if balise_date(c["detection"]):
        dates.append(("Détectée le", balise_date(c["detection"])))
    if balise_date(c["verif"]):
        dates.append(("Vérifiée le", balise_date(c["verif"])))
    dl = "".join(f"<div><dt>{k}</dt><dd>{v}</dd></div>" for k, v in dates)
    grandes = "" if close else "".join(
        f"<div><span>{x}</span><b>{y}</b></div>"
        for x, y in m.dates_geantes(c, date.fromisoformat(ctx.latest)))
    grandes = f'<div class="ar-dates">{grandes}</div>' if grandes else ""

    li = [f"<li>{b.inline(p)}</li>" for p in liste_sources(NOTE_DE_VEILLE.sub("", c["source"]))]
    sources = f'<ul class="ar-sources">{"".join(li[:6])}</ul>'
    if len(li) > 6:
        sources += (f'<details class="ar-plus"><summary>{nombre(len(li) - 6, "autre source", "autres sources")}'
                    f'</summary><ul class="ar-sources">{"".join(li[6:])}</ul></details>')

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
        bloc = (f'<section><h2 class="ar-titre">Autres alertes actives : {t(lieu)}</h2>'
                f'{liste_alertes(voisines[:6])}</section>')

    alt_nu = texte_nu(c["alternative"])
    alt_titre, alt_suite = m.alternative_titre(alt_nu)
    if alt_titre == "Alternative" or not alt_suite:      # le texte entier garde ses liens et ses gras
        alt_corps = b.md_to_html(c["alternative"]) if alt_titre == "Alternative" else ""
    else:
        alt_corps = f"<p>{b.inline(alt_suite)}</p>"
        if b.LINK_RE.search(c["alternative"]):
            alt_titre, alt_corps = ("Alternative : aucune connue" if m.sans_alternative(c) else "Alternative"), b.md_to_html(c["alternative"])
    champ_alt = "f-clos" if close else "f-encre" if m.sans_alternative(c) else "f-citron"
    if lv:                                       # plus de détour à proposer : la place sert à dire ce que la fiche ne garantit pas
        champ_alt, alt_titre = "f-encre", "Avant de partir"
        alt_corps = ("<p>Nous ne suivons plus ce passage depuis sa réouverture. Une autre fermeture a pu suivre : une tempête, des travaux, "
                     "l'hiver. Regardez les alertes en cours du sentier et la page du gestionnaire.</p>")
    galet = ("Alerte<br>" + {"haute": "rouge", "moyenne": "orange", "clos": "close"}[sev]) if sev != "info" else "Info"
    if lv:
        j = date.fromisoformat(lv["date"])
        galet = f"Rouvert<br>{'1er' if j.day == 1 else j.day} {MOIS_COURT[j.month - 1]}"

    actions = d.action("/carte/", "Voir la carte") if not close else ""
    for s in sentiers[:3]:
        if s in ctx.url_sentier:
            actions += d.action(ctx.url_sentier[s], t(f"Tout le {s}" if s.startswith("GR") else s))
    if region:
        actions += d.action(f'/regions/{region["slug"]}/', t(f"Sentiers fermés {region['lieu']}"))
    actions += d.action("/a-propos/#contact", "Signaler une erreur ou une réouverture")

    une, carte = a.une_alerte(c, champ, galet, titre)
    pastilles = "".join(f'<a href="{ctx.url_sentier[x]}">{t(x)}</a>' if x in ctx.url_sentier else f"<span>{t(x)}</span>"
                        for x in b.itin_badges(c))
    corps = f"""<article class="ar-pile">
{une}
<div class="ar-deux"><section class="ar-bande {champ} ar-portion"><h2 class="ar-cache">Portion concernée</h2>{etat}{grandes}<div class="ar-prose">{b.md_to_html(c["portion"] or c["zone"])}</div>
<p class="ar-pastilles">{pastilles}</p></section>
<section class="ar-bande {champ_alt} ar-portion"><h2 class="ar-titre">{t(alt_titre)}</h2><div class="ar-prose">{alt_corps}</div></section></div>
<div class="ar-sable"><div class="ar-trio"><section><h2 class="ar-titre">Suivi</h2>{suivi(c)}</section>
<section><h2 class="ar-titre">Sources</h2>{sources}<dl class="ar-dl">{dl}</dl></section>
<nav class="ar-actions" aria-label="Pages liées">{actions}</nav></div>
<p class="ar-note">{"Le trait sur la carte situe la fermeture, il n'en donne pas les limites exactes. " if carte and not close and a.fermee(c) else ""}{PRUDENCE}</p></div>
</article>
{sable(bloc)}"""
    etapes = [("Alertes", "/")]
    page = next((s for s in ctx.pages_sentiers if s["nom"] in sentiers), None)
    if page:
        etapes.append((page["nom"], f"/sentiers/{page['slug']}/"))
    elif region:
        etapes.append((region["nom"], f"/regions/{region['slug']}/"))
    etapes.append((titre, url_alerte(c)))
    verif = f"Vérifiée le {date_longue(c['verif'])}." if date_longue(c["verif"]) else ""
    tete_desc = f"Rouvert le {date_longue(lv['date'])}. " if lv else "Alerte close. " if close else ""
    resume = coupe(texte_nu(c["portion"]), 155 - len(verif) - len(tete_desc) - 1)
    article = {"@type": "Article", "headline": titre, "inLanguage": "fr",
               "url": SITE + url_alerte(c), "mainEntityOfPage": SITE + url_alerte(c),
               "image": f"{SITE}/partage.png", "isAccessibleForFree": True, "license": LICENCE,
               "author": ORGANISATION, "publisher": {"@id": f"{SITE}/#organisation"}}
    for nom, cle in (("datePublished", "detection"), ("dateModified", "verif")):
        x = re.match(r"\d{4}-\d{2}(-\d{2})?", c[cle])
        if x:
            article[nom] = x.group(0)
    if region:
        article["contentLocation"] = {"@type": "Place", "name": region["nom"]}
    return squelette(ctx, chemin=url_alerte(c),
                     titre=f"Rouvert | {titre}" if lv else f"Alerte close | {titre}" if close else titre,
                     description=f"{tete_desc}{resume} {verif}".strip(), corps=corps,
                     etapes=etapes, graphe=[article], og_type="article", champ=champ,
                     noindex=b.est_doublon(c), affiche=carte, fin=pied(carte=carte, chercher=recherche()))


def etat_chiffre(ctx, cards, sujet: str) -> str:
    act = [c for c in cards if not b.est_close(c)]
    if not act:
        # Pas de « vérifié le » ici : sans fiche active, aucune date ne dit quand ce sentier a été relu.
        clos = max((x for x in map(b.date_cloture, cards) if x), default="")
        return (f"<strong>{sujet} : aucune alerte active au {ctx.etat_au()}.</strong> Cela ne veut "
                f"pas dire que tout est ouvert : une fermeture peut ne pas être publiée ou nous "
                f"avoir échappé." + (f" Dernière alerte close le {balise_date(clos)}." if clos else ""))
    tete_act = tri_sev(act)[0]
    r = sum(1 for c in act if sev_de(c) == "haute")
    if len(act) == 1:
        rouge = {"haute": "classée rouge", "moyenne": "classée orange"}.get(sev_de(tete_act), "pour information")
    else:
        rouge = f"dont {nombre(r, 'rouge')}" if r else "aucune n'est rouge"
    return (f"<strong>{sujet} : {nombre(len(act), 'alerte active', 'alertes actives')} au "
            f"{ctx.etat_au()}</strong>, {rouge}. À lire{' d’abord' if len(act) > 1 else ''} : "
            f'<a href="{url_alerte(tete_act)}">{t(b.titre_de(tete_act))}</a>. Dernière vérification le '
            f"{balise_date(modif(act, ctx.latest))}.")


def corps_dossier(ctx, texte, cards, bivouac, liens, reperes=(), sentier="") -> str:
    """Tout ce qui suit la tête d'une page de sentier ou de région."""
    act = tri_sev([c for c in cards if not b.est_close(c)])
    lev = [c for c in ctx.levees_recentes() if c in cards]       # plus ancienne, elle se lit dans les closes avec sa date
    clo = [c for c in cards if b.est_close(c) and c not in lev]
    cote = sentier in d.COTES
    corps = ""
    for sev in ("haute", "moyenne", "info"):
        lot = [c for c in act if sev_de(c) == sev]
        suite = ""
        if cote and len(lot) > 1:
            lot = a.ordre_du_sentier(lot, sentier)
            suite = ",<br>dans l'ordre du sentier" if sum(1 for c in lot if a.place(c, sentier)) > 2 else ""
        corps += tuile_plaques(ctx, lot, sev, sentier, suite)
    corps += tuile_levees(lev)
    texte = f"<p class='ar-chapo'>{texte}</p>".replace("'", '"', 2)
    corps += sable(texte + bloc_reperes(reperes))
    fin = ""
    if clo:
        fin += ('<section><h2 class="ar-titre">Alertes closes</h2><p class="ar-note">Gardées pour '
                "l'historique. Une alerte close ne prouve pas que le sentier est ouvert "
                f"aujourd'hui.</p>{liste_alertes(clo)}</section>\n")
    fin += (bloc_sources(act + lev + clo, intitule="Sites officiels cités par ces alertes") if reperes
            else bloc_sources(act + lev + clo))
    if bivouac:
        fin += ('<section><h2 class="ar-titre">Bivouac : la règle</h2>'
                f"{lignes_bivouac(bivouac)}</section>\n")
    return corps + sable(fin + liens + f'<p class="ar-note">{PRUDENCE}</p>')


def titre_dossier(base: str, n: int) -> str:
    """Titre de région, avec le nombre d'alertes s'il tient dans un résultat Google."""
    if n:
        long = f"{base} ({nombre(n, 'alerte')})"
        if len(long) <= TITRE_MAX:
            return long
    return base


def titre_sentier(s, n: int) -> str:
    """« GR®10 : ouvert ou fermé ? 6 alertes, déviations » : la question telle qu'on la tape."""
    base = f"{s['nom']} : {s['question']}"
    suites = ((f"{nombre(n, 'alerte')}, déviations", nombre(n, "alerte")) if n
              else ("Alertes et déviations", "Alertes"))
    for suite in suites:
        if len(f"{base} {suite}") <= TITRE_MAX:
            return f"{base} {suite}"
    return base


def resume_sentier(ctx, s, n: int, total: int) -> str:
    """Description d'une page de sentier : la réponse courte à la question du titre."""
    tete_desc = f"{s['nom']} {s['question']}"
    if n:
        return (f"{tete_desc} {nombre(n, 'alerte active', 'alertes actives')} au {ctx.etat_au()} : "
                f"portion fermée, déviation, source et date de vérification.")
    return (f"{tete_desc} Aucune alerte active au {ctx.etat_au()}, mais ce n'est pas une preuve "
            f"d'ouverture. Où vérifier, et {nombre(total, 'alerte passée', 'alertes passées')}.")


def resume_dossier(ctx, sujet: str, n: int, total: int) -> str:
    """Description d'une page de région."""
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
        liens = ('<section><h2 class="ar-titre">Par région traversée</h2>'
                 f"{puces_regions(ctx, regions)}</section>\n")
    chemin = f"/sentiers/{s['slug']}/"
    en = next((anglais.url_page(p) for p in ctx.pages_anglaises if p["sentier"] == s["nom"]), "")
    vers_en = f'<p class="ar-note"><a href="{en}" hreflang="en" lang="en">Read this page in English</a></p>' if en else ""
    une, carte = a.une_sentier(ctx, s, [c for c in cards if not b.est_close(c)],
                               t(f"{s['titre']} : {s['question']}"),
                               f'<p class="ar-texte">{etat_chiffre(ctx, cards, s["nom"])}</p>{vers_en}')
    corps = une + corps_dossier(ctx, t(s["descriptif"]), cards, biv, liens,
                                ctx.reperes.get(s["slug"], []), s["nom"])
    return squelette(
        ctx, chemin=chemin, titre=titre_sentier(s, n),
        description=resume_sentier(ctx, s, n, len(cards)),
        corps=corps, actif="sentiers", affiche=carte, versions={"fr": chemin, "en": en} if en else None,
        fin=pied(d.action("/carte/", "Voir la carte des alertes"), carte, recherche()),
        etapes=[("Alertes", "/"), ("Sentiers", "/sentiers/"), (s["nom"], chemin)],
        graphe=[{"@type": "CollectionPage", "name": f"{s['titre']} : {s['question']}",
                 "url": SITE + chemin, "inLanguage": "fr", "isAccessibleForFree": True,
                 "dateModified": modif_sentier(ctx, s)}])


def galet_compte(n: int, ile="reunion") -> str:
    return d.galet(ile, f"<b>{n}</b>{'alertes' if n > 1 else 'alerte'}", "ar-galet--nb")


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
        liens = ('<section><h2 class="ar-titre">Itinéraires suivis</h2>'
                 + puces([(s, ctx.url_sentier[s], compte_actives(ctx.par_sentier[s]))
                          for s in noms]) + "</section>\n")
    chemin = f"/regions/{r['slug']}/"
    h1 = f"Sentiers fermés et déviations {r['lieu']}"
    corps = (tuile_titre("f-jaune", h1, etat_chiffre(ctx, cards, r["nom"]), galet_compte(n))
             + corps_dossier(ctx, "Fermetures, déviations et règles d'accès relevées sur les itinéraires "
                             "suivis, avec la date de vérification et la source de chaque alerte.",
                             cards, biv, liens))
    return squelette(
        ctx, chemin=chemin, titre=titre_dossier(f"Sentiers fermés {r['lieu']}", n),
        description=resume_dossier(ctx, f"Sentiers fermés {r['lieu']}", n, len(cards)),
        corps=corps, fin=pied(d.action("/carte/", "Voir la carte des alertes"), False, recherche()),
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
    tuile = tuile_titre("f-jaune", "GR®, Compostelle, grandes traversées : votre sentier est-il fermé ?",
                        "Choisissez un itinéraire pour voir ses portions fermées, ses déviations et les alertes "
                        f"passées. Le chiffre est le nombre d'alertes actives au {ctx.etat_au()}.",
                        d.galet("majorque", f"<b>{len(ctx.pages_sentiers)}</b>sentiers", "ar-galet--nb"))
    lignes = "".join(f'<li><a href="{ctx.url_sentier[s["nom"]]}"><span>{t(s["nom"])}</span>'
                     f'<span>{compte_actives(ctx.par_sentier[s["nom"]])}</span></a></li>' for s in ctx.pages_sentiers)
    corps = f"""{tuile}<section class="ar-bande f-foret ar-portion"><h2 class="ar-cache">Les sentiers suivis</h2><ul class="ar-comptes ar-comptes--3">{lignes}</ul></section>
<div class="ar-sable">
<p class="ar-note">Un itinéraire absent de cette page n'a pas d'alerte au registre. Cela ne garantit pas qu'il est ouvert.</p>
<section><h2 class="ar-titre">Autres itinéraires touchés par une alerte</h2><ul class="liste">{li}</ul></section>
<section><h2 class="ar-titre">Par région et par pays</h2>{puces_regions(ctx)}</section></div>"""
    return squelette(ctx, chemin="/sentiers/", titre="GR®, Compostelle, Europe : votre sentier est-il fermé ?",
                     description=("GR®10, GR®20, GR®34, Tour du Mont-Blanc, Compostelle : vérifiez votre "
                                  "itinéraire avant de partir, avec les portions fermées, les déviations "
                                  "et leur source."),
                     corps=corps, actif="sentiers",
                     etapes=[("Alertes", "/"), ("Sentiers", "/sentiers/")])


def page_index_regions(ctx) -> str:
    pays = OrderedDict()
    for r in ctx.pages_regions:
        pays.setdefault("France" if r["pays"] == "France" else "Europe", []).append(r)
    blocs = "".join(f'<section><h2 class="ar-titre">{p}</h2>{puces_regions(ctx, rs)}</section>'
                    for p, rs in pays.items())
    corps = tuile_titre("f-jaune", "Sentiers fermés par région et par pays",
                        f"Le chiffre est le nombre d'alertes actives au {ctx.etat_au()}. La "
                        '<a href="/carte/">carte</a> montre les mêmes alertes zone par zone.',
                        d.galet("tenerife", f"<b>{len(ctx.pages_regions)}</b>régions<br>et pays", "ar-galet--nb")) + sable(blocs)
    return squelette(ctx, chemin="/regions/", titre="Sentiers fermés par région et par pays",
                     description=("Bretagne, Pyrénées, Écrins, Corse, La Réunion, Suisse, Dolomites, "
                                  "Espagne : les sentiers fermés et les déviations, région par région."),
                     corps=corps, etapes=[("Alertes", "/"), ("Régions", "/regions/")])


def page_index_alertes(ctx) -> str:
    blocs = []
    for r in ctx.pages_regions:
        act = tri_sev([c for c in ctx.par_region[r["slug"]] if not b.est_close(c)])
        if act:
            blocs.append(f'<h3 class="ar-titre">{t(r["nom"])}</h3>{liste_alertes(act)}')
    mois = OrderedDict()
    for c in ctx.closes:
        iso = b.date_cloture(c) or c["verif"][:10]
        mois.setdefault(iso[:7], []).append(c)
    closes = "".join(f'<h3 class="ar-titre">Closes en {date_longue(m)}</h3>{liste_alertes(cs)}'
                     for m, cs in mois.items())
    tuile = tuile_titre("f-jaune", "Liste des alertes, actives et closes",
                        f"{len(ctx.actives)} alertes actives et {len(ctx.closes)} alertes closes au "
                        f"{ctx.etat_au()}, dont {len(ctx.levees)} avec une <a href=\"/reouvertures/\">réouverture écrite par une source</a>. La veille a commencé en juillet 2026.", galet_compte(len(ctx.actives) + len(ctx.closes)))
    corps = f"""{tuile}<div class="ar-sable"><section><h2 class="ar-titre">Alertes actives, par région</h2>{"".join(blocs)}</section>
<section><h2 class="ar-titre">Alertes closes</h2>{closes}</section></div>"""
    return squelette(ctx, chemin="/alertes/", titre="Liste des alertes par région, actives et closes",
                     description=(f"Sentiers fermés et déviations : {len(ctx.actives)} alertes actives par région et "
                                  f"{len(ctx.closes)} alertes closes depuis juillet 2026, avec leur date "
                                  f"et leur source."),
                     corps=corps, etapes=[("Alertes", "/"), ("Liste des alertes", "/alertes/")])


def page_reouvertures(ctx) -> str:
    n = len(ctx.levees)
    depuis = (date.fromisoformat(ctx.latest) - timedelta(days=RECENT)).isoformat()
    recentes = ctx.levees_recentes()
    bandes = tuile_levees(recentes, "Ces deux derniers mois") + tuile_levees(ctx.levees[len(recentes):], "Avant")
    echues = [c for c in ctx.closes if c["motif_fin"] in ("date-passee", "avis-retire") and (b.date_cloture(c) or "") >= depuis]
    tuile = tuile_titre("f-jaune", "Sentiers rouverts et interdictions levées",
                        f"{nombre(n, 'réouverture')} depuis {date_longue(min(b.levee_de(c)['date'] for c in ctx.levees)[:7])}, chacune avec la source qui l'écrit et sa date. "
                        "Une autre fermeture a pu suivre : regardez la page du sentier avant de partir.",
                        d.galet("majorque", f"<b>{n}</b>rouverts" if n > 1 else f"<b>{n}</b>rouvert", "ar-galet--nb"))
    suite = ""
    if echues:
        suite = ('<section><h2 class="ar-titre">Date de fin passée, réouverture non écrite</h2><p class="ar-note">Ces fermetures sont '
                 "arrivées à leur terme, ou l'avis a été retiré. Personne n'a écrit que le passage est rouvert.</p>"
                 f"{liste_alertes(echues)}</section>")
    suite += ('<section><h2 class="ar-titre">Un sentier a rouvert et nous l\'affichons fermé ?</h2><p>Beaucoup de communes ferment un '
              'sentier par arrêté et le rouvrent sans le publier. <a href="/a-propos/#contact">Dites-le-nous</a>, avec un lien si vous '
              "en avez un : nous vérifions auprès de la source avant de changer la fiche.</p></section>")
    return squelette(ctx, chemin="/reouvertures/", titre="Sentiers rouverts et interdictions levées",
                     description=("Sentiers de randonnée rouverts et interdictions levées en France et en Europe : le passage, la date "
                                  "et l'organisme qui l'écrit."),
                     corps=tuile + bandes + sable(suite), etapes=[("Alertes", "/"), ("Réouvertures", "/reouvertures/")])


def page_carte(ctx) -> str:
    donnees = (json.dumps(ctx.zones, ensure_ascii=False, separators=(",", ":"))
               .replace("<", "\\u003c"))
    li = "".join(
        f'<li><strong>{t(z["nom"])}</strong><ul class="liste">'
        + "".join(ligne_alerte(ctx.par_cle[a["cle"]], avec_date=False) for a in z["alertes"])
        + "</ul></li>" for z in ctx.zones)
    tuile = tuile_titre("f-foret", "Carte des sentiers fermés et des alertes rando",
                        "Un repère par zone touchée par au moins une alerte active. Il marque le centre "
                        "indicatif de la zone (département, massif ou région), pas l'endroit exact de la fermeture.",
                        d.galet("wight", f"<b>{len(ctx.zones)}</b>{'zones' if len(ctx.zones) > 1 else 'zone'}", "ar-galet--nb"))
    corps = f"""{tuile}<div id="carte-map" class="carte-map" role="application" aria-label="Carte des zones en alerte active"></div>
<div class="ar-sable"><p class="carte-compte" id="carte-compte">{nombre(len(ctx.zones), 'zone')} en alerte active.</p>
{LEGENDE}
<section><h2 class="ar-titre">Les mêmes alertes, en liste</h2><ul class="zones">{li}</ul></section>
<p class="ar-note">Fond cartographique &copy; les contributeurs <a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>.</p></div>
<script type="application/json" id="zones">{donnees}</script>"""
    return squelette(
        ctx, chemin="/carte/", titre="Carte des sentiers fermés en France et en Europe",
        description=(f"{len(ctx.zones)} zones en alerte active au {ctx.etat_au()} sur la carte : "
                     f"sentiers fermés, déviations et interdictions d'accès, avec le lien vers "
                     f"chaque alerte."),
        corps=corps, actif="carte", champ="f-foret", scripts=("carte.js",),
        tete_html=(f'<link rel="stylesheet" href="{b.LEAFLET_CSS_URL}" '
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
    notes = f"<p>{b.inline(notes)}</p>" if notes else ""
    sentiers = (f'{b.inline(f["sentiers"])}. ' if f["sentiers"] else "")
    return f"""<article class="card bcard" id="{f['ancre']}" data-r="{e(cle)}" data-regle="{f['regle']}">
<p class="ar-sentiers"><span class="ar-niveau n-{classe_regle(cls)}">{label}</span> {t(TYPES_BIVOUAC.get(f["type"], f["type"]))}</p>
<h3>{b.inline(f["nom"])}</h3>
<p>{hyp}{b.inline(f["conditions"])}</p>
<p><b>Feux :</b> {b.inline(f["feu"] or "non précisé")}</p>
{notes}
<p class="ar-verif">{sentiers}Vérifié le {balise_date(f["date_verif"])}. Source : <a href="{e(src)}" target="_blank" rel="noopener">{e(hote)}</a></p>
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
                     "puces")
    blocs = "".join(
        f'<section class="groupe" id="pays-{p.lower()}"><h2 class="ar-titre">Bivouac : '
        f'{PAYS_NOMS.get(p, p)}</h2><div class="ar-fiches">'
        + "\n".join(fiche_bivouac(f) for f in fs) + "</div></section>" for p, fs in pays.items())
    n, dernier = len(ctx.bivouac), max(f["date_verif"] for f in ctx.bivouac)
    tuile = tuile_titre(
        "f-foret", "Bivouac autorisé ou interdit ? Règles par parc et par pays",
        f"{n} parcs, réserves et pays, avec la règle, les horaires, les feux et la source officielle. "
        f"{compte.get('interdit', 0)} fiches indiquent une interdiction, {compte.get('tolere', 0)} une "
        f"tolérance sous conditions, {compte.get('autorise', 0)} une autorisation.",
        d.galet("gomera", f"<b>{n}</b>règles", "ar-galet--nb"), recherche(bivouac=True))
    corps = f"""{tuile}<div class="ar-sable">
<p class="ar-note">Les règles changent par arrêté : la source officielle fait foi. Une alerte active peut durcir une règle pour quelques semaines, voir <a href="/">la liste des alertes</a>.</p>
{sommaire}
<div class="cats" role="group" aria-label="Filtrer par règle">{filtres}</div>
<p id="live" class="ar-cache" role="status" aria-live="polite"></p>
<div id="noresult" class="noresult" hidden><p>Aucune fiche pour cette recherche.</p></div>
{blocs}</div>"""
    return squelette(ctx, chemin="/bivouac/",
                     titre="Bivouac autorisé ou interdit ? Règles par parc et pays",
                     description=(f"Bivouac autorisé, toléré ou interdit : les règles de {n} parcs, "
                                  f"réserves et pays d'Europe, avec horaires, feux et source. "
                                  f"Dernière vérification : {b.fr_date(dernier)}."),
                     corps=corps, actif="bivouac", champ="f-foret",
                     etapes=[("Alertes", "/"), ("Bivouac", "/bivouac/")])


def page_index_rapports(ctx) -> str:
    mois = OrderedDict()
    for iso, _ in ctx.digests:
        mois.setdefault(iso[:7], []).append(iso)
    blocs = "".join(
        f'<h2 class="ar-titre">{date_longue(m).capitalize()}</h2>'
        + puces([(b.fr_date(i, court=True), f"/rapports/{i}/", 0) for i in jours])
        for m, jours in mois.items())
    corps = tuile_titre("f-petrole", "Rapports quotidiens de la veille",
                        f"{len(ctx.digests)} rapports depuis le {b.fr_date(ctx.digests[-1][0])}. Chacun dit ce qui "
                        "est nouveau, ce qui a changé et ce qui a été levé ce jour-là.",
                        d.galet("minorque", f"<b>{len(ctx.digests)}</b>rapports", "ar-galet--nb")) + sable(blocs)
    return squelette(ctx, chemin="/rapports/", titre="Rapports quotidiens sur l'état des sentiers",
                     description=(f"{len(ctx.digests)} rapports de veille : les fermetures, déviations et "
                                  f"réouvertures de sentiers relevées jour par jour depuis juillet 2026."),
                     corps=corps, champ="f-petrole", etapes=[("Alertes", "/"), ("Rapports", "/rapports/")])


def page_rapport(ctx, i: int) -> str:
    iso, md = ctx.digests[i]
    corps = b.md_to_html(md)

    # Le rapport cite les alertes par leur clé technique : on la remplace par un lien titré.
    def lien(x):
        c = ctx.par_cle.get(html.unescape(x.group(1)))
        return (f'<a href="{url_alerte(c)}">{t(b.titre_de(c))}</a>' if c else x.group(0))
    corps = re.sub(r"<code>([^<]+\|[^<]+)</code>", lien, corps)
    corps = re.sub(r"\((HAUTE|MOYENNE|INFO)\)", lambda x: (
        niveau(x.group(1).lower())), corps)
    voisins = []
    if i + 1 < len(ctx.digests):
        p = ctx.digests[i + 1][0]
        voisins.append(f'<li><a rel="prev" href="/rapports/{p}/">Rapport du {b.fr_date(p)}</a></li>')
    if i > 0:
        s = ctx.digests[i - 1][0]
        voisins.append(f'<li><a rel="next" href="/rapports/{s}/">Rapport du {b.fr_date(s)}</a></li>')
    chemin = f"/rapports/{iso}/"
    corps = (tuile_titre("f-petrole", f"Rapport du {b.fr_date(iso)}",
                         "Ce rapport décrit la situation de ce jour-là. Pour l'état actuel, voir "
                         '<a href="/">les alertes actives</a>.')
             + sable(f'<article class="ar-prose ar-rapport">{corps}</article>'
                     f'<nav aria-label="Autres rapports"><ul class="puces">{"".join(voisins)}</ul></nav>'))
    # Pages datées et très proches les unes des autres : utiles au lecteur, sans valeur propre
    # dans un moteur. Elles restent hors index et laissent la place aux pages d'alerte.
    return squelette(ctx, chemin=chemin, titre=f"Rapport du {b.fr_date(iso)}",
                     description=f"État des sentiers et alertes de randonnée relevés le {b.fr_date(iso)}.",
                     corps=corps, noindex=True, og_type="article", champ="f-petrole",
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
    tuile = tuile_titre("f-citron", "Comment savoir si un sentier est fermé ?")
    corps = f"""{tuile}<div class="ar-sable"><article class="ar-prose">
<p class="ar-chapo"><strong>À notre connaissance, aucune liste nationale ne recense les sentiers fermés.</strong> Cherchez dans cet ordre : la carte de la préfecture en période de risque d'incendie, la page du parc national, le comité départemental de la FFRandonnée, puis la mairie. Les panneaux posés sur place l'emportent sur tout ce que vous avez lu.</p>
<h2 class="ar-titre">Qui peut fermer un sentier</h2>
<p>Le maire, au titre de la sécurité dans sa commune, et le préfet peuvent réglementer la circulation sur un itinéraire et l'interdire, pour un temps ou sans limite de durée. La {savoie} (octobre 2022) cite la chute d'arbres après une tempête et l'éboulement. La décision s'affiche en mairie et à l'entrée du sentier.</p>
<p>À La Réunion, l'ONF propose la fermeture et le préfet la décide par arrêté. Une carte de l'ONF montre les sentiers ouverts et fermés, d'après la {reunion} (décembre 2025). Voir les {region('la-reunion', 'sentiers fermés à La Réunion')}.</p>
<h2 class="ar-titre">En été : la carte des massifs, la veille au soir</h2>
<p>Dans le Midi, l'accès aux massifs forestiers dépend du risque d'incendie du jour. La préfecture publie la carte la veille, vers 18 h.</p>
<ul>
<li>Bouches-du-Rhône : du 1er juin au 30 septembre, un massif en rouge est fermé, d'après le {calanques} (juin 2025). Voir {region('bouches-du-rhone', 'Calanques et Sainte-Victoire')}.</li>
<li>Gard : du 15 juin au 15 septembre, la présence dans les massifs est interdite quand la zone est en risque rouge, d'après la {gard}. Les accès ne sont pas barrés : l'absence de barrière ne veut rien dire. Voir {region('gard-lozere-cevennes', 'Gard, Lozère et Cévennes')}.</li>
<li>Var, Vaucluse, Alpes-Maritimes, Hérault, Aude, Pyrénées-Orientales et Corse ont aussi leur carte ou leur arrêté. {feux} en tient la liste.</li>
</ul>
<p>Entrer dans un massif fermé coûte en général 135 €, selon {feux} (juillet 2026).</p>
<h2 class="ar-titre">Sur le littoral et les GR® : le comité départemental</h2>
<p>Les {bretagne} publient les fermetures et les déviations de leur territoire. Sur la côte, c'est souvent la seule annonce en ligne. Voir <a href="{ctx.url_sentier.get('GR®34', '/sentiers/')}">les fermetures du GR®34</a> et <a href="{ctx.url_sentier.get('GR®21', '/sentiers/')}">du GR®21</a>.</p>
<h2 class="ar-titre">En montagne : la page du parc</h2>
<p>Le {mercantour} tient une page sur l'état de ses sentiers. Les parcs des Écrins et des Pyrénées annoncent leurs fermetures dans leurs actualités. En hiver, une page de parc décrit souvent l'état d'été : appelez la maison du parc ou l'office de tourisme. Voir {region('alpes-maritimes-mercantour', 'Mercantour')}, {region('ecrins-hautes-alpes', 'Écrins')} et {region('pyrenees', 'Pyrénées')}.</p>
<h2 class="ar-titre">À l'étranger</h2>
<p>En Suisse, l'office fédéral des routes et Suisse Rando publient les fermetures et les déviations de chemins, avec leur tracé. Voir {region('suisse', 'les sentiers fermés en Suisse')}. En Espagne et en Italie, l'information se trouve surtout dans les communes, les parcs et la presse régionale. Voir {region('espagne', 'Espagne')}, {region('dolomites-frioul', 'Dolomites')} et {region('italie', 'reste de l&#39;Italie')}.</p>
<h2 class="ar-titre">Lire une annonce sans se tromper</h2>
<ul>
<li>Regardez l'année. Les préfectures gardent en ligne les communiqués des étés passés.</li>
<li>« Jusqu'à nouvel ordre » veut dire que la fermeture dure tant qu'aucun texte ne la lève, même des mois plus tard.</li>
<li>L'absence d'annonce ne prouve pas que le sentier est ouvert.</li>
<li>Une déviation balisée vaut mieux qu'un contournement trouvé sur une carte : elle est tracée par ceux qui gèrent le sentier.</li>
</ul>
<h2 class="ar-titre">Signaler un sentier impraticable</h2>
<p>{suricate} reçoit les signalements de balisage manquant, de passerelle cassée ou de sentier effondré, et les transmet aux fédérations, aux départements et aux services de l'État. Vous pouvez aussi <a href="/a-propos/#contact">nous écrire</a> : chaque signalement est vérifié avant d'être publié.</p>
<h2 class="ar-titre">Ce que fait ce site</h2>
<p>Alertes-Rando.info lit ces sources chaque jour et les réunit : <a href="/">{len(ctx.actives)} alertes actives</a> au {ctx.etat_au()}, <a href="/sentiers/">par sentier</a>, <a href="/regions/">par région</a> ou <a href="/carte/">sur la carte</a>. C'est gratuit et sans compte. La source officielle garde toujours le dernier mot.</p>
<p class="ar-note">Pages citées lues le {balise_date(GUIDE_LU)}.</p>
</article></div>"""
    chemin = "/comment-savoir-si-un-sentier-est-ferme/"
    titre = "Comment savoir si un sentier est fermé ?"
    return squelette(
        ctx, chemin=chemin, titre=titre,
        description=("Préfecture, mairie, parc national, FFRandonnée : qui ferme un sentier, où c'est "
                     "annoncé, à quelle heure sort la carte des massifs et comment lire un arrêté."),
        corps=corps, og_type="article", champ="f-citron",
        etapes=[("Alertes", "/"), ("Savoir si un sentier est fermé", chemin)],
        graphe=[{"@type": "Article", "headline": titre, "inLanguage": "fr", "url": SITE + chemin,
                 "mainEntityOfPage": SITE + chemin, "image": f"{SITE}/partage.png",
                 "datePublished": GUIDE_LU, "dateModified": GUIDE_LU, "isAccessibleForFree": True,
                 "author": ORGANISATION, "publisher": {"@id": f"{SITE}/#organisation"}}])


def page_apropos(ctx) -> str:
    tuile = tuile_titre("f-petrole", "À propos d'Alertes-Rando.info", signe=d.galet(
        "gomera", f"<b>{len(ctx.actives)}</b>alertes<br>actives", "ar-galet--nb"))
    corps = f"""{tuile}<div class="ar-sable"><div class="ar-cote-a-cote"><div class="ar-prose">
<p>Alertes-Rando.info part d'une difficulté que connaissent les marcheurs au long cours : l'information est éparpillée. Un massif fermé par arrêté préfectoral en plein été, un tronçon de GR® dévié après un éboulement, un refuge qui n'accueille plus, un bivouac soudain réglementé… Ces décisions sont bel et bien publiées, mais elles dorment dans des PDF de préfectures, des communiqués de parcs nationaux, des pages de fédérations et des articles de presse locale. Personne ne les rassemblait, et la fermeture se découvrait au pied du panneau, sac sur le dos.</p>
<p>Alertes-Rando fait cette collecte à votre place. Chaque matin, une veille automatisée parcourt les sources officielles et la presse locale sur les grands itinéraires (GR® français, chemins de Compostelle, grandes traversées européennes), puis recoupe et date ce qu'elle trouve avant de le hiérarchiser : <strong>rouge</strong> pour une étape bloquée ou une interdiction, <strong>orange</strong> quand un tronçon peut être fermé ou dévié, à lire avant de partir, <strong>info</strong> pour ce qui est bon à savoir. Chaque alerte indique la portion concernée, une alternative quand elle existe, et les sources pour vérifier par vous-même.</p>
</div><div class="ar-prose">
<h2 class="ar-titre">Comment lire une alerte</h2>
<ul>
<li><strong>Vérifiée le</strong> est la date à laquelle la veille a relu la source ou cherché du nouveau. Les alertes rouges sont relues presque tous les jours, les autres moins souvent, selon leur gravité et la saison.</li>
<li><strong>[HYPOTHÈSE]</strong> marque ce qu'aucune source ne confirme encore.</li>
<li><strong>Alerte close</strong> veut dire que la fermeture est levée, périmée, ou que plus aucune source ne la confirme. La page reste en ligne avec sa date de clôture.</li>
</ul>
<h2 class="ar-titre">Ce que le site contient</h2>
<p>{len(ctx.actives)} alertes actives et {len(ctx.closes)} alertes closes au {ctx.etat_au()}, <a href="/rapports/">{len(ctx.digests)} rapports quotidiens</a> et <a href="/bivouac/">les règles de bivouac de {len(ctx.bivouac)} parcs, réserves et pays</a>. Tout est gratuit, sans compte et sans publicité. La mesure d'audience ne dépose aucun cookie.</p>
<p class="ar-note">Ce site aide à préparer, il ne remplace jamais la source officielle. Avant de partir, vérifiez l'arrêté, la carte préfectorale ou la page du parc : elles seules font foi. <a href="/comment-savoir-si-un-sentier-est-ferme/">Où les trouver</a>.</p>
</div></div>
<section class="ar-bande f-jaune ar-portion ar-contact" id="contact">
<h2 class="ar-titre">Nous écrire</h2>
<p class="ar-note">Vous avez croisé une déviation sur le terrain, ou repéré une fermeture que nous avons manquée ? Vous avez vu une erreur à signaler ? Les retours de marcheurs corrigent cette veille, et c'est ce qui la rend fiable.</p>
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
<p class="ar-note">Votre adresse ne sert qu'à vous répondre. Le message transite par le service FormSubmit, qui nous le fait parvenir par e-mail. Ce site ne le stocke pas, ne le transmet à personne et ne l'utilise à aucune autre fin.</p>
</section>
<div class="ar-trio"><div class="ar-prose"><h2 class="ar-titre" id="reutiliser">Réutiliser les alertes</h2>
<p>Vous tenez un gîte, un blog ou le site d'un comité ? Les alertes et les règles de bivouac se reprennent gratuitement, sous licence <a href="{LICENCE}deed.fr" target="_blank" rel="noopener license">CC BY 4.0</a>. La condition : citer Alertes-Rando.info avec un lien vers la page reprise.</p>
<p>Une alerte copiée vieillit : reprenez aussi sa date de vérification. La licence ne couvre ni les extraits des sources citées, ni les photos, ni les fonds de carte.</p>
</div><div class="ar-prose">
<h2 class="ar-titre">Cartes, photos et caractères</h2>
<p>Sur les cartes dessinées, le pointillé est le sentier, le trait plein est la partie fermée et un gros point est une alerte orange. Le tracé est indicatif : il suit la côte et situe l'alerte dans sa commune, il ne remplace ni une carte ni le balisage.</p>
<p>Traits de côte : © les contributeurs d'<a href="https://www.openstreetmap.org/copyright" target="_blank" rel="noopener">OpenStreetMap</a>, licence ODbL. Lieux : <a href="https://www.geonames.org/" target="_blank" rel="noopener">GeoNames</a>, licence CC BY 4.0, et contours des communes de l'IGN et de l'INSEE. Caractères : Young Serif, National Park et Roboto, sous licence libre. Photos : Alertes-Rando.info.</p>
</div><div class="ar-prose ar-mentions">
<h2 class="ar-titre" id="mentions-legales">Mentions légales</h2>
<ul>
<li><strong>Éditeur</strong> : {b.EDITEUR}.</li>
<li><strong>Contact</strong> : <a href="mailto:contact@alertes-rando.info">contact@alertes-rando.info</a>.</li>
<li><strong>Hébergeur</strong> : GitHub, Inc. (GitHub Pages), 88 Colin P. Kelly Jr. St., San Francisco, CA 94107, États-Unis.</li>
</ul>
</div></div></div>"""
    return squelette(ctx, chemin="/a-propos/", titre="À propos et contact",
                     description=("Qui lit les arrêtés à votre place : comment Alertes-Rando.info relève, "
                                  "date et source les fermetures de sentiers, et comment nous écrire."),
                     corps=corps, actif="apropos", champ="f-petrole",
                     etapes=[("Alertes", "/"), ("À propos", "/a-propos/")],
                     graphe=[{"@type": "AboutPage", "url": f"{SITE}/a-propos/", "inLanguage": "fr",
                              "name": "À propos d'Alertes-Rando.info", "about": ORGANISATION}])


def page_404(ctx) -> str:
    corps = tuile_titre(
        "f-encre", "Cette page n'existe pas",
        "L'adresse a peut-être été mal recopiée. Les alertes closes ne sont jamais supprimées : "
        'cherchez-la dans <a href="/alertes/">la liste des alertes</a>.',
        d.galet("gomera", "<b>404</b>", "ar-galet--nb")) + sable(
        f'{puces_sentiers(ctx)}<p><a href="/">Voir les {len(ctx.actives)} alertes actives</a></p>')
    return squelette(ctx, chemin="/404.html", titre="Page introuvable",
                     description="Cette page n'existe pas ou n'existe plus.", corps=corps, noindex=True, champ="f-encre")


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
    for dossier, motif in (("fonts", "*.woff2"), ("photos", "*.webp")):
        for p in sorted((STATIQUE.parent / dossier).glob(motif)):
            contenus[f"{dossier}/{p.name}"] = p.read_bytes()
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
    for x in anglais.pages_du_site(ctx):
        pose(*x)
    pose("/regions/", page_index_regions(ctx), ctx.latest)
    for r in ctx.pages_regions:
        pose(f"/regions/{r['slug']}/", page_region(ctx, r),
             modif(ctx.par_region[r["slug"]], ctx.latest))
    pose("/alertes/", page_index_alertes(ctx), ctx.latest)
    pose("/reouvertures/", page_reouvertures(ctx), ctx.latest)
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
