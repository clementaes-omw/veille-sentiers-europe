# Verdict qualité du registre, 2027-01-01

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 9 nouveautés (8 HAUTE, 1 MOYENNE, toutes liées à la tempête Éric), 2 changements (La Réunion, Augst) et 1 levée (Saint-Maurice), pour 110 alertes actives.

Entrées : livrables/audit-qualite.md du 01/01 (0 constat), `git diff` et `git status` du jour (35 fiches modifiées, 9 créées), digest et liste à vérifier du 01/01, verdict du 31/12.

Périmètre : 44 fiches et le digest. Contrôle approfondi sur 12 fiches (9 nouvelles, La Réunion, Augst, Saint-Maurice), contrôle léger sur les 32 autres. Constat bloquant restant : aucun.

Lectures web : 7, sur un budget de 8.
- Préfectures de la Manche et de Seine-et-Marne : pages en ligne, conformes aux copies de ce matin. Wikipédia, GR®13 : passage en forêt de Fontainebleau confirmé. Recherche sur le GR®11 : passage en forêt de Fontainebleau confirmé par les résultats (Visorando).
- Sans résultat : deux recherches sur Concarneau ; la page Wikipédia « 11 » est une page d'homonymie.

Copies du jour relues : les deux arrêtés de la Manche et l'arrêté de Plévenon à l'image, celui de Seine-et-Marne à l'image (2 pages sur 3, articles 1 à 5), ceux du Morbihan et des Yvelines en texte, les pages de l'Orne, d'Achères, de Binic-Étables et de Camaret, le flux suisse, l'affiche de Rheinlehne, la page de l'ONF de La Réunion, RandoMafate, le bulletin de Météo-France.

Non vérifié par moi :
- l'article d'Ouest-France sur Concarneau : aucune copie de son texte dans le dossier du jour ;
- les arrêtés municipaux de Binic-Étables et de Camaret et l'arrêté de l'Orne, que la veille n'a pas trouvés non plus ;
- les 32 fiches du contrôle léger au-delà des copies du jour ; le recueil n°198 de l'Ariège n'a été parcouru que par mots-clés, certaines pages pouvant être des images ;
- l'état des sentiers après 7h15 ce matin, la tempête étant en cours.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code ni aucun fichier de referentiel/, et je n'ai fait aucune opération git qui écrit.

## Points de fond

**Les huit fermetures rouges de la tempête sont fondées.** Dates, heures et périmètres concordent avec les textes ou les pages officielles. Le GR® est nommé à Plévenon et à Binic-Étables. Ailleurs, l'interdiction vise le sentier du littoral, les sentiers côtiers ou tous les sentiers en forêt.

**La Manche, un titre trop large.** Il disait la côte ouest interdite. L'arrêté vise les plages, les forêts et les parcs, et ne nomme pas le sentier. Le titre est corrigé.

**Alertes rouges anciennes, la date de relecture ne suivait pas.** Six fiches portaient `verif: 2027-01-01`, mais leur texte affiché disait encore « au 31/12/2026 ». C'est le défaut n°1 du registre. Les copies du jour ne montrent aucune levée : les dates sont alignées.

**Saint-Maurice, une seconde fermeture subsistait.** L'avis de la Via Francigena a bien disparu du flux. L'avis n°2600620 ferme toujours le passage sous-voie de la gare jusqu'au 30/07/2027, sans citer d'itinéraire. La fiche clôturée le dit maintenant.

## Verdict des fiches en contrôle approfondi

