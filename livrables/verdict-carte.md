# Verdict carte · 2026-12-30

Agent : Vérificateur Carte. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes et je n'ai écrit aucune de celles contrôlées.

## Verdict global : CONFORME. 0 alerte perdue, 0 centroïde faux, 49 marqueurs attendus, 49 affichés.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 189 fiches, **0 alerte perdue**, 0 bloquant. Même résultat dans `livrables/audit-qualite.md` du 30/12.
- Recalcul avec les fonctions du build : **96 alertes actives, 49 zones résolues uniques, 0 zone non mappée**.
- Build relancé vers un dossier temporaire, sans toucher à `_site/` : « OK (QA passée) ». La page carte obtenue est identique à `_site/carte/index.html`.
- Depuis le 29/12 (90 actives, 43 marqueurs) : +6 alertes, 0 clôture, +6 marqueurs. Dans `zones-coords.csv`, seules les six lignes neuves changent.
- Un autre agent corrige des fiches en parallèle : si l'une est clôturée ou change de clé, le compte est à refaire. Exemple : clôturer Amroth ferait passer la carte à 48.
- Fichier modifié par moi : ce verdict uniquement.

## Actions à porter

Aucune action bloquante. Une recommandation nouvelle (4.a, Saint-Maurice) ; les autres sont reconduites.

## 1. Zones perdues (mission 1)

Aucune, donc aucune ligne ajoutée. Sur les six codes créés par l'agent de veille, cinq étaient indispensables : sans eux, les trois zones galloises, Bretonnières et Vernayaz ne se rattachent à aucun préfixe ni alias. Le sixième, `UK-Cumbria-Flimby`, évite un marqueur mal placé : Flimby serait tombé par préfixe sur St Bees, à ~23 km.

## 2. Les six zones neuves

Distances à vol d'oiseau entre le marqueur et le terrain. Toutes les lignes sont au bon format et dans le bon bloc du CSV.

| Zone | Marqueur | Repère de contrôle | Distance | Verdict |
|---|---|---|---|---|
| UK-Cumbria-Flimby | 54,69 ; -3,52 | Deux extrémités de la fermeture (points de grille 302422 534534 et 302304 534313, convertis en WGS84) | 0,5 et 0,8 km | **Juste.** |
| UK-Wales-Anglesey | 53,36 ; -4,56 | Deux extrémités de la fermeture (SH 295873 et SH 296876, converties en WGS84) | 0,6 et 0,3 km | **Juste.** |
| UK-Wales-Gwynedd | 52,94 ; -4,56 | Station de sauvetage de Porthdinllaen (OpenStreetMap : 52,947 ; -4,565), extrémité nord du tronçon fermé sur la carte officielle | ~0,8 km | **Juste.** |
| UK-Wales-Cardiff | 51,48 ; -3,13 | Rover Way (OpenStreetMap : 51,483 ; -3,129), que longe le tronçon fermé sur la carte du Cardiff Council | ~0,3 km | **Juste.** |
| CH-Vaud-Bretonnieres | 46,72 ; 6,49 | Tracé fermé du flux suisse du 30/12, id 2603034 | 0,4 à 0,6 km | **Juste.** |
| CH-Valais-Vernayaz | 46,14 ; 7,03 | Tracé fermé du flux suisse du 30/12, id 2603239 | 0,3 à 0,8 km | **Juste.** |

À savoir : `UK-Wales-Gwynedd` captera par préfixe toute future alerte `UK-Wales-Gwynedd-…`, Snowdonia comprise, sur la péninsule de Llŷn. À l'inverse, il n'existe pas de repli `UK-Wales` : une alerte dans un autre comté gallois (Ceredigion, par exemple) serait perdue sans code neuf. L'audit la signalerait en bloquant.

## 3. Plausibilité des centroïdes actifs (mission 2)

Les 49 zones sont couvertes. Les 9 marqueurs suisses (19 alertes) ont été recalculés aujourd'hui sur les géométries du flux ; les 4 marqueurs britanniques neufs sont vus en section 2. Les 36 autres ont des coordonnées inchangées et aucune alerte nouvelle : verdicts du 29/12 reconduits, sans réexamen.

