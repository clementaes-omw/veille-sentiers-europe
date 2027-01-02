#!/usr/bin/env python3
"""
Générateur du site Alertes-Rando.info : registre d'alertes → site statique multi-pages.

Lit les livrables de la veille (livrables/) :
  - alertes/*.md            le registre, une alerte par fichier
  - digest_AAAA-MM-JJ.md    un rapport par jour
et les tables de referentiel/ (bivouac, zones, régions, pages de sentiers), puis écrit
le site dans _site/ : accueil, une page par alerte, par sentier et par région, carte,
bivouac, rapports, guide, à propos, sitemap.xml et robots.txt.

Ce fichier porte les DONNÉES (lecture, résolution des zones, contrôle qualité) et
l'orchestration. Le HTML est dans site/pages.py, les CSS et JS dans site/statique/.

Sans dépendance. Usage : python3 site/build_site.py
Codes retour : 0 site écrit, 2 contrôle qualité en échec (rien n'est écrit).
"""
import csv
import html
import json
import re
import shutil
import subprocess
import sys
import unicodedata
from datetime import date
from pathlib import Path

HERE = Path(__file__).resolve().parent
LIVRABLES = HERE.parent / "livrables"
OUT = HERE.parent / "_site"          # dossier publié, reconstruit à chaque build
# Analytics (Umami Cloud, sans cookies — pas de bannière RGPD nécessaire).
# Renseigner le website ID fourni par cloud.umami.is pour activer ; vide = pas de script.
UMAMI_WEBSITE_ID = "135c550a-aa46-47be-9e60-f5b5c936eb52"
# Formulaire de contact — le site est statique (Pages), il faut un relais pour recevoir.
# On utilise l'IDENTIFIANT FormSubmit et non l'adresse e-mail : celle-ci n'apparaît donc
# nulle part dans le HTML public, hors de portée des robots à spam (c'est tout l'intérêt
# du formulaire face à un lien mailto). Le jeton est public par conception — il ne permet
# que d'envoyer un message vers la boîte, jamais de la lire ni de découvrir l'adresse.
# Formulaire activé le 2026-07-26 (destination : contact@alertes-rando.info).
FORM_ENDPOINT = "https://formsubmit.co/75c4f4f7d26954df26f9d870cfeb0c82"

CATEGORIES = json.loads(
    (HERE.parent / "referentiel" / "categories.json").read_text(encoding="utf-8"))["categories"]


def fold_txt(s: str) -> str:
    s = unicodedata.normalize("NFD", s)
    return "".join(ch for ch in s if not unicodedata.combining(ch)).lower()


def categorize(c):
    """Catégorie d'une alerte = 1re catégorie dont un mot-clé matche le champ Type
    (ordre du json = priorité). None si type orphelin → violation QA."""
    t = fold_txt(c["type"])
    for cat in CATEGORIES:
        if any(k in t for k in cat["keywords"]):
            return cat
    return None

MOIS = ["janvier", "février", "mars", "avril", "mai", "juin", "juillet",
        "août", "septembre", "octobre", "novembre", "décembre"]
MOIS_COURT = ["janv.", "févr.", "mars", "avr.", "mai", "juin", "juil.",
              "août", "sept.", "oct.", "nov.", "déc."]

LINK_RE = re.compile(r"\[([^\]]+)\]\(((?:[^()]|\([^()]*\))+)\)")      # une adresse peut porter « (1) »
BOLD_RE = re.compile(r"\*\*(.+?)\*\*")
ITALIC_RE = re.compile(r"(?<!\*)\*(?!\*)([^*]+?)(?<!\*)\*(?!\*)")
CODE_RE = re.compile(r"`([^`]+)`")
STRIKE_RE = re.compile(r"~~(.+?)~~")


def fr_date(iso: str, court: bool = False) -> str:
    d = date.fromisoformat(iso)
    mois = MOIS_COURT[d.month - 1] if court else MOIS[d.month - 1]
    jour = "1er" if d.day == 1 else str(d.day)
    return f"{jour} {mois} {d.year}" if not court else f"{jour} {mois}"


def inline(text: str) -> str:
    text = html.escape(text, quote=False)
    text = LINK_RE.sub(
        lambda m: f'<a href="{html.escape(m.group(2), quote=True)}" target="_blank" '
                  f'rel="noopener">{m.group(1)}</a>', text)
    text = STRIKE_RE.sub(r"<del>\1</del>", text)
    text = BOLD_RE.sub(r"<strong>\1</strong>", text)
    text = ITALIC_RE.sub(r"<em>\1</em>", text)
    text = CODE_RE.sub(r"<code>\1</code>", text)
    # marqueurs de fiabilité de l'agent → pastilles
    text = text.replace("[FAIT]", '<span class="tag fait">FAIT</span>')
    text = re.sub(r"\[HYPOTHÈSE( faible)?\]",
                  lambda m: f'<span class="tag hypo">HYPOTHÈSE{m.group(1) or ""}</span>', text)
    text = text.replace("[à vérifier manuellement]", '<span class="tag verif">à vérifier</span>')
    text = text.replace("[CLÔTURÉ]", '<span class="tag clos">CLÔTURÉ</span>')
    return text


def sev_class(text: str) -> str:
    """Classe de sévérité = premier mot-clé rencontré (« MOYENNE (haute pour
    la trace) » doit rester moyenne)."""
    up = text.upper()
    if "CLÔTURÉ" in up:
        return "clos"
    m = re.search(r"HAUTE|MOYENNE|INFO", up)
    if not m:
        return "info"
    return {"HAUTE": "haute", "MOYENNE": "moyenne", "INFO": "info"}[m.group(0)]


def md_to_html(md: str, skip_h1: bool = True) -> str:
    """Markdown → HTML (titres, listes imbriquées, blockquote, hr, tableaux, paragraphes)."""
    lines = md.splitlines()
    parts, para = [], []
    list_stack = []  # niveaux d'indentation ouverts

    def close_lists(to_level=-1):
        while list_stack and list_stack[-1] > to_level:
            list_stack.pop()
            # une sous-liste vit dans le <li> qui la précède : il se referme après elle
            parts.append("</ul></li>" if list_stack else "</ul>")

    def flush_para():
        if para:
            parts.append(f"<p>{inline(' '.join(para))}</p>")
            para.clear()

    i = 0
    while i < len(lines):
        raw = lines[i]
        s = raw.strip()
        if not s:
            flush_para()
            close_lists()
            i += 1
            continue
        if re.match(r"^(-{3,}|\*{3,})$", s):
            flush_para(); close_lists()
            parts.append("<hr>")
            i += 1
            continue
        m = re.match(r"^(#{1,6})\s+(.*)$", s)
        if m:
            flush_para(); close_lists()
            level = len(m.group(1))
            if not (level == 1 and skip_h1):
                txt = m.group(2)
                cls = ""
                if level == 3:
                    cls = f' class="sev-{sev_class(txt)}"'
                parts.append(f"<h{level}{cls}>{inline(txt)}</h{level}>")
            i += 1
            continue
        if s.startswith(">"):
            flush_para(); close_lists()
            quote = []
            while i < len(lines) and lines[i].strip().startswith(">"):
                quote.append(lines[i].strip().lstrip("> ").strip())
                i += 1
            parts.append(f"<blockquote><p>{inline(' '.join(quote))}</p></blockquote>")
            continue
        if s.startswith("|"):
            flush_para(); close_lists()
            rows = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                rows.append(lines[i].strip())
                i += 1
            parts.append(render_table(rows))
            continue
        m = re.match(r"^(\s*)[-*]\s+(.*)$", raw)
        if m:
            flush_para()
            indent = len(m.group(1)) // 2
            if not list_stack or indent > list_stack[-1]:
                if list_stack:
                    parts[-1] = parts[-1].removesuffix("</li>")
                parts.append("<ul>")
                list_stack.append(indent)
            else:
                close_lists(indent)
                if not list_stack:
                    parts.append("<ul>")
                    list_stack.append(indent)
            # recolle les continuations indentées non-liste
            item = m.group(2)
            while (i + 1 < len(lines)
                   and re.match(r"^\s{2,}\S", lines[i + 1])
                   and not re.match(r"^\s*[-*]\s", lines[i + 1])
                   and not lines[i + 1].strip().startswith(("#", "|", ">"))):
                item += " " + lines[i + 1].strip()
                i += 1
            parts.append(f"<li>{inline(item)}</li>")
            i += 1
            continue
        close_lists()
        para.append(s)
        i += 1
    flush_para()
    close_lists()
    return "\n".join(parts)


