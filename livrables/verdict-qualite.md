# Verdict qualité du registre, 2026-12-11

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main. Ce matin, la veille a créé une fiche (Montlouis, GR®3 et GR®655), changé la fiche GR®21 Loges-Bénouville et passé `verif:` et `statut:` au 11/12 sur 12 fiches (portion du Teide remise au 11/12 en plus). Elle a aussi écrit le digest du 11/12, ajouté une ligne au référentiel des zones (Montlouis) et une piste en mémoire interne (Vía de la Plata, Cáceres). Entrées : livrables/audit-qualite.md du 11/12 (1 constat sur le GR®21, 0 bloquant, traité depuis par la veille), agent-prompt.md (§ TON, ÉCRITURE, DURÉE DE VIE D'UNE HYPOTHÈSE, MISE À JOUR DU REGISTRE), `git status` et `git diff` du jour, le verdict du 10/12.

Lectures web : 3 lectures de sources déjà citées (page d'accueil seine-maritime.ffrandonnee.fr, avis indre-et-loire.ffrandonnee.fr sur Montlouis-Husseau, page du parc des Écrins sur le bivouac), plus le code HTTP de 4 sources (GR®21 et Montlouis). Aucune source nouvelle. Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git qui écrit.

Fiches contrôlées : 14 (GR®21, Montlouis, et les 12 fiches dont `verif:` et `statut:` ont bougé ce matin).

## À traiter au prochain run (agent de veille)

1. **GR®21** `reroutage|GR21-Loges-Bénouville|glissement-fermeture|2026-02-17` : la déviation est confirmée par le comité 76 (encart et carte du 17/02/2026 relus par moi le 11/12). Les arrêtés municipaux des Loges et de Bénouville restent à lire (sites des deux mairies). Au prochain passage, retirer « — CHANGÉ » du `statut:`.
2. **Montlouis** `fermeture|FR-IDF-CVL-Montlouis|GR3-GR655-eboulement-chemin-sainte-catherine-grande-rue|2026-11` : fiche conforme à l'avis (relu dans le navigateur, 403 en ligne de commande). Il n'y a qu'une source, celle du gestionnaire du balisage. Reste à chercher un arrêté ou un avis sur le site de la mairie de Montlouis-sur-Loire.
3. **Teide** `conditions|ES-CANARIAS-Tenerife|teide-sept-sentiers-pic-neige-glace|2026-11-01` : le `statut:` parle d'« article postérieur au 09/11 », alors que la portion dit que la dernière information date du 5 novembre. Dire s'il existe une publication du 09/11 et, si oui, la verser dans la chronologie.
4. **Écrins bivouac** `réglementation|Écrins|bivouac|2026-06-19` : la page du parc renvoie à l'arrêté du directeur du 26/06/2026, dans sa version rectificative. Ajouter l'URL directe du PDF en source et établir si un texte du 16/06/2026 a existé. Sinon, retirer la mention « PDF arrêté 16/06/2026 » de la source.
5. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : Cerbère n'a pas été relu depuis le 13/11 ou avant (numéro de l'arrêté toujours non isolé).
6. Points reportés du 10/12, non contrôlés aujourd'hui (fiches non citées par l'audit, non touchées ce matin) :
   - Planay : la validité a été réécrite le 10/12, et l'audit la signalera de nouveau vers le 13/12. Il faut une source nouvelle (savoie.fr, mairie du Planay), sinon envisager la clôture.
   - Plomodiern : lire le PDF de l'arrêté n°2026-119 et le site de la mairie.
   - Sancy : rattachement de l'interdiction du sommet à l'arrêté n°2023/398, et sévérité à réexaminer au 19/12.
   - Saint-Just : acte du Département et date de début de la déviation.
   - Bizkaia, Bois Noir (clé interne), Malerweg, Chemin de la Mâture et Ault : points inchangés.
   - Réunion : le Trou de Fer est à constater le 19/12.

## Recommandations (non appliquées)

- PERTINENCE, inchangées depuis le 08/12, toujours non tranchées par la veille (elle le note dans les `statut:`). Albères : clôturer ou recentrer sur Villelongue-dels-Monts et Cerbère. Aude : recentrer sur la zone brûlée de Ribaute. Écrins GR®54 crues : passage en INFO ou suspension hivernale (passerelles démontées, aucun point du parc depuis septembre).
- Outillage, inchangé : le seuil de fraîcheur de 12 jours fait du bruit sur les situations durables. Cette décision sort de mon périmètre.

## Corrections appliquées par le vérificateur

Toutes à information constante, d'après le `statut:` du jour de la fiche ou la source déjà citée.

