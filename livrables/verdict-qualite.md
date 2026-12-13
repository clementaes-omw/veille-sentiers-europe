# Verdict qualité du registre, 2026-12-13

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Ce matin, la veille a passé `verif:` et `statut:` au 13/12 sur 7 fiches : 4 HAUTE (Ariège GR®10, Drôme Justin, Bois Noir, Réunion), Argelès-Cerbère E12, refuge De Doo et Planay RD915. Elle a remis au 13/12 les dates de relecture des portions, ajouté une entrée du 13/12 dans chaque chronologie, ajouté une source datée au Bois Noir (liste des arrêtés relue le 13/12), constaté la disparition de la page pralognan.com du Planay et réécrit sa portion et sa validité, et écrit le digest du 13/12 (aucune nouveauté).

Entrées : livrables/audit-qualite.md du 13/12 (0 constat, 0 bloquant), agent-prompt.md (§ TON, ÉCRITURE, DURÉE DE VIE D'UNE HYPOTHÈSE, MISE À JOUR DU REGISTRE), `git status` et `git diff` du jour, le verdict du 12/12.

Lectures web : 5 codes HTTP sur des sources déjà citées, aucune source nouvelle.
- pralognan.com/incendie-le-planay/ : 404, ce qui confirme le constat de la veille.
- Page de la mairie de Die (200), liste des arrêtés de ville-argentiere.fr (200), page ONF des sentiers fermés à La Réunion (200), PDF de l'arrêté GR®10 du 31/08/2026 sur bordesuchentein.fr (200).

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git qui écrit.

Fiches contrôlées : 7 (les fiches touchées ce matin).

## À traiter au prochain run (agent de veille)

1. **Planay** `incendie|Savoie-Planay-Pralognan|RD915-refuges-Vanoise|2026-07-07` : la seule source du régime d'alternat (pralognan.com/incendie-le-planay/) répond 404. La fiche ne repose plus sur aucune source en ligne. Chercher une source vivante : savoie.fr (Département, actualités routes), mairie du Planay, inforoute ou page « accès » de l'office de tourisme de Pralognan. Si elle annonce la fin du chantier ou le retour à la double voie, clôturer. Si rien n'est trouvé, voir la recommandation ci-dessous.
2. **Réunion** : le Trou de Fer est à constater le 19/12, au lendemain de l'échéance de la décision ONF n°38/2026 (point reporté du 12/12).
3. **Chronologies** : tenues ce matin sur les 7 fiches, à continuer. Les relectures du 24/11 au 10/12 de l'Ariège et de la Drôme restent à reconstituer depuis l'historique git si la veille le souhaite (point reporté du 12/12).
4. **Argelès-Cerbère E12** : arrêtés des mairies de Cerbère, Banyuls, Argelès et Port-Vendres et page cdrp66.fr toujours non lus (pistes du `statut:`). La dernière confirmation des trois sections de juin date toujours du 10/10/2026.
5. **De Doo** : source unique de presse (il Dolomiti, 03/12). Un avis du propriétaire ou de la commune de San Nicolò di Comelico renforcerait la fiche.
6. Points reportés du 12/12, fiches non touchées aujourd'hui et non contrôlées :
   - Écrins bivouac : vérifier que la mémoire interne et le journal ne gardent pas la date du 26/06 ; ajouter l'arrêté rectificatif n°185-2026 s'il est publié à part ;
   - actes restant à lire : Cortina 401 (ordonnance n°171), Pelmo et Staulanza (ordonnance de Borca di Cadore), Cinque Terre (ordonnance du 586), Biellese (ordonnance n°34, albo de Postua et de Curino), Val Grande (ordonnance de Cossogno n°40) ;
   - Montlouis, GR®21 (Les Loges, Bénouville), Teide (écart du 09/11), Albères (Cerbère, numéro de l'arrêté) ;
   - Plomodiern (arrêté n°2026-119), Sancy (arrêté n°2023/398, sévérité à revoir au 19/12), Saint-Just, Bizkaia, Malerweg, Chemin de la Mâture et Ault.

## Recommandations (non appliquées)

- **Planay, PERTINENCE** : chantier annoncé jusqu'à fin novembre, décalage d'une semaine compris, échéance passée depuis une semaine, et page source retirée. Le retrait de la page ne prouve pas la fin du chantier, et la veille a eu raison de ne pas clôturer sur ce seul indice. Mais une alerte sans aucune source vivante ne se vérifie plus. Je recommande la clôture au prochain passage si aucune source ne confirme un alternat maintenu. La fiche est en INFO, l'enjeu pour le lecteur est faible.
- PERTINENCE, inchangées depuis le 08/12 (fiches non touchées) :
  - Albères : clôturer, ou recentrer sur Villelongue-dels-Monts et Cerbère ;
  - Aude : recentrer sur la zone brûlée de Ribaute ;
  - Écrins GR®54 crues : passer en INFO ou en suspension hivernale.
- Digest du 13/12 : conforme (titre sans tiret, ligne Courrier prévue par le prompt, « Aucune nouveauté depuis le dernier passage du 12/12/2026. 81 alertes actives inchangées. », ni tiret ni emoji).
- Bois Noir : le `statut:` cite « Source rouge datée du 02/12 selon l'audit », alors que l'audit régénéré ce matin ne signale rien. Champ invisible, sans conséquence pour le lecteur ; à simplifier au prochain passage.
- FR-06 : vocabulaire « registre » en « Zone (détails) », toujours à nettoyer (point du 12/12).
- Outillage, inchangé : le seuil de fraîcheur de 12 jours fait du bruit sur les situations durables. Hors de mon périmètre.

## Corrections appliquées par le vérificateur

Toutes à information constante, d'après le `statut:` du jour et un code HTTP vérifié moi-même.

- `incendie|Savoie-Planay-Pralognan|RD915-refuges-Vanoise|2026-07-07` (HONNÊTETÉ, CONCORDANCE, SOURCE) :
  - Portion : la réécriture du matin présentait l'alternat au présent (« y impose depuis le 28/09 »), alors que plus aucune source ne l'atteste. Elle dit désormais « y imposait depuis le 28/09, selon le dernier calendrier publié » et précise qu'aucune source ne dit si l'alternat est toujours appliqué, si le chantier est terminé ou si la double voie est rétablie.
  - Alternative : la consigne « d'après la page d'information de Pralognan » précise que cette page est retirée.
  - Source : le dernier intitulé pralognan.com indique « page retirée, introuvable (erreur 404) le 13/12/2026 », sur le modèle de la page retirée du Bois Noir.
- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` (CONCORDANCE) : l'intitulé de la page ONF disait « relue le 07/12/2026 » ; il dit « relue le 07/12/2026 puis le 13/12/2026 », comme la portion et la chronologie.
- `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` (CONCORDANCE) : l'intitulé de la fiche de l'office de tourisme disait « lu le 30/11/2026 » alors que la portion s'appuie sur la relecture du 13/12 ; ajout de « relu le 13/12/2026 ».

`python3 site/verif_faits.py` : 3 signalements sur 3 fiches, tous expliqués, aucun fait créé ni perdu à tort.
- Argelès-Cerbère et De Doo : « 13 » ajouté, c'est la date de relecture du 13/12 portée ce matin par la veille.
- Planay : « Relue » perdu. Le script lit la majuscule comme un nom propre ; c'est la phrase « Relue le 10/12/2026… » retirée de la portion par la veille. La relecture du 10/12 reste dans la chronologie.

`python3 site/build_site.py` : OK (QA passée), 81 actives, 90 clôturées, 146 digests. `python3 site/audit_qualite.py` (lecture seule) : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 7 fiches, toutes vérifiées le 13/12. |
| 2. Concordance interne | 3 FAIL mineurs corrigés : intitulés de source datés d'une lecture antérieure (Réunion, Argelès-Cerbère), alternative du Planay renvoyant à une page retirée. Les portions des 7 fiches sont au 13/12 et concordent avec `statut:` et chronologie. |
| 3. Honnêteté | 1 FAIL corrigé (Planay : alternat présenté au présent sans source vivante). Les autres fiches disent ce qui n'est pas publié : « aucune levée n'est publiée » (Ariège, Bois Noir), « aucun arrêté de réouverture n'est publié » (Argelès-Cerbère), source unique de presse signalée (De Doo, en `statut:`). |
| 4. Pertinence | Planay : clôture recommandée si aucune source vivante n'est trouvée au prochain passage. Les 6 autres fiches restent pertinentes : fermetures en vigueur sans levée publiée. Recommandations Albères, Aude et Écrins crues maintenues. |
| 5. Sévérité juste | PASS. Les quatre HAUTE reposent sur des actes lus et en vigueur : AP du 31/08/2026 (Ariège), AP du 21/08/2026 (Drôme), arrêté A2026_08_12 (Bois Noir), AP n°2026-2028 (Réunion). Planay et De Doo en INFO, Argelès-Cerbère en MOYENNE. |
| 6. Ton | PASS. Aucun jargon de veille dans les entrées publiques du jour ; ni tiret cadratin ou demi-cadratin ni emoji dans les textes ajoutés ni dans le digest. |
| 7. Source vivante | PASS sur les HAUTE : mairie de Die, liste des arrêtés de L'Argentière-la-Bessée, page ONF Réunion et PDF de l'arrêté GR®10 répondent 200. FAIL non bloquant sur le Planay (INFO) : sa source répond 404, signalée en source et inscrite à traiter au prochain run. |
