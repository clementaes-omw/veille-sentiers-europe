"""
Les affiches du site : tuiles de l'accueil, têtes des pages de sentier et d'alerte.

Une affiche pose sur une carte un nombre énorme, un galet, un nom de lieu. Tout est calculé
depuis le registre du jour : quelle fermeture ouvre l'accueil, quelle carte la montre, où tient
le texte sans couvrir le sentier. Les places sont en unités de la toile (390 au téléphone,
1440 à l'ordinateur, voir style.css).
"""
import functools
import re
import sys
import textwrap
from collections import OrderedDict
from datetime import date

import build_site as b
import dessin as d
import mots as m

ILES_LISTE = ("reunion", "gomera", "majorque", "jersey", "tenerife", "wight", "guernesey", "madere",
              "ouessant")


def t(s: str) -> str:
    import pages
    return pages.t(s)


def url(c) -> str:
    return f"/alertes/{b.slug_cle(c['cle'])}/"


def rouge(c) -> bool:
    return b.sev_class(c["sev"]) == "haute"


# ---------------------------------------------------------------- où placer une alerte

# L'en-tête d'ordinateur : le nom du site à gauche, la navigation à droite. Le sentier passe entre.
EN_TETE = ((0, 0, 330, 84), (800, 0, 1440, 84))

_PLACES = {}
_CARTES = [True]


def sans_panne(f):
    """Un dessin raté ne bloque jamais la mise à jour du matin : la même tuile, sans carte."""
    @functools.wraps(f)
    def garde(*a, **k):
        try:
            return f(*a, **k)
        except Exception as e:                        # noqa: BLE001
            if not _CARTES[0]:
                raise
            print(f"⚠️  carte abandonnée ({f.__name__}) : {type(e).__name__} {e}", file=sys.stderr)
            _CARTES[0] = False
            try:
                return f(*a, **k)
            finally:
                _CARTES[0] = True
    return garde


def place(c, sentier=None):
    """(sentier, [points en km]) d'une alerte sur la côte, ou None. La commune nommée par le titre
    suffit ; deux noms à plus de 40 km l'un de l'autre sont un homonyme, on garde le premier."""
    if not _CARTES[0]:
        return None
    cle = (c["cle"], sentier)
    if cle not in _PLACES:
        _PLACES[cle] = None
        for s in ([sentier] if sentier else b.sentiers_de(c)):
            pts = d.situe(s, b.titre_de(c))
            if pts:
                loin = not m.etendue(b.titre_de(c), b.sentiers_de(c)) and abs(pts[0][0] - pts[-1][0]) + abs(pts[0][1] - pts[-1][1]) > 40
                _PLACES[cle] = (s, pts[:1] if loin else pts)
                break
    return _PLACES[cle]


def _fermeture(c, ech, defaut, mini) -> tuple:
    """(points, demi-longueur en unités) du trait plein. Le registre donne parfois une longueur
    (« sur 1,8 km ») ; sinon le trait a une longueur de convention, et la page le dit."""
    premiere = re.split(r"(?<=[.])\s", c["portion"].replace("**", ""))[0]
    k = re.search(r"\bsur (?:environ |près de |plus de )?(\d+(?:,\d+)?) km\b", premiere)
    demi = float(k[1].replace(",", ".")) / 2 * ech if k else defaut
    return place(c)[1], max(mini, demi), m.etendue(b.titre_de(c), b.sentiers_de(c))


def fermee(c) -> bool:
    return bool(m.FERME.search(b.titre_de(c)))


def _traits(cards, ech, defaut, mini, seulement_rouges=False) -> dict:
    """Répartit des alertes placées entre traits pleins et gros points."""
    fermes, points = [], []
    for c in cards:
        if fermee(c) and (rouge(c) or not seulement_rouges):
            fermes.append(_fermeture(c, ech, defaut, mini))
        else:
            points.append(place(c)[1])
    return dict(fermes=fermes, points=points)


# ---------------------------------------------------------------- enseigne : le nom du sentier en géant

def court(sentier: str) -> str:
    m2 = re.match(r"GR®\s*(\S+)$", sentier)
    return m2[1] if m2 else ""


