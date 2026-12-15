# Verdict carte · 2026-12-15

Agent : Vérificateur Carte, contrôle hebdomadaire du lundi. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes. Je n'ai écrit aucune des alertes contrôlées ni aucune ligne du référentiel.

## Verdict global : CONFORME. 0 alerte perdue, 40 marqueurs attendus, 40 affichés. Aucun centroïde nouvellement douteux.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 171 fiches, **0 alerte perdue**, 0 constat carte, 0 bloquant. `livrables/audit-qualite.md` est daté du 2026-12-15 et dit la même chose.
- `python3 site/build_site.py` : « OK (QA passée) », 81 alertes actives, 90 clôturées, **aucun `⚠ carte`** sur stderr.
- Recalcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`) : 81 actives, 40 zones résolues uniques, 0 zone non mappée.
- Référentiel : `referentiel/zones-coords.csv` est inchangé depuis le 11/12 (dernier commit : ligne `FR-IDF-CVL-Montlouis`). Aucune zone ajoutée aujourd'hui.
- Fiches d'alerte : 13 fiches portent des modifications non commitées (relectures du 15/12 par la veille). J'ai vérifié le diff : seuls les champs `validite`, `verif` et `statut` changent. Toutes restent ACTIF, aucune clé ni aucune zone ne change. Pas d'effet sur la carte.
- Fichiers modifiés : ce verdict seulement. Je n'ai touché ni `zones-coords.csv`, ni `build_site.py`, ni les fiches d'alerte. Le build a régénéré `site/index.html`.

## Actions à porter

Aucune action bloquante. Aucune nouvelle recommandation.

## 1. Zones perdues (mission 1)

Aucune. Aucune ligne ajoutée au CSV.

## 2. Plausibilité des 40 centroïdes actifs (mission 2)

Mêmes 40 zones et mêmes rattachements que le 11/12 (mêmes 81 actives, aucune ouverture ni clôture depuis). J'ai relu chaque couple lat ; lon : aucune inversion, aucun point hors du pays ou de la région de ses alertes.

| Zones | Verdict |
|---|---|
| FR-IDF-CVL-Montlouis (47.40 ; 0.86), FR-MC-Sancy, FR-EST-Somme-Ault, Cotes-Armor-Lancieux, Loire-Atlantique-Briere, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, CH-Valais-Arolla, CH-Valais-Gondo, CH-Valais-Randa, VS-Orsieres-ValFerret, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Devon, PL-SK-TATRAS, FR-974 | Plausibles, inchangés. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-ALPES-N, FR-NOR, FR-SO, FR-EST, CH-VALAIS-VAUD, IT-CENTRE, ES-CANARIAS | Plausibles à l'échelle de la zone ; approximations déjà notées (Chartreuse, Lot / GR65, Vosges du Nord, Tenerife, Latium, Valais) reconduites en recommandations. |
| FR-IDF-CVL (48.30 ; 2.60) | 1 alerte (alias `FR-IDF-Fontainebleau`), forêt à environ 13 km : plausible. |
| FR-BRE (48.20 ; -3.20) | 10 alertes, toutes en Bretagne ou Loire-Atlantique littorale, rattachées par préfixe ou alias : correct. Centroïde situé dans les terres (recommandation reconduite). |
| ES-CENTRO, ES-AND, CH-EST, AT, IT-NO, SCAND-SE | Limite mais dans la zone, inchangé (La Mierla environ 169 km ; Sierra Nevada environ 125 km ; Kandersteg / Frutigen environ 95 km ; Silvretta environ 104 km ; Val Grande environ 89 km ; Padjelanta environ 95 km). |
| IT-DOLOMITES (46.40 ; 11.80) | 7 alertes. Montasio (Alpes juliennes) à environ 125 km : limite, reconduit (piste `IT-FRIULI-ALPI-GIULIE`). |

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` annonce un arrêté « jusqu'au 26/07 » et reste ACTIVE, ce qui maintient le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## 3. Compte de marqueurs (mission 3)

Attendu (zones uniques actives résolues) : **40**. Affiché dans `site/index.html` après le build : « **40** zones en alerte active ». **Conforme.** Identique au 11/12 (81 actives, 40 marqueurs).

## 4. Recommandations laissées (non appliquées)

- Aucune nouvelle.
- Je reconduis sans réexamen les recommandations des verdicts précédents (23/11, 25/11, 04/12, 07/12, 08/12, 11/12) : rangement de `ES-NORTE-Bizkaia-Muskiz` sous `ES-NORTE` et de `ES-NAV-RIO-ARA-Roncesvalles` sous `ES-NAV-RIO-ARA` ; Tenerife, Latium, Côte d'Émeraude (alias Dinard et Saint-Briac), Valais (alias Randa et Orsières), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE (centroïde situé dans les terres), renommage facultatif de `Loire-Atlantique-Briere` en `FR-BRE-Briere`, libellé de FR-EST qui ne nomme pas les Hauts-de-France, Montasio (Alpes juliennes) sous IT-DOLOMITES.
