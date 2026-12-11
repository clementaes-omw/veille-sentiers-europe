# Verdict carte · 2026-12-11

Agent : Vérificateur Carte, passage hors lundi déclenché par l'ajout de la zone `FR-IDF-CVL-Montlouis` ce matin. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes. Je n'ai écrit ni l'alerte contrôlée ni la ligne CSV contrôlée.

## Verdict global : CONFORME. 0 alerte perdue, 40 marqueurs attendus, 40 affichés. Le repère de Montlouis est plausible : coordonnée gardée telle quelle.

- `python3 site/audit_qualite.py` (sans `--ecrire`) : 171 fiches, **0 alerte perdue**, 0 constat carte, 0 bloquant.
- `python3 site/build_site.py` : « OK (QA passée) », 81 alertes actives, 90 clôturées, **aucun `⚠ carte`** sur stderr.
- Recalcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`) : 81 actives, 40 zones résolues uniques, 0 zone non mappée.
- Fichiers modifiés : ce verdict seulement. Je n'ai touché ni `zones-coords.csv`, ni `build_site.py`, ni les fiches d'alerte. Le build a régénéré `site/index.html`.

## Actions à porter

Aucune action bloquante. Aucune nouvelle recommandation : la ligne `FR-IDF-CVL-Montlouis` est bien rangée dans le bloc « FRANCE (T2/T3) », juste sous `FR-IDF-CVL`.

## 1. Zone contrôlée : `FR-IDF-CVL-Montlouis`

Alerte : `fermeture|FR-IDF-CVL-Montlouis|GR3-GR655-eboulement-chemin-sainte-catherine-grande-rue|2026-11` (statut ACTIF, MOYENNE). Fiche : `livrables/alertes/fermeture--fr-idf-cvl-montlouis--gr3-gr655-eboulement-chemin-sainte-catherine-grande-rue--2026-11.md`.

Ligne ajoutée avant mon passage (bloc « FRANCE (T2/T3) », diff non commitée) :
`FR-IDF-CVL-Montlouis;Montlouis-sur-Loire (GR®3, GR®655, Indre-et-Loire);47.40;0.86`

- **Résolution** : le code est identique à la zone de l'alerte (correspondance exacte dans `resolve_zone`, aucun alias concerné), donc l'alerte a son propre marqueur. OK.
- **Rattachement** : conforme. D'après `zones-sources.md`, FR-IDF-CVL couvre l'Indre-et-Loire (37) et les sentiers GR3 et GR655 (nord). Le code suit la convention de sous-zone (préfixe `FR-IDF-CVL-`), comme `FR-MC-Sancy` sous `FR-MC`.
- **Plausibilité : PLAUSIBLE, coordonnée non corrigée.** Repères (géographie connue, sans lecture web) :
  - Montlouis-sur-Loire (bourg, mairie) : environ 47.389 ; 0.828 ;
  - Husseau, hameau de Montlouis à l'est du bourg, sur la rive gauche de la Loire, vers Amboise : environ 47.39 ; 0.865 ;
  - Tours : environ 47.39 ; 0.69 (13 km à l'ouest) ; Amboise : environ 47.41 ; 0.98 (9 km à l'est).
  - Le point 47.40 ; 0.86 se trouve à moins de 1 km de Husseau, en bord de Loire, dans l'Indre-et-Loire, sur le corridor du GR3 (sentier de la Loire) que suit aussi le GR655 entre Amboise et Tours. C'est la portion visée par l'alerte (chemin Sainte-Catherine / Grande Rue à Montlouis-Husseau). Le choix d'un point sur Husseau plutôt que sur le bourg est le bon. À deux décimales près (environ 1,1 km en latitude, 0,75 km en longitude), on ne peut pas faire mieux.
- **Pourquoi une ligne dédiée plutôt qu'un alias vers FR-IDF-CVL** : je ne recommande pas d'alias. Le centroïde de FR-IDF-CVL (48.30 ; 2.60, Fontainebleau) est à environ 165 km au nord-est de Montlouis. Avec un alias, ou par simple résolution de préfixe sans cette ligne, l'éboulement de Montlouis serait affiché en forêt de Fontainebleau.
- **Effet sur le compte** : +1 marqueur. Le marqueur parent `FR-IDF-CVL` reste affiché, mais pour une autre alerte (Fontainebleau) : pas de doublon.

## 2. Zone mère : `FR-IDF-CVL` (48.30 ; 2.60)

Elle porte 1 alerte active : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` (alias `FR-IDF-Fontainebleau → FR-IDF-CVL`). Forêt de Fontainebleau : environ 48.40 ; 2.70, soit environ 13 km du centroïde. **Plausible.**
Remarque hors périmètre, pour le vérificateur d'alertes : la clé annonce un arrêté « jusqu'au 26/07 » et la fiche est toujours ACTIVE. Je ne juge pas ce statut, je le signale seulement parce qu'il maintient un marqueur.
FR-IDF-CVL couvre treize départements (Paris à Maine-et-Loire) : comme pour FR-MC et ES-NORTE, toute future alerte du Val de Loire, de l'Eure-et-Loir ou du Loiret méritera une ligne dédiée plutôt que le repli sur Fontainebleau.