def enseigne(sentier, tel, ordi, *, tw=None, ow=None) -> tuple:
    """(html, boîte au téléphone, boîte à l'ordinateur). tel et ordi = (x, y, taille pour deux
    chiffres) ; trois chiffres ou plus rétrécissent pour garder la même largeur."""
    n = court(sentier)
    if n:
        k = {1: 1, 2: 1, 3: .74}.get(len(n), .62)
        tt, to = tel[2] * k, ordi[2] * k
        def boite(x, y, q):
            return (x - 6, y - 4, x + q * 1.05 * (.44 + .56 * len(n)) + 6, y + q * .92)
        return (d.numero(sentier, tel[:2], ordi[:2], round(tt), round(to)),
                boite(*tel[:2], tt), boite(*ordi[:2], to))
    lignes = 2 if len(sentier) > 11 else 1
    tt, to = tel[2] * .36, ordi[2] * .34
    mots = sentier.split(" ")
    large = max(len(x) for x in mots) if lignes == 1 else max(len(x) for x in d_coupe(sentier))
    texte = "<br>".join(t(x) for x in (d_coupe(sentier) if lignes > 1 else [sentier]))
    h = lignes * 1.04
    return (d.pose(texte, tel[:2], ordi[:2], "ar-nom", f"--t:{tt:.0f};--to:{to:.0f}"),
            (tel[0] - 6, tel[1] - 4, tel[0] + tt * .56 * large + 8, tel[1] + tt * h + 6),
            (ordi[0] - 6, ordi[1] - 4, ordi[0] + to * .56 * large + 10, ordi[1] + to * h + 8))


def d_coupe(nom: str) -> list:
    """Un nom sur deux lignes les plus égales possible."""
    mots = nom.split(" ")
    i = min(range(1, len(mots)), key=lambda k: abs(len(" ".join(mots[:k])) - len(" ".join(mots[k:]))),
            default=0)
    return [" ".join(mots[:i]), " ".join(mots[i:])] if i else [nom]


def _boite_galet(g, x, y, larg):
    f = d.GALETS[g]
    return (x - 4, y - 4, x + larg + 4, y + larg * f["h"] / f["w"] + 4)


def meilleure_place(vue, g, larg, candidats, boites, marge=0):
    """La place d'un galet qui cache le moins de sentier sans toucher un texte."""
    def note(p):
        bo = _boite_galet(g, *p, larg)
        choc = sum(not (bo[2] < q[0] or bo[0] > q[2] or bo[3] < q[1] or bo[1] > q[3]) for q in boites)
        return choc * 1e6 + d.encombre(vue, [bo])
    return min(candidats, key=note)


def noms_poses(vue, groupes, boites, corps, ecart, quand, droite=False) -> str:
    """Étiquettes des lieux, visibles sur une seule des deux toiles."""
    out = ""
    for nom, x, y in d.etiquettes(vue, groupes, boites, corps, ecart):
        cls = f"ar-lieu ar-lieu--{quand}"
        out += d.pose(t(nom), (x, y), (x, y), cls)
    return out


# ---------------------------------------------------------------- tête de l'accueil

# Cadrages relevés à la main pour la Bretagne ; les autres côtes se cadrent toutes seules.
CADRES = {"GR®34": dict(tel=("loin", 3.86, 13.2, 20.5), ordi=("loin", 4.75, -6, 9))}


def groupes_rouges(rouges) -> list:
    """[(sentier, [alertes])…] : le sentier le plus touché d'abord, puis ceux qui ont une carte,
    puis une photo, puis les fiches les plus récentes."""
    g = OrderedDict()
    for c in rouges:
        s = (b.sentiers_de(c) or [""])[0]
        g.setdefault((s, "" if s else c["cle"]), []).append(c)      # sans sentier : chacune pour soi

    def rang(x):
        s, cs = x
        return (-len(cs), 0 if any(place(c) for c in cs) else 1 if s in d.photos() else 2,
                [-int(x) for x in re.findall(r"\d+", cs[0]["detection"])[:3]])
    return sorted(((k[0], cs) for k, cs in g.items()), key=rang)


def titre_groupe(sentier, cards) -> str:
    """« Fermé pour la tempête Éric à Brest, Lannion et Trébeurden »."""
    titres = [b.titre_de(c) for c in cards]
    if len(cards) == 1:
        return m.sans_sentier(titres[0], b.sentiers_de(cards[0]))
    communes = [re.match(rf"{re.escape(sentier)} à ([^:]+?) : ", x) for x in titres]
    if all(communes) and all(fermee(c) for c in cards) and len(cards) <= 4:
        noms = [x[1] for x in communes]
        if not any(re.match(r"L[ea]s? ", x) for x in noms):
            tempete = [re.search(r"tempête [A-ZÉÈ]\w+", x) for x in titres]
            cause = (f" pour la {tempete[0][0]}" if all(tempete) and len({x[0] for x in tempete}) == 1
                     else "")
            return f"Fermé{cause} à {', '.join(noms[:-1])} et {noms[-1]}"
    return f"{len(cards)} alertes rouges sur {'le ' if sentier.startswith('GR') else ''}{sentier}"


