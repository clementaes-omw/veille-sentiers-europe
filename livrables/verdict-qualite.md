# Verdict qualité du registre, 2026-12-29

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 4 nouveautés suisses (Simplon, Göschenen et lac Bleu en MOYENNE, Venoge en INFO) et 1 changement (La Réunion, HAUTE), pour 90 alertes actives.

Entrées : livrables/audit-qualite.md du 29/12 (0 constat), `git diff` du jour (22 fiches modifiées, 4 créées), verdict du 28/12, digest et liste à vérifier du 29/12.

Fiches contrôlées : 26, dont les 7 rouges actives, plus le digest. Constat bloquant restant : aucun.

Lectures web : 8, sur un budget de 15.
- 1 à 6 : geo.admin.ch, étape et commune en six points des tracés suisses.
- 7 : recherche sur le glissement du sentier Fleurs Jaunes, aucune autre source.
- 8 : page de vigilance de Météo-France, niveaux par département non lisibles.

Copies du jour relues (hors budget) : arrêté n°2026-2580, ses 4 pages, à l'image ; page de l'ONF ; RandoMafate ; liste de l'arrêté du 05/11 ; tracés OpenStreetMap ; flux suisse, 8 avis lus en entier et mesurés, 14 autres contrôlés sur leur présence, leur échéance et leur date de modification ; stockalperweg.ch ; Office fédéral des routes ; Drôme (recueils 426 à 428, par mots-clés) ; Ariège et affiche de l'ONF ; mairies de Die, de L'Argentière-la-Bessée, d'Ault et de Saint-Pierre-de-Chartreuse ; Parco di Veio ; Sancy ; GR®65.

Non vérifié par moi :
- les vigilances de Météo-France annoncées au digest (quatre départements en jaune, rien à La Réunion) : ni la copie ni la page en ligne ne donnent les niveaux ;
- le tracé exact du sentier Grand Sable ↔ col de Fourche : l'arrêté n'a pas de carte et le chemin n'est pas nommé sur OpenStreetMap ;
- les pages de cartes du recueil n°428 de la Drôme, presque sans texte ;
- les pages en ligne des alertes rouges, contrôlées sur les copies du jour seulement.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code et je n'ai fait aucune opération git qui écrit.

## Points de fond

**La Réunion, conforme à l'arrêté.** Numéro, date manuscrite du 29/12, abrogation du n°2026-2028, ajout du sentier Fleurs Jaunes, portions du Trou de Fer et de l'École Normale, retrait du sentier des Laves à Sainte-Rose : tout concorde. Le passage du GR® R1 par Le Bélier est confirmé par OpenStreetMap et par un descriptif de randozone.com. Mais le chemin direct le rejoint près du col de Fourche et de Grand Sable, ce que la fiche ne disait pas.

**Simplon, deux tronçons confondus.** Les deux avis ne se recouvrent presque pas : 2,7 km par le Grund, Mittubäch et Taferna pour les chutes de pierres, 1,7 km vers Guggili pour le glissement. La fiche les présentait comme un seul passage.

**Venoge, lieux trop vagues.** Le chemin de la Venoge est à la limite de Denges et d'Ecublens, une dizaine de kilomètres au sud de Cossonay. Les rives de la Venoge sont sur l'étape Orbe ↔ Cossonay, absente de la fiche.

**Göschenen et lac Bleu, conformes.** Dates, longueurs, motifs, étapes et absence de déviation vérifiés.

## À traiter au prochain run (agent de veille)

