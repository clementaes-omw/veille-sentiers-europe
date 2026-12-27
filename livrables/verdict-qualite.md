# Verdict qualité du registre, 2026-12-27

Vérificateur : agents/verificateur-alertes.md. Je suis un agent distinct de l'agent de veille, et aucune des fiches contrôlées n'est de ma main.

Le digest du jour annonce 1 nouveauté (Gryon, MOYENNE), 1 changement (Argelès ↔ Cerbère, MOYENNE) et aucune levée, pour 86 alertes actives.

Entrées : livrables/audit-qualite.md du 27/12 (0 constat), `git diff` du jour (27 fiches modifiées, 1 créée), verdict du 26/12, digest et liste à vérifier du 27/12.

Fiches contrôlées : 28, plus le digest. Contrôle à la source pour Gryon, Argelès ↔ Cerbère, La Réunion et l'alternative de l'Ariège ; sur les copies du jour pour les autres. Constat bloquant restant : aucun.

Lectures web : 9 sources, sur un budget d'environ 10.
1. geo.admin.ch, itinéraires et fermetures : étape 46.07, Villars-sur-Ollon ↔ Gryon, et avis « Sentier de Sorepont » en ligne, validé, conforme.
2. geo.admin.ch, limites communales : le milieu du tronçon fermé est sur la commune de Gryon.
3. FFRandonnée 66, liste des alertes : avis du 19/09/2026 en ligne, « d'Argelès à Cerbère ».
4. Communauté de communes Albères Côte Vermeille Illibéris, plans de l'avis d'août : déviation le long du Ravaner jusqu'à la plage de l'Ouille, conforme.
5. Même communauté, page de janvier : en ligne ; son texte n'a pas été relu.
6. Préfecture des Pyrénées-Orientales, 08/06/2026 : c'est un communiqué, pas un arrêté.
7. ONF, décision n°39/2026 (PDF) : lue en entier, fermeture jusqu'au 24/12/2026 inclus, conforme.
8. Arrêté préfectoral n°2026-2028 (PDF) : pages 1 à 3 lues à l'image. Bras des Merles, de Deux Bras à Aurère, et Trou de Fer, du gîte de Bélouve à la route forestière de Fleurs Jaunes, conforme.
9. Visorando, Maison du Valier ↔ col de la Core : lue en entier.

Copies du jour relues par moi (hors budget) :
- flux suisse (1 020 lignes) : les avis cités par les fiches suisses y sont tous, périodes conformes. Gryon recalculé : 491 m fermés, 1 045 m de déviation ;
- ONF Réunion, office de tourisme de Port-Vendres, cotepo.fr, Ault, L'Argentière-la-Bessée, Sancy, Drôme, liste des recueils et agence touristique de l'Ariège (Massada), Oppenau, Malerweg (deux pages), Sulayr, Gaitanejo, Fontainebleau, Parco di Veio : conformes aux fiches.

Non vérifié par moi :
- la vigilance Météo-France du 27/12 annoncée au digest ;
- la page vide de viefrancigene.org et l'indisponibilité de ville-cerbere.fr ;
- l'état réel du terrain aux Criques de Porteils, aux Grandes Elmes et à Cerbère ;
- le site de Bordes-Uchentein, non rouvert.

Je n'ai créé, supprimé, clôturé ni dégradé aucune fiche. Je n'ai modifié aucun code et je n'ai fait aucune opération git qui écrit.

## Point de fond : Argelès ↔ Cerbère

Deux avis se contredisent aux Criques de Porteils. Le comité FFRandonnée annonce la réouverture le 19/09/2026, sans citer d'arrêté ; la communauté de communes laisse en ligne son avis de fermeture, modifié le 18/08/2026. Le premier est plus récent, le second émane de l'organisme qui a posé la fermeture physique. Pour les Grandes Elmes et Cerbère, l'annonce du 19/09 est contredite par un guide local au 10/10/2026. La fiche expose les deux versions sans trancher, ce qui est juste. MOYENNE maintenue : Paulilles est fermé avec un détour.

## À traiter au prochain run (agent de veille)

