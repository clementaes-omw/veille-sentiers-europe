# Verdict carte · 2026-12-28

Agent : Vérificateur Carte. Passage hebdomadaire du lundi. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes et je n'ai écrit aucune de celles contrôlées.

## Verdict global : CONFORME. 0 alerte perdue, 0 centroïde faux, 41 marqueurs attendus, 41 affichés.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 179 fiches, **0 alerte perdue**, 0 constat registre, 0 bloquant. Même résultat dans `livrables/audit-qualite.md` du 28/12.
- `site/build_site.py` **non relancé** (un autre agent le lance). Contrôle fait sur `site/index.html` du 28/12 à 09:52.
- Recalcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`, filtre d'activité du build) : **86 alertes actives, 41 zones résolues uniques, 0 zone non mappée**. Les données de carte publiées dans `index.html` sont identiques à ce recalcul (codes, coordonnées, alertes de chaque marqueur).
- Changements depuis le 23/12 (83 actives) : **+4 créations, -1 clôture**, aucun marqueur ajouté ni retiré. `zones-coords.csv`, `zones-sources.md` et `build_site.py` sont inchangés.
- Fichier modifié par moi : ce verdict uniquement.

## Actions à porter

Aucune action bloquante. Une recommandation nouvelle (4.a, Latium), les autres reconduites.

## 1. Zones perdues (mission 1)

Aucune alerte perdue, donc aucune ligne ajoutée au CSV.

## 2. Créations et clôture contrôlées en priorité

Distances à vol d'oiseau, calculées depuis le repère indiqué. Pour Gryon, les coordonnées viennent de la fiche ; pour les autres, ce sont des positions approchées de communes.

| Alerte | Marqueur | Verdict |
|---|---|---|
| `fermeture\|FR-PYR-O-Viella\|sentiers-foret-Ayre-mouvements-de-terrain-ancien-trace-GR10\|2026-03-11` | FR-PYR-O (42,85 ; 0,55), par préfixe | **Plausible à l'échelle de la zone.** Viella (Hautes-Pyrénées, près de Luz-Saint-Sauveur, ~42,88 ; 0,03) est à ~43 km. Il s'agit bien du village français, pas de Vielha (Val d'Aran). |
| `fermeture\|IT-Centre-Veio\|via-francigena-campetti-mola-isola-farnese\|2026-02-13` | IT-CENTRE (43,50 ; 11,20), par préfixe | **Limite.** Bonne zone (le Latium y est nommé), mais Isola Farnese (~42,02 ; 12,40), aux portes de Rome, est à ~190 km du point, situé en Toscane. Voir 4.a. |
| `fermeture\|CH-VALAIS-VAUD-Gryon\|Tour-des-Alpes-vaudoises-sentier-de-Sorepont-glissement\|2026-12-23` | CH-VALAIS-VAUD (46,15 ; 7,30), par préfixe | **Plausible.** Le tronçon fermé (46,284 ; 7,070) est à ~23 km. |
| `infrastructure\|FR-34-11-Haut-Languedoc\|GRP-Haut-Languedoc-et-Vignobles-balisage-retire\|2026-12-23` | FR-34-11 (43,35 ; 2,90), par préfixe | **Plausible.** Saint-Pons-de-Thomières à ~19 km, Olargues à ~23 km, Bédarieux à ~36 km, Lunas à ~46 km. |
| `risque-feu\|HautesPyrenees-65\|interdiction-feu-massifs-forestiers\|2026-07-27` | Clôturée le 28/12 | **Conforme.** L'alerte n'est plus dans les données de carte. FR-PYR-O reste affiché à juste titre : 5 alertes actives, dont Viella. |

## 3. Plausibilité des centroïdes actifs (mission 2)

Les 41 zones sont couvertes. Coordonnées inchangées depuis le 23/12 ; rattachements des 86 alertes relus : aucune inversion, aucun signe oublié, aucun point hors du pays ou de la région de ses alertes. Hors section 2, les distances sont reprises des verdicts précédents.

| Zones | Verdict |
|---|---|
| CH-Valais-Arolla, CH-Valais-Gondo, VS-Orsieres-ValFerret, Cotes-Armor-Lancieux, Loire-Atlantique-Briere, FR-EST-Somme-Ault, FR-IDF-CVL-Montlouis, FR-MC-Sancy, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Wales-Pembrokeshire, UK-Cumbria, PL-SK-TATRAS, FR-974 | Plausibles. Inchangés. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-NOR, FR-SO, FR-EST, FR-IDF-CVL, CH-VALAIS-VAUD | Plausibles à l'échelle de la zone. Approximations reconduites (Lot / GR65 à ~80 km d'Agen, Vosges du Nord à ~125 km, Aspe à ~95 km). |
| IT-CENTRE (43,50 ; 11,20) | 3 alertes : 2 au nord de Rome, à ~190 km pour Isola Farnese, et Carrara à ~110 km. Dans la zone, mais **mal centré** pour ses alertes : 4.a. |
| CH-EST (46,60 ; 8,90) | 4 alertes, dont 3 dans l'Oberland bernois (76 à 94 km). Dans la zone, mais **mal centré** : 4.b. |
| FR-BRE (48,20 ; -3,20) | 10 alertes, rattachements corrects. Centroïde dans les terres, reconduit. |
| FR-ALPES-N (45,50 ; 6,50) | 1 alerte (Chartreuse), à ~55 km. Reconduit. |
| ES-CANARIAS (28,35 ; -16,20) | 1 alerte (Teide), à ~45 km. Point **en mer** : 4.e. |
| UK-Devon (50,60 ; -3,30) | 2 alertes, point entre les deux, à ~3 km au large. Acceptable. |
| ES-CENTRO, ES-AND, AT, IT-NO, SCAND-SE | Limites mais dans leur zone. Inchangés. |
| IT-DOLOMITES (46,40 ; 11,80) | 7 alertes. Montasio à ~125 km : limite, reconduit. |

**Centroïdes faux : 0.**

À savoir pour UK-Cumbria (reconduit) : le point est celui de St Bees. Une future alerte `UK-Cumbria-…` dans le Lake District s'y rattacherait par préfixe, sur la côte.

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` reste ACTIVE (arrêté annoncé « jusqu'au 26/07 ») et porte seule le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## Compte de marqueurs (mission 3)

Attendu : **41**. Affiché dans `site/index.html` : « **41** zones en alerte active ». **Conforme.** Même compte que le 23/12 : les quatre créations rejoignent des marqueurs déjà présents, et la clôture n'en vide aucun.

## 4. Recommandations laissées (non appliquées)

Effets de 4.a, 4.b et 4.c vérifiés par simulation en mémoire : +1 marqueur chacune, 44 marqueurs si les trois sont appliquées.

- **4.a (nouvelle, CSV + `build_site.py`)** : créer un marqueur pour la Via Francigena au nord de Rome. Ligne CSV : `IT-CENTRE-Veio;Parco di Veio (Via Francigena, Formello, Isola Farnese);42.02;12.40` (repère : Isola Farnese). L'alerte de Campetti s'y rattacherait par son code ; l'autre demande l'alias `"VF-Lazio-Prato-La-Corte": "IT-CENTRE-Veio"` au lieu de `IT-CENTRE`. IT-CENTRE ne garderait que Carrara. Remplace la recommandation « Latium » reconduite jusqu'ici sans détail. Ligne non ajoutée : aucune alerte n'est perdue.
- **4.b (reconduite, ex-4.a, CSV + `build_site.py`)** : marqueur pour l'Oberland bernois. Ligne CSV : `CH-EST-Oberland;Oberland bernois (Via Alpina, Lauterbrunnen, Kandersteg);46.55;7.80`. Alias : `"CH-EST-Lauterbrunnen"`, `"CH-EST-Kandersteg"` et `"CH-EST-Frutigen"` → `"CH-EST-Oberland"`. CH-EST ne garderait que l'alerte d'Uri.
- **4.c (reconduite, ex-4.b, alias)** : `"CH-Europaweg-Randa-Zermatt": "CH-Valais-Randa"` au lieu de `CH-VALAIS-VAUD` (à ~37 km de Randa), et `"TMB-CH-Orsieres": "VS-Orsieres-ValFerret"` (sans marqueur supplémentaire). CH-VALAIS-VAUD garderait 3 alertes, avec Gryon.
- **4.d (reconduite, ex-4.c, rangement CSV)** : déplacer `ES-NAV-RIO-ARA-Roncesvalles` dans le bloc Espagne nord ; sans effet sur la carte.
- **4.e (reconduite, ex-4.d, centroïde ES-CANARIAS)** : point en mer. Proposer 28,27 ; -16,60 (Teide / centre de Tenerife) tant que la zone n'est portée que par Tenerife.
- Reconduites sans réexamen : Côte d'Émeraude (alias Dinard et Saint-Briac vers FR-BRE plutôt que Lancieux), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE dans les terres, renommage facultatif de `Loire-Atlantique-Briere`, libellé de FR-EST (la Somme est en Hauts-de-France), Montasio sous IT-DOLOMITES.