def split_row(row: str):
    row = row.strip().strip("|")
    row = row.replace("\\|", "\x00")
    return [c.strip().replace("\x00", "|") for c in row.split("|")]


def render_table(rows):
    body = []
    header = None
    for r in rows:
        cells = split_row(r)
        if all(re.match(r"^:?-{2,}:?$", c) for c in cells if c):
            continue
        if header is None:
            header = cells
            continue
        body.append(cells)
    if header is None:
        return ""
    th = "".join(f"<th>{inline(c)}</th>" for c in header)
    trs = "".join("<tr>" + "".join(f"<td>{inline(c)}</td>" for c in cells) + "</tr>"
                  for cells in body)
    return f'<div class="table-wrap" tabindex="0" role="region" aria-label="Tableau"><table><thead><tr>{th}</tr></thead><tbody>{trs}</tbody></table></div>'


# ---------------------------------------------------------------- registre

# Depuis 2026-07-25, le registre n'est plus un fichier monolithique mais un dossier :
# une alerte = un fichier livrables/alertes/<clé slugifiée>.md. Motif : l'agent réécrit
# chaque fichier en entier (les outils GitHub ne savent pas patcher une ligne) ; sur
# 122 Ko il condensait le texte au lieu de le reproduire — 1,5 Ko se réécrit sans perte.
ALERTES_DIR = LIVRABLES / "alertes"
# `titre` et `sentiers` (29/12/2026) portent la page de l'alerte : son titre public et les
# sentiers auxquels la rattacher. `sentiers: aucun` = aucun itinéraire suivi n'est touché ;
# champ absent = repli sur la détection automatique dans `itin:`.
CHAMPS_ENTETE = ["cle", "titre", "sentiers", "type", "itin", "sev", "validite", "detection",
                 "verif", "statut", "motif_fin", "levee"]
CHAMPS_SECTION = {"portion concernée": "portion", "alternative": "alternative",
                  "zone (détails)": "zone", "source": "source"}
TOUS_CHAMPS = ["cle", "titre", "sentiers", "type", "portion", "alternative", "zone", "itin",
               "sev", "validite", "detection", "verif", "source", "statut", "motif_fin", "levee"]


def parse_alerte(md: str) -> dict:
    """Un fichier d'alerte → dict de champs. Front-matter `champ: valeur` entre ---, puis
    sections `## Titre` pour le texte long. Une ligne indentée du front-matter continue le
    champ précédent : sans cette règle, une validité écrite sur deux lignes sortait tronquée."""
    champs = {k: "" for k in TOUS_CHAMPS}
    champs["ordre"] = 10**6                      # sans `ordre` → en fin de groupe
    lignes = md.splitlines()
    i = 0
    if lignes and lignes[0].strip() == "---":    # front-matter
        i = 1
        dernier = None
        while i < len(lignes) and lignes[i].strip() != "---":
            if lignes[i][:1] in (" ", "\t"):
                if dernier:
                    champs[dernier] = f"{champs[dernier]} {lignes[i].strip()}".strip()
                i += 1
                continue
            cle, sep, val = lignes[i].partition(":")
            cle = cle.strip()
            dernier = cle if sep and cle in CHAMPS_ENTETE else None
            if dernier:
                champs[cle] = val.strip()
            elif sep and cle == "ordre":
                champs["ordre"] = int(val.strip() or 10**6)
            i += 1
        i += 1
        for cle in CHAMPS_ENTETE:                # valeur écrite entre guillemets YAML
            v = champs[cle]
            if len(v) > 1 and v[0] == v[-1] == '"':
                champs[cle] = v[1:-1].strip()
    courant, tampon = None, []                   # sections
    def vider():
        if courant:
            champs[courant] = "\n".join(tampon).strip()
    for ligne in lignes[i:]:
        if ligne.startswith("## "):
            vider()
            courant = CHAMPS_SECTION.get(ligne[3:].strip().lower())
            tampon = []
        elif courant:
            tampon.append(ligne)
    vider()
    return champs


def load_alertes():
    """Charge toutes les alertes du dossier, ordonnées comme dans l'ancien tableau."""
    if not ALERTES_DIR.is_dir():
        return []
    cards = []
    for p in sorted(ALERTES_DIR.glob("*.md")):
        if p.name.lower() == "readme.md":
            continue
        c = parse_alerte(p.read_text(encoding="utf-8"))
        c["_fichier"] = p.name
        cards.append(c)
    cards.sort(key=lambda c: (c["ordre"], c["_fichier"]))
    return cards


def parse_registre(md: str):
    """[LEGACY] Ancien registre monolithique — conservé pour rejouer un état d'archive."""
    lines = md.splitlines()
    cards, rest = [], []
    header_seen = False
    for line in lines:
        s = line.strip()
        if s.startswith("|"):
            cells = split_row(s)
            if all(re.match(r"^:?-{2,}:?$", c) for c in cells if c):
                continue
            if not header_seen:
                header_seen = True  # ligne d'en-tête, ignorée
                continue
            if len(cells) >= 12:
                cards.append(dict(zip(
                    ["cle", "type", "portion", "alternative", "zone", "itin", "sev",
                     "validite", "detection", "verif", "source", "statut"], cells)))
            elif len(cells) >= 10:  # ancien schéma (10 col.) toléré
                c = dict(zip(["cle", "type", "zone", "itin", "sev", "validite",
                              "detection", "verif", "source", "statut"], cells))
                c["portion"], c["alternative"] = "", ""
                cards.append(c)
            continue
        rest.append(line)
    return cards, "\n".join(rest)


TRAIL_RE = re.compile(
    r"(GR\s?®?\s?R?\d+[A-Za-z]?(?:[-–]ES|[-–]BE)?"
    r"|HRP|HRMP|TMB|GTJ|GTM|GTA|Kungsleden|Laugavegur|Adlerweg|Westweg"
    r"|Rota Vicentina|Pieterpad|Mullerthal"
    r"|Camino [A-ZÀ-ÿ][\wÀ-ÿ]*(?: d[aeo][ls]? [A-ZÀ-ÿ][\wÀ-ÿ]*| [A-ZÀ-ÿ][\wÀ-ÿ]*)?"
    r"|Vía de la Plata|Via [A-Z][\wÀ-ÿ]+|Sentiero [A-Z][\wÀ-ÿ]+"
    r"|Alta Via [\w À-ÿ]+?(?=\s*[—(;,.]|$)"
    r"|West Highland Way|Pennine Way|Wicklow Way|Kerry Way"
    r"|Tour [\wÀ-ÿ' -]+?(?=\s*[—(;,.]|$))")


def clamp_word(s: str, n: int = 22) -> str:
    s = s.strip(" -–—")
    if len(s) <= n:
        return s
    cut = s[:n].rsplit(" ", 1)[0].strip(" -–—")
    return (cut or s[:n]) + "…"


HORS_TRACE = re.compile(r"hors (?:du )?trac|hors liste|non concern|à l'écart", re.I)


def sentiers_detectes(c) -> list:
    """Repli pour une fiche sans champ `sentiers:` : les sentiers reconnus dans `itin:` (puis
    dans la portion), sans les segments qui disent « hors tracé de… » ou « [HYPOTHÈSE] ».
    Sans ce tri, un refuge « hors tracé de l'Alta Via 1 » portait le badge Alta Via 1."""
    vus = []
    for texte in (c["itin"], c["portion"]):
        for segment in texte.split(" ; "):
            if HORS_TRACE.search(segment) or "HYPOTH" in segment.upper():
                continue
            for m in TRAIL_RE.finditer(segment):
                b = clamp_word(m.group(0).replace("GR ", "GR"))
                if b not in vus:
                    vus.append(b)
        if vus:
            break
    return vus


