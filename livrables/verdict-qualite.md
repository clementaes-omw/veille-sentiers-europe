# Verdict qualité du registre, 2026-12-12

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main. Une précision : la date erronée du bivouac des Écrins (voir plus bas) a été introduite le 11/12 par une session précédente du vérificateur, que je ne suis pas. Je la corrige ici, et je le signale pour la transparence.

Ce matin, la veille a passé `verif:` et `statut:` au 12/12 sur 16 fiches : 4 HAUTE (Ariège GR®10, Drôme Justin, Bois Noir, Réunion), 11 italiennes et FR-06. Elle a retiré « CHANGÉ » du `statut:` du GR®21, remis au présent les portions de Brenta, Cimoliana, Val Grande, Prato La Corte et Bois Noir, corrigé la source du bivouac des Écrins et écrit le digest du 12/12 (aucune nouveauté).

Entrées : livrables/audit-qualite.md du 12/12 (1 constat de fraîcheur sur FR-06, 0 bloquant, traité depuis par la veille), agent-prompt.md (§ TON, ÉCRITURE, DURÉE DE VIE D'UNE HYPOTHÈSE, MISE À JOUR DU REGISTRE), `git status` et `git diff` du jour, le verdict du 11/12.

Lectures web : 5 sources déjà citées, aucune source nouvelle.
- PDF de l'arrêté bivouac des Écrins : 200, lu en entier.
- Codes HTTP : page de la mairie de Die (200), liste des arrêtés de ville-argentiere.fr (200), page ONF des sentiers fermés à La Réunion (200), PDF de l'arrêté GR®10 du 31/08/2026 sur bordesuchentein.fr (200).

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Code non modifié, aucune opération git qui écrit.

Fiches contrôlées : 17 (les 16 fiches touchées ce matin et le GR®21).

## À traiter au prochain run (agent de veille)

1. **Écrins bivouac** `réglementation|Écrins|bivouac|2026-06-19` : le PDF en lien est l'arrêté n°148/2026 du 16/06/2026, dans sa version consolidée qui intègre l'arrêté rectificatif n°185-2026 du 06/07/2026. La date du 26/06 venait d'une lecture du nom de fichier (« 2606148 » = 2026, juin, n°148). La veille a retiré à tort la mention du 16/06 ce matin. J'ai corrigé la fiche. À faire : vérifier que la mémoire interne ou le journal de veille ne gardent pas la date du 26/06. Ajouter en source l'arrêté rectificatif n°185-2026, s'il est publié à part.
2. **Statuts appauvris ce matin** : en réécrivant les `statut:`, la veille a fait disparaître les actes qui restent à lire. Je les ai rétablis, voir les corrections. À l'avenir, ramener le `statut:` à l'état courant sans perdre la liste « reste à lire ». Les actes en attente :
   - Cortina 401 : ordonnance n°171 ;
   - Pelmo et Staulanza : ordonnance de Borca di Cadore ;
   - Cinque Terre : ordonnance de fermeture du 586 ;
   - Biellese : ordonnance n°34, albo de Postua et de Curino ;
   - Val Grande : ordonnance de Cossogno n°40.
3. **Chronologies non tenues** : la veille met à jour `statut:` et `verif:` sans ajouter d'entrée en « Zone (détails) ». Ariège et Drôme n'avaient aucune entrée depuis le 23/11, alors que leurs portions citaient une relecture du 07/12. J'ai ajouté les entrées du 11/12 et du 12/12, tirées des `statut:`. Les relectures du 24/11 au 10/12 ne sont pas reconstituées dans ces deux chronologies : les retrouver dans l'historique git si la veille veut les verser.
4. **Montlouis** `fermeture|FR-IDF-CVL-Montlouis|GR3-GR655-eboulement-chemin-sainte-catherine-grande-rue|2026-11` : arrêté ou avis de la mairie de Montlouis-sur-Loire, toujours à chercher (point reporté du 11/12, fiche non touchée aujourd'hui).
5. **GR®21** : arrêtés municipaux des Loges et de Bénouville, toujours non lus.
6. **Teide** : l'écart du « 09/11 » entre le `statut:` et la portion reste ouvert (point 3 du 11/12, fiche non touchée aujourd'hui).
7. **Albères** : Cerbère n'a pas été relu depuis le 13/11 (numéro de l'arrêté toujours non isolé).
8. **Réunion** : le Trou de Fer est à constater le 19/12, au lendemain de l'échéance de la décision ONF n°38/2026.
9. Points reportés du 10/12 et du 11/12, inchangés et non contrôlés aujourd'hui :
   - Planay : l'audit va le resignaler vers le 13/12 ; il faut une source nouvelle, sinon envisager la clôture ;
   - Plomodiern : arrêté n°2026-119 ;
   - Sancy : rattachement à l'arrêté n°2023/398, sévérité à revoir au 19/12 ;
   - Saint-Just ;
   - Bizkaia, Malerweg, Chemin de la Mâture et Ault.

