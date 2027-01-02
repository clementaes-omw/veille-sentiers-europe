#!/usr/bin/env python3
"""
Premier geste du passage du matin : l'état du site en une page, et ce qu'il faut faire.
Ne modifie rien.

    python3 admin/controle.py                        contrôle du moment
    python3 admin/controle.py --relance              la veille a déjà été relancée aujourd'hui
    python3 admin/controle.py --a 2027-01-02T08:20   simule une autre heure de Paris (test de panne)
    python3 admin/controle.py --json                 même chose, pour un programme
    python3 admin/controle.py tirage                 les 5 alertes à contre-vérifier cette semaine
    python3 admin/controle.py liens                  les liens morts, en panne ou fermés aux robots
    python3 admin/controle.py missions               les missions dues aujourd'hui

Code de sortie : 0 rien à faire, 1 au moins une action, 2 contrôle impossible.
"""
import argparse
import json
import random
import re
import subprocess
import sys
from datetime import date, datetime, timedelta
from pathlib import Path

if __package__ in (None, ""):
    sys.path.insert(0, str(Path(__file__).resolve().parent.parent))
from admin.commun import ARRET, DEPOT, ENVOIS, JOURNAL, MISSIONS, PARIS, RACINE, instant, lit_csv, maintenant, modes

import audit_qualite as aq                              # noqa: E402
import build_site as b                                  # noqa: E402

RELANCE_AVANT = (9, 30)       # après cette heure, une relance ne tiendrait plus le délai de 11 h
ALERTE_A = (10, 25)           # le retour est programmé à 10 h 30 ; un peu d'avance ne doit rien cacher
# Âge au-delà duquel une tâche GitHub est muette. Les horaires GitHub glissent de plusieurs heures.
TACHES = {"pages.yml": 48, "courrier.yml": 36, "watchdog-veille.yml": 36, "audit-qualite.yml": 36,
          "sante.yml": 36, "social.yml": None}              # social : à la demande, jamais « muette »
MISE_EN_SERVICE = date(2027, 1, 1)
DEMANDE_TOUS_LES = timedelta(days=7)   # l'éditeur ne reçoit pas une pile de questions
ENTRETIEN_PAR_PASSAGE = 3     # missions mensuelles ou plus rares


def sh(*a) -> str:
    try:
        r = subprocess.run(a, cwd=RACINE, capture_output=True, text=True, timeout=90)
    except (OSError, subprocess.TimeoutExpired) as e:
        raise RuntimeError(f"{a[0]} : {type(e).__name__}") from None
    if r.returncode:
        raise RuntimeError((r.stderr or r.stdout).strip()[:300])
    return r.stdout


def gh(chemin: str):
    return json.loads(sh("gh", "api", f"repos/{DEPOT}/{chemin}"))


# ---------------------------------------------------------------- veille

def etat_veille(jour: date) -> dict:
    """Où en est le bulletin du jour : sur main, dans une PR, dans une branche, ou nulle part."""
    fichier = f"livrables/digest_{jour.isoformat()}.md"
    sh("git", "fetch", "--quiet", "--prune", "origin", "+refs/heads/main:refs/remotes/origin/main",
       "+refs/heads/claude/*:refs/remotes/origin/claude/*")
    def contient(ref):
        return bool(sh("git", "ls-tree", "--name-only", ref, "--", fichier).strip())
    if contient("origin/main"):
        return {"ou": "main"}
    refs = [x for x in sh("git", "for-each-ref", "--format=%(refname:short)", "--sort=-committerdate",
                          "--count=40", "refs/remotes/origin/claude").split() if contient(x)]
    if not refs:
        return {"ou": "nulle part"}
    branche = refs[0].removeprefix("origin/")
    prs = gh(f"pulls?state=open&head={DEPOT.split('/')[0]}:{branche}")
    return {"ou": "pr" if prs else "branche", "branche": branche, "pr": prs[0]["number"] if prs else None}