def _en_lignes(cards) -> list:
    """Les alertes qui tiennent dans la première tuile. Les autres vont dans « autres alertes rouges »."""
    return cards if len(cards) <= 4 and all(m.sans_alternative(c) for c in cards) else cards[:3]


def _lignes(cards, ref) -> str:
    """Un lieu, sa date, son alternative : une ligne par alerte."""
    sans = all(m.sans_alternative(c) for c in cards)
    li = ""
    for c in cards:
        lieu, phrase = m.decoupe(b.titre_de(c), b.sentiers_de(c))
        alt = "" if sans else f'<span class="ar-alt">{t(alternative_courte(c))}</span>'
        li += (f'<li><a href="{url(c)}"><b>{t(lieu)}</b><span>{t(m.quand(c, ref) or phrase)}{alt}'
               f'</span></a></li>')
    fin = ('<p class="ar-texte">Alternative : aucune connue. Reporter l\'étape.</p>' if sans else "")
    return f'<ul class="ar-lignes">{li}</ul>{fin}'


def alternative_courte(c, n=90, entiere=False) -> str:
    """« Alternative : … » en `n` caractères. `entiere` : dit aussi pourquoi il n'y en a pas."""
    import pages
    if entiere and m.sans_alternative(c) and len(c["alternative"]) > 40:
        nu = pages.texte_nu(c["alternative"])
        return pages.coupe("Alternative : " + nu[:1].lower() + nu[1:], n)
    if m.sans_alternative(c):
        return "Alternative : aucune connue"
    titre, suite = m.alternative_titre(pages.texte_nu(c["alternative"]))
    return pages.coupe(titre if titre != "Alternative" else f"Alternative : {suite[:1].lower() + suite[1:] if m.COURANT.match(suite) else suite}", n)


