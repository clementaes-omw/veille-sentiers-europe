# Verdict carte · 2027-01-01

Agent : Vérificateur Carte. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes et je n'ai écrit aucune de celles contrôlées, ni les lignes du référentiel.

## Verdict global : CONFORME. 0 alerte perdue, 0 centroïde faux, 64 marqueurs attendus, 64 affichés.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 204 fiches, **0 alerte perdue**, 0 bloquant. Même résultat pour la carte dans `livrables/audit-qualite.md` du 01/01.
- Recalcul avec les fonctions du build : **110 alertes actives, 64 zones résolues uniques, 0 zone non mappée**.
- Build relancé vers un dossier temporaire, sans toucher à `_site/` : « OK (QA passée) ». La page carte obtenue est identique à `_site/carte/index.html`.
- Depuis le 31/12 (102 actives, 55 marqueurs) : +9 alertes, 1 clôture (Via Francigena à Saint-Maurice), +9 marqueurs. Saint-Maurice partageait le marqueur CH-VALAIS-VAUD, qui reste affiché pour 4 autres alertes.
- Un autre agent corrige des fiches en parallèle : si l'une est clôturée ou change de clé, le compte est à refaire.
- Fichier modifié par moi : ce verdict uniquement.

## Actions à porter

Aucune action bloquante. Une est conseillée : **rattacher la fermeture du Cap Fréhel (incendie de juillet) au nouveau marqueur de Plévenon** (4.a). Elle est affichée à ~84 km du Cap, alors que le bon marqueur existe depuis aujourd'hui.

## 1. Zones perdues (mission 1)

Aucune, donc aucune ligne ajoutée par moi. Parmi les neuf codes créés par l'agent de veille, deux étaient indispensables : sans eux, Plévenon et Binic-Étables-sur-Mer n'avaient pas de marqueur. Les sept autres évitent un marqueur trop lointain, sur FR-BRE, FR-NOR ou FR-IDF-CVL.

**Aucune autre fiche ne bouge.** J'ai comparé la résolution des 204 fiches, actives et clôturées, avec et sans les neuf codes : seules les neuf alertes neuves changent de marqueur.

## 2. Les neuf zones neuves

Distances à vol d'oiseau. Communes et adresses : géocodage de la Géoplateforme et geo.api.gouv.fr, lus le 01/01. Les neuf lignes sont au bon format et dans le bon bloc du CSV.

| Zone | Marqueur | Repère de contrôle | Verdict |
|---|---|---|---|
| FR-BRE-Morbihan | 47,64 ; -3,20 | Tombe dans la commune d'Erdeven, sur le tronçon fermé : Guidel à ~27 km d'un côté, Quiberon à ~18 km de l'autre | **Juste** pour le littoral. L'alerte vise aussi les forêts de tout le département, que le point ne montre pas. |
| FR-BRE-Finistere-Camaret | 48,27 ; -4,60 | Dans Camaret-sur-Mer, à 1,1 km du centre | **Juste.** |
| FR-BRE-Finistere-Concarneau | 47,87 ; -3,92 | Dans Concarneau, boulevard Bougainville | **Juste.** |
| Cotes-Armor-Plevenon | 48,67 ; -2,33 | À 2,5 km du repère de la commune et ~2 km du Cap Fréhel (position du Cap approchée). Aucune adresse proche trouvée par le géocodeur | **Juste.** |
| Cotes-Armor-Binic-Etables-sur-Mer | 48,61 ; -2,83 | Dans la commune, côté Binic, à 1,1 km de son repère | **Juste.** |
| FR-NOR-Manche | 49,30 ; -1,67 | À Saint-Rémy-des-Landes (La Haye), à ~7 km de Portbail. Entre les deux bouts de la côte fermée : Hague à ~52 km, Mont-Saint-Michel à ~75 km (positions approchées) | **Juste** à l'échelle de la côte. |
| FR-NOR-Orne | 48,55 ; 0,07 | Dans la commune du Bouillon, à ~13 km au nord d'Alençon, secteur de la forêt d'Écouves | **Juste** pour les GR®22 et GR®36. Ce n'est pas le centre de l'Orne, dont toutes les forêts sont fermées. Le libellé l'indique. |
| FR-IDF-CVL-Seine-et-Marne | 48,60 ; 2,90 | Centre du département (repère approché 48,61 ; 2,97), à ~5 km. Melun à ~19 km | **Plausible.** Fontainebleau, massif le plus parcouru, est à ~26 km au sud-ouest. |
| FR-IDF-CVL-Yvelines | 48,72 ; 1,88 | Rambouillet à ~9 km, Marly-le-Roi à ~23 km | **Juste**, entre les deux forêts citées. |