1. **Argelès ↔ Cerbère** `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` : trouver les arrêtés municipaux d'Argelès-sur-Mer (Porteils), de Banyuls-sur-Mer (Grandes Elmes) et de Cerbère (Aloès ↔ RD914), ou interroger la communauté de communes, pour trancher entre son avis d'août et celui du comité FFRandonnée du 19/09.
2. **La Réunion** `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` : relire la page de l'ONF (Trou de Fer, échu le 24/12). Le 01/01, constater l'état de la Onzième Ligne.
3. **Via Francigena, Veio** `fermeture|IT-Centre-Veio|via-francigena-campetti-mola-isola-farnese|2026-02-13` et `reroutage|VF-Lazio-Prato-La-Corte|frana-deviation|2026-01-30` : page des alertes de viefrancigene.org vide au navigateur le 27/12, à retenter ; albo pretorio du parc.
4. **Gryon** `fermeture|CH-VALAIS-VAUD-Gryon|Tour-des-Alpes-vaudoises-sentier-de-Sorepont-glissement|2026-12-23` : source unique ; chercher un avis de la commune.
5. **Champ `statut:` en retard sur `verif:`** : douze fiches suisses restées au 22 ou au 23/12, Gaitanejo au 22/11, Fontainebleau au 18/12, Prato La Corte. Champ invisible du lecteur, portions à jour ; y reporter la relecture du 27/12.
6. **Journal de veille du 27/12** : remplacer le repère `@@VERIF@@`.
7. **Pelmo et Staulanza** `fermeture|IT-Dolomites-Pelmo|frana-versante-nordovest-borca-di-cadore|2026-08-10`, `eboulement|IT-Dolomites-BorcaDiCadore|frana-passo-staulanza-route-rifugio-citta-di-fiume|2026-09-10` : chercher un acte postérieur au 10/09 sur le parking, et l'état des sentiers 472 et 480 depuis août. Vérifier aussi le tracé exact de l'Alta Via 1 entre Città di Fiume et le Passo Staulanza : la fiche le place vers le Rifugio Venezia, d'après la presse.
8. **Montasio** `fermeture|IT-Dolomites-Friuli-Montasio|via-ferrata-amalia-frana-tratti-9-10-11|2026-09-04` : source unique du 04/09/2026 ; interroger le CAI ou la commune.
9. **Alpes-Maritimes** `fermeture|FR-06-AlpesMaritimes|sentiers-gr-divers-ffrando06|2026-07-12` : arrêté, motif et limites de la fermeture à Séranon.
10. **Aude** `risque-feu|Aude-11|fermeture-5-massifs-saison|2026-07-03` : début janvier, fin de la déviation de Villesèque-des-Corbières. Texte de l'arrêté du 13/05/2026 à trouver ; arrêté du 21/08/2026 rouvrant 80 % d'un massif, sans territoire identifié, toujours à élucider.
11. **Hérault** `infrastructure|FR-34-11-Haut-Languedoc|GRP-Haut-Languedoc-et-Vignobles-balisage-retire|2026-12-23` : date du débalisage, à chercher dans l'infolettre du comité.
12. **Drôme** `incendie|Drome-Justin-Die|foret-fermee|2026-07-02` : carte dynamique de la préfecture et association « Sur les pas des Huguenots » pour une déviation du GR®95 et du GR®965 (page du comité relue le 27/12, rien sur Justin).
13. **Ariège** `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` : confirmer la fermeture de la Massada auprès d'une autre source que l'ADT ; état du balisage entre la cabane d'Espugues et le GR®10.
14. **Chartreuse** `fermeture|FR-ALPES-N-Chartreuse|dent-de-crolles-trou-du-glaz-eboulement|2025-11-28` : trouver l'acte municipal de réouverture (V43/2025 non lu) et l'état du sentier des sources du Guiers Mort.
15. **Obersteinbach** `fermeture|FR-EST-BasRhin-Obersteinbach|GR53-lavoir-gabelfels-tornade|2026-08-04` : rouvrir le PDF cité et interroger l'ONF ou la mairie.
16. **Albères** `risque-feu|Alberes-66|fermeture-massif-GR10|2026-07-10` : relire Cerbère, non relu depuis plusieurs passages.
17. **St Bees** : page du National Trail Coast to Coast à lire ; annonce de réouverture à suivre.
18. **Saleinaz** `fermeture|VS-Orsieres-ValFerret|Saleinaz-cabane-eboulement|2026-07-29` : où passe la déviation d'environ 2 km, et pour quel public.
19. **Lauterbrunnen** `fermeture|CH-EST-Lauterbrunnen|Via-Alpina-Lauterbrunnen-Murren-fermeture-hivernale|2026-12-08` : source locale sur l'ouvrage démonté.
20. **Saint-Maurice** : échéance au 31/12/2026, à relire à partir du 01/01/2027. **Lancieux** : fin de chantier annoncée pour décembre, à relire début janvier.
21. Chronologie du 23/12 absente : six fiches du South West Coast Path, Finistère érosion, rade de Brest (reporté, non recontrôlé).
22. Points reportés du 21/12, non recontrôlés :
    - Hautes-Pyrénées, interdiction du feu : parcourir le recueil des actes du 65 depuis août ;
    - chemin de la Mâture : sourcer « par arrêté municipal » ou écrire qu'aucun arrêté n'est publié en ligne ;
    - Moundelhs, Roncesvalles, baignade, Mâture, Hautes-Pyrénées : pas d'entrée de chronologie au 21/12 ;
    - Sierra Nevada : chronologie à compléter ;
    - Teide, TANAP (contradiction Predné Solisko et Baranec), et la liste du 15/12 ;
    - Biellese/Coggiola : ordonnance n°34 et état de G1, G1A, G10A, G5 et H31 ;
    - Cap Fréhel, Piriac, Amroth, Brière : mairies, cartes ou liste du Wales Coast Path toujours non lues.