@sans_panne
def une_accueil(ctx, intro) -> tuple:
    """(html, alertes montrées). La première tuile : la fermeture qui touche le plus de monde."""
    ref = date.fromisoformat(ctx.latest)
    groupes = groupes_rouges(ctx.rouges)
    if groupes:
        sentier, cards = groupes[0]
        titre = titre_groupe(sentier, cards)
        galet = f"<b>{len(ctx.rouges)}</b>{'alertes<br>rouges' if len(ctx.rouges) > 1 else 'alerte<br>rouge'}"
    else:                                     # aucune alerte rouge : la côte la plus touchée, en points
        sentier = max(d.COTES, key=lambda s: sum(1 for c in ctx.actives if place(c, s) and s in b.sentiers_de(c)))
        cards = [c for c in ctx.actives if sentier in b.sentiers_de(c) and place(c, sentier)]
        titre = f"Aucune alerte rouge au {ctx.etat_au()}"
        galet = f"<b>{len(ctx.actives)}</b>alertes<br>actives"
    placees = [c for c in cards if place(c)]
    lt = 2 + int(len(titre) / 13.2)
    lo = 1 + int(len(titre) / 27)
    cote = (1028, 868 - 58 * min(4, len(cards)) - (0 if len(cards) > 1 else 90), 1420, 880)
    boites_o = [*EN_TETE, (30, 620, 480, 880), cote, (620, 512, 1212, 528 + 41 * lo)]
    ens, bt, bo = enseigne(sentier, (112, 92, 124), (392, 236, 330)) if sentier else ("", (0,) * 4, (0,) * 4)
    boites_t = [bt, (190, 202, 384, 212 + 27 * lt), _boite_galet("gomera", 12, 364, 104), (-60, -500, d.TEL_LARGE, 0)]
    boites_o.append(bo)
    noms = ""
    if placees:
        s = place(placees[0])[0]
        pts = [p for c in placees for p in place(c)[1]]
        cx = sum(p[0] for p in pts) / len(pts), sum(p[1] for p in pts) / len(pts)
        etendue = max(max(abs(p[0] - cx[0]), abs(p[1] - cx[1])) for p in pts)
        if s in CADRES:
            vt = d.Vue(s, *CADRES[s]["tel"], 390, 480, haut=420, bas=330)
            vo = d.Vue(s, *CADRES[s]["ordi"], 1440, 900)
        else:
            et, eo = min(7.5, 150 / max(etendue, 1)), min(7.6, 420 / max(etendue, 1))
            vt = d.cadre_autour(s, cx, 390, 480, et, [(x, y) for x in (50, 90, 150, 220, 300) for y in (50, 90, 150, 300, 400)],
                                boites_t, "loin", haut=420)
            vo = d.cadre_autour(s, cx, 1440, 900, eo,
                                [(x, y) for x in (200, 300, 700, 900, 1050, 1250) for y in (180, 280, 420, 600)],
                                boites_o, "loin")
        gt = (12, 364)
        go = meilleure_place(vo, "gomera", 226, [(1140, 190), (1160, 110), (40, 330), (60, 130), (900, 110), (1180, 330)],
                             boites_o)
        boites_o.append(_boite_galet("gomera", *go, 226))
        svg_t, ft, qt = d.dessine(vt, **_traits(placees, vt.ech, 27, 9, True), boites=boites_t)
        svg_o, fo, qo = d.dessine(vo, **_traits(placees, vo.ech, 33, 12, True), boites=boites_o, e=1.35, r=13)
        lieux = [m.decoupe(b.titre_de(c), b.sentiers_de(c))[0] for c in placees]
        if rouge(cards[0]):
            for v, f, q, bx, corps, ecart, qd in ((vt, ft, qt, boites_t, 16, 14, "t"), (vo, fo, qo, boites_o, 20, 24, "o")):
                gr = d.groupe_noms([(n, p) for n, p in zip(lieux, _ordre(placees, f, q, True)) if p], 60 if qd == "t" else 80)
                noms += noms_poses(v, gr, bx, corps, ecart, qd)
        fond = svg_t + svg_o
    else:
        fond, gt, go = d.roches(), (12, 364), (1140, 190)
    cote_html = (_lignes(_en_lignes(cards), ref) if groupes and len(cards) > 1 else _seule(cards[0], ref) if groupes
                 else f'<p class="ar-texte">{b.html.escape(ctx.resume_sans_rouge)}</p>')
    href = url(cards[0]) if groupes and len(cards) == 1 else (ctx.url_sentier.get(sentier) or url(cards[0]))
    html = f"""<section class="ar-bande f-jaune ar-une">{intro}
<div class="ar-affiche" style="--h:474;--ho:900">{fond}{d.galet_pose("gomera", galet, gt, go, 104, 226, "ar-galet--nb")}{noms}
{ens}{d.pose(f'<h2 class="ar-titre ar-titre--pose"><a href="{href}">{t(titre)}</a></h2>', (194, 206), (626, 520), "ar-large")}</div>
<div class="ar-cote">{cote_html}</div></section>"""
    return html, (_en_lignes(cards) if groupes else [])


def _ordre(cards, pf, pp, seulement_rouges=False):
    """Positions rendues par dessine(), remises dans l'ordre des alertes."""
    f, p = iter(pf), iter(pp)
    return [next(f) if fermee(c) and (rouge(c) or not seulement_rouges) else next(p) for c in cards]


def _seule(c, ref) -> str:
    q = m.quand(c, ref)
    return (f'<p class="ar-texte">{t(m.maj(q))}{"." if q else ""} {t(alternative_courte(c, 190, True))}{"" if alternative_courte(c, 190, True)[-1] in ".…" else "."}</p>'
            f'{d.action(url(c), "Voir la fiche")}')


# ---------------------------------------------------------------- tuiles rouges de l'accueil

CRETE = ('<svg class="ar-crete" viewBox="0 0 390 60" preserveAspectRatio="none" aria-hidden="true">'
         '<path class="ar-sol" d="M-2 34C40 40 78 30 120 18C160 7 190 4 232 14C280 26 330 30 392 10V62H-2Z"/></svg>')


