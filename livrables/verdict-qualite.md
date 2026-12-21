# Verdict qualité du registre, 2026-12-21

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour ne signale aucune nouveauté, aucun changement et aucune levée, pour 80 alertes actives. La veille a reconduit les six alertes rouges (Ariège GR®10, Drôme Justin, Bois Noir, Réunion, Ault, Sancy), chacune avec `verif:` et `statut:` au 21/12. Elle a aussi relu les six fiches du lot du lundi : Muskiz GR®123, Roncesvalles, chemin de la Mâture, baignade dans le PN des Pyrénées, Moundelhs et l'interdiction du feu dans les Hautes-Pyrénées. Elle a traité trois points de mon verdict du 20/12 : n°1 (Auzat), n°3 (Bois Noir, arrêté A2026_09_30) et n°5 (Sancy, « dates à confirmer »). Aucune fiche n'a été créée ni clôturée.

Entrées : livrables/audit-qualite.md du 21/12 (2 constats de fraîcheur, 0 bloquant), `git diff` du jour (12 fiches), verdict du 20/12, digest du 21/12.

Lectures web : 9 sur un budget de 10, toutes sur des sources déjà citées dans les fiches. Je n'ai consulté aucune source nouvelle.
- Liste des arrêtés de ville-argentiere.fr : 200. Pour le Bois Noir, elle ne porte que le lien « arrêté interdisant toute circulation Bois Noir - incendie », daté du 20/07/2026 et qui pointe vers le fichier A2026-07-19. L'arrêté A2026_08_12 du 15/08 n'est pas dans la liste. Les derniers dépôts sont A2026_12_10 à 12, mis en ligne le 10/12, et la liste ne porte aucune levée. L'arrêté du 21/09/2026 (rocher de Beauregard) y figure.
- PDF de l'arrêté A2026_08_12 : 200 (application/pdf). Il est donc toujours en ligne.
- sancy.com, « État des chemins » : 200, page toujours mise à jour le 15/12. Elle interdit l'accès au Mont-Dore « durant l'ouverture du domaine skiable […], soit du 19/12/2026 au 21/03/2027 ». À Super-Besse, l'interdiction court du 19/12/2026 au 21/03/2027 sur tout le domaine, sans autre condition.
- Liste des arrêtés d'ault.fr : 200, page modifiée le 18/12. En tête, le n°262B/2026 du 15/12, puis le n°281/2026 du 14/12. Aucun arrêté nouveau ; le n°276/2026 est toujours listé.
- Page de l'ONF sur les sentiers fermés à La Réunion : 200, version 373. La décision n°39/2026 est la dernière, et l'AP n°2026-2028 le dernier arrêté.
- RAA de décembre de l'Ariège : 200. Les recueils vont du n°187 au n°194 ; aucun après le n°194.
- Page de la mairie de Die : 200, modifiée le 27/08/2026. L'arrêté du 21/08/2026 y est toujours présenté, sans levée.
- Page bizkaia.eus de l'étape 15 du GR®123 : 200. Le bandeau sur la coupure Pobeña ↔ Kobaron et la déviation par Campomar est toujours affiché.
- Communiqué de hautes-pyrenees.gouv.fr : 200, toujours « Mis à jour le 04/09/2026 ».

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code et je n'ai fait aucune opération git qui écrit. Je n'ai pas touché la fiche incendie Etsaut / pas d'Ourtasse, que modifie la PR n°201.

Fiches contrôlées : 12 (les 12 fiches modifiées ce matin), plus les 2 fiches de l'audit (sans y toucher) et le digest.

## À traiter au prochain run (agent de veille)

1. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` (FRAÎCHEUR, constat de l'audit) : dernière vérification il y a 13 jours, pour un seuil de 12 jours (sévérité moyenne). Action : relire la source citée et dater la relecture au `statut:` et dans la portion.
2. **Lot GR®65** `reroutage|Lot-Cieurac-Flaujac-Poujols|GR65-devie-incendie|2026-07-25` (FRAÎCHEUR, constat de l'audit) : même constat, même action.
3. **Bois Noir** `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE, entrée de chronologie corrigée par moi) : les entrées du 19, du 20 et du 21/12 disaient que l'arrêté du 15/08 « figure toujours dans la liste des arrêtés de la mairie ». C'est faux : la liste ne porte que l'arrêté du 20/07 (fichier A2026-07-19). Action : ne plus l'écrire. Si l'arrêté du 20/07 sert encore, dire au lecteur lequel des deux textes est en vigueur. L'entrée « MAJ 11/12 » date du 10/12 les arrêtés A2026_12_10 à 12, alors qu'ils sont des 07/12 et 12/12 et ont été mis en ligne le 10/12. La portion est juste.
4. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : le point n°1 du 20/12 est soldé (la rubrique « Publications » d'auzat.fr ne contient aucun arrêté). L'agence de tourisme (ADT) reste la seule source de la fermeture de la Massada, et le `statut:` ne dit pas si sa page a été relue le 21/12. Action : relire la page de l'ADT et l'inscrire au `statut:`. Si l'ADT finit par retirer la mention, il faudra retirer la fermeture d'Auzat de la `validite:` et de la portion.
5. **Hautes-Pyrénées, interdiction du feu** `risque-feu|HautesPyrenees-65|interdiction-feu-massifs-forestiers|2026-07-27` (HONNÊTETÉ, corrigé par moi) : le recueil des actes du 65 n'a toujours pas été consulté. Action : le parcourir depuis août pour trouver un arrêté d'abrogation, puis clôturer ou maintenir la fiche.
6. **Chemin de la Mâture** `reroutage|Aspe-64-Chemin-Mature|eboulement-devie-col-Arras|2026-01-05` (HONNÊTETÉ, réserve) : la portion affirme une fermeture « par arrêté municipal », mais le `statut:` dit que cet arrêté n'a jamais été trouvé. Action : indiquer quelle source parle d'un arrêté municipal (refuges.info ou la FFRandonnée), ou écrire en clair qu'aucun arrêté n'est publié en ligne.
7. **Sancy** : le point n°5 du 20/12 est soldé. La mention « Dates à confirmer » se trouve sur la fiche de la station du Mont-Dore, pas sur la page des chemins. L'ouverture effective du domaine du Mont-Dore n'est toujours pas confirmée par une source lue : à établir au prochain passage.
8. **Réunion** : constater le 25/12 l'état du Trou de Fer, après l'échéance de la décision n°39/2026 (inchangé).
9. **Moundelhs, Roncesvalles, baignade, Mâture, Hautes-Pyrénées** : ces fiches n'ont pas d'entrée de chronologie datée du 21/12. Ce n'est pas bloquant. Pour Moundelhs, la dernière entrée date du 23/11 : ajouter une entrée qui résume les relectures de décembre.
10. Points reportés du 20/12, fiches non touchées aujourd'hui :
    - les dix fiches suisses (relecture du flux à écrire au `statut:`) ;
    - Saint-Maurice : échéance au 31/12 ;
    - Sierra Nevada : chronologie à compléter ;
    - Biellese/Coggiola, Fontainebleau, Teide, TANAP, Malerweg, Silvretta, Oppenau, Obersteinbach, Glashütte, Cap Fréhel, Lancieux, Piriac, Amroth, Brière, et la liste du 15/12.

## Recommandations (non appliquées)

- **Hautes-Pyrénées, interdiction du feu, PERTINENCE** : clôture recommandée (inchangé). C'est un régime d'été qui n'a plus d'effet en décembre. Il faut une abrogation lue, ou à défaut une clôture motivée par la saison.
- **Moundelhs, PERTINENCE** : la fiche est en INFO, avec un avis du 09/07 jamais mis à jour en cinq mois. Une clôture motivée est à envisager si la mairie de Bielle ou l'ONF ne confirment pas que le chantier se poursuit (inchangé).
- **Sancy, SÉVÉRITÉ** : la HAUTE est juste. L'interdiction sur tout le domaine de Super-Besse est datée sans condition (du 19/12/2026 au 21/03/2027), ce qui lève ma réserve du 20/12 pour cette partie. Pour le Mont-Dore, l'interdiction reste subordonnée à l'ouverture du domaine.
- Recommandations antérieures, inchangées : Teide, Oppenau, Obersteinbach, Piriac, Albères, Aude, Écrins GR®54 crues, Finistère érosion.

## Corrections appliquées par le vérificateur

Toutes ont été faites à information constante, d'après le `statut:` de la fiche ou mes relectures des sources déjà citées. Je n'ai ajouté aucun fait nouveau.

- `fermeture|ES-NORTE-Bizkaia-Muskiz|GR123-Camino-Norte-Itsaslur-Pobena-Kobaron|2026-09-21` (CONCORDANCE) :
  - La portion disait l'avis « toujours affiché le 15 décembre », alors que la `validite:` et le `statut:` sont au 21/12. Je l'ai portée au 21/12.
  - J'ai ajouté l'entrée de chronologie du 21/12, reprise du `statut:`.
  - J'ai ajouté la relecture du 21/12 à l'intitulé de la source bizkaia.eus.
- `fermeture|FR-EST-Somme-Ault|GR120-falaise-centre-bourg-bois-de-cise-glissement|2026-11-26` (CONCORDANCE) :
  - La `validite:` était encore au 20/12 ; je l'ai portée au 21/12.
  - L'arrêté n°262B/2026 du 15/12 (stationnement), lu par la veille et cité au `statut:`, est ajouté à la `validite:` et à la portion. Le point n°2 du 20/12 est soldé.
  - J'ai ajouté la relecture du 21/12 à l'intitulé de la liste des arrêtés.
- `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE avec la source) :
  - Les entrées de chronologie du 19, du 20 et du 21/12 sont réécrites : l'arrêté du 15/08 est « toujours en ligne sur le site de la mairie » (PDF lu, 200), mais il n'est pas « dans la liste ».
  - L'entrée du 21/12 reprend du `statut:` le constat sur l'arrêté du 21/09 (rocher de Beauregard), sans rapport avec le Bois Noir.
  - J'ai ajouté la relecture du 21/12 à l'intitulé de la liste.
- `risque-feu|HautesPyrenees-65|interdiction-feu-massifs-forestiers|2026-07-27` (HONNÊTETÉ) : la portion affirmait que « la préfecture n'a publié ni arrêté d'abrogation ». Or le `statut:` dit que le recueil des actes n'a pas été consulté. La phrase dit désormais qu'aucun arrêté d'abrogation n'a été trouvé, que la page du communiqué n'annonce pas la fin des mesures et que le recueil n'a pas été vérifié.
- `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (traçabilité) :
  - J'ai ajouté la relecture du 21/12 à l'intitulé de la liste des RAA de décembre.
  - J'ai ajouté la source « Commune d'Auzat, rubrique Publications (lue le 21/12/2026) », que la veille cite au `statut:`.
- `incendie|Drome-Justin-Die|foret-fermee|2026-07-02`, `reglementation|FR-MC-Sancy|…|2026-12-19` et `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` (traçabilité) : j'ai ajouté la relecture du 21/12 aux intitulés des sources relues, comme l'écrivent les `statut:`.

`python3 site/verif_faits.py` : 6 signalements sur 12 fiches, tous expliqués. Aucun fait n'est créé ni perdu à tort.
- « 21 » inventé (Moundelhs, Roncesvalles, Mâture, Hautes-Pyrénées) et « 15 » perdu (Hautes-Pyrénées) : la veille a porté la date de relecture de la portion du 15/12 au 21/12, comme l'écrit le `statut:`.
- Ault, « 15, 21, 262 » inventés : ce sont le 21/12 et l'arrêté n°262B/2026 du 15/12, tous deux au `statut:` et vus sur la liste d'ault.fr.

`python3 site/build_site.py` : OK (QA passée), 80 actives, 92 clôturées, 153 digests. `python3 site/audit_qualite.py`, relancé après mes corrections sans réécrire le rapport : 2 constats de fraîcheur (Chartreuse et Lot, fiches non touchées), 0 constat carte, 0 bloquant.

Digest du 21/12, contrôlé : titre à la bonne forme, aucun tiret cadratin ni emoji. Le compte de 80 actives correspond au build. Aucune correction.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 12 fiches du jour, toutes relues le 21/12 avec relecture écrite au `statut:`. FAIL non corrigeable par moi sur Chartreuse et le Lot GR®65 (13 jours pour un seuil de 12 jours, points n°1 et n°2). |
| 2. Concordance interne | 3 FAIL corrigés : Muskiz (portion au 15/12), Ault (`validite:` au 20/12, n°262B absent), Bois Noir (chronologie démentie par la liste communale). Ariège, Drôme, Réunion, Sancy, Roncesvalles, Moundelhs, baignade, Mâture : PASS. |
| 3. Honnêteté | 1 FAIL corrigé : Hautes-Pyrénées (absence d'abrogation affirmée sans que le recueil ait été lu). Réserve : Mâture (« par arrêté municipal » non sourcé, point n°6). Ariège, Ault, Bois Noir, Roncesvalles : ces fiches disent clairement ce qui n'est pas publié. |
| 4. Pertinence | FAIL (recommandation) : Hautes-Pyrénées, interdiction du feu, clôture recommandée. Réserve : Moundelhs. Les autres fiches : PASS. |
| 5. Sévérité juste | PASS sur les six HAUTE, adossées à des actes ou à une interdiction publiée et en vigueur : AP du 31/08 (Ariège), AP du 21/08 (Drôme), A2026_08_12 (Bois Noir), AP n°2026-2028 et décision n°39/2026 (Réunion), n°276/2026 (Ault), page de l'office et arrêté n°2023/398 (Sancy). Les MOYENNE et l'INFO du lot du lundi : PASS. |
| 6. Ton | PASS. Aucun jargon de veille dans les portions, GR® bien écrit, aucun tiret cadratin ni emoji dans les champs touchés. |
| 7. Source vivante | PASS. Les sources des six HAUTE répondent 200 et portent l'information annoncée, ainsi que bizkaia.eus et le communiqué des Hautes-Pyrénées. |