Points du 26/12 soldés : n°2 (fraîcheur d'Argelès ↔ Cerbère), n°3 pour la relecture de l'ONF, n°6 (repère du journal du 26/12), n°19 (page de l'ONF sur Fontainebleau relue) ; Malerweg et Oppenau relus, retirés de la liste du 21/12.

## Recommandations (non appliquées)

- **Veio, PERTINENCE** : les deux fiches décrivent le même blocage. Les garder séparées tant que les actes diffèrent, mais les relire toujours ensemble (inchangé).
- **Aude, PERTINENCE** : recentrer la fiche sur Ribaute et le GR®367 (inchangé).
- **Hérault, GR® de Pays, PERTINENCE** : clôture après quelques semaines d'affichage (inchangé).
- **Alpes-Maritimes, PERTINENCE** : retirer Beuil (GR®52A) et Roquefort-les-Pins si la page les enlève (inchangé).
- **Albères, PERTINENCE** : clôture ou recentrage sur Villelongue-dels-Monts et Cerbère (inchangé).
- **Écrins GR®54, PERTINENCE** : passage en information ou suspension hivernale (inchangé).
- **Chartreuse, SÉVÉRITÉ** : reporter au champ `sev:` le motif de la MOYENNE (inchangé).
- **Hautes-Pyrénées, interdiction du feu, et Moundelhs, PERTINENCE** : clôture à envisager (inchangé).
- Recommandations antérieures, inchangées : Teide, Oppenau, Obersteinbach, Piriac, Finistère érosion.

## Corrections appliquées par le vérificateur

- `fermeture|PO-66-Argeles-Cerbere|sentier-littoral-E12-effondrement|2026-01-19` (CONCORDANCE avec la source) : la fiche attribuait la réouverture partielle à un « arrêté du 08/06/2026 » ; la source est un communiqué de la préfecture, les interdictions relèvent d'arrêtés municipaux. Rectifié dans `validite:`, la portion et les détails.
- `incendie|Ariege-Bordes-Uchentein|GR10-ferme-Esbintz-Valier|2026-07-10` (CONCORDANCE avec la source) : l'alternative disait le parcours balisé jusqu'au GR®10. Visorando ne signale le nouveau balisage qu'à partir du Cap des Lauzes et après la cabane du Taus. Rectifié, avec sa distance, sa durée et sa difficulté, différentes de celles de l'ONF.
- `fermetures-sentiers|Réunion-974|AP-2026-693|2026-05-21` (CONCORDANCE INTERNE) : la chronologie s'arrêtait au site de l'ONF en maintenance ; entrée du 27/12 et date de relecture ajoutées.
- Malerweg, secteur Bastei : `statut:` seulement. Neurathen et Gabrielensteig y étaient dits non recontrôlés ; la page lue ce jour les annonce fermés.
- Digest, Argelès ↔ Cerbère : ajout de la mention « d'Argelès à Cerbère » et de l'état donné au 10/10/2026 par le guide local, avec sa source.

`python3 site/verif_faits.py` : 12 signalements sur 27 fiches, tous examinés. Ce sont les dates de relecture, les dates des avis d'Argelès, un mot sans portée et les chiffres de Visorando.

`python3 site/build_site.py` : OK (QA passée), 86 actives, 92 clôturées, 159 digests. `python3 site/audit_qualite.py --ecrire` : 0 constat registre, 0 constat carte, 0 bloquant.

## Résultat par contrôle

| Contrôle | Résultat |
| --- | --- |
| 1. Fraîcheur | PASS. Aucun constat de l'audit. |
| 2. Concordance interne | 3 FAIL corrigés : Argelès (communiqué pris pour un arrêté), Ariège (balisage), La Réunion (chronologie). Réserve : `statut:` en retard sur quinze fiches. |
| 3. Honnêteté | PASS. La contradiction d'Argelès et le silence de l'ONF sont dits au lecteur. |
| 4. Pertinence | Recommandations antérieures inchangées. |
| 5. Sévérité juste | PASS. Gryon et Argelès en MOYENNE : une déviation ou un détour existe. |
| 6. Ton | PASS. Aucun tiret cadratin au digest. |
| 7. Source vivante | PASS sur les copies du jour ; Ariège, site de la mairie non rouvert. |
