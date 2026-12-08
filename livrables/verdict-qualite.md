# Verdict qualité du registre, 2026-12-08

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille. Ce matin, la veille a créé la fiche Sancy et passé `verif:` au 08/12 sur 19 fiches ; aucune des fiches que j'ai contrôlées n'est de ma main. Entrées : livrables/audit-qualite.md du 08/12 (15 constats, 0 bloquant), agent-prompt.md (§ TON, ÉCRITURE, DURÉE DE VIE D'UNE HYPOTHÈSE), les 15 fiches citées par l'audit, la fiche Sancy (lecture seule), le verdict du 07/12. Lectures web : état HTTP des 15 sources principales, et relecture du contenu de deux d'entre elles (oppenau.de « Wegsperrungen », aude.gouv.fr « Fermeture des massifs 2026 »). Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git.

Fiches contrôlées : 15, les fiches citées par l'audit. Fiche Sancy lue, non modifiée, car l'audit ne la cite pas.

## À traiter au prochain run (agent de veille)

1. **FRAÎCHEUR, source nouvelle nécessaire, sur les 15 fiches citées.** Aucun bloquant, toutes en MOYENNE. Action pour chacune : relire la source officielle déjà citée, noter la lecture dans `statut:`, passer `verif:` à cette date, ou clôturer.
   - 27 j : Plérin `fermeture|Cotes-Armor-Plerin|GR34-Port-Martin-Les-Rosaires|2026-07-20`, Dinard, Saint-Briac, Cap Fréhel. Les quatre pages des comités FFRandonnée 22 et 35 renvoient toujours 403 aux robots le 08/12. Pistes : mairies de Plérin, Dinard, Saint-Briac-sur-Mer et Plévenon, presse locale (Ouest-France, Le Télégramme).
   - 27 j : Piriac `fermeture|Loire-Atlantique-Piriac-sur-Mer|GR34-Pointe-du-Castelli|2026-02-22`. La seule source officielle date du 22/02/2026. Il faut trancher par la mairie de Piriac-sur-Mer ou le comité FFRandonnée 44 (arrêté du 14/02/2026 cité par Figaro Nautisme).
   - 27 j : GR®21 `reroutage|GR21-Loges-Bénouville|glissement-fermeture|2026-02-17`. Rien n'est publié depuis février 2026. Pistes : mairies des Loges et de Bénouville. Déviation de 2,6 km signalée par Normandie Tourisme, à recouper.
   - 25 j : Canigou-Cortalets, Albères, Aude. Pour l'Aude, j'ai relu la page aude.gouv.fr le 08/12 : toujours « Mis à jour le 11/09/2026 », et la zone de Ribaute est toujours interdite « jusqu'à la levée de l'arrêté préfectoral » (AP-2026-024). Contenu identique à la fiche, la veille peut passer `verif:` sur cette base.
   - 21 j : Écrins GR®54 crues, Écrins bivouac, Mercantour (page Info sentiers, mise à jour du 06/11).
   - 20 j : Plomodiern (FFRandonnée 29 répond 200).
   - 19 j : Oppenau. J'ai relu la page oppenau.de « Wegsperrungen » le 08/12 : toujours « Erstellt am 28. Juli 2026 », mêmes chemins fermés « bis auf Weiteres ». Contenu identique à la fiche. Une page figée depuis plus de quatre mois ne prouve rien sur le terrain : interroger la ville ou renchtal-tourismus.
   - 15 j : PN Pyrénées baignade.
2. **PN Pyrénées** `réglementation|PN-Pyrénées|baignade-lacs-interdite|2026-06-15` (CONCORDANCE, source). Le libellé de la source principale dit « 15/06/2026 », alors que le parc date l'actualité du 3 août 2026 (le `statut:` le relève lui-même). Action : lire le PDF de l'arrêté 2026-45 et corriger la date du libellé. Je ne l'ai pas fait, car il faut une lecture nouvelle.
3. **Sancy, nouvelle fiche** `reglementation|FR-MC-Sancy|…|2026-12-19` (HONNÊTETÉ, forme). Je ne l'ai pas modifiée, l'audit ne la citant pas.
   - La « Portion concernée » présente l'interdiction du sommet et des crêtes comme découlant de l'arrêté municipal n°2023/398. Or le `statut:` dit que cet arrêté ne vise que les pistes. L'interdiction du sommet repose sur la page de l'office de tourisme. Action : écrire au lecteur que c'est l'office de tourisme qui l'annonce.
   - La clé commence par « reglementation » sans accent, alors que les autres fiches de ce type utilisent « réglementation ». À harmoniser si le schéma le permet, sinon à laisser.
   - Le 19/12, l'interdiction entre en vigueur sur un passage du GR®4 et du GR®30. Il faut alors réexaminer la sévérité (règle : rouge = interdiction en vigueur qui bloque une étape).
4. Report des points ouverts du 07/12, non contrôlés aujourd'hui (fiches non citées par l'audit) :
   - Bizkaia : la date de l'avis du 21/09 n'est pas sourcée.
   - Réunion : libellé de source au 04/12. Trou de Fer à constater le 19/12.
   - Bois Noir : la clé interne figure dans Zone (détails).
   - Planay : fin du chantier RD915 à sourcer auprès du Département.
   - Drôme : le recueil n°26-2026-397 n'a pas été contrôlé.
   - Ariège : le RAA de décembre est en 404.
   - Malerweg : la question du Schindergraben n'est pas tranchée.
   - Chemin de la Mâture : la piste de réouverture n'est pas sourcée.