| Fiche | Verdict |
| --- | --- |
| `fermeture\|FR-NOR-Manche\|GR223-cote-ouest-et-forets-publiques-tempete-Eric\|2027-01-01` | PASS après correction du titre |
| `fermeture\|FR-BRE-Morbihan\|GR34-littoral-Guidel-Quiberon-et-forets-tempete-Eric\|2027-01-01` | PASS. L'article 1 ne porte pas d'horaire ; la page de la préfecture donne 6h à 15h |
| `fermeture\|Cotes-Armor-Plevenon\|GR34-Greves-d-en-Bas-Cap-Frehel-Port-Nieux-tempete-Eric\|2026-12-31` | PASS après ajout de la déviation existante |
| `fermeture\|FR-BRE-Finistere-Camaret\|GR34-sentiers-cotiers-tempete-Eric\|2026-12-31` | PASS |
| `fermeture\|Cotes-Armor-Binic-Etables-sur-Mer\|GR34-ensemble-des-sentiers-tempete-Eric\|2027-01-01` | PASS |
| `fermeture\|FR-IDF-CVL-Seine-et-Marne\|toutes-forets-tempete-Eric\|2026-12-31` | PASS après précision sur l'horaire de vigilance |
| `fermeture\|FR-NOR-Orne\|massifs-forestiers-tempete-Eric\|2027-01-01` | PASS |
| `fermeture\|FR-IDF-CVL-Yvelines\|bois-et-forets-tempete-Eric\|2027-01-01` | PASS |
| `fermeture\|FR-BRE-Finistere-Concarneau\|GR34-sentiers-de-randonnee-tempete-Eric\|2027-01-01` | PASS avec réserve : source unique, non relue par moi |
| `fermetures-sentiers\|Réunion-974\|AP-2026-693\|2026-05-21` | PASS après ajout de l'état affiché par RandoMafate |
| `fermeture\|CH-EST-Augst\|ViaRhenana-rives-du-Rhin-chemin-impraticable\|2026-12-30` | PASS. Mesuré sur le flux : 983 m fermés à Rheinlehne, 1 099 m de déviation, 2 010 m fermés à Augst |
| `fermeture\|CH-VALAIS-VAUD-Saint-Maurice\|Via-Francigena-travaux-deviation\|2026-10-16` | PASS, clôture fondée, après ajout du passage de la gare |

## Contrôle léger

- Fiches suisses : PASS. Les avis cités sont dans le fichier du 01/01, sauf le n°2600749 de Frutigen, absence déjà expliquée par la fiche.
- Brest, Lannion, Trébeurden, Batz-sur-Mer : PASS, pages inchangées ce matin. À Brest, les rafales de 100 à 130 km/h sont conformes à la page.
- Ault, Veio, Ariège, Drôme, Bois Noir, Sancy : PASS après alignement des dates.
- Teide, La Mierla : PASS après précision. Padjelantaleden : PASS, le pont est toujours donné comme retiré.
- Mormal : PASS, la copie du jour de la page de l'ONF confirme l'accès limité et la réouverture progressive.

## À traiter au prochain run (agent de veille)

