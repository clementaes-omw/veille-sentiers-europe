#!/usr/bin/env python3
"""
Prépare le fond de carte des sentiers côtiers : site/dessin/cotes.json.

À relancer seulement pour ajouter un sentier ou changer le lissage. Le site, lui, ne lit que le
JSON : le build reste en Python sans dépendance.

    pip install shapely numpy
    npm pack @geo-maps/earth-coastlines-100m      # trait de côte OpenStreetMap, licence ODbL
    python3 referentiel/outils/tracer_cotes.py chemin/vers/lignes.json [sentier]

`lignes.json` est une liste de lignes [[lon, lat], …] ; seules les deux plus longues servent
(Europe continentale et Grande-Bretagne).

Pour chaque sentier, trois niveaux de détail : `petit` (le sentier entier sur un téléphone), `loin`
(le sentier entier sur un ordinateur) et `pres` (une commune).
Chacun donne la terre, un contour fermé, et le sentier, des lignes ouvertes tracées juste à
l'intérieur de la côte. Coordonnées en kilomètres depuis `origine`. Ce n'est pas le tracé balisé :
c'est la côte, que ces sentiers suivent.
"""
import json
import math
import sys
from pathlib import Path

import numpy as np
from shapely.geometry import LineString, Polygon, box
from shapely.ops import linemerge

SORTIE = Path(__file__).resolve().parents[2] / "site" / "dessin" / "cotes.json"
KM = 111.32
PAYS = {"fr": (-5.0, 49.0, 48.3), "gb": (-6.0, 51.4, 50.5)}      # lon et lat d'origine, lat de projection
# hors = rectangles (lon, lat, lon, lat) où le sentier ne passe pas : au-delà de ses extrémités.
SENTIERS = {
    "GR®34": ("fr", (-5.2, 47.2, -1.4, 49.0),
              [(-9, 60, 9, 49.0), (-1.56, 60, 9, 48.2), (-1.80, 60, 9, 48.68), (-2.19, 47.4, 3, 46)]),
    "GR®21": ("fr", (0.0, 49.4, 1.5, 50.12), [(-9, 49.49, 0.09, 45), (-9, 49.9, 0.06, 45),
                                              (1.37, 60, 9, 45), (0.12, 49.482, 9, 45)]),
    "GR®120": ("fr", (1.3, 49.95, 2.6, 51.12), [(-9, 50.075, 1.42, 45), (2.55, 60, 9, 45)]),
    "South West Coast Path": ("gb", (-5.8, 49.9, -1.9, 51.3),
                              [(-9, 54, 3, 51.3), (-3.47, 53, 3, 51.05), (-1.95, 51.0, 3, 50)]),
}
# Presqu'îles trop minces pour survivre au lissage : (cadre lon/lat, isthme). Elles sont épaissies de
# quoi laisser passer le sentier des deux côtés, sinon elles disparaissent de la carte.
PRESQUILES = {"GR®34": [((-3.18, 47.46, -3.085, 47.553), [(-3.135, 47.575), (-3.135, 47.53), (-3.128, 47.49)])]}
# ferme les rias trop étroites (km), rabote les pointes, arrondit, écarte le sentier de la côte
NIVEAUX = {"petit": dict(marge=170, fill=.9, cut=.3, sig=.7, inset=1.9, ouvre=1.0, tol=.12),
           "loin": dict(marge=170, fill=.35, cut=.12, sig=.32, inset=.95, ouvre=.8, tol=.06),
           "pres": dict(marge=45, fill=.35, cut=.1, sig=.2, inset=.45, ouvre=0, tol=.018)}


def gros(g):
    return g if g.geom_type == "Polygon" else max(g.geoms, key=lambda x: x.area)


def lignes(g):
    if g.is_empty:
        return []
    if g.geom_type == "LineString":
        return [g]
    m = linemerge([x for x in g.geoms if x.geom_type == "LineString"])
    return [m] if m.geom_type == "LineString" else list(m.geoms)


