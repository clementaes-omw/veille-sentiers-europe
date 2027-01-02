# Fonctionnement de la veille

Page interne : comment le registre se remplit, se contrôle et se publie. La présentation du
projet est dans le [README](../README.md).

**Site public : https://www.alertes-rando.info** (GitHub Pages, domaine vérifié).
Dépôt canonique du projet depuis le 2026-07-17. Le site est reconstruit et déployé à chaque
fusion sur main (`.github/workflows/pages.yml`, boucle QA en garde-fou : un build non
conforme ne se déploie pas). La veille quotidienne tourne en **routine cloud claude.ai**
(7h Europe/Paris) qui publie par PR (`git push` de sa branche, puis `gh`) — voir `ROUTINE-PROMPT.md`.
Tous les chemins d'`agent-prompt.md` sont relatifs à la racine du dépôt.

Site de veille terrain **indépendant de l'app OMW** (les mentions légales de la page À propos nomment
son éditeur, OMW Studio, et le contrôle bloque toute autre mention) : état des grands sentiers (incendies,
fermetures, reroutages, réglementation). Périmètre v2 (depuis le 17/07/2026) : **Europe de
l'Ouest** — France + Réunion, péninsule Ibérique complète, arc alpin (CH/IT/AT), Allemagne,
Benelux, îles Britanniques, Scandinavie, Islande. 32 zones-sources, cadence étagée.

Créé le 2026-07-17. Même mécanique que la veille OMW (`../veille-critique` + agent 07),
avec deux différences structurantes :
1. **L'unité de veille est la zone-source**, pas le sentier (un arrêté du Var couvre d'un
   coup GR®51/GR®98/GR®9/GR®49…) — voir `referentiel/zones-sources.md`.
2. **Cadence étagée** pour contenir le coût : T1 quotidien en saison (zones à risque),
   T2 hebdo en rotation (6 lots), T3 mensuel, escalade → quotidien si alerte HAUTE.

## Structure

- `CHANGELOG.md` — journal des changements de **fabrique** (générateur, contrôles qualité,
  CI, présentation). Pas les runs de veille : ceux-là laissent leur digest daté dans
  `livrables/`. Démarré le 08/08/2026, quand le `git log` a cessé de suffire.
