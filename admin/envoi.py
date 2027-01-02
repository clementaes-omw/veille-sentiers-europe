#!/usr/bin/env python3
"""
Envoie les publications prêtes de admin/social/. Tourne dans GitHub Actions (social.yml), seul endroit
qui connaît les clés. Jamais deux fois la même publication : l'état « en_cours » est écrit et poussé
dans envois.csv AVANT l'envoi, et un essai raté est d'abord recherché sur le réseau avant d'être refait.

    python3 admin/envoi.py            envoie ce qui peut l'être
    python3 admin/envoi.py --acces    vérifie les clés sans rien publier

États dans envois.csv : en_cours, envoye, complete (corrigée par une réponse, encore en ligne), remplace, supprime, echec (le réseau a dit non, rien n'est
parti), a_verifier (issue inconnue : regarder la page du réseau), a_retirer (remplacée par une nouvelle,
mais encore en ligne). controle.py montre les quatre qui demandent un geste.
"""
import subprocess
import sys
import time
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from admin import reseaux, social
from admin.commun import ARRET, COL_ENVOIS, ENVOIS, RACINE, RESEAUX, ecrit_csv, lit_csv, maintenant, modes

ESSAIS = 2
PAUSE = 20
MAUVAIS = ("echec", "a_verifier", "a_retirer", "refusee", "sans cle")


def git(*a):
    return subprocess.run(["git", *a], cwd=RACINE, capture_output=True, text=True, check=True).stdout


def pousse(envois: list, message: str) -> None:
    """Écrit l'état et le pousse sur main. Une exception ici interrompt l'envoi : sans trace, on ne publie pas."""
    ecrit_csv(ENVOIS, COL_ENVOIS, envois)
    git("add", str(ENVOIS))
    git("commit", "-m", message)
    for essai in range(4):
        try:
            git("pull", "--rebase", "origin", "main")
            git("push", "origin", "HEAD:main")
            return
        except subprocess.CalledProcessError:
            if essai == 3:
                raise
            time.sleep(2 ** essai)


def envoie(p: dict, client, envois: list, cartes: dict, persiste=pousse, pause=PAUSE) -> str:
    """Envoie une publication et rend son état final."""
    ligne = next((x for x in envois if x["id"] == p["id"]), None)
    if ligne and ligne["etat"] == "echec" and ligne["empreinte_texte"] != social.empreinte_texte(p):
        envois.remove(ligne)                                # rien n'était parti : un brouillon neuf repart de zéro
        ligne = None
    if ligne is None:
        fiches = [cartes[c] for c in p["cles"] if c in cartes]
        ligne = {**dict.fromkeys(COL_ENVOIS, ""), "id": p["id"], "reseau": p["reseau"], "type": p["type"],
                 "cles": " ".join(p["cles"]), "essais": "0", "empreinte_texte": social.empreinte_texte(p),
                 "empreinte_fiche": " ".join(map(social.empreinte_fiche, fiches))}
        envois.append(ligne)
    cible = next((x for x in envois if x["id"] == p["cible"]), None) if p.get("cible") else None
    # une levée, ou une correction « en réponse », se place sous l'annonce
    envoi = {**p, "repond_a": cible["reference"]} if cible and (p["type"] == "levee" or p.get("en_reponse")) else p
    sur_place = p["type"] == "retrait" or (cible is not None and client.MODIFIE)
    rejouable = sur_place or client.REJOUABLE               # refaire ne peut pas créer de doublon

    def conclut(etat, ref="", url=""):
        ligne.update(etat=etat, reference=ref or ligne["reference"], url=url or ligne["url"])
        if etat == "envoye" and cible and p["type"] != "levee":    # une annonce levée reste en ligne
            # tant que l'ancienne publication Bluesky n'est pas retirée, les deux sont en ligne
            cible["etat"] = "supprime" if p["type"] == "retrait" else "complete" if p.get("en_reponse") else "remplace" if sur_place else "a_retirer"
        persiste(envois, f"Réseaux : {p['id']} {etat}")
        if etat == "envoye" and cible and cible["etat"] == "a_retirer":
            try:
                client.retire(cible["reference"])
            except (reseaux.Refus, reseaux.Panne) as e:
                print(f"  la nouvelle est en ligne, l'ancienne n'a pas pu être retirée : {e}")
                return "a_retirer"
            cible["etat"] = "remplace"
            persiste(envois, f"Réseaux : {cible['id']} remplacée")
        return etat

    def retrouve():
        """(issue, résultat) : trouvee, absente ou inconnue."""
        if sur_place:
            return "absente", None                          # rien de neuf à chercher : on refait le geste
        try:
            res = client.retrouve(envoi)
            return ("trouvee", res) if res else ("absente", None)
        except (reseaux.Refus, reseaux.Panne) as e:
            print(f"  impossible de savoir si la publication est partie : {e}")
            return "inconnue", None

    while True:
        if ligne["etat"] == "en_cours" and ligne["empreinte_texte"] != social.empreinte_texte(p):
            # brouillon refait après une coupure : sa clé a changé, l'ancien envoi n'est plus retrouvable
            return conclut("a_verifier")
        if ligne["etat"] == "en_cours":                     # un essai précédent n'a pas eu de réponse
            issue, res = retrouve()
            if issue == "trouvee":
                return conclut("envoye", *res)
            if issue == "inconnue" or not rejouable or int(ligne["essais"]) >= ESSAIS:
                return conclut("a_verifier")
        if int(ligne["essais"]) >= ESSAIS:
            return conclut("a_verifier")
        ligne.update(etat="en_cours", essais=str(int(ligne["essais"]) + 1),
                     envoye_le=maintenant().isoformat(timespec="seconds"))
        persiste(envois, f"Réseaux : {p['id']} en cours")
        try:
            if p["type"] == "retrait":
                client.retire(cible["reference"])
                res = (cible["reference"], cible["url"])
            elif sur_place:
                res = client.remplace(p, cible["reference"])
            else:
                res = client.publie(envoi)
        except reseaux.Refus as e:
            print(f"  refusé par le réseau : {e}")
            return conclut("echec")
        except reseaux.Panne as e:
            print(f"  pas de réponse claire, essai {ligne['essais']} : {e}")
            time.sleep(pause)
            continue
        return conclut("envoye", *res)


