"""
Un client par réseau, en bibliothèque standard. Chaque client sait : vérifier son accès, publier,
modifier, retirer, et retrouver une publication déjà partie (c'est ce qui évite un doublon après
une coupure réseau).

Sources lues le 01/01/2027 :
- Bluesky : lexiques officiels du paquet @atproto/api 0.35.1 (createSession, createRecord, getRecord,
  deleteRecord, app.bsky.feed.post, app.bsky.embed.*).
- Facebook : developers.facebook.com/docs/graph-api/reference/page/photos/ et pages-api/posts.
- Instagram : developers.facebook.com/docs/instagram-platform (media, media_publish).
  Relu le 02/01/2027 : un jeton Instagram dure 60 jours ; supprimer demande un jeton obtenu par Facebook ;
  épingler un commentaire n'existe pas dans l'API.
"""
import hashlib
import http.client
import json
import os
import re
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

from admin.commun import DEPOT, RACINE, instant
from admin.social import affiche

# Secrets GitHub, collés par l'éditeur dans les réglages du dépôt. Jamais ailleurs.
SECRETS = {"bluesky": ("BLUESKY_HANDLE", "BLUESKY_APP_PASSWORD"),
           "facebook": ("FACEBOOK_PAGE_ID", "FACEBOOK_PAGE_TOKEN"),
           "instagram": ("INSTAGRAM_USER_ID", "INSTAGRAM_TOKEN")}


class Refus(Exception):
    """Le réseau a répondu non : rien n'est parti."""


class Panne(Exception):
    """Pas de réponse claire : la publication est peut-être partie."""


def masque(txt: str) -> str:
    for noms in SECRETS.values():
        for n in noms:
            if os.environ.get(n):
                txt = txt.replace(os.environ[n], "***")
    return txt


def appel(methode: str, url: str, corps=None, entetes=None, brut: bytes = None) -> dict:
    """Requête JSON. 4xx hors 429 : Refus. Tout le reste (429, 5xx, coupure) : Panne.
    L'adresse n'est jamais mise dans un message d'erreur : elle peut porter un jeton."""
    h = {"User-Agent": "alertes-rando", "Accept": "application/json", **(entetes or {})}
    data = brut
    if corps is not None:
        data = json.dumps(corps).encode()
        h["Content-Type"] = "application/json"
    try:
        with urllib.request.urlopen(urllib.request.Request(url, data, h, method=methode), timeout=30) as r:
            lu = r.read()
            return json.loads(lu) if lu.strip() else {}
    except urllib.error.HTTPError as e:
        detail = masque(e.read(600).decode("utf-8", "replace"))
        if 400 <= e.code < 500 and e.code != 429:
            raise Refus(f"HTTP {e.code} : {detail}") from None
        raise Panne(f"HTTP {e.code} : {detail}") from None
    except (OSError, http.client.HTTPException, ValueError) as e:
        raise Panne(masque(f"{type(e).__name__} : {getattr(e, 'reason', e)}")) from None


def image_publique(chemin: str) -> str:
    """Facebook et Instagram vont chercher l'image : le dépôt est public, on donne le fichier au commit près."""
    return f"https://raw.githubusercontent.com/{DEPOT}/{os.environ.get('GITHUB_SHA', 'main')}/{chemin}"


def dimensions_jpeg(octets: bytes) -> tuple:
    i = 2
    while i + 9 < len(octets):
        if octets[i] != 0xFF:
            break
        marque, taille = octets[i + 1], int.from_bytes(octets[i + 2:i + 4], "big")
        if marque in (0xC0, 0xC1, 0xC2):
            return int.from_bytes(octets[i + 7:i + 9], "big"), int.from_bytes(octets[i + 5:i + 7], "big")
        i += 2 + taille
    return 0, 0