**Pas de doublon de marqueur.** Les points neufs restent distincts de leurs voisins : Plévenon et Lancieux à ~15 km, Camaret et Brest à ~14 km, Seine-et-Marne et FR-IDF-CVL à ~40 km. Le second porte encore la fiche incendie de Fontainebleau. Un lecteur qui zoome sur ce massif peut donc voir l'incendie sans voir la fermeture de toutes les forêts. Je laisse ce point sans correction : l'interdiction est courte et départementale.

## Régions (`regions.csv`)

**Les neuf alertes sont sur la bonne page**, vérifié dans le build temporaire. Aucune ligne à ajouter : les codes déclarés les couvrent par préfixe.

| Page | Alertes neuves | Total |
|---|---|---|
| Bretagne et Loire-Atlantique | Morbihan, Camaret, Concarneau (`FR-BRE`) ; Plévenon, Binic (`Cotes-Armor`) | 21 |
| Normandie et côte picarde | Manche, Orne (`FR-NOR`) | 5 |
| Île-de-France et Val de Loire | Seine-et-Marne, Yvelines (`FR-IDF-CVL`) | 4 |

Aucun code n'est déclaré dans deux régions, et aucune fiche n'est sans région. La forêt de Mormal est bien passée de « Vosges et Alsace » à « Normandie et côte picarde », comme conseillé le 31/12.

## 3. Plausibilité des centroïdes actifs (mission 2)

Les 64 zones sont couvertes : 9 contrôlées en section 2, 55 reconduites du 31/12. Ces 55 lignes sont inchangées au CSV et n'ont reçu aucune alerte nouvelle. Seul Augst a été complété.

| Zones | Verdict |
|---|---|
| Les neuf zones neuves | Justes ou plausibles, voir section 2. |
| CH-EST-Augst | La fiche couvre désormais aussi Rheinlehne, juste à l'ouest : 1,1 à 2,0 km du marqueur, d'après les coordonnées de la fiche. **Juste.** |
| CH-VALAIS-VAUD (46,15 ; 7,30) | 4 alertes après la clôture de Saint-Maurice : Gryon ~23 km, Orsières ~26 km, Europaweg ~39 km, Montreux ~43 km. Plausible à l'échelle de la zone ; deux seraient mieux ailleurs (4.f). |
| CH-EST (46,60 ; 8,90) | 5 alertes, de ~25 à ~94 km. Dans la zone, mais **mal centré** (4.c et 4.d). Reconduit. |
| CH-Valais-Arolla, CH-Valais-Simplon, CH-Valais-Gondo, CH-Valais-Vernayaz, CH-Vaud-Venoge, CH-Vaud-Bretonnieres | Justes. Reconduit. |
| VS-Orsieres-ValFerret | Plausible (~10 km). Reconduit. |
| Finistere-Brest, Cotes-Armor-Lannion, Cotes-Armor-Trebeurden, Loire-Atlantique-Batz-sur-Mer, FR-EST-Nord-Mormal | Justes. Reconduit. |
| UK-Cumbria-Flimby, UK-Wales-Anglesey, UK-Wales-Gwynedd, UK-Wales-Cardiff | Justes. Reconduit. |
| Cotes-Armor-Lancieux, Loire-Atlantique-Briere, FR-EST-Somme-Ault, FR-IDF-CVL-Montlouis, FR-MC-Sancy, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Wales-Pembrokeshire, UK-Cumbria, PL-SK-TATRAS, FR-974 | Plausibles. Reconduit. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-NOR, FR-SO, FR-EST, FR-IDF-CVL | Plausibles à l'échelle de la zone. Reconduit (Lot / GR65 à ~80 km, Vosges du Nord à ~125 km, Aspe à ~95 km). |
| FR-BRE | 10 alertes et centroïde dans les terres. Reconduit ; le Cap Fréhel et la rade de Brest ont un marqueur plus proche (4.a et 4.b). |
| IT-CENTRE (43,50 ; 11,20) | 3 alertes, dont 2 au nord de Rome. Dans la zone, mais **mal centré** (4.e). Reconduit. |
| FR-ALPES-N | Chartreuse à ~55 km. Reconduit. |
| ES-CANARIAS (28,35 ; -16,20) | Teide à ~45 km, point **en mer** (4.h). Reconduit. |
| UK-Devon | Point à ~3 km au large, entre ses deux alertes. Acceptable. Reconduit. |
| ES-CENTRO, ES-AND, AT, IT-NO, SCAND-SE, IT-DOLOMITES | Limites mais dans leur zone. Reconduit. |