- `referentiel/zones-sources.md` — périmètre, cadences, sources par zone, contournements
  éprouvés (hérités de l'été 2026 OMW) ; sources ES vérifiées le 17/07/2026.
- `referentiel/sentiers-db.csv` — **base de données sentiers complète** (582 itinéraires :
  192 GR, 331 GRP, 37 GRT transfrontaliers, 18 caminos, hautes routes ; priorités P1/P2/P3).
  Construite le 2026-07-17 depuis les listes FFRandonnée/Wikipédia + couches curées ;
  script rejouable : `referentiel/outils/build_db.py` (+ dumps wikitext sources).
- `referentiel/sentiers.md` — vue lisible des itinéraires prioritaires (P1).
- `agent-prompt.md` — prompt du run de veille (dédoublonnage par clé, digest, registre).
- `livrables/alertes/` — registre persistant, **un fichier par alerte** (éclaté le 25/07/2026 : un fichier monolithique de 122 Ko était réécrit en entier à chaque run et se faisait condenser). **Amorcé par import du registre OMW**
  (mêmes alertes France). Schéma de colonnes = celui du site, ne pas changer.
- `livrables/digest_AAAA-MM-JJ.md` — un digest par run.
- `site/build_site.py` — lit le registre, contrôle la qualité, écrit le site dans `_site/`
  (dossier ignoré par git, déployé par `pages.yml`). Une page par alerte, par sentier et par
  région, plus la carte, le bivouac, les rapports, le guide et le sitemap.
- `site/pages.py` — les gabarits HTML. `site/statique/` — feuille de style, scripts, icônes et
  image de partage. `site/indexnow.py` — signale les pages du jour à Bing après la mise en ligne.
- `site/anglais.py` — les pages anglaises : `/en/`, `/en/wild-camping/` et huit `/en/<sentier>/`. Les pages,
  les règles de bivouac et les repères traduits sont dans `referentiel/anglais.json`, les alertes traduites
  dans `livrables/anglais/`. Chaque texte porte l'empreinte du français qu'il traduit ; s'il ne correspond plus, la page renvoie à la source officielle et
  au français. `python3 site/anglais.py` dit ce qui reste à reprendre.
- `site/affiches.py`, `site/dessin.py` et `site/mots.py` — les tuiles illustrées. À chaque build, le
  registre décide quelle fermeture ouvre l'accueil, quelle carte la montre et où tient le texte.
  `mots.py` tire du titre et des dates le lieu, la phrase courte et les grands chiffres. Un dessin
  qui échoue est remplacé par la même tuile sans carte : il ne bloque jamais la mise à jour.
- `referentiel/lieux-cote.csv` — les communes et lieux-dits que ces cartes savent placer.
  `referentiel/photos.csv` et `site/photos/` — la photo d'un sentier, avec sa légende.
  `site/dessin/LISEZMOI.md` — provenance et licences des dessins.
- `referentiel/sentiers-pages.csv` et `referentiel/regions.csv` — les sentiers et les régions qui
  ont leur page.
- **Les mots du site.** Position choisie par l'éditeur le 01/01/2027 : « le réflexe avant de partir ».
  Une page répond à une question sur un lieu. Employer : fermé, dévié, rouvert, interdit, accès
  réglementé ; ouvert ou fermé, autorisé ou interdit ; le nom usuel du sentier, la commune, le
  massif, le col ; arrêté, source, vérifié le. Éviter : perturbation, impacté, incident, zone ou
  secteur seuls ; et toute promesse que la veille ne tient pas (« toutes les alertes », « temps
  réel », « n° 1 », « la référence »). « Ouvert » ne s'affirme que si une source officielle le dit.
  Sans alerte, la page écrit qu'il n'y en a pas et que cela ne veut pas dire ouvert.
- `referentiel/sentiers-reperes.csv` — la partie « Avant de partir » d'une page de sentier : qui
  décide et balise, où lire l'état du jour, périodes à surveiller. Une ligne vaut un fait lu sur
  une page, avec son adresse, sa date et le jour de lecture. Elle ne dit jamais qu'un sentier est
  ouvert ou fermé aujourd'hui : c'est le rôle d'une fiche d'alerte. Une ligne mal formée est
  écartée ; une ligne relue il y a plus de 200 jours est signalée par le build, sans le bloquer.
- `site/audit_qualite.py` — **audit de fraîcheur du registre** (déterministe, hors ligne,
  sans clé d'API). Le build contrôle la forme de ce qui est publié ; l'audit contrôle sa
  vérité dans le temps : fiches périmées au regard de leur propre validité, descriptions
  restées en arrière du suivi interne, validités expirées, hypothèses jamais tranchées,
  sources vieillies. Depuis l'onglet Carte, il contrôle aussi la **cohérence carte/registre**
  (section « 🗺 Cohérence carte / registre » du rapport) : toute alerte active dont la zone
  ne se résout vers aucun code de `referentiel/zones-coords.csv` est BLOQUANTE (publiée mais
  invisible sur la carte, « alerte perdue ») ; le compte de marqueurs doit couvrir toutes les
  actives ; toute zone-source du référentiel encore sans coordonnées est signalée (non
  bloquant). Écrit `livrables/audit-qualite.md`, code retour 1 s'il reste un
  constat bloquant. Tourne aussi seul sur GitHub (`.github/workflows/audit-qualite.yml`,
  07h47 UTC + à chaque poussée touchant le registre) et ouvre une issue en cas de blocage.
- `site/verif_faits.py` — **garde-fou de réécriture**. Compare la prose des alertes à une
  référence git et refuse toute reprise de texte qui perd ou invente un nombre, une date,
  une URL ou un nom propre. Le style d'une alerte se retouche ; ses faits, non. Utilisé
  lors du passage de la skill `humanizer` sur le registre (08/08/2026) et à relancer après
  toute réécriture de texte existant.
- `agents/veilleur-reouvertures.md` — **l'autre moitié de la veille** : cherche ce qui a rouvert, en sous-agent distinct, avant la
  recherche des fermetures. S'appuie sur `admin/reouvertures.py` (signaux), `admin/calendrier.py` (quand relire, selon la cause) et
  `admin/recueils.py` (arrêtés des préfectures). Jugements dans `admin/reouvertures.csv`, recueils lus dans `admin/recueils-lus.csv`.
- `agents/verificateur-alertes.md` — **agent relecteur qualité**, exécuté en sous-agent
  DISTINCT à chaque run (l'agent de veille ne relit pas son propre travail). Il ne cherche
  pas d'événement nouveau : il audite l'existant à partir du rapport ci-dessus, corrige les
  décrochages de description et le ton, et remonte ce qui exige une source nouvelle.
  Motivé par le défaut du 02/08/2026 : des mises à jour parties dans le champ `statut:`
  (invisible) pendant que le texte affiché restait figé deux semaines en arrière.
- `agents/verificateur-carte.md` — **agent relecteur de la carte**, distinct de la veille.
  À partir de la section carte de `livrables/audit-qualite.md`, il propose une entrée
  plausible dans `referentiel/zones-coords.csv` pour chaque nouvelle zone signalée « perdue »
  (repère géographique explicite, jamais de coordonnée inventée), contrôle la plausibilité des
  centroïdes existants au regard des alertes qu'ils portent, et vérifie le compte de marqueurs.
  Il écrit `livrables/verdict-carte.md` et n'ajoute que des lignes neuves au CSV.

- `ADMIN-PROMPT.md` et `admin/` — **l'administrateur**, qui passe chaque matin à 8 h 20 après la veille :
  contrôle du bulletin, du site, du registre et du courrier, missions d'entretien, publications sur les
  réseaux. Mode d'emploi, interrupteur et clés dans `admin/RUNBOOK.md`.

## Lancer un run de veille

Coller le contenu d'`agent-prompt.md` dans une session Claude Code (ou en faire une tâche
planifiée quand le coût/run sera validé). Le run lit le registre + le référentiel, couvre
T1 + lot T2 du jour + escalades, écrit digest + registre + log, puis reconstruit le site :

    python3 site/build_site.py

Déploiement : automatique via GitHub Pages à chaque fusion sur main.
