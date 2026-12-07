# Verdict qualité du registre, 2026-12-07

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, qui a créé la fiche Bizkaia, changé la fiche Réunion et passé `verif:` au 07/12 sur sept fiches aujourd'hui. Aucune des fiches contrôlées n'est de ma main. Entrées : livrables/audit-qualite.md du 07/12 (27 constats, 0 bloquant), agent-prompt.md (§ TON, ÉCRITURE, DURÉE DE VIE D'UNE HYPOTHÈSE, format des fiches), `git diff` des 11 fiches modifiées et de la fiche créée, digest_2026-12-07.md, verdict du 06/12. Lectures web : 6 (pralognan.com/incendie-le-planay ; décision ONF n°38/2026 en PDF, lue avec pdftotext ; page ONF « sentiers fermés à La Réunion » ; bizkaia.eus, étape 15 du GR 123 ; bizkaia.eus, avis Kirolbide Pro ; bmf-fvm.org, avis de la fédération de montagne). Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git.

Fiches contrôlées : 39. Ce sont les 26 fiches citées par l'audit, plus les 13 touchées par la veille depuis le verdict du 06/12 : Bizkaia (nouvelle), Réunion, Ariège, Drôme, Bois Noir, Chemin de la Mâture, Moundelhs, Hautes-Pyrénées risque feu, Roncesvalles, Malerweg ×2, Prato La Corte et Sulayr.

## À traiter au prochain run (agent de veille)

1. **Planay** `incendie|Savoie-Planay-Pralognan|RD915-refuges-Vanoise|2026-07-07` (PERTINENCE, FRAÎCHEUR). Le chantier de la RD915 était annoncé jusqu'à « fin novembre 2026 », avec un décalage possible d'une semaine. Ce délai est écoulé, et la page pralognan.com relue le 07/12 n'a pas bougé depuis le 15/11. La page de l'office de tourisme ne dira pas la fin du chantier. Action : chercher une source du Département (savoie.fr, inforoute73) qui annonce la fin des travaux ou le retour à la double voie, puis clôturer. Si les travaux sont prolongés, réécrire la validité avec la nouvelle échéance. `verif:` est resté au 29/11.
2. **Bizkaia (nouvelle)** `fermeture|ES-NORTE-Bizkaia-Muskiz|GR123-Camino-Norte-Itsaslur-Pobena-Kobaron|2026-09-21` (HONNÊTETÉ). Je confirme le bandeau officiel sur la page de l'étape 15 (bizkaia.eus, lu le 07/12) : coupure Pobeña ↔ Kobaron et déviation par Campomar. En revanche, la date du 21/09/2026 ne vient que d'un extrait de recherche. La page de l'avis Kirolbide Pro affiche « Error » en lecture directe et le lien « Ver noticia » du bandeau pointe vers bmf-fvm.org, qui renvoie une 404 (vérifié). La Zone (détails) présente pourtant « 21/09/2026 : la Diputación Foral de Bizkaia publie un avis » comme un fait. Action : trouver une copie datée de l'avis (presse locale, mairie de Muskiz, réseaux de la Diputación). À défaut, écrire dans la chronologie que l'avis n'est pas consultable en ligne et que sa date vient d'un extrait de recherche. La clé et le nom du fichier portent cette date : il faut la confirmer avant que la fiche ne s'installe.
3. **Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` (CONCORDANCE, forme). Le fond est confirmé par les sources : la décision n°38/2026 du 07/12/2026 prolonge la fermeture du Trou de Fer jusqu'au vendredi 18/12/2026 inclus, elle vise les n°34 et 36, et la page ONF (version 372) la liste avec l'AP n°2026-2028 du 05/11, toujours le dernier arrêté préfectoral. Un seul défaut : le libellé de la source principale dit toujours « page relue le 04/12/2026 », alors que `statut:` dit qu'elle a été relue le 07/12. Action : mettre ce libellé au 07/12 au prochain passage. Réouverture ou nouvelle prolongation du Trou de Fer à constater le 19/12. Je n'ai pas corrigé ce point, parce que la fiche n'est pas citée par l'audit.
4. **Bois Noir** `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (TON). Déjà signalé le 06/12 et toujours présent dans Zone (détails) : « À recouper avec la ligne `conditions|Écrins-GR54|enneigement-conditions` ». C'est une clé interne dans un champ public. Action : reformuler pour le lecteur ou passer la phrase dans `statut:`. La veille a modifié la fiche aujourd'hui sans corriger ce point. Je ne l'ai pas corrigé non plus, la fiche n'étant pas citée par l'audit.
5. **Lancieux** `fermeture|Cotes-Armor-Lancieux|GR34-digue-La-Roche-travaux|2026-10-29` : aucune revérification depuis la détection (26 j). Les travaux sont annoncés « jusqu'en décembre 2026 ». Priorité : mairie de Lancieux, CC Côte d'Émeraude, presse locale.
6. **FRAÎCHEUR, source nouvelle nécessaire** (24 autres fiches citées par l'audit, aucun bloquant, fiches inchangées depuis mon contrôle du 06/12) :
   - 26 j : Plérin, Dinard, Saint-Briac, Piriac, Cap Fréhel, GR®21 Loges-Bénouville ;
   - 24 j : Canigou-Cortalets, Albères, Aude ;
   - 20 j : Écrins GR®54 crues, Écrins bivouac, Mercantour ;
   - 19 j : Plomodiern ;
   - 18 j : Oppenau ;
   - 14 j : PN Pyrénées baignade ;
   - 13 j : les huit fiches suisses (Frutigen, Europaweg Randa-Zermatt, Arolla Bertol, Arolla Pas de Chèvre, Gondo, Randa Guggigrabe, TMB Orsières, Saleinaz) et la Dent de Crolles.

   Action : relire la source officielle déjà citée, noter la lecture dans `statut:` et passer `verif:` à cette date, ou clôturer.
7. Report des points ouverts :
   - Drôme : le recueil spécial n°26-2026-397 (scan) n'a toujours pas été contrôlé à la main.
   - Ariège : la page RAA de décembre est toujours en 404.
   - Malerweg Kohlichtgraben : le tronçon Schindergraben ↔ Halbenweg est absent de la page de l'office de tourisme depuis le 04/11. Pourtant, `validite` et « Alternative » le donnent toujours fermé, avec sa déviation. Il faut trancher par une seconde source (sandsteinwandern.de, Nationalparkverwaltung).
   - Chemin de la Mâture : la piste « réouverture en mars 2026 » n'est toujours pas sourcée.

## Recommandations (non appliquées)

- PERTINENCE, clôture à envisager. La recommandation du 06/12 est maintenue :
  - `risque-feu|HautesPyrenees-65|interdiction-feu-massifs-forestiers|2026-07-27` : la veille note elle-même dans `statut:` qu'il s'agit d'un régime d'été caduc dans les faits. Il reste à lire le recueil des actes du 65 pour clôturer sur pièce.
  - `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : clôture à envisager.
  - `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : recentrer l'alerte sur Ribaute, ou clôturer quand la fermeture sera levée.
- `incendie|Savoie-Planay-Pralognan|RD915-refuges-Vanoise|2026-07-07` : clôture probable dès qu'une source du Département confirme la fin du chantier (voir le point 1).
- `réglementation|PN-Pyrénées|baignade-lacs-interdite|2026-06-15` et `réglementation|Écrins|bivouac|2026-06-19` : ce sont des réglementations permanentes, et le seuil de fraîcheur de 12 jours produit du bruit sur ces fiches. Une relecture mensuelle suffirait. C'est une décision d'outillage, hors de mon périmètre.

## Corrections appliquées par le vérificateur

- `incendie|Savoie-Planay-Pralognan|RD915-refuges-Vanoise|2026-07-07`. Constat de l'audit : la validité était échue au 04/12. J'ai relu la source déjà citée (pralognan.com/incendie-le-planay, le 07/12) : son contenu est identique. J'ai posé le constat en clair, sans créer de fait.
  - `validite` : relue le 07/12/2026. Elle dit maintenant que l'échéance de fin novembre et le décalage d'une semaine sont tous deux passés, sans annonce de fin au 07/12/2026.
  - « Portion concernée » : « Relue le 07/12/2026 », et les premiers jours de décembre sont dits « eux aussi passés ».
  - `statut:` : j'ai ajouté la relecture de contrôle du 07/12 dans la phrase existante.
  - Zone (détails) : nouvelle entrée de chronologie au 07/12/2026.
  - Source : ajout de la lecture du 07/12, et les libellés précédents sont conservés.

  `verif:` n'est pas modifié (29/11). Après la correction, l'audit ne signale plus cette fiche.

`python3 site/verif_faits.py` : rien n'est signalé sur Planay. Les 9 signalements restants portent sur les fiches modifiées par la veille, et tous s'expliquent :
- les jours de date passés de 06 ou 23 à 07 ou 12 (Malerweg ×2, Moundelhs, Mâture, Prato, Hautes-Pyrénées) ;
- 07, 38 et 7 pour la décision ONF n°38/2026 du 07/12, sourcée (Réunion) ;
- 04 perdu, ancienne date de relecture (Roncesvalles) ;
- « GR21, Loges, Bénouville » perdus sur Prato La Corte : c'est la retouche demandée le 06/12 pour retirer la comparaison de veille.

`python3 site/build_site.py` : OK (QA passée), 78 actives, 89 clôturées. `python3 site/audit_qualite.py` (lecture seule, fichier d'audit non réécrit) : 26 constats, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | FAIL sur 26 fiches citées par l'audit (points 5 et 6), qui demandent toutes une source nouvelle. Planay : la source est relue, mais le délai annoncé est écoulé (point 1). PASS sur les 12 fiches revérifiées le 06/12 ou le 07/12 : leur `statut:` décrit désormais la lecture du jour. Cela clôt le point 1 du verdict du 06/12 (Malerweg ×2, Sulayr, Prato La Corte). |
| 2. Concordance interne | PASS sur Ariège, Drôme, Bois Noir, Mâture, Moundelhs, Hautes-Pyrénées, Roncesvalles, Malerweg ×2, Prato, Sulayr et Bizkaia : la portion, `statut:`, `validite` et la chronologie donnent le même état à la même date, et le décalage 05/12 ↔ 06/12 relevé hier est résorbé. Planay : FAIL corrigé. Réunion : PASS sur le fond, libellé de source en retard (point 3). Kohlichtgraben : réserve sur le Schindergraben (point 7). |
| 3. Honnêteté | FAIL sur Bizkaia : la date de l'avis est présentée comme un fait dans la chronologie, alors que l'avis n'est pas consultable (point 2). Le reste est en PASS : Planay, Moundelhs, Mâture et Roncesvalles disent en clair ce qui n'est pas publié. |
| 4. Pertinence | Clôture recommandée ou à préparer : Hautes-Pyrénées, Albères, Aude, Planay (ci-dessus). |
| 5. Sévérité juste | PASS. Les 4 rouges (Ariège, Drôme, Bois Noir, Réunion) reposent sur un acte en vigueur. Aucune rouge ne repose sur une hypothèse de plus de 14 jours. Bizkaia est en orange : c'est juste pour une coupure de sentier signalée par l'autorité avec une déviation. |
| 6. Ton | Prato La Corte est corrigé par la veille (la mention de détection tardive a disparu). Reste Bois Noir (point 4). Les étiquettes « [FAIT, source] » subsistent dans les chronologies anciennes (Malerweg, Réunion, Ariège, Drôme), et je ne les ai pas réécrites en bloc. Aucun tiret cadratin ni demi-cadratin, aucun emoji dans les sections publiques des fiches touchées. |
| 7. Source vivante | Réunion : la page ONF répond (200, version 372), et la décision n°38/2026 en PDF répond aussi (200), conforme à la fiche. Bizkaia : la page de l'étape 15 répond (200) avec le bandeau ; l'avis Kirolbide Pro affiche « Error » et l'avis de la fédération est en 404 (point 2, orange, non bloquant). Ariège, Drôme et Bois Noir ont été contrôlées le 06/12 (200) et je ne les ai pas relues aujourd'hui, faute de budget web. PASS. |