def decide_veille(maint: datetime, etat: dict, relancee: bool) -> tuple:
    """(action, phrase). OK, PUBLIER, RELANCER, ATTENDRE ou ALERTER."""
    hm = (maint.hour, maint.minute)
    if etat["ou"] == "main":
        return "OK", "Le bulletin du jour est sur main."
    tard = hm >= ALERTE_A
    if etat["ou"] != "main" and etat["ou"] != "nulle part" and tard:
        ou = f"la PR {etat['pr']}" if etat["ou"] == "pr" else f"la branche {etat['branche']}"
        return "ALERTER", (f"Le bulletin est bloqué dans {ou}. Le publier si les contrôles sont verts, et prévenir "
                           "l'éditeur avant 11 h dans tous les cas.")
    if etat["ou"] == "pr":
        return "PUBLIER", f"Le bulletin est prêt dans la PR {etat['pr']} : vérifier ses contrôles et la fusionner."
    if etat["ou"] == "branche":
        return "PUBLIER", f"Le bulletin est dans la branche {etat['branche']} sans PR : ouvrir la PR, contrôler, fusionner."
    if hm < (7, 45) and not relancee:
        return "ATTENDRE", "La veille part vers 7 h : il est trop tôt pour la juger."
    if tard:
        return "ALERTER", ("Toujours pas de bulletin : prévenir l'éditeur avant 11 h, avec la cause lue dans la "
                           "session de la veille et le geste précis qui débloque.")
    if relancee:
        return "ATTENDRE", "Veille déjà relancée : revérifier à 10 h 30."
    if hm <= RELANCE_AVANT:
        return "RELANCER", "Aucun bulletin : lire la session de la veille, la relancer une seule fois, revérifier à 10 h 30."
    return "ALERTER", "Aucun bulletin et trop tard pour relancer dans les temps : prévenir l'éditeur avec la cause."


# ---------------------------------------------------------------- technique, registre, courrier

def etat_taches(maint: datetime) -> list:
    """[(action ou '', phrase)] pour chaque tâche GitHub."""
    out = []
    for nom, age_max in TACHES.items():
        try:
            runs = gh(f"actions/workflows/{nom}/runs?per_page=5&branch=main")["workflow_runs"]
        except RuntimeError as e:
            out.append(("REPARER", f"{nom} : illisible ({str(e)[:80]})"))
            continue
        finis = [r for r in runs if r["status"] == "completed" and r["conclusion"] not in ("cancelled", "skipped")
                 and r["event"] != "pull_request"]       # un fork peut nommer sa branche « main »
        if not finis and age_max is None:
            continue
        if not finis:
            out.append(("REPARER", f"{nom} : jamais terminée"))
            continue
        r = finis[0]
        age = (maint - datetime.fromisoformat(r["created_at"].replace("Z", "+00:00"))).total_seconds() / 3600
        if r["conclusion"] != "success":
            out.append(("REPARER", f"{nom} : {r['conclusion']}, {r['html_url']}"))
        elif age_max and age > age_max:
            out.append(("REPARER", f"{nom} : dernier passage il y a {age:.0f} h"))
        else:
            out.append(("", f"{nom} : OK il y a {max(age, 0):.0f} h"))
    return out


def annotations_sante() -> list:
    """Ce que sante.yml a relevé, lu par les annotations du job : le dernier passage, puis, pour les
    contrôles longs du lundi (liens, composants), le dernier passage qui les a faits."""
    def finis(filtre):
        return [r for r in gh(f"actions/workflows/sante.yml/runs?{filtre}")["workflow_runs"]
                if r["status"] == "completed" and r["conclusion"] in ("success", "failure")
                and r["event"] != "pull_request"]        # une PR peut modifier sante.py : elle ne fait pas foi
    runs = finis("branch=main&per_page=5")[:1]
    longs = finis("event=workflow_dispatch&per_page=3") + finis("event=schedule&per_page=9")
    runs += sorted(longs, key=lambda r: r["created_at"], reverse=True)
    out, vus = [], set()
    for r in runs:
        titres = set()
        for j in gh(f"actions/runs/{r['id']}/jobs")["jobs"]:
            for a in gh(f"check-runs/{j['id']}/annotations?per_page=100"):
                if a.get("title") and a["title"] not in vus:
                    titres.add(a["title"])
                    out.append((a["annotation_level"], f"{a['title']} ({r['created_at'][:10]}) : {a['message']}"))
        vus |= titres
        if {"Liens des sources", "Composants"} <= vus:
            break
    return out


def courrier_en_retard(maint: datetime) -> list:
    out = []
    for f in sorted((RACINE / "courrier" / "entrants").glob("*.md")):
        t = f.read_text(encoding="utf-8")
        recu = re.search(r"^recu: (.+)$", t, re.M)
        if re.search(r"^statut: A_QUALIFIER$", t, re.M) and recu:
            h = (maint - instant(recu[1].strip()).astimezone(PARIS)).total_seconds() / 3600
            out.append(("TRAITER" if h > 48 else "", f"{f.name} attend depuis {h:.0f} h"))
    return out


