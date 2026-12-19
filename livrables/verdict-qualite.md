# Verdict qualité du registre, 2026-12-19

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Ce matin, la routine cloud n'a pas tourné et c'est le filet local qui a fait le run. La veille a changé une fiche : Sancy, remontée de MOYENNE à HAUTE le jour où l'interdiction d'accès à pied prend effet, comme le recommandait mon verdict du 18/12. Cinq alertes rouges sont reconduites avec une entrée datée du 19/12 dans la chronologie (Ariège GR®10, Drôme Justin, Bois Noir, Ault, Réunion). Cinq fiches italiennes ont reçu `verif:` et `statut:` au 19/12 (Val Grande, Biellese/Coggiola, Cinque Terre 586/587, Brenta, Gervasutti). Aucune fiche n'a été créée ni clôturée, aucun courrier n'a été reçu. J'ai aussi contrôlé le digest du jour.

Entrées : livrables/audit-qualite.md du 19/12 (1 constat non bloquant : Sierra Nevada GR®240, vérifiée il y a 13 jours), `git diff` du jour, verdict du 18/12.

Lectures web : 9, toutes sur des sources déjà citées, aucune source nouvelle.
- Page « État des chemins de randonnée du Sancy » (sancy.com) : 200, toujours « mises à jour le 15/12/2026 ». Elle porte bien « L'accès piétons et à raquettes est interdit durant l'ouverture du domaine skiable du Mont-Dore, soit du 19/12/2026 au 21/03/2027 » sous l'intitulé « Le Mont-Dore - Puy de Sancy », et la même interdiction sur tout le domaine de Super-Besse. Les « Crêtes du Sancy » et les « GR4 et 30 » n'y figurent que dans le paragraphe sur les plaques de neige verglacées, où la fréquentation est déconseillée, pas interdite (voir le point n°1 à traiter).
- Arrêté n°2023/398 du Mont-Dore (PDF apidae) : 200.
- Liste des arrêtés d'ault.fr : 200.
- Page ONF des sentiers fermés à La Réunion : 200.
- Liste des RAA de décembre de l'Ariège : 200.
- Page de la mairie de Die : 200.
- Liste des arrêtés de ville-argentiere.fr : 200.
- Ventana del Visitante, page GR®240 Sulayr (Junta de Andalucía) : 200 (contenu non relu par moi, voir le point n°2).

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai pas modifié le code et je n'ai fait aucune opération git qui écrit.

