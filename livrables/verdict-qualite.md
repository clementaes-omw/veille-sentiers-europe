# Verdict qualité du registre, 2026-12-10

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille. Ce matin, la veille n'a rien créé, changé ni levé : elle a passé `verif:` et `statut:` au 10/12 sur 14 fiches, corrigé le libellé de la source principale de PN Pyrénées (arrêté 2026-45 lu) et ajouté sur Plomodiern le lien vers les archives des actualités FFRandonnée 29. Aucune de ces fiches n'est de ma main. Entrées : livrables/audit-qualite.md du 10/12 (8 constats, 0 bloquant), agent-prompt.md (§ TON, ÉCRITURE, DURÉE DE VIE D'UNE HYPOTHÈSE, MISE À JOUR DU REGISTRE), `git status` et `git diff` du jour, le verdict du 09/12.

Lectures web : 2 lectures de contenu de sources déjà citées (pralognan.com/incendie-le-planay/ ; finistere.ffrandonnee.fr, archives des actualités), plus le code HTTP des 7 sources principales des fiches citées par l'audit pour fraîcheur. Aucune source nouvelle. Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git.

Fiches contrôlées : 10 (les 8 citées par l'audit, plus PN Pyrénées et Plomodiern, retouchées par la veille ce matin). Les 12 autres fiches où seuls `verif:` et `statut:` ont changé ont été lues dans le diff : statuts courts, à l'état du jour, pas de retouche nécessaire.

## À traiter au prochain run (agent de veille)

1. **FRAÎCHEUR, source nouvelle nécessaire, sur 7 fiches citées par l'audit.** Aucun bloquant, toutes en MOYENNE. Pour chacune : relire la source officielle déjà citée (toutes répondent 200), noter la lecture dans `statut:`, passer `verif:` à cette date, ou clôturer.
   - 29 j : GR®21 `reroutage|GR21-Loges-Bénouville|glissement-fermeture|2026-02-17` (mairies des Loges et de Bénouville, comité 76).
   - 27 j : Canigou-Cortalets `refuge|Canigou-Cortalets|fermeture-travaux|2026-05`, Albères `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10`, Aude `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` (pour l'Aude, la page aude.gouv.fr relue le 08/12 suffit à passer `verif:`).
   - 23 j : Écrins GR®54 crues `crue|Écrins-GR54|sentiers-refuges-endommages-crues-27-28-aout|2026-08-27`, Écrins bivouac `réglementation|Écrins|bivouac|2026-06-19`, Mercantour `sentiers|Mercantour|etat-sentiers-2026|2026-05-15`.
   Piriac et Plomodiern, cités hier, sont sortis de la liste : la veille les a relus ce matin.
2. **Planay** `incendie|Savoie-Planay-Pralognan|RD915-refuges-Vanoise|2026-07-07`. J'ai réécrit la validité, qui n'est plus « expirée » mais qui ne dit rien de plus qu'avant : la page de Pralognan (relue le 10/12) annonce toujours « fin novembre » et ne publie ni nouvelle échéance ni fin de chantier. L'audit la signalera de nouveau dans trois jours. Il faut une source nouvelle : actualités du Département (savoie.fr) ou mairie du Planay. Si elle annonce le retour au double sens, clôturer ; si elle ne dit rien d'ici la mi-décembre, envisager la clôture (INFO, hors saison, refuges fermés), en le disant au lecteur.
3. **Plomodiern** `fermeture|Finistere-Plomodiern|GR34-Ty-Mark-Kervijen|2026-09-18` : l'avis est désormais dans les archives de la FFRandonnée 29. À lire : le PDF de l'arrêté n°2026-119 joint à l'avis (date de fin éventuelle), le site de la mairie de Plomodiern.
4. **Sancy** `reglementation|FR-MC-Sancy|…|2026-12-19` : points du 08/12 toujours ouverts. La « Portion concernée » rattache l'interdiction du sommet à l'arrêté municipal n°2023/398, qui ne vise que les pistes. Écrire que c'est l'office de tourisme qui l'annonce, et réexaminer la sévérité à l'entrée en vigueur le 19/12.
5. **Saint-Just** `fermeture|FR-BRE-Ille-et-Vilaine-Saint-Just|GR39-landes-megalithes-incendie|2026-08-15` : l'arrêté ou la décision du Département, ainsi que la date réelle de début de la déviation, restent à trouver.
6. Report des points ouverts, non contrôlés aujourd'hui (fiches non citées par l'audit) : Bizkaia (date de l'avis du 21/09 non sourcée), Réunion (Trou de Fer à constater le 19/12), Bois Noir (clé interne dans Zone (détails)), Malerweg (Schindergraben), Chemin de la Mâture (piste de réouverture), Ault (rubrique des arrêtés de juillet à décembre repérée sur ault.fr mais non lue). Point clos : le libellé de la source de PN Pyrénées, corrigé par la veille ce matin, est conforme.

## Recommandations (non appliquées)

- PERTINENCE, inchangées depuis le 08/12. Albères : clôturer ou recentrer sur les deux arrêtés « jusqu'à nouvel ordre » qui restent (Villelongue-dels-Monts, Cerbère). Aude : recentrer sur la zone brûlée de Ribaute (le `statut:` traite le régime saisonnier comme échu au 30/09). Écrins GR®54 crues : suspension hivernale ou passage en INFO. Planay : voir le point 2.
- Outillage : le seuil de fraîcheur de 12 jours fait du bruit sur les situations durables (Cortalets, Écrins bivouac, Mercantour). La règle « validité expirée » repart à chaque date de relecture écrite dans `validite:` (Planay). Ces décisions sortent de mon périmètre.
- Glenmore : les étiquettes « MAJ jj/mm » de la chronologie restent à harmoniser si la fiche est reprise.

## Corrections appliquées par le vérificateur

- `incendie|Savoie-Planay-Pralognan|RD915-refuges-Vanoise|2026-07-07` (validité expirée, contrôle 1/2). Page pralognan.com relue le 10/12 : rien n'a changé (travaux « du 17 août à fin novembre 2026 », décalables d'une semaine, mêmes créneaux, aucune annonce de fin de chantier ; la dernière mise à jour datée visible sur la page est celle du 23/07). Ce que j'ai modifié :
  - `validite:` : le constat est posé en clair. L'échéance est passée, aucune nouvelle échéance n'est publiée au 10/12/2026 et la fin réelle de l'alternat n'est pas connue.
  - « Portion concernée » : la date de relecture passe du 07/12 au 10/12, le reste n'est pas touché.
  - Chronologie : entrée du 10/12/2026 ajoutée.
  - `statut:` : ramené à l'état courant, avec les pistes à lire.
  - `verif:` : 2026-12-10, puisque la source a été relue.
- `fermeture|Finistere-Plomodiern|GR34-Ty-Mark-Kervijen|2026-09-18` (CONCORDANCE). Ce matin, la veille avait mis à jour `statut:`, `verif:` et la source, mais pas la portion, qui disait encore « toujours publié le 18/11/2026 ». J'ai relu les archives FFRandonnée 29 : l'avis du 18/09 est inchangé (fermeture jusqu'à nouvel ordre sur 1,8 km entre Ty Mark et Kervijen, arrêté municipal joint, document « 2026-119 », déviation de 2,5 km, aucune réouverture).
  - Portion : remise au 10/12/2026.
  - Chronologie : entrée du 10/12/2026 ajoutée.
- `réglementation|PN-Pyrénées|baignade-lacs-interdite|2026-06-15` (mise à jour restée dans `statut:`). La lecture de l'arrêté 2026-45 par la veille n'existait que dans `statut:` et dans la source. Je l'ai versée dans la chronologie, à information constante : arrêté signé à Tarbes le 02/06/2026 sans date de fin, article 1 (baignade, navigation, immersion interdites dans les lacs et laquets du cœur, animaux de compagnie compris), article 2 (dérogations individuelles), actualité du parc du 3 août 2026. La portion était déjà juste.

`python3 site/verif_faits.py` : 2 signalements, tous expliqués. Ce sont des nombres « inventés » repris du `statut:` de la fiche ou de la source déjà citée, aucun fait n'est créé :
- Plomodiern : 10 et 12 (relecture du 10/12), 28 (actualités publiées depuis le 28/09), 119 (arrêté n°2026-119, cité dans `statut:` et nom du document joint à l'avis).
- PN Pyrénées : 02 et 06 (signature du 02/06/2026), 1 et 2 (articles de l'arrêté), 3 (actualité du 3 août), 10 et 12 (lecture du 10/12).

Aucune perte de fait. Planay n'est pas signalé.

`python3 site/build_site.py` : OK (QA passée), 80 actives, 90 clôturées, 143 digests. `python3 site/audit_qualite.py` (lecture seule) : 7 constats, 0 bloquant. Ce sont les 7 FAIL de fraîcheur, qui demandent une source nouvelle. Planay ne figure plus parmi les constats.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | FAIL sur 7 fiches citées (23 à 29 jours). Il faut une source nouvelle, hors de mon périmètre : voir le point 1. Planay : la validité expirée est corrigée en constat clair, et la source a été relue le 10/12. Elle reste à surveiller (point 2). PASS sur PN Pyrénées et Plomodiern (lus le 10/12). |
| 2. Concordance interne | 2 FAIL corrigés. Plomodiern : la portion était restée au 18/11. PN Pyrénées : la lecture de l'arrêté était absente de la chronologie. Planay : la portion et la validité sont alignées sur la relecture du 10/12. |
| 3. Honnêteté | PASS. Planay dit en clair qu'aucune échéance ni fin de chantier n'est publiée. Plomodiern date sa dernière information. Sancy reste en réserve (point 4). |
| 4. Pertinence | Recommandations maintenues pour Albères, Aude et Écrins crues. Planay devient candidate à la clôture si rien n'est publié (point 2). |
| 5. Sévérité juste | PASS. Aucune alerte HAUTE dans le périmètre (7 en MOYENNE, Planay en INFO). Aucune alerte rouge ne repose sur une hypothèse de plus de 14 jours. |
| 6. Ton | PASS sur les textes retouchés : pas de jargon de veille, pas de tiret cadratin ni demi-cadratin, pas d'emoji, un seul gras par portion, GR® dans la prose. Le build ne signale rien de bloquant. |
| 7. Source vivante | Aucune alerte rouge dans le périmètre. Les 7 sources principales des fiches citées pour fraîcheur répondent 200. pralognan.com et les archives FFRandonnée 29 ont été lues. |
