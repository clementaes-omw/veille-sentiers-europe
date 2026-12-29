#!/usr/bin/env python3
"""Signale à IndexNow (Bing, Yandex, Seznam, Naver) les pages modifiées depuis la veille.

Lancé par pages.yml après la mise en ligne. Google n'utilise pas ce protocole : pour lui,
c'est le sitemap qui compte. Rien ici n'est bloquant et rien n'est secret : la clé prouve
seulement que l'expéditeur contrôle le site, qui la publie à la racine (IndexNow l'exige).

Usage : python3 site/indexnow.py [--essai]     (--essai affiche les URL sans rien envoyer)
"""
import json
import re
import sys
import urllib.request
from datetime import date, timedelta

HOTE = "www.alertes-rando.info"
CLE = "8f7a3fc7bb466c62685fe79d011ca762"
PLAN = f"https://{HOTE}/sitemap.xml"


def urls_recentes(plan: str, depuis: str) -> list:
    paires = re.findall(r"<loc>([^<]+)</loc><lastmod>([\d-]+)</lastmod>", plan)
    return [u for u, jour in paires if jour >= depuis]


def main() -> int:
    with urllib.request.urlopen(PLAN, timeout=30) as r:
        plan = r.read().decode("utf-8")
    urls = urls_recentes(plan, (date.today() - timedelta(days=1)).isoformat())
    print(f"{len(urls)} page(s) modifiée(s) depuis hier")
    if "--essai" in sys.argv or not urls:
        print("\n".join(urls))
        return 0
    corps = {"host": HOTE, "key": CLE, "keyLocation": f"https://{HOTE}/{CLE}.txt", "urlList": urls}
    req = urllib.request.Request(
        "https://api.indexnow.org/indexnow", data=json.dumps(corps).encode(),
        headers={"Content-Type": "application/json; charset=utf-8"})
    with urllib.request.urlopen(req, timeout=30) as r:
        print(f"IndexNow : HTTP {r.status}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