**Centroïdes faux : 0.**

Reconduit : une future alerte `UK-Cumbria-…` dans le Lake District tomberait sur St Bees, une alerte en Snowdonia codée `UK-Wales-Gwynedd-…` sur la péninsule de Llŷn. Un autre comté gallois serait perdu sans code neuf. De même, une future alerte `FR-NOR-Orne-…` dans le Perche tomberait sur la forêt d'Écouves.

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` reste ACTIVE et porte seule le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## Compte de marqueurs (mission 3)

Attendu : **64**. Affiché dans `_site/carte/index.html` : « **64** zones en alerte active ». **Conforme.**

Le compte va vite baisser : les neuf marqueurs neufs ne portent chacun qu'une alerte de la tempête Éric, comme Brest, Lannion, Trébeurden et Batz-sur-Mer. Chaque clôture retirera un marqueur. C'est le fonctionnement attendu.

## 4. Recommandations laissées (non appliquées)

- **4.a (nouvelle, alias dans `build_site.py`)** : `"GR34-CapFrehel": "Cotes-Armor-Plevenon"` au lieu de `FR-BRE`. Alerte : `incendie|GR34-CapFrehel|fermeture-lande-fort-la-latte|2026-07-15`. Elle serait à ~2 km de son marqueur au lieu de ~84. Le marqueur de Plévenon resterait alors affiché après la tempête. Simulé avec 4.b : 64 marqueurs, 0 alerte perdue.
- **4.b (reconduite, alias)** : `"GR34-rade-de-Brest": "Finistere-Brest"` au lieu de `FR-BRE`. Daoulas serait à ~17 km au lieu de ~82. Libellé à passer de « Brest » à « Brest et rade de Brest ».
- **4.c (reconduite, ex-4.d, CSV seul)** : `CH-EST-Uri;Uri (vallée de la Reuss, Schächental, Schöllenen);46.77;8.67`. Göschenen et Schächental s'y rattacheraient par préfixe, à 11 à 15 km environ au lieu de 25 à 36 km.
- **4.d (reconduite, ex-4.e, CSV + `build_site.py`)** : `CH-EST-Oberland;Oberland bernois (Via Alpina, Lauterbrunnen, Kandersteg);46.55;7.80`. Alias : `"CH-EST-Lauterbrunnen"`, `"CH-EST-Kandersteg"` et `"CH-EST-Frutigen"` → `"CH-EST-Oberland"`. Avec 4.c, le marqueur CH-EST disparaîtrait faute d'alerte.
- **4.e (reconduite, ex-4.f, CSV + `build_site.py`)** : `IT-CENTRE-Veio;Parco di Veio (Via Francigena, Formello, Isola Farnese);42.02;12.40`. Alias : `"VF-Lazio-Prato-La-Corte": "IT-CENTRE-Veio"` au lieu de `IT-CENTRE`.
- **4.f (reconduite, ex-4.g, alias)** : `"CH-Europaweg-Randa-Zermatt": "CH-Valais-Randa"` (~2 km au lieu de 39) et `"TMB-CH-Orsieres": "VS-Orsieres-ValFerret"` (7 km au lieu de 26), au lieu de `CH-VALAIS-VAUD`.
- **4.g (reconduite, ex-4.h, rangement CSV)** : déplacer `ES-NAV-RIO-ARA-Roncesvalles` dans le bloc Espagne nord ; sans effet sur la carte.
- **4.h (reconduite, ex-4.i, centroïde ES-CANARIAS)** : proposer 28,27 ; -16,60 (Teide / centre de Tenerife) tant que seule Tenerife porte la zone.
- **4.i (reconduite, ex-4.j, `zones-sources.md`)** : ajouter Uri et Bâle-Campagne à la couverture de CH-EST.
- **4.j (reste de l'ex-4.a, `regions.csv`)** : la page « Normandie et côte picarde » contient désormais Mormal, dans le Nord. Un nom comme « Normandie et Hauts-de-France » serait plus exact, sans changer le slug.
- Reconduites sans réexamen : Côte d'Émeraude (alias Dinard et Saint-Briac vers FR-BRE plutôt que Lancieux), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE dans les terres, renommage facultatif de `Loire-Atlantique-Briere`, libellé de FR-EST, Montasio sous IT-DOLOMITES.
- Sans objet : l'alias de Saint-Maurice (ex-4.c), alerte clôturée le 01/01.
