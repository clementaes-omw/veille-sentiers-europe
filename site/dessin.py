"""
Le dessin du site : cartes des sentiers côtiers, galets, tuiles, photos.

Règle de lecture, la même partout : le pointillé est ouvert, le trait plein est fermé, un gros
point est une alerte orange. La terre est un aplat à peine plus foncé que le fond.

Les formes viennent de site/dessin/*.json, préparés par referentiel/outils/tracer_cotes.py. Ici,
rien que du cadrage et du découpage, en Python sans dépendance : le dessin suit le registre à
chaque build. Une carte situe une alerte dans sa commune, elle ne donne pas la limite exacte
d'une fermeture (le registre ne l'a pas), et chaque page le dit.
"""
import csv
import html
import json
import math
import re
from functools import lru_cache
from pathlib import Path

ICI = Path(__file__).resolve().parent
REFERENTIEL = ICI.parent / "referentiel"
COTES = json.loads((ICI / "dessin" / "cotes.json").read_text(encoding="utf-8"))


def _prolonge(terre):
    """Repousse au loin les bords droits du découpage : une grande tuile ne montre jamais la coupe."""
    n, pts = len(terre), [list(p) for p in terre]
    for axe, signe in ((0, -1), (0, 1), (1, -1), (1, 1)):
        bord = max(signe * p[axe] for p in terre)
        pres = [bord - signe * p[axe] < 2.5 for p in terre]
        for i in range(n):
            a, b = terre[i], terre[(i + 1) % n]
            if not (abs(a[axe] - b[axe]) < .01 and pres[i] and abs(a[1 - axe] - b[1 - axe]) > 20):
                continue
            run = {i, (i + 1) % n}
            for pas_, k in ((-1, i - 1), (1, i + 2)):
                while pres[k % n] and k % n not in run:
                    run.add(k % n)
                    k += pas_
            for k in run:
                pts[k][axe] += signe * 400
    return pts


for _c in COTES.values():
    for _n in ("petit", "loin", "pres"):
        _c[_n]["terre"] = _prolonge(_c[_n]["terre"])
GALETS = json.loads((ICI / "dessin" / "galets.json").read_text(encoding="utf-8"))

# Une composition est écrite deux fois, en unités : 390 de large au téléphone, 1440 à l'ordinateur.
TEL, ORDI = 390, 1440
# Sur tablette, la toile du téléphone déborde à droite : on la calcule plus large.
TEL_LARGE = 960


# ---------------------------------------------------------------- lieux

def _plier(s: str) -> str:
    import build_site as b
    return re.sub(r"[-'’.]", " ", b.fold_txt(s))


@lru_cache(None)
def lieux() -> dict:
    """{sentier: [(nom replié, nom, (x, y) en km)…]}, noms les plus longs d'abord."""
    lignes = [l for l in (REFERENTIEL / "lieux-cote.csv").read_text(encoding="utf-8").splitlines()
              if l.strip() and not l.startswith("#")]
    out = {}
    for r in csv.DictReader(lignes, delimiter=";"):
        if r["sentier"] in COTES:
            out.setdefault(r["sentier"], []).append(
                (_plier(r["nom"]), r["nom"], en_km(r["sentier"], float(r["lat"]), float(r["lon"]))))
    for v in out.values():
        v.sort(key=lambda x: -len(x[0]))
    return out


def en_km(sentier, lat, lon):
    (lon0, lat0), (kx, ky) = COTES[sentier]["origine"], COTES[sentier]["echelle"]
    return ((lon - lon0) * kx, (lat0 - lat) * ky)


def situe(sentier: str, titre: str) -> list:
    """Points (x, y) des lieux de la côte cités par un titre, dans l'ordre du titre. « GR®34 à
    Saint-Briac-sur-Mer » → un point, « entre Branscombe et Beer » → deux."""
    if sentier not in COTES:
        return []
    texte, vus = " " + _plier(titre.replace("®", "")) + " ", []
    for plie, _, p in lieux().get(sentier, []):
        i = texte.find(f" {plie} ")
        if i < 0:
            m = re.search(rf"(?<![a-z0-9]){re.escape(plie)}(?![a-z0-9])", texte)
            i = m.start() if m else -1
        if i >= 0:
            vus.append((i, p))
            texte = texte[:i] + " " * (len(plie) + 1) + texte[i + len(plie) + 1:]
    return [p for _, p in sorted(vus)]


