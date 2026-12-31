# Verdict carte · 2026-12-31

Agent : Vérificateur Carte. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes et je n'ai écrit aucune de celles contrôlées.

## Verdict global : CONFORME. 0 alerte perdue, 0 centroïde faux, 55 marqueurs attendus, 55 affichés.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 195 fiches, **0 alerte perdue**, 0 bloquant. Même résultat pour la carte dans `livrables/audit-qualite.md` du 31/12.
- Recalcul avec les fonctions du build : **102 alertes actives, 55 zones résolues uniques, 0 zone non mappée**.
- Build relancé vers un dossier temporaire, sans toucher à `_site/` : « OK (QA passée) ». La page carte obtenue est identique à `_site/carte/index.html`.
- Depuis le 30/12 (96 actives, 49 marqueurs) : +6 alertes, 0 clôture, +6 marqueurs. Dans `zones-coords.csv`, seules les cinq lignes neuves changent ; le sixième marqueur est celui de Trébeurden, déjà au référentiel.
- Un autre agent corrige des fiches en parallèle : si l'une est clôturée ou change de clé, le compte est à refaire.
- Fichier modifié par moi : ce verdict uniquement.

## Actions à porter

Aucune action bloquante pour la carte. Une correction est conseillée hors carte : **la forêt de Mormal (Nord) est rangée sur la page « Vosges et Alsace »** (4.a).

## 1. Zones perdues (mission 1)

Aucune, donc aucune ligne ajoutée. Sur les cinq codes créés par l'agent de veille, trois étaient indispensables : sans eux, Brest, Lannion et Batz-sur-Mer ne se rattachent à aucun préfixe ni alias. Les deux autres évitent un marqueur mal placé : Mormal serait tombé par préfixe sur FR-EST, à ~320 km, et Augst sur CH-EST, à ~138 km. Aucune autre fiche ne change de marqueur à cause de ces ajouts.

## 2. Les cinq zones neuves et Trébeurden

Distances à vol d'oiseau entre le marqueur et le repère. Les cinq lignes sont au bon format et dans le bon bloc du CSV.

| Zone | Marqueur | Repère de contrôle | Distance | Verdict |
|---|---|---|---|---|
| Finistere-Brest | 48,38 ; -4,50 | Centre de Brest (OpenStreetMap : 48,391 ; -4,485). Le point tombe à terre, quartier de Recouvrance | 1,7 km | **Juste.** La ville ne donne pas les limites du tronçon fermé. |
| Cotes-Armor-Lannion | 48,74 ; -3,50 | Chemin de halage (OpenStreetMap), section de Loguivy puis section proche du centre | 0,3 et 2,1 km | **Juste.** |
| Loire-Atlantique-Batz-sur-Mer | 47,28 ; -2,48 | Bourg (47,277 ; -2,479) et plage Saint-Michel (47,273 ; -2,482), OpenStreetMap | 0,3 et 0,7 km | **Juste.** Baie du Grand Mathieu non trouvée dans OpenStreetMap. |
| FR-EST-Nord-Mormal | 50,21 ; 3,74 | Locquignol (50,199 ; 3,717), commune au cœur de la forêt. Le point tombe dans cette commune, sur la route d'Hargnies à Hecq | 2,1 km | **Juste.** Distance au GR®122 non mesurée (service de tracés injoignable). |
| CH-EST-Augst | 47,53 ; 7,70 | Tracé fermé du flux suisse du 31/12, id 2607915 | 0,3 à 1,1 km | **Juste.** |
| Cotes-Armor-Trebeurden (existante) | 48,77 ; -3,58 | Centre de Trébeurden (OpenStreetMap : 48,769 ; -3,563) | 1,3 km | **Juste.** |

**Trébeurden : marqueur existant bien réutilisé.** La nouvelle alerte porte exactement le code `Cotes-Armor-Trebeurden`, sans doublon au CSV. Le marqueur ne montre que cette alerte : l'autre fiche de la commune (Pors Mabo, Goas Lagorn) est clôturée. Il est à 6,7 km de celui de Lannion, les deux restent distincts en zoomant.

## Ligne « bretagne » de `regions.csv`