@sans_panne
def tuile_rouge(c, ref, champ) -> str:
    """Une alerte rouge en grande tuile : sa carte, sinon la photo de son sentier, sinon des galets."""
    sentiers = b.sentiers_de(c)
    s = sentiers[0] if sentiers else ""
    corps = (f'<h2 class="ar-titre"><a href="{url(c)}">{t(m.sans_sentier(b.titre_de(c), sentiers))}</a></h2>'
             f'<p class="ar-texte">{t(m.maj(m.quand(c, ref)))}{"." if m.quand(c, ref) else ""} '
             f'{t(alternative_courte(c, 190, True))}{"" if alternative_courte(c, 190, True)[-1] in ".…" else "."}</p>')
    niveau = "Alerte<br>rouge"
    photo = d.photos().get(s)
    if place(c):
        s, pts = place(c)
        haut_n = (0, 0) if len(court(s)) > 2 else (34, 56)      # deux chiffres sont plus hauts que trois
        ens, bt, bo = enseigne(s, (96, 342 - haut_n[0], 136), (232, 438 - haut_n[1], 232))
        g, gt, go = "belleile", (232, 50), (420, 96)
        bxt = [bt, _boite_galet(g, *gt, 134), (-60, 436, d.TEL_LARGE, 1400)]
        bxo = [bo, _boite_galet(g, *go, 220), (-60, 592, 800, 1400)]
        p, et, eo, yt, yo = pts[-1], 8.6, 13, (120, 180, 240, 290), (170, 250, 330, 400)
        if len(pts) > 1 and m.etendue(b.titre_de(c), sentiers):      # une longue partie : vue de plus loin, au-dessus du numéro
            p = ((pts[0][0] + p[0]) / 2, (pts[0][1] + p[1]) / 2)
            k = max(abs(pts[0][0] - pts[-1][0]), abs(pts[0][1] - pts[-1][1]), 1)
            et, eo, yt, yo = min(et, 180 / k), min(eo, 270 / k), (150, 170), (190, 215)
        vt = d.cadre_autour(s, p, 390, 480, et, [(x, y) for x in (110, 150, 190) for y in yt], bxt)
        vo = d.cadre_autour(s, p, 720, 640, eo, [(x, y) for x in (170, 230, 300) for y in yo], bxo)
        svg_t, ft, qt = d.dessine(vt, **_traits([c], vt.ech, 22, 12), boites=bxt, e=1.05)
        svg_o, fo, qo = d.dessine(vo, **_traits([c], vo.ech, 34, 18), boites=bxo, e=1.35)
        lieu = m.decoupe(b.titre_de(c), sentiers)[0]
        noms = "".join(noms_poses(v, [(lieu.split(", ")[-1:], q[0], [q[0]])], bx, cp, ec, qd) for v, q, bx, cp, ec, qd in
                       ((vt, _ordre([c], ft, qt), bxt, 16, 16, "t"), (vo, _ordre([c], fo, qo), bxo, 20, 24, "o")) if q[0])
        haut = (f'<div class="ar-affiche ar-haut" style="--h:440;--ho:600">{svg_t}{svg_o}'
                f'{d.galet_pose(g, niveau, gt, go, 134, 220)}{noms}{ens}</div>')
    elif photo:
        ens = enseigne(s, (16, 148, 172), (40, 236, 320))[0]
        img = d.image(photo["fichier"], [int(x) for x in photo["largeurs"].split("|")], photo["alt"],
                      sizes="(max-width:1179px) 100vw, 710px")
        haut = (f'<div class="ar-affiche ar-haut ar-tramee" style="--h:352;--ho:600">{img}{CRETE}{ens}'
                f'{d.galet_pose("wight", niveau, (244, 24), (452, 70), 124, 200)}</div>')
        corps += f'<p class="ar-credit">{t(photo["legende"])}.</p>'
    else:
        ens = enseigne(s, (20, 150, 150), (40, 236, 300))[0] if s else ""
        haut = (f'<div class="ar-affiche ar-haut" style="--h:320;--ho:560">{d.roches()}{ens}'
                f'{d.galet_pose("belleile", niveau, (232, 24), (440, 60), 128, 210)}</div>')
    return f'<section class="ar-bande {champ}">{haut}\n{corps}</section>'


def galet_sentiers(c, i) -> str:
    """Le galet d'une petite alerte : ses sentiers, sur deux lignes au plus."""
    noms = b.sentiers_de(c)[:2]
    if not noms:
        r = b.region_de(c)
        noms = d_coupe(r["nom"]) if r and len(r["nom"]) <= 20 else ["Alerte", "rouge"]
    elif len(noms) == 1 and " " in noms[0]:
        noms = d_coupe(noms[0])
    plus = max(len(x) for x in noms)
    corps = "" if plus <= 7 else f' style="font-size:{max(.52, 7.6 / plus):.2f}em"'
    ile = ILES_LISTE[i % len(ILES_LISTE)]
    if plus > 7 and ile in ("ouessant", "guernesey"):      # un nom long demande un galet large
        ile = "wight"
    return d.galet(ile, f'<span{corps}>{"<br>".join(t(x) for x in noms)}</span>')


