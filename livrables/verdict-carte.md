# Verdict carte · 2026-12-04

Agent : Vérificateur Carte, passage ciblé sur la zone ajoutée aujourd'hui. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes. Je n'ai écrit ni l'alerte contrôlée ni la ligne CSV contrôlée.

## Verdict global : CONFORME. 0 alerte perdue, 39 marqueurs attendus, 39 affichés. Le repère d'Ault est plausible et je le garde tel quel.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 165 fiches, **0 alerte perdue**, 0 constat carte. Les 29 constats non bloquants concernent le registre (fraîcheur, validité échue) et sortent de mon périmètre.
- `livrables/audit-qualite.md` (daté du 2026-12-04) : section « 🗺 Cohérence carte / registre » à 0 alerte perdue. Ce résultat concorde avec le mien.
- `python3 site/build_site.py` : « OK (QA passée) », 76 alertes actives, **aucun `⚠ carte`** sur stderr.
- J'ai refait le calcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`) : 76 actives, 39 zones résolues uniques, 0 zone non mappée.
- Recherches web : 0, les repères connus suffisaient. Fichiers modifiés : ce verdict seulement. Je n'ai touché ni `zones-coords.csv`, ni `build_site.py`, ni les fiches d'alerte, ni `verdict-qualite.md`. Le build a régénéré `site/index.html`, ce que le passage autorisait.
- Un autre vérificateur travaille sur `livrables/alertes/` en même temps que moi : le compte peut encore bouger.

## Actions à porter

Aucune action bloquante. Rien n'est à corriger dans la fiche d'alerte : sa zone `FR-EST-Somme-Ault` correspond exactement au code CSV.

## 1. Zone contrôlée : `FR-EST-Somme-Ault`

Alerte : `fermeture|FR-EST-Somme-Ault|GR120-falaise-centre-bourg-bois-de-cise-glissement|2026-11-26` (active, MOYENNE). Fiche : `livrables/alertes/fermeture--fr-est-somme-ault--gr120-falaise-centre-bourg-bois-de-cise-glissement--2026-11-26.md`.

La ligne a été ajoutée avant mon passage, dans le bloc « FRANCE (T2/T3) », juste sous FR-EST :
`FR-EST-Somme-Ault;Ault (GR®120, côte picarde, Somme);50.10;1.45`

- **Résolution** : le code correspond exactement à la zone de l'alerte, donc l'alerte a son propre marqueur. OK.
- **Rattachement** : conforme. D'après le §5b de `zones-sources.md`, le département 80 (Somme) relève de **FR-EST**. Le tableau des zones-sources cite aussi le GR120 dans FR-EST. Le code suit la convention `XX-…` avec le préfixe FR-EST, ce qui le rend plus propre que le précédent `Loire-Atlantique-Briere`.
- **Plausibilité : PLAUSIBLE.** Repère : le bourg d'Ault (Somme), environ 50°06′ N, 1°27′ E, au sud de la baie de Somme, entre Mers-les-Bains/Le Tréport et Cayeux-sur-Mer. Le Bois de Cise est à environ 2 km au sud-ouest du bourg. Le point se trouve donc sur le tronçon fermé, à moins de 3 km de ses deux extrémités, et bien sur le littoral picard.
- **Pourquoi une ligne dédiée plutôt qu'un alias vers FR-EST** : je ne recommande pas d'alias. Le centroïde de FR-EST (48.10 ; 6.80, Vosges) est à environ 450 km d'Ault. Un alias, ou la simple résolution par préfixe si la ligne n'existait pas, placerait cette fermeture de falaise picarde au milieu des Vosges. Le marqueur le plus proche, FR-NOR (49.70 ; 0.35, côte d'Albâtre), est déjà à environ 90 km. La ligne dédiée suit le même modèle que `Cotes-Armor-Trebeurden`, `Cotes-Armor-Lancieux` et `Loire-Atlantique-Briere`.
- **Effet sur le compte** : +1 marqueur. La zone n'est fusionnée avec aucun autre code.

## 2. Zone mère contrôlée : `FR-EST` (48.10 ; 6.80)

Elle porte 2 alertes actives : `FR-EST-BasRhin-Obersteinbach` (GR53, Vosges du Nord) et `FR-EST-HautRhin-GrandBallon`. Le centroïde se trouve dans le massif des Vosges : il est **plausible** pour le Grand Ballon (à environ 40 km) et **approximatif** pour Obersteinbach (Vosges du Nord, environ 49.03 ; 7.70, à 120 km environ). Le point Vosges du Nord était déjà inscrit dans les recommandations du 23/11 et je le reconduis. Grâce à sa ligne dédiée, l'alerte d'Ault n'utilise pas ce centroïde.

## 3. Compte de marqueurs

Attendu (zones uniques actives résolues) : **39**. Affiché dans `site/index.html` : « **39** zones en alerte active ». **Conforme.**
Le 25/11, 39 marqueurs étaient déjà attendus. Ault ajoute 1 marqueur, et les autres mouvements du registre depuis cette date (clôtures et ajouts) le compensent.

## 4. Recommandations laissées (non appliquées)

- Nouvelle, facultative et cosmétique : le libellé de FR-EST, « Grand Est & Jura (Vosges) », ne nomme pas les Hauts-de-France, alors que la zone couvre 59, 62, 80, 02 et 60 selon `zones-sources.md`. Cela n'a aucun effet sur le marqueur d'Ault, qui a son propre libellé. À reprendre seulement si l'on modifie un jour cette entrée existante. Je ne l'ai pas fait, car la ligne sort de mon périmètre.
- Je reconduis sans réexamen les recommandations précédentes (verdicts des 23/11 et 25/11) : Tenerife, Latium, Côte d'Émeraude (alias Dinard et Saint-Briac), Valais (alias Randa et Orsières), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE (centroïde situé dans les terres), rangement de la ligne Roncesvalles, et renommage facultatif de `Loire-Atlantique-Briere` en `FR-BRE-Briere`.