# ---------------------------------------------------------------- géométrie

def _long(l):
    out, s = [0.0], 0.0
    for a, b in zip(l, l[1:]):
        s += math.hypot(b[0] - a[0], b[1] - a[1])
        out.append(s)
    return out


def _point(l, cum, s):
    s = max(0.0, min(cum[-1], s))
    lo, hi = 0, len(cum) - 1
    while hi - lo > 1:
        m = (lo + hi) // 2
        lo, hi = (m, hi) if cum[m] <= s else (lo, m)
    t = 0 if cum[hi] == cum[lo] else (s - cum[lo]) / (cum[hi] - cum[lo])
    return (l[lo][0] + (l[hi][0] - l[lo][0]) * t, l[lo][1] + (l[hi][1] - l[lo][1]) * t)


def _bout(l, cum, a, b):
    """Morceau de la ligne entre deux abscisses."""
    if b - a < .01:
        return []
    return [_point(l, cum, a)] + [p for p, s in zip(l, cum) if a < s < b] + [_point(l, cum, b)]


def _proche(l, cum, p):
    """(distance, abscisse) du point de la ligne le plus proche de p."""
    best = (1e9, 0.0)
    for i in range(len(l) - 1):
        (ax, ay), (bx, by) = l[i], l[i + 1]
        dx, dy = bx - ax, by - ay
        n = dx * dx + dy * dy
        t = 0 if not n else max(0, min(1, ((p[0] - ax) * dx + (p[1] - ay) * dy) / n))
        d = math.hypot(ax + dx * t - p[0], ay + dy * t - p[1])
        if d < best[0]:
            best = (d, cum[i] + t * math.sqrt(n))
    return best


def _allege(l, tol):
    """Douglas-Peucker, sans récursion."""
    if len(l) < 3:
        return l
    garde, pile = {0, len(l) - 1}, [(0, len(l) - 1)]
    while pile:
        a, b = pile.pop()
        (ax, ay), (bx, by) = l[a], l[b]
        dx, dy = bx - ax, by - ay
        n = math.hypot(dx, dy)
        dmax, k = tol, None
        for i in range(a + 1, b):
            x, y = l[i][0] - ax, l[i][1] - ay
            d = abs(x * dy - y * dx) / n if n else math.hypot(x, y)
            if d > dmax:
                dmax, k = d, i
        if k:
            garde.add(k)
            pile += [(a, k), (k, b)]
    return [l[i] for i in sorted(garde)]


def _rogne(poly, x0, y0, x1, y1):
    """Polygone rogné par un rectangle (Sutherland-Hodgman). Les bords ajoutés tombent hors du
    cadre visible : on rogne toujours avec une marge."""
    for axe, borne, sens in ((0, x0, 1), (0, x1, -1), (1, y0, 1), (1, y1, -1)):
        out = []
        for i in range(len(poly)):
            a, b = poly[i - 1], poly[i]
            da, db = (a[axe] - borne) * sens, (b[axe] - borne) * sens
            if (da >= 0) != (db >= 0):
                t = da / (da - db)
                out.append((a[0] + (b[0] - a[0]) * t, a[1] + (b[1] - a[1]) * t))
            if db >= 0:
                out.append(b)
        poly = out
        if not poly:
            return []
    return poly


def _nb(v):
    s = f"{v:.1f}"
    s = s[:-2] if s.endswith(".0") else s
    return "0" if s in ("-0", "") else s.replace("0.", ".", 1) if s.startswith(("0.", "-0.")) else s


def _chemin(l, tol=.3, ferme=False) -> str:
    """Tracé SVG en coordonnées relatives : deux fois plus court que l'absolu."""
    q = [(round(x, 1), round(y, 1)) for x, y in _allege(l, tol)]
    if len(q) < 2:
        return ""
    s = [f"M{_nb(q[0][0])} {_nb(q[0][1])}l"]
    for (ax, ay), (bx, by) in zip(q, q[1:]):
        s.append(f"{_nb(bx - ax)} {_nb(by - ay)}")
    d = s[0] + " ".join(s[1:])
    return d.replace(" -", "-") + ("z" if ferme else "")