1. **Via Francigena, Bois là Bas (Bretonnières, Vaud)** : le flux suisse porte un avis de fermeture sans déviation sur le tronçon 70.2, id 2603034, du 06/10/2026 au 27/02/2027 (arbres secs menaçant le sentier). Aucune trace dans le dépôt. Décider d'une fiche.
2. **Via Francigena, Pissevache (Vernayaz, Valais)** : fermeture avec déviation sur le tronçon 70.7, id 2603239, du 12/10/2026 au 31/01/2027, elle aussi absente du dépôt. Décider d'une fiche.
3. **La Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : le 01/01, constater l'état de la Onzième Ligne ; vers le 15/01/2027, celui du Trou de Fer. Recouper le tracé du GR® R1 entre le col de Fourche et Grand Sable avec une carte IGN ou le comité. RandoMafate donne encore le sentier des Laves fermé, sans distinguer le tronçon rouvert à Sainte-Rose.
4. **Arolla, lac Bleu** `fermeture|CH-Valais-Arolla|chemin-des-cols-alpins-Arolla-Lac-bleu-passerelles-demontees|2026-11-26` : source unique ; vérifier si la Haute Route Chamonix ↔ Zermatt emprunte ce passage.
5. **Simplon** `fermeture|CH-Valais-Simplon|Stockalperweg-Grund-Mittubach-chutes-de-pierres|2025-05-29` : l'avis 2607862 est encore provisoire et sans déviation ; suivre sa validation.
6. **Viella** `fermeture|FR-PYR-O-Viella|sentiers-foret-Ayre-mouvements-de-terrain-ancien-trace-GR10|2026-03-11` : trancher la sévérité (voir Recommandations) ; demander au comité FFRandonnée 65 si le GR®10F est encore balisé et par où il est dévié ; trouver la décision de l'ONF.
7. **Chemin de la Mâture** `reroutage|Aspe-64-Chemin-Mature|eboulement-devie-col-Arras|2026-01-05` : la page de la FFRandonnée est en erreur 404 et l'office de tourisme ne parle plus du chemin. Trouver une source en ligne pour la déviation par le col d'Arras, que la fiche dit officielle et balisée, et l'état réel du chemin (mairie d'Etsaut).
8. **Recueils des Hautes-Pyrénées** : lire le n°398, absent de la copie locale, et les n°420 à 444. Sans effet sur la clôture de l'interdiction du feu, mais un autre arrêté d'accès peut s'y trouver.
9. **Chronologies des alertes rouges** : la dernière entrée date du 26/12 pour Ault, Veio, Ariège, Bois Noir et Sancy. Les portions et les dates de relecture sont à jour. La Réunion et la Drôme sont soldées.
10. **Argelès ↔ Cerbère** `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` : trouver les arrêtés municipaux d'Argelès-sur-Mer (Porteils), de Banyuls-sur-Mer (Grandes Elmes) et de Cerbère (Aloès ↔ RD914), ou interroger la communauté de communes, pour trancher entre son avis d'août et celui du comité FFRandonnée du 19/09.
11. **Via Francigena, Veio** `fermeture|IT-Centre-Veio|via-francigena-campetti-mola-isola-farnese|2026-02-13` et `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : page des alertes de viefrancigene.org vide au navigateur le 27/12, non retentée le 28/12 ; albo pretorio du parc.
12. **Gryon** `fermeture|CH-VALAIS-VAUD-Gryon|Tour-des-Alpes-vaudoises-sentier-de-Sorepont-glissement|2026-12-23` : source unique ; chercher un avis de la commune.
13. **Champ `statut:` en retard sur `verif:`** : Gaitanejo au 22/11, Fontainebleau au 18/12, Prato La Corte. Champ invisible du lecteur. Les fiches suisses sont soldées.
14. **Pelmo et Staulanza** `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10`, `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` : chercher un acte postérieur au 10/09 sur le parking, et l'état des sentiers 472 et 480 depuis août. Vérifier aussi le tracé exact de l'Alta Via 1 entre Città di Fiume et le Passo Staulanza : la fiche le place vers le Rifugio Venezia, d'après la presse.
15. **Montasio** `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04` : source unique du 04/09/2026 ; interroger le CAI ou la commune.
16. **Alpes-Maritimes** `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` : arrêté, motif et limites de la fermeture à Séranon.
17. **Aude** `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : début janvier, fin de la déviation de Villesèque-des-Corbières. Texte de l'arrêté du 13/05/2026 à trouver ; arrêté du 21/08/2026 rouvrant 80 % d'un massif, sans territoire identifié, toujours à élucider.
18. **Hérault** `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : date du débalisage, à chercher dans l'infolettre du comité.
19. **Drôme** `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` : carte dynamique de la préfecture et association « Sur les pas des Huguenots » pour une déviation du GR®95 et du GR®965 (page du comité relue le 27/12, rien sur Justin).
20. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : confirmer la fermeture de la Massada auprès d'une autre source que l'ADT ; état du balisage entre la cabane d'Espugues et le GR®10.
21. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : trouver l'acte municipal de réouverture (V43/2025 non lu) et l'état du sentier des sources du Guiers Mort.
22. **Obersteinbach** `fermeture|FR-EST-BasRhin-Obersteinbach|GR53-lavoir-gabelfels-tornade|2026-08-04` : rouvrir le PDF cité et interroger l'ONF ou la mairie.
23. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : relire Cerbère, non relu depuis plusieurs passages.
24. **St Bees** : page du National Trail Coast to Coast à lire ; annonce de réouverture à suivre.
25. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` : où passe la déviation d'environ 2 km, et pour quel public.
26. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : source locale sur l'ouvrage démonté.
27. **Saint-Maurice** : échéance au 31/12/2026, à relire à partir du 01/01/2027. **Lancieux** : fin de chantier annoncée pour décembre, à relire début janvier.
28. Chronologie du 23/12 absente : six fiches du South West Coast Path, Finistère érosion, rade de Brest (reporté, non recontrôlé).
29. Points reportés du 21/12, non recontrôlés :
    - Muskiz, baignade et GR®65 (Lot) : chronologie sans entrée au 28/12 (GR®65 : avis relu le 29/12, inchangé) ;
    - Sierra Nevada : chronologie à compléter ;
    - Teide, TANAP (contradiction Predné Solisko et Baranec), et la liste du 15/12 ;
    - Biellese/Coggiola : ordonnance n°34 et état de G1, G1A, G10A, G5 et H31 ;
    - Cap Fréhel, Piriac, Amroth, Brière : mairies, cartes ou liste du Wales Coast Path toujours non lues.