def envois_en_suspens(envois: list, maint: datetime) -> list:
    gestes = {"en_cours": "envoi coupé : relancer la tâche Réseaux sociaux", "echec": "refusé par le réseau : lire la tâche",
              "a_verifier": "peut-être en ligne : ouvrir la page du réseau", "a_retirer": "remplacée mais encore en ligne : la retirer"}
    return [("PUBLICATION", f"{x['id']} : {gestes[x['etat']]}") for x in envois if x["etat"] in gestes
            # un refus n'a rien mis en ligne : passé le délai d'envoi, il n'y a plus rien à faire
            and not (x["etat"] == "echec" and maint - instant(x["envoye_le"]) > timedelta(hours=24))]


# ---------------------------------------------------------------- missions

def derniere_fois(journal: list) -> dict:
    out = {}
    for l_ in journal:
        for m_ in (l_.get("missions") or "").split():
            out[m_] = max(out.get(m_, ""), l_.get("date") or "")
    return out


def echeance(cadence: str, jour: date):
    """Date à partir de laquelle la mission est due si elle n'a pas été faite depuis. None : sur événement."""
    if cadence == "jour":
        return jour
    if cadence == "jeudi":                                # un jeudi manqué ne se rattrape pas le lendemain
        return jour if jour.weekday() == 3 else None
    if cadence in ("lundi", "vendredi"):
        e = jour - timedelta(days=(jour.weekday() - (0 if cadence == "lundi" else 4)) % 7)
        return e if e >= MISE_EN_SERVICE else None
    if cadence == "mois":
        return jour - timedelta(days=29)
    if cadence == "trimestre":
        return jour - timedelta(days=90)
    if cadence.startswith("date:"):
        jours = [date(a, *map(int, x.split("-"))) for a in (jour.year - 1, jour.year)
                 for x in cadence[5:].split("|")]
        passee = max(d for d in jours if d <= jour)
        return passee if jour - passee < timedelta(days=60) else None
    return None


def missions_dues(jour: date, missions: list, journal: list) -> dict:
    """Les missions courtes dues, au plus trois missions d'entretien, la plus ancienne d'abord, et une
    seule mission à soumettre à l'éditeur : sans réponse, elle ne doit pas bloquer l'entretien."""
    fait, courtes, entretien, demandes = derniere_fois(journal), [], [], []
    for m_ in missions:
        e = echeance(m_["cadence"], jour)
        if m_.get("attend") or e is None or fait.get(m_["id"], "") >= e.isoformat():
            continue
        (courtes if m_["cadence"] in ("jour", "lundi", "jeudi", "vendredi") else
         demandes if m_.get("autonomie") in ("Demande", "Éditeur") else entretien).append(m_)
    recentes = max((fait.get(m_["id"], "") for m_ in missions if m_.get("autonomie") == "Demande"
                    and m_["cadence"] in ("mois", "trimestre")), default="")
    if recentes > (jour - DEMANDE_TOUS_LES).isoformat():
        demandes = []                                     # une question est déjà posée cette semaine
    for liste in (entretien, demandes):
        liste.sort(key=lambda m_: fait.get(m_["id"], ""))
    return {"courtes": courtes, "entretien": entretien[:ENTRETIEN_PAR_PASSAGE],
            "a_soumettre": demandes[:1],
            "en_attente": [m_["id"] for m_ in entretien[ENTRETIEN_PAR_PASSAGE:] + demandes[1:]],
            "suspendues": [f"{m_['id']} ({m_['attend']})" for m_ in missions if m_.get("attend")]}


def tirage(jour: date, n: int = 5) -> list:
    """Les mêmes cinq alertes toute la semaine : on ne choisit pas celles qui arrangent."""
    an, sem, _ = jour.isocalendar()
    actives = sorted((c for c in b.load_alertes() if not b.est_close(c)), key=lambda c: c["cle"])
    return random.Random(f"{an}-{sem}").sample(actives, min(n, len(actives)))


# ---------------------------------------------------------------- rapport

