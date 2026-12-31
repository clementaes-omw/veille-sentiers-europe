# Verdict qualité du registre, 2026-12-31

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 6 nouveautés (Trébeurden, Lannion et Brest en HAUTE ; Batz-sur-Mer, Mormal et Augst en MOYENNE) et 1 changement (La Réunion, HAUTE), pour 102 alertes actives.

Entrées : livrables/audit-qualite.md du 31/12 (1 constat, 0 bloquant), `git diff` et `git status` du jour (31 fiches modifiées, 6 créées), digest et liste à vérifier du 31/12, verdict du 30/12.

Périmètre : 37 fiches et le digest. Contrôle approfondi contre les sources sur 7 fiches (les 6 nouvelles et La Réunion). Contrôle léger sur les 30 autres : modifications du jour et, quand une copie existe, présence de l'avis. Constat bloquant restant : aucun.

Lectures web : 10, sur un budget de 10.
- Lues : ICI Nord (Mormal, 17/09/2026), Ulysse (GR®34 à Batz-sur-Mer), Lannion, Trébeurden (arrêté n°245), Brest, geo.admin.ch (étape de la ViaRhenana). Lannion, Trébeurden et Brest sont inchangées par rapport aux copies de la veille.
- Sans résultat : SchweizMobil (page vide hors navigateur), Batz-sur-Mer (refus 403, copie du jour utilisée), site du parc de Veio (pas de réponse). Accueil de la préfecture de l'Ariège : en ligne, l'arrêté lui-même n'a pas été rouvert.

Copies du jour relues : arrêté n°244 à l'image (2 pages), arrêté n°26-458, décision ONF n°40/2026 et sa carte, page ONF de La Réunion, page ONF de Mormal, Seven Radio, ICI Loire Océan, Tameteo, La Baule, Visorando, flux suisse, Ault, Ariège, Drôme, L'Argentière-la-Bessée, Sancy, musée étrusque, Club Vosgien, TPN, TANAP, Montafon.

Non vérifié par moi :
- l'article d'Ouest-France sur Pleumeur-Bodou, étiqueté HYPOTHÈSE au digest ;
- les niveaux de vigilance sur le site de Météo-France : la fiche et le digest les attribuent à la presse, ce qui est exact ;
- le passage du GR®34 au-delà du port Saint-Michel, vers la baie du Grand Mathieu ;
- le contenu des actes des alertes rouges anciennes, contrôlés sur les listes du jour seulement.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code ni aucun fichier de referentiel/, et je n'ai fait aucune opération git qui écrit.

## Points de fond

**Les trois fermetures rouges du GR®34 sont fondées.** Brest, Lannion et Trébeurden nomment chacune le GR®34 dans un texte officiel. Dates et heures concordent. Seule Trébeurden publie son arrêté.

**La Réunion, une déviation manquait.** La carte annexée à la décision n°40/2026 trace un itinéraire alternatif le long du rempart, entre Le Maïdo et la direction du Grand Bénare. La fiche et le digest n'en parlaient pas. C'est ajouté.

**Mormal, une échéance trop optimiste.** La réouverture totale « espérée pour janvier 2027 » vient d'un article du 17/09/2026, antérieur à la tempête Austen du 23/10. La fiche et le digest la donnaient sans cette réserve. Les 50 km rouverts en septembre sont d'abord des routes.

**Augst, coordonnées inversées.** La fiche donnait les extrémités de la déviation comme celles de la fermeture. Longueurs mesurées sur le flux : 2 010 m fermés, 2 048 m de déviation.

## Verdict des fiches en contrôle approfondi

| Fiche | Verdict |
| --- | --- |
| `fermeture\|Cotes-Armor-Trebeurden\|GR34-ensemble-des-sentiers-tempete-Eric\|2027-01-01` | PASS après précision (date de signature, peines encourues) |
| `fermeture\|Cotes-Armor-Lannion\|GR34-chemin-de-halage-tempete-Eric\|2026-12-31` | PASS, une faute d'accord corrigée |
| `fermeture\|Finistere-Brest\|GR34-sentier-littoral-tempete-Eric\|2026-12-31` | PASS |
| `fermeture\|Loire-Atlantique-Batz-sur-Mer\|GR34-port-Saint-Michel-baie-du-Grand-Mathieu-tempete-Eric\|2026-12-30` | PASS, sévérité à revoir |
| `fermeture\|FR-EST-Nord-Mormal\|GR122-foret-domaniale-sentiers-chablis-orage-tempete-Austen\|2026-06-27` | PASS après correction de l'échéance |
| `fermeture\|CH-EST-Augst\|ViaRhenana-rives-du-Rhin-chemin-impraticable\|2026-12-30` | PASS après correction des coordonnées |
| `fermetures-sentiers\|Réunion-974\|AP-2026-693\|2026-05-21` | PASS après ajout de l'itinéraire alternatif |

