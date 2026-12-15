# Verdict qualité du registre, 2026-12-15

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Ce matin, la veille a passé `verif:` au 15/12 sur 13 fiches : Ariège GR®10, Drôme Justin, Bois Noir, Réunion (HAUTE), PN des Pyrénées baignade, Moundelhs, Chemin de la Mâture, Hautes-Pyrénées feu, Roncesvalles, Bizkaia Itsaslur, Montlouis, GR®21 Loges-Bénouville et Brière. Aucune alerte nouvelle, changée ou levée. Elle a reformulé les validités de Montlouis et du GR®21, qui portaient une date de vérification lue comme une échéance par l'audit, lu enfin la page du comité 44 pour la Brière, noté la nouvelle adresse des recueils de la Drôme et ouvert une piste Auzat (Ariège) en mémoire interne.

Entrées : livrables/audit-qualite.md du 15/12 (0 constat, 0 bloquant), `git diff` du jour, le verdict du 13/12.

Lectures web : 6 codes HTTP sur des sources déjà citées, aucune source nouvelle. Liste des recueils de décembre de l'Ariège, nouvelle page des recueils de la Drôme, page de la mairie de Die, liste des arrêtés de ville-argentiere.fr, page ONF des sentiers fermés à La Réunion, PDF de l'arrêté GR®10 du 31/08/2026 : tous en 200.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git qui écrit.

Fiches contrôlées : 13 (les fiches touchées ce matin). Audit du reste du registre : 0 constat, donc aucune autre fiche ouverte, conformément à la consigne.

## À traiter au prochain run (agent de veille)

1. **Ariège GR®10, piste Auzat** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : la portion dit le tronçon d'Auzat (Marc ↔ étang d'Escalès) rouvert par les arrêtés préfectoraux d'août, alors que la page GR®10 de l'ADT ariegepyrenees.com, lue ce matin par la veille, affiche encore une fermeture depuis le parking de la Massada par arrêté MUNICIPAL d'Auzat. Chercher sur le site de la mairie d'Auzat un arrêté de levée. S'il n'existe pas, dire au lecteur, dans la portion, que l'arrêté municipal d'Auzat n'a pas de levée publiée (voire ouvrir une fiche dédiée). S'il existe, l'ajouter en source.
2. **PN des Pyrénées baignade** `réglementation|PN-Pyrénées|baignade-lacs-interdite|2026-06-15` : `verif:` passé au 15/12 sans que le `statut:` ni la chronologie disent ce qui a été relu. Préciser la lecture du 15/12 (ou rétablir la date réelle de vérification).
3. **Drôme Justin** : la source « RAA novembre 2026 » pointe vers l'ancienne arborescence, qui répond désormais 404 (site refondu). Ajouter « page retirée, introuvable (erreur 404) le 15/12/2026 » à son intitulé et reporter la nouvelle adresse dans le référentiel, comme le note la mémoire interne.
4. **Réunion** : le Trou de Fer est à constater le 19/12, au lendemain de l'échéance de la décision ONF n°38/2026.
5. **Brière** : lire les quatre cartes des travaux publiées par le comité 44 et dire au lecteur, en Alternative, s'il existe un tracé de contournement ; vérifier l'état des fermetures de section signalées par Saint-Nazaire Tourisme.
6. **Bizkaia Itsaslur** : cause de la coupure toujours inconnue ; l'avis de la fédération de montagne (bmf-fvm.org) répond 404.
7. **Planay** (point du 13/12) : source unique en 404, clôture recommandée si aucune source vivante n'est trouvée.
8. Points reportés du 13/12, fiches non touchées aujourd'hui : Argelès-Cerbère E12 (arrêtés des mairies, cdrp66.fr), De Doo (source de presse unique), Écrins bivouac (rectificatif n°185-2026), actes à lire (Cortina 401, Pelmo et Staulanza, Cinque Terre, Biellese, Val Grande), Teide, Albères, Plomodiern, Sancy (sévérité à revoir au 19/12), Saint-Just, Malerweg, Ault. Montlouis et GR®21 : arrêtés municipaux toujours non lus. Mâture : arrêté municipal d'Etsaut toujours non trouvé. Moundelhs : mairie de Bielle et ONF non consultés.

## Recommandations (non appliquées)

- **Hautes-Pyrénées feu, PERTINENCE** : régime d'été sans date de fin, communiqué inchangé depuis le 04/09. Je maintiens la recommandation de clôture : lire le recueil des actes du 65 pour y trouver l'abrogation, ou à défaut passer la fiche en INFO pendant l'hiver.
- **Moundelhs, FRAÎCHEUR du statut** : « dernières entrées des 3 et 4 décembre » est repris mot pour mot du 07/12 ; à vérifier au prochain passage.
- Albères, Aude, Écrins GR®54 crues : recommandations du 08/12 inchangées.
- Bizkaia : le titre de la source bizkaia.eus cite le bandeau officiel avec un demi-cadratin (« Pobeña–Kobaron »). C'est une citation présente avant ce matin, laissée telle quelle.