# ---------------------------------------------------------------- une carte

class Vue:
    """Un cadrage : `ech` unités par km, (ox, oy) = le coin haut gauche en km, toile w × h."""

    def __init__(self, sentier, niveau, ech, ox, oy, w, h, haut=0, bas=0):
        self.sentier, self.ech, self.ox, self.oy, self.w, self.h = sentier, ech, ox, oy, w, h
        self.haut, self.bas = haut, bas
        self.large = TEL_LARGE if w == TEL else w
        self.niveau = niveau
        source = COTES[sentier][niveau]
        m = 40
        self.traces = []
        for l in source["sentier"]:
            cur = []
            for p in l:
                q = self(p)
                if -m - 60 < q[0] < self.large + m + 60 and -haut - m - 60 < q[1] < h + bas + m + 60:
                    cur.append(q)
                elif cur:
                    self.traces.append(cur)
                    cur = []
            if cur:
                self.traces.append(cur)
        self.traces = [(l, _long(l)) for l in self.traces if len(l) > 1]
        self._terre = None

    def __call__(self, p):
        return ((p[0] - self.ox) * self.ech, (p[1] - self.oy) * self.ech)

    def terre(self):
        if self._terre is None:
            pts = [self(p) for p in COTES[self.sentier][self.niveau]["terre"]]
            self._terre = _rogne(pts, -40, -self.haut - 40, self.large + 40, self.h + self.bas + 40)
        return self._terre

    def pose(self, p):
        """(indice de ligne, abscisse, (x, y)) du point du sentier le plus proche de p (km)."""
        q, best = self(p), None
        for i, (l, cum) in enumerate(self.traces):
            d, s = _proche(l, cum, q)
            if best is None or d < best[0]:
                best = (d, i, s)
        if best is None or best[0] > 14 * self.ech:      # plus de 14 km de la côte : lieu mal placé
            return None
        return best[1], best[2], _point(*self.traces[best[1]], best[2])


def _dans(p, boites):
    return any(x0 < p[0] < x1 and y0 < p[1] < y1 for x0, y0, x1, y1 in boites)


def _hors_boites(l, cum, boites, pas=3):
    """Morceaux d'une ligne qui ne passent pas sous un texte."""
    if not boites:
        return [l]
    n = max(2, int(cum[-1] / pas))
    out, debut = [], None
    for i in range(n + 1):
        s = cum[-1] * i / n
        if _dans(_point(l, cum, s), boites):
            if debut is not None:
                out.append(_bout(l, cum, debut, s))
            debut = None
        elif debut is None:
            debut = s
    if debut is not None:
        out.append(_bout(l, cum, debut, cum[-1]))
    return [x for x in out if len(x) > 1]