Fiches contrôlées : 12 (les 11 fiches modifiées ce matin et Sierra Nevada, citée par l'audit), plus le digest.

## À traiter au prochain run (agent de veille)

1. **Sancy** `reglementation|FR-MC-Sancy|GR4-GR30-puy-de-Sancy-cretes-acces-pietons-interdit-domaine-skiable|2026-12-19` (HONNÊTETÉ, CONCORDANCE avec la source) : la page de l'office interdit l'accès à pied sous l'intitulé « Le Mont-Dore - Puy de Sancy », pendant l'ouverture du domaine skiable, et sur tout le domaine de Super-Besse. Elle ne nomme ni les crêtes ni le Pas de l'Âne dans l'interdiction : elle ne les cite que dans le paragraphe sur le verglas, où la fréquentation est « fortement déconseillée ». Le `statut:` dit l'inverse (« seul l'office de tourisme nomme le sommet et les crêtes »), et la portion présente les crêtes et le Pas de l'Âne comme interdits. Action attendue : soit trouver ce qui place le Pas de l'Âne et les crêtes dans le périmètre interdit (plan du domaine skiable, arrêté propre aux crêtes), soit écrire au lecteur que l'interdiction publiée vise le puy de Sancy et le domaine skiable, et que les crêtes sont déconseillées sans crampons. Confirmer aussi l'ouverture effective du domaine du Mont-Dore le 19/12, que le `statut:` donne encore comme « annoncée ».
2. **Sierra Nevada** `fermeture|ES-AND-SierraNevada-Sulayr|GR240-tramos-2-13-14-17-fermes|2026-09-16` (FRAÎCHEUR, constat de l'audit) : dernière relecture le 06/12, il y a 13 jours. La page de la Ventana del Visitante répond (200). Action attendue : relire les trois avis (tronçons 2, 13-14 et 17), dater la relecture au `statut:` et à la portion (« il reste affiché au 06/12/2026 »), ou clôturer si les avis ont disparu.
3. **Biellese/Coggiola** : le `statut:` du 19/12 reprend mot pour mot celui du 12/12, avec les mêmes points non lus (ordonnance n°34, albo de Postua et de Curino, état de G1, G1A, G10A, G5 et H31). Ces trous durent depuis plusieurs semaines : les lire ou cesser de les annoncer comme à lire.
4. **Ault** : demander au comité FFRandonnée de la Somme si une déviation est prévue. C'est la seule piste encore ouverte, le `statut:` le dit.
5. **Réunion** : constater le 25/12 l'état du Trou de Fer, au lendemain de l'échéance de la décision n°39/2026.
6. **Ariège** : le site de la mairie d'Auzat est donné inaccessible depuis le 16/12. Retenter, l'arrêté municipal de la Massada n'étant connu que par l'agence touristique.
7. Points reportés du 18/12, fiches non touchées aujourd'hui :
   - Fontainebleau : `verif:` au 18/12 sans relecture écrite au `statut:`.
   - Teide : « 09/11 » au `statut:` contre « 05/11 » partout ailleurs ; aucune information depuis le 05/11.
   - TANAP : contradiction Predné Solisko / Baranec non tranchée.
   - Malerweg Kohlichtgraben, Silvretta, Oppenau, Obersteinbach, Glashütte, Cap Fréhel, Lancieux, Piriac, Amroth, Brière, et la liste reportée du 15/12.

## Recommandations (non appliquées)

- **Sancy, SÉVÉRITÉ** : la remontée en HAUTE est fondée pour le puy de Sancy et le domaine skiable, où une interdiction est en vigueur depuis ce jour d'après la page de l'office et l'arrêté du Mont-Dore sur les pistes. Recommandation du 18/12 soldée. Si la veille établit que les crêtes et le Pas de l'Âne restent hors du périmètre interdit (point n°1), la HAUTE reste juste pour le sommet, mais le GR®4 et le GR®30 ne seraient plus bloqués en tant que tels : il faudrait alors le dire dans `sev:` et dans la portion.
- **Teide, PERTINENCE** : passage en INFO ou clôture motivée à envisager si aucune source ne confirme l'état au prochain passage (inchangé depuis le 18/12).
- Recommandations antérieures, inchangées : Oppenau (passage en INFO à envisager), Obersteinbach (échéance théorique en février 2027), Piriac, Hautes-Pyrénées feu, Moundelhs, Albères, Aude, Écrins GR®54 crues, Finistère érosion.

## Corrections appliquées par le vérificateur

Toutes sont faites à information constante, d'après le `statut:` du jour, sans source nouvelle.

- `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (CONCORDANCE) :
  - La portion disait « aucune levée de cet arrêté municipal n'a été trouvée au 18/12/2026 » pour Auzat, alors que la première phrase et le `statut:` sont au 19/12. Portée au 19/12.
  - Intitulés de source mis à jour : liste des RAA de décembre (recueils n°187 à 194, relue le 19/12 ; recueil n°09-2026-194 du 18/12 lu le 19/12, sans acte sur le GR 10) et fiche GR10 de l'agence touristique (consultée le 19/12).
- `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` (CONCORDANCE) : la portion donnait la liste des arrêtés de la commune « lue le 18/12/2026 ». Portée au 19/12, comme le `statut:`. L'intitulé de source de la liste est complété de la relecture du 19/12.
- `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` (CONCORDANCE) :
  - La portion cite la relecture de la page de la mairie de Die « les 12, 13, 15, 17 et 18/12 ». Le 19/12 est ajouté.
  - Intitulés de source mis à jour : liste des RAA (relue le 19/12, recueils spéciaux n°415 et n°416 du 18/12 lus, sans rapport) et page de la mairie de Die (relue le 19/12).
- `incendie|IT-ValGrande|interdiction-acces-sentiers-parc|2026-07-10` (TON) : tiret cadratin retiré de `itin:` (« , à recouper »).
- `fermeture|IT-Liguria-CinqueTerre|sentieri-587-586-Corniglia-CasePianca-Volastra|2026-11-16` (TON) : tiret cadratin retiré de `itin:` (remplacé par un point-virgule).

`python3 site/verif_faits.py` : 2 signalements sur 11 fiches, tous deux dans le texte de la veille, expliqués, aucun fait créé ni perdu à tort.
- Ault, « 19 » : date de l'entrée du 19/12/2026 dans la chronologie, d'après la relecture écrite au `statut:`.
- Sancy, « des » perdu : c'est le « Dès maintenant » de l'ancienne portion, devenu « L'office signale aussi » une fois l'interdiction en vigueur. Ce n'est pas un nom propre, rien n'est perdu.

`python3 site/build_site.py` : OK (QA passée), 80 actives, 92 clôturées, 151 digests. `python3 site/audit_qualite.py`, relancé après corrections sans réécrire le rapport : 1 constat registre (Sierra Nevada, fraîcheur, non bloquant), 0 constat carte, 0 bloquant.

Digest du 19/12, contrôlé :
- Titre à la bonne forme, aucun tiret cadratin ni demi-cadratin, aucun emoji, GR® bien écrit.
- Le compte des « cinq autres alertes rouges » est juste avec Sancy en HAUTE (Ariège, Drôme, Bois Noir, Ault, Réunion).
- La section « Piège déjoué » est prévue par agent-prompt.md.
- Même réserve que pour la fiche : le digest dit l'accès interdit « sur les crêtes du Sancy […], dont le passage du Pas de l'Âne », ce que la page de l'office ne dit pas en toutes lettres. C'est une question de fond, pas de forme : je ne corrige pas, c'est le point n°1 à traiter.
- Aucune correction.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 11 fiches modifiées ce matin, toutes relues le 19/12 avec relecture écrite au `statut:`. FAIL non corrigeable par moi : Sierra Nevada, 13 jours sans relecture (point n°2). |
| 2. Concordance interne | 3 FAIL corrigés : Ariège, Bois Noir, Drôme (portion ou source restée au 18/12 alors que le `statut:` est au 19/12). FAIL non corrigé, signalé : Sancy, où le `statut:` et la portion attribuent à l'office une interdiction des crêtes que sa page ne porte pas (point n°1). Ault, Réunion, Brenta, Cinque Terre, Val Grande, Biellese, Gervasutti : PASS. |
| 3. Honnêteté | PASS, sauf Sancy (réserve, point n°1). Ault dit que l'arrêté ne nomme pas le GR®120 ; Bois Noir dit que la fermeture du GR®54A ne repose que sur l'avis du parc du 28/07 ; Cinque Terre dit que l'ordonnance du 586 n'est pas retrouvée ; Sancy dit bien que l'arrêté du Mont-Dore ne vise que les pistes. |
| 4. Pertinence | PASS. Aucune fiche à clôturer parmi celles contrôlées. Réserve reportée : Teide. |
| 5. Sévérité juste | PASS sur les six HAUTE, adossées à des actes ou à une interdiction publiée et en vigueur : AP du 31/08/2026 (Ariège), AP du 21/08/2026 (Drôme), arrêté A2026_08_12 (Bois Noir), AP n°2026-2028 et décision ONF n°39/2026 (Réunion), arrêté n°276/2026 (Ault), page de l'office et arrêté n°2023/398 (Sancy, puy de Sancy et domaines skiables). |
| 6. Ton | PASS après correction : 2 tirets cadratins retirés de `itin:` (Val Grande, Cinque Terre). Aucun jargon de veille dans les portions, GR® bien écrit, aucune mention en dehors du sujet. |
| 7. Source vivante | PASS. Toutes les sources contrôlées répondent 200, dont celles des six HAUTE (sancy.com et arrêté du Mont-Dore, liste des arrêtés d'Ault, page ONF Réunion, liste des RAA de l'Ariège, page de la mairie de Die, liste des arrêtés de L'Argentière-la-Bessée). La page sancy.com porte bien l'interdiction du puy de Sancy et du domaine de Super-Besse du 19/12/2026 au 21/03/2027. |
