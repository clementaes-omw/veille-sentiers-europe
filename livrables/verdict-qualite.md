# Verdict qualité du registre, 2026-12-26

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 1 nouveauté (Via Francigena, Campetti ↔ Mola di Isola Farnese, HAUTE), 1 changement (Prato La Corte) et aucune levée, pour 85 alertes actives.

Entrées : livrables/audit-qualite.md du 26/12 (3 constats, 0 bloquant), `git diff` du jour (20 fiches modifiées, 1 créée), verdict du 25/12, digest et liste à vérifier du 26/12.

Fiches contrôlées : 24 (21 du jour, 3 de l'audit), plus le digest. Contrôle à la source pour les fiches de Veio, Prato La Corte, Pelmo, Staulanza, Cortina et Ault ; sur copies de la veille ou à la seule lecture de la fiche pour les autres. Constat bloquant restant : aucun.

Lectures web : 15 sources, sur un budget d'environ 15.
1. Parco di Veio, page de l'ordonnance du 13/02/2026 : en ligne, conforme.
2. Décret n° T00008 (PDF) : lu en entier. Transit interdit de la « zona Campetti » à la Mola di Isola Farnese, jusqu'à la mise en sécurité ou la fin du danger. Il ne prévoit aucune déviation.
3. Guide du parc, de Sutri à Rome (PDF) : chapitres 5 à 7 lus.
4. Museo Nazionale Etrusco di Villa Giulia : site archéologique fermé, décret T00008 cité, conforme.
5. Avis du 30/01/2026 sur Prato La Corte : inchangé.
6. Publications du parc depuis le 13/02/2026 (interface du site, plusieurs requêtes) : les 103 parcourues par mots-clés en texte intégral. Ni levée, ni déviation.
7. Borca di Cadore, page de l'ordonnance n°16 : en ligne, mise à jour du 10/08/2026.
8. Ordonnance n°16 et son plan (PDF) : lus, plan examiné à l'image.
9. Cortina d'Ampezzo, page de l'ordonnance n°171 : en ligne, conforme.
10. Ordonnance n°171 (PDF) : lue en entier, sanction de 25 à 500 euros et durée conformes.
11. onf.fr, sentiers fermés à La Réunion : erreur 503.
12. il Dolomiti, 11/08/2026 (Pelmo) : la page répond, mais le corps de l'article n'est pas lisible.
13. L'Adige, 11/08/2026 (Pelmo) : sentiers 472 et 480 ouverts à cette date, déviations du CAI à suivre.
14. Ault, liste des arrêtés : le n°262B/2026 est toujours en tête, aucun arrêté nouveau.
15. Vigilance Météo-France du 26/12, 06h00 (navigateur) : 11 départements en jaune, aucun orange, conforme au digest.

Copies de la veille du jour relues par moi (hors budget) :
- L'Argentière-la-Bessée : aucun dépôt après A2026_12_12.
- Drôme : aucun recueil après le n°26-2026-425.
- Sancy : deux interdictions du 19/12/2026 au 21/03/2027.
- Ariège : recueils n°196 et n°197, recherche par mots-clés, rien sur le GR®10.
- RandoMafate (Trou de Fer), SAT (Cima Falkner), iloveformello.it, avis de Cortina jusqu'à l'ordonnance n°224 : conformes.

Non vérifié par moi :
- viefrancigene.org : les traces GPS officielles ne sont connues que par le guide du parc ;
- l'état réel du terrain à Veio, et une sortie du plateau par la Via Formellese, que le parc ne propose pas ;
- l'albo pretorio du Parco di Veio, de Borca et de Cortina : une levée publiée seulement là m'échapperait ;
- les décisions de l'ONF à La Réunion postérieures au 17/12/2026, et la vigilance de La Réunion annoncée au digest ;
- les sources de Carrara, du Montasio, des Cinque Terre, du Val Grande, de Coggiola, des refuges De Doo et Gervasutti ;
- le site de Bordes-Uchentein et la page de l'agence touristique de l'Ariège ;
- les sources des trois fiches de l'audit (Chartreuse, Argelès, Hérault).

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code et je n'ai fait aucune opération git qui écrit.

## Veio : ce qui est établi

- **Géographie** : les deux tracés se séparent au carrefour de Monte Michele. Le premier traverse le plateau, laisse la villa de Campetti à droite et descend vers Portonaccio et la Mola. Le second passe par le Casale Vacchereccia et Prato della Corte. Les deux mènent à Isola Farnese.
- **Tracé officiel** : le guide présente le premier comme itinéraire principal, mais précise que les traces GPS officielles suivent le second, celui de Prato La Corte. La fiche et le digest ne le disaient pas ; c'est ajouté.
- **Déviation de janvier** : l'avis du 30/01 va de la Via dell'Ara (Monte Michele) à la Riserva Campetti. D'après le guide, la suite vers Isola Farnese est la descente interdite. C'est une déduction, le parc ne l'écrit pas.
- **Variante de la Doganella** : elle retrouve le premier tracé au carrefour coté 128 m, avant cette même descente. Conforme.
- **Levée** : aucune. Des activités du parc ont eu lieu à Campetti et à la Mola cet automne, sans mention du tronçon interdit.
- **Sévérité HAUTE** : justifiée. L'interdiction est un acte du parc, sans échéance, et l'autre tracé est annoncé fermé.

## À traiter au prochain run (agent de veille)

1. **Via Francigena, Veio** `fermeture|IT-Centre-Veio|via-francigena-campetti-mola-isola-farnese|2026-02-13` et `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : ouvrir viefrancigene.org au navigateur (déviation, tracé officiel) et l'albo pretorio du parc.
2. **FRAÎCHEUR, Argelès ↔ Cerbère** `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` : 13 jours, seuil 12. Relire l'office de tourisme de Port-Vendres et chercher une source postérieure au 10/10/2026 pour les trois sections de juin.
3. **La Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : relire la page de l'ONF dès la fin de la maintenance (Trou de Fer). Le 01/01, constater l'état de la Onzième Ligne.
4. **Pelmo et Staulanza** `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10`, `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` : chercher un acte postérieur au 10/09 sur le parking, et l'état des sentiers 472 et 480 depuis août. Vérifier aussi le tracé exact de l'Alta Via 1 entre Città di Fiume et le Passo Staulanza : la fiche le place vers le Rifugio Venezia, d'après la presse.
5. **Montasio** `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04` : source unique du 04/09/2026 ; interroger le CAI ou la commune.
6. **Journal de veille du 26/12** : remplacer le repère `@@VERIF@@`.
7. **Alpes-Maritimes** `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` : arrêté, motif et limites de la fermeture à Séranon.
8. **Aude** `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : début janvier, fin de la déviation de Villesèque-des-Corbières. Texte de l'arrêté du 13/05/2026 à trouver ; arrêté du 21/08/2026 rouvrant 80 % d'un massif, sans territoire identifié, toujours à élucider.
9. **Hérault** `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : date du débalisage, à chercher dans l'infolettre du comité.
10. **Drôme** `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` : carte dynamique de la préfecture et association « Sur les pas des Huguenots » pour une déviation du GR®95 et du GR®965.
11. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : confirmer la fermeture de la Massada auprès d'une autre source que l'ADT.
12. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : trouver l'acte municipal de réouverture (V43/2025 non lu) et l'état du sentier des sources du Guiers Mort.
13. **Obersteinbach** `fermeture|FR-EST-BasRhin-Obersteinbach|GR53-lavoir-gabelfels-tornade|2026-08-04` : rouvrir le PDF cité et interroger l'ONF ou la mairie.
14. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : relire Cerbère, non relu depuis plusieurs passages.
15. **St Bees** : page du National Trail Coast to Coast à lire ; annonce de réouverture à suivre.
16. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` : où passe la déviation d'environ 2 km, et pour quel public.
17. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : source locale sur l'ouvrage démonté.
18. **Saint-Maurice** : échéance au 31/12/2026, à relire à partir du 01/01/2027. **Lancieux** : fin de chantier annoncée pour décembre, à relire début janvier.
19. **Fontainebleau** : page de l'ONF toujours non relue, même maintenance ; fiche laissée au 18/12.
20. Chronologie du 23/12 absente : six fiches du South West Coast Path, Finistère érosion, rade de Brest (reporté, non recontrôlé).
21. Points reportés du 21/12, non recontrôlés :
    - Hautes-Pyrénées, interdiction du feu : parcourir le recueil des actes du 65 depuis août ;
    - chemin de la Mâture : sourcer « par arrêté municipal » ou écrire qu'aucun arrêté n'est publié en ligne ;
    - Moundelhs, Roncesvalles, baignade, Mâture, Hautes-Pyrénées : pas d'entrée de chronologie au 21/12 ;
    - Sierra Nevada : chronologie à compléter ;
    - Fontainebleau, Teide, TANAP (contradiction Predné Solisko et Baranec), Malerweg, Oppenau, et la liste du 15/12 ;
    - Biellese/Coggiola : ordonnance n°34 et état de G1, G1A, G10A, G5 et H31 ;
    - Cap Fréhel, Piriac, Amroth, Brière : mairies, cartes ou liste du Wales Coast Path toujours non lues.

Points du 25/12 soldés : n°1 (Veio, fiche créée et contrôlée), n°2 (les quatre fiches des Dolomites et du Frioul revues ce jour, le Montasio par une recherche seulement), n°7 pour le repère du journal du 25/12.

## Recommandations (non appliquées)

- **Veio, PERTINENCE** : les deux fiches décrivent le même blocage. Les garder séparées tant que les actes diffèrent, mais les relire toujours ensemble.
- **Aude, PERTINENCE** : recentrer la fiche sur Ribaute et le GR®367 (inchangé).
- **Hérault, GR® de Pays, PERTINENCE** : clôture après quelques semaines d'affichage (inchangé).
- **Alpes-Maritimes, PERTINENCE** : retirer Beuil (GR®52A) et Roquefort-les-Pins si la page les enlève (inchangé).
- **Albères, PERTINENCE** : clôture ou recentrage sur Villelongue-dels-Monts et Cerbère (inchangé).
- **Écrins GR®54, PERTINENCE** : passage en information ou suspension hivernale (inchangé).
- **Chartreuse, SÉVÉRITÉ** : reporter au champ `sev:` le motif de la MOYENNE (inchangé).
- **Hautes-Pyrénées, interdiction du feu, et Moundelhs, PERTINENCE** : clôture à envisager (inchangé).
- Recommandations antérieures, inchangées : Teide, Oppenau, Obersteinbach, Piriac, Finistère érosion.

## Corrections appliquées par le vérificateur

- `fermeture|IT-Centre-Veio|via-francigena-campetti-mola-isola-farnese|2026-02-13` (CONCORDANCE avec la source) : les traces GPS officielles passent par Prato La Corte d'après le guide du parc ; ajouté à la portion et aux détails. `statut:` complété.
- `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10` (CONCORDANCE, HONNÊTETÉ) : l'alternative donnait le refuge accessible par la SR 251, alors que le parking et la route forestière sont annoncés fermés ; récrite. L'ouverture des sentiers 472 et 480 est datée du 11/08/2026, avec la consigne du CAI. La portion précise que le plan de l'ordonnance ne comprend pas le parking.
- `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` : `statut:` seulement. Le parking est hors de la zone, au-delà du sentier 472, et non en bordure.
- `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` et `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : l'audit prenait une date de constat pour une échéance. `validite:` précisée (« jusqu'à nouvel ordre », « durable »), sans changement de fond ni de `verif:`.
- Digest : tracé GPS officiel ajouté pour Veio ; ouverture des sentiers 472 et 480 rapportée à la presse d'août.

`python3 site/verif_faits.py` : 14 signalements sur 22 fiches, tous examinés. Ce sont la date du jour, les numéros d'ordonnances et de recueils, les montants de la sanction de Cortina et un mot sans portée à Prato La Corte.

`python3 site/build_site.py` : OK (QA passée), 85 actives, 92 clôturées, 158 digests. `python3 site/audit_qualite.py --ecrire` : 1 constat registre (Argelès ↔ Cerbère), 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | 1 FAIL non bloquant : Argelès ↔ Cerbère. Réserve : La Réunion, relue sur des relais seulement. |
| 2. Concordance interne | 2 FAIL corrigés : Veio (tracé officiel), Pelmo (accès par la SR 251, parking). Les autres : PASS. |
| 3. Honnêteté | 1 FAIL corrigé : Pelmo et digest, sentiers 472 et 480 connus ouverts en août seulement. |
| 4. Pertinence | Recommandations : Aude, Hérault, Alpes-Maritimes. |
| 5. Sévérité juste | PASS. Les sept HAUTE s'appuient sur une interdiction citée ; Veio confirmée. |
| 6. Ton | PASS. Aucun tiret cadratin ni emoji au digest. |
| 7. Source vivante | PASS avec réserve : onf.fr en maintenance sous une alerte HAUTE, le digest prévient le lecteur. |