def dessine(vue: Vue, *, fermes=(), points=(), boites=(), e=1.0, r=6.5, f=7.0, pas=8.0,
            style="") -> tuple:
    """(svg, [positions des fermés], [positions des points]).
    fermes = [(points km, demi-longueur en unités)…] : un point, ou deux pour « entre A et B ».
    Un troisième élément vrai trace tout l'intervalle, quelle que soit sa longueur (« de A à B »)."""
    traits, trous, pos_f, pos_p = [], {}, [], []
    for lieux_km, demi, *entier in fermes:
        ps = [q for q in (vue.pose(p) for p in lieux_km) if q]
        if not ps:
            pos_f.append(None)
            continue
        i, s, xy = ps[-1]
        l, cum = vue.traces[i]
        a, b = s - demi, s + demi
        if len(ps) > 1 and ps[0][0] == i and (any(entier) or demi < abs(ps[0][1] - s) < 12 * demi):
            a, b = min(ps[0][1], s), max(ps[0][1], s)
        a, b = max(0, a), min(cum[-1], b)
        trous.setdefault(i, []).append((a, b))
        pos_f.append(_point(l, cum, (a + b) / 2))
    for i, zs in trous.items():                      # deux fermetures voisines : un seul trait
        zs.sort()
        fusion = [list(zs[0])]
        for a, b in zs[1:]:
            if a <= fusion[-1][1] + 6 * e:
                fusion[-1][1] = max(fusion[-1][1], b)
            else:
                fusion.append([a, b])
        trous[i] = fusion
        traits += [_bout(*vue.traces[i], a, b) for a, b in fusion]
    for lieux_km in points:
        q = vue.pose(lieux_km[-1]) if lieux_km else None
        pos_p.append(q[2] if q else None)
    d = ""
    for i, (l, cum) in enumerate(vue.traces):
        libres, s0 = [], 0.0
        for a, b in trous.get(i, []):
            libres.append((s0, a - pas * e))
            s0 = b + pas * e
        libres.append((s0, cum[-1]))
        for a, b in libres:
            m = _bout(l, cum, a, b) if b > a else []
            if len(m) > 1:
                d += "".join(_chemin(x) for x in _hors_boites(m, _long(m), boites))
    t = _chemin(vue.terre(), .35, True)
    x = f'<path class="ar-terre" d="{t}"/>' if t else ""
    x += (f'<path class="ar-sentier" d="{d}" stroke-width="{3.4 * e:.2g}" '
          f'stroke-dasharray="0 {pas * e:.4g}"/>') if d else ""
    if traits:
        x += (f'<path class="ar-ferme" d="{"".join(_chemin(q) for q in traits)}" '
              f'stroke-width="{f * e:.3g}"/>')
    vus = []
    for p in pos_p:
        if p and all(math.hypot(p[0] - q[0], p[1] - q[1]) > r * .9 for q in vus):
            vus.append(p)
            x += f'<circle cx="{p[0]:.0f}" cy="{p[1]:.0f}" r="{r:g}"/>'
    quand = "t" if vue.w == TEL else "o"
    return (f'<svg class="ar-trait ar-trait--{quand}" style="--l:{vue.w}{";" + style if style else ""}" '
            f'viewBox="0 0 {vue.w} {vue.h}" aria-hidden="true">{x}</svg>', pos_f, pos_p)


def encombre(vue: Vue, boites, pas=6) -> float:
    """Longueur de sentier qui passerait sous les textes."""
    n = 0
    for l, cum in vue.traces:
        for i in range(int(cum[-1] / pas) + 1):
            n += _dans(_point(l, cum, i * pas), boites)
    return n * pas


def visible(vue: Vue, boites=()) -> float:
    """Longueur de sentier dans le cadre, hors des textes."""
    n = 0
    for l, cum in vue.traces:
        for i in range(int(cum[-1] / 12) + 1):
            x, y = _point(l, cum, i * 12)
            n += 0 < x < vue.w and 0 < y < vue.h and not _dans((x, y), boites)
    return n * 12


def cadre_autour(sentier, p, w, h, ech, cibles, boites, niveau="pres", haut=0, bas=330) -> Vue:
    """Cadre une alerte : essaie plusieurs places pour le lieu et garde celle où la côte est bien
    visible et passe le moins sous les textes."""
    best = None
    for cx, cy in cibles:
        v = Vue(sentier, niveau, ech, p[0] - cx / ech, p[1] - cy / ech, w, h, haut, bas)
        q = v.pose(p)
        if not q:
            continue
        note = encombre(v, boites) * 1.6 - min(visible(v, boites), 1.7 * w)
        x, y = q[2]
        if _dans((x, y), boites) or not (0 < x < w and 0 < y < h):
            note += 5000
        if best is None or note < best[0]:
            best = (note, v)
    return best[1] if best else None


def cadre_entier(sentier, w, h, boite, niveau) -> Vue:
    """Cadre le sentier entier dans une boîte (x0, y0, x1, y1) de la toile."""
    pts = [p for l in COTES[sentier][niveau]["sentier"] for p in l]
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    a, b, c, d = boite
    ech = min((c - a) / (x1 - x0), (d - b) / (y1 - y0))
    return Vue(sentier, niveau, ech, (x0 + x1) / 2 - (a + c) / 2 / ech,
               (y0 + y1) / 2 - (b + d) / 2 / ech, w, h)


# ---------------------------------------------------------------- étiquettes sur la carte

def groupe_noms(items, dist):
    """[(nom, (x, y))…] → [([noms], (x, y) moyen, [(x, y)…])…] : les voisins partagent une étiquette."""
    groupes = []
    for nom, p in items:
        g = next((g for g in groupes
                  if any(math.hypot(p[0] - q[0], p[1] - q[1]) < dist for q in g[1])), None)
        if g:
            if nom not in g[0]:
                g[0].append(nom)
            g[1].append(p)
        else:
            groupes.append(([nom], [p]))
    return [(n, (sum(x for x, _ in ps) / len(ps), sum(y for _, y in ps) / len(ps)), ps)
            for n, ps in groupes]