## Recommandations (non appliquées)

- PERTINENCE, clôture à envisager :
  - `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : fiche saisonnière de l'été, deux échéances sur quatre passées. Il reste deux arrêtés « jusqu'à nouvel ordre » sans levée publiée (Villelongue-dels-Monts, Cerbère). Clôturer dès qu'un acte de levée est lu, ou réécrire l'alerte sur ces deux seules communes.
  - `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : les six sites saisonniers sont échus depuis le 30/09. Recentrer la fiche sur la seule zone brûlée de Ribaute (titre, clé, `itin`), ou la clôturer et ouvrir une fiche Ribaute. Le croisement Ribaute ↔ GR®36 n'est toujours pas fait.
- `refuge|Canigou-Cortalets|fermeture-travaux|2026-05`, `réglementation|Écrins|bivouac|2026-06-19`, `réglementation|PN-Pyrénées|baignade-lacs-interdite|2026-06-15` : ce sont des situations durables (travaux jusqu'en 2029, réglementations permanentes). Le seuil de fraîcheur de 12 jours produit du bruit sur ces fiches ; une relecture mensuelle suffirait. Décision d'outillage, hors de mon périmètre.
- `crue|Écrins-GR54|sentiers-refuges-endommages-crues-27-28-aout|2026-08-27` : depuis la mi-novembre, l'Alternative décrit des passages d'été (gués, passerelles) alors que l'enneigement et le démontage des passerelles les rendent caducs. Envisager de suspendre la fiche jusqu'au printemps 2027 ou de la dégrader en INFO. Décision à prendre par la veille.

## Corrections appliquées par le vérificateur

Chaque correction réutilise une information déjà présente dans la même fiche (`statut:`, chronologie ou source citée). Aucun fait n'a été créé, et aucune section Zone (détails) ou Source n'a été raccourcie.

- `fermeture|Cotes-Armor-Plerin|GR34-Port-Martin-Les-Rosaires|2026-07-20` (CONCORDANCE, HONNÊTETÉ).
  - `validite` disait « depuis le 20/07/2026 », alors que la portion et `statut:` disent 17/07 (date de l'avis : 20/07). Elle est réalignée.
  - « Portion concernée » : ajout de la phrase « avis toujours publié le 11/11/2026, dernière information disponible, état non reconfirmé depuis ».
  - Zone (détails) : « MAJ 11/11 » remplacé par « 11/11/2026 ».
- `incendie|GR34-CapFrehel|fermeture-lande-fort-la-latte|2026-07-15` (CONCORDANCE, HONNÊTETÉ). La chronologie s'arrêtait au 12/08, alors que `statut:` atteste une lecture du 11/11.
  - Zone (détails) : ajout d'une entrée au 11/11/2026.
  - « Portion concernée » : ajout de la date de la dernière information officielle.
- `fermeture|Finistere-Plomodiern|GR34-Ty-Mark-Kervijen|2026-09-18` (HONNÊTETÉ). « Portion concernée » : ajout de la phrase « avis toujours publié le 18/11/2026, dernière information disponible ».
- `reroutage|GR21-Loges-Bénouville|glissement-fermeture|2026-02-17` (TON). `validite` contenait du jargon de veille (« détection tardive », flèche). Elle est reformulée pour le lecteur.
- `incendie|DE-Schwarzwald-Oppenau|Panoramaweg-Rosi-Rotkehlchenweg-fermes|2026-07-28` (HONNÊTETÉ, TON).
  - « Portion concernée » : je dis au lecteur que la page de la ville n'a pas été mise à jour depuis le 28/07/2026 et ne prouve pas l'état du terrain (constat déjà dans `statut:`).
  - Zone (détails) : retrait de « re-vérification complète, plus de six semaines après la vérification précédente ».
- `refuge|Canigou-Cortalets|fermeture-travaux|2026-05` (TON). Zone (détails) : « Constat affiché jusqu'au 13/11/2026 (état au 28/09) » devient « État au 28/09/2026 », et « Alternative affichée jusqu'au 13/11/2026 » devient « Solution proposée jusqu'à la mi-octobre 2026 ».
- `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` (TON). Toutes les corrections portent sur Zone (détails) :
  - deux clés internes (`fermeture|PO-66-…`, `risque-feu|PO-66|…`) remplacées par « l'alerte dédiée » au sentier littoral Argelès ↔ Cerbère et à la vigilance rouge ;
  - « Contrôle qualité 09/08 » reformulé ; la mention du « proxy réseau » de l'environnement de contrôle est retirée ;
  - « (3e tentative infructueuse) » devient « le numéro exact de l'arrêté de Cerbère n'est toujours pas publié en ligne » ;
  - « Constat affiché jusqu'au 13/11/2026 » devient « État au 28/09/2026 ».
- `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` (TON). Zone (détails) : « deux fetches convergents » devient « deux lectures concordantes » ; « Constat affiché… » devient « État au 28/09/2026 » ; « Alternative affichée… » devient « Solution proposée jusqu'au 30/09/2026 ».
- `sentiers|Mercantour|etat-sentiers-2026|2026-05-15` (TON). Zone (détails) : « fetch direct confirmé » devient « page relue directement ». L'entrée du 18/09 (WebFetch, panne du proxy, « recherche web de contournement ») est reformulée pour le lecteur : page non consultable (erreurs 503), dernière donnée sûre au 22/08.
- `crue|Écrins-GR54|sentiers-refuges-endommages-crues-27-28-aout|2026-08-27` (CONCORDANCE, exactitude).
  - Zone (détails) : l'entrée du 04/09 disait « un mois après les crues », alors que le titre de l'article du parc (« la semaine dernière ») et les dates (27-28/08 → 04/09) donnent une semaine. Corrigé en « une semaine ».
  - `statut:` mentionnait les passerelles du cœur de parc en partie démontées pour l'hiver (17/11), un fait absent du texte public. Ajouté à la portion et à l'entrée du 17/11, avec la précision que les passages décrits datent de l'été.
  - « Situation traitée comme stable » retiré.
- `réglementation|Écrins|bivouac|2026-06-19` (CONCORDANCE). Zone (détails) : ajout de l'entrée du 17/11/2026, d'après `statut:` (mêmes règles, pas de quota appliqué à l'été 2026).

`python3 site/verif_faits.py` : 7 signalements, tous sur mes fiches, tous expliqués :
- nombres « inventés » 11 et 17 (Cap Fréhel, Écrins bivouac) : ce sont les dates de lecture 11/11 et 17/11 reprises du `statut:` ;
- « noms propres » perdus : « MAJ », « Constat », « Contrôle », « Numéro » et « WebFetch » sont du vocabulaire de veille, pas des faits. « Argeles-Cerbere » vient d'une clé interne remplacée par « Argelès ↔ Cerbère », et les deux communes restent nommées.

Aucun signalement sur les fiches modifiées par la veille ce matin.

`python3 site/build_site.py` : OK (QA passée), 79 actives, 89 clôturées. `python3 site/audit_qualite.py` (lecture seule, sans réécrire le fichier d'audit) : 15 constats, 0 bloquant, carte cohérente. Les 15 constats sont les mêmes FAIL de fraîcheur, qui demandent une source nouvelle.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | FAIL sur les 15 fiches citées (15 à 27 jours). Source nouvelle requise : hors de mon périmètre, voir le point 1. Pour Oppenau et l'Aude, j'ai relu la source le 08/12 : contenu identique. |
| 2. Concordance interne | 4 FAIL corrigés : Plérin (date de `validite`), Cap Fréhel (chronologie arrêtée au 12/08), Écrins crues (« un mois » au lieu d'une semaine, passerelles d'hiver absentes du texte public), Écrins bivouac (lecture du 17/11 absente). PN Pyrénées : date du libellé de source, signalée (point 2). PASS sur les autres. |
| 3. Honnêteté | 3 FAIL corrigés (Plérin, Plomodiern, Oppenau : ces fiches présentaient la fermeture sans dire de quand date la dernière information). Cap Fréhel : complétée. Dinard, Saint-Briac, Piriac, GR®21 et Albères le disaient déjà en clair : PASS. Sancy : réserve (point 3). |
| 4. Pertinence | Clôture ou recentrage recommandés pour Albères et l'Aude. Suspension saisonnière à envisager pour Écrins crues. |
| 5. Sévérité juste | PASS. Les 15 fiches sont en MOYENNE et aucune ne repose sur une hypothèse rouge de plus de 14 jours. Sancy : réexaminer au 19/12. |
| 6. Ton | 6 FAIL corrigés (GR®21, Oppenau, Canigou, Albères, Aude, Mercantour : clés internes, « fetch », « proxy », « tentative », « constat affiché »). Il reste des étiquettes « MAJ jj/mm » dans les chronologies anciennes (Oppenau, Albères, Mercantour) : je ne les ai pas réécrites en bloc. Aucun tiret cadratin ni demi-cadratin, aucun emoji, aucune mention OMW dans les textes ajoutés. |
| 7. Source vivante | Aucune alerte rouge parmi les fiches citées. 11 sources répondent 200. Les comités FFRandonnée 22 et 35 (Plérin, Dinard, Saint-Briac, Cap Fréhel) renvoient 403 aux requêtes automatiques : c'est un blocage anti-robot, pas une page morte, mais le lecteur peut seul vérifier. Non bloquant. |