## Contrôle léger

- Fiches suisses déjà au registre (19) : PASS. Avis présents dans le fichier du 31/12, dates conformes aux fiches. Le n°2600749 cité par la fiche de Frutigen est absent du flux, ce que sa chronologie explique.
- Alertes rouges anciennes (Ault, Veio, Ariège, Drôme, Bois Noir, Sancy) : PASS, aucune levée dans les copies du jour.
- Obersteinbach, Grand Ballon, Silvretta, TANAP, TPN : PASS. Seule la date de relecture change.

## À traiter au prochain run (agent de veille)

1. **Tempête Éric, le 01/01 au soir puis le 02/01** : relire Brest `fermeture|Finistere-Brest|GR34-sentier-littoral-tempete-Eric|2026-12-31` (fin annoncée le 01/01 à 18h), Batz-sur-Mer `fermeture|Loire-Atlantique-Batz-sur-Mer|GR34-port-Saint-Michel-baie-du-Grand-Mathieu-tempete-Eric|2026-12-30` (fin estimée le 02/01), Lannion `fermeture|Cotes-Armor-Lannion|GR34-chemin-de-halage-tempete-Eric|2026-12-31` et Trébeurden `fermeture|Cotes-Armor-Trebeurden|GR34-ensemble-des-sentiers-tempete-Eric|2027-01-01` (sans date de fin). Clôturer dès qu'une réouverture est publiée. À défaut, écrire au lecteur que l'échéance est passée sans confirmation.
2. **Batz-sur-Mer** : trouver un arrêté qui vise le sentier côtier. Le n°26-458 ne cite que trois parcs. La sévérité en dépend (voir Recommandations).
3. **Pleumeur-Bodou** : confirmer ou écarter l'arrêté annoncé par Ouest-France. Confusion possible avec Trébeurden, dont l'arrêté n°244 est transmis au maire de Pleumeur-Bodou.
4. **Mormal** `fermeture|FR-EST-Nord-Mormal|GR122-foret-domaniale-sentiers-chablis-orage-tempete-Austen|2026-06-27` : état du GR®122 et date de réouverture. La seule échéance connue (janvier 2027) date de septembre, avant la tempête Austen.
5. **Augst** `fermeture|CH-EST-Augst|ViaRhenana-rives-du-Rhin-chemin-impraticable|2026-12-30` : cause à trancher (glissement dans la version allemande, sécheresse dans les trois autres), auprès de la commune ou du canton.
6. **ViaRhenana, sans fiche** : le flux suisse porte sur la même étape un second avis validé, id 2596246, « Site de Rheinlehne », fermeture avec déviation pour travaux du 20/01/2026 au 29/01/2027. Aucune fiche ne le mentionne : décider d'une fiche ou d'un ajout à celle d'Augst.
7. **La Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : dès le 01/01, constater l'état de la Onzième Ligne et corriger la portion, qui la dit fermée en semaine jusqu'au 31/12 ; vers le 15/01/2027, celui du Trou de Fer. Recouper le tracé du GR® R1 entre le col de Fourche et Grand Sable avec une carte IGN ou le comité.
8. **Saint-Maurice** `fermeture|CH-VALAIS-VAUD-Saint-Maurice|Via-Francigena-travaux-deviation|2026-10-16` : l'échéance tombe ce 31/12 ; relire le flux le 01/01, clôturer si l'avis disparaît. **Lancieux** : fin de chantier annoncée pour décembre, à relire début janvier.
9. **Padjelantaleden** `infrastructure|SCAND-SE-Norrbotten-Padjelantaleden|pont-Mielladno-retire|2026-04` : seul constat de l'audit, non relue depuis le 15/11 (46 jours, seuil 45). À relire.
10. **Journal de veille** : `livrables/_veille-log.md` n'a pas de ligne du 31/12 au moment de ce contrôle.
11. **Amroth** `fermeture|UK-Wales-Pembrokeshire-Amroth|PCP-glissement-falaise|2024-11` : obtenir du Pembrokeshire County Council ou du parc national la confirmation du tracé réaligné. Si elle vient, clôturer.
12. **Flimby** `fermeture|UK-Cumbria-Flimby|England-Coast-Path-Furnace-Gill-passerelle|2027-01-04` : après le 04/01/2027, constater l'entrée en vigueur et remettre la portion au présent.
13. **Bretagne** : Lancieux, Plérin, Cap Fréhel, Dinard, Saint-Briac, Piriac et Brière n'ont pas été relues le 30/12 (pages des comités refusées). Lancieux en premier, sa fin de chantier est annoncée pour décembre.
14. **Wales Coast Path, sans fiche** : Newport Transporter Bridge (déviation depuis le 30/06/2026, jusqu'à nouvel ordre) est comparable à Rover Way, décider d'une fiche ; Old Colwyn a un trottoir en face, intérêt moindre ; Port Talbot, sentiers 92 et 93, à examiner.
15. **Arolla, lac Bleu** `fermeture|CH-Valais-Arolla|chemin-des-cols-alpins-Arolla-Lac-bleu-passerelles-demontees|2026-11-26` : source unique ; vérifier si la Haute Route Chamonix ↔ Zermatt emprunte ce passage.
16. **Simplon** `fermeture|CH-Valais-Simplon|Stockalperweg-Grund-Mittubach-chutes-de-pierres|2025-05-29` : l'avis 2607862 est encore provisoire et sans déviation ; suivre sa validation.
17. **Viella** `fermeture|FR-PYR-O-Viella|sentiers-foret-Ayre-mouvements-de-terrain-ancien-trace-GR10|2026-03-11` : trancher la sévérité (voir Recommandations) ; demander au comité FFRandonnée 65 si le GR®10F est encore balisé et par où il est dévié ; trouver la décision de l'ONF.
18. **Chemin de la Mâture** `reroutage|Aspe-64-Chemin-Mature|eboulement-devie-col-Arras|2026-01-05` : la page de la FFRandonnée est en erreur 404 et l'office de tourisme ne parle plus du chemin. Trouver une source en ligne pour la déviation par le col d'Arras, que la fiche dit officielle et balisée, et l'état réel du chemin (mairie d'Etsaut).
19. **Recueils des Hautes-Pyrénées** : lire le n°398, absent de la copie locale, et les n°420 à 444. Sans effet sur la clôture de l'interdiction du feu, mais un autre arrêté d'accès peut s'y trouver.
20. **Chronologies des alertes rouges** : la dernière entrée date du 26/12 pour Ault, Veio, Ariège et Bois Noir. Les portions et les dates de relecture sont à jour. Sancy et la Drôme sont soldés.
21. **Argelès ↔ Cerbère** `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` : trouver les arrêtés municipaux d'Argelès-sur-Mer (Porteils), de Banyuls-sur-Mer (Grandes Elmes) et de Cerbère (Aloès ↔ RD914), ou interroger la communauté de communes, pour trancher entre son avis d'août et celui du comité FFRandonnée du 19/09.
22. **Via Francigena, Veio** `fermeture|IT-Centre-Veio|via-francigena-campetti-mola-isola-farnese|2026-02-13` et `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : page des alertes de viefrancigene.org vide au navigateur le 27/12, non retentée le 28/12 ; albo pretorio du parc. Le 30/12, le site du parc ne répond ni à la veille ni à mon contrôle : retenter le décret T00008.
23. **Gryon** `fermeture|CH-VALAIS-VAUD-Gryon|Tour-des-Alpes-vaudoises-sentier-de-Sorepont-glissement|2026-12-23` : source unique ; chercher un avis de la commune.
24. **Champ `statut:` en retard sur `verif:`** : Gaitanejo au 22/11, Fontainebleau au 18/12, Prato La Corte. Champ invisible du lecteur. Les fiches suisses sont soldées.
25. **Pelmo et Staulanza** `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10`, `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` : chercher un acte postérieur au 10/09 sur le parking, et l'état des sentiers 472 et 480 depuis août. Vérifier aussi le tracé exact de l'Alta Via 1 entre Città di Fiume et le Passo Staulanza : la fiche le place vers le Rifugio Venezia, d'après la presse.
26. **Montasio** `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04` : source unique du 04/09/2026 ; interroger le CAI ou la commune.
27. **Alpes-Maritimes** `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` : arrêté, motif et limites de la fermeture à Séranon.
28. **Aude** `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : début janvier, fin de la déviation de Villesèque-des-Corbières. Texte de l'arrêté du 13/05/2026 à trouver ; arrêté du 21/08/2026 rouvrant 80 % d'un massif, sans territoire identifié, toujours à élucider.
29. **Hérault** `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : date du débalisage, à chercher dans l'infolettre du comité.
30. **Drôme** `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` : carte dynamique de la préfecture et association « Sur les pas des Huguenots » pour une déviation du GR®95 et du GR®965 (page du comité relue le 27/12, rien sur Justin).
31. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : confirmer la fermeture de la Massada auprès d'une autre source que l'ADT ; état du balisage entre la cabane d'Espugues et le GR®10.
32. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : trouver l'acte municipal de réouverture (V43/2025 non lu) et l'état du sentier des sources du Guiers Mort.
33. **Obersteinbach** `fermeture|FR-EST-BasRhin-Obersteinbach|GR53-lavoir-gabelfels-tornade|2026-08-04` : rouvrir le PDF cité et interroger l'ONF ou la mairie.
34. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : relire Cerbère, non relu depuis plusieurs passages.
35. **St Bees** : page du National Trail Coast to Coast à lire ; annonce de réouverture à suivre. Ajouter `England Coast Path` au champ `sentiers:` de cette fiche, puis une ligne à `referentiel/sentiers-pages.csv` : le sentier aura deux alertes avec Flimby.
36. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` : où passe la déviation d'environ 2 km, et pour quel public.
37. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : source locale sur l'ouvrage démonté.
38. Chronologie du 23/12 absente : six fiches du South West Coast Path, Finistère érosion, rade de Brest (reporté, non recontrôlé).
39. Points reportés du 21/12, non recontrôlés :
    - Muskiz, baignade et GR®65 (Lot) : chronologie sans entrée au 28/12 (GR®65 : avis relu le 29/12, inchangé) ;
    - Sierra Nevada : chronologie à compléter ;
    - Teide, TANAP (contradiction Predné Solisko et Baranec), et la liste du 15/12 ;
    - Biellese/Coggiola : ordonnance n°34 et état de G1, G1A, G10A, G5 et H31 ;
    - Cap Fréhel, Piriac, Brière : mairies ou cartes toujours non lues.