class Bluesky:
    HOTE = "https://bsky.social/xrpc/"
    REJOUABLE = True      # la clé fixe (rkey) interdit un doublon : un second essai est sans danger
    MODIFIE = False       # un post s'y fige après cinq minutes : une correction le remplace, une levée y répond
    COLLECTION = "app.bsky.feed.post"
    ALPHABET = "234567abcdefghijklmnopqrstuvwxyz"

    def __init__(self):
        self.identifiant, self.cle = (os.environ[n] for n in SECRETS["bluesky"])
        self.session = None

    def _session(self):
        if not self.session:
            self.session = appel("POST", self.HOTE + "com.atproto.server.createSession",
                                 {"identifier": self.identifiant, "password": self.cle})
        return self.session

    def _auth(self):
        return {"Authorization": "Bearer " + self._session()["accessJwt"]}

    def acces(self) -> str:
        return "compte " + self._session()["handle"]

    def rkey(self, p: dict) -> str:
        """Clé de la publication, tirée de son identifiant et de sa création : la même publication
        retombe toujours sur la même clé, donc un second essai ne peut pas faire un doublon."""
        us = int(instant(p["cree"]).timestamp() * 1_000_000)
        h = int(hashlib.sha256(p["id"].encode()).hexdigest(), 16)
        n = ((us + h % 1_000_000) << 10 | (h >> 32) % 1024) & (2 ** 63 - 1)
        return "".join(self.ALPHABET[n >> 5 * i & 31] for i in range(12, -1, -1))

    def _url(self, rkey):
        return f"https://bsky.app/profile/{self._session()['handle']}/post/{rkey}"

    def _blob(self, chemin):
        octets = (RACINE / chemin).read_bytes()
        rep = appel("POST", self.HOTE + "com.atproto.repo.uploadBlob", brut=octets,
                    entetes={**self._auth(), "Content-Type": "image/jpeg"})
        return rep["blob"], dimensions_jpeg(octets)

    def enregistrement(self, p: dict) -> dict:
        """Le texte affiché écrit l'adresse en court ; le lien complet est dans la facette."""
        txt, facettes, fin = "", [], 0
        for t in re.finditer(r"https?://\S+", p["texte"]):
            txt += p["texte"][fin:t.start()]
            court = affiche({"reseau": "bluesky", "texte": t[0]})
            debut = len(txt.encode())
            facettes.append({"index": {"byteStart": debut, "byteEnd": debut + len(court.encode())},
                             "features": [{"$type": "app.bsky.richtext.facet#link", "uri": t[0]}]})
            txt, fin = txt + court, t.end()
        txt += p["texte"][fin:]
        return {"$type": self.COLLECTION, "text": txt, "langs": ["fr"], "facets": facettes,
                "createdAt": datetime.now(timezone.utc).isoformat(timespec="milliseconds").replace("+00:00", "Z")}

    def publie(self, p: dict) -> tuple:
        rec = self.enregistrement(p)
        if p.get("image"):
            blob, (l_, h) = self._blob(p["image"])
            img = {"alt": p["alt"], "image": blob}
            if l_ and h:
                img["aspectRatio"] = {"width": l_, "height": h}
            rec["embed"] = {"$type": "app.bsky.embed.images", "images": [img]}
        elif rec["facets"] and not p.get("repond_a"):
            rec["embed"] = {"$type": "app.bsky.embed.external", "external": {
                "uri": rec["facets"][-1]["features"][0]["uri"], "title": "Alertes Rando",
                "description": "Fermetures, risques et règles de bivouac sur les sentiers d'Europe, avec la source officielle."}}
        if p.get("repond_a"):
            annonce = self._lit(p["repond_a"].rsplit("/", 1)[1])
            lien = {"uri": annonce["uri"], "cid": annonce["cid"]}
            # sous une réponse, la racine reste l'annonce du début du fil
            racine = (annonce.get("value") or {}).get("reply", {}).get("root", lien)
            rec["reply"] = {"root": racine, "parent": lien}
        rkey = self.rkey(p)
        rep = appel("POST", self.HOTE + "com.atproto.repo.createRecord", {
            "repo": self._session()["did"], "collection": self.COLLECTION, "rkey": rkey, "record": rec}, self._auth())
        return rep["uri"], self._url(rkey)

    def _lit(self, rkey: str) -> dict:
        q = urllib.parse.urlencode({"repo": self._session()["did"], "collection": self.COLLECTION, "rkey": rkey})
        return appel("GET", self.HOTE + "com.atproto.repo.getRecord?" + q, entetes=self._auth())

    def retrouve(self, p: dict):
        rkey = self.rkey(p)
        try:
            rep = self._lit(rkey)
        except Refus as e:
            if "RecordNotFound" in str(e) or "Could not locate record" in str(e):
                return None
            raise
        return rep["uri"], self._url(rkey)

    def retire(self, reference: str):
        appel("POST", self.HOTE + "com.atproto.repo.deleteRecord", {
            "repo": self._session()["did"], "collection": self.COLLECTION,
            "rkey": reference.rsplit("/", 1)[1]}, self._auth())


class Graph:
    """Ce que Facebook et Instagram ont en commun."""
    REJOUABLE = False     # rien n'y empêche un doublon : après une coupure, on cherche et on ne refait pas
    MODIFIE = True
    hote = ""

    def _g(self, methode, chemin, **params):
        corps = {**params, "access_token": self.jeton}
        url = f"https://{self.hote}/{os.environ.get('GRAPH_VERSION') or 'v25.0'}/{chemin}"
        if methode == "POST":
            return appel("POST", url, brut=urllib.parse.urlencode(corps).encode(),
                         entetes={"Content-Type": "application/x-www-form-urlencoded"})
        return appel(methode, url + "?" + urllib.parse.urlencode(corps))


