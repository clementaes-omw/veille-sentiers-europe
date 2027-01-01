#!/usr/bin/env python3
"""
Santé du site vue de l'extérieur. Tourne dans GitHub Actions (sante.yml), car la machine de
l'administrateur n'a pas accès au site. Le résultat se lit dans les annotations du job.

    python3 admin/sante.py             pages clés, poids, certificat, domaine, DNS
    python3 admin/sante.py --liens     en plus : toutes les sources des alertes actives
    python3 admin/sante.py --versions  en plus : versions des composants des tâches GitHub
    --seulement                        sans le contrôle court

Code 1 quand le site lui-même est en défaut. Un lien mort chez un tiers n'est qu'un avertissement.
"""
import gzip
import http.client
import json
import os
import re
import socket
import ssl
import sys
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from admin.commun import RACINE, SITE, aujourdhui, liens_de

import build_site as b                                  # noqa: E402

DOMAINE = "alertes-rando.info"
POIDS_MAX = 100 * 1024
ATTENTE = 75
AGENT = "Mozilla/5.0 (compatible; alertes-rando-controle; +https://www.alertes-rando.info/)"
echecs = 0


def dit(niveau: str, titre: str, message: str) -> None:
    """Une annotation GitHub : error (à réparer), warning (à regarder), notice (constat)."""
    global echecs
    echecs += niveau == "error"
    message = message[:3800].replace("%", "%25").replace("\r", "").replace("\n", "%0A")
    print(f"::{niveau} title={titre}::{message}", flush=True)


def lit(url: str, essais: int = 2, methode: str = "GET", limite: int = None, entetes=None):
    """(code, corps, entêtes). code 0 : nom introuvable ; -1 : pas de réponse."""
    for i in range(essais):
        try:
            req = urllib.request.Request(url, method=methode, headers={
                "User-Agent": AGENT, "Accept": "*/*", "Accept-Encoding": "gzip", **(entetes or {})})
            with urllib.request.urlopen(req, timeout=20) as r:
                return r.status, r.read(limite) if limite else r.read(), r.headers
        except urllib.error.HTTPError as e:
            if e.code not in (429, 500, 502, 503, 504) or i == essais - 1:
                return e.code, b"", e.headers
        except (OSError, ValueError, http.client.HTTPException) as e:
            raison = getattr(e, "reason", e)
            if i == essais - 1:
                return (0 if isinstance(raison, socket.gaierror) else -1), b"", {}
        time.sleep(3)


def page(chemin: str) -> tuple:
    code, corps, h = lit(SITE + chemin)
    if h and h.get("Content-Encoding") == "gzip":
        return code, gzip.decompress(corps).decode("utf-8", "replace"), len(corps)
    return code, corps.decode("utf-8", "replace"), len(corps)


def pages_cles() -> None:
    cartes = b.load_alertes()
    jour = aujourdhui().isoformat()
    du_jour = [c for c in cartes if not b.est_close(c) and (c["detection"] or "")[:10] == jour]
    chemins = ["/", "/carte/", "/alertes/", "/sentiers/", "/bivouac/", "/a-propos/", "/sitemap.xml", "/robots.txt"]
    sentier = next(iter(b.load_sentiers_pages()), None)
    if sentier:
        chemins.append(f"/sentiers/{b.slug_texte(sentier['nom'])}/")
    if (RACINE / "livrables" / f"digest_{jour}.md").exists():
        chemins.append(f"/rapports/{jour}/")
    chemins += [f"/alertes/{b.slug_cle(c['cle'])}/" for c in du_jour]
    def defaut(ch):
        code, corps, _ = page(ch)
        if code != 200:
            return f"{ch} répond {code}"
        return f"{ch} est tronquée" if ch.endswith("/") and "</html>" not in corps else ""
    with ThreadPoolExecutor(6) as ex:
        mauvaises = [(ch, d) for ch, d in zip(chemins, ex.map(defaut, chemins)) if d]
        if mauvaises:                                     # une mise en ligne est peut-être en cours
            time.sleep(ATTENTE)
            mauvaises = [d for d in ex.map(defaut, [ch for ch, _ in mauvaises]) if d]
    if mauvaises:
        dit("error", "Pages", ", ".join(mauvaises))
    else:
        dit("notice", "Pages", f"{len(chemins)} pages clés répondent, dont {len(du_jour)} alertes du jour")


def poids() -> None:
    code, html, total = page("/")
    if code != 200:
        return
    detail = [f"html {total // 1024} Ko"]
    for src in sorted(set(re.findall(r'<(?:script|link)[^>]+(?:src|href)="(/[^"]+\.(?:js|css))"', html))):
        _, _, n = page(src)
        total += n
        detail.append(f"{src} {n // 1024} Ko")
    dit("notice" if total < POIDS_MAX else "warning", "Poids de l'accueil",
        f"{total // 1024} Ko compressés pour {POIDS_MAX // 1024} ({', '.join(detail)})")


def certificat() -> None:
    try:
        with socket.create_connection(("www." + DOMAINE, 443), 20) as s, \
                ssl.create_default_context().wrap_socket(s, server_hostname="www." + DOMAINE) as t:
            fin = datetime.fromtimestamp(ssl.cert_time_to_seconds(t.getpeercert()["notAfter"]), timezone.utc)
        jours = (fin - datetime.now(timezone.utc)).days
        # GitHub renouvelle le certificat tout seul : moins de 15 jours veut dire que cela a échoué
        dit("error" if jours < 15 else "notice", "Certificat HTTPS", f"valable jusqu'au {fin:%d/%m/%Y}, {jours} jours")
    except OSError as e:
        dit("error", "Certificat HTTPS", f"connexion impossible : {e}")