## 3. Cohérence des autres marqueurs actifs (39 zones)

Contrôle des 39 autres zones résolues (code, lat ; lon, alertes rattachées) par le recalcul en mémoire.

| Zones | Verdict |
|---|---|
| FR-MC-Sancy, FR-EST-Somme-Ault, Cotes-Armor-Lancieux, Loire-Atlantique-Briere, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, CH-Valais-Arolla, CH-Valais-Gondo, CH-Valais-Randa, VS-Orsieres-ValFerret, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Devon, PL-SK-TATRAS, FR-974 | Plausibles, inchangés depuis le 08/12. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-ALPES-N, FR-NOR, FR-SO, FR-EST, CH-VALAIS-VAUD, IT-CENTRE, ES-CANARIAS | Plausibles à l'échelle de la zone ; les approximations déjà notées (Chartreuse, Lot / GR65, Vosges du Nord, Tenerife, Latium, Valais) restent dans les recommandations. |
| FR-BRE (48.20 ; -3.20) | 10 alertes, dont 2 nouvelles depuis le 08/12 : `FR-BRE-Finistere-Douarnenez` (environ 48.09 ; -4.33, environ 85 km) et `FR-BRE-Ille-et-Vilaine-Saint-Just` (environ 47.77 ; -1.96, environ 105 km). Toutes deux en Bretagne et rattachées par préfixe : correct. Le centroïde reste dans les terres (recommandation déjà inscrite, reconduite). |
| ES-CENTRO, ES-AND, CH-EST, AT, IT-NO, SCAND-SE | Limite mais dans la zone, inchangé : La Mierla ≈ 169 km ; Sierra Nevada ≈ 125 km et Gaitanes ≈ 66 km ; Kandersteg / Frutigen ≈ 95 km ; Silvretta ≈ 104 km ; Val Grande ≈ 89 km et Biellese ≈ 59 km ; Padjelanta ≈ 95 km. |
| IT-DOLOMITES (46.40 ; 11.80) | 7 alertes. Comelico (environ 46.6 ; 12.5) ≈ 57 km et Cimoliana ≈ 55 km : plausibles. Montasio (Alpes juliennes, environ 46.42 ; 13.43) ≈ 125 km : limite, déjà signalé en septembre (piste `IT-FRIULI-ALPI-GIULIE`), reconduit. |

Aucun centroïde nouvellement douteux. Disparition d'un marqueur depuis le 08/12 : `UK-Cairngorms` (alerte Glenmore clôturée le 09/12) ; c'est l'effet attendu d'une clôture, pas une alerte perdue.

## 4. Compte de marqueurs

Attendu (zones uniques actives résolues) : **40**. Affiché dans `site/index.html` après le build : « **40** zones en alerte active ». **Conforme.**
Le 08/12 : 40 marqueurs pour 79 actives. Depuis : +2 alertes FR-BRE (marqueur existant), +1 Montlouis (+1 marqueur), −1 Cairngorms clôturée (−1 marqueur). Soit 81 actives et 40 marqueurs.

## 5. Recommandations laissées (non appliquées)

- Aucune nouvelle.
- Je reconduis sans réexamen les recommandations précédentes (verdicts des 23/11, 25/11, 04/12, 07/12 et 08/12) : rangement de `ES-NORTE-Bizkaia-Muskiz` sous `ES-NORTE` et de `ES-NAV-RIO-ARA-Roncesvalles` sous `ES-NAV-RIO-ARA` ; Tenerife, Latium, Côte d'Émeraude (alias Dinard et Saint-Briac), Valais (alias Randa et Orsières), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE (centroïde situé dans les terres), renommage facultatif de `Loire-Atlantique-Briere` en `FR-BRE-Briere`, libellé de FR-EST qui ne nomme pas les Hauts-de-France, Montasio (Alpes juliennes) sous IT-DOLOMITES.
