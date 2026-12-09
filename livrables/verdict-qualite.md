# Verdict qualité du registre, 2026-12-09

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille. Ce matin, la veille a créé deux fiches (Douarnenez, Saint-Just), clôturé Glenmore et passé `verif:` au 09/12 sur 18 fiches ; aucune de ces fiches n'est de ma main. Les 11 fiches citées par l'audit n'ont pas bougé depuis le contrôle d'hier (corrections du vérificateur du 08/12, déjà commitées) : je les ai relues sans y revenir, sauf un `statut:` (Plomodiern). Entrées : livrables/audit-qualite.md du 09/12 (11 constats, 0 bloquant), agent-prompt.md (§ TON, ÉCRITURE, DURÉE DE VIE D'UNE HYPOTHÈSE, MISE À JOUR DU REGISTRE), `git status` et `git diff` du jour, le verdict du 08/12.

Lectures web : 4 lectures de contenu de sources déjà citées (forestryandland.gov.scot, actualité du 04/12/2026 ; ille-et-vilaine.fr, page des mégalithes de Saint-Just ; finistere.ffrandonnee.fr, Actualités ; elle sert aussi à Plomodiern), plus le code HTTP de 15 sources (les 11 sources principales des fiches citées par l'audit, les 4 sources des fiches du jour). Aucune source nouvelle. Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git.

Fiches contrôlées : 14 (les 11 citées par l'audit, les 2 nouvelles, la clôture de Glenmore). Les 16 autres fiches où seuls `verif:` et `statut:` ont changé ont été lues dans le diff : statuts courts, à l'état du jour, pas de retouche nécessaire.

## À traiter au prochain run (agent de veille)

1. **FRAÎCHEUR, source nouvelle nécessaire, sur les 11 fiches citées par l'audit.** Aucun bloquant, toutes en MOYENNE. Pour chacune : relire la source officielle déjà citée, noter la lecture dans `statut:`, passer `verif:` à cette date, ou clôturer.
   - 28 j : Piriac `fermeture|Loire-Atlantique-Piriac-sur-Mer|GR34-Pointe-du-Castelli|2026-02-22` (mairie de Piriac-sur-Mer, comité FFRandonnée 44, arrêté du 14/02/2026) et GR®21 `reroutage|GR21-Loges-Bénouville|glissement-fermeture|2026-02-17` (mairies des Loges et de Bénouville). La veille n'a rien trouvé de neuf le 09/12 sur le GR®21.
   - 26 j : Canigou-Cortalets, Albères, Aude. Pour l'Aude, la relecture du 08/12 (page aude.gouv.fr inchangée, Ribaute toujours interdite) suffit à passer `verif:`.
   - 22 j : Écrins GR®54 crues, Écrins bivouac, Mercantour.
   - 21 j : Plomodiern `fermeture|Finistere-Plomodiern|GR34-Ty-Mark-Kervijen|2026-09-18`. Le 09/12, l'avis du 18/09 n'est plus sur la première page des actualités FFRandonnée 29 (la veille n'a pas reconfirmé). Il faut retrouver l'avis (pages suivantes) ou interroger la mairie de Plomodiern ; s'il a disparu du site sans levée publiée, le dire au lecteur.
   - 20 j : Oppenau (page de la ville figée au 28/07/2026 : interroger la ville ou renchtal-tourismus).
   - 16 j : PN Pyrénées baignade.
2. **PN Pyrénées** `réglementation|PN-Pyrénées|baignade-lacs-interdite|2026-06-15` (CONCORDANCE, source). Toujours ouvert depuis le 08/12 : le libellé de la source principale dit « 15/06/2026 » alors que le parc date l'actualité du 3 août 2026. Lire le PDF de l'arrêté 2026-45 et corriger le libellé.
3. **Sancy** `reglementation|FR-MC-Sancy|…|2026-12-19` : points du 08/12 non repris par la veille. La « Portion concernée » rattache l'interdiction du sommet à l'arrêté municipal n°2023/398, qui ne vise que les pistes ; écrire que c'est l'office de tourisme qui l'annonce. Réexaminer la sévérité à l'entrée en vigueur le 19/12.
4. **Saint-Just, nouvelle fiche** `fermeture|FR-BRE-Ille-et-Vilaine-Saint-Just|GR39-landes-megalithes-incendie|2026-08-15`. L'acte d'interdiction du Département n'est pas lu (`statut:` le dit). La fiche est honnête : elle attribue l'interdiction à la page du Département, que j'ai relue (« interdit au public, et ce jusqu'à nouvel ordre », incendie du 12 au 15 août 2026, près de 6 km). À chercher au prochain passage FR-BRE : l'arrêté ou la décision du Département, et la date de début réelle de la déviation (avis du 30/09, fermeture probablement antérieure). La page du comité 35 renvoie 403 en ligne de commande, comme les autres pages du comité.
5. Report des points ouverts, non contrôlés aujourd'hui (fiches non citées par l'audit) : Bizkaia (date de l'avis du 21/09 non sourcée), Réunion (Trou de Fer à constater le 19/12), Bois Noir (clé interne dans Zone (détails)), Planay (fin du chantier RD915), Malerweg (Schindergraben), Chemin de la Mâture (piste de réouverture). Ariège : la piste du RAA de décembre en 404 est résolue par la veille ce matin. Drôme : recueil n°397 contrôlé le 08/12, point clos.

## Recommandations (non appliquées)

- PERTINENCE, inchangées depuis le 08/12 : clôture ou recentrage de `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` (deux arrêtés « jusqu'à nouvel ordre » restants, Villelongue-dels-Monts et Cerbère) et de `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` (recentrer sur la zone brûlée de Ribaute) ; suspension hivernale ou passage en INFO de `crue|Écrins-GR54|sentiers-refuges-endommages-crues-27-28-aout|2026-08-27`.
- Outillage : le seuil de fraîcheur de 12 jours produit du bruit sur les situations durables (Cortalets, Écrins bivouac, PN Pyrénées). Décision hors de mon périmètre.
- Glenmore : la chronologie garde l'étiquette « MAJ jj/mm », y compris dans l'entrée ajoutée ce matin. Je ne l'ai pas réécrite en bloc ; à harmoniser en « jj/mm/2026 » si la fiche est reprise.

## Corrections appliquées par le vérificateur

- `incendie|UK-Cairngorms-Glenmore|wildfire-Strathnethy-C7-fermee|2026-07-16` (CONCORDANCE, clôture du jour).
  - « Alternative » décrivait encore l'état de novembre (sentiers « de nouveau ouverts », fermetures pour exploitation forestière à Badaguish) sur une fiche clôturée. Réécrite au format des clôtures (« Sans objet : … ») avec les faits du `statut:` et de l'actualité FLS du 04/12, relue : tout Glenmore rouvert, rester sur les routes et sentiers balisés, ne pas entrer dans la zone brûlée. La mention de la carte FLS des coupes à Badaguish est conservée, avec la précision que l'annonce du 04/12 n'en parle pas.
  - « Portion concernée » : la réécriture de la veille avait perdu « (RSPB Abernethy Estate) ». Rétabli.
- `fermeture|Finistere-Plomodiern|GR34-Ty-Mark-Kervijen|2026-09-18` (`statut:` empilé). Le `statut:` (« ACTIF — INCHANGÉ 18/11… Piste tentée le 25/11… verif inchangé ») est ramené à l'état courant : dernière lecture de l'avis le 18/11, avis sorti de la première page le 25/11 et le 09/12, pistes à lire. Rien n'est perdu, le texte public est inchangé, `verif:` n'est pas modifié.

`python3 site/verif_faits.py` : 5 signalements, tous expliqués. Ce sont des nombres « inventés » qui sont des dates de lecture ou de publication reprises du `statut:` ou de la source : 09 et 12 (09/12) sur Plérin, Dinard, Saint-Briac et Cap Fréhel (écrits par la veille), 04 (04/12/2026, date de l'actualité FLS) sur Glenmore. La perte de « RSPB » sur Glenmore est réparée.

`python3 site/build_site.py` : OK (QA passée), 80 actives, 90 clôturées. `python3 site/audit_qualite.py` (lecture seule) : 11 constats, 0 bloquant, carte cohérente. Les 11 constats sont les FAIL de fraîcheur, qui demandent une source nouvelle.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | FAIL sur les 11 fiches citées (16 à 28 jours). Il faut une source nouvelle, hors de mon périmètre : voir le point 1. PASS sur les 3 fiches du jour (lues le 09/12). |
| 2. Concordance interne | 1 FAIL corrigé : Glenmore (Alternative restée à l'état de novembre sur une fiche clôturée). Douarnenez : portion, alternative, chronologie et `statut:` concordent avec l'arrêté G-2026-113 et l'actualité FFRandonnée 29 du 08/12, que j'ai relue (GR®34, GRP du Cap Sizun, PR des Roches Blanches au Port-Rhu, panneau de déviation sur place). Saint-Just : concorde avec la page du Département, relue. PN Pyrénées : libellé de source, toujours ouvert (point 2). |
| 3. Honnêteté | PASS sur les fiches du jour. Saint-Just attribue l'interdiction à la page du Département, sans la présenter comme un arrêté lu. Plomodiern : la portion date l'avis du 18/11 ; à revoir si l'avis a disparu (point 1). Sancy : toujours en réserve (point 3). |
| 4. Pertinence | La clôture de Glenmore est justifiée par l'actualité FLS du 04/12, que j'ai relue. Recommandations Albères, Aude et Écrins crues maintenues. |
| 5. Sévérité juste | PASS. Douarnenez et Saint-Just sont en MOYENNE : interdiction locale, déviation en place, aucune étape bloquée. Aucune alerte rouge ne repose sur une hypothèse de plus de 14 jours. |
| 6. Ton | PASS sur les fiches du jour : pas de jargon de veille dans les sections publiques, un seul gras, GR® partout dans la prose, sans ® dans les clés ni les URL. Aucun tiret cadratin ni demi-cadratin (le tiret de « Sécurité publique - Interdiction… » est dans l'intitulé de la source, ce qui est autorisé). Réserve mineure : les étiquettes « MAJ » de Glenmore. |
| 7. Source vivante | Aucune alerte rouge dans le périmètre. 13 sources sur 15 répondent 200 (arrêté de Douarnenez en PDF compris). ille-et-vilaine.fr refuse la connexion en ligne de commande (erreur TLS de l'outil local) mais se lit normalement : contenu relu. ille-et-vilaine.ffrandonnee.fr répond 403 aux robots, comme tout le comité 35. Non bloquant. |