1. **Tempête Éric, le 02/01** : clôturer ou prolonger, dans l'ordre des échéances, Brest (01/01 à 18h), Binic-Étables (01/01), Plévenon (02/01 à 8h), Camaret (02/01 à 9h), Morbihan (littoral 01/01 à 15h, forêts 02/01 à 10h), Yvelines (02/01 à 12h). Estimée au 02/01 : Batz-sur-Mer. Sans date : Lannion, Trébeurden, Concarneau. À défaut de réouverture publiée, écrire au lecteur que l'échéance est passée sans confirmation.
2. **Manche** `fermeture|FR-NOR-Manche|GR223-cote-ouest-et-forets-publiques-tempete-Eric|2027-01-01` : la partie littoral expire le 01/01 à 20h. Dès le 02/01, recentrer titre, portion et sévérité sur les forêts publiques, et chercher la levée.
3. **Le 04/01** : Orne à 8h ; Seine-et-Marne, dont l'arrêté ne dit pas si la journée est incluse.
4. **Concarneau** `fermeture|FR-BRE-Finistere-Concarneau|GR34-sentiers-de-randonnee-tempete-Eric|2027-01-01` : trouver l'arrêté et la date de fin. Sans source officielle au 02/01 au soir, dire au lecteur que rien ne confirme que la fermeture dure encore.
5. **Batz-sur-Mer** `fermeture|Loire-Atlantique-Batz-sur-Mer|GR34-port-Saint-Michel-baie-du-Grand-Mathieu-tempete-Eric|2026-12-30` : trouver un arrêté qui vise le sentier côtier. **Pleumeur-Bodou** : arrêté annoncé par Ouest-France, toujours non confirmé.
6. **Mormal** `fermeture|FR-EST-Nord-Mormal|GR122-foret-domaniale-sentiers-chablis-orage-tempete-Austen|2026-06-27` : état du GR®122 et date de réouverture.
7. **Augst** `fermeture|CH-EST-Augst|ViaRhenana-rives-du-Rhin-chemin-impraticable|2026-12-30` : cause à trancher auprès de la commune ou du canton ; fins annoncées les 29 et 31/01.
8. **La Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : Onzième Ligne dès le 04/01, Trou de Fer vers le 15/01. Recouper le GR® R1 entre le col de Fourche et Grand Sable avec une carte IGN ou le comité.
9. **Cap Fréhel** `incendie|GR34-CapFrehel|fermeture-lande-fort-la-latte|2026-07-15` : non relue depuis le 23/12, alors que la fiche de Plévenon renvoie désormais à sa déviation.
10. **Dates dans le texte affiché** : quand `verif:` avance, avancer aussi « au JJ/MM » dans la portion et la validité, si la source citée a été relue. La phrase de la Drôme sur la page du comité FFRandonnée reste datée du 31/12, faute de copie du jour.
11. **Journal de veille** : pas de ligne du 01/01 au moment de ce contrôle.
12. **Amroth** `fermeture|UK-Wales-Pembrokeshire-Amroth|PCP-glissement-falaise|2024-11` : obtenir du Pembrokeshire County Council ou du parc national la confirmation du tracé réaligné. Si elle vient, clôturer.
13. **Flimby** `fermeture|UK-Cumbria-Flimby|England-Coast-Path-Furnace-Gill-passerelle|2027-01-04` : après le 04/01/2027, constater l'entrée en vigueur et remettre la portion au présent.
14. **Bretagne** : Lancieux, Plérin, Cap Fréhel, Dinard, Saint-Briac, Piriac et Brière n'ont pas été relues le 30/12 (pages des comités refusées). Lancieux en premier, sa fin de chantier est annoncée pour décembre.
15. **Wales Coast Path, sans fiche** : Newport Transporter Bridge (déviation depuis le 30/06/2026, jusqu'à nouvel ordre) est comparable à Rover Way, décider d'une fiche ; Old Colwyn a un trottoir en face, intérêt moindre ; Port Talbot, sentiers 92 et 93, à examiner.
16. **Arolla, lac Bleu** `fermeture|CH-Valais-Arolla|chemin-des-cols-alpins-Arolla-Lac-bleu-passerelles-demontees|2026-11-26` : source unique ; vérifier si la Haute Route Chamonix ↔ Zermatt emprunte ce passage.
17. **Simplon** `fermeture|CH-Valais-Simplon|Stockalperweg-Grund-Mittubach-chutes-de-pierres|2025-05-29` : l'avis 2607862 est encore provisoire et sans déviation ; suivre sa validation.
18. **Viella** `fermeture|FR-PYR-O-Viella|sentiers-foret-Ayre-mouvements-de-terrain-ancien-trace-GR10|2026-03-11` : trancher la sévérité (voir Recommandations) ; demander au comité FFRandonnée 65 si le GR®10F est encore balisé et par où il est dévié ; trouver la décision de l'ONF.
19. **Chemin de la Mâture** `reroutage|Aspe-64-Chemin-Mature|eboulement-devie-col-Arras|2026-01-05` : la page de la FFRandonnée est en erreur 404 et l'office de tourisme ne parle plus du chemin. Trouver une source en ligne pour la déviation par le col d'Arras, que la fiche dit officielle et balisée, et l'état réel du chemin (mairie d'Etsaut).
20. **Recueils des Hautes-Pyrénées** : lire le n°398, absent de la copie locale, et les n°420 à 444. Sans effet sur la clôture de l'interdiction du feu, mais un autre arrêté d'accès peut s'y trouver.
21. **Chronologies des alertes rouges** : la dernière entrée date du 26/12 pour Ault, Veio, Ariège et Bois Noir. Les portions et les dates de relecture sont à jour. Sancy et la Drôme sont soldés.
22. **Argelès ↔ Cerbère** `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` : trouver les arrêtés municipaux d'Argelès-sur-Mer (Porteils), de Banyuls-sur-Mer (Grandes Elmes) et de Cerbère (Aloès ↔ RD914), ou interroger la communauté de communes, pour trancher entre son avis d'août et celui du comité FFRandonnée du 19/09.
23. **Via Francigena, Veio** `fermeture|IT-Centre-Veio|via-francigena-campetti-mola-isola-farnese|2026-02-13` et `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : page des alertes de viefrancigene.org vide au navigateur le 27/12, non retentée le 28/12 ; albo pretorio du parc. Le 30/12, le site du parc ne répond ni à la veille ni à mon contrôle : retenter le décret T00008.
24. **Gryon** `fermeture|CH-VALAIS-VAUD-Gryon|Tour-des-Alpes-vaudoises-sentier-de-Sorepont-glissement|2026-12-23` : source unique ; chercher un avis de la commune.
25. **Champ `statut:` en retard sur `verif:`** : Gaitanejo au 22/11, Fontainebleau au 18/12, Prato La Corte. Champ invisible du lecteur. Les fiches suisses sont soldées.
26. **Pelmo et Staulanza** `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10`, `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` : chercher un acte postérieur au 10/09 sur le parking, et l'état des sentiers 472 et 480 depuis août. Vérifier aussi le tracé exact de l'Alta Via 1 entre Città di Fiume et le Passo Staulanza : la fiche le place vers le Rifugio Venezia, d'après la presse.
27. **Montasio** `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04` : source unique du 04/09/2026 ; interroger le CAI ou la commune.
28. **Alpes-Maritimes** `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` : arrêté, motif et limites de la fermeture à Séranon.
29. **Aude** `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : début janvier, fin de la déviation de Villesèque-des-Corbières. Texte de l'arrêté du 13/05/2026 à trouver ; arrêté du 21/08/2026 rouvrant 80 % d'un massif, sans territoire identifié, toujours à élucider.
30. **Hérault** `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : date du débalisage, à chercher dans l'infolettre du comité.
31. **Drôme** `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` : carte dynamique de la préfecture et association « Sur les pas des Huguenots » pour une déviation du GR®95 et du GR®965 (page du comité relue le 27/12, rien sur Justin).
32. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : confirmer la fermeture de la Massada auprès d'une autre source que l'ADT ; état du balisage entre la cabane d'Espugues et le GR®10.
33. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : trouver l'acte municipal de réouverture (V43/2025 non lu) et l'état du sentier des sources du Guiers Mort.
34. **Obersteinbach** `fermeture|FR-EST-BasRhin-Obersteinbach|GR53-lavoir-gabelfels-tornade|2026-08-04` : rouvrir le PDF cité et interroger l'ONF ou la mairie.
35. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : relire Cerbère, non relu depuis plusieurs passages.
36. **St Bees** : page du National Trail Coast to Coast à lire ; annonce de réouverture à suivre. Ajouter `England Coast Path` au champ `sentiers:` de cette fiche, puis une ligne à `referentiel/sentiers-pages.csv` : le sentier aura deux alertes avec Flimby.
37. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` : où passe la déviation d'environ 2 km, et pour quel public.
38. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : source locale sur l'ouvrage démonté.
39. Chronologie du 23/12 absente : six fiches du South West Coast Path, Finistère érosion, rade de Brest (reporté, non recontrôlé).
40. Points reportés du 21/12, non recontrôlés :
    - Muskiz, baignade et GR®65 (Lot) : chronologie sans entrée au 28/12 (GR®65 : avis relu le 29/12, inchangé) ;
    - Sierra Nevada : chronologie à compléter ;
    - Teide, TANAP (contradiction Predné Solisko et Baranec), et la liste du 15/12 ;
    - Biellese/Coggiola : ordonnance n°34 et état de G1, G1A, G10A, G5 et H31 ;
    - Cap Fréhel, Piriac, Brière : mairies ou cartes toujours non lues.

