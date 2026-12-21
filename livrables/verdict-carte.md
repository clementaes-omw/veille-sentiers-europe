# Verdict carte · 2026-12-21

Agent : Vérificateur Carte. Contrôle hebdomadaire du lundi. Aucune zone ajoutée à `referentiel/zones-coords.csv` depuis le verdict du 16/12 (fichier inchangé depuis le 16/12 à 10:04). Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes. Je n'ai écrit aucune des alertes contrôlées.

## Verdict global : CONFORME. 0 alerte perdue, 0 centroïde faux, 40 marqueurs attendus, 40 affichés.

- `python3 site/audit_qualite.py` (sans `--ecrire`, `livrables/audit-qualite.md` non réécrit) : 172 fiches, **0 alerte perdue** (« carte cohérente avec le registre »), 0 bloquant. Deux constats registre non bloquants (fraîcheur Chartreuse et Lot / GR65), hors de mon périmètre.
- `site/build_site.py` **non relancé** : un autre agent le lance en parallèle aujourd'hui. Le compte affiché est lu dans `site/index.html` du 20/12 à 09:56.
- Recalcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`, import du module sans build) : **80 alertes actives, 40 zones résolues uniques, 0 zone non mappée**.
- Changements depuis le 16/12 qui touchent la carte :
  - **−1 alerte active, −1 marqueur** : `fermeture|CH-Valais-Randa|Alte-Kantonsstrasse-Guggigrabe-Gross-Kastel-effondrement-glacier|2026-06-27` passe `[CLÔTURÉ]` le 18/12 (avis retirés du flux Suisse Rando). C'était la seule alerte du marqueur `CH-Valais-Randa`, qui disparaît logiquement. La ligne CSV reste (utile si l'avis réapparaît).
  - Les autres fiches modifiées depuis le 16/12 (34 dans git jusqu'au digest du 20/12, plus 12 en cours d'édition par la veille ce matin) ne changent que `verif`, `validite`, `statut` ou le corps. Aucune clé ni aucune zone active ne change de rattachement.
- Fichiers modifiés par moi : ce verdict uniquement. Je n'ai touché ni `zones-coords.csv`, ni `build_site.py`, ni les fiches d'alerte, ni `audit-qualite.md`.

## Actions à porter

Aucune action bloquante. Une recommandation remise en avant (4.a), les autres reconduites.

## 1. Zones perdues (mission 1)

Aucune alerte perdue, donc aucune ligne ajoutée au CSV.

## 2. Plausibilité des 40 centroïdes actifs (mission 2)

Les 40 zones restantes ont les mêmes coordonnées et les mêmes rattachements qu'au 16/12. J'ai relu chaque couple lat ; lon face aux alertes qu'il porte : aucune inversion, aucun signe oublié, aucun point hors du pays ou de la région de ses alertes.

| Zones | Verdict |
|---|---|
| CH-Valais-Arolla, CH-Valais-Gondo, VS-Orsieres-ValFerret, Cotes-Armor-Lancieux, Loire-Atlantique-Briere, FR-EST-Somme-Ault, FR-IDF-CVL-Montlouis, FR-MC-Sancy, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Wales-Pembrokeshire, PL-SK-TATRAS, FR-974 | Plausibles, à moins de 15 km du lieu des alertes. Inchangés. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-NOR, FR-SO, FR-EST, FR-IDF-CVL, CH-VALAIS-VAUD, IT-CENTRE | Plausibles à l'échelle de la zone. Approximations déjà notées reconduites (Lot / GR65 à ~80 km d'Agen, Vosges du Nord à ~125 km, Aspe à ~95 km du centroïde FR-PYR-O, Latium à ~180 km). |
| FR-BRE (48,20 ; -3,20) | 10 alertes, toutes en Bretagne ou en Loire-Atlantique littorale : rattachements corrects. Centroïde dans les terres (près de Rostrenen), recommandation reconduite. |
| FR-ALPES-N (45,50 ; 6,50) | 1 alerte (Chartreuse, Dent de Crolles ~45,31 ; 5,85), à ~55 km en Tarentaise. Dans la zone ; approximation reconduite. |
| ES-CANARIAS (28,35 ; -16,20) | 1 alerte (Teide, ~28,27 ; -16,64). Le point tombe **en mer**, à ~17 km à l'est de la côte de Tenerife (Candelaria ~28,35 ; -16,37), à ~45 km du Teide. Pas faux (centre de l'archipel), mais trompeur : recommandation reconduite (4.c). |
| UK-Devon (50,60 ; -3,30) | 2 alertes (Branscombe ~50,69 ; -3,14 et Shaldon ~50,54 ; -3,51). Point entre les deux, à ~3 km au large de Budleigh Salterton. Acceptable, signalé pour mémoire. |
| ES-CENTRO, ES-AND, CH-EST, AT, IT-NO, SCAND-SE | Limites mais dans leur zone (Guadalajara à ~165 km, Frutigen / Kandersteg à ~95 km, Silvretta à ~100 km, Padjelanta à ~100 km). Inchangés. |
| IT-DOLOMITES (46,40 ; 11,80) | 7 alertes. Montasio (Alpes juliennes) à ~125 km : limite, reconduit. |

**Centroïdes faux : 0.**

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` reste ACTIVE (arrêté annoncé « jusqu'au 26/07 ») et porte seule le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## 3. Compte de marqueurs (mission 3)

Attendu (zones uniques actives résolues) : **40**. Affiché dans `site/index.html` (build du 20/12) : « **40** zones en alerte active ». **Conforme.**
Écart avec le 16/12 (41) : −1 = CH-Valais-Randa (clôture du 18/12). Si le build parallèle d'aujourd'hui intègre une ouverture ou une clôture de la veille de ce matin, le compte pourra bouger ; l'audit déterministe le recontrôlera.

## 4. Recommandations laissées (non appliquées)

- **4.a (remise en avant, `build_site.py`, alias)** : `CH-Europaweg-Randa-Zermatt` est aliasé vers `CH-VALAIS-VAUD` (46,15 ; 7,30), à ~37 km de Randa, alors que le code `CH-Valais-Randa` (46,10 ; 7,78) existe et n'a plus d'alerte. Proposition : `"CH-Europaweg-Randa-Zermatt": "CH-Valais-Randa"`. Effet : +1 marqueur (41), placé à Randa ; CH-VALAIS-VAUD garde 3 alertes. Même logique pour `"TMB-CH-Orsieres": "VS-Orsieres-ValFerret"` (CH-VALAIS-VAUD en garderait 2).
- **4.b (rangement CSV)** : déplacer `UK-Wales-Pembrokeshire` après `UK-Cornwall`, et `ES-NAV-RIO-ARA-Roncesvalles` dans le bloc Espagne nord. Sans effet sur la carte.
- **4.c (centroïde ES-CANARIAS)** : point en mer. Si la zone reste portée par des alertes de Tenerife, proposer 28,27 ; -16,60 (Teide / centre de Tenerife). Je ne déplace pas une entrée existante d'autorité.
- **4.d (hors périmètre)** : `referentiel/zones-sources.md`, ligne UK-IE, ne couvre toujours pas le pays de Galles.
- Reconduites sans réexamen : Latium, Côte d'Émeraude (alias Dinard et Saint-Briac vers FR-BRE plutôt que Lancieux), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE dans les terres, renommage facultatif de `Loire-Atlantique-Briere`, libellé de FR-EST (la Somme est en Hauts-de-France), Montasio sous IT-DOLOMITES.
