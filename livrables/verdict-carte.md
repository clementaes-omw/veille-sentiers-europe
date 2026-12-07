# Verdict carte · 2026-12-07

Agent : Vérificateur Carte, contrôle hebdomadaire du lundi, centré sur la zone ajoutée aujourd'hui. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes. Je n'ai écrit ni l'alerte contrôlée ni la ligne CSV contrôlée.

## Verdict global : CONFORME. 0 alerte perdue, 39 marqueurs attendus, 39 affichés. Le repère de Muskiz est plausible : coordonnée gardée telle quelle.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 167 fiches, **0 alerte perdue**, 0 constat carte. Les 27 constats non bloquants concernent le registre (fraîcheur, validité échue) et sortent de mon périmètre.
- `livrables/audit-qualite.md` (daté du 2026-12-07) : section « 🗺 Cohérence carte / registre » à 0 alerte perdue. Concorde avec mon passage.
- `python3 site/build_site.py` : « OK (QA passée) », 78 alertes actives, **aucun `⚠ carte`** sur stderr.
- Recalcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`) : 78 actives, 39 zones résolues uniques, 0 zone non mappée.
- Lectures web : 2 sur 4 (1 page Wikipédia en 404, 1 recherche). Fichiers modifiés : ce verdict seulement. Je n'ai touché ni `zones-coords.csv`, ni `build_site.py`, ni les fiches d'alerte. Le build a régénéré `site/index.html`.

## Actions à porter

Aucune action bloquante. Une seule recommandation de rangement, non bloquante (voir §4) : la ligne `ES-NORTE-Bizkaia-Muskiz` a été placée en fin de fichier, dans le bloc « Extension v3 (Scandinavie, Balkans, Grèce, Tatras) », au lieu du bloc « ESPAGNE & PORTUGAL nord (Caminos) », sous `ES-NORTE`. C'est sans effet sur le marqueur.

## 1. Zone contrôlée : `ES-NORTE-Bizkaia-Muskiz`

Alerte : `fermeture|ES-NORTE-Bizkaia-Muskiz|GR123-Camino-Norte-Itsaslur-Pobena-Kobaron|2026-09-21` (active, MOYENNE). Fiche : `livrables/alertes/fermeture--es-norte-bizkaia-muskiz--gr123-camino-norte-itsaslur-pobena-kobaron--2026-09-21.md`.

Ligne ajoutée avant mon passage (ligne 74 de `zones-coords.csv`) :
`ES-NORTE-Bizkaia-Muskiz;Pobeña ↔ Kobaron (Itsaslur, Camino del Norte / GR 123, Muskiz);43.35;-3.14`

- **Résolution** : le code est identique à la zone de l'alerte, donc l'alerte a son propre marqueur. OK.
- **Rattachement** : conforme. D'après `zones-sources.md`, ES-NORTE couvre País Vasco + Cantabria + Asturias et le Camino del Norte. Bizkaia est en País Vasco. Le code suit la convention `XX-…` avec le préfixe ES-NORTE.
- **Plausibilité : PLAUSIBLE, coordonnée non corrigée.** Repères :
  - Pobeña, point de départ de la Vía Verde d'Itsaslur : environ 43.346 ; -3.125 (folleto Vía Verde Itsaslur Pobeña > Kobaron, vu en extrait de recherche le 07/12).
  - Kobaron, à l'ouest, côté Cantabria : environ 43.35 ; -3.15 (repère connu : hameau de Muskiz entre Pobeña et Ontón).
  - Le tronçon fait 2 à 3,5 km selon les sources (Viasverdes, Deia, bizkaia.eus).
  - Le point 43.35 ; -3.14 est à environ 1,3 km à l'ouest-nord-ouest de Pobeña, soit sur le sentier côtier d'Itsaslur, entre ses deux extrémités, dans la commune de Muskiz. À deux décimales près (environ 1 km), on ne peut pas faire mieux.
- **Pourquoi une ligne dédiée plutôt qu'un alias vers ES-NORTE** : je ne recommande pas d'alias. Le centroïde d'ES-NORTE (43.25 ; -4.50, Cantabria intérieure) est à environ 110 km de Muskiz. Avec un alias, ou par simple résolution de préfixe sans cette ligne, la coupure d'Itsaslur se retrouverait au milieu de la Cantabria. La ligne dédiée suit le modèle de `ES-NAV-RIO-ARA-Roncesvalles` et des lignes bretonnes ou picarde.
- **Effet sur le compte** : +1 marqueur. Aucune autre alerte active ne se résout vers `ES-NORTE` : le marqueur parent n'est pas affiché, et il n'y a pas de doublon.

## 2. Zone mère : `ES-NORTE` (43.25 ; -4.50)

Elle ne porte aucune alerte active aujourd'hui, donc je n'ai pas de plausibilité à juger. Pour mémoire : ce centroïde couvre mal une zone qui s'étend sur environ 350 km d'est en ouest (Irun → Asturies). Toute future alerte localisée en Bizkaia, Gipuzkoa ou Asturies méritera elle aussi une ligne dédiée plutôt que le repli sur ce point.

## 3. Compte de marqueurs

Attendu (zones uniques actives résolues) : **39**. Affiché dans `site/index.html` après le build : « **39** zones en alerte active ». **Conforme.**
Le 04/12, il y avait aussi 39 marqueurs. Muskiz ajoute 1 marqueur, et les mouvements du registre depuis cette date le compensent (clôtures ; 76 → 78 actives).

## 4. Recommandations laissées (non appliquées)

- **Nouvelle, rangement** : déplacer la ligne `ES-NORTE-Bizkaia-Muskiz` du bloc « Extension v3 (Scandinavie, Balkans, Grèce, Tatras) » vers le bloc « ESPAGNE & PORTUGAL nord (Caminos) », juste sous `ES-NORTE`. Même remarque pour `ES-NAV-RIO-ARA-Roncesvalles`, déjà signalée : à ranger sous `ES-NAV-RIO-ARA`. Aucun effet sur les marqueurs. Je ne l'ai pas fait, car une entrée existante sort de mon périmètre.
- Je reconduis sans réexamen les recommandations précédentes (verdicts des 23/11, 25/11 et 04/12) : Tenerife, Latium, Côte d'Émeraude (alias Dinard et Saint-Briac), Valais (alias Randa et Orsières), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE (centroïde situé dans les terres), renommage facultatif de `Loire-Atlantique-Briere` en `FR-BRE-Briere`, libellé de FR-EST qui ne nomme pas les Hauts-de-France.

Sources web consultées : [bizkaia.eus, GR 123 étape 15 (bandeau de coupure)](https://www.bizkaia.eus/es/gr123/etapa/-/asset_publisher/ANte0czxRqC8/content/etapa-15-portugalete-muskiz/880303) ; [Viasverdes, folleto Vía Verde Montes de Hierro / Itsaslur](https://viasverdes.com/pdf/folletos/folleto_VVMontesdeHierro.pdf) ; [Deia, 15/06/2024](https://www.deia.eus/bizkaia/2024/06/15/senda-itsaslur-muskiz-reabrira-publico-8362349.html) (titres et extraits de recherche uniquement).