def autres_rouges(cards) -> str:
    if not cards:
        return ""
    li = "".join(
        f'<li><a href="{url(c)}"><div>{galet_sentiers(c, i)}</div><p>{t(m.sans_sentier(b.titre_de(c), b.sentiers_de(c)))}'
        f'<b>{t(alternative_courte(c, 80))}</b></p></a></li>' for i, c in enumerate(cards))
    n = len(cards)
    titre = f"{n} autres alertes rouges" if n > 1 else "Une autre alerte rouge"
    return (f'<section class="ar-bande ar-libre f-sable"><h2 class="ar-titre">{titre}</h2>'
            f'<ul class="ar-galets">{li}</ul></section>')


@sans_panne
def tuile_orange(ctx, montre) -> str:
    """Le nombre d'alertes orange, la côte la plus touchée après celle de la tête, le palmarès."""
    orange = [c for c in ctx.actives if b.sev_class(c["sev"]) == "moyenne"]
    if not orange:
        return ""
    compte = {}
    for c in orange:
        for s in b.sentiers_de(c):
            compte[s] = compte.get(s, 0) + 1
    tetes = sorted((s for s in compte if s in ctx.url_sentier), key=lambda s: -compte[s])[:5]
    cotes = [s for s in tetes if s in d.COTES and s != montre and compte[s] > 1]
    n = str(len(orange))
    ens = d.pose(n, (14, 46), (36, 90), "ar-numero", f"--t:{150 if len(n) < 3 else 112};--to:{420 if len(n) < 3 else 320}")
    fond, nom = d.roches(), ""
    if cotes:
        s = cotes[0]
        bt, bo = [(6, 40, 210, 260)], [(24, 80, 620, 540)]
        if s in CADRES_ORANGE:
            q = CADRES_ORANGE[s]
            vt, vo = d.Vue(s, *q["tel"], 390, 330), d.Vue(s, *q["ordi"], 1440, 560)
        else:
            vt = d.cadre_entier(s, 390, 330, (150, 20, 380, 320), "petit")
            vo = d.cadre_entier(s, 1440, 560, (600, 40, 1400, 530), "loin")
        ps = [place(c, s)[1] for c in orange if s in b.sentiers_de(c) and place(c, s)]
        fond = (d.dessine(vt, points=ps, boites=bt, e=.95, r=6.5)[0]
                + d.dessine(vo, points=ps, boites=bo, e=1.35, r=13)[0])
        nom = d.pose(t(s), (370, 286), (1392, 540), "ar-lieu ar-pose--droite")
    li = "".join(f'<li><a href="{ctx.url_sentier[s]}"><span>{t(s)}</span><span>{compte[s]}</span></a></li>' for s in tetes)
    mot = "alertes orange" if len(orange) > 1 else "alerte orange"
    return f"""<section class="ar-bande f-orange"><div class="ar-affiche" style="--h:330;--ho:600">{fond}{ens}{d.pose(f'<h2 class="ar-titre">{mot}</h2>', (20, 178), (48, 440), "ar-etroit")}{nom}</div>
<ul class="ar-comptes">{li}<li><a href="#orange">Voir {"les " + n if len(orange) > 1 else "l'alerte"}{d.FLECHE}</a></li></ul></section>"""


CADRES_ORANGE = {"South West Coast Path": dict(tel=("petit", 2.05, -14, 6), ordi=("loin", 3.2, -169, -16))}


def tuile_infos(n: int) -> str:
    if not n:
        return ""
    mot = "infos à savoir" if n > 1 else "info à savoir"
    return (f'<section class="ar-bande ar-infos f-petrole"><a href="#infos">'
            f'{d.image("infos", [780, 1416], "", sizes="100vw")}'
            f'{d.galet("jersey", f"<b>{n}</b>{mot}<br>avant de partir", "ar-galet--nb")}</a></section>')


# ---------------------------------------------------------------- tête d'un sentier