class Facebook(Graph):
    hote = "graph.facebook.com"

    def __init__(self):
        self.page, self.jeton = (os.environ[n] for n in SECRETS["facebook"])

    def acces(self) -> str:
        return "page " + self._g("GET", self.page, fields="name")["name"]

    def _url(self, ref):
        return self._g("GET", ref, fields="permalink_url").get("permalink_url", "")

    def publie(self, p: dict) -> tuple:
        if p.get("image"):
            rep = self._g("POST", f"{self.page}/photos", url=image_publique(p["image"]),
                          caption=p["texte"], alt_text_custom=p["alt"])
            ref = rep.get("post_id") or rep["id"]
        else:
            lien = re.findall(r"https?://\S+", p["texte"])
            ref = self._g("POST", f"{self.page}/feed", message=p["texte"], **({"link": lien[-1]} if lien else {}))["id"]
        return ref, self._lien_sur(ref)

    def _lien_sur(self, ref):
        """L'adresse publique est un confort : son échec ne doit pas faire croire à un envoi raté."""
        try:
            return self._url(ref)
        except (Refus, Panne):
            return ""

    def retrouve(self, p: dict):
        for x in self._g("GET", f"{self.page}/feed", fields="id,message,permalink_url", limit=25).get("data", []):
            if (x.get("message") or "").strip() == p["texte"].strip():
                return x["id"], x.get("permalink_url", "")
        return None

    def retire(self, reference: str):
        self._g("DELETE", reference)

    def remplace(self, p: dict, reference: str) -> tuple:
        self._g("POST", reference, message=p["texte"])
        return reference, self._lien_sur(reference)


class Instagram(Graph):
    """Une légende ne se modifie pas par l'API : une levée ou une correction est un commentaire du compte."""
    MODIFIE = False

    def __init__(self):
        self.compte, self.jeton = (os.environ[n] for n in SECRETS["instagram"])
        # un jeton « IG… » vient d'une connexion Instagram ; tout autre passe par Facebook, qui sait aussi supprimer
        self.hote = "graph.instagram.com" if self.jeton.startswith("IG") else "graph.facebook.com"

    def acces(self) -> str:
        return "compte " + self._g("GET", self.compte, fields="username")["username"]

    def publie(self, p: dict) -> tuple:
        if p.get("repond_a"):
            ref = self._g("POST", f"{p['repond_a']}/comments", message=affiche(p))["id"]
            return ref, self._adresse(p["repond_a"])
        boite = self._g("POST", f"{self.compte}/media", image_url=image_publique(p["image"]),
                        caption=affiche(p), alt_text=p["alt"])["id"]
        for _ in range(12):
            etat = self._g("GET", boite, fields="status_code").get("status_code")
            if etat == "FINISHED":
                break
            if etat in ("ERROR", "EXPIRED"):
                raise Refus(f"Instagram n'a pas pu préparer l'image ({etat})")
            time.sleep(5)
        else:
            raise Refus("Instagram n'a pas fini de préparer l'image en une minute")
        ref = self._g("POST", f"{self.compte}/media_publish", creation_id=boite)["id"]
        return ref, self._adresse(ref)

    def _adresse(self, ref: str) -> str:
        try:
            return self._g("GET", ref, fields="permalink").get("permalink", "")
        except (Refus, Panne):
            return ""

    def retrouve(self, p: dict):
        if p.get("repond_a"):
            for x in self._g("GET", f"{p['repond_a']}/comments", fields="id,text").get("data", []):
                if (x.get("text") or "").strip() == affiche(p).strip():
                    return x["id"], self._adresse(p["repond_a"])
            return None
        for x in self._g("GET", f"{self.compte}/media", fields="id,caption,permalink").get("data", []):
            if (x.get("caption") or "").strip() == affiche(p).strip():
                return x["id"], x.get("permalink", "")
        return None

    def retire(self, reference: str):
        if self.hote == "graph.instagram.com":
            raise Refus("supprimer demande un jeton obtenu par Facebook : le faire dans l'app")
        self._g("DELETE", reference)

    def remplace(self, p: dict, reference: str):
        raise Refus("une légende Instagram ne se modifie pas par l'API")


CLIENTS = {"bluesky": Bluesky, "facebook": Facebook, "instagram": Instagram}


def configure(reseau: str) -> bool:
    return all(os.environ.get(n) for n in SECRETS[reseau])