Les points 11 et suivants sont repris du verdict du 30/12 et non recontrôlés, sauf la relecture des sources déjà citées pour les fiches suisses et les alertes rouges, inchangées. Leurs dates sont celles des verdicts d'origine.

## Recommandations (non appliquées)

- **Batz-sur-Mer, SÉVÉRITÉ** : la page de la commune annonce une interdiction en vigueur sur le sentier, et Brest et Lannion sont en HAUTE sur une base comparable. L'écart se défend tant que l'arrêté joint ne vise que les parcs. Passer en HAUTE si un acte vise le sentier ou si la commune confirme.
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

- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : itinéraire alternatif de la piste de la Glacière, dans l'alternative et la chronologie.
- `fermeture|FR-EST-Nord-Mormal|GR122-foret-domaniale-sentiers-chablis-orage-tempete-Austen|2026-06-27` (HONNÊTETÉ) : échéance de janvier 2027 datée de septembre, absence de date de fin, nature des 50 km rouverts.
- `fermeture|CH-EST-Augst|ViaRhenana-rives-du-Rhin-chemin-impraticable|2026-12-30` (CONCORDANCE) : extrémités de la fermeture et de la déviation distinguées, versions italienne et anglaise citées.
- `fermeture|Cotes-Armor-Trebeurden|GR34-ensemble-des-sentiers-tempete-Eric|2027-01-01` : arrêté signé le 29/12 ; les infractions relèvent aussi du Code de l'environnement et du Code pénal.
- `fermeture|Cotes-Armor-Lannion|GR34-chemin-de-halage-tempete-Eric|2026-12-31` : accord de « boisées ».
- Digest : mêmes corrections pour La Réunion, Mormal et Augst. Motif de l'arrêté de Trébeurden rendu tel qu'il est écrit (vents violents et sols humides, sans nommer Éric). « Aucun GR® d'après la décision » devient « la décision ne cite aucun GR® ». « Aucune levée publiée » devient « trouvée », avec la mention du site du parc de Veio injoignable.

`python3 site/verif_faits.py` : 5 signalements, tous examinés. Quatre sont la date de relecture du 31/12 (Obersteinbach, Ault, Veio, Sancy), le cinquième est le numéro de la décision n°40/2026.

`python3 site/build_site.py` : OK (QA passée), 102 actives, 93 clôturées, 163 digests. `python3 site/audit_qualite.py` : 1 constat registre (Padjelantaleden), 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS sur les 37 fiches. Padjelantaleden, hors des fiches du jour, dépasse son seuil d'un jour : signalée. |
| 2. Concordance interne | 1 FAIL corrigé : Augst. |
| 3. Honnêteté | 1 FAIL corrigé : Mormal, fiche et digest. |
| 4. Pertinence | PASS. Saint-Maurice et les quatre fermetures de la tempête Éric à relire dès le 01/01. |
| 5. Sévérité juste | PASS pour les rouges. Batz-sur-Mer : recommandation. |
| 6. Ton | PASS. |
| 7. Source vivante | PASS avec réserve : site du parc de Veio injoignable, interdiction confirmée par le musée étrusque. |
