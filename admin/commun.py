"""Ce que les scripts de l'administrateur partagent : chemins, heure de Paris, modes, registres CSV.

Sans dépendance, comme le générateur du site.
"""
import csv
import hashlib
import json
import re
import sys
from datetime import date, datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ADMIN = Path(__file__).resolve().parent
RACINE = ADMIN.parent
sys.path.insert(0, str(RACINE / "site"))

PARIS = ZoneInfo("Europe/Paris")
SITE = "https://www.alertes-rando.info"
DEPOT = "clementaes-omw/veille-sentiers-europe"
ARRET = ADMIN / "ARRET"
MODE = ADMIN / "mode.json"
JOURNAL = ADMIN / "journal.csv"
MISSIONS = ADMIN / "missions.csv"
SOCIAL = ADMIN / "social"
ENVOIS = SOCIAL / "envois.csv"
REGLES = ADMIN / "regles.json"       # textes des posts du jeudi, montrés à l'éditeur par lots

RESEAUX = ("bluesky", "facebook", "instagram")
MODES = ("dry-run", "approval", "live")
COL_ENVOIS = ["id", "reseau", "type", "cles", "reference", "url", "envoye_le", "empreinte_texte",
              "empreinte_fiche", "etat", "essais"]


def maintenant() -> datetime:
    return datetime.now(PARIS)


def aujourdhui() -> date:
    return maintenant().date()


def instant(iso: str) -> datetime:
    """Date ISO avec fuseau ; sans fuseau, l'heure est celle de Paris."""
    d = datetime.fromisoformat(iso)
    return d if d.tzinfo else d.replace(tzinfo=PARIS)


def modes(chemin: Path = None) -> dict:
    """Mode de chaque réseau. Fichier absent, illisible ou valeur inconnue : dry-run. Une faute de
    frappe ne doit jamais ouvrir une vanne."""
    try:
        lu = json.loads((chemin or MODE).read_text(encoding="utf-8"))
        lu = lu if isinstance(lu, dict) else {}
    except (OSError, ValueError):
        lu = {}
    return {r: lu.get(r) if lu.get(r) in MODES else "dry-run" for r in RESEAUX}


def lit_csv(chemin: Path) -> list:
    if not chemin.exists():
        return []
    with chemin.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f, delimiter=";"))


def ecrit_csv(chemin: Path, colonnes: list, lignes: list) -> None:
    with chemin.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, colonnes, delimiter=";", lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(lignes)


def empreinte(*morceaux) -> str:
    """Empreinte courte et stable d'un contenu : elle prouve que le texte envoyé est celui qui a été relu."""
    return hashlib.sha256("\x1f".join(str(m or "") for m in morceaux).encode()).hexdigest()[:16]


def sans_url(s: str) -> str:
    return re.sub(r"https?://\S+", " ", s)


def liens_de(source: str) -> list:
    """Adresses d'un champ source en markdown, parenthèses comprises : « …/plan%20(1).pdf »."""
    lus = re.findall(r"\]\((https?://(?:[^\s()]|\([^\s()]*\))+)\)", source)
    reste = re.sub(r"\]\(https?://(?:[^\s()]|\([^\s()]*\))+\)", "] ", source)
    lus += [u.rstrip(".,;)]") for u in re.findall(r"https?://[^\s|]+", reste)]
    return list(dict.fromkeys(lus))