def etiquettes(vue, groupes, boites, corps, ecart, obstacles=()) -> list:
    """Place chaque nom à côté de son repère, sans couvrir un texte, un repère ou le sentier.
    Un nom sans place libre n'est pas écrit : la liste sous la carte le porte. → [(nom, x, y)…]"""
    prises, out = list(boites), []
    reperes = [p for _, _, ps in groupes for p in ps] + list(obstacles)
    for noms, c, ps in groupes:
        nom = ", ".join(noms)
        lg, ht = len(nom) * corps * .56, corps
        xs, ys = [p[0] for p in ps], [p[1] for p in ps]
        g, dr, h, b = min(xs), max(xs), min(ys), max(ys)
        essais = [(dr + ecart, c[1] - ht / 2), (g - ecart - lg, c[1] - ht / 2),
                  (c[0] - lg / 2, h - ecart - ht), (c[0] - lg / 2, b + ecart),
                  (dr + ecart * .7, h - ecart - ht * .6), (g - ecart * .7 - lg, h - ecart - ht * .6),
                  (dr + ecart * .7, b + ecart * .5), (g - ecart * .7 - lg, b + ecart * .5),
                  (dr + ecart * 2, c[1] - ht / 2), (g - ecart * 2 - lg, c[1] - ht / 2),
                  (c[0] - lg / 2, h - ecart * 2 - ht), (c[0] - lg / 2, b + ecart * 2),
                  (c[0] - lg * .2, b + ecart), (c[0] - lg * .8, b + ecart),
                  (c[0] - lg * .2, h - ecart - ht), (c[0] - lg * .8, h - ecart - ht)]
        best = None
        for k, (x, y) in enumerate(essais):
            bo = (x - 4, y - 4, x + lg + 4, y + ht + 4)
            if bo[0] < 6 or bo[2] > vue.w - 6 or bo[1] < 4 or bo[3] > vue.h - 4:
                continue
            if any(not (bo[2] < a or bo[0] > c2 or bo[3] < b2 or bo[1] > d) for a, b2, c2, d in prises):
                continue
            if any(bo[0] - 5 < p[0] < bo[2] + 5 and bo[1] - 5 < p[1] < bo[3] + 5 for p in reperes):
                continue
            note = encombre(vue, [bo], 3) * 2 + k * .8
            if best is None or note < best[0]:
                best = (note, x, y, bo)
        if best and best[0] < 40:
            out.append((nom, best[1], best[2]))
            prises.append(best[3])
    return out


# ---------------------------------------------------------------- morceaux de page

def e(s: str) -> str:
    return html.escape(s, quote=True)


def galet(ile: str, contenu: str, cls="", style="", tag="span") -> str:
    """Le contour poli d'une île à sentiers, et une seule information dedans."""
    g = GALETS[ile]
    return (f'<{tag} class="ar-galet{" " + cls if cls else ""}" style="aspect-ratio:{g["w"]}/{g["h"]}'
            f'{";" + style if style else ""}"><svg viewBox="0 0 {g["w"]} {g["h"]}" aria-hidden="true">'
            f'<path d="{g["d"]}"/></svg><i style="translate:{g["cx"]}cqw {g["cy"] * g["h"] / g["w"]:.1f}cqw">'
            f'{contenu}</i></{tag}>')


def pose(contenu, t, o, cls="", style="", tag="div") -> str:
    """Un élément posé sur l'affiche : place au téléphone, place à l'ordinateur."""
    return (f'<{tag} class="ar-pose{" " + cls if cls else ""}" style="--x:{t[0]:.0f};--y:{t[1]:.0f};'
            f'--xo:{o[0]:.0f};--yo:{o[1]:.0f}{";" + style if style else ""}">{contenu}</{tag}>')


def galet_pose(ile, contenu, t, o, g, go, cls="", style="") -> str:
    return galet(ile, contenu, f"ar-pose {cls}".strip(),
                 f"--x:{t[0]};--y:{t[1]};--xo:{o[0]};--yo:{o[1]};--g:{g};--go:{go}"
                 + (";" + style if style else ""))


