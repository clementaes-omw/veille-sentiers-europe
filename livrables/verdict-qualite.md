# Verdict qualité du registre, 2026-12-30

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 6 nouveautés (Flimby, Bretonnières, Vernayaz, Llanfaethlu, Porthdinllaen, Cardiff, toutes en MOYENNE) et 1 changement (Amroth, MOYENNE), pour 96 alertes actives.

Entrées : livrables/audit-qualite.md du 30/12 (3 constats, 0 bloquant), `git diff` du jour (38 fiches modifiées, 6 créées), verdict du 29/12, digest et liste à vérifier du 30/12.

Périmètre : 44 fiches et le digest. Contrôle approfondi sur 14 fiches (les 6 nouvelles, Amroth, les 7 rouges). Les 30 autres sont contrôlées sur leurs modifications du jour et, quand une copie existe, sur la présence de l'avis. Constat bloquant restant : aucun.

Lectures web : 10, sur un budget de 10.
- PDF de l'arrêté de La Réunion, PDF du Bois Noir, image de l'arrêté d'Ault, recueil n°423 de la Drôme : en ligne (le dernier au second essai).
- Recueil n°134 de l'Ariège : deux échecs de connexion. Décret du parc de Veio : un échec.
- Amroth : une recherche et un article du Tenby Observer du 07/03/2025, sans acte de réouverture.

Copies du jour relues : flux suisse (les avis des fiches suisses actives, tous présents ; tracés de Bretonnières et Vernayaz mesurés), Wales Coast Path et ses 3 cartes à l'image, Pembrokeshire, Cumberland (liste, avis, plan), South West Coast Path, FFRandonnée 29 et 76, ONF, RandoMafate, Ault, Ariège, Drôme, Die, L'Argentière-la-Bessée, Sancy, musée étrusque, Ille-et-Vilaine.

Non vérifié par moi :
- les vigilances de Météo-France annoncées au digest : la copie ne donne pas les niveaux, et le journal de veille dit les tenir de la presse ;
- l'étape Orbe ↔ Cossonay pour Bretonnières et l'étape Saint-Maurice ↔ Martigny pour Vernayaz, reprises de la veille (numéros de tronçon 70.2 et 70.7 conformes) ;
- le contenu des PDF des alertes rouges, contrôlés sur leur présence en ligne seulement ;
- l'état réel du terrain à Amroth.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code et je n'ai fait aucune opération git qui écrit.

## Points de fond

**Les six fiches nouvelles sont conformes à leurs sources.** Dates, lieux, motifs, longueurs et déviations concordent. Trois précisions manquaient : l'étendue du tronçon barré à Llanfaethlu, le passage de la déviation à Cardiff, et la condition de panneaux posés à Flimby.

**Amroth, fiche honnête, à garder active.** Le Wales Coast Path écrit que le tracé réaligné est ouvert (note du 04/11/2026), mais garde Amroth dans son tableau des déviations en cours. Le parc national affiche toujours son avis de novembre 2024. La fiche expose les deux versions sans trancher. Le constat de l'audit était un faux positif : le 04/11/2026 est la date d'une note, pas une échéance. La validité est reformulée.

**Rouges, aucune levée trouvée.** Les 7 interdictions restent adossées à un acte ou à une source officielle. L'ONF présente l'arrêté de La Réunion comme daté du 26 décembre ; la fiche explique déjà l'écart avec la date signée du 29.

## Verdict des fiches en contrôle approfondi

| Fiche | Verdict |
| --- | --- |
| `fermeture\|CH-Vaud-Bretonnieres\|Via-Francigena-Bois-la-Bas-arbres-secs\|2026-10-06` | PASS (667 m mesurés) |
| `fermeture\|CH-Valais-Vernayaz\|Via-Francigena-Pissevache-travaux-deviation\|2026-10-12` | PASS (635 m fermés, 569 m déviés) |
| `fermeture\|UK-Cumbria-Flimby\|England-Coast-Path-Furnace-Gill-passerelle\|2027-01-04` | PASS, complétée |
| `fermeture\|UK-Wales-Anglesey\|Wales-Coast-Path-Llanfaethlu-glissement\|2026-02-17` | PASS, complétée |
| `fermeture\|UK-Wales-Gwynedd\|Wales-Coast-Path-Porthdinllaen-glissement\|2026-04-02` | PASS |
| `fermeture\|UK-Wales-Cardiff\|Wales-Coast-Path-Rover-Way-defense-cotiere\|2026-06-08` | PASS, complétée |
| `fermeture\|UK-Wales-Pembrokeshire-Amroth\|PCP-glissement-falaise\|2024-11` | PASS après réécriture de la validité |
| Ault (HAUTE) | PASS |
| Veio (HAUTE) | PASS, décret du parc injoignable ce jour, interdiction confirmée par le musée étrusque |
| La Réunion (HAUTE) | PASS |
| Ariège (HAUTE) | PASS, arrêté non rouvert ce jour (échec de connexion), liste des recueils lue |
| Drôme (HAUTE) | PASS après mise à jour de la portion |
| Bois Noir (HAUTE) | PASS |
| Sancy (HAUTE) | PASS après mise à jour de la portion |