def sentiers_de(c) -> list:
    """Sentiers auxquels une alerte est rattachée. Le champ `sentiers:` fait foi."""
    champ = c.get("sentiers", "").strip()
    if not champ:
        return sentiers_detectes(c)
    if fold_txt(champ) in ("aucun", "aucune"):
        return []
    return [s.strip() for s in champ.split(";") if s.strip()]


def itin_badges(c) -> list:
    """Badges de tête d'une alerte : ses sentiers, sinon le nom de sa région."""
    vus = sentiers_de(c)
    if not vus:
        r = region_de(c)
        vus = [r["nom"] if r else "Hors zone suivie"]
    if len(vus) > 5:
        vus = vus[:5] + [f"+{len(vus) - 5}"]
    return vus


def titre_de(c) -> str:
    """Titre public d'une alerte : champ `titre:`, sinon « sentier : type (région) »."""
    if c.get("titre", "").strip():
        return c["titre"].strip()
    r = region_de(c)
    lieu = f" ({r['nom']})" if r and sentiers_de(c) else ""
    return f"{itin_badges(c)[0]} : {c['type']}{lieu}"


def est_close(c) -> bool:
    return "CLÔTURÉ" in c["statut"].upper()


def est_doublon(c) -> bool:
    """Fiche close parce qu'elle décrivait le même fait qu'une autre."""
    return est_close(c) and "doublon" in fold_txt(c["statut"])[:60]


def date_cloture(c):
    """Date ISO écrite juste après « [CLÔTURÉ] », ou None si la fiche ne la donne pas."""
    m = re.search(r"CLÔTURÉ\]?\s*\(\s*(?:(\d{4})-(\d{2})-(\d{2})|(\d{1,2})/(\d{1,2})/(\d{4}))",
                  c["statut"])
    if not m:
        return None
    a, mo, j, j2, mo2, a2 = m.groups()
    try:
        return date(int(a or a2), int(mo or mo2), int(j or j2)).isoformat()
    except ValueError:
        return None


# Pourquoi une alerte est close. Seul « rouvert » dit que le passage est rendu, et il lui faut une source, un lien et une date.
MOTIFS_FIN = {
    "rouvert": "une source écrit que le passage est rouvert ou l'interdiction levée",
    "date-passee": "la date de fin est passée, sans prolongation trouvée ; aucune réouverture écrite",
    "avis-retire": "l'organisme a retiré son avis ; aucune réouverture écrite",
    "termine": "l'événement est fini et aucune fermeture de sentier n'était connue (un feu éteint)",
    "sans-source": "plus aucune source ne suit cette fermeture",
    "remplacee": "une autre fiche ou une autre règle a pris la suite",
}


def levee_de(c):
    """{date, quoi, selon, url} d'une fiche rouverte, lu dans `levee: AAAA-MM-JJ | ce qui est rouvert | organisme | https://…`."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})\s*\|\s*([^|]{5,70}?)\s*\|\s*([^|]{3,80}?)\s*\|\s*(https?://[^\s|]+)$", c.get("levee", "").strip())
    if c.get("motif_fin") != "rouvert" or not est_close(c) or not m:
        return None
    try:
        date.fromisoformat(m[1])
    except ValueError:
        return None
    return {"date": m[1], "quoi": m[2], "selon": m[3], "url": m[4]}


def defaut_fin(c) -> str:
    """Ce qui manque à une fiche close pour dire honnêtement pourquoi elle l'est."""
    if not est_close(c):
        return "motif_fin ou levee sur une fiche encore active" if c["motif_fin"] or c["levee"] else ""
    if c["motif_fin"] not in MOTIFS_FIN:
        return f"motif_fin « {c['motif_fin']} » absent ou inconnu (attendu : {', '.join(MOTIFS_FIN)})"
    if c["motif_fin"] != "rouvert":
        return "une levee est écrite : motif_fin doit être « rouvert »" if c["levee"] else ""
    x = levee_de(c)
    if not x:
        return "rouvert sans « levee: AAAA-MM-JJ | ce qui est rouvert | organisme | https://… » : sans source, lien et date, ce n'est pas une réouverture"
    if x["date"] > (date_cloture(c) or "9999"):
        return f"levee du {x['date']} postérieure à la clôture"
    return ""


_CLES_DU_JOUR = None


def cles_du_jour() -> set:
    """Clés citées par le digest le plus récent = les alertes réellement bougées au
    dernier passage de veille. C'est la seule définition qui s'EFFACE toute seule : tirée du champ
    `statut:`, la pastille « changé » restait collée à la fiche des semaines après le
    changement (25 cartes sur 60 la portaient le 02/08/2026, dont des reroutages de 2025).
    Le digest, lui, ne liste que le NOUVEAU/CHANGÉ du jour."""
    global _CLES_DU_JOUR
    if _CLES_DU_JOUR is None:
        digests = sorted(LIVRABLES.glob("digest_*.md"))
        txt = digests[-1].read_text(encoding="utf-8") if digests else ""
        _CLES_DU_JOUR = set(re.findall(r"`([^`]+\|[^`]+)`", txt))
    return _CLES_DU_JOUR


# ---------------------------------------------------------------- bivouac

BIV_COLS = ["pays", "zone", "nom", "type", "regle", "conditions", "feu", "sentiers",
            "source_url", "date_source", "date_verif", "statut", "notes"]
# Pas d'emoji dans ces pastilles : les cartes d'alerte n'en portent pas, la règle est
# déjà écrite en toutes lettres et la couleur fait le reste. Un emoji décoratif à côté
# d'un mot qui dit la même chose est l'un des marqueurs d'écriture générée.
REGLE_META = {
    "interdit": ("Interdit", "haute"),
    "tolere": ("Toléré (conditions)", "moyenne"),
    "autorise": ("Autorisé", "ok"),
    "variable": ("Variable / droit commun", "info"),
}


def load_bivouac():
    p = HERE.parent / "referentiel" / "bivouac.csv"
    if not p.exists():
        return []
    rows = list(csv.reader(p.open(encoding="utf-8"), delimiter=";"))
    out = []
    for r in rows[1:]:
        if len(r) >= 13 and r[0].strip():
            out.append(dict(zip(BIV_COLS, [c.strip() for c in r])))
    order = {"FR": 0, "CH": 1, "IT": 2, "AT": 3, "DE": 4, "ES": 5, "PT": 6}
    out.sort(key=lambda b: (order.get(b["pays"], 9), b["pays"], fold_txt(b["nom"])))
    noms, vus = noms_sentiers(), set()
    motif = r"(?<![\w®-])(?:%s)(?![\w-])" % "|".join(
        sorted(map(re.escape, noms), key=len, reverse=True))
    for b in out:
        b["ancre"] = slug_texte(b["nom"])
        while b["ancre"] in vus:             # deux fiches de même nom : ancre suffixée
            b["ancre"] += "-2"
        vus.add(b["ancre"])
        # La colonne « sentiers » mêle noms et codes du référentiel (CAM-FRANCES, GR®11-ES) :
        # les codes ne sont pas pour le lecteur.
        b["sentiers_bruts"] = b["sentiers"]
        lisible = re.sub(r"\b(GR®\d+)-ES\b", r"\1 (Espagne)", b["sentiers"])
        b["sentiers"] = re.sub(motif, lambda m: noms[m.group(0)], lisible)
    return out


def noms_sentiers() -> dict:
    """Code de referentiel/sentiers-db.csv → nom court lisible."""
    noms = {}
    p = HERE.parent / "referentiel" / "sentiers-db.csv"
    if p.exists():
        for r in csv.reader(p.open(encoding="utf-8"), delimiter=";"):
            if len(r) > 1 and ("-" in r[0] or r[0].isupper()) and not r[0].startswith("GR®"):
                noms[r[0]] = re.split(r" \(| — |<ref", r[1])[0].strip() or r[0]
    return noms


# ---------------------------------------------------------------- carte