## Recommandations (non appliquées)

- PERTINENCE, inchangées depuis le 08/12 :
  - Albères : clôturer, ou recentrer sur Villelongue-dels-Monts et Cerbère ;
  - Aude : recentrer sur la zone brûlée de Ribaute ;
  - Écrins GR®54 crues : passer en INFO ou en suspension hivernale.
- Digest du 12/12 : conforme au format (titre, aucune nouveauté, 81 actives, ni tiret ni emoji). L'item « Contexte et vérifications » sur le Catinaccio décrit une fermeture d'août levée le 07/08/2026, qui n'est pas au registre. C'est de l'information utile, mais la règle demande « RIEN d'autre » quand il n'y a pas de nouveauté. À trancher par Clément.
- FR-06 : la « Zone (détails) » emploie encore « du registre » et « dans le registre » (paragraphe du 12/07). C'est du vocabulaire de veille, que le build tolère en avertissement. À nettoyer au prochain passage, ce qui demande de reformuler une phrase de constat ancien. Je ne l'ai pas fait.
- Outillage, inchangé : le seuil de fraîcheur de 12 jours fait du bruit sur les situations durables. Cette décision sort de mon périmètre.

## Corrections appliquées par le vérificateur

Toutes à information constante, d'après le `statut:` du jour, le `statut:` de la veille (version git) ou la source déjà citée.

- `réglementation|Écrins|bivouac|2026-06-19` (CONCORDANCE avec la source) : la fiche donnait l'arrêté pour « du 26/06/2026 ». Le PDF cité, lu en entier, est l'« Arrêté n°148/2026 du 16 juin 2026 », version consolidée incluant la rectification de l'article 1 par l'arrêté n°185-2026 du 6 juillet 2026, fait à Gap le 16 juin 2026. J'ai corrigé :
  - la `validite:` ;
  - le `statut:` (constat et origine de l'erreur) ;
  - l'entrée du 11/12 de la chronologie, dont la date fausse est retirée ;
  - la chronologie, avec une entrée du 12/12 ;
  - l'intitulé de la source (l'URL directe ajoutée par la veille est conservée).
  Les règles affichées (500 m des lacs, 19h à 9h, réchaud à gaz) sont confirmées par les articles 3 et 6 du texte.
- `eboulement|IT-Dolomites-Cortina|frana-tofana-di-dentro-sentier-401-val-travenanzes|2026-10-04` (CONCORDANCE) : la portion disait « Au 28/11/2026 » alors que la recherche date du 12/12. Elle passe au 12/12/2026. Entrée du 12/12 en chronologie, et ordonnance n°171 non lue rétablie dans le `statut:`.
- `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (CONCORDANCE) : la portion disait « aucune levée trouvée au 07/12/2026 » ; elle passe au 12/12/2026. Entrées MAJ 11/12 (recueil n°190) et MAJ 12/12 (recueil n°191, rien sur le GR®10) en chronologie.
- `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` (CONCORDANCE) : la portion disait « Au 07/12/2026, la page de la mairie de Die… ». Elle dit désormais « relue en entier le 07/12/2026 puis de nouveau le 12/12/2026 ». Entrées MAJ 11/12 (recueil n°26-2026-408) et MAJ 12/12 en chronologie.
- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` (CONCORDANCE) : « texte en vigueur au 7 décembre 2026 » devient « au 12 décembre 2026 ». Entrée MAJ 12/12 en chronologie.
- `incendie|HautesAlpes-BoisNoir|GR54A-ferme-Argentiere-Freissinieres|2026-07-19` : entrée MAJ 12/12 en chronologie. La portion et la validité étaient déjà à jour.
- `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` (CONCORDANCE) : la dernière entrée de la chronologie (29/11) disait la page illisible. J'ai ajouté l'entrée du 12/12 (page relue, inchangée, GR®653A sans prolongation), et la source indique la consultation du 12/12/2026. La portion était déjà juste.
- `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04` (TON) : j'ai retiré de la « Zone (détails) » le jargon « [à vérifier manuellement, aucune source postérieure au 04/09/2026] ». La phrase suivante dit déjà qu'aucune publication n'a été trouvée. Entrée du 12/12 en chronologie.
- Entrée du 12/12 en chronologie, et actes restant à lire rétablis dans le `statut:` depuis la version git :
  - `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` ;
  - `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10` ;
  - `fermeture|IT-Liguria-CinqueTerre|sentieri-587-586-Corniglia-CasePianca-Volastra|2026-11-16` (phrase bancale du `statut:` corrigée au passage) ;
  - `incendie|IT-NO-Biellese|Monte-Barone-Valsessera-sentieri-chiusi-post-incendio|2026-08-03` ;
  - `incendie|IT-ValGrande|interdiction-acces-sentiers-parc|2026-07-10`.