def passe(clients=None, persiste=pousse, pause=PAUSE, maint=None, md=None, dossier=None, envois=None, arret=None) -> dict:
    """Un passage complet. Les arguments servent aux tests."""
    clients = clients or reseaux.CLIENTS
    maint, md = maint or maintenant(), md or modes()
    cartes = social.registre()
    envois = lit_csv(ENVOIS) if envois is None else envois
    lot = social.publications(dossier) if dossier else social.publications()
    autres, bilan, ouverts = [p for _, p in lot], {}, {}
    # une correction passe avant une annonce : d'abord ne plus tromper
    # une règle du jeudi passe en dernier : si deux alertes prennent la journée, elle attend le jeudi suivant
    lot.sort(key=lambda fp: (fp[1].get("type") in social.COMPTES, fp[1].get("type") == "regle"))
    for f, p in lot:
        if (arret or ARRET).exists():
            print("Interrupteur admin/ARRET présent : rien ne part.")
            bilan["_arret"] = "arret"
            break
        ligne = next((x for x in envois if x["id"] == p.get("id")), None)
        if ligne and ligne["etat"] not in ("en_cours", "echec"):
            continue
        reseau = p.get("reseau")
        if not p or reseau not in RESEAUX:
            print(f"✗ {f.name} : fichier illisible ou réseau inconnu")
            bilan[f.name] = "refusee"
            continue
        mode = md.get(reseau, "dry-run")
        if mode == "dry-run":
            print(f"· {f.name} : réseau à blanc, rien n'est envoyé")
            bilan[f.name] = "a blanc"
            continue
        if (not ligne or ligne["etat"] == "echec") and not social.encore_bonne(p, maint):
            continue                                     # rien n'est parti et c'est périmé : on l'oublie
        # Les conditions sont rejugées maintenant, sur le registre de main, pas sur celui du brouillon.
        defauts = social.controle_sur(p, maint, cartes, [x for x in envois if x is not ligne], mode, autres)
        reprise = ligne and ligne["etat"] == "en_cours"
        if defauts and not reprise:
            print(f"✗ {f.name}\n    " + "\n    ".join(defauts))
            bilan[f.name] = "refusee"
            continue
        try:
            if reseau not in ouverts:
                ouverts[reseau] = clients[reseau]()
        except KeyError as e:
            print(f"✗ {f.name} : clé {e} absente des secrets GitHub")
            bilan[f.name] = "sans cle"
            continue
        if reprise and defauts:                          # coupée au milieu et plus valable : savoir, sans refaire
            ligne["essais"] = str(ESSAIS)
        print(f"→ {f.name}")
        bilan[f.name] = envoie(p, ouverts[reseau], envois, cartes, persiste, pause)
        print(f"  {bilan[f.name]}")
    return bilan


def acces() -> int:
    code = 0
    for r in RESEAUX:
        if not reseaux.configure(r):
            print(f"· {r} : clés absentes ({', '.join(reseaux.SECRETS[r])})")
            continue
        try:
            print(f"::notice title={r}::accès confirmé, {reseaux.CLIENTS[r]().acces()}")
        except (reseaux.Refus, reseaux.Panne, KeyError) as e:
            print(f"::error title={r}::accès refusé, {e}")
            code = 1
    return code


if __name__ == "__main__":
    if "--acces" in sys.argv:
        sys.exit(acces())
    resultat = passe()
    for nom, etat in resultat.items():
        print(f"::{'error' if etat in MAUVAIS else 'notice'} title={nom}::{etat}")
    sys.exit(any(e in MAUVAIS for e in resultat.values()))