# Leaflet (carte interactive) — CDN unpkg, version épinglée + SRI officiels 1.9.4.
# Chargée sur la seule page /carte/ : les autres pages ne paient pas ce téléchargement.
LEAFLET_VER = "1.9.4"
LEAFLET_CSS_URL = f"https://unpkg.com/leaflet@{LEAFLET_VER}/dist/leaflet.css"
LEAFLET_JS_URL = f"https://unpkg.com/leaflet@{LEAFLET_VER}/dist/leaflet.js"
LEAFLET_CSS_SRI = "sha256-p4NxAoJBhIIN+hmNHrzRCf9tD/miZyoHS5obTRR9BMY="
LEAFLET_JS_SRI = "sha256-20nQCchB9co0qIjJZRGuk2/Z9VM+kNiyxNV1lvTlZBo="

ZONES_COORDS_CSV = HERE.parent / "referentiel" / "zones-coords.csv"

# Zones d'alerte (2e champ de la clé) hétérogènes → code zone-source de zones-coords.csv.
# Le préfixe suffit pour les clés déjà codées (FR-06-AlpesMaritimes → FR-06, ES-CYL-Bierzo
# → ES-CYL…) ; cette table ne couvre QUE les zones locales/nommées sans préfixe reconnu.
# Toute zone active qui n'est ni préfixée ni aliasée est listée au build (voir zones_carte).
ALIAS_ZONE = {
    # Sud-Est / Méditerranée
    "Calanques-13": "FR-13",
    "Var-83": "FR-83", "Var-Gros-Bessillon": "FR-83", "Var-Ginasservis": "FR-83",
    "Gard-30": "FR-30-48", "Lozere-Massegros-Causses-Gorges": "FR-30-48",
    "Lozere-La-Bastide-Puylaurent": "FR-30-48",
    "Hérault-34": "FR-34-11", "Aude-11": "FR-34-11", "Aude-Montseret-Corbieres": "FR-34-11",
    "Aude-Conques-sur-Orbiel": "FR-34-11", "Herault-34-Pegairolles-Escalette": "FR-34-11",
    "Vaucluse-84": "FR-84-26-07", "FR-Baronnies-GR9": "FR-84-26-07",
    "Drome-Justin-Die": "FR-84-26-07", "Drome-Bellegarde-en-Diois": "FR-84-26-07",
    "Drome-Omblese": "FR-84-26-07", "Ardeche-Dompnac": "FR-84-26-07",
    "Corse": "FR-CORSE", "Corse-Bavella-Illarata": "FR-CORSE", "Corse-Calenzana": "FR-CORSE",
    "Corse-Calvi": "FR-CORSE",
    # Alpes du Sud / Écrins
    "Écrins": "FR-04-05", "Écrins-GR54": "FR-04-05", "HautesAlpes-BoisNoir": "FR-04-05",
    # Alpes du Nord
    "Savoie-Planay-Pralognan": "FR-ALPES-N",
    "Savoie-Maurienne-Belleville": "FR-ALPES-N",
    # Alpes-Maritimes / Mercantour
    "Mercantour": "FR-06", "Boréon-Mercantour": "FR-06",
    # Pyrénées
    "Alberes-66": "FR-66", "PO-66": "FR-66", "PO-66-Argeles-Cerbere": "FR-66",
    "PO-66-Thues-entre-Valls": "FR-66", "PO-66-Trévillach": "FR-66",
    "Canigou-Cortalets": "FR-66",
    "PN-Pyrénées": "FR-PYR-O", "PN-Pyrenees-Moundelhs": "FR-PYR-O",
    "Ariege-Bordes-Uchentein": "FR-PYR-O", "HautesPyrenees-Bareges": "FR-PYR-O",
    "Aspe-64-Chemin-Mature": "FR-PYR-O", "GR10-Luchon-Superbagnères": "FR-PYR-O",
    "Ariege-Saurat": "FR-PYR-O", "HautesPyrenees-65": "FR-PYR-O",
    "HauteGaronne-31": "FR-PYR-O", "Pyrenees-Atlantiques-Etsaut": "FR-PYR-O",
    "Ariege-Mijanes-Donezan": "FR-PYR-O", "Ariege-Orlu-PerlesEtCastelet": "FR-PYR-O",
    "ES-ARA-Huesca-Riglos": "ES-NAV-RIO-ARA",
    "ES-NAV-Roncal-Urzainki": "ES-NAV-RIO-ARA",
    # Ouest / Nord
    "GR34-CapFrehel": "Cotes-Armor-Plevenon", "GR34-Finistère": "FR-BRE", "GR34-rade-de-Brest": "FR-BRE",
    "Ille-et-Vilaine-Dinard": "FR-BRE", "Ille-et-Vilaine-Saint-Briac-sur-Mer": "FR-BRE",
    "Loire-Atlantique-Piriac-sur-Mer": "FR-BRE", "Finistere-Plomodiern": "FR-BRE",
    "GR21-Loges-Bénouville": "FR-NOR", "Pierrefiques-76": "FR-NOR",
    "Lot-Cieurac-Flaujac-Poujols": "FR-SO", "FR-Landes-Gironde": "FR-SO",
    "FR-IDF-Fontainebleau": "FR-IDF-CVL",
    # Réunion
    "Réunion-974": "FR-974",
    # Suisse
    "CH-Europaweg-Randa-Zermatt": "CH-VALAIS-VAUD", "TMB-CH-Orsieres": "CH-VALAIS-VAUD",
    "CH-Vaud-Sainte-Croix-Baulmes": "CH-VALAIS-VAUD",
    # Italie
    "IT-ValGrande": "IT-NO", "VF-Lazio-Prato-La-Corte": "IT-CENTRE",
    # Allemagne — un code national ne peut pas porter un marqueur juste : le Malerweg
    # (Suisse saxonne) et le Westweg (Forêt-Noire) sont à 600 km l'un de l'autre, et le
    # centroïde « DE » tombait en Basse-Franconie, à 349 km du premier. DE ne sert plus
    # que de repli pour un massif allemand encore sans code propre.
    "DE-Sachsen-SaechsischeSchweiz": "DE-SACHSEN",
    "DE-Schwarzwald-Oppenau": "DE-SW",
    # Royaume-Uni / Portugal — même raison : les Cairngorms pointaient dans le Lake District.
    "UK-Cairngorms-Glenmore": "UK-SCOTLAND", "Matosinhos-PT": "PT-NORTE",
    "UK-Devon-Branscombe": "UK-Devon", "UK-Devon-Shaldon": "UK-Devon",
    "Cotes-Armor-Plerin": "FR-BRE",
    # Baléares
    "GR221-222-Mallorca": "ES-BALEARES",
    # Balkans / Tatras
    "SI-Julijske-Alpe": "SI-HR",
    "PL-Tatras-Pusta-Dolinka": "PL-SK-TATRAS", "PL-Tatras-Rysy": "PL-SK-TATRAS",
    "SK-Tatras-Krivan": "PL-SK-TATRAS",
}


def load_zones_coords() -> dict:
    """Lit referentiel/zones-coords.csv → {code: {code, nom, lat, lon}}."""
    coords = {}
    if not ZONES_COORDS_CSV.exists():
        return coords
    for row in csv.reader(ZONES_COORDS_CSV.open(encoding="utf-8"), delimiter=";"):
        if not row or not row[0].strip() or row[0].strip().startswith("#"):
            continue
        if row[0].strip().lower() == "code":
            continue
        if len(row) < 4:
            continue
        try:
            lat, lon = float(row[2]), float(row[3])
        except ValueError:
            continue
        code = row[0].strip()
        coords[code] = {"code": code, "nom": row[1].strip(), "lat": lat, "lon": lon}
    return coords


def resolve_zone(zone_str: str, coords: dict):
    """Zone (2e champ de clé) → code zone-source. 1) alias manuel exact (insensible
    casse/accents) ; 2) préfixe : un code qui préfixe la zone à une frontière (fin de
    chaîne ou tiret), le plus long l'emporte. None si non mappable."""
    zf = fold_txt(zone_str.strip())
    for k, v in ALIAS_ZONE.items():
        if fold_txt(k) == zf:
            return v
    best = None
    for code in coords:
        cf = fold_txt(code)
        if zf == cf or zf.startswith(cf + "-"):
            if best is None or len(cf) > len(fold_txt(best)):
                best = code
    return best