def numero(sentier: str, t, o, taille, taille_o) -> str:
    """« GR®34 » en géant : le sigle petit, le nombre énorme."""
    m = re.match(r"(GR®)\s*(.+)$", sentier)
    x = f'<span class="ar-gr">{m[1]}</span>{e(m[2])}' if m else e(sentier)
    return pose(x, t, o, "ar-numero", f"--t:{taille};--to:{taille_o}")


FLECHE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 12H20M13 5l7 7l-7 7" fill="none" '
          'stroke="currentColor" stroke-width="3.6" stroke-linecap="round" stroke-linejoin="round"/></svg>')
LOUPE = ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M10 4a6 6 0 1 0 0 12a6 6 0 1 0 0-12M14.6 '
         '14.6L20 20" fill="none" stroke="currentColor" stroke-width="3.4" stroke-linecap="round"/></svg>')


def action(href, texte, cls="") -> str:
    return f'<a class="ar-action{" " + cls if cls else ""}" href="{e(href)}"><span>{texte}</span>{FLECHE}</a>'


def roches(iles=("reunion", "minorque", "wight")) -> str:
    """Trois galets géants en fond, à la place de la carte quand le sentier n'en a pas."""
    return ('<div class="ar-roches" aria-hidden="true">' + "".join(galet(i, "") for i in iles) + "</div>")


# ---------------------------------------------------------------- photos

@lru_cache(None)
def photos() -> dict:
    """{sentier: {fichier, alt, legende}} : les photos tramées qui montrent vraiment ce sentier."""
    chemin = REFERENTIEL / "photos.csv"
    lignes = [l for l in chemin.read_text(encoding="utf-8").splitlines()
              if l.strip() and not l.startswith("#")]
    return {r["sentier"]: r for r in csv.DictReader(lignes, delimiter=";")}


def image(base, tailles, alt, cls="", style="", sizes="100vw", paresseux=True) -> str:
    """<picture> : la petite version au téléphone, quelle que soit la densité de l'écran."""
    petit, *grands = tailles
    src = ", ".join(f"/photos/{base}-{w}.webp {w}w" for w in (grands or [petit]))
    return (f'<picture><source media="(max-width:759px)" srcset="/photos/{base}-{petit}.webp">'
            f'<img{f" class={chr(34)}{cls}{chr(34)}" if cls else ""} src="/photos/{base}-{(grands or [petit])[0]}.webp" '
            f'srcset="{src}" sizes="{sizes}" alt="{e(alt)}"{" loading=lazy" if paresseux else ""} decoding="async"'
            f'{f" style={chr(34)}{style}{chr(34)}" if style else ""}></picture>')


# La photo de fin : son premier plan devient l'aplat, et son sentier continue en pointillé. Le bord
# suit la crête relevée à la main sur la photo ; il ne vaut que pour cette photo.
FIN = json.loads((ICI / "dessin" / "photo-de-fin.json").read_text(encoding="utf-8"))


def photo_de_fin() -> str:
    # Sans hauteur connue d'avance, la photo « loading=lazy » mesure 0 px au-dessus de son cadre : le
    # navigateur la croit cachée et ne la charge jamais. D'où `aspect-ratio`.
    out = ""
    for quand, m in (("t", 1), ("o", 1.35)):
        v = FIN[quand]
        w, h, x0, y0, s = v["toile"]
        out += (f'<div class="ar-photo ar-photo--{quand}" style="aspect-ratio:{w}/{h}">'
                + image(FIN["fichier"], FIN["tailles"], FIN["alt"] if quand == "o" else "",
                        style=f"left:{-x0 * s / w * 100:.3f}%;top:{-y0 * s / h * 100:.3f}%;"
                              f"width:{FIN['largeur'] * s / w * 100:.3f}%;aspect-ratio:{FIN['largeur']}/{FIN['hauteur']}")
                + f'<svg viewBox="0 0 {w} {h}" aria-hidden="true"><path class="ar-sol" d="{v["sol"]}"/>'
                  f'<path class="ar-sentier" d="{v["sentier"]}" fill="none" stroke-width="{3.4 * m:.3g}" '
                  f'stroke-linecap="round" stroke-dasharray="0 {8 * m:.4g}"/></svg></div>')
    return out