@sans_panne
def une_sentier(ctx, s, act, h1, etat) -> tuple:
    """(html, a une carte)."""
    nom, n = s["nom"], len(act)
    galet = f"<b>{n}</b>{'alertes' if n > 1 else 'alerte'}" if n else "<b>0</b>alerte"
    if nom not in d.COTES or not _CARTES[0]:
        num = d.numero(nom, (0, 0), (0, 0), 0, 0) if court(nom) else ""
        long = " ar-numero--long" if len(court(nom)) > 2 else ""
        num = num.replace('class="ar-pose ar-numero"', f'class="ar-numero ar-numero--libre{long}"') if num else ""
        num = re.sub(r' style="[^"]*"', "", num, count=1)
        return f"""<section class="ar-bande f-jaune ar-plate{' ar-plate--num' if num else ''}">{d.roches(("minorque", "guernesey", "reunion"))}
<div class="ar-plate-in"><div class="ar-intro"><h1 class="ar-titre ar-titre--h1">{h1}</h1>{etat}</div>
<div class="ar-signe">{num}{d.galet("reunion", galet, "ar-galet--nb")}</div></div></section>""", False
    placees = [c for c in act if place(c, nom)]
    if nom == "GR®34":
        vt = d.Vue(nom, "petit", 1.47, 8, 12, 390, 280, haut=420, bas=900)
        vo = d.Vue(nom, "loin", 4.75, -6, 9, 1440, 900)
        ou_t, ou_o = [(16, 22)], [(420, 250)]
    else:
        num = bool(court(nom))
        vt = d.cadre_entier(nom, 390, 280, (22, -20 if num else -96, 368, 262), "petit")
        vt = d.Vue(nom, "petit", vt.ech, vt.ox, vt.oy, 390, 280, haut=420, bas=900)
        vo = d.cadre_entier(nom, 1440, 900, (330 if num else 480, 110, 1390, 850), "loin")
        ou_t = [(16, 22), (150, 22), (150, 270), (16, 270), (120, 150)]
        ou_o = [(420, 250), (60, 130), (60, 300), (760, 540), (700, 420), (640, 130), (820, 130), (820, 600)]
    ens, bt, bo = "", (0, 0, 1, 1), (0, 0, 1, 1)
    if court(nom):                             # sinon le nom est déjà dans le titre : la carte suffit
        def libre(vue, xs, i, dy=0):
            def note(p):
                x = enseigne(nom, (*p, 108), (*p, 330))[i]
                x = (x[0], x[1] - dy, x[2], x[3] - dy)
                sort = max(0, x[2] - vue.w) + max(0, x[3] + dy - (392 if i == 1 else 880))
                sur = i == 2 and x[0] < 480 and x[3] > 600
                return d.encombre(vue, [x]) + sort * 50 + sur * 5000
            return min(xs, key=note)
        ens, bt, bo = enseigne(nom, (*libre(vt, ou_t, 1, 112), 108), (*libre(vo, ou_o, 2), 330))
    boites_o = [*EN_TETE, (30, 600, 480, 880), bo]
    bt2 = (bt[0], bt[1] - 112, bt[2], bt[3] - 112)
    gt = meilleure_place(vt, "reunion", 118, [(214, 78), (258, -92), (14, 150), (250, 150), (130, 150), (14, -90), (150, -60)], [bt2])
    go = meilleure_place(vo, "reunion", 236, [(1130, 356), (1160, 110), (1170, 640), (760, 620), (560, 110), (60, 330), (900, 330)], boites_o)
    bx_t = [bt2, _boite_galet("reunion", *gt, 118)]
    boites_o.append(_boite_galet("reunion", *go, 236))
    svg_t, ft, qt = d.dessine(vt, **_traits(placees, vt.ech, 10, 6, True), boites=bx_t, e=.76, pas=9.7, f=9,
                              style="top:calc(112*var(--u))")
    svg_o, fo, qo = d.dessine(vo, **_traits(placees, vo.ech, 33, 12, True), boites=boites_o, e=1.35, r=13)
    lieux = [m.decoupe(b.titre_de(c), b.sentiers_de(c))[0].split(", ")[0] for c in placees]
    pt, po = _ordre(placees, ft, qt, True), _ordre(placees, fo, qo, True)
    g_t = d.groupe_noms([(n2, p) for n2, p, c in zip(lieux, pt, placees) if p and rouge(c)], 40)
    g_o = d.groupe_noms([(n2, p) for n2, p in zip(lieux, po) if p], 64)
    tous_t = [p for p in pt if p]
    noms = "".join(d.pose(t(a), (x, y + 112), (0, 0), "ar-lieu ar-lieu--t")
                   for a, x, y in d.etiquettes(vt, g_t, bx_t, 14, 9, tous_t))
    noms += noms_poses(vo, g_o, boites_o, 20, 22, "o")
    style = ";--etiq:var(--fort);--etiq-t:var(--fond)"
    return f"""<section class="ar-bande f-jaune ar-une ar-une--sentier"><div class="ar-affiche" style="--h:392;--ho:900">{svg_t}{svg_o}{ens}
{d.galet_pose("reunion", galet, (gt[0], gt[1] + 112), go, 118, 236, "ar-galet--nb", style[1:])}{noms}</div>
<div class="ar-intro"><h1 class="ar-titre">{h1}</h1>{etat}</div></section>""", True