- `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : entrée du 12/12 en chronologie.

`python3 site/verif_faits.py` : 10 signalements sur 9 fiches, tous expliqués, aucun fait créé ni perdu à tort.
- Cortina : « 28 » perdu, « 12 » ajouté. La date de relecture du 28/11 est remplacée par celle du 12/12.
- Réunion : « 7 » perdu (7 décembre remplacé par 12 décembre). La décision du 07/12 reste citée partout ailleurs.
- Écrins bivouac : « 26 » perdu, c'est la date fausse retirée volontairement. « 148 », « 16 », « 185 » et « 6 » ajoutés : numéro et dates de l'arrêté, lus dans le PDF cité.
- Ariège : « 190 » et « 191 », numéros des recueils, tirés du `statut:` du 11/12 et du 12/12.
- Drôme : « 408 », numéro du recueil, tiré du `statut:` du 11/12.
- Val Grande : « 24 », date des avis du 17 au 24/11, tirée du `statut:` du jour.
- Brenta et Cimoliana : « 12 », la relecture du 12/12 portée ce matin par la veille.

`python3 site/build_site.py` : OK (QA passée), 81 actives, 90 clôturées, 145 digests. `python3 site/audit_qualite.py` (lecture seule) : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 17 fiches (16 vérifiées le 12/12, GR®21 le 11/12). Le constat FR-06 de l'audit est levé. |
| 2. Concordance interne | 6 FAIL corrigés. 4 portions datées d'une relecture antérieure (Cortina 401, Ariège, Drôme, Réunion). La date de l'arrêté du bivouac des Écrins contredisait le texte cité. La chronologie de FR-06 s'arrêtait sur une page illisible. 11 fiches sans entrée du jour en chronologie : complétées. |
| 3. Honnêteté | PASS. Les fiches à source unique ou ancienne le disent au lecteur : « aucune réouverture n'est publiée à ce jour » (Montasio, Staulanza) et « la fermeture n'est confirmée par aucune source récente » (Cortina 401). Bois Noir précise que l'arrêté ne nomme aucun sentier. |
| 4. Pertinence | Recommandations maintenues pour Albères, Aude et Écrins crues, sur des fiches non touchées aujourd'hui. Les 17 fiches contrôlées restent pertinentes : fermetures en vigueur, sans levée publiée. |
| 5. Sévérité juste | PASS. Les quatre HAUTE reposent sur des actes lus et en vigueur : AP du 31/08/2026 (Ariège), AP du 21/08/2026 (Drôme), arrêté A2026_08_12 (Bois Noir), AP n°2026-2028 (Réunion). Les fiches italiennes sur une seule source de presse sont en MOYENNE. |
| 6. Ton | 1 FAIL corrigé (Montasio, jargon en « Zone (détails) »). Le vocabulaire « registre » de FR-06 est signalé. Aucun tiret cadratin ou demi-cadratin ni emoji dans les textes ajoutés, ni dans le digest. |
| 7. Source vivante | PASS. Sources des HAUTE : mairie de Die, liste des arrêtés de L'Argentière-la-Bessée, page ONF Réunion et PDF de l'arrêté GR®10 répondent 200. Le PDF du bivouac des Écrins répond 200 et a été lu, et il a révélé l'erreur de date. FR-06 répond 403 en ligne de commande, mais la veille l'a lue dans un navigateur. |
