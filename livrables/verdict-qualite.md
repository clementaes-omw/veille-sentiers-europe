# Verdict qualité du registre, 2026-12-20

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

La routine cloud n'a pas tourné ce matin : c'est le filet local qui a fait le run. Le digest du jour ne signale aucune nouveauté, aucun changement et aucune levée, pour 80 alertes actives. La veille a reconduit les six alertes rouges (Ariège GR®10, Drôme Justin, Bois Noir, Réunion, Ault, Sancy) avec `verif:` et `statut:` au 20/12. Chacune a une entrée de chronologie du 20/12, sauf Sancy. Elle a aussi relu Sierra Nevada GR®240, ce qui solde le constat de fraîcheur de l'audit du 19/12. Enfin, elle a porté `verif:` au 20/12 sur dix fiches suisses, sans rien écrire au `statut:`. Aucune fiche n'a été créée ni clôturée.

Entrées : livrables/audit-qualite.md du 20/12 (0 constat, 0 bloquant), `git diff` du jour, verdict du 19/12, digest du 20/12.

Lectures web : 8 pages, toutes des sources déjà citées, plus deux contrôles de réponse par curl. Je n'ai consulté aucune source nouvelle.
- sancy.com, « État des chemins de randonnée du Sancy » : 200, toujours mise à jour le 15/12/2026. La page interdit l'accès aux piétons et aux raquettes pendant l'ouverture du domaine skiable du Mont-Dore (puy de Sancy) et sur tout le domaine de Super-Besse, du 19/12/2026 au 21/03/2027. Les crêtes, le GR®4 et le GR®30 y sont seulement « fortement déconseillés ». Le Pas de l'Âne n'est pas cité. La mention « dates à confirmer » donnée au `statut:` n'apparaît pas sur cette page (voir le point n°5).
- Liste des arrêtés d'ault.fr : 200. Elle porte en tête un arrêté n°262B/2026 du 15/12/2026 que la fiche ne mentionne pas (point n°2). Le n°276/2026 est toujours listé, et aucun numéro au-delà du n°281 n'apparaît.
- Page de l'ONF sur les sentiers fermés à La Réunion : 200. La décision n°39-2026 du 15/12 est la dernière et l'AP n°2026-2028 du 05/11 le dernier arrêté.
- Ventana del Visitante, page GR®240 Sulayr : 200. Les trois avis (23/04, 28/08, 16/09) sont affichés, sans avis de réouverture.
- Liste des RAA de décembre de l'Ariège : 200. Le n°194 du 18/12 est le dernier recueil.
- Liste des arrêtés de ville-argentiere.fr : 200. L'arrêté de 2026 interdisant la circulation au Bois Noir y figure, le PDF A2026_08_12 répond 200 et aucune levée n'est listée (voir le point n°3).
- Page de la mairie de Die : 200. Elle présente toujours l'arrêté du 21/08/2026 comme en vigueur, sans levée.
- auzat.fr : la connexion en https échoue, mais **http://www.auzat.fr répond 200** et affiche le site officiel de la commune, avec une rubrique « Publications » (point n°1).

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai pas modifié le code et je n'ai fait aucune opération git qui écrit.

Fiches contrôlées : 17 (les 17 fiches modifiées ce matin), plus le digest.

## À traiter au prochain run (agent de veille)

1. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (SOURCE, HONNÊTETÉ) : le site de la mairie d'Auzat répond en http (200), il n'est inaccessible qu'en https. Le `statut:` (« 404 ») et l'ancienne portion (« inaccessible ») sont donc faux au 20/12. J'ai retiré l'affirmation de la portion (voir les corrections). Action attendue : chercher l'arrêté municipal de la Massada et une éventuelle levée dans la rubrique « Vie municipale > Publications » de http://www.auzat.fr, puis corriger le `statut:`.
2. **Ault** `fermeture|FR-EST-Somme-Ault|GR120-falaise-centre-bourg-bois-de-cise-glissement|2026-11-26` (CONCORDANCE avec la source) : la liste d'ault.fr porte en tête un « arrêté n°262B/2026 du 15 décembre 2026 », en image. La fiche dit qu'aucun arrêté n'a été pris après le n°281/2026 du 14/12, et la `validite:` n'en tient pas compte. Action attendue : lire le n°262B/2026, vérifier qu'il ne touche pas au chemin des douaniers et l'inscrire au `statut:` et à la `validite:`. Le point sur la déviation reste ouvert : demander au comité FFRandonnée de la Somme si une déviation est prévue.
3. **Bois Noir** `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE) : sur la liste de la commune, le lien « arrêté interdisant toute circulation Bois Noir » est daté du 20/07 et renvoie au fichier A2026-07-19, pas à A2026_08_12. La liste porte aussi un arrêté « interdiction d'accès dans un périmètre de sécurisation » du 21/09/2026 (fichier A2026_09_30), absent de la fiche. Les derniers dépôts sont affichés au 07/12 et au 12/12, alors que la portion les date du 10/12. Action attendue : ouvrir l'arrêté A2026_09_30 pour voir s'il concerne le Bois Noir, et rectifier la date des derniers dépôts dans la portion.
4. **Dix fiches suisses** (FRAÎCHEUR, traçabilité) : leur `verif:` est passé au 20/12, mais le `statut:` ne date toujours la dernière lecture qu'au fichier du 1er novembre (Frutigen, Europaweg, Bertol, Pas de Chèvre, TMB Orsières, Saleinaz), du 17/11 (Gondo), du 24/11 (Kandersteg) ou du 04/12 (Chauderon, Saint-Maurice). Il faut écrire au `statut:` la relecture du flux du 20/12 (date du fichier, ids relus). Sans cela, `verif:` ne repose sur rien de visible. C'est le même défaut que celui signalé pour Fontainebleau le 18/12. Les fiches concernées :
   - `fermeture|CH-EST-Frutigen|Kander-Uferweg-impraticable|2026-08-17`
   - `fermeture|CH-EST-Kandersteg|Spitze-Stei-deviation-seg-1-13|2023-05-08`
   - `fermeture|CH-Europaweg-Randa-Zermatt|Fermeture-deviation-seg-27-3|2024-07-03`
   - `fermeture|CH-Valais-Arolla|Bertol-Haut-Glacier-deviation|2026-05-11`
   - `fermeture|CH-Valais-Arolla|Pas-de-Chevre-chemin-impraticable|2026-08-24`
   - Gondo Stockalperweg
   - Montreux Chauderon
   - Saint-Maurice Via Francigena
   - TMB Orsières
   - Saleinaz

   Saint-Maurice : l'avis id 2603430 arrive à échéance le 31/12/2026. Il faudra le relire ce jour-là pour clôturer la fiche ou la prolonger.
5. **Sancy** `reglementation|FR-MC-Sancy|GR4-GR30-puy-de-Sancy-cretes-acces-pietons-interdit-domaine-skiable|2026-12-19` (HONNÊTETÉ) : le `statut:` attribue à sancy.com des dates d'ouverture du domaine « à confirmer », ce que la page des chemins ne porte pas. Il cite aussi skiinfo pour une ouverture le 20/12. Action attendue : indiquer quelle page de sancy.com porte « à confirmer », et confirmer l'ouverture effective du domaine du Mont-Dore. L'interdiction publiée ne vaut que « durant l'ouverture du domaine skiable ». La portion, corrigée le 19/12, est désormais conforme à la page sur les crêtes, le GR®4 et le GR®30 : point n°1 du 19/12 soldé.
6. **Réunion** : constater le 25/12 l'état du Trou de Fer, au lendemain de l'échéance de la décision n°39/2026. La page ONF ne donne pas elle-même la date de fin : c'est la décision qui la porte.
7. **Sierra Nevada** : relecture faite. Ajouter à la chronologie une entrée datée pour les relectures des 06/12 et 20/12 (la dernière entrée est du 27/09).
8. Points reportés, fiches non touchées aujourd'hui :
   - Biellese/Coggiola : mêmes points non lus depuis plusieurs semaines.
   - Fontainebleau : `verif:` sans relecture écrite.
   - Teide : « 09/11 » contre « 05/11 ».
   - TANAP : Predné Solisko contre Baranec.
   - Malerweg Kohlichtgraben, Silvretta, Oppenau, Obersteinbach, Glashütte, Cap Fréhel, Lancieux, Piriac, Amroth, Brière, et la liste du 15/12.

## Recommandations (non appliquées)

- **Sancy, SÉVÉRITÉ** : la HAUTE reste juste pour le puy de Sancy et les domaines skiables, si l'ouverture du domaine du Mont-Dore est effective. Si la veille établit que le domaine n'est pas ouvert, l'interdiction n'est pas encore en vigueur côté Mont-Dore, et la `sev:` (« prend effet ce jour ») serait à revoir. Le GR®4 et le GR®30 ne sont pas bloqués hors des domaines : l'`itin:` les présente encore comme concernés en tant que tels, ce qui se défend au titre du puy de Sancy.
- **Teide, PERTINENCE** : passage en INFO ou clôture motivée à envisager (inchangé).
- Recommandations antérieures, inchangées : Oppenau, Obersteinbach, Piriac, Hautes-Pyrénées feu, Moundelhs, Albères, Aude, Écrins GR®54 crues, Finistère érosion.

## Corrections appliquées par le vérificateur

Toutes ont été faites à information constante, sans source nouvelle.

- `fermeture|FR-EST-Somme-Ault|GR120-falaise-centre-bourg-bois-de-cise-glissement|2026-11-26` (CONCORDANCE) :
  - La portion disait « Au 18/12/2026, l'interdiction est toujours en vigueur », alors que le `statut:`, la `validite:` et la chronologie sont au 20/12. Je l'ai portée au 20/12.
  - L'intitulé de source de la liste des arrêtés (« relue le 17/12/2026 ») est complété des relectures des 18, 19 et 20/12 inscrites dans la chronologie.
- `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (HONNÊTETÉ) : la portion affirmait le site de la mairie d'Auzat « inaccessible au 20/12/2026 », ce que mon contrôle dément (http 200). J'ai retiré l'affirmation. La phrase dit désormais que ni l'arrêté ni une éventuelle levée « n'ont été trouvés en ligne au 20/12/2026 », ce que le `statut:` établit (« recherche web sans levée »). Je n'ai ajouté aucun fait.
- `fermeture|ES-AND-SierraNevada-Sulayr|GR240-tramos-2-13-14-17-fermes|2026-09-16` (CONCORDANCE) : l'intitulé de source (« avis consultés le 27/09/2026 ») est complété des relectures du 06/12 et du 20/12, comme au `statut:`.
- `fermetures-sentiers|Reunion-974|...` (TON) : j'ai ajouté une virgule manquante dans l'intitulé de la source ONF (« le 17/12/2026, le 18/12/2026 »).