def slug_cle(cle: str) -> str:
    """Slug stable d'une alerte : son URL /alertes/<slug>/. Tiré de la clé `cle`
    (type|zone|objet|date) et jamais du titre, qui peut être corrigé : une URL publiée ne
    doit plus bouger."""
    return slug_texte(cle)


def slug_texte(s: str) -> str:
    return re.sub(r"[^a-z0-9]+", "-", fold_txt(s.replace("®", ""))).strip("-")


# ---------------------------------------------------------------- régions et sentiers

REGIONS_CSV = HERE.parent / "referentiel" / "regions.csv"
SENTIERS_PAGES_CSV = HERE.parent / "referentiel" / "sentiers-pages.csv"
REPERES_CSV = HERE.parent / "referentiel" / "sentiers-reperes.csv"
REPERES_RUBRIQUES = ("qui", "ou", "quand")


def _table(chemin: Path) -> list:
    """CSV « ; » avec commentaires « # » et ligne d'en-tête → liste de dicts."""
    if not chemin.exists():
        return []
    lignes = [ligne for ligne in chemin.read_text(encoding="utf-8").splitlines()
              if ligne.strip() and not ligne.startswith("#")]
    return [{k: (v if isinstance(v, str) else " ".join(v or [])).strip() for k, v in r.items()}
            for r in csv.DictReader(lignes, delimiter=";")]


_REGIONS, _COORDS = None, None


def load_regions() -> list:
    global _REGIONS
    if _REGIONS is None:
        _REGIONS = _table(REGIONS_CSV)
        for r in _REGIONS:
            r["codes"] = [fold_txt(x) for x in r["codes"].split("|") if x]
    return _REGIONS


def load_sentiers_pages() -> list:
    """Une ligne sans colonne `question` pose la question au masculin singulier."""
    lignes = _table(SENTIERS_PAGES_CSV)
    for s in lignes:
        s["question"] = s.get("question") or "ouvert ou fermé ?"
    return lignes


def load_reperes() -> list:
    """Repères durables par sentier. Une ligne mal formée est écartée et signalée par
    `reperes_warnings` : elle ne retient pas les alertes du jour."""
    return [r for r in _table(REPERES_CSV) if not defaut_repere(r)]


def defaut_repere(r: dict) -> str:
    jour = r"\d{4}-\d{2}-\d{2}"
    if None in r:
        return "nombre de colonnes faux (un « ; » dans le texte ?)"
    if r["rubrique"] not in REPERES_RUBRIQUES:
        return f"rubrique inconnue « {r['rubrique']} »"
    if not r["texte"] or not r["source"] or not r["url"].startswith("https://"):
        return "texte, source ou adresse https manquant"
    if r["lien"] and not re.fullmatch(r"[^|]+\|https://\S+", r["lien"]):
        return "lien attendu sous la forme « libellé|https://… »"
    if not re.fullmatch(jour, r["lu"]) or not re.fullmatch(rf"({jour}|\d{{4}}-\d{{2}})?", r["date"]):
        return "date illisible"
    return ""


def reperes_warnings(aujourdhui: str) -> list:
    """Repères écartés, orphelins ou relus il y a trop longtemps. Non bloquant."""
    slugs, out = {s["slug"] for s in load_sentiers_pages()}, []
    for r in _table(REPERES_CSV):
        nom, defaut = f"{r.get('slug')} / {(r.get('texte') or '')[:50]}", defaut_repere(r)
        if defaut:
            out.append(f"{nom} : écarté, {defaut}")
        elif r["slug"] not in slugs:
            out.append(f"{nom} : aucun sentier de ce nom dans sentiers-pages.csv")
        elif (date.fromisoformat(aujourdhui) - date.fromisoformat(r["lu"])).days > REPERE_PERIME:
            out.append(f"{nom} : relu le {r['lu']}, à relire")
    return out


REPERE_PERIME = 200            # jours : deux saisons, le temps qu'une règle d'accès change


def region_du_code(code: str):
    """Région d'un code de zone : le préfixe déclaré le plus long l'emporte."""
    cf, choix, longueur = fold_txt(code or ""), None, 0
    for r in load_regions():
        for x in r["codes"]:
            if (cf == x or cf.startswith(x + "-")) and len(x) > longueur:
                choix, longueur = r, len(x)
    return choix


def region_de(c):
    global _COORDS
    if _COORDS is None:
        _COORDS = load_zones_coords()
    parts = c["cle"].split("|")
    zone = parts[1] if len(parts) > 1 else ""
    return region_du_code(resolve_zone(zone, _COORDS) or zone)


def zones_carte(actives, coords):
    """Regroupe les alertes ACTIVES par zone-source résolue → une entrée (un marqueur)
    par zone. Retourne (liste_zones, zones_non_mappées). Les rouges sont mises en tête
    de chaque popup, et les zones sont triées par sévérité max (rouge d'abord)."""
    order = {"haute": 0, "moyenne": 1, "info": 2, "clos": 3}
    groupes, non_mappees = {}, []
    for c in actives:
        parts = c["cle"].split("|")
        zone_str = parts[1] if len(parts) > 1 else ""
        code = resolve_zone(zone_str, coords)
        if not code or code not in coords:
            non_mappees.append((zone_str, c["cle"]))
            continue
        g = groupes.get(code)
        if g is None:
            base = coords[code]
            g = {"code": code, "nom": base["nom"], "lat": base["lat"],
                 "lon": base["lon"], "alertes": []}
            groupes[code] = g
        g["alertes"].append({
            "sev": sev_class(c["sev"]),
            "titre": titre_de(c),
            "cle": c["cle"],
            "slug": slug_cle(c["cle"]),
        })
    liste = []
    for g in groupes.values():
        g["alertes"].sort(key=lambda a: order.get(a["sev"], 4))
        g["sevMax"] = g["alertes"][0]["sev"]
        liste.append(g)
    liste.sort(key=lambda g: (order.get(g["sevMax"], 4), g["nom"]))
    return liste, non_mappees


# ---------------------------------------------------------------- contrôle qualité

BADGE_INTERDITS = ["[", "]", "HYPOTH", "Aucun", "P1 ;", "à préciser", "recouper"]

# --- TON PUBLIC ------------------------------------------------------------
# « Portion concernée » et « Alternative » s'adressent à un randonneur qui prépare
# son étape, pas au journal de bord de la veille. Ces fragments trahissent le
# narratif interne du run (couverture, indexation, tentatives) : ils n'ont rien à
# faire sur le site. Comparés sur le texte replié (fold_txt) → sans accents.
JARGON_INTERNE = [
    "ce run", "au dernier run", "run europe", "runs ", "des runs", "prochain run",
    "reindexation", "indexation", "pages indexees", "non indexe", "trou de couverture",
    "lot t2", "lot bivouac", "cadence", "perimetre du jour", "hors cadence",
    "en autonome", "recherche ciblee", "prochain passage", "au registre",
    "hypothese de decrue", "tentative n",
]

# --- MARQUEURS D'ÉCRITURE IA -----------------------------------------------
# Passage de la skill `humanizer` sur le registre le 08/08/2026 (guide « Signs of AI
# writing » de Wikipédia). Deux tells sont mécaniques, donc contrôlables ici : le tiret
# cadratin, marqueur le plus fiable, et l'emoji décoratif. Un site de sécurité qui sent
# le texte généré perd la confiance qu'il demande au lecteur.
# Le tiret reste légitime dans le frontmatter (séparateur de champ) et dans les intitulés
# de source (on cite une page officielle, on ne la reformule pas) : ces deux zones ne
# passent pas par ce contrôle.
# Ce qui trahit la machine, c'est le tiret PONCTUANT, entouré d'espaces. Le tiret collé
# entre deux mots relève de la typographie normale et appartient souvent à un nom propre
# sourcé (« PR-A 370 Turre–El Jalí ») : le remplacer déformerait un fait. D'où l'espace
# exigée d'un côté au moins.
TIRETS_LONGS = re.compile(r"\s[—–]|[—–]\s")


