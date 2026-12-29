# Verdict carte · 2026-12-29

Agent : Vérificateur Carte. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes et je n'ai écrit aucune de celles contrôlées.

## Verdict global : CONFORME. 0 alerte perdue, 0 centroïde faux, 43 marqueurs attendus, 43 affichés.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 183 fiches, **0 alerte perdue**, 0 bloquant. Même résultat dans `livrables/audit-qualite.md` du 29/12.
- Recalcul en mémoire avec les fonctions du build : **90 alertes actives, 43 zones résolues uniques, 0 zone non mappée**. Les données de carte de `site/index.html` (29/12, 09:53) sont identiques à ce recalcul.
- `site/build_site.py` **non relancé** : je n'ai rien ajouté au CSV, et un autre vérificateur travaille en parallèle. Si des fiches changent après 09:53, le build est à refaire.
- Depuis le 28/12 (86 actives, 41 marqueurs) : +4 alertes, 0 clôture, +2 marqueurs. Dans `zones-coords.csv`, seules les deux lignes neuves changent.
- Fichier modifié par moi : ce verdict uniquement.

## Actions à porter

Aucune action bloquante. Une recommandation nouvelle (4.a, Uri) ; les autres sont reconduites.

## 1. Zones perdues (mission 1)

Aucune, donc aucune ligne ajoutée. Les deux codes créés par l'agent de veille étaient nécessaires : sans eux, `CH-Valais-Simplon` et `CH-Vaud-Venoge` ne se rattachent à aucun préfixe ni alias, et les deux alertes auraient été perdues.

## 2. Les quatre alertes neuves

Distances à vol d'oiseau entre le marqueur et le tracé fermé du flux suisse du 29/12 (MN95 converti en WGS84).

| Alerte | Marqueur | Distance au tracé | Verdict |
|---|---|---|---|
| `fermeture\|CH-Valais-Simplon\|Stockalperweg-Grund-Mittubach-chutes-de-pierres\|2025-05-29` | CH-Valais-Simplon (46,28 ; 8,03), **code neuf** | 0,1 à 1,4 km (id 2596425 et 2607862) | **Juste.** Distinct de CH-Valais-Gondo, à ~12 km, de l'autre côté du col. |
| `fermeture\|CH-Vaud-Venoge\|Via-Francigena-Cossonay-Penthalaz-chemin-de-la-Venoge-deviations\|2024-02-22` | CH-Vaud-Venoge (46,58 ; 6,53), **code neuf** | 3,4 à 6,9 km (id 2607015, 2600668 et 2596728) | **Juste.** Le point est entre les trois tronçons, deux au nord et un au sud. |
| `fermeture\|CH-Valais-Arolla\|chemin-des-cols-alpins-Arolla-Lac-bleu-passerelles-demontees\|2026-11-26` | CH-Valais-Arolla (46,03 ; 7,48) | 0,1 à 1,8 km (id 2607009) | **Juste.** |
| `fermeture\|CH-EST-Uri-Goschenen\|Trans-Swiss-Trail-ViaGottardo-Wassen-Andermatt-fermeture-hivernale\|2026-11-02` | CH-EST (46,60 ; 8,90), par préfixe | 24 à 26 km (id 2605271 et 2605451) | **Acceptable, mais imprécis.** Voir ci-dessous. |

**Göschenen sur CH-EST : acceptable.** L'écart d'environ 25 km reste dans l'ordre de grandeur d'un centre de zone, et c'est la plus proche des cinq alertes de ce marqueur. Deux réserves : le point est à l'est du tracé, hors de la vallée de la Reuss, et le libellé « Oberland, Grisons & Tessin » ne nomme pas Uri. Pas de correction urgente ; un marqueur propre à Uri serait meilleur (4.a).

## 3. Plausibilité des centroïdes actifs (mission 2)

Les 43 zones sont couvertes. Les 7 marqueurs suisses (17 alertes) ont été recalculés aujourd'hui sur les géométries du flux ; les 36 autres ont des coordonnées inchangées et aucune alerte nouvelle : verdicts du 28/12 reconduits.