## Corrections appliquées par le vérificateur

Toutes à information constante, d'après le `statut:` du jour ou celui de la veille (git), sans source nouvelle.

- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` (CONCORDANCE) : l'intitulé de la page ONF disait « relue le 07/12/2026 puis le 13/12/2026 » ; il dit désormais « relue le 07/12/2026, le 13/12/2026 puis le 15/12/2026 », comme la chronologie.
- `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE) : l'intitulé de la liste des arrêtés disait « relue le 13/12/2026 » alors que la portion s'appuie sur la lecture du 15/12 ; ajout de « puis le 15/12/2026 ».
- `reglementation|ES-NAV-RIO-ARA-Roncesvalles|fermeture-hivernale-Lepoeder-Ruta-Napoleon|2026-11-01` (CONCORDANCE) : la portion disait le texte officiel absent « au 07/12/2026 » alors que la recherche dédiée du 15/12 est dans le `statut:` ; date portée au 15/12/2026 et entrée du 15/12 ajoutée à la chronologie.
- `reroutage|Aspe-64-Chemin-Mature|eboulement-devie-col-Arras|2026-01-05` (CONCORDANCE, HONNÊTETÉ) : la réécriture du `statut:` ce matin avait fait disparaître deux constats du 07/12 : le site de l'office de tourisme des Pyrénées béarnaises ne mentionne plus la Mâture, et l'annonce d'une réouverture en mars 2026 n'est pas sourcée. Ils sont versés dans la chronologie (MAJ 07/12), avec une entrée MAJ 15/12. L'intitulé de la source pyrenees-bearnaises.com, présentée comme « avertissement de fermeture », précise désormais qu'elle ne mentionne plus la Mâture au 07/12/2026.
- `fermeture|Loire-Atlantique-Briere|GRP-Tour-de-Briere-travaux-passerelles|2026-06-24` (rien ne se perd) : la piste Saint-Nazaire Tourisme (chemin de la Grole, Fossés Blancs ↔ îles de Camer), retirée du `statut:` ce matin sans être versée ailleurs, y est rétablie comme piste.

`python3 site/verif_faits.py` : 8 signalements sur 8 fiches, tous expliqués, aucun fait créé ni perdu à tort.
- « 15 » (Montlouis, Roncesvalles, Mâture, GR®21, Hautes-Pyrénées, Brière) et « 12 » (Brière) : dates de relecture du 15/12/2026.
- « 411 » (Drôme) : recueil n°26-2026-411 du 14/12/2026, lu par la veille et cité en source.
- « 7 » perdu (Bizkaia) : la portion passe de « 7 décembre » à « 15 décembre » ; la relecture du 07/12/2026 reste dans la chronologie.

`python3 site/build_site.py` : OK (QA passée), 81 actives, 90 clôturées, 147 digests. `python3 site/audit_qualite.py` : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 13 fiches, toutes vérifiées le 15/12. Réserve : PN baignade, dont le `statut:` ne dit pas ce qui a été relu le 15/12 (à traiter). |
| 2. Concordance interne | 4 FAIL mineurs corrigés : intitulés de source datés d'une lecture antérieure (Réunion, Bois Noir), portion de Roncesvalles restée au 07/12, constats du 07/12 de la Mâture perdus du `statut:`. Les autres portions sont au 15/12 et concordent avec `statut:` et chronologie. |
| 3. Honnêteté | 1 FAIL corrigé (Mâture : source présentée comme « avertissement de fermeture » qui ne mentionne plus le chemin). 1 FAIL signalé, hors périmètre : Ariège, piste d'un arrêté municipal d'Auzat sans levée publiée, alors que la portion dit le tronçon rouvert. |
| 4. Pertinence | Hautes-Pyrénées feu : clôture recommandée (inchangé). Les 12 autres fiches restent pertinentes : fermetures en vigueur sans levée publiée, régime hivernal en cours (Roncesvalles), réglementation permanente (PN baignade). |
| 5. Sévérité juste | PASS. Les quatre HAUTE reposent sur des actes lus et en vigueur : AP du 31/08/2026 (Ariège), AP du 21/08/2026 (Drôme), arrêté A2026_08_12 (Bois Noir), AP n°2026-2028 et décision ONF n°38/2026 (Réunion). Les 8 autres en MOYENNE, Moundelhs en INFO. |
| 6. Ton | PASS. Aucun jargon de veille dans les champs publics modifiés ; aucun tiret cadratin ni demi-cadratin ajouté dans les sections publiques (seule occurrence : un titre officiel cité, antérieur) ; aucune mention OMW ; GR® bien écrit dans tous les textes rédigés, les graphies « GR10 » ou « GR 123 » ne subsistant que dans des titres de pages citées. |
| 7. Source vivante | PASS sur les HAUTE : les six sources contrôlées répondent 200. FAIL non bloquant : ancienne page RAA de novembre de la Drôme en 404 (source secondaire, à signaler) ; avis bmf-fvm.org de Bizkaia en 404 (non cité en source). |