`python3 site/verif_faits.py` : 3 signalements sur 17 fiches, tous dans le texte de la veille et expliqués. Aucun fait n'est créé ou perdu à tort.
- Sierra Nevada, « 06 » perdu et « 20 » inventé : la date de relecture de la portion passe du 06/12 au 20/12, comme l'écrit le `statut:`.
- Ault, « 20 » inventé : la date du 20/12 figure dans la portion et dans la chronologie, d'après la relecture écrite au `statut:`.

Ma correction sur l'Ariège ne déclenche aucun signalement.

`python3 site/build_site.py` : OK (QA passée), 80 actives, 92 clôturées, 152 digests. `python3 site/audit_qualite.py`, relancé après corrections sans réécrire le rapport : 0 constat registre, 0 constat carte, 0 bloquant.

Digest du 20/12, contrôlé : titre à la bonne forme, aucun tiret cadratin ni demi-cadratin, aucun emoji. Le compte de 80 actives correspond au build. Aucune correction.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les six rouges et sur Sierra Nevada, toutes relues le 20/12 avec relecture écrite. FAIL non corrigeable par moi sur les dix fiches suisses : `verif:` au 20/12 sans relecture écrite au `statut:` (point n°4). |
| 2. Concordance interne | 2 FAIL corrigés : Ault (portion au 18/12) et Sierra Nevada (intitulé de source au 27/09). FAIL non corrigés, signalés : Ault, arrêté n°262B/2026 du 15/12 non pris en compte (point n°2) ; Bois Noir, référence du lien sur la liste communale et date des derniers dépôts (point n°3). Drôme, Réunion, Sancy, suisses (portions) : PASS. |
| 3. Honnêteté | FAIL corrigé : Ariège (site d'Auzat dit inaccessible alors qu'il répond en http). Réserve : Sancy, « dates à confirmer » non retrouvé sur la page citée (point n°5). Bois Noir et Ault disent bien que leurs arrêtés ne nomment pas le sentier. |
| 4. Pertinence | PASS. Aucune fiche à clôturer parmi celles contrôlées. Saint-Maurice arrive à échéance le 31/12. |
| 5. Sévérité juste | PASS sur les six HAUTE, adossées à des actes ou à une interdiction publiée et en vigueur : AP du 31/08/2026 (Ariège), AP du 21/08/2026 (Drôme), arrêté A2026_08_12 (Bois Noir), AP n°2026-2028 et décision ONF n°39/2026 (Réunion), arrêté n°276/2026 (Ault), page de l'office et arrêté n°2023/398 (Sancy, sous la réserve d'ouverture effective du domaine). |
| 6. Ton | PASS. Une virgule ajoutée (Réunion). Aucun jargon de veille dans les portions, GR® bien écrit, aucun tiret cadratin ni emoji dans les champs publics touchés. |
| 7. Source vivante | PASS. Les sources des six HAUTE répondent 200 et portent l'information annoncée : sancy.com, liste d'ault.fr, page ONF Réunion, RAA de l'Ariège, page de la mairie de Die, liste et PDF de L'Argentière-la-Bessée. La Ventana del Visitante répond aussi. auzat.fr répond en http, pas en https. |