def arrondi(pts, sig, ferme=False):
    """Moyenne glissante gaussienne le long de la ligne."""
    L = LineString(pts)
    pas = min(.15, sig / 2)
    n = max(int(L.length / pas), 8)
    P = np.array([L.interpolate(i * L.length / n).coords[0] for i in range(n if ferme else n + 1)])
    k = min(int(3 * sig / pas), len(P) - 1)
    w = np.exp(-(np.arange(-k, k + 1) * pas / sig) ** 2 / 2)
    w /= w.sum()
    mode = "wrap" if ferme else "edge"
    return np.stack([np.convolve(np.pad(P[:, i], k, mode=mode), w, "valid") for i in (0, 1)], 1).tolist()


def allege(pts, tol, nd):
    return [[round(x, nd), round(y, nd)] for x, y in LineString(pts).simplify(tol).coords]


def main(source, seul=None):
    brut = sorted(json.loads(Path(source).read_text()), key=len)
    out = json.loads(SORTIE.read_text()) if seul else {}
    for nom, (pays, (o, s, e, n), hors) in SENTIERS.items():
        if seul and nom != seul:
            continue
        lon0, lat0, ref = PAYS[pays]
        kx = KM * math.cos(math.radians(ref))
        km = lambda lon, lat: ((lon - lon0) * kx, (lat0 - lat) * KM)
        x0, y0 = km(o, n)
        x1, y1 = km(e, s)
        large = box(x0 - 200, y0 - 200, x1 + 200, y1 + 200)
        anneau = Polygon([km(*p) for p in brut[-1 if pays == "fr" else -2]])
        terre = gros(anneau.buffer(0).intersection(large))
        zone = None
        for a, b, c, d in hors:
            z = box(*(f(u, v) for f, u, v in ((min, km(a, b)[0], km(c, d)[0]), (min, km(a, b)[1], km(c, d)[1]),
                                              (max, km(a, b)[0], km(c, d)[0]), (max, km(a, b)[1], km(c, d)[1]))))
            zone = z if zone is None else zone.union(z)
        fiche = {"origine": [lon0, lat0], "echelle": [round(kx, 4), KM]}
        for niveau, r in NIVEAUX.items():
            m = r["marge"]
            cadre = box(x0 - m, y0 - m, x1 + m, y1 + m)
            sol = gros(terre.intersection(cadre.buffer(8)))
            for (a, b, c, d), isthme in PRESQUILES.get(nom, []):
                bout = sol.intersection(box(*km(a, d), *km(c, b)))
                large_mini = r["inset"] + r["cut"] + .35
                sol = sol.union(bout.buffer(r["inset"] * .45)).union(
                    LineString([km(*q) for q in isthme]).buffer(large_mini))
            P = gros(gros(sol).buffer(r["fill"])
                     .buffer(-r["fill"] - r["cut"]).buffer(r["cut"]))
            contour = arrondi(list(gros(P.intersection(cadre)).exterior.coords)[:-1], r["sig"], True)
            Q = P
            if r["ouvre"]:
                Q = gros(Q.buffer(r["ouvre"]).buffer(-r["ouvre"]))
            Q = gros(Q.buffer(-r["inset"]))
            trace = LineString(Q.exterior.coords).intersection(box(x0 - 8, y0 - 8, x1 + 8, y1 + 8))
            trace = [l for l in lignes(trace if zone is None else trace.difference(zone)) if l.length > 12]
            nd = 3 if niveau == "pres" else 2
            fiche[niveau] = {"terre": allege(contour, r["tol"], nd),
                             "sentier": [allege(arrondi(l.coords, r["sig"] * 1.6), r["tol"], nd) for l in trace]}
            print(nom, niveau, len(fiche[niveau]["terre"]), [len(l) for l in fiche[niveau]["sentier"]],
                  [round(l.length) for l in trace], "km")
        out[nom] = fiche
    SORTIE.write_text(json.dumps(out, ensure_ascii=False, separators=(",", ":")))
    print(SORTIE, SORTIE.stat().st_size)


if __name__ == "__main__":
    main(*sys.argv[1:3])