Les points 12 et suivants sont repris du verdict du 31/12 et non recontrôlés, sauf la relecture des sources déjà citées pour les fiches suisses et les alertes rouges. Leurs dates sont celles des verdicts d'origine.

## Recommandations (non appliquées)

- **Manche, SÉVÉRITÉ** : HAUTE justifiée aujourd'hui. À partir du 02/01, passer en MOYENNE si seules les forêts publiques restent fermées et qu'aucun tronçon du GR®223 n'est identifié comme bloqué.
- **Concarneau, SÉVÉRITÉ** : garder MOYENNE. Passer en HAUTE si l'arrêté est lu.
- **Batz-sur-Mer, SÉVÉRITÉ** : inchangé. Passer en HAUTE si un acte vise le sentier ou si la commune confirme.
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

- `fermeture|FR-NOR-Manche|GR223-cote-ouest-et-forets-publiques-tempete-Eric|2027-01-01` (CONCORDANCE) : titre ramené aux plages et aux forêts.
- `fermeture|Cotes-Armor-Plevenon|GR34-Greves-d-en-Bas-Cap-Frehel-Port-Nieux-tempete-Eric|2026-12-31` : rappel de la déviation balisée entre le Cap Fréhel et le Fort La Latte, d'après la fiche de l'incendie.
- `fermeture|FR-IDF-CVL-Seine-et-Marne|toutes-forets-tempete-Eric|2026-12-31` : la préfecture donne deux horaires de vigilance, 10h à 20h et 12h à 20h20.
- `fermeture|FR-BRE-Finistere-Concarneau|GR34-sentiers-de-randonnee-tempete-Eric|2027-01-01` (HONNÊTETÉ) : la source précise que l'article est lu par extraits.
- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : état affiché par RandoMafate, dans la chronologie.
- `fermeture|CH-VALAIS-VAUD-Saint-Maurice|Via-Francigena-travaux-deviation|2026-10-16` : passage sous-voie de la gare toujours fermé.
- Ault, Veio (Campetti), Ariège (Bordes-Uchentein), Drôme (Justin), Bois Noir, Sancy (CONCORDANCE) : « au 31/12/2026 » devient « au 01/01/2027 » dans les textes affichés.
- `conditions|ES-CANARIAS-Tenerife|teide-sept-sentiers-pic-neige-glace|2026-11-01` : aucune levée « trouvée », et non « publiée », le site officiel n'ayant pas été relu.
- La Mierla : l'avis du GR®10-ES reste dans la liste d'actualités du site.
- Digest : mêmes précisions pour Plévenon, Concarneau, La Réunion et Saint-Maurice.

`python3 site/verif_faits.py` : 14 signalements, tous examinés. Ce sont les dates de relecture, les données de l'avis de Rheinlehne, les rafales de 130 km/h à Brest et la réécriture de la clôture de Saint-Maurice.

`python3 site/build_site.py` : OK (QA passée), 110 actives, 94 clôturées, 164 digests. `python3 site/audit_qualite.py` : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 44 fiches. Les échéances de la tempête tombent entre ce soir et le 04/01. |
| 2. Concordance interne | 7 FAIL corrigés : la Manche et six alertes rouges anciennes. |
| 3. Honnêteté | 2 FAIL corrigés : Concarneau et le Teide. |
| 4. Pertinence | PASS. Clôture de Saint-Maurice fondée. |
| 5. Sévérité juste | PASS pour les rouges. La Manche est à revoir dès le 02/01. |
| 6. Ton | PASS. |
| 7. Source vivante | PASS avec réserve : Ouest-France (Concarneau) refuse l'accès, et le site du parc de Veio ne répond pas, l'interdiction étant confirmée par la page du parc archéologique. |