## À traiter au prochain run (agent de veille)

1. **Amroth** `fermeture|UK-Wales-Pembrokeshire-Amroth|PCP-glissement-falaise|2024-11` : obtenir du Pembrokeshire County Council ou du parc national la confirmation du tracé réaligné. Si elle vient, clôturer.
2. **Flimby** `fermeture|UK-Cumbria-Flimby|England-Coast-Path-Furnace-Gill-passerelle|2027-01-04` : après le 04/01/2027, constater l'entrée en vigueur et remettre la portion au présent.
3. **Bretagne** : Lancieux, Plérin, Cap Fréhel, Dinard, Saint-Briac, Piriac et Brière n'ont pas été relues le 30/12 (pages des comités refusées). Lancieux en premier, sa fin de chantier est annoncée pour décembre.
4. **Wales Coast Path, sans fiche** : Newport Transporter Bridge (déviation depuis le 30/06/2026, jusqu'à nouvel ordre) est comparable à Rover Way, décider d'une fiche ; Old Colwyn a un trottoir en face, intérêt moindre ; Port Talbot, sentiers 92 et 93, à examiner.
5. **La Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : le 01/01, constater l'état de la Onzième Ligne ; vers le 15/01/2027, celui du Trou de Fer. Recouper le tracé du GR® R1 entre le col de Fourche et Grand Sable avec une carte IGN ou le comité. RandoMafate donne encore le sentier des Laves fermé, sans distinguer le tronçon rouvert à Sainte-Rose.
6. **Arolla, lac Bleu** `fermeture|CH-Valais-Arolla|chemin-des-cols-alpins-Arolla-Lac-bleu-passerelles-demontees|2026-11-26` : source unique ; vérifier si la Haute Route Chamonix ↔ Zermatt emprunte ce passage.
7. **Simplon** `fermeture|CH-Valais-Simplon|Stockalperweg-Grund-Mittubach-chutes-de-pierres|2025-05-29` : l'avis 2607862 est encore provisoire et sans déviation ; suivre sa validation.
8. **Viella** `fermeture|FR-PYR-O-Viella|sentiers-foret-Ayre-mouvements-de-terrain-ancien-trace-GR10|2026-03-11` : trancher la sévérité (voir Recommandations) ; demander au comité FFRandonnée 65 si le GR®10F est encore balisé et par où il est dévié ; trouver la décision de l'ONF.
9. **Chemin de la Mâture** `reroutage|Aspe-64-Chemin-Mature|eboulement-devie-col-Arras|2026-01-05` : la page de la FFRandonnée est en erreur 404 et l'office de tourisme ne parle plus du chemin. Trouver une source en ligne pour la déviation par le col d'Arras, que la fiche dit officielle et balisée, et l'état réel du chemin (mairie d'Etsaut).
10. **Recueils des Hautes-Pyrénées** : lire le n°398, absent de la copie locale, et les n°420 à 444. Sans effet sur la clôture de l'interdiction du feu, mais un autre arrêté d'accès peut s'y trouver.
11. **Chronologies des alertes rouges** : la dernière entrée date du 26/12 pour Ault, Veio, Ariège et Bois Noir. Les portions et les dates de relecture sont à jour. Sancy et la Drôme sont soldés.
12. **Argelès ↔ Cerbère** `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` : trouver les arrêtés municipaux d'Argelès-sur-Mer (Porteils), de Banyuls-sur-Mer (Grandes Elmes) et de Cerbère (Aloès ↔ RD914), ou interroger la communauté de communes, pour trancher entre son avis d'août et celui du comité FFRandonnée du 19/09.
13. **Via Francigena, Veio** `fermeture|IT-Centre-Veio|via-francigena-campetti-mola-isola-farnese|2026-02-13` et `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : page des alertes de viefrancigene.org vide au navigateur le 27/12, non retentée le 28/12 ; albo pretorio du parc. Le 30/12, le site du parc ne répond ni à la veille ni à mon contrôle : retenter le décret T00008.
14. **Gryon** `fermeture|CH-VALAIS-VAUD-Gryon|Tour-des-Alpes-vaudoises-sentier-de-Sorepont-glissement|2026-12-23` : source unique ; chercher un avis de la commune.
15. **Champ `statut:` en retard sur `verif:`** : Gaitanejo au 22/11, Fontainebleau au 18/12, Prato La Corte. Champ invisible du lecteur. Les fiches suisses sont soldées.
16. **Pelmo et Staulanza** `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10`, `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` : chercher un acte postérieur au 10/09 sur le parking, et l'état des sentiers 472 et 480 depuis août. Vérifier aussi le tracé exact de l'Alta Via 1 entre Città di Fiume et le Passo Staulanza : la fiche le place vers le Rifugio Venezia, d'après la presse.
17. **Montasio** `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04` : source unique du 04/09/2026 ; interroger le CAI ou la commune.
18. **Alpes-Maritimes** `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` : arrêté, motif et limites de la fermeture à Séranon.
19. **Aude** `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : début janvier, fin de la déviation de Villesèque-des-Corbières. Texte de l'arrêté du 13/05/2026 à trouver ; arrêté du 21/08/2026 rouvrant 80 % d'un massif, sans territoire identifié, toujours à élucider.
20. **Hérault** `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : date du débalisage, à chercher dans l'infolettre du comité.
21. **Drôme** `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` : carte dynamique de la préfecture et association « Sur les pas des Huguenots » pour une déviation du GR®95 et du GR®965 (page du comité relue le 27/12, rien sur Justin).
22. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : confirmer la fermeture de la Massada auprès d'une autre source que l'ADT ; état du balisage entre la cabane d'Espugues et le GR®10.
23. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : trouver l'acte municipal de réouverture (V43/2025 non lu) et l'état du sentier des sources du Guiers Mort.
24. **Obersteinbach** `fermeture|FR-EST-BasRhin-Obersteinbach|GR53-lavoir-gabelfels-tornade|2026-08-04` : rouvrir le PDF cité et interroger l'ONF ou la mairie.
25. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : relire Cerbère, non relu depuis plusieurs passages.
26. **St Bees** : page du National Trail Coast to Coast à lire ; annonce de réouverture à suivre. Ajouter `England Coast Path` au champ `sentiers:` de cette fiche, puis une ligne à `referentiel/sentiers-pages.csv` : le sentier aura deux alertes avec Flimby.
27. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` : où passe la déviation d'environ 2 km, et pour quel public.
28. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : source locale sur l'ouvrage démonté.
29. **Saint-Maurice** : échéance au 31/12/2026, à relire à partir du 01/01/2027. **Lancieux** : fin de chantier annoncée pour décembre, à relire début janvier.
30. Chronologie du 23/12 absente : six fiches du South West Coast Path, Finistère érosion, rade de Brest (reporté, non recontrôlé).
31. Points reportés du 21/12, non recontrôlés :
    - Muskiz, baignade et GR®65 (Lot) : chronologie sans entrée au 28/12 (GR®65 : avis relu le 29/12, inchangé) ;
    - Sierra Nevada : chronologie à compléter ;
    - Teide, TANAP (contradiction Predné Solisko et Baranec), et la liste du 15/12 ;
    - Biellese/Coggiola : ordonnance n°34 et état de G1, G1A, G10A, G5 et H31 ;
    - Cap Fréhel, Piriac, Brière : mairies ou cartes toujours non lues.