def domaine() -> None:
    code, corps, h = lit(f"https://rdap.org/domain/{DOMAINE}")
    try:
        if h and h.get("Content-Encoding") == "gzip":
            corps = gzip.decompress(corps)
        d = json.loads(corps)
        fin = next(e["eventDate"] for e in d["events"] if e["eventAction"] == "expiration")
        fin = datetime.fromisoformat(fin.replace("Z", "+00:00"))
        jours = (fin - datetime.now(timezone.utc)).days
        dit("error" if jours < 30 else "warning" if jours < 60 else "notice", "Nom de domaine",
            f"échéance le {fin:%d/%m/%Y}, dans {jours} jours ; état {', '.join(d.get('status', [])) or 'inconnu'}")
    except (ValueError, KeyError, StopIteration):
        dit("warning", "Nom de domaine", f"échéance illisible (réponse {code})")


def dns() -> None:
    def resout(nom, type_):
        _, corps, h = lit(f"https://dns.google/resolve?name={nom}&type={type_}")
        if h and h.get("Content-Encoding") == "gzip":
            corps = gzip.decompress(corps)
        try:
            d = json.loads(corps)
            # 0 : réponse ; 3 : ce nom n'existe pas. Toute autre valeur est une panne du résolveur.
            return [r["data"] for r in d.get("Answer", [])] if d.get("Status") in (0, 3) else None
        except ValueError:
            return None
    manques, illisibles = [], []
    for nom, type_, quoi in (("www." + DOMAINE, "A", "site"), (DOMAINE, "A", "racine"),
                             (DOMAINE, "MX", "courrier"), (DOMAINE, "TXT", "anti-usurpation")):
        r = resout(nom, type_)
        if r is None:
            illisibles.append(quoi)
        elif not r or (type_ == "TXT" and not any("v=spf1" in x for x in r)):
            manques.append(f"{quoi} ({type_} de {nom})")
    if illisibles:
        dit("warning", "DNS non vérifié", ", ".join(illisibles) + " : résolveur sans réponse claire")
    if manques:
        dit("error", "DNS", "manquant : " + ", ".join(manques))
    elif not illisibles:
        dit("notice", "DNS", "site, racine, courrier et SPF en place")


def juge_lien(url: str) -> tuple:
    """mort : la page n'existe plus. refus : le site répond, mais pas aux robots. indecis : panne."""
    code, _, _ = lit(url, essais=1, limite=2048)
    return ("mort" if code in (404, 410, 0) else "ok" if 200 <= code < 400 else
            "refus" if code in (401, 403, 429, 451) else "indecis"), code, url


def liens() -> None:
    urls = {}
    for c in b.load_alertes():
        if not b.est_close(c):
            for u in liens_de(c["source"]):
                urls.setdefault(u, []).append(c["cle"])
    with ThreadPoolExecutor(24) as ex:
        res = list(ex.map(juge_lien, urls))
        # une seconde chance, plus tard, pour tout ce qui n'a pas répondu : un raté isolé n'est pas une mort
        res = [x for x in res if x[0] == "ok"] + list(ex.map(juge_lien, [u for e, _, u in res if e != "ok"]))
    par = {k: [(c, u) for e, c, u in res if e == k] for k in ("mort", "refus", "indecis", "ok")}
    dit("notice", "Liens des sources", f"{len(urls)} liens : {len(par['ok'])} répondent, {len(par['mort'])} morts, "
        f"{len(par['refus'])} refusent les robots (rien à réparer), {len(par['indecis'])} en panne")
    for k, titre in (("mort", "Liens morts"), ("indecis", "Liens en panne"), ("refus", "Liens qui refusent les robots")):
        # dix annotations au plus par niveau et par étape chez GitHub : on groupe
        for i in range(0, min(len(par[k]), 60), 15):
            dit("warning" if k == "mort" else "notice", titre,
                "\n".join(f"{c} {u} ({', '.join(urls[u])[:110]})" for c, u in par[k][i:i + 15]))


def versions() -> None:
    utilisees = {}
    for f in (RACINE / ".github" / "workflows").glob("*.yml"):
        for nom, v in re.findall(r"uses:\s*([\w-]+/[\w-]+)@v?(\d+)", f.read_text(encoding="utf-8")):
            utilisees.setdefault(nom, set()).add(int(v))
    retards, lus = [], []
    for nom, vs in sorted(utilisees.items()):
        jeton = os.environ.get("GITHUB_TOKEN")
        code, corps, h = lit(f"https://api.github.com/repos/{nom}/releases/latest",
                             entetes={"Authorization": f"Bearer {jeton}"} if jeton else None)
        if h and h.get("Content-Encoding") == "gzip":
            corps = gzip.decompress(corps)
        t = re.match(r"v?(\d+)", json.loads(corps).get("tag_name", "")) if code == 200 else None
        if not t:
            dit("warning", "Composants", f"{nom} : dernière version illisible ({code})")
            continue
        lus.append(f"{nom} v{max(vs)} (dernière v{t[1]})")
        if min(vs) < int(t[1]):
            retards.append(f"{nom} v{min(vs)} vers v{t[1]}")
    dit("warning" if retards else "notice", "Composants",
        "à mettre à jour : " + ", ".join(retards) if retards else "à jour : " + ", ".join(lus))


if __name__ == "__main__":
    etapes = [] if "--seulement" in sys.argv else [pages_cles, poids, certificat, domaine, dns]
    etapes += [liens] * ("--liens" in sys.argv) + [versions] * ("--versions" in sys.argv)
    for etape in etapes:
        try:
            etape()
        except Exception as e:                            # un contrôle cassé ne doit pas cacher les suivants
            dit("error", etape.__name__, f"contrôle en panne : {type(e).__name__} {e}")
    sys.exit(1 if echecs else 0)
