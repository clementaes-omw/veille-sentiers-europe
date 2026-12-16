# Verdict carte · 2026-12-16

Agent : Vérificateur Carte. Contrôle déclenché par l'ajout d'une zone dans `referentiel/zones-coords.csv` depuis le verdict du 15/12. Mon périmètre est la correspondance entre la zone d'une alerte et son marqueur (`zones-coords.csv` + `ALIAS_ZONE`). Je ne juge pas le fond des alertes. Je n'ai écrit ni les alertes contrôlées ni la ligne ajoutée au référentiel aujourd'hui : elle vient de l'agent de veille.

## Verdict global : CONFORME. 0 alerte perdue, 0 centroïde faux, 41 marqueurs attendus, 41 affichés.

- `python3 site/audit_qualite.py --ecrire` : 172 fiches, **0 alerte perdue**, 0 constat carte, 0 bloquant. `livrables/audit-qualite.md` est réécrit et daté du jour.
- `python3 site/build_site.py` : « OK (QA passée) », 81 alertes actives, 91 clôturées, **aucun `⚠ carte`** sur stderr.
- Recalcul en mémoire (`load_alertes`, `load_zones_coords`, `zones_carte`) : 81 actives, 41 zones résolues uniques, 0 zone non mappée.
- Changements depuis le 15/12 qui touchent la carte :
  - **+1 alerte active, +1 marqueur** : `fermeture|UK-Wales-Pembrokeshire-Amroth|PCP-glissement-falaise|2024-11` (fiche nouvelle, non suivie par git), avec sa ligne de référentiel `UK-Wales-Pembrokeshire` (seule modification de `zones-coords.csv`, d'après `git diff`).
  - **−1 alerte active, 0 marqueur perdu** : `incendie--savoie-planay-pralognan--…` passe `[CLÔTURÉ]` (relecture de la veille du 16/12). Elle était rattachée à FR-ALPES-N par l'alias `Savoie-Planay-Pralognan`. Le marqueur FR-ALPES-N reste affiché, porté par `FR-ALPES-N-Chartreuse`.
  - Les 24 autres fiches modifiées ne changent que `verif`, `statut` (toujours ACTIF) et parfois `validite`. Aucune clé ni aucune zone ne change.
- Fichiers modifiés par moi : ce verdict, et `livrables/audit-qualite.md` (réécrit par `--ecrire`). Le build a régénéré `site/index.html`. Je n'ai touché ni `zones-coords.csv`, ni `build_site.py`, ni les fiches d'alerte, ni `verdict-qualite.md`.

## Actions à porter

Aucune action bloquante. Deux recommandations nouvelles, non bloquantes (section 4).

## 1. Zone ajoutée et zones perdues (mission 1)

Aucune alerte perdue, donc aucune ligne ajoutée par moi.

**Contrôle de la ligne ajoutée par la veille :** `UK-Wales-Pembrokeshire;Pays de Galles (Pembrokeshire Coast Path, Amroth);51.73;-4.66`

| Point contrôlé | Constat | Verdict |
|---|---|---|
| Position | Repère : le village d'Amroth, sur la côte de la baie de Carmarthen, à l'extrémité est du Pembrokeshire Coast Path, près de la limite avec le Carmarthenshire. Ses coordonnées connues sont d'environ 51,73 N ; 4,66 O. Le point est à moins de 1 km du village, au bord de la côte (arrondi à 2 décimales). Ce n'est ni une inversion lat/lon ni un signe oublié : avec +4,66, le point tomberait aux Pays-Bas, près de Dordrecht. | **Plausible, au bon endroit.** |
| Format | `code;nom;lat;lon`, séparateur `;`, WGS84 en degrés décimaux. | Conforme. |
| Résolution | `resolve_zone("UK-Wales-Pembrokeshire-Amroth")` renvoie `UK-Wales-Pembrokeshire` par préfixe à une frontière de tiret. Aucun alias n'est nécessaire. Aucun code concurrent plus long n'existe, et UK-IE n'est pas un préfixe de cette zone. | **L'alerte se résout vers ce marqueur.** |
| Marqueur | Un marqueur `UK-Wales-Pembrokeshire` (51,73 ; -4,66), avec 1 alerte (MOYENNE). | Présent sur la carte. |
| Rangement | La ligne est ajoutée en fin de fichier, sous le bloc « Extension v3 (Scandinavie, Balkans, Grèce, Tatras) », et non dans le bloc qui contient UK-IE, UK-SCOTLAND, UK-Devon et UK-Cornwall. | Sans effet sur la carte. Recommandation 4.a. |
| Référentiel des sources | `zones-sources.md` décrit UK-IE comme « Angleterre, Écosse, Irlande » et ne nomme pas le pays de Galles. La fiche elle-même dit « Pays de Galles hors des sources du référentiel ». | Sans effet sur la carte. Recommandation 4.b. |

## 2. Plausibilité des 41 centroïdes actifs (mission 2)

Les 40 zones du 15/12 n'ont pas changé : mêmes coordonnées, mêmes rattachements. Seule la composition de FR-ALPES-N change (Savoie-Planay-Pralognan retirée). J'ai relu chaque couple lat ; lon : aucune inversion, aucun point hors du pays ou de la région de ses alertes.

| Zones | Verdict |
|---|---|
| **UK-Wales-Pembrokeshire (51,73 ; -4,66)** | **Nouveau. Plausible** (voir section 1). |
| FR-ALPES-N (45,50 ; 6,50) | Il ne reste qu'une alerte, `FR-ALPES-N-Chartreuse`. Le centroïde est en Savoie, à environ 80 km de la Chartreuse. Il reste dans la zone. L'approximation déjà signalée (Chartreuse) est reconduite et pèse un peu plus maintenant que la Vanoise n'est plus sur ce marqueur. |
| FR-IDF-CVL-Montlouis, FR-MC-Sancy, FR-EST-Somme-Ault, Cotes-Armor-Lancieux, Loire-Atlantique-Briere, ES-NORTE-Bizkaia-Muskiz, ES-NAV-RIO-ARA-Roncesvalles, CH-Valais-Arolla, CH-Valais-Gondo, CH-Valais-Randa, VS-Orsieres-ValFerret, IT-Liguria-CinqueTerre, DE-SACHSEN, DE-SW, UK-Cornwall, UK-Devon, PL-SK-TATRAS, FR-974 | Plausibles, inchangés. |
| FR-04-05, FR-06, FR-66, FR-34-11, FR-84-26-07, FR-PYR-O, FR-NOR, FR-SO, FR-EST, CH-VALAIS-VAUD, IT-CENTRE, ES-CANARIAS | Plausibles à l'échelle de la zone. Les approximations déjà notées sont reconduites (Lot / GR65, Vosges du Nord, Tenerife, Latium, Valais). |
| FR-IDF-CVL (48,30 ; 2,60) | 1 alerte (`FR-IDF-Fontainebleau`), à environ 13 km de la forêt : plausible. |
| FR-BRE (48,20 ; -3,20) | 10 alertes, toutes en Bretagne ou en Loire-Atlantique littorale : rattachements corrects. Centroïde situé dans les terres (recommandation reconduite). |
| ES-CENTRO, ES-AND, CH-EST, AT, IT-NO, SCAND-SE | Inchangés : limites mais dans leur zone. |
| IT-DOLOMITES (46,40 ; 11,80) | 7 alertes. Montasio (Alpes juliennes) à environ 125 km : limite, reconduit. |

**Centroïdes faux : 0.**

Remarque hors périmètre, reconduite pour le vérificateur d'alertes : `incendie|FR-IDF-Fontainebleau|foret-fermee-arrete-jusqua-26-07|2026-07-12` reste ACTIVE alors que l'arrêté était annoncé « jusqu'au 26/07 ». Cette alerte maintient à elle seule le marqueur FR-IDF-CVL. Je ne juge pas ce statut.

## 3. Compte de marqueurs (mission 3)

Attendu (zones uniques actives résolues) : **41**. Affiché dans `site/index.html` après le build : « **41** zones en alerte active ». **Conforme.**
Écart avec le 15/12 (40) : +1 = UK-Wales-Pembrokeshire. La clôture de Savoie-Planay-Pralognan ne retire aucun marqueur.

## 4. Recommandations laissées (non appliquées)

- **4.a (nouvelle)** : déplacer la ligne `UK-Wales-Pembrokeshire` dans le bloc `# --- ESPAGNE extension / PT sud / Atlantique & Nord ---`, après `UK-Cornwall`. C'est du rangement seul, sans effet sur la carte. Je ne déplace pas une entrée existante d'autorité.
- **4.b (nouvelle, hors de mon périmètre, pour la veille ou le référentiel)** : `referentiel/zones-sources.md`, ligne UK-IE, ne couvre pas le pays de Galles. Ajouter « Pays de Galles » à la couverture d'UK-IE, avec la source pembrokeshirecoast.wales (Trail News) et le Wales Coast Path, ou créer une zone-source dédiée. Aujourd'hui la carte est juste, mais le référentiel ne dit pas où cette alerte appartient.
- Les recommandations des verdicts précédents (23/11 au 15/12) sont reconduites sans réexamen : rangement de `ES-NORTE-Bizkaia-Muskiz` et de `ES-NAV-RIO-ARA-Roncesvalles` ; Tenerife, Latium, Côte d'Émeraude (alias Dinard et Saint-Briac), Valais (alias Randa et Orsières), Vosges du Nord, Chartreuse, Lot / GR65, FR-BRE (centroïde situé dans les terres), renommage facultatif de `Loire-Atlantique-Briere`, libellé de FR-EST, Montasio sous IT-DOLOMITES.
- L'alias `Savoie-Planay-Pralognan` dans `ALIAS_ZONE` ne sert plus à aucune alerte active. Ce n'est pas une anomalie : il reste utile pour l'alerte clôturée. Je ne recommande pas de le retirer.