def rapport(maint: datetime, relancee: bool) -> dict:
    actions, infos = [], []
    def note(action, phrase):
        (actions if action else infos).append({"action": action, "quoi": phrase} if action else phrase)
    if ARRET.exists():
        note("ARRET", "L'interrupteur admin/ARRET est posé : contrôler et rendre compte, ne rien modifier ni publier.")
    act, phrase = decide_veille(maint, etat_veille(maint.date()), relancee)
    note("" if act == "OK" else act, phrase)
    for a, p in etat_taches(maint):
        note(a, p)
    try:
        for niveau, p in annotations_sante():
            if p.startswith(("Liens indécis", "Liens en panne", "Liens qui refusent")):            # longue liste, utile seulement à la mission M4
                continue
            note("REPARER" if niveau == "failure" else "", p)
    except RuntimeError as e:
        note("REPARER", f"santé du site illisible : {e}")
    cartes = b.load_alertes()
    for niveau, cle, msg in aq.auditer(cartes) + aq.auditer_carte(cartes, b.load_zones_coords()):
        if niveau == "BLOQUANT":
            note("CORRIGER", f"{cle} : {msg}")
    for a, p in courrier_en_retard(maint):
        note(a, p)
    for a, p in envois_en_suspens(lit_csv(ENVOIS), maint):
        note(a, p)
    for x in gh("issues?state=open&per_page=50"):
        sorte = "PR" if "pull_request" in x else "issue"
        note("", f"{sorte} {x['number']} ouverte : {x['title']}")
    dues = missions_dues(maint.date(), lit_csv(MISSIONS), lit_csv(JOURNAL))
    return {"a": maint.isoformat(timespec="minutes"), "veille": act, "actions": actions, "infos": infos,
            "modes": modes(), "missions": {
                "courtes": [f"{m_['id']} ({m_['autonomie']}) {m_['mission']}" for m_ in dues["courtes"]],
                "entretien": [f"{m_['id']} ({m_['autonomie']}) {m_['mission']}" for m_ in dues["entretien"]],
                "a_soumettre": [f"{m_['id']} ({m_['autonomie']}) {m_['mission']}" for m_ in dues["a_soumettre"]],
                "en_attente": dues["en_attente"], "suspendues": dues["suspendues"]}}


def main(argv=None) -> int:
    a = argparse.ArgumentParser(description="Contrôle du matin d'Alertes Rando")
    a.add_argument("cmd", nargs="?", choices=("tirage", "missions", "liens"))
    a.add_argument("--a", help="heure de Paris à simuler, ISO")
    a.add_argument("--relance", action="store_true")
    a.add_argument("--json", action="store_true")
    o = a.parse_args(argv)
    maint = instant(o.a) if o.a else maintenant()
    if o.cmd == "tirage":
        for c in tirage(maint.date()):
            print(f"- {b.titre_de(c)}\n    {c['fichier'] if 'fichier' in c else c['cle']}\n    {c['source']}")
        return 0
    if o.cmd == "liens":
        for _, p in annotations_sante():
            if p.startswith("Liens"):
                print(p + "\n")
        return 0
    if o.cmd == "missions":
        print(json.dumps(rapport_missions(maint.date()), ensure_ascii=False, indent=2))
        return 0
    try:
        r = rapport(maint, o.relance)
    except RuntimeError as e:
        print(f"contrôle impossible : {e}", file=sys.stderr)
        return 2
    if o.json:
        print(json.dumps(r, ensure_ascii=False, indent=2))
    else:
        print(f"Contrôle du {maint:%d/%m/%Y à %Hh%M} (Paris)\n\nÀ faire :")
        print("\n".join(f"  {x['action']:<9} {x['quoi']}" for x in r["actions"]) or "  rien")
        print("\nConstats :\n" + "\n".join(f"  {x}" for x in r["infos"]))
        print("\nModes : " + ", ".join(f"{k} {v}" for k, v in r["modes"].items()))
        print("\nMissions dues :\n" + "\n".join(f"  {x}" for x in r["missions"]["courtes"] + r["missions"]["entretien"]))
        for x in r["missions"]["a_soumettre"]:
            print(f"  à préparer puis soumettre à l'éditeur : {x}")
        if r["missions"]["en_attente"]:
            print("  aux prochains passages : " + " ".join(r["missions"]["en_attente"]))
        if r["missions"]["suspendues"]:
            print("  suspendues, à ne pas faire : " + ", ".join(r["missions"]["suspendues"]))
    return 1 if r["actions"] else 0


def rapport_missions(jour: date) -> dict:
    d = missions_dues(jour, lit_csv(MISSIONS), lit_csv(JOURNAL))
    return {"courtes": [m_["id"] for m_ in d["courtes"]], "entretien": [m_["id"] for m_ in d["entretien"]],
            "a_soumettre": [m_["id"] for m_ in d["a_soumettre"]],
            "en_attente": d["en_attente"], "suspendues": d["suspendues"]}


if __name__ == "__main__":
    sys.exit(main())