| Zones | Verdict |
|---|---|
| CH-Valais-Simplon, CH-Vaud-Venoge | Justes, voir section 2. |
| CH-Valais-Arolla | 3 alertes, toutes à moins de 5 km. Juste. |
| CH-Valais-Gondo | 1 alerte, 0,9 à 4 km. Juste. |
| VS-Orsieres-ValFerret | 1 alerte (Saleinaz), ~10 km. Plausible. |
| CH-VALAIS-VAUD (46,15 ; 7,30) | 5 alertes : Gryon ~23 km, Saint-Maurice ~24 km, Orsières ~26 km, Europaweg ~39 km, Montreux ~43 km. Plausible à l'échelle de la zone ; deux seraient mieux ailleurs (4.d). |
| CH-EST (46,60 ; 8,90) | 5 alertes : Göschenen ~25 km, Schächental ~36 km, Lauterbrunnen ~76 km, Frutigen ~93 km, Kandersteg ~94 km. Dans la zone, mais **mal centré** (4.a et 4.b). |
| Cotes-Armor-Lancieux, Loire-Atlantique-Briere, FR-EST-Somme-Ault, FR-IDF-CVL-Montlouis, FR-MC-Sancy, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Wales-Pembrokeshire, UK-Cumbria, PL-SK-TATRAS, FR-974 | Plausibles. Reconduit. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-NOR, FR-SO, FR-EST, FR-IDF-CVL | Plausibles à l'échelle de la zone. Approximations reconduites (Lot / GR65 à ~80 km, Vosges du Nord à ~125 km, Aspe à ~95 km). |
| IT-CENTRE (43,50 ; 11,20) | 3 alertes, dont 2 au nord de Rome (~190 km pour Isola Farnese). Dans la zone, mais **mal centré** (4.c). |
| FR-BRE, FR-ALPES-N | Reconduits : 10 alertes et centroïde dans les terres ; Chartreuse à ~55 km. |
| ES-CANARIAS (28,35 ; -16,20) | 1 alerte (Teide), à ~45 km. Point **en mer** (4.f). |
| UK-Devon | 2 alertes, point entre les deux, à ~3 km au large. Acceptable. |
| ES-CENTRO, ES-AND, AT, IT-NO, SCAND-SE, IT-DOLOMITES | Limites mais dans leur zone (Montasio à ~125 km d'IT-DOLOMITES). Reconduit. |

**Centroïdes faux : 0.**

À savoir pour UK-Cumbria (reconduit) : le point est celui de St Bees. Une future alerte `UK-Cumbria-…` dans le Lake District s'y rattacherait par préfixe, sur la côte.

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` reste ACTIVE et porte seule le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## Compte de marqueurs (mission 3)

Attendu : **43**. Affiché dans `site/index.html` : « **43** zones en alerte active ». **Conforme.** Les deux marqueurs de plus sont CH-Valais-Simplon et CH-Vaud-Venoge ; Göschenen et le lac Bleu rejoignent des marqueurs existants.

## 4. Recommandations laissées (non appliquées)

Effets de 4.a à 4.d vérifiés par simulation en mémoire : 46 marqueurs si les quatre sont appliquées.

- **4.a (nouvelle, CSV seul)** : marqueur pour Uri. Ligne : `CH-EST-Uri;Uri (vallée de la Reuss, Schächental, Schöllenen);46.77;8.67` (repère : vallée de la Reuss à hauteur d'Amsteg, position approchée). Göschenen et Schächental s'y rattacheraient par préfixe, sans alias, à environ 11 à 15 km au lieu de 25 à 36 km. Ligne non ajoutée : aucune alerte n'est perdue.
- **4.b (reconduite, CSV + `build_site.py`)** : marqueur pour l'Oberland bernois. Ligne : `CH-EST-Oberland;Oberland bernois (Via Alpina, Lauterbrunnen, Kandersteg);46.55;7.80`. Alias : `"CH-EST-Lauterbrunnen"`, `"CH-EST-Kandersteg"` et `"CH-EST-Frutigen"` → `"CH-EST-Oberland"`. Avec 4.a, CH-EST n'aurait plus d'alerte et son marqueur disparaîtrait.
- **4.c (reconduite, ex-4.a, CSV + `build_site.py`)** : marqueur pour la Via Francigena au nord de Rome. Ligne : `IT-CENTRE-Veio;Parco di Veio (Via Francigena, Formello, Isola Farnese);42.02;12.40`. Alias : `"VF-Lazio-Prato-La-Corte": "IT-CENTRE-Veio"` au lieu de `IT-CENTRE`.
- **4.d (reconduite, ex-4.c, alias)** : `"CH-Europaweg-Randa-Zermatt": "CH-Valais-Randa"` (à 2,6 km du tracé au lieu de 39) et `"TMB-CH-Orsieres": "VS-Orsieres-ValFerret"` (7 km au lieu de 26), tous deux au lieu de `CH-VALAIS-VAUD`.
- **4.e (reconduite, ex-4.d, rangement CSV)** : déplacer `ES-NAV-RIO-ARA-Roncesvalles` dans le bloc Espagne nord ; sans effet sur la carte.
- **4.f (reconduite, ex-4.e, centroïde ES-CANARIAS)** : proposer 28,27 ; -16,60 (Teide / centre de Tenerife) tant que la zone n'est portée que par Tenerife.
- **4.g (nouvelle, `zones-sources.md`)** : ajouter Uri à la couverture de CH-EST, qui ne cite que l'Oberland bernois, les Grisons et le Tessin.
- Reconduites sans réexamen : Côte d'Émeraude (alias Dinard et Saint-Briac vers FR-BRE plutôt que Lancieux), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE dans les terres, renommage facultatif de `Loire-Atlantique-Briere`, libellé de FR-EST (la Somme est en Hauts-de-France), Montasio sous IT-DOLOMITES.