def emojis(txt: str) -> list:
    return [c for c in txt
            if ord(c) > 0x2100 and unicodedata.category(c) in ("So", "Sk")]


# Une alerte ROUGE ne peut pas rester adossée à une hypothèse non tranchée
# indéfiniment : passé ce délai, soit on dégrade en MOYENNE, soit on écrit
# explicitement au lecteur que le texte n'est pas publié (et on cesse de le
# présenter comme « probable »).
HYPO_MARQUEURS = ["a confirmer", "probable", "non localise", "non trouve",
                  "en cours de recoupement", "reste a faire", "a recouper"]
HYPO_DELAI_JOURS = 14   # deux semaines de recherches infructueuses = un fait à publier

# Garde-fou anti-corruption du registre (incident 2026-07-25 : un run a réécrit
# alertes-actives.md en version condensée, 125 Ko → 27 Ko, perdant tout le détail).
# Depuis l'éclatement en un fichier par alerte, le contrôle se fait fichier par fichier :
# il attrape aussi la corruption d'UNE seule alerte, invisible dans l'ancienne masse.
ALERTES_REL = "livrables/alertes"          # chemin relatif au dépôt (pour git)
MONOLITHE_REL = "livrables/alertes-actives.md"   # ancien registre, ne doit plus renaître
MAX_TOTAL_SHRINK = 0.25    # perte de texte tolérée sur l'ensemble du registre
MAX_FILE_SHRINK = 0.45     # perte tolérée sur une alerte prise isolément
MIN_ALERTE_CHARS = 250     # plancher absolu par alerte si git est indisponible


def _repo():
    return str(HERE.parent)


def _git(*args):
    """Exécute une commande git ; None si git indisponible ou en échec."""
    try:
        r = subprocess.run(["git", "-C", _repo(), *args],
                           capture_output=True, text=True, timeout=30)
        return r.stdout if r.returncode == 0 else None
    except Exception:
        return None


def _tailles_courantes():
    return {p.name: len(p.read_text(encoding="utf-8"))
            for p in ALERTES_DIR.glob("*.md") if p.name.lower() != "readme.md"}


def _tailles_precedentes(courantes):
    """Tailles des fichiers d'alerte au dernier commit où le dossier DIFFÈRE de l'état
    courant. None si git est indisponible (build hors dépôt, 1er run)."""
    log = _git("log", "--format=%H", "--", ALERTES_REL)
    if log is None:
        return None
    for sha in log.split():
        arbre = _git("ls-tree", "-r", "-l", sha, "--", ALERTES_REL)
        if arbre is None:
            continue
        tailles = {}
        for ligne in arbre.splitlines():
            meta, _, chemin = ligne.partition("\t")
            nom = chemin.rsplit("/", 1)[-1]
            if nom.lower() == "readme.md" or not nom.endswith(".md"):
                continue
            champs = meta.split()
            if len(champs) >= 4 and champs[3].isdigit():
                tailles[nom] = int(champs[3])       # taille en octets (≈ caractères)
        if tailles and tailles != courantes:
            return tailles
    return None


def registry_integrity_errors():
    """Bloque le build si le registre s'effondre : dossier absent, alerte disparue,
    texte global ou texte d'une alerte qui fond anormalement en un seul run."""
    errs = []
    if (LIVRABLES / "alertes-actives.md").exists():
        errs.append(
            f"[intégrité] l'ancien registre monolithique {MONOLITHE_REL} est réapparu — "
            f"le registre vit désormais dans {ALERTES_REL}/ (un fichier par alerte). "
            f"Reporter son contenu dans les fichiers concernés puis le supprimer.")
    if not ALERTES_DIR.is_dir():
        errs.append(f"[intégrité] dossier {ALERTES_REL}/ introuvable — registre perdu.")
        return errs

    cur = _tailles_courantes()
    if not cur:
        errs.append(f"[intégrité] aucune alerte dans {ALERTES_REL}/ — registre vidé.")
        return errs
    for nom, taille in sorted(cur.items()):
        if taille < MIN_ALERTE_CHARS:
            errs.append(f"[intégrité] alerte quasi vide ({taille} car.) : {nom} — "
                        f"fichier tronqué ou écrasé.")

    prev = _tailles_precedentes(cur)
    if prev is None:
        return errs                      # pas d'historique : contrôles absolus seulement

    disparus = sorted(set(prev) - set(cur))
    if disparus:
        errs.append(
            f"[intégrité] {len(disparus)} alerte(s) SUPPRIMÉE(S) du registre : "
            f"{', '.join(disparus[:5])}{'…' if len(disparus) > 5 else ''} — une alerte ne "
            f"se supprime jamais, elle se clôture (Statut « [CLÔTURÉ] (date) »). "
            f"Restaurer depuis git : git checkout <sha> -- {ALERTES_REL}/<fichier>")

    for nom in sorted(set(prev) & set(cur)):
        if prev[nom] and cur[nom] < prev[nom] * (1 - MAX_FILE_SHRINK):
            pct = round((1 - cur[nom] / prev[nom]) * 100)
            errs.append(
                f"[intégrité] l'alerte {nom} a perdu {pct}% de son texte "
                f"({prev[nom]}→{cur[nom]} car.) — réécriture condensée probable. "
                f"Restaurer ce fichier depuis git puis n'y appliquer que la mise à jour "
                f"réelle du jour.")

    tot_prev, tot_cur = sum(prev.values()), sum(cur.values())
    if tot_prev and tot_cur < tot_prev * (1 - MAX_TOTAL_SHRINK):
        pct = round((1 - tot_cur / tot_prev) * 100)
        errs.append(
            f"[intégrité] le registre a perdu {pct}% de son texte en un run "
            f"({tot_prev}→{tot_cur} caractères) — corruption probable. Restaurer le "
            f"dossier depuis git puis ne réappliquer que les nouveautés du jour. "
            f"NE PAS PUBLIER en l'état.")
    return errs


def _age_jours(champ_date: str):
    """Âge en jours d'un champ `detection:`/`verif:` (None si non datable)."""
    m = re.match(r"(\d{4}-\d{2}-\d{2})", (champ_date or "").strip())
    if not m:
        return None
    return (date.today() - date.fromisoformat(m.group(1))).days


# Les digests antérieurs à cette date sont l'archive : ils gardent la prose qu'ils
# avaient le jour de leur publication (choix du 08/08/2026, réécrire un compte rendu
# daté un mois plus tard n'est pas corriger un style, c'est retoucher un enregistrement).
# Tout digest produit à partir de là relève des règles d'écriture d'agent-prompt.md.
PREMIER_DIGEST_SOUS_REGLES = "2026-08-09"


def digest_ton_errors() -> list:
    """Le ton des digests récents, contrôlé comme celui des fiches.

    Le prompt interdisait déjà le tiret cadratin dans le digest, mais rien ne le
    vérifiait : le run du 16/08 en a réintroduit sept, tous sur le même motif (le
    séparateur de la ligne « Itinéraires » et des items de « Levées »). Une règle
    qu'aucun test ne défend finit toujours par céder.
    """
    errs = []
    for p in sorted(LIVRABLES.glob("digest_*.md")):
        iso = p.stem.replace("digest_", "")
        if iso < PREMIER_DIGEST_SOUS_REGLES:
            continue
        txt = p.read_text(encoding="utf-8")
        n = len(TIRETS_LONGS.findall(txt))
        if n:
            ex = TIRETS_LONGS.search(txt)
            autour = " ".join(txt[max(0, ex.start() - 45):ex.end() + 45].split())
            errs.append(
                f"[ton] {n} tiret(s) cadratin(s) dans {p.name} : « …{autour}… ». "
                f"Un point, une virgule, deux-points ou des parenthèses. "
                f"Le tiret collé entre deux mots d'un nom propre est déjà exclu du contrôle.")
        if emojis(txt):
            errs.append(
                f"[ton] emoji « {''.join(emojis(txt)[:3])} » dans {p.name} : la gravité "
                f"est portée par le champ `sev:` et par la couleur, pas par un pictogramme.")
    return errs