**Correcte.** Les deux codes ajoutés, `Loire-Atlantique-Batz-sur-Mer` et `Finistere-Brest`, étaient nécessaires : sans eux, ces deux alertes n'avaient pas de région. Lannion et Trébeurden sont couverts par `Cotes-Armor`. Les quatre alertes du jour apparaissent sur la page Bretagne (16 alertes). Aucun code n'est déclaré dans deux régions, et aucune fiche n'est sans région.

## 3. Plausibilité des centroïdes actifs (mission 2)

Les 55 zones sont couvertes. Les marqueurs suisses (10 zones, 20 alertes) ont été recalculés aujourd'hui sur les géométries du flux du 31/12, sauf l'alerte d'Orsières, dont la fiche ne porte pas d'identifiant (distance reconduite). Les zones de la section 2 sont contrôlées ci-dessus. Les 40 autres ont des coordonnées inchangées et aucune alerte nouvelle : verdicts du 30/12 reconduits, sans réexamen.

| Zones | Verdict |
|---|---|
| Les cinq zones neuves et Trébeurden | Justes, voir section 2. |
| CH-Valais-Arolla | 3 alertes, toutes à moins de 5 km. Juste. |
| CH-Valais-Simplon, CH-Valais-Gondo | 1 alerte chacun, à 0,1 à 1,4 km et 0,9 à 4 km. Justes. |
| CH-Vaud-Venoge | 1 alerte, trois tronçons à 3,4 à 6,9 km. Juste. |
| CH-Vaud-Bretonnieres, CH-Valais-Vernayaz | 1 alerte chacun, à moins de 1 km. Justes. |
| VS-Orsieres-ValFerret | 1 alerte (Saleinaz), ~10 km. Plausible. |
| CH-VALAIS-VAUD (46,15 ; 7,30) | 5 alertes : Gryon ~23 km, Saint-Maurice ~24 km, Orsières ~26 km, Europaweg ~39 km, Montreux ~43 km. Plausible à l'échelle de la zone ; trois seraient mieux ailleurs (4.c et 4.g). |
| CH-EST (46,60 ; 8,90) | 5 alertes : Göschenen ~25 km, Schächental ~36 km, Lauterbrunnen ~76 km, Frutigen ~93 km, Kandersteg ~94 km. Dans la zone, mais **mal centré** (4.d et 4.e). |
| UK-Cumbria-Flimby, UK-Wales-Anglesey, UK-Wales-Gwynedd, UK-Wales-Cardiff | Justes. Reconduit. |
| Cotes-Armor-Lancieux, Loire-Atlantique-Briere, FR-EST-Somme-Ault, FR-IDF-CVL-Montlouis, FR-MC-Sancy, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Wales-Pembrokeshire, UK-Cumbria, PL-SK-TATRAS, FR-974 | Plausibles. Reconduit. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-NOR, FR-SO, FR-EST, FR-IDF-CVL | Plausibles à l'échelle de la zone. Approximations reconduites (Lot / GR65 à ~80 km, Vosges du Nord à ~125 km, Aspe à ~95 km). |
| IT-CENTRE (43,50 ; 11,20) | 3 alertes, dont 2 au nord de Rome (~190 km pour Isola Farnese). Dans la zone, mais **mal centré** (4.f). |
| FR-BRE | 10 alertes et centroïde dans les terres. Reconduit ; la rade de Brest a désormais un marqueur plus proche (4.b). |
| FR-ALPES-N | Chartreuse à ~55 km. Reconduit. |
| ES-CANARIAS (28,35 ; -16,20) | 1 alerte (Teide), à ~45 km. Point **en mer** (4.i). |
| UK-Devon | 2 alertes, point entre les deux, à ~3 km au large. Acceptable. |
| ES-CENTRO, ES-AND, AT, IT-NO, SCAND-SE, IT-DOLOMITES | Limites mais dans leur zone (Montasio à ~125 km d'IT-DOLOMITES). Reconduit. |

**Centroïdes faux : 0.**

Reconduit : une future alerte `UK-Cumbria-…` dans le Lake District tomberait sur St Bees, une alerte en Snowdonia codée `UK-Wales-Gwynedd-…` sur la péninsule de Llŷn. Un autre comté gallois serait perdu sans code neuf.

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` reste ACTIVE et porte seule le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## Compte de marqueurs (mission 3)

Attendu : **55**. Affiché dans `_site/carte/index.html` : « **55** zones en alerte active ». **Conforme.** Les six marqueurs de plus sont les cinq zones neuves et Trébeurden.

Le compte devrait vite bouger : Brest, Lannion, Trébeurden et Batz-sur-Mer portent chacun une seule alerte, liée à la tempête Éric. Chaque clôture retirera un marqueur.

## 4. Recommandations laissées (non appliquées)

- **4.a (nouvelle, `regions.csv`)** : `FR-EST-Nord-Mormal` hérite par préfixe de `FR-EST`, donc de la page « Vosges et Alsace », qui compte 3 alertes dont celle du Nord. Ajouter `FR-EST-Nord-Mormal` aux codes de `normandie-picardie`, comme pour Ault. Ajuster aussi son nom et son lieu, par exemple « Normandie et Hauts-de-France » et « en Normandie et dans les Hauts-de-France », sans changer le slug pour garder l'adresse. Rattachement simulé en mémoire : Mormal change de page, Ault et FR-EST ne bougent pas. Sans effet sur la carte.
- **4.b (nouvelle, alias dans `build_site.py`)** : `"GR34-rade-de-Brest": "Finistere-Brest"` au lieu de `FR-BRE`. Daoulas serait à ~17 km de son marqueur au lieu de ~82. Le marqueur de Brest resterait ainsi affiché après la tempête ; son libellé « Brest » deviendrait alors « Brest et rade de Brest ». Simulé avec 4.c : 55 marqueurs, 0 alerte perdue.
- **4.c (reconduite, ex-4.a, alias)** : `"CH-VALAIS-VAUD-Saint-Maurice": "CH-Valais-Vernayaz"` (7 à 9 km au lieu de ~24). L'échéance de l'alerte est au 31/12 : sans objet si elle est clôturée.
- **4.d (reconduite, ex-4.b, CSV seul)** : marqueur pour Uri. Ligne : `CH-EST-Uri;Uri (vallée de la Reuss, Schächental, Schöllenen);46.77;8.67` (repère : vallée de la Reuss à hauteur d'Amsteg, position approchée). Göschenen et Schächental s'y rattacheraient par préfixe, à environ 11 à 15 km au lieu de 25 à 36 km.
- **4.e (reconduite, ex-4.c, CSV + `build_site.py`)** : marqueur pour l'Oberland bernois. Ligne : `CH-EST-Oberland;Oberland bernois (Via Alpina, Lauterbrunnen, Kandersteg);46.55;7.80`. Alias : `"CH-EST-Lauterbrunnen"`, `"CH-EST-Kandersteg"` et `"CH-EST-Frutigen"` → `"CH-EST-Oberland"`. Avec 4.d, CH-EST n'aurait plus d'alerte et son marqueur disparaîtrait.
- **4.f (reconduite, ex-4.d, CSV + `build_site.py`)** : marqueur pour la Via Francigena au nord de Rome. Ligne : `IT-CENTRE-Veio;Parco di Veio (Via Francigena, Formello, Isola Farnese);42.02;12.40`. Alias : `"VF-Lazio-Prato-La-Corte": "IT-CENTRE-Veio"` au lieu de `IT-CENTRE`.
- **4.g (reconduite, ex-4.e, alias)** : `"CH-Europaweg-Randa-Zermatt": "CH-Valais-Randa"` (à ~2 km du tracé au lieu de 39) et `"TMB-CH-Orsieres": "VS-Orsieres-ValFerret"` (7 km au lieu de 26), tous deux au lieu de `CH-VALAIS-VAUD`.
- **4.h (reconduite, ex-4.f, rangement CSV)** : déplacer `ES-NAV-RIO-ARA-Roncesvalles` dans le bloc Espagne nord ; sans effet sur la carte.
- **4.i (reconduite, ex-4.g, centroïde ES-CANARIAS)** : proposer 28,27 ; -16,60 (Teide / centre de Tenerife) tant que la zone n'est portée que par Tenerife.
- **4.j (reconduite et complétée, ex-4.h, `zones-sources.md`)** : ajouter Uri et Bâle-Campagne à la couverture de CH-EST, qui ne cite que l'Oberland bernois, les Grisons et le Tessin.
- Reconduites sans réexamen : Côte d'Émeraude (alias Dinard et Saint-Briac vers FR-BRE plutôt que Lancieux), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE dans les terres, renommage facultatif de `Loire-Atlantique-Briere`, libellé de FR-EST (la Somme et le Nord sont en Hauts-de-France), Montasio sous IT-DOLOMITES.
