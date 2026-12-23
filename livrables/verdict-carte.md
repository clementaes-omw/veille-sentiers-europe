# Verdict carte · 2026-12-23

Agent : Vérificateur Carte. Passage hors lundi, motivé par l'ajout de la zone `UK-Cumbria` dans `referentiel/zones-coords.csv` (run de veille du 23/12) et par deux alertes suisses créées le 22/12. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes. Je n'ai écrit aucune des alertes contrôlées, ni la ligne `UK-Cumbria`.

## Verdict global : CONFORME. 0 alerte perdue, 0 centroïde faux, 41 marqueurs attendus, 41 affichés.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 175 fiches, **0 alerte perdue**, 0 constat registre, 0 bloquant. Même résultat dans `livrables/audit-qualite.md` du 23/12.
- `site/build_site.py` **non relancé** (un autre agent le lance). Contrôle fait sur `site/index.html` du 23/12 à 09:53.
- Recalcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`, filtre d'activité du build) : **83 alertes actives, 41 zones résolues uniques, 0 zone non mappée**. Les données de carte publiées dans `index.html` sont identiques à ce recalcul (codes, coordonnées, alertes de chaque marqueur).
- Changements depuis le 21/12 : **+3 alertes actives** (Uri-Schachental, Lauterbrunnen, St Bees), **+1 marqueur** (`UK-Cumbria`). Aucune clôture, aucune clé existante modifiée.
- Fichier modifié par moi : ce verdict uniquement.

## Actions à porter

Aucune action bloquante. Une recommandation nouvelle (4.a, Oberland bernois), une close (ex-4.d), les autres reconduites.

## 1. Zones perdues (mission 1)

Aucune alerte perdue, donc aucune ligne ajoutée au CSV.

## 2. Ajouts contrôlés en priorité

| Alerte | Marqueur | Verdict |
|---|---|---|
| `fermeture\|UK-Cumbria-St-Bees\|Coast-to-Coast-England-Coast-Path-South-Head-Fleswick-Bay-eboulement\|2025-12` | UK-Cumbria (54,50 ; -3,62) | **Plausible, précis.** Les repères de la fiche, convertis de la grille britannique, donnent St Bees (NX 959118) ~54,491 ; -3,609 et Fleswick Bay (NX 942136) ~54,507 ; -3,636. Le point tombe entre les deux, à 1,3 et 1,2 km. Format et bloc du CSV corrects. |
| `fermeture\|CH-EST-Uri-Schachental\|Via-Alpina-Stiglisbrucke-centrale-Schachen-tempete\|2026-12-21` | CH-EST (46,60 ; 8,90), par préfixe | **Acceptable.** Tronçon à Bürglen (46,877 ; 8,665), à ~35 km du point. Uri n'est nommé ni dans le libellé du marqueur (« Oberland, Grisons & Tessin ») ni dans `zones-sources.md`. |
| `fermeture\|CH-EST-Lauterbrunnen\|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale\|2026-12-08` | CH-EST (46,60 ; 8,90), par préfixe | **Limite.** Bonne zone, mais Lauterbrunnen (46,598 ; 7,903) est à ~76 km, et le point est dans les Grisons. Voir 4.a. |

À savoir pour UK-Cumbria : le point est celui de St Bees, pas le centre du comté. Une future alerte `UK-Cumbria-…` dans le Lake District s'y rattacherait par préfixe, sur la côte. À traiter si le cas se présente.

## 3. Plausibilité des 40 autres centroïdes actifs (mission 2)

Coordonnées inchangées depuis le 21/12. Rattachements relus : aucune inversion, aucun signe oublié, aucun point hors du pays ou de la région de ses alertes. Hors CH-EST, les distances sont reprises des verdicts précédents.

| Zones | Verdict |
|---|---|
| CH-Valais-Arolla, CH-Valais-Gondo, VS-Orsieres-ValFerret, Cotes-Armor-Lancieux, Loire-Atlantique-Briere, FR-EST-Somme-Ault, FR-IDF-CVL-Montlouis, FR-MC-Sancy, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Wales-Pembrokeshire, PL-SK-TATRAS, FR-974 | Plausibles. Inchangés. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-NOR, FR-SO, FR-EST, FR-IDF-CVL, CH-VALAIS-VAUD, IT-CENTRE | Plausibles à l'échelle de la zone. Approximations reconduites (Lot / GR65 à ~80 km d'Agen, Vosges du Nord à ~125 km, Aspe à ~95 km, Latium à ~180 km). |
| CH-EST (46,60 ; 8,90) | 4 alertes, dont 3 dans l'Oberland bernois, à 76 km (Lauterbrunnen), 93 km (Reichenbach / Frutigen) et 94 km (Kandersteg). Dans la zone, mais **mal centré** pour la majorité de ses alertes : 4.a. |
| FR-BRE (48,20 ; -3,20) | 10 alertes, rattachements corrects. Centroïde dans les terres, reconduit. |
| FR-ALPES-N (45,50 ; 6,50) | 1 alerte (Chartreuse), à ~55 km. Reconduit. |
| ES-CANARIAS (28,35 ; -16,20) | 1 alerte (Teide), à ~45 km. Point **en mer** : 4.d. |
| UK-Devon (50,60 ; -3,30) | 2 alertes, point entre les deux, à ~3 km au large. Acceptable. |
| ES-CENTRO, ES-AND, AT, IT-NO, SCAND-SE | Limites mais dans leur zone. Inchangés. |
| IT-DOLOMITES (46,40 ; 11,80) | 7 alertes. Montasio à ~125 km : limite, reconduit. |

**Centroïdes faux : 0.**

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` reste ACTIVE (arrêté annoncé « jusqu'au 26/07 ») et porte seule le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## Compte de marqueurs (mission 3)

Attendu : **41**. Affiché dans `site/index.html` : « **41** zones en alerte active ». **Conforme.** Écart avec le 21/12 (40) : +1 = UK-Cumbria. Les deux alertes suisses rejoignent le marqueur CH-EST, déjà présent.

## 4. Recommandations laissées (non appliquées)

- **4.a (nouvelle, CSV + `build_site.py`)** : créer un marqueur pour l'Oberland bernois. Ligne CSV : `CH-EST-Oberland;Oberland bernois (Via Alpina, Lauterbrunnen, Kandersteg);46.55;7.80` (repère : entre Lauterbrunnen et Kandersteg, à 8-12 km des trois alertes). Alias : `"CH-EST-Lauterbrunnen"`, `"CH-EST-Kandersteg"` et `"CH-EST-Frutigen"` → `"CH-EST-Oberland"`. Effet : +1 marqueur ; CH-EST ne garde que l'alerte d'Uri. Ligne non ajoutée : aucune alerte n'est perdue, et elle serait sans effet sans les alias.
- **4.b (reconduite, ex-4.a, alias)** : `"CH-Europaweg-Randa-Zermatt": "CH-Valais-Randa"` au lieu de `CH-VALAIS-VAUD` (à ~37 km de Randa). Effet : +1 marqueur. Même logique pour `"TMB-CH-Orsieres": "VS-Orsieres-ValFerret"` (sans marqueur supplémentaire). CH-VALAIS-VAUD garderait 2 alertes. Avec 4.a et 4.b, le compte passerait à 43.
- **4.c (reconduite, ex-4.b, rangement CSV)** : déplacer `ES-NAV-RIO-ARA-Roncesvalles` dans le bloc Espagne nord ; sans effet sur la carte. Le volet `UK-Wales-Pembrokeshire` est clos : la ligne suit bien `UK-Cornwall`.
- **4.d (reconduite, ex-4.c, centroïde ES-CANARIAS)** : point en mer. Proposer 28,27 ; -16,60 (Teide / centre de Tenerife) tant que la zone n'est portée que par Tenerife.
- **Close (ex-4.d)** : la ligne UK-IE de `zones-sources.md` couvre bien le pays de Galles ; c'était déjà le cas le 21/12, la recommandation était périmée.
- Reconduites sans réexamen : Latium, Côte d'Émeraude (alias Dinard et Saint-Briac vers FR-BRE plutôt que Lancieux), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE dans les terres, renommage facultatif de `Loire-Atlantique-Briere`, libellé de FR-EST (la Somme est en Hauts-de-France), Montasio sous IT-DOLOMITES.
