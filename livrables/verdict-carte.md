# Verdict carte · 2026-12-08

Agent : Vérificateur Carte, passage hors lundi déclenché par l'ajout de la zone `FR-MC-Sancy` ce matin. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes. Je n'ai écrit ni l'alerte contrôlée ni la ligne CSV contrôlée.

## Verdict global : CONFORME. 0 alerte perdue, 40 marqueurs attendus, 40 affichés. Le repère du Sancy est plausible : coordonnée gardée telle quelle.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 168 fiches, **0 alerte perdue**, 0 constat carte, 0 bloquant. Les 15 constats non bloquants concernent le registre (fraîcheur) et sortent de mon périmètre.
- `livrables/audit-qualite.md` (daté du 2026-12-08) : section « 🗺 Cohérence carte / registre » à 0 alerte perdue. Concorde avec mon passage.
- `python3 site/build_site.py` : « OK (QA passée) », 79 alertes actives, **aucun `⚠ carte`** sur stderr.
- Recalcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`) : 79 actives, 40 zones résolues uniques, 0 zone non mappée.
- Fichiers modifiés : ce verdict seulement. Je n'ai touché ni `zones-coords.csv`, ni `build_site.py`, ni les fiches d'alerte. Le build a régénéré `site/index.html`.

## Actions à porter

Aucune action bloquante. Aucune nouvelle recommandation : la ligne `FR-MC-Sancy` est bien rangée dans le bloc « FRANCE (T2/T3) », sous `FR-MC`.

## 1. Zone contrôlée : `FR-MC-Sancy`

Alerte : `reglementation|FR-MC-Sancy|GR4-GR30-puy-de-Sancy-cretes-acces-pietons-interdit-domaine-skiable|2026-12-19` (statut ACTIF, MOYENNE). Fiche : `livrables/alertes/reglementation--fr-mc-sancy--gr4-gr30-puy-de-sancy-cretes-acces-pietons-interdit-domaine-skiable--2026-12-19.md`.

Ligne ajoutée avant mon passage (bloc « FRANCE (T2/T3) ») :
`FR-MC-Sancy;Massif du Sancy (puy de Sancy, crêtes, Le Mont-Dore);45.53;2.81`

- **Résolution** : le code est identique à la zone de l'alerte, donc l'alerte a son propre marqueur. OK.
- **Rattachement** : conforme. D'après `zones-sources.md`, FR-MC couvre le Puy-de-Dôme (63) et les sentiers GR4 et GR30. Le code suit la convention de sous-zone (préfixe `FR-MC-`).
- **Plausibilité : PLAUSIBLE, coordonnée non corrigée.** Repères (géographie connue, sans lecture web) :
  - sommet du puy de Sancy (1 885 m) : environ 45.528 ; 2.814 ;
  - Le Mont-Dore (bourg) : environ 45.576 ; 2.809, à environ 5 km au nord du sommet.
  - Le point 45.53 ; 2.81 se trouve à environ 300 à 400 m du sommet, sur la ligne de crêtes du Sancy (Pas de l'Âne, GR4/GR30), dans le Puy-de-Dôme. C'est exactement la portion visée par l'alerte. À deux décimales près, on ne peut pas faire mieux.
- **Pourquoi une ligne dédiée plutôt qu'un alias vers FR-MC** : je ne recommande pas d'alias. Le centroïde de FR-MC (45.10 ; 2.85, Cantal) est à environ 48 km au sud du Sancy. Avec un alias, ou par simple résolution de préfixe sans cette ligne, l'interdiction des crêtes du Sancy serait affichée en plein Cantal.
- **Effet sur le compte** : +1 marqueur. Aucune autre alerte active ne se résout vers `FR-MC` : le marqueur parent n'est pas affiché, et il n'y a pas de doublon.
- **Remarque hors périmètre, pour le vérificateur d'alertes** : la validité de l'alerte commence le 19/12/2026, mais la fiche est au statut ACTIF dès aujourd'hui, donc le marqueur est déjà visible. C'est cohérent avec une alerte annoncée ; je ne juge pas ce choix.

## 2. Zone mère : `FR-MC` (45.10 ; 2.85)

Elle ne porte aucune alerte active aujourd'hui, donc je n'ai pas de plausibilité à juger. Pour mémoire : FR-MC couvre onze départements (03 à 87). Comme pour ES-NORTE, toute future alerte localisée (Aubrac, Lot, Limousin, Puy-de-Dôme) méritera une ligne dédiée plutôt que le repli sur ce point.

## 3. Compte de marqueurs

Attendu (zones uniques actives résolues) : **40**. Affiché dans `site/index.html` après le build : « **40** zones en alerte active ». **Conforme.**
Le 07/12, il y avait 39 marqueurs pour 78 actives. Le Sancy ajoute 1 alerte et 1 marqueur (79 actives, 40 marqueurs).

## 4. Recommandations laissées (non appliquées)

- Aucune nouvelle.
- Je reconduis sans réexamen les recommandations précédentes (verdicts des 23/11, 25/11, 04/12 et 07/12) : rangement de `ES-NORTE-Bizkaia-Muskiz` sous `ES-NORTE` et de `ES-NAV-RIO-ARA-Roncesvalles` sous `ES-NAV-RIO-ARA` ; Tenerife, Latium, Côte d'Émeraude (alias Dinard et Saint-Briac), Valais (alias Randa et Orsières), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE (centroïde situé dans les terres), renommage facultatif de `Loire-Atlantique-Briere` en `FR-BRE-Briere`, libellé de FR-EST qui ne nomme pas les Hauts-de-France.