| Zones | Verdict |
|---|---|
| Les six zones neuves | Justes, voir section 2. |
| CH-Valais-Arolla | 3 alertes, toutes à moins de 5 km. Juste. |
| CH-Valais-Simplon, CH-Valais-Gondo | 1 alerte chacun, à 0,1 à 1,4 km et 0,9 à 4 km. Justes. |
| CH-Vaud-Venoge | 1 alerte, trois tronçons à 3,4 à 6,9 km. Juste. |
| VS-Orsieres-ValFerret | 1 alerte (Saleinaz), ~10 km. Plausible. |
| CH-VALAIS-VAUD (46,15 ; 7,30) | 5 alertes : Gryon ~23 km, Saint-Maurice ~24 km, Orsières ~26 km, Europaweg ~39 km, Montreux ~43 km. Plausible à l'échelle de la zone ; trois seraient mieux ailleurs (4.a et 4.e). |
| CH-EST (46,60 ; 8,90) | 5 alertes : Göschenen ~25 km, Schächental ~36 km, Lauterbrunnen ~76 km, Frutigen ~93 km, Kandersteg ~94 km. Dans la zone, mais **mal centré** (4.b et 4.c). |
| Cotes-Armor-Lancieux, Loire-Atlantique-Briere, FR-EST-Somme-Ault, FR-IDF-CVL-Montlouis, FR-MC-Sancy, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Wales-Pembrokeshire, UK-Cumbria, PL-SK-TATRAS, FR-974 | Plausibles. Reconduit. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-NOR, FR-SO, FR-EST, FR-IDF-CVL | Plausibles à l'échelle de la zone. Approximations reconduites (Lot / GR65 à ~80 km, Vosges du Nord à ~125 km, Aspe à ~95 km). |
| IT-CENTRE (43,50 ; 11,20) | 3 alertes, dont 2 au nord de Rome (~190 km pour Isola Farnese). Dans la zone, mais **mal centré** (4.d). |
| FR-BRE, FR-ALPES-N | Reconduits : 10 alertes et centroïde dans les terres ; Chartreuse à ~55 km. |
| ES-CANARIAS (28,35 ; -16,20) | 1 alerte (Teide), à ~45 km. Point **en mer** (4.g). |
| UK-Devon | 2 alertes, point entre les deux, à ~3 km au large. Acceptable. |
| ES-CENTRO, ES-AND, AT, IT-NO, SCAND-SE, IT-DOLOMITES | Limites mais dans leur zone (Montasio à ~125 km d'IT-DOLOMITES). Reconduit. |

**Centroïdes faux : 0.**

Reconduit pour UK-Cumbria : le point est celui de St Bees. Une future alerte `UK-Cumbria-…` dans le Lake District s'y rattacherait par préfixe, sur la côte.

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` reste ACTIVE et porte seule le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## Compte de marqueurs (mission 3)

Attendu : **49**. Affiché dans `_site/carte/index.html` : « **49** zones en alerte active ». **Conforme.** Les six marqueurs de plus sont les six zones neuves.

## 4. Recommandations laissées (non appliquées)

- **4.a (nouvelle, alias dans `build_site.py`)** : `"CH-VALAIS-VAUD-Saint-Maurice": "CH-Valais-Vernayaz"`. L'alerte serait à 7 à 9 km de son marqueur au lieu de ~24. Simulé en mémoire : 49 marqueurs, 0 alerte perdue.
- **4.b (reconduite, ex-4.a, CSV seul)** : marqueur pour Uri. Ligne : `CH-EST-Uri;Uri (vallée de la Reuss, Schächental, Schöllenen);46.77;8.67` (repère : vallée de la Reuss à hauteur d'Amsteg, position approchée). Göschenen et Schächental s'y rattacheraient par préfixe, à environ 11 à 15 km au lieu de 25 à 36 km.
- **4.c (reconduite, ex-4.b, CSV + `build_site.py`)** : marqueur pour l'Oberland bernois. Ligne : `CH-EST-Oberland;Oberland bernois (Via Alpina, Lauterbrunnen, Kandersteg);46.55;7.80`. Alias : `"CH-EST-Lauterbrunnen"`, `"CH-EST-Kandersteg"` et `"CH-EST-Frutigen"` → `"CH-EST-Oberland"`. Avec 4.b, CH-EST n'aurait plus d'alerte et son marqueur disparaîtrait.
- **4.d (reconduite, ex-4.c, CSV + `build_site.py`)** : marqueur pour la Via Francigena au nord de Rome. Ligne : `IT-CENTRE-Veio;Parco di Veio (Via Francigena, Formello, Isola Farnese);42.02;12.40`. Alias : `"VF-Lazio-Prato-La-Corte": "IT-CENTRE-Veio"` au lieu de `IT-CENTRE`.
- **4.e (reconduite, ex-4.d, alias)** : `"CH-Europaweg-Randa-Zermatt": "CH-Valais-Randa"` (à ~2 km du tracé au lieu de 39) et `"TMB-CH-Orsieres": "VS-Orsieres-ValFerret"` (7 km au lieu de 26), tous deux au lieu de `CH-VALAIS-VAUD`.
- **4.f (reconduite, ex-4.e, rangement CSV)** : déplacer `ES-NAV-RIO-ARA-Roncesvalles` dans le bloc Espagne nord ; sans effet sur la carte.
- **4.g (reconduite, ex-4.f, centroïde ES-CANARIAS)** : proposer 28,27 ; -16,60 (Teide / centre de Tenerife) tant que la zone n'est portée que par Tenerife.
- **4.h (reconduite, ex-4.g, `zones-sources.md`)** : ajouter Uri à la couverture de CH-EST, qui ne cite que l'Oberland bernois, les Grisons et le Tessin.
- Reconduites sans réexamen : Côte d'Émeraude (alias Dinard et Saint-Briac vers FR-BRE plutôt que Lancieux), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE dans les terres, renommage facultatif de `Loire-Atlantique-Briere`, libellé de FR-EST (la Somme est en Hauts-de-France), Montasio sous IT-DOLOMITES.