def ton_warnings(cards) -> list:
    """Même contrôle de ton, appliqué à « Zone (détails) » — AVERTISSEMENT seulement.
    Ce champ porte le narratif historique de 30+ fiches héritées : on ne le réécrit pas
    en masse (c'est exactement le geste qui a corrompu le registre le 25/07), on le
    nettoie fiche par fiche au fil des mises à jour. Le compteur doit décroître."""
    out = []
    for c in cards:
        plie = fold_txt(c["zone"])
        hits = sorted({f.strip() for f in JARGON_INTERNE if f in plie})
        n_tirets = len(TIRETS_LONGS.findall(c["zone"]))
        if n_tirets:
            hits.append(f"{n_tirets} tiret(s) cadratin(s)")
        if emojis(c["zone"]):
            hits.append("emoji")
        if hits:
            out.append(f"{c['cle'][:55]} → {', '.join(hits)}")
    return out


def qa_check(cards, bivouac=None):
    """Valide les DONNÉES avant publication. Toute violation = build en échec (exit 2).
    C'est la boucle demandée : build → QA → correction → rebuild jusqu'à 0 violation."""
    errs = []
    slugs = {}
    for c in cards:
        slug = slug_cle(c["cle"])
        if slug in slugs:
            errs.append(f"[url] deux alertes pour la même adresse /alertes/{slug}/ : "
                        f"{slugs[slug]} et {c['_fichier']}")
        slugs[slug] = c["_fichier"]
        ref = c["cle"][:60]
        for b in itin_badges(c):
            if not b or b == "—":
                errs.append(f"[badge] vide pour {ref}")
            if any(f in b for f in BADGE_INTERDITS):
                errs.append(f"[badge] fragment interdit « {b} » pour {ref}")
            if len(b) > 30:
                errs.append(f"[badge] trop long ({len(b)}) « {b} » pour {ref}")
        if defaut_fin(c):
            errs.append(f"[clôture] {defaut_fin(c)} pour {ref}")
        if not c["portion"].strip():
            errs.append(f"[portion] vide pour {ref}")
        if not c["alternative"].strip():
            errs.append(f"[alternative] vide pour {ref}")
        for champ in ("titre", "portion", "alternative"):
            if "OMW" in c[champ] or "OnMyWay" in c[champ]:
                errs.append(f"[{champ}] mention OMW pour {ref}")
            plie = fold_txt(c[champ])
            for frag in JARGON_INTERNE:
                if frag in plie:
                    errs.append(
                        f"[ton] jargon de veille « {frag.strip()} » dans {champ} pour {ref} : "
                        f"ce champ s'adresse au randonneur, décrire l'état ACTUEL du terrain "
                        f"et pas le déroulé de la veille (l'historique va en « Zone (détails) »)")
            if TIRETS_LONGS.search(c[champ]):
                errs.append(
                    f"[ton] tiret cadratin dans {champ} pour {ref} : c'est le marqueur "
                    f"d'écriture IA le plus reconnaissable. Un point, une virgule, "
                    f"deux-points ou des parenthèses font le travail.")
            if emojis(c[champ]):
                errs.append(
                    f"[ton] emoji « {''.join(emojis(c[champ])[:3])} » dans {champ} pour "
                    f"{ref} : la gravité est déjà portée par le champ `sev:` et par la "
                    f"couleur de la carte.")
        closed_c = "CLÔTURÉ" in c["statut"].upper()
        if sev_class(c["sev"]) == "haute" and not closed_c:
            plie = fold_txt(c["portion"])
            marq = next((m for m in HYPO_MARQUEURS if m in plie), None)
            age = _age_jours(c["detection"])
            if marq and age is not None and age > HYPO_DELAI_JOURS:
                errs.append(
                    f"[hypothèse] alerte rouge encore adossée à « {marq} » {age} jours après "
                    f"détection pour {ref} — soit la source est trouvée et l'alerte est "
                    f"confirmée, soit on dégrade en MOYENNE et on écrit noir sur blanc au "
                    f"lecteur ce qui n'est PAS publié (ex. « aucun arrêté publié à ce jour "
                    f"sur le site de la préfecture »)")
        if categorize(c) is None:
            errs.append(f"[catégorie] type orphelin « {c['type']} » pour {ref} — "
                        "ajouter la catégorie ou le mot-clé dans referentiel/categories.json")
    for b in (bivouac or []):
        ref = f"bivouac:{b['nom'][:40]}"
        if b["regle"] not in REGLE_META:
            errs.append(f"[bivouac] règle inconnue « {b['regle']} » pour {ref}")
        if not b["source_url"].strip():
            errs.append(f"[bivouac] source manquante pour {ref}")
        if not b["conditions"].strip():
            errs.append(f"[bivouac] conditions vides pour {ref}")
        if b["statut"].upper() not in ("FAIT", "HYPOTHESE", "HYPOTHÈSE"):
            errs.append(f"[bivouac] statut invalide « {b['statut']} » pour {ref}")
    return errs


# La seule ligne du site qui nomme sa société, et la seule page où elle a le droit d'être (choix du
# 01/01/2027). Ailleurs, et surtout dans une alerte, le contrôle bloque. Les mêmes données que les
# mentions légales publiées sur omw-app.com.
EDITEUR = ("OMW Studio, SARL au capital de 1 000 €, 17 avenue des Mésanges, 66300 Llupia. "
           "RCS Perpignan 994 296 499, TVA FR23994296499")
PAGE_EDITEUR = "/a-propos/"
TEXTE_HORS_SCRIPT = re.compile(r"<(script|style)\b.*?</\1>", re.S)
LIEN_INTERNE = re.compile(r'(?:href|src)="(/[^"]*)"')


def sans_editeur(h: str) -> str:
    """La page sans sa ligne d'éditeur, quelle que soit la forme des apostrophes et des espaces."""
    def plat(t):
        return re.sub(r"[\u00a0\u202f]|&nbsp;", " ", t.replace("’", "'"))
    return plat(h).replace(plat(EDITEUR), "", 1)


def qa_pages(pages: dict, plan: dict, fichiers: set, cards) -> tuple:
    """Valide le SITE RENDU : ce qu'un moteur ou un lecteur reçoit vraiment. Retourne
    (violations, avertissements) : un titre en double nuit au référencement, il ne justifie
    pas de retenir les alertes du jour."""
    errs, warns, titres, descriptions = [], [], {}, {}
    ancres = {u: set(re.findall(r'\bid="([^"]+)"', h)) for u, h in pages.items()}
    for url, h in pages.items():
        nu = TEXTE_HORS_SCRIPT.sub("", h)
        if re.search(r"OMW|On ?My ?Way", sans_editeur(h) if url == PAGE_EDITEUR else h):
            errs.append(f"[page] mention OMW/OnMyWay dans {url}")
        for motif, nom in (("**", "markdown gras"), ("\\|", "pipe échappé"), ("[[", "wikilien"),
                           ("]]", "wikilien")):
            if motif in nu:
                errs.append(f"[page] {nom} non rendu dans {url}")
        if len(re.findall(r"<title>", h)) != 1 or len(re.findall(r"<h1\b", h)) != 1:
            errs.append(f"[structure] il faut un <title> et un <h1> dans {url}")
        if UMAMI_WEBSITE_ID and UMAMI_WEBSITE_ID not in h:
            errs.append(f"[analytics] script de mesure absent de {url}")
        if f'<link rel="canonical" href="https://www.alertes-rando.info{url}">' not in h:
            errs.append(f"[seo] adresse canonique absente ou fausse dans {url}")
        indexable = 'content="noindex' not in h
        if url != "/404.html" and indexable != (url in plan):
            errs.append(f"[seo] {url} : le sitemap et la balise noindex se contredisent")
        titre = re.search(r"<title>(.*?)</title>", h)
        desc = re.search(r'<meta name="description" content="([^"]*)"', h)
        if indexable and titre and desc:
            for valeur, vus, nom in ((titre.group(1), titres, "titre"),
                                     (desc.group(1), descriptions, "description")):
                if not valeur.strip():
                    errs.append(f"[seo] {nom} vide dans {url}")
                if valeur in vus:
                    warns.append(f"{nom} identique sur {vus[valeur]} et {url}")
                vus[valeur] = url
        for bloc in re.findall(r'<script type="application/ld\+json">(.*?)</script>', h, re.S):
            try:
                json.loads(bloc)
            except ValueError:
                errs.append(f"[seo] données structurées illisibles dans {url}")
        for lien in set(LIEN_INTERNE.findall(nu)):
            chemin, _, ancre = html.unescape(lien).partition("#")
            if chemin in pages:
                if ancre and ancre not in ancres[chemin]:
                    errs.append(f"[lien] ancre #{ancre} introuvable dans {chemin} (depuis {url})")
            elif chemin.lstrip("/") not in fichiers:
                errs.append(f"[lien] {chemin} n'existe pas (depuis {url})")
    for c in cards:
        if f"/alertes/{slug_cle(c['cle'])}/" not in pages:
            errs.append(f"[structure] aucune page pour {c['_fichier']}")
    accueil = pages.get("/", "")
    n_actives = sum(1 for c in cards if not est_close(c))
    if accueil.count('<article class="card') != n_actives:
        errs.append(f"[structure] l'accueil porte {accueil.count('<article class=')} cartes pour "
                    f"{n_actives} alertes actives")
    if 'id="q"' not in accueil or 'id="noresult"' not in accueil:
        errs.append("[structure] recherche sentier absente de l'accueil")
    return errs, warns