Soldés depuis le 29/12 : fiches de Bretonnières et de Vernayaz créées, liste du Wales Coast Path lue. Les points 5 et suivants sont repris du verdict précédent et non recontrôlés, sauf la relecture des sources déjà citées pour les fiches suisses et les alertes rouges, inchangées.

## Recommandations (non appliquées)

- **Amroth, SÉVÉRITÉ** : si le tracé réaligné est confirmé sans que la fiche puisse être clôturée, la passer en INFO.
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

- `fermeture|UK-Wales-Pembrokeshire-Amroth|PCP-glissement-falaise|2024-11` : validité réécrite, date de relecture ajoutée à la source.
- `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` (CONCORDANCE) : portion mise à l'état du 30/12, entrée de chronologie ajoutée.
- `reglementation|FR-MC-Sancy|GR4-GR30-puy-de-Sancy-cretes-acces-pietons-interdit-domaine-skiable|2026-12-19` (CONCORDANCE) : idem, et date de relecture à la source.
- `fermeture|UK-Wales-Anglesey|Wales-Coast-Path-Llanfaethlu-glissement|2026-02-17` : extrémités du tronçon barré et de la déviation d'après la carte du comté.
- `fermeture|UK-Wales-Cardiff|Wales-Coast-Path-Rover-Way-defense-cotiere|2026-06-08` : passage de la déviation d'après la carte du Cardiff Council.
- `fermeture|UK-Cumbria-Flimby|England-Coast-Path-Furnace-Gill-passerelle|2027-01-04` : interdiction applicable quand les panneaux sont en place.
- Digest : mêmes précisions pour Llanfaethlu et Cardiff ; vigilances attribuées à la presse et non aux bulletins de Météo-France directement.

`python3 site/verif_faits.py` : 4 signalements, tous examinés. Ce sont les dates de relecture (St Bees, GR®21, Bois Noir) et les dates des nouvelles sources d'Amroth.

`python3 site/build_site.py` : OK (QA passée), 96 actives, 93 clôturées, 162 digests. `python3 site/audit_qualite.py --ecrire` : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les fiches contrôlées. Sept fiches bretonnes non relues ce jour, signalées. |
| 2. Concordance interne | 2 FAIL corrigés : Drôme, Sancy. |
| 3. Honnêteté | 1 FAIL corrigé : source des vigilances au digest. |
| 4. Pertinence | PASS. Amroth à clôturer si confirmation. |
| 5. Sévérité juste | PASS pour les 7 rouges et les 6 fiches créées. |
| 6. Ton | PASS. |
| 7. Source vivante | PASS avec réserve : actes de Veio et de l'Ariège injoignables ce jour, sites concernés en échec de connexion et non pages retirées. |