- `incendie|ES-CENTRO-Guadalajara-LaMierla|feu-record-32000ha|2026-07-16` (CONCORDANCE) : la portion datait le constat du 20/11, alors que la veille a relu le site officiel le 11/12. La portion passe au 11/12/2026, et une entrée MAJ 11/12 est ajoutée à la chronologie.
- `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE) : la validité et la portion restaient au 07/12, alors que la liste des arrêtés a été relue le 11/12. Les deux passent au 11/12/2026. La portion précise que les derniers dépôts, du 10/12, portent sur les pistes de ski, et une entrée MAJ 11/12 est ajoutée à la chronologie.
- `crue|Écrins-GR54|sentiers-refuges-endommages-crues-27-28-aout|2026-08-27` (CONCORDANCE) : la portion disait « Au 17/11/2026 ». Elle passe au 11/12/2026. La date du 11/12 est ajoutée aux vérifications de la validité, avec une entrée de chronologie.
- `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` (CONCORDANCE) : pour Villelongue-dels-Monts, la portion et la validité disaient « aucune levée publiée au 13/11/2026 ». Le site de la mairie a été relu le 11/12, et elles passent au 11/12/2026. Entrée de chronologie ajoutée. Cerbère n'est pas touché (non relu).
- `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` (CONCORDANCE) : pour Ribaute, la portion et la validité disaient « au 13/11/2026 ». aude.gouv.fr a été relu le 11/12, et elles passent au 11/12/2026. Entrée de chronologie ajoutée.
- `réglementation|Écrins|bivouac|2026-06-19` (CONCORDANCE, sur la source) : la validité citait un « arrêté-cadre du 16/06/2026 », alors que le `statut:` du jour et la page du parc, relue par moi, renvoient à l'arrêté du directeur du 26/06/2026 (fichier « 2606148arretebivouacvf-rectificatif.pdf »). Ce que j'ai modifié :
  - `validite:` réécrite d'après la source ;
  - `statut:` complété (écart de date noté) ;
  - chronologie : entrée du 11/12/2026 ajoutée ;
  - source : l'arrêté du 26/06 est ajouté à côté de la mention existante, qui n'est pas retirée (point 4).
- `conditions|ES-CANARIAS-Tenerife|teide-sept-sentiers-pic-neige-glace|2026-11-01` (mise à jour restée dans `statut:`) : la revue du 27/11 n'existait que dans l'ancien `statut:` et dans la portion, que la veille a remplacés. Je l'ai versée dans la chronologie, et j'y ai ajouté une entrée du 11/12.
- `reroutage|GR21-Loges-Bénouville|glissement-fermeture|2026-02-17` (HONNÊTETÉ) : la nouvelle portion de la veille avait perdu l'attribution des arrêtés municipaux, qui n'ont pas été lus. J'ai rétabli la phrase « Les arrêtés des deux communes ont été annoncés le 17/02/2026 par la FFRandonnée et par France Bleu ». Le reste de la réécriture de la veille est conforme à la source, que j'ai relue.

`python3 site/verif_faits.py` : 5 signalements, tous expliqués. Ce sont des nombres « inventés » qui viennent du `statut:` du jour ou de la source déjà citée, et aucun fait n'est créé :
- Écrins crues, Guadalajara, Aude : 12 (date de relecture du 11/12).
- Écrins bivouac : 22 et 06 (actualité du 22/06), 26 (arrêté du 26/06), 12 (relecture du 11/12).
- GR®21 (réécriture de la veille) : 1 et 12500 (échelle 1:12 500 de la carte du comité 76), 12 (11/12).

Il n'y a plus aucune perte. La perte du « 27 » sur le Teide (revue du 27/11) et celle de « France Bleu » sur le GR®21 ont été corrigées, voir plus haut. Albères et Bois Noir ne sont pas signalés. La fiche Montlouis, non suivie par git, n'entre pas dans ce contrôle.

`python3 site/build_site.py` : OK (QA passée), 81 actives, 90 clôturées, 144 digests. `python3 site/audit_qualite.py` (lecture seule) : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 14 fiches (toutes vérifiées le 11/12). Les 7 fiches en FAIL le 10/12 ont été relues par la veille, et l'audit ne signale plus rien. |
| 2. Concordance interne | 6 FAIL corrigés : 5 portions ou validités datées d'une relecture antérieure (Guadalajara, Bois Noir, Écrins crues, Albères, Aude), et la date de l'arrêté du bivouac des Écrins. Le Teide, dont l'historique était resté dans l'ancien `statut:`, est versé en chronologie. L'écart du « 09/11 » sur le Teide reste ouvert (point 3). |
| 3. Honnêteté | 1 FAIL corrigé : sur le GR®21, l'attribution des arrêtés est rétablie. PASS ailleurs : Montlouis dit qu'aucune date de réouverture n'est publiée, et le Teide que l'état actuel n'est pas confirmé. |
| 4. Pertinence | Recommandations maintenues pour Albères, Aude et Écrins crues. Montlouis et le GR®21 sont pertinents (déviations en place au 11/12). |
| 5. Sévérité juste | PASS. Montlouis en MOYENNE sur l'avis du gestionnaire, sans arrêté lu : c'est juste. Les HAUTE contrôlées (Ariège, Drôme, Bois Noir, Réunion) reposent sur des arrêtés lus. |
| 6. Ton | PASS. Aucun tiret cadratin ou demi-cadratin dans les sections publiques des 14 fiches, GR® présent dans la prose (les seuls « GR » sans ® sont des titres cités de tiers), pas de jargon de veille dans les textes ajoutés. |
| 7. Source vivante | PASS. GR®21 : seine-maritime.ffrandonnee.fr, la carte PDF du comité 76 et l'actualité FFRandonnée répondent 200, et l'encart est bien en ligne. Montlouis : 403 en ligne de commande, mais la page est lisible dans un navigateur, et son contenu correspond à la fiche. Écrins bivouac : la page du parc est lue. Les sources des HAUTE (Ariège, Drôme, Bois Noir, Réunion) ont été relues ce matin par la veille d'après leur `statut:`. Je ne les ai pas rouvertes. |