Soldés depuis le 28/12 : relecture de la page de l'ONF pour le Trou de Fer, `statut:` des fiches suisses, chronologies de La Réunion et de la Drôme. Non recontrôlés ce jour, repris tels quels : les points 6 à 8, 10 à 12 et 14 à 29, sauf la page GR®65, et la relecture des sources déjà citées pour Veio, la Drôme, l'Ariège, la Chartreuse et les fiches suisses, inchangées.

## Recommandations (non appliquées)

- **Viella, SÉVÉRITÉ** : passer d'INFO à MOYENNE (inchangé, motif au verdict du 28/12 : le descriptif de la FFRandonnée fait encore passer le GR®10F par la forêt fermée).
- **Veio, PERTINENCE** : les deux fiches décrivent le même blocage. Les garder séparées tant que les actes diffèrent, mais les relire toujours ensemble (inchangé).
- **Aude, PERTINENCE** : recentrer la fiche sur Ribaute et le GR®367 (inchangé).
- **Hérault, GR® de Pays, PERTINENCE** : clôture après quelques semaines d'affichage (inchangé).
- **Alpes-Maritimes, PERTINENCE** : retirer Beuil (GR®52A) et Roquefort-les-Pins si la page les enlève (inchangé).
- **Albères, PERTINENCE** : clôture ou recentrage sur Villelongue-dels-Monts et Cerbère (inchangé).
- **Écrins GR®54, PERTINENCE** : passage en information ou suspension hivernale (inchangé).
- **Chartreuse, SÉVÉRITÉ** : reporter au champ `sev:` le motif de la MOYENNE (inchangé).
- **Moundelhs, PERTINENCE** : clôture à envisager (inchangé).
- Recommandations antérieures, inchangées : Teide, Oppenau, Obersteinbach, Piriac, Finistère érosion.

## Corrections appliquées par le vérificateur

- `fermeture|CH-Valais-Simplon|Stockalperweg-Grund-Mittubach-chutes-de-pierres|2025-05-29` (CONCORDANCE avec la source) : deux tronçons distingués, longueur de la déviation ajoutée (11,4 km).
- `fermeture|CH-Vaud-Venoge|Via-Francigena-Cossonay-Penthalaz-chemin-de-la-Venoge-deviations|2024-02-22` (CONCORDANCE) : étape Orbe ↔ Cossonay et communes ajoutées.
- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` (HONNÊTETÉ) : jonctions avec le GR® R1 et absence de carte signalées, source randozone.com ajoutée, libellé de la page de l'ONF mis au 29/12.
- Tirets cadratins retirés du `statut:` de cinq fiches, dont Göschenen et lac Bleu.
- Digest : mêmes corrections pour le Simplon, la Venoge et La Réunion.

`python3 site/verif_faits.py`, avant mes corrections : 6 signalements sur 22 fiches, tous examinés. Ce sont les dates de relecture, le n° de l'arrêté de La Réunion, l'année 2027 et les n° de recueils de la Drôme.

`python3 site/build_site.py` : OK (QA passée), 90 actives, 93 clôturées, 161 digests. `python3 site/audit_qualite.py --ecrire` : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS. Aucun constat de l'audit. |
| 2. Concordance interne | 2 FAIL corrigés : Simplon, Venoge. |
| 3. Honnêteté | 1 FAIL corrigé : jonctions du GR® R1 à La Réunion. |
| 4. Pertinence | PASS. Recommandations antérieures inchangées. |
| 5. Sévérité juste | PASS pour les 7 rouges et les 4 fiches créées. |
| 6. Ton | PASS. |
| 7. Source vivante | PASS pour les rouges, sur les copies du jour. |