TITRE_LONG = 76


def titres_warnings(cards) -> list:
    """Champs `titre:` et `sentiers:` manquants ou à reprendre. Non bloquant : une fiche sans
    titre sort avec un titre composé automatiquement, correct mais terne."""
    out = []
    for c in cards:
        if not c.get("titre", "").strip():
            out.append(f"{c['_fichier'][:60]} : `titre:` absent, titre automatique "
                       f"« {titre_de(c)} »")
        elif len(c["titre"]) > TITRE_LONG:
            out.append(f"{c['_fichier'][:60]} : titre de {len(c['titre'])} caractères "
                       f"(viser 65, {TITRE_LONG} au plus)")
        if not c.get("sentiers", "").strip():
            out.append(f"{c['_fichier'][:60]} : `sentiers:` absent, détection automatique "
                       f"{sentiers_de(c) or 'vide'}")
    connus, compte = {s["nom"] for s in load_sentiers_pages()}, {}
    for c in cards:
        for s in sentiers_de(c):
            compte[s] = compte.get(s, 0) + (not est_doublon(c))
    for s, n in sorted(compte.items()):
        if n > 1 and s not in connus:
            out.append(f"{s} : {n} alertes et pas de page, l'ajouter à "
                       f"referentiel/sentiers-pages.csv")
    return out


def liste_avertissements(nom: str, warns: list, explication: str, n: int = 12) -> None:
    if not warns:
        return
    print(f"⚠ {nom} : {len(warns)} {explication}", file=sys.stderr)
    for w in warns[:n]:
        print("  ~ " + w, file=sys.stderr)
    if len(warns) > n:
        print(f"  … et {len(warns) - n} autre(s)", file=sys.stderr)


def ecrire(pages: dict, fichiers: dict) -> None:
    """Écrit le site dans _site/, reconstruit de zéro : une page retirée ne survit pas."""
    if OUT.exists():
        shutil.rmtree(OUT)
    for url, contenu in pages.items():
        cible = OUT / (url.lstrip("/") if url.endswith(".html") else f"{url.lstrip('/')}index.html")
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_text(contenu, encoding="utf-8")
    for chemin, contenu in fichiers.items():
        cible = OUT / chemin
        cible.parent.mkdir(parents=True, exist_ok=True)
        cible.write_bytes(contenu)


def build():
    import indexnow
    import pages as gabarits      # ici et non en tête : pages.py importe ce module

    if not LIVRABLES.is_dir():
        print(f"introuvable : {LIVRABLES}", file=sys.stderr)
        return 1

    digests = [(p.stem.replace("digest_", ""), p.read_text(encoding="utf-8"))
               for p in sorted(LIVRABLES.glob("digest_*.md"), reverse=True)]
    bivouac, cards = load_bivouac(), load_alertes()
    actives = [c for c in cards if not est_close(c)]

    zones, non_mappees = zones_carte(actives, load_zones_coords())
    liste_avertissements(
        "carte", [f"zone « {z} » (clé {cle[:60]})" for z, cle in non_mappees],
        "alerte(s) active(s) dont la zone n'est pas mappable vers referentiel/zones-coords.csv "
        "(aucun marqueur, enrichir le CSV ou la table ALIAS_ZONE) :", 20)
    liste_avertissements(
        "région", [f"{c['cle'][:70]}" for c in cards if region_de(c) is None],
        "alerte(s) sans région (enrichir referentiel/regions.csv) :")

    if digests:
        latest_iso = digests[0][0]
    else:
        verifs = [c["verif"][:10] for c in cards
                  if re.match(r"^\d{4}-\d{2}-\d{2}", c["verif"])]
        latest_iso = max(verifs) if verifs else date.today().isoformat()

    errs = qa_check(cards, bivouac) + registry_integrity_errors() + digest_ton_errors()
    pages, plan, fichiers, doublons = {}, {}, {}, []
    if not any(x.startswith("[url]") for x in errs):   # deux fiches pour une même page
        ctx = gabarits.Contexte(cards, digests, bivouac, zones, latest_iso)
        pages, plan, statiques = gabarits.construire(ctx)
        fichiers = {**statiques, f"{indexnow.CLE}.txt": indexnow.CLE.encode(),
                    "robots.txt": gabarits.ROBOTS.encode(),
                    "sitemap.xml": gabarits.sitemap(plan).encode()}
        errs_pages, doublons = qa_pages(pages, plan, set(fichiers), cards)
        errs += errs_pages
    liste_avertissements(
        "ton", ton_warnings(cards),
        "fiche(s) dont « Zone (détails) » raconte encore le déroulé de la veille au lieu de "
        "l'état du terrain (non bloquant, à nettoyer au prochain passage sur la fiche) :")
    liste_avertissements("titres", titres_warnings(cards) + doublons,
                         "point(s) à reprendre pour les pages (non bloquant) :")
    import anglais
    liste_avertissements("anglais", [f"{q} : {motif}" + (f" (empreinte {emp})" if emp else "") for q, motif, emp in anglais.controle(cards, bivouac, load_reperes())],
                         "texte(s) anglais non affiché(s), la page renvoie au français (non bloquant) :")
    liste_avertissements("repères", reperes_warnings(latest_iso),
                         "ligne(s) de referentiel/sentiers-reperes.csv à reprendre (non bloquant) :")
    if errs:
        print(f"QA ÉCHEC — {len(errs)} violation(s), site NON écrit :", file=sys.stderr)
        for e in errs:
            print("  ✗ " + e, file=sys.stderr)
        print("→ corriger le registre (ou signaler un bug générateur) puis relancer ; "
              "boucler jusqu'à exit 0. NE PAS PUBLIER.", file=sys.stderr)
        return 2
    ecrire(pages, fichiers)

    masse = sum(_tailles_courantes().values())
    print(f"OK (QA passée) → {OUT}  ({len(actives)} actives, {len(cards) - len(actives)} "
          f"clôturées, {len(digests)} digests ; {len(pages)} pages dont {len(plan)} au sitemap ; "
          f"registre {masse} car. / {len(cards)} fichiers)")
    if bivouac:   # suivi de la veille bivouac hebdomadaire (non bloquant)
        hypo = sum(1 for b in bivouac if b["statut"].upper().startswith("HYPO"))
        print(f"   bivouac : {len(bivouac)} fiches, {hypo} HYPOTHESE, "
              f"plus ancienne vérif {min(b['date_verif'] for b in bivouac)}")
    return 0


if __name__ == "__main__":
    # pages.py fait `import build_site` : sans cette ligne il chargerait un second exemplaire
    # de ce module à côté de __main__.
    sys.modules.setdefault("build_site", sys.modules["__main__"])
    sys.exit(build())