def ordre_du_sentier(cards, nom) -> list:
    """Les alertes placées dans l'ordre où le marcheur les rencontre, les autres ensuite."""
    v = d.Vue(nom, "loin", 1, -400, -400, 2000, 2000)
    def cle(c):
        q = v.pose(place(c, nom)[1][-1]) if place(c, nom) else None
        return (0, q[0], q[1]) if q else (1, 0, 0)
    return sorted(cards, key=cle)


# ---------------------------------------------------------------- tête d'une alerte

@sans_panne
def une_alerte(c, champ, niveau, titre) -> tuple:
    """(html, a une carte)."""
    galets = {"f-rouge": "guernesey", "f-orange": "reunion", "f-petrole": "minorque"}
    ile = "reunion" if niveau.startswith("Rouvert") else galets.get(champ, "ouessant")
    lo = len(textwrap.wrap(titre, 17))
    p = place(c)
    if not p:
        s = (b.sentiers_de(c) or [""])[0]
        num = re.sub(r' style="[^"]*"', "", d.numero(s, (0, 0), (0, 0), 0, 0), count=1).replace(
            'class="ar-pose ar-numero"', f'class="ar-numero ar-numero--libre{" ar-numero--long" if len(court(s)) > 2 else ""}"') if court(s) else ""
        return f"""<section class="ar-bande {champ} ar-plate{' ar-plate--num' if num else ''}">{d.roches(("reunion", "minorque", "wight"))}
<div class="ar-plate-in"><div class="ar-intro"><h1 class="ar-titre ar-titre--h1">{t(titre)}</h1></div>
<div class="ar-signe">{num}{d.galet(ile, niveau)}</div></div></section>""", False
    s, pts = p
    q = pts[-1] if len(pts) < 2 else ((pts[0][0] + pts[-1][0]) / 2, (pts[0][1] + pts[-1][1]) / 2)
    et, eo = 9.6, 17
    vt = gt = None
    for g in ((262, 18), (20, 18), (262, 300), (20, 300)):
        bx = [_boite_galet(ile, *g, 112), (-99, -600, 2000, -6)]
        v = d.cadre_autour(s, q, 390, 400, et, [(x, y) for x in (110, 195, 280) for y in (110, 170, 230, 290)], bx, haut=420)
        if v:
            note = d.encombre(v, bx) * 1.6 - min(d.visible(v, bx), 660)
            if vt is None or note < vt[0]:
                vt, gt = (note, v, bx), g
    vo = None
    for hx in (40, 700):
        for go in ((40 if hx == 40 else 60, 430), (1180, 420), (1190, 110), (60, 120), (620, 440)):
            bx = [*EN_TETE, (hx - 14, 122, hx + 670, 138 + 68 * lo), _boite_galet(ile, *go, 214)]
            if not (bx[2][2] < bx[3][0] or bx[3][2] < bx[2][0] or bx[2][3] < bx[3][1]):
                continue
            v = d.cadre_autour(s, q, 1440, 680, eo, [(x, y) for x in (260, 480, 820, 1000, 1160) for y in (240, 340, 440, 540)], bx)
            if v:
                note = d.encombre(v, bx) * 1.6 - min(d.visible(v, bx), 2000) - (60 if hx == 40 else 0)
                if vo is None or note < vo[0]:
                    vo = (note, v, bx, go, hx)
    _, v1, b1 = vt
    _, v2, b2, go, hx = vo
    if b.est_close(c):
        ta = tb = dict(points=[pts])
    else:
        ta, tb = _traits([c], et, 26, 9), _traits([c], eo, 44, 14)
    svg_t, ft, pt = d.dessine(v1, **ta, boites=b1, e=1.05, f=8, r=9)
    svg_o, fo, po = d.dessine(v2, **tb, boites=b2, e=1.6, f=8, r=15)
    lieu = m.decoupe(b.titre_de(c), b.sentiers_de(c))[0].split(", ")[-1]
    noms = "".join(noms_poses(v, [([lieu], q2, [q2])], bx, cp, ec, qd) for v, q2, bx, cp, ec, qd in
                   ((v1, (ft + pt)[0], b1, 17, 16, "t"), (v2, (fo + po)[0], b2, 22, 30, "o")) if q2 and len(lieu) < 28)
    return f"""<section class="ar-bande {champ} ar-une ar-une--alerte"><div class="ar-intro" style="--hx:{hx}"><h1 class="ar-titre ar-titre--h1">{t(titre)}</h1></div>
<div class="ar-affiche" style="--h:400;--ho:680">{svg_t}{svg_o}{d.galet_pose(ile, niveau, gt, go, 112, 214)}{noms}</div></section>""", True
